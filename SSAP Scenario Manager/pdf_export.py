"""Aggiornamento campi (sommario, numerazioni) e conversione del DOCX in PDF, ODT e RTF.

PDF e ODT: 1) Microsoft Word via automazione COM (PowerShell, nessuna libreria extra);
           2) in alternativa LibreOffice (soffice) se installato.
RTF: convertitore interno (rtf_export), perche' Word salva in RTF le immagini non compresse
     e produce file di centinaia di MB in tempi lunghissimi.
"""
from __future__ import annotations

import glob
import os
import shutil
import subprocess
import tempfile

from i18n import tr

FORMAT_NAMES = {"pdf": "PDF", "rtf": "RTF", "odt": "ODT (OpenDocument)"}

_PS = r"""
param([string]$docx, [string]$pdf, [string]$odt)
$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
try {
    $d = $w.Documents.Open($docx, $false, $false)
    foreach ($t in $d.TablesOfContents) { $t.Update() }
    $null = $d.Fields.Update()
    foreach ($t in $d.TablesOfContents) { $t.Update() }
    $d.Save()
    if ($pdf -ne '') { $d.ExportAsFixedFormat($pdf, 17) }
    # SaveAs2 rinomina il documento aperto: va fatto dopo Save ed ExportAsFixedFormat (23 = ODT)
    if ($odt -ne '') { $d.SaveAs2($odt, 23) }
    $d.Close($false)
} finally {
    $w.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
}
"""

_NO_WINDOW = 0x08000000 if os.name == "nt" else 0


def word_available() -> bool:
    if os.name != "nt":
        return False
    try:
        import winreg

        winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, r"Word.Application\CurVer").Close()
        return True
    except OSError:
        return False


def find_soffice() -> str | None:
    p = shutil.which("soffice")
    if p:
        return p
    for pat in [r"C:\Program Files\LibreOffice\program\soffice.exe",
                r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"]:
        hits = glob.glob(pat)
        if hits:
            return hits[0]
    return None


def finalize_with_word(docx_path: str, outputs: dict, timeout=900) -> None:
    """Aggiorna i campi del DOCX con Word ed esporta i formati richiesti
    (outputs: {'pdf'|'odt': percorso})."""
    fd, ps1 = tempfile.mkstemp(suffix=".ps1")
    with os.fdopen(fd, "w", encoding="utf-8-sig") as fh:
        fh.write(_PS)
    args = ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
            "-File", ps1, "-docx", os.path.abspath(docx_path)]
    for k in ("pdf", "odt"):
        args += [f"-{k}", os.path.abspath(outputs[k]) if outputs.get(k) else ""]
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout, creationflags=_NO_WINDOW)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout).strip() or tr("Errore di Word"))
    finally:
        os.remove(ps1)
    missing = [FORMAT_NAMES[k] for k, p in outputs.items() if p and not os.path.isfile(p)]
    if missing:
        raise RuntimeError(tr("Word non ha prodotto: ") + ", ".join(missing))


def convert_with_soffice(docx_path: str, out_path: str, fmt: str, timeout=900) -> None:
    exe = find_soffice()
    if not exe:
        raise RuntimeError(tr("LibreOffice non trovato"))
    outdir = tempfile.mkdtemp()
    try:
        subprocess.run([exe, "--headless", "--convert-to", fmt, "--outdir", outdir, docx_path],
                       capture_output=True, timeout=timeout, creationflags=_NO_WINDOW, check=True)
        produced = os.path.join(outdir, os.path.splitext(os.path.basename(docx_path))[0] + "." + fmt)
        shutil.move(produced, out_path)
    finally:
        shutil.rmtree(outdir, ignore_errors=True)


def finalize(docx_path: str, pdf_path: str | None = None, rtf_path: str | None = None,
             odt_path: str | None = None) -> list[str]:
    """Aggiorna il sommario e crea i formati richiesti. Ritorna i messaggi informativi (vuota se tutto ok)."""
    outputs = {k: p for k, p in (("pdf", pdf_path), ("odt", odt_path)) if p}
    msgs = []
    try:
        msgs += _office_outputs(docx_path, outputs)
    finally:
        # l'RTF si ricava dal DOCX gia' aggiornato da Word (sommario e numerazioni corretti)
        if rtf_path:
            try:
                import rtf_export
                rtf_export.docx_to_rtf(docx_path, rtf_path)
            except Exception as exc:  # noqa: BLE001
                msgs.append(tr("RTF non creato: {exc}").format(exc=exc))
    return msgs


def _office_outputs(docx_path: str, outputs: dict) -> list[str]:
    msgs = []
    if word_available():
        try:
            finalize_with_word(docx_path, outputs)
            return msgs
        except Exception as exc:  # noqa: BLE001
            msgs.append(f"Word: {exc}")
    done = []
    for fmt, path in outputs.items():
        if os.path.isfile(path) and os.path.getmtime(path) >= os.path.getmtime(docx_path):
            continue  # già prodotto da Word prima dell'errore
        try:
            convert_with_soffice(docx_path, path, fmt)
            done.append(FORMAT_NAMES[fmt])
        except Exception as exc:  # noqa: BLE001
            msgs.append(tr("{fmt} non creato: {exc}").format(fmt=FORMAT_NAMES[fmt], exc=exc))
    if done:
        msgs.append(tr("{fmt} creato con LibreOffice: aprire il Word e premere F9 "
                       "per aggiornare il sommario.").format(fmt=", ".join(done)))
    return msgs
