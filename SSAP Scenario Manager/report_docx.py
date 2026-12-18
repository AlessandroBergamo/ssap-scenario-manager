"""Costruzione del report di confronto in formato Word (python-docx)."""
from __future__ import annotations

import datetime as _dt
import os
import re
import shutil
import tempfile
from dataclasses import dataclass, field

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import appinfo
import charts
import compare as cmp
import i18n
from i18n import tr, tv
from ssap_parser import (ANCHOR_LABELS, CONCI_COLS, CONCI_LABELS, FORCES_COLS, FORCES_LABELS, FSMAP_TYPES,
                         GRID_LABELS, HOEK_COLS, HOEK_LABELS, JRC_COLS, LOAD_LABELS, JRC_LABELS, MESH_LABELS, PILE_QUANTITIES,
                         SHEAR_COLS, SHEAR_LABELS, STRATA_LABELS)

ACCENT = RGBColor(0x1F, 0x4E, 0x79)
HEAD_FILL = "1F4E79"
ZEBRA_FILL = "F2F6FA"
DIFF_FILL = "FFE699"
OK_FILL = "D9F2D9"
KO_FILL = "F8D7DA"


@dataclass
class ReportOptions:
    title: str = "Confronto di verifiche di stabilità eseguite con SSAP"
    subtitle: str = "Elaborato comparativo – i risultati sono quelli calcolati da SSAP"
    project: str = ""
    client: str = ""
    location: str = ""
    author: str = ""
    date: str = field(default_factory=lambda: _dt.date.today().strftime("%d/%m/%Y"))
    revision: str = "0"
    logo_path: str = ""
    intro: str = ""
    conclusions: str = ""
    ref_index: int = 0
    language: str = "it"              # lingua del report: "it" / "en" / "es"
    decimal_comma: bool = True
    fs_decimals: int = 3              # decimali dei fattori di sicurezza calcolati da SSAP (1-4)
    fs_rounding: str = "round"        # "round" = al valore più vicino, "floor" = per difetto
    include_scenario_sheets: bool = True
    include_top10: bool = True
    include_deficit: bool = True
    include_shear: bool = True
    include_local_fs: bool = True
    include_forces: bool = True       # forze interconcio, linea di spinta e controllo di ρ(x) (schede e cap. 5)
    include_hoek: bool = True
    fs_maps: list = field(default_factory=lambda: ["LEM", "qFEM", "p-qFEM", "OSR"])
    fs_map_redraw: bool = True        # mappa del Fs locale ridisegnata da fsmap_final.tmp (schede)
    fs_map_contours: bool = False     # stessa mappa a curve di livello iso-Fs (schede)
    fs_map_delta: bool = True         # mappe ΔFs locale rispetto al riferimento (cap. 5)
    fs_map_delta_scale: str = "common"  # scala dei colori ΔFs: "common" (uguale per tutte le mappe),
                                        # "single" (adattata a ogni mappa) o "both" (due mappe per scenario)
    fs_map_delta_filter: bool = False   # aggiunge la mappa ΔFs con le sole celle con almeno N campioni in entrambe
                                        # le mappe (campioni letti da fsmap.tmp: lento, per questo non predefinita)
    fs_map_delta_min_samples: int = 30  # N della mappa filtrata (charts.FSMAP_MIN_SAMPLES; scelto, non da SSAP)
    include_full_tables: bool = False
    # falda
    include_water: bool = True        # tabella falda/acquiferi e piezometriche a confronto (cap. 4)
    include_pore: bool = True         # pressione dei pori U lungo la superficie critica a confronto (cap. 5)
    include_fluid_map: bool = True    # mappa delle pressioni dei fluidi nelle schede
    fluid_map_redraw: bool = True     # ... ridisegnata dai dati SSAP (fluidmap_final.tmp)
    fluid_map_ssap: bool = True       # ... originale di SSAP (fluid_map_local.pdf)
    include_jrc: bool = True          # discontinuita' JRC (Barton-Bandis) nelle schede
    # tiranti/ancoraggi e reti in aderenza (wiremesh)
    include_anchors: bool = True      # schede: impostazioni, tabella tiranti e interazioni
    include_meshes: bool = True       # schede: tabella reti e interazioni
    include_grids: bool = True        # schede: terre armate (geosintetici), tabella e interazioni
    # sovraccarichi in superficie
    include_loads: bool = True        # tabella nelle schede e confronto fra scenari (cap. 4)
    loads_on_section: bool = True     # sovraccarichi disegnati su sezioni e modello
    reinf_on_section: bool = True     # tiranti e reti disegnati sulle sezioni
    reinf_zoom: bool = True           # sezione di dettaglio della zona degli interventi
    include_reinf_compare: bool = True  # tabella degli interventi a confronto (cap. 4)
    # modello e sintesi fra scenari
    model_figure: bool = True         # immagine del modello del pendio (cap. 2)
    summary_delta: bool = True        # variazione % di Fs rispetto al riferimento (cap. 3)
    summary_matrix: bool = True       # matrice dei dati di input modificati (cap. 3)
    summary_balance: bool = True      # forze resistenti/agenti e bilancio sulla superficie critica (cap. 3)
    summary_slide: bool = True        # dimensioni della massa instabile: tabella e grafico (cap. 3)
    summary_surfaces: bool = True     # tutte le superfici generate (fregs.tmp): cap. 3 e schede
    # palificate (grafici SSAP Fpmob*, Qzmax*, Qzmin*, alphaM*, Fs in funzione della profondità H)
    include_piles: bool = True
    pile_quantities: list = field(default_factory=lambda: ["Fmob", "Qzmax", "Qzmin", "alphaM", "Fs"])
    pile_points: bool = True          # nuvola di punti di tutte le superfici generate
    pile_log: bool = True             # scala logaritmica per Fpmob*, Qzmax*, Qzmin* (come SSAP)
    pile_table: bool = True           # tabella dell'inviluppo a passo regolare di profondità
    pile_step: float = 0.5            # passo della tabella (m)
    include_piles_compare: bool = True  # inviluppi a confronto tra scenari (capitolo 5)
    make_pdf: bool = True
    make_rtf: bool = False          # formato aperto, leggibile da qualsiasi programma di videoscrittura
    make_odt: bool = False          # OpenDocument (LibreOffice / OpenOffice)


# ===================================================================== helpers
def _shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _no_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _cell_margins(table, top=40, bottom=40, left=70, right=70):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)


def _borders(table, color="A6B8CC", size=4, inside=True):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    edges = ["top", "left", "bottom", "right"] + (["insideH", "insideV"] if inside else [])
    for e in edges:
        el = OxmlElement(f"w:{e}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:color"), color)
        b.append(el)
    tblPr.append(b)


def _no_borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for e in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        el = OxmlElement(f"w:{e}")
        el.set(qn("w:val"), "nil")
        b.append(el)
    tblPr.append(b)


def _fixed_widths(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)
    grid = table._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        if i < len(widths_cm):
            gc.set(qn("w:w"), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        for i, w in enumerate(widths_cm):
            if i < len(row.cells):
                row.cells[i].width = Cm(w)


def _field(paragraph, instr, placeholder="1", bold=None, size=None):
    def run_el(tag_children):
        r = OxmlElement("w:r")
        if bold or size:
            rPr = OxmlElement("w:rPr")
            if bold:
                rPr.append(OxmlElement("w:b"))
            if size:
                sz = OxmlElement("w:sz")
                sz.set(qn("w:val"), str(int(size * 2)))
                rPr.append(sz)
            r.append(rPr)
        for c in tag_children:
            r.append(c)
        return r

    b = OxmlElement("w:fldChar")
    b.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t")
    t.text = placeholder
    e = OxmlElement("w:fldChar")
    e.set(qn("w:fldCharType"), "end")
    for parts in ([b], [it], [sep], [t], [e]):
        paragraph._p.append(run_el(parts))


class _Builder:
    def __init__(self, scenarios, opts: ReportOptions, workdir: str, progress=None):
        self.scs = scenarios
        self.o = opts
        self.wd = workdir
        self.progress = progress or (lambda pct, msg: None)
        self.doc = Document()
        self.fig_n = 0
        self.tab_n = 0
        self.ref = scenarios[min(max(opts.ref_index, 0), len(scenarios) - 1)]

    # ---------------------------------------------------------------- base
    def n(self, v, nd=3):
        return cmp.num(v, nd, self.o.decimal_comma)

    def fs(self, v):
        """Fattore di sicurezza calcolato da SSAP, con i decimali e l'approssimazione scelti (cmp.FS_FORMAT)."""
        return cmp.fs_num(v, self.o.decimal_comma)

    def t(self, text):
        """Testo con numeri decimali (valori letti come testo): virgola se richiesta."""
        if not text or not self.o.decimal_comma:
            return text
        return re.sub(r"(\d)\.(\d)", r"\1,\2", text)

    def setup(self):
        d = self.doc
        sec = d.sections[0]
        sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
        sec.left_margin = sec.right_margin = Cm(2.0)
        sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.0)
        sec.header_distance = sec.footer_distance = Cm(1.0)
        st = d.styles["Normal"]
        st.font.name = "Calibri"
        st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
        st.font.size = Pt(10.5)
        st.paragraph_format.space_after = Pt(5)
        st.paragraph_format.line_spacing = 1.12
        for lvl, size in ((1, 15), (2, 12.5), (3, 11)):
            h = d.styles[f"Heading {lvl}"]
            h.font.name = "Calibri"
            rf = h.element.get_or_add_rPr().get_or_add_rFonts()
            for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
                rf.attrib.pop(qn(a), None)
            h.font.size = Pt(size)
            h.font.bold = True
            h.font.color.rgb = ACCENT
            h.paragraph_format.space_before = Pt(16 if lvl == 1 else 10)
            h.paragraph_format.space_after = Pt(6)
            h.paragraph_format.keep_with_next = True
        cap = d.styles["Caption"]
        cap.font.name = "Calibri"
        cap.font.size = Pt(9)
        cap.font.italic = True
        cap.font.bold = False
        cap.font.color.rgb = RGBColor(0x40, 0x40, 0x40)

    def header_footer(self, section):
        section.different_first_page_header_footer = True
        hp = section.header.paragraphs[0]
        hp.text = ""
        r = hp.add_run(tr(self.o.title) + (f" – {self.o.project}" if self.o.project else ""))
        r.font.size, r.font.color.rgb = Pt(8.5), RGBColor(0x60, 0x60, 0x60)
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pPr = hp._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        bot = OxmlElement("w:bottom")
        for k, v in (("val", "single"), ("sz", "4"), ("space", "1"), ("color", "A6B8CC")):
            bot.set(qn(f"w:{k}"), v)
        bdr.append(bot)
        pPr.append(bdr)
        fp = section.footer.paragraphs[0]
        fp.text = ""
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run(tr("Pagina") + " ")
        r.font.size = Pt(8.5)
        _field(fp, "PAGE", "1", size=8.5)
        r = fp.add_run(" " + tr("di") + " ")
        r.font.size = Pt(8.5)
        _field(fp, "NUMPAGES", "1", size=8.5)

    def para(self, text, bold=False, italic=False, size=None, align=None, color=None, after=None):
        p = self.doc.add_paragraph()
        r = p.add_run(text)
        r.bold, r.italic = bold, italic
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
        if align is not None:
            p.alignment = align
        if after is not None:
            p.paragraph_format.space_after = Pt(after)
        return p

    def text_block(self, text):
        for chunk in [c.strip() for c in text.replace("\r", "").split("\n\n")]:
            if chunk:
                p = self.para(chunk.replace("\n", " "))
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def bullet(self, text):
        p = self.doc.add_paragraph(style="List Bullet")
        p.add_run(text)
        p.paragraph_format.space_after = Pt(2)
        return p

    def caption(self, kind, text, before_object=False):
        """kind: "Figura" o "Tabella" (chiave interna); etichetta e campo SEQ nella lingua del report."""
        p = self.doc.add_paragraph(style="Caption")
        if kind == "Figura":
            self.fig_n += 1
            n = self.fig_n
        else:
            self.tab_n += 1
            n = self.tab_n
        label = tr(kind)
        r = p.add_run(f"{label} ")
        r.bold = True
        _field(p, f"SEQ {label} \\* ARABIC", str(n), bold=True)
        p.add_run(f" – {text}")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = before_object
        p.paragraph_format.space_after = Pt(8 if not before_object else 3)
        return p

    def figure(self, path, caption, width_cm=16.5):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Cm(width_cm))
        self.caption("Figura", caption)

    def table(self, header, rows, caption=None, widths=None, size=8.5, highlight=None,
              fills=None, first_col_left=True, bold_first_col=False, left_cols=()):
        """highlight: set di (r, c) da evidenziare (differenze); fills: {(r,c): colore}."""
        if caption:
            self.caption("Tabella", caption, before_object=True)
        t = self.doc.add_table(rows=1, cols=len(header))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        _borders(t)
        _cell_margins(t)
        hdr = t.rows[0]
        _repeat_header(hdr)
        for i, h in enumerate(header):
            c = hdr.cells[i]
            _shade(c, HEAD_FILL)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(h))
            r.bold = True
            r.font.size = Pt(size)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        highlight = highlight or set()
        fills = fills or {}
        for ri, row in enumerate(rows):
            cells = t.add_row().cells
            _no_split(t.rows[-1])
            for ci, v in enumerate(row):
                c = cells[ci]
                if (ri, ci) in fills:
                    _shade(c, fills[(ri, ci)])
                elif (ri, ci) in highlight:
                    _shade(c, DIFF_FILL)
                elif ri % 2 == 1:
                    _shade(c, ZEBRA_FILL)
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                p.alignment = (WD_ALIGN_PARAGRAPH.LEFT if ((ci == 0 and first_col_left) or ci in left_cols)
                               else WD_ALIGN_PARAGRAPH.CENTER)
                r = p.add_run("" if v is None else str(v))
                r.font.size = Pt(size)
                if (ri, ci) in highlight or (ci == 0 and bold_first_col):
                    r.bold = True
        if widths:
            _fixed_widths(t, widths)
        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)
        return t

    def png(self, name):
        return os.path.join(self.wd, name)

    # ------------------------------------------------------------ sezioni
    def cover(self):
        o = self.o
        if o.logo_path and os.path.isfile(o.logo_path):
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(o.logo_path, height=Cm(2.5))
        for _ in range(4):
            self.doc.add_paragraph()
        self.para(tr(o.title), bold=True, size=24, align=WD_ALIGN_PARAGRAPH.CENTER, color=ACCENT, after=6)
        if o.subtitle:
            self.para(tr(o.subtitle), size=14, align=WD_ALIGN_PARAGRAPH.CENTER,
                      color=RGBColor(0x40, 0x40, 0x40), after=30)
        if o.project:
            self.para(o.project, bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, after=30)
        rows = [(tr(k), v) for k, v in (("Committente", o.client), ("Località", o.location),
                                        ("Tecnico", o.author), ("Data", o.date),
                                        ("Revisione", o.revision)) if v]
        rows.append((tr("Scenari confrontati"), str(len(self.scs))))
        t = self.doc.add_table(rows=0, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        _borders(t, inside=True)
        _cell_margins(t, 80, 80, 120, 120)
        for k, v in rows:
            cells = t.add_row().cells
            _shade(cells[0], ZEBRA_FILL)
            r = cells[0].paragraphs[0].add_run(k)
            r.bold = True
            cells[1].paragraphs[0].add_run(v)
            cells[0].width, cells[1].width = Cm(4.5), Cm(9.5)
        for _ in range(6):
            self.doc.add_paragraph()
        v = self.ref
        self.para(tr("Analisi di stabilità eseguite con SSAP {ver} (build {build}) – L. Borselli, www.ssap.eu")
                  .format(ver=v.ssap_version, build=v.build), italic=True, size=9,
                  align=WD_ALIGN_PARAGRAPH.CENTER, color=RGBColor(0x60, 0x60, 0x60))
        now = _dt.datetime.now()
        self.para(tr("Report generato con {app} {ver} (strumento indipendente di aggregazione e confronto) il {d} alle {h}")
                  .format(app=appinfo.APP_NAME, ver=appinfo.APP_VERSION, d=f"{now:%d/%m/%Y}", h=f"{now:%H:%M}"),
                  italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color=RGBColor(0x60, 0x60, 0x60))
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def toc(self):
        self.para(tr("Indice"), bold=True, size=15, color=ACCENT, after=10)
        p = self.doc.add_paragraph()
        _field(p, 'TOC \\o "1-2" \\h \\z \\u',
               tr("Sommario: aprire il documento in Word e premere F9 per aggiornarlo."))
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def sec_intro(self):
        self.doc.add_heading(tr("1. Premessa"), 1)
        if self.o.intro.strip():
            self.text_block(self.o.intro)
        else:
            self.text_block(tr(
                "Il presente documento riporta il confronto dei risultati di {n} "
                "verifiche di stabilità eseguite con il codice di calcolo SSAP (Slope Stability "
                "Analysis Program, L. Borselli).").format(n=len(self.scs)) + " " + self._intro_differences()
                + "\n\n" + tr(
                "Per ciascuno scenario sono riportati i dati di input, i risultati principali, "
                "le superfici critiche e i diagrammi di dettaglio; il capitolo di confronto "
                "evidenzia le differenze di input rispetto allo scenario di riferimento "
                "(«{ref}») e le corrispondenti variazioni dei fattori di sicurezza.").format(ref=self.ref.label))
        self.para(tr("SSAP Scenario Manager è uno strumento indipendente di aggregazione e confronto dei risultati "
                     "di SSAP: non è il motore di calcolo SSAP, non ricalcola i fattori di sicurezza e non sostituisce "
                     "le verifiche eseguite con SSAP. Tutti i valori di input e i risultati sono letti dai file "
                     "prodotti da SSAP; differenze, percentuali, statistiche, mappe ΔFs e grandezze geometriche "
                     "sono elaborazioni dello Scenario Manager su quei dati e sono indicate come tali. "
                     "L'interpretazione geotecnica dei risultati resta al progettista."), italic=True, size=9)

    def _intro_differences(self) -> str:
        """Frase della premessa con le categorie di dati che cambiano davvero rispetto al riferimento."""
        others = [sc for sc in self.scs if sc is not self.ref]
        if not others:
            return ""
        m = cmp.change_matrix(self.ref, others)
        cats = [tr(c) for c in cmp.CHANGE_CATEGORIES if any(m[c])]
        if not cats:
            return tr("I dati di input letti dai report non presentano differenze fra gli scenari.")
        cats = [c[0].lower() + c[1:] for c in cats]
        return tr("Rispetto allo scenario di riferimento, i dati di input letti dai report differiscono per: "
                  "{cat}.").format(cat=cmp._join(cats))

    def sec_scenarios(self):
        self.doc.add_heading(tr("2. Scenari analizzati"), 1)
        rows = []
        for i, sc in enumerate(self.scs, 1):
            rows.append([f"S{i}", sc.label + (" " + tr("(rif.)") if sc is self.ref else ""),
                         sc.engine or "–", sc.method.split("(")[0].strip() or "–",
                         self.n(sc.kh, 3), self.n(sc.kv, 3),
                         sc.ntc_label(short=True)])
        self.table(["ID", tr("Scenario"), tr("Motore di ricerca"), tr("Metodo"), "Kh", "Kv", tr("Rid. NTC")],
                   rows, tr("Elenco degli scenari analizzati"),
                   widths=[1.0, 4.6, 4.0, 3.2, 1.3, 1.3, 1.6], left_cols=(1,))
        notes = [(i, sc) for i, sc in enumerate(self.scs, 1) if sc.note.strip()]
        if notes:
            self.para(tr("Note sugli scenari:"), bold=True)
            for i, sc in notes:
                self.bullet(f"S{i} – {sc.label}: {sc.note.strip()}")
        if self.o.model_figure:
            self.model_block()

    def model_block(self):
        """Modello del pendio: una figura per ogni combinazione diversa di geometria, falda e interventi."""
        def key(sc):
            return (tuple((k, tuple(v)) for k, v in sc.surfaces.items()), tuple(sc.water_table),
                    tuple(sorted((p["x"], p["y"], p["L"]) for p in sc.piles)),
                    tuple(sorted((a["x"], a["y"], a["beta"], a["L"], a["Lc"]) for a in sc.anchors)),
                    tuple(sorted((m["x1"], m["x2"]) for m in sc.meshes)),
                    tuple(sorted((g["x"], g["y"], g["L"], g["Lws"], g["Lwd"]) for g in sc.grids)),
                    tuple(sorted((ld["x1"], ld["x2"], ld["q1"], ld["q2"], ld["alpha"]) for ld in sc.loads))
                    if self.o.loads_on_section else ())
        groups = []
        for i, sc in enumerate(self.scs, 1):
            if not sc.surfaces:
                continue
            k = key(sc)
            for g in groups:
                if g[0] == k:
                    g[1].append(i)
                    break
            else:
                groups.append((k, [i]))
        if not groups:
            return
        self.progress(None, tr("Modello del pendio"))
        if len(groups) == 1:
            self.text_block(tr("La figura seguente mostra il modello del pendio: geometria degli strati, "
                               "falda e interventi di stabilizzazione, uguali in tutti gli scenari."))
        else:
            self.text_block(tr("Gli scenari non condividono tutti lo stesso modello (geometria, falda o "
                               "interventi): le figure seguenti mostrano ciascun modello e gli scenari "
                               "che lo utilizzano."))
        for j, (_k, ids) in enumerate(groups[:6]):
            sc = self.scs[ids[0] - 1]
            names = ", ".join(f"S{i}" for i in ids)
            title = tr("Modello del pendio") + (f" – {names}" if len(groups) > 1 else "")
            self.figure(charts.model_section(sc, self.png(f"model_{j}.png"), title, loads=self.o.loads_on_section),
                        tr("Modello del pendio: stratigrafia (strati e lenti numerati come in SSAP, parametri caratteristici "
                           "in legenda), falda e interventi")
                        + (tr(", sovraccarichi in superficie (Q)") if sc.loads and self.o.loads_on_section else "")
                        + (" " + tr("(scenari {s})").format(s=names) if len(groups) > 1 else ""))

    def sec_summary(self):
        self.doc.add_heading(tr("3. Sintesi dei risultati"), 1)
        ref = self.ref
        rows, fills = [], {}
        for ri, sc in enumerate(self.scs):
            d = ""
            if ref.fs_min and sc.fs_min is not None and sc is not ref:
                d = self.n((sc.fs_min - ref.fs_min) / ref.fs_min * 100, 1) + "%"
                if not d.startswith("-"):
                    d = "+" + d
            # esito dell'analisi deficit/surplus di SSAP: non e' una verifica EC7/NTC2018 (Manuale SSAP p. 134)
            ok = None if not sc.outcome_kind else sc.outcome_kind != "DEFICIT"
            esito = "–" if ok is None else tr("Surplus") if ok else tr("Deficit")
            if ok is not None:
                fills[(ri, 7)] = OK_FILL if ok else KO_FILL
            margin = ("+" if sc.outcome_kind == "SURPLUS" else "−") + self.n(sc.outcome_value, 1) \
                if sc.outcome_value is not None else "–"
            rows.append([f"S{ri + 1} – {sc.label}", self.fs(sc.fs_min), self.n(sc.lambda_min, 3),
                         self.fs(sc.fs_srm), self.n(sc.fs_design, 2), d or (tr("rif.") if sc is ref else "–"),
                         margin, esito])
        self.table([tr("Scenario"), "Fs min LEM", "λ", "Fs min SRM", tr("Fs rif."), tr("ΔFs vs rif."),
                    tr("Margine (kN/m)"), tr("Analisi deficit")], rows,
                   tr("Riepilogo dei fattori di sicurezza minimi"),
                   widths=[5.0, 1.7, 1.3, 1.7, 1.6, 1.6, 2.1, 2.0], fills=fills)
        p = self.para(tr("Fs rif.: fattore di sicurezza di riferimento dell'analisi deficit/surplus di SSAP "
                         "(«FS progetto» nel report SSAP). Margine: surplus minimo (+) o deficit massimo (−) di "
                         "resistenza fra le 10 superfici critiche rispetto a Fs rif., per metro di fronte. "
                         "Come precisa il manuale di SSAP (par. 2.9), questa analisi non costituisce una "
                         "verifica agli stati limite secondo EC7/NTC2018.") + " "
                      + cmp.fs_format_note(self.o.decimal_comma),
                      italic=True, size=8.5)
        p.paragraph_format.space_after = Pt(8)
        for s in cmp.summary_sentences(self.scs, self.o.decimal_comma):
            self.bullet(s)
        fsd = next((s.fs_design for s in self.scs if s.fs_design), None)
        self.progress(None, tr("Grafici di sintesi"))
        self.figure(charts.fs_bars(self.scs, self.png("fs_bars.png"), fsd),
                    tr("Fattore di sicurezza minimo per scenario (LEM e SRM) e confronto con il Fs di riferimento "
                       "dell'analisi deficit/surplus"))
        multi = len(self.scs) > 1
        if self.o.summary_delta and multi and self.ref.fs_min:
            self.figure(charts.fs_delta(self.scs, self.ref, self.png("fs_delta.png")),
                        tr("Variazione percentuale del fattore di sicurezza rispetto allo scenario di riferimento"))
        if self.o.summary_matrix and multi:
            self.figure(charts.change_matrix_chart(self.scs, self.ref, cmp.change_matrix(self.ref, self.scs),
                                                   self.png("change_matrix.png")),
                        tr("Categorie di dati di input modificate in ciascuno scenario rispetto al riferimento, "
                           "con il Fs minimo ottenuto (per i parametri geotecnici si confrontano i valori "
                           "caratteristici, indipendentemente dalla riduzione NTC)"))
        self.figure(charts.section_compare(self.scs, self.png("section_compare.png")),
                    tr("Sovrapposizione delle superfici di scivolamento a Fs minimo dei diversi scenari"))
        self.figure(charts.fs_top10(self.scs, self.png("fs_top10.png"), fsd),
                    tr("Dispersione dei Fs delle 10 superfici critiche di ciascuno scenario "
                       "(il segmento orizzontale indica il minimo)"), width_cm=15)
        if self.o.summary_surfaces and any(sc.surf_fs is not None for sc in self.scs):
            self.surfaces_block(fsd)
        if self.o.summary_balance and any(sc.critical_balance() for sc in self.scs):
            self.figure(charts.forces_balance(self.scs, self.png("balance.png"), fsd),
                        tr("Forze resistenti (FTR) e agenti (FTA) lungo la superficie a Fs minimo e "
                           "bilancio di resistenza rispetto al Fs di riferimento (analisi deficit/surplus di SSAP)"))
        if self.o.summary_slide and any(sc.slips for sc in self.scs):
            self.slide_block()

    def surfaces_block(self, fsd):
        """Tutte le superfici generate da SSAP (fregs.tmp), non solo le 10 del report."""
        rows, missing = [], []
        for i, sc in enumerate(self.scs, 1):
            st = cmp.surfaces_stats(sc)
            if not st:
                missing.append(f"S{i}")
                continue
            below = "–" if st["below"] is None else \
                f"{st['below']} ({cmp.pct_text(st['below_pct'], self.o.decimal_comma)}%)"
            rows.append([f"S{i} – {sc.label}", str(sc.n_surfaces or "–"), str(st["n"]), self.fs(st["fs_min"]),
                         self.fs(st["p10"]), self.fs(st["median"]), below, self.n(st["balance_min"], 1)])
        self.table([tr("Scenario"), tr("Generate (report)"), tr("In fregs.tmp"), "Fs min", tr("Fs 10° perc."),
                    tr("Fs mediano"), tr("Fs < Fs rif."), tr("Bilancio min (kN/m)")], rows,
                   tr("Superfici registrate da SSAP nel file fregs.tmp"),
                   widths=[4.2, 1.7, 1.6, 1.4, 1.6, 1.6, 2.2, 2.2], size=8)
        text = tr("Il report di SSAP riporta solo le 10 superfici a Fs minimo; il file fregs.tmp contiene Fs e "
                  "bilancio di resistenza (FTR − Fs rif. · FTA, come nella tabella deficit) delle superfici che "
                  "SSAP vi registra, il cui numero può essere inferiore a quello delle superfici generate "
                  "dichiarato nel report. Statistiche calcolate dallo Scenario Manager sui soli record del "
                  "file. Bilancio negativo = deficit.")
        if missing:
            text += " " + tr("Scenari esclusi (fregs.tmp assente o non corrispondente all'analisi del report): "
                             "{elenco}.").format(elenco=", ".join(missing))
        p = self.para(text, italic=True, size=8.5)
        p.paragraph_format.space_after = Pt(8)
        self.figure(charts.fs_distribution(self.scs, self.png("fs_distribution.png"), fsd),
                    tr("Distribuzione cumulata dei Fs delle superfici registrate in fregs.tmp in ciascuno "
                       "scenario: la curva indica la percentuale di superfici con Fs minore o uguale al valore "
                       "in ascissa"))

    def slide_block(self):
        """Dimensioni della massa instabile delimitata dalla superficie a Fs minimo."""
        rows = []
        for i, sc in enumerate(self.scs, 1):
            m = sc.slide_metrics()
            rows.append([f"S{i} – {sc.label}", self.fs(sc.fs_min), self.n(m["weight"], 1), self.n(m["area"], 2),
                         self.n(m["length"], 2), self.n(m["depth"], 2),
                         f"{self.n(m['x_min'], 1)} … {self.n(m['x_max'], 1)}" if m["x_min"] is not None else "–"])
        self.table([tr("Scenario"), tr("Fs min"), tr("Peso W (kN/m)"), tr("Area (m²)"), tr("Lunghezza (m)"),
                    tr("Prof. max (m)"), tr("Estensione X (m)")], rows,
                   tr("Dimensioni della massa instabile delimitata dalla superficie a Fs minimo"),
                   widths=[5.0, 1.6, 2.1, 1.9, 2.0, 2.0, 2.4], size=8)
        self.para(tr("Elaborazioni dello Scenario Manager sulla superficie a Fs minimo del report SSAP. Peso: "
                     "somma dei pesi dei conci riportati da SSAP, per metro di larghezza del pendio. Area: area "
                     "della sezione compresa fra la superficie di scivolamento e la topografia (numericamente "
                     "uguale al volume per metro di larghezza, m³/m). Lunghezza: sviluppo della superficie di "
                     "scivolamento. Profondità: massima distanza verticale fra topografia e superficie."),
                  italic=True, size=8.5)
        if len(self.scs) > 1:
            self.figure(charts.slide_size(self.scs, self.png("slide_size.png")),
                        tr("Dimensioni della massa instabile per scenario"))

    def sec_input_compare(self):
        self.doc.add_heading(tr("4. Confronto dei dati di input"), 1)
        ref_i = self.scs.index(self.ref)
        self.text_block(tr("Nelle tabelle seguenti le celle evidenziate in giallo indicano i valori "
                           "che differiscono dallo scenario di riferimento S{i} («{ref}»).")
                        .format(i=ref_i + 1, ref=self.ref.label))
        ids = [f"S{i}" for i in range(1, len(self.scs) + 1)]
        # 4.1 parametri di calcolo
        self.doc.add_heading(tr("4.1 Parametri di ricerca e di calcolo"), 2)
        params = [sc.calc_params() for sc in self.scs]
        keys = list(params[0].keys())
        rows, hl = [], set()
        for ri, k in enumerate(keys):
            row = [tr(k)]
            for ci, pr in enumerate(params):
                row.append(self.t(pr[k]) or "–")
                if pr[k] != params[ref_i][k]:
                    hl.add((ri, ci + 1))
            rows.append(row)
        nsc = len(self.scs)
        w0 = 4.2
        wi = max(1.6, (17.0 - w0) / nsc)
        self.table([tr("Parametro")] + ids, rows, tr("Confronto dei parametri di ricerca e di calcolo"),
                   widths=[w0] + [wi] * nsc, size=7.5 if nsc > 4 else 8, highlight=hl,
                   bold_first_col=True)
        # 4.2 parametri geotecnici
        self.doc.add_heading(tr("4.2 Parametri geotecnici degli strati"), 2)
        if any(sc.ntc_reduction and sc.ntc_mode != "rock" for sc in self.scs):
            self.text_block(self.t(tr("Per gli scenari con riduzione NTC2018/EC7 attiva i valori riportati sono "
                                      "quelli di progetto, già ridotti con i coefficienti parziali "
                                      "(γφ = 1.25; γc = 1.25; γcu = 1.4), così come riportati nel report di SSAP.")))
        if any(sc.ntc_reduction and sc.ntc_mode == "rock" for sc in self.scs):
            self.text_block(self.t(tr("Negli scenari con riduzione NTC2018/EC7 «solo ammassi rocciosi» (opzione "
                                      "mantenuta per compatibilità con le versioni precedenti di SSAP) i terreni non sono ridotti; "
                                      "per gli ammassi rocciosi SSAP riduce i valori di c' e φ' equivalenti "
                                      "calcolati lungo la superficie (Manuale SSAP, p. 217).")))
        for st in cmp.all_strata(self.scs):
            used = cmp.used_params(self.scs, st)
            if not used:
                continue
            rows, hl = [], set()
            for ri, c in enumerate(used):
                ref_v = cmp.strata_value(self.ref, st, c)
                row = [tr(STRATA_LABELS[c])]
                for ci, sc in enumerate(self.scs):
                    v = cmp.strata_value(sc, st, c)
                    row.append(self.n(v, 2))
                    if (v or 0) != (ref_v or 0):
                        hl.add((ri, ci + 1))
                rows.append(row)
            self.table([tr("Parametro")] + ids, rows, tr("Strato {st} – parametri geotecnici").format(st=st),
                       widths=[3.0] + [max(1.6, 14.0 / nsc)] * nsc, size=8, highlight=hl,
                       bold_first_col=True)
        with_jrc = [(i, sc) for i, sc in enumerate(self.scs, 1) if sc.jrc is not None]
        if self.o.include_jrc and with_jrc:
            names = ", ".join(f"S{i}" for i, _ in with_jrc)
            same = all(cmp.same_jrc(with_jrc[0][1], sc) for _, sc in with_jrc)
            self.bullet(tr("Discontinuità per il criterio JRC (Barton-Bandis, 1991) presenti negli scenari {names}")
                        .format(names=names)
                        + (tr("; i dati sono gli stessi in tutti questi scenari") if same and len(with_jrc) > 1 else "")
                        + (tr(" (tabelle nelle schede dei singoli scenari).") if self.o.include_scenario_sheets
                           else "."))
        # 4.3 geometria
        self.doc.add_heading(tr("4.3 Geometria, falda e gestione degli acquiferi"), 2)
        geo_diff = [sc for sc in self.scs if not cmp.same_geometry(self.ref, sc)]
        wat_diff = [sc for sc in self.scs if not cmp.same_water(self.ref, sc)]
        if not geo_diff:
            self.bullet(tr("La geometria del pendio (superfici degli strati) è la stessa in tutti gli scenari."))
        else:
            self.bullet(tr("Geometria modificata rispetto al riferimento negli scenari:") + " "
                        + ", ".join(f"«{s.label}»" for s in geo_diff) + ".")
        if not wat_diff:
            self.bullet(tr("La superficie piezometrica è la stessa in tutti gli scenari."))
        else:
            self.bullet(tr("Superficie piezometrica modificata negli scenari:") + " "
                        + ", ".join(f"«{s.label}»" for s in wat_diff) + ".")
        if self.o.include_water and any(sc.water_table for sc in self.scs):
            self.water_table_block(ids, ref_i, bool(wat_diff))
        sub = 4
        if self.o.include_loads and any(sc.loads for sc in self.scs):
            self.doc.add_heading(tr("4.{sub} Sovraccarichi in superficie").format(sub=sub), 2)
            self.loads_compare_block(ids, ref_i)
            sub += 1
        if self._reinf_compare_on():
            self.doc.add_heading(tr("4.{sub} Interventi di stabilizzazione").format(sub=sub), 2)
            self.reinf_compare_block(ids, ref_i)
            sub += 1
        # elenco differenze
        self.doc.add_heading(tr("4.{sub} Variazioni rispetto allo scenario di riferimento").format(sub=sub), 2)
        for i, sc in enumerate(self.scs, 1):
            if sc is self.ref:
                continue
            diffs = cmp.differences(self.ref, sc, self.o.decimal_comma)
            p = self.para(tr("S{i} – {label}  (Fs = {fs}; rif. {fs_ref})").format(
                i=i, label=sc.label, fs=self.fs(sc.fs_min), fs_ref=self.fs(self.ref.fs_min)),
                bold=True, after=2)
            p.paragraph_format.keep_with_next = True
            if diffs:
                for d in diffs:
                    self.bullet(self.t(d))
            else:
                self.bullet(tr("Nessuna differenza nei dati di input riportati nel report."))

    def water_table_block(self, ids, ref_i, wat_diff):
        """Tabella dei parametri di falda/acquiferi e, se diverse, piezometriche a confronto."""
        params = [sc.water_params() for sc in self.scs]
        rows, hl = [], set()
        for ri, k in enumerate(params[0]):
            row = [tr(k)]
            for ci, pr in enumerate(params):
                row.append(self.t(pr[k]) or "–")
                if pr[k] != params[ref_i][k]:
                    hl.add((ri, ci + 1))
            rows.append(row)
        nsc = len(self.scs)
        w0 = 4.6
        self.table([tr("Parametro")] + ids, rows,
                   tr("Confronto della falda e dei parametri di gestione degli acquiferi"),
                   widths=[w0] + [max(1.6, (17.0 - w0) / nsc)] * nsc, size=7.5 if nsc > 4 else 8,
                   highlight=hl, bold_first_col=True)
        self.para(tr("Dissipazione: funzione di dissipazione superficiale della pressione dei fluidi di SSAP "
                     "(coefficienti A e K, pressione minima Uo,min). Filtrazione: effetto delle forze di "
                     "filtrazione legate al moto della falda."), italic=True, size=8.5)
        if wat_diff:
            self.figure(charts.water_compare(self.scs, self.png("water_cmp.png")),
                        tr("Superfici piezometriche dei diversi scenari a confronto"))

    def _reinf_compare_on(self):
        return self.o.include_reinf_compare and any(sc.has_reinforcement for sc in self.scs)

    def reinf_compare_block(self, ids, ref_i):
        """Palificate, tiranti e reti a confronto (solo le righe con almeno un valore)."""
        params = [sc.reinf_params() for sc in self.scs]
        keys = [k for k in params[0] if any(p[k] not in ("", "0") for p in params)]
        rows, hl = [], set()
        for ri, k in enumerate(keys):
            row = [tr(k)]
            for ci, pr in enumerate(params):
                row.append(self.t(pr[k]) or "–")
                if pr[k] != params[ref_i][k] and not k.startswith("Interazione"):
                    hl.add((ri, ci + 1))
            rows.append(row)
        nsc = len(self.scs)
        w0 = 5.2
        self.table([tr("Intervento")] + ids, rows, tr("Confronto degli interventi di stabilizzazione"),
                   widths=[w0] + [max(1.6, (17.0 - w0) / nsc)] * nsc, size=7.5 if nsc > 4 else 8,
                   highlight=hl, bold_first_col=True)
        self.para(tr("Interazione: SSAP segnala, nelle tabelle di interazione del report, che la superficie a "
                     "Fs minimo dello scenario interseca l'intervento; l'indicazione non quantifica il "
                     "contributo dell'intervento alla stabilità. Per tiranti e reti, lunghezze, inclinazioni e "
                     "resistenze sono riportati come intervallo minimo…massimo."),
                  italic=True, size=8.5)
        if any(sc.grids and sc.grids_crossed() for sc in self.scs):
            self.para(tr("Geosintetici attraversati: numero di geosintetici il cui tratto principale è "
                         "intersecato geometricamente dalla superficie a Fs minimo (controllo del programma, "
                         "indipendente dalla tabella di interazione di SSAP)."), italic=True, size=8.5)

    def loads_compare_block(self, ids, ref_i):
        """Sovraccarichi in superficie a confronto fra scenari."""
        params = [sc.load_params() for sc in self.scs]
        rows, hl = [], set()
        for ri, k in enumerate(params[0]):
            row = [tr(k)]
            for ci, pr in enumerate(params):
                row.append(self.t(pr[k]) or "–")
                if pr[k] != params[ref_i][k]:
                    hl.add((ri, ci + 1))
            rows.append(row)
        nsc = len(self.scs)
        w0 = 5.2
        self.table([tr("Parametro")] + ids, rows, tr("Confronto dei sovraccarichi in superficie"),
                   widths=[w0] + [max(1.6, (17.0 - w0) / nsc)] * nsc, size=7.5 if nsc > 4 else 8,
                   highlight=hl, bold_first_col=True)
        self.para(tr("q: intensità del carico distribuito (da q in X1 a q in X2, variazione lineare); α: inclinazione "
                     "del carico rispetto all'orizzontale (90° = verticale); risultante: (q1 + q2)/2 × (X2 − X1) "
                     "per metro di fronte."), italic=True, size=8.5)

    def _pore_on(self):
        return self.o.include_pore and any((sc.u_max or 0) > 0 for sc in self.scs)

    def _pile_compare_on(self):
        o = self.o
        return (o.include_piles and o.include_piles_compare and o.pile_quantities
                and sum(1 for sc in self.scs if sc.pile_envelope is not None) >= 2)

    def _has_detail(self):
        return (self.o.include_local_fs or self.o.include_hoek or self._pile_compare_on() or self._forces_on()
                or self._pore_on() or self._fsmap_delta_on())

    def _fsmap_delta_on(self):
        return (self.o.fs_map_delta and self.ref.fsmap_grid is not None
                and any(sc.fsmap_grid is not None for sc in self.scs if sc is not self.ref))

    def _num_list(self, vals):
        return "; ".join(self._lim_text(v) for v in vals)

    def _lim_text(self, v):
        """Valore della scala ΔFs senza zeri inutili (5 e non 5,00), con il separatore del report."""
        t = f"{v:g}"
        return t.replace(".", ",") if self.o.decimal_comma else t

    def fsmap_delta_block(self):
        """Mappe ΔFs locale (scenario − riferimento) per gli scenari con mappa confrontabile."""
        ref_i = self.scs.index(self.ref) + 1
        ok, skipped = [], []
        for i, sc in enumerate(self.scs, 1):
            if sc is self.ref:
                continue
            why = cmp.fsmap_mismatch(self.ref, sc)
            (skipped if why else ok).append((i, sc, why))
        self.para(tr("Mappe del Fs locale a confronto: differenza cella per cella fra la mappa dello scenario e "
                     "quella del riferimento S{r} («{ref}»), calcolata sui dati delle mappe di SSAP "
                     "(fsmap_final.tmp). In rosso le zone in cui il Fs locale è minore che nel riferimento, in blu "
                     "quelle in cui è maggiore; i valori sopra 10 sono limitati a 10 come nella scala di SSAP. "
                     "Il confronto è possibile solo fra mappe dello stesso tipo, con lo stesso quantile e sulla "
                     "stessa griglia.").format(r=ref_i, ref=self.ref.label), size=9.5)
        q = self.ref.fsmap_quantile
        if q is not None:
            self.para(tr("Che cosa rappresenta il valore di una cella. Ogni cella della mappa di SSAP riassume tutti i "
                         "valori di Fs locale registrati nella cella dalle superfici generate che la attraversano "
                         "(nella mappa LEM ogni superficie porta il proprio Fs globale). SSAP rappresenta il quantile "
                         "{q} di questi valori, cioè il valore sotto il quale cade una frazione {q} dei valori registrati "
                         "nella cella ({qp} su 100; Manuale SSAP, p. 228): con il quantile {q} il valore della cella è vicino al "
                         "più basso dei valori registrati.").format(
                          q=self._lim_text(q), qp=self._lim_text(round(q * 100, 4))), size=9.5)
        self.para(tr("Numero di superfici per cella e rumore della ricerca casuale. Il numero di valori registrati in "
                     "una cella dipende da quante superfici generate la attraversano e cambia molto da zona a zona: è "
                     "alto vicino alla zona critica, dove la ricerca di SSAP concentra le superfici, e basso in "
                     "profondità e ai margini della zona esplorata, dove una cella può essere attraversata da poche "
                     "superfici o da una sola. Con pochi valori il quantile coincide di fatto con il valore più basso "
                     "fra quelli registrati, e questo valore tende a scendere quando le superfici che attraversano la "
                     "cella aumentano. Poiché la ricerca delle superfici è casuale e in ogni scenario si concentra "
                     "attorno alla zona critica di quello scenario, la stessa cella può essere attraversata da un "
                     "numero di superfici molto diverso nei due scenari. Ne derivano due effetti, indipendenti dalle "
                     "modifiche fra gli scenari: dove lo scenario ha molte più superfici del riferimento la "
                     "differenza tende a essere negativa (rossa); dove entrambe le mappe hanno poche superfici la "
                     "differenza può cambiare segno da una cella all'altra (rumore). Le differenze estese e vicine "
                     "alla modifica introdotta o alle superfici a Fs minimo sono quelle che si leggono con maggiore "
                     "sicurezza."), size=9.5)
        mode = self.o.fs_map_delta_scale if self.o.fs_map_delta_scale in ("common", "single", "both") else "common"
        lim = charts.fsmap_delta_common_limit(self.scs, self.ref) if mode != "single" else None
        if mode == "single" or lim is None:
            self.para(tr("Scala dei colori adattata a ciascuna mappa (±98° percentile delle differenze): i colori "
                         "di mappe diverse non sono confrontabili fra loro; leggere sempre il valore della scala."),
                      size=9.5)
        elif mode == "common":
            self.para(tr("Scala dei colori comune a tutte le mappe, ±{l}: lo stesso colore indica la stessa "
                         "differenza di Fs locale in tutti gli scenari.").format(l=self._lim_text(lim)), size=9.5)
        else:
            self.para(tr("Per ogni scenario sono riportate due mappe: con la scala comune a tutte le mappe (±{l}), "
                         "per confrontare gli scenari fra loro, e con la scala adattata alla singola mappa, che "
                         "mette in evidenza le differenze minori.").format(l=self._lim_text(lim)), size=9.5)
        filt = bool(self.o.fs_map_delta_filter)
        n_min = max(1, int(self.o.fs_map_delta_min_samples or charts.FSMAP_MIN_SAMPLES))
        if filt and ok:
            self.para(tr("Mappe ΔFs filtrate. Per ogni scenario è riportata anche la mappa ΔFs limitata alle celle "
                         "con almeno {n} campioni in entrambe le mappe, cioè alle celle attraversate da un numero "
                         "sufficiente di superfici generate; le altre celle restano senza colore. Il numero di "
                         "campioni di una cella è il numero di valori registrati da SSAP nel file fsmap.tmp che "
                         "cadono nella cella (elaborazione dello Scenario Manager: il contenuto del file non è "
                         "documentato nel manuale di SSAP). La soglia di {n} campioni è scelta dall'utente e non "
                         "viene da SSAP: il filtro riduce il rumore della ricerca casuale ma non lo elimina, e lascia "
                         "fuori una parte del pendio. La scala dei colori è la stessa della mappa completa.").format(
                n=n_min), size=9.5)
        no_filter = []
        for i, sc, _w in ok:
            self.progress(None, tr("Mappa ΔFs S{i}").format(i=i))
            cap = tr("S{i} – differenza del Fs locale rispetto al riferimento S{r} ({tipo}, quantile {q})").format(
                i=i, r=ref_i, tipo=sc.fsmap_type, q=sc.fsmap_quantile)
            title = tr("S{i} − S{r}: differenza del Fs locale").format(i=i, r=ref_i)
            if mode != "single" and lim is not None:
                self.figure(charts.fs_local_delta(sc, self.ref, self.png(f"fsmap_delta_{i}.png"), title,
                                                  lim=lim, common=True),
                            cap + (" – " + tr("scala comune") if mode == "both" else ""))
            if mode != "common" or lim is None:
                self.figure(charts.fs_local_delta(sc, self.ref, self.png(f"fsmap_delta_{i}_single.png"), title),
                            cap + (" – " + tr("scala adattata alla mappa") if mode == "both" else ""))
            if filt:
                self.progress(None, tr("Campioni per cella S{i} (fsmap.tmp)").format(i=i))
                why = charts.fsmap_samples_why(sc, self.ref)
                if why:
                    no_filter.append((i, sc, why))
                    continue
                common = mode != "single" and lim is not None
                self.figure(charts.fs_local_delta(
                    sc, self.ref, self.png(f"fsmap_delta_{i}_min{n_min}.png"),
                    tr("S{i} − S{r}: differenza del Fs locale, celle con almeno {n} campioni").format(
                        i=i, r=ref_i, n=n_min),
                    lim=lim if common else None, common=common, min_samples=n_min),
                    cap + " – " + tr("solo celle con almeno {n} campioni in entrambe le mappe").format(n=n_min))
        if ok:
            rows = []
            for i, sc, _w in ok:
                c = charts.fsmap_delta_counts(sc, self.ref, n_min if filt else None)
                pc = lambda k: f"{c[k]} ({cmp.pct_text(c[k] / c['compared'] * 100 if c['compared'] else None, self.o.decimal_comma)}%)"
                row = [f"S{i} − S{ref_i}", str(c["compared"]), pc("sat_any"), pc("sat_both"), pc("filled"),
                       str(c["excluded"])]
                if filt:
                    row.append(pc("few") if c.get("few") is not None else "–")
                rows.append(row)
            head = [tr("Mappa"), tr("Celle confrontate"), tr("Saturate (> 10) in almeno una mappa"),
                    tr("Saturate in entrambe (ΔFs = 0)"), tr("Con valore stimato dal programma"),
                    tr("Escluse (valore in una sola mappa)")]
            widths = [2.4, 2.4, 3.2, 3.0, 3.0, 3.0]
            if filt:
                head.append(tr("Con meno di {n} campioni in almeno una mappa (escluse dalla mappa filtrata)").format(
                    n=n_min))
                widths = [2.0, 2.0, 2.6, 2.5, 2.5, 2.4, 2.8]
            self.table(head, rows, tr("Trattamento dei dati delle mappe ΔFs"), widths=widths, size=8)
            self.para(tr("Elaborazione dello Scenario Manager. Saturate: celle con Fs locale maggiore di 10 (anche il "
                         "valore 50 che SSAP scrive dove non c'è rottura), limitato a 10 come nella scala di SSAP; "
                         "se la cella è saturata in entrambe le mappe la differenza vale 0 anche quando i valori "
                         "originali sono diversi. Valore stimato: cella vuota isolata in una delle due mappe, riempita "
                         "con la media delle celle vicine. Le percentuali sono riferite alle celle confrontate."),
                      italic=True, size=8.5)
        for i, sc, why in skipped:
            self.bullet(tr("S{i} – {label}: mappa ΔFs non calcolata ({motivo}).").format(
                i=i, label=sc.label, motivo=why))
        for i, sc, why in no_filter:
            self.bullet(tr("S{i} – {label}: mappa ΔFs filtrata non calcolata ({motivo}).").format(
                i=i, label=sc.label, motivo=why))

    def _forces_on(self):
        return self.o.include_forces and any(cmp.force_checks(sc) for sc in self.scs)

    def sec_detail_compare(self):
        if not self._has_detail():
            return
        self.doc.add_heading(tr("5. Confronto dei risultati di dettaglio"), 1)
        if self.o.include_local_fs and any(sc.forces is not None for sc in self.scs):
            self.progress(None, tr("Grafico Fs locale"))
            self.figure(charts.local_fs(self.scs, self.png("local_fs.png")),
                        tr("Fattore di sicurezza locale (qFEM e p-qPATH) lungo la superficie critica "
                           "di ciascuno scenario"))
        if self._forces_on():
            rows, fills = [], {}
            for i, sc in enumerate(self.scs, 1):
                c = cmp.force_checks(sc)
                if not c:
                    continue
                ri = len(rows)
                rows.append([f"S{i} – {sc.label}", str(c["n"]), self.n(c["rho_max"], 3),
                             f"{c['rho_over']} ({self.n(c['rho_pct'], 0)}%)",
                             f"{c['thrust_out']} ({self.n(c['thrust_pct'], 0)}%)",
                             f"{c['tension']} ({self.n(c['tension_pct'], 0)}%)"])
                fills[(ri, 3)] = KO_FILL if c["rho_over"] else OK_FILL
                fills[(ri, 4)] = KO_FILL if c["thrust_out"] else OK_FILL
            self.table([tr("Scenario"), tr("Verticali"), "ρ max", "ρ > 1", tr("Linea di spinta fuori"),
                        tr("E < 0 (trazione)")], rows,
                       tr("Controllo della soluzione sulla superficie a Fs minimo (forze interconcio)"),
                       widths=[5.4, 1.8, 1.6, 2.4, 2.8, 2.6], fills=fills)
            p = self.para(tr("ρ(x) = Fs / Fsv(x): rapporto fra il Fs globale e il Fs della verticale interconcio; "
                             "secondo il manuale di SSAP (par. 2.10.2) dovrebbe restare minore di 1, ma il criterio "
                             "può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo. "
                             "Linea di spinta fuori: verticali in cui il punto di applicazione delle forze "
                             "interconcio è fuori dalla massa scivolante. Percentuali riferite alle verticali "
                             "interne della superficie."), italic=True, size=8.5)
            p.paragraph_format.space_after = Pt(8)
        if self._fsmap_delta_on():
            self.fsmap_delta_block()
        if self._pore_on():
            self.figure(charts.pore_pressure(self.scs, self.png("pore.png")),
                        tr("Pressione dei pori U alla base dei conci lungo la superficie critica "
                           "(scenari con U > 0)"))
        if self.o.include_hoek:
            strata = sorted({k for sc in self.scs for k in sc.hoek})
            for st in strata:
                self.figure(charts.hoek_curves(self.scs, st, self.png(f"hoek_{st}.png")),
                            tr("Strato {st} – inviluppo di rottura non lineare Hoek et al. (2002) e "
                               "angolo di attrito equivalente").format(st=st), width_cm=16)
        if self._pile_compare_on():
            self.progress(None, tr("Confronto palificate"))
            path = charts.pile_envelopes_compare(self.scs, self.png("piles_cmp.png"), self.o.pile_quantities,
                                                 log=self.o.pile_log)
            if path:
                names = ", ".join(f"S{i}" for i, sc in enumerate(self.scs, 1) if sc.pile_envelope is not None)
                self.figure(path, tr("Palificate – inviluppi SSAP a confronto in funzione della profondità H "
                                     "(scenari {names})").format(names=names), width_cm=16)

    def forces_sheet(self, sc, i):
        """Scheda: diagramma delle forze interconcio e controllo della soluzione."""
        self.figure(charts.interslice_forces(sc, self.png(f"forces_{i}.png")),
                    tr("S{i} – superficie a Fs minimo con linea di spinta, forze interconcio E(x) e T(x) "
                       "e coefficiente ρ(x) (tabella «Diagramma delle forze» di SSAP)").format(i=i),
                    width_cm=15)
        c = cmp.force_checks(sc)
        if c["rho_over"]:
            msg = tr("ρ(x) massimo = {r}; ρ(x) > 1 su {k} verticali su {n} ({p}%).").format(
                r=self.n(c["rho_max"], 3), k=c["rho_over"], n=c["n"], p=self.n(c["rho_pct"], 0))
        else:
            msg = tr("ρ(x) massimo = {r}: minore di 1 su tutte le verticali.").format(r=self.n(c["rho_max"], 3))
        if c["thrust_out"]:
            msg += " " + tr("La linea di spinta esce dalla massa scivolante su {k} verticali.").format(k=c["thrust_out"])
        else:
            msg += " " + tr("La linea di spinta resta dentro la massa scivolante.")
        if c["tension"]:
            msg += " " + tr("Forze interconcio di trazione (E < 0) su {k} verticali.").format(k=c["tension"])
        self.para(msg, size=9)

    def sec_sheets(self, chap):
        self.doc.add_heading(tr("{chap}. Schede dei singoli scenari").format(chap=chap), 1)
        total = len(self.scs)
        for i, sc in enumerate(self.scs, 1):
            self.progress(None, tr("Scheda scenario {i}/{total}: {label}").format(i=i, total=total, label=sc.label))
            if i > 1:
                self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            self.doc.add_heading(f"{chap}.{i} S{i} – {sc.label}", 2)
            if sc.note.strip():
                self.text_block(sc.note)
            info = [
                ["Cartella", sc.folder_name], ["Report SSAP", os.path.basename(sc.report_path)],
                ["File modello", sc.model_file or "–"], ["Data analisi", sc.date or "–"],
                ["Motore di ricerca", sc.engine_full or "–"], ["Metodo di calcolo", sc.method or "–"],
                ["Superfici generate", str(sc.n_surfaces or "–")],
                ["Kh / Kv", f"{self.n(sc.kh, 4)} / {self.n(sc.kv, 4)}"],
                ["Riduzione NTC2018/EC7", sc.ntc_label()],
                ["Falda", self.water_text(sc)],
                ["Fs minimo (LEM)", self.fs(sc.fs_min)], ["λ", self.n(sc.lambda_min, 4)],
                ["Fs minimo (SRM)", self.fs(sc.fs_srm)],
                ["Esito analisi", tv(sc.outcome) or "–"],
            ]
            if sc.has_reinforcement:
                info.insert(10, ["Interventi", self.reinf_text(sc)])
            if sc.loads:
                info.insert(10, ["Sovraccarichi", self.loads_text(sc)])
            if sc.jrc is not None:
                info.insert(10, ["Discontinuità JRC", tr("{n} famiglie (strati {strata})").format(
                    n=len(sc.jrc), strata=", ".join(str(s) for s in sorted(set(sc.jrc["strato"]))))])
            if sc.anomalies is not None:
                info.append(["Anomalie di calcolo", str(sc.anomalies)])
            info = [[tr(k), v] for k, v in info]
            self.table([tr("Voce"), tr("Valore")], info, tr("S{i} – dati principali").format(i=i),
                       widths=[5.0, 12.0], size=8.5, bold_first_col=True, left_cols=(1,))
            if sc.surfaces:
                drawn = self.o.reinf_on_section and (sc.anchors or sc.meshes or sc.grids)
                self.figure(charts.section_scenario(sc, self.png(f"sec_{i}.png"), f"S{i} – {sc.label}",
                                                    reinf=self.o.reinf_on_section, loads=self.o.loads_on_section),
                            tr("S{i} – sezione del pendio con le 10 superfici a minor Fs").format(i=i)
                            + (tr(" e gli interventi di stabilizzazione") if drawn else "")
                            + (tr("; Q = sovraccarichi in superficie") if sc.loads and self.o.loads_on_section else ""))
                if self.o.reinf_zoom and (sc.anchors or sc.meshes or sc.grids):
                    self.figure(charts.section_scenario(sc, self.png(f"sec_zoom_{i}.png"),
                                                        tr("S{i} – {label}: zona degli interventi")
                                                        .format(i=i, label=sc.label), zoom=True,
                                                        loads=self.o.loads_on_section),
                                tr("S{i} – dettaglio della zona degli interventi (T = tiranti, tratto spesso "
                                   "cementato; R = reti in aderenza; P = palificate)").format(i=i)
                                + (tr(" G = geosintetici (terre armate), tratteggio = risvolti.") if sc.grids else ""))
            if self.o.include_jrc and sc.jrc is not None:
                rows = [[str(int(r[0]))] + [self.n(v, 2) for v in r[1:]]
                        for r in sc.jrc[JRC_COLS].itertuples(index=False)]
                self.table([tr(x) for x in JRC_LABELS], rows,
                           tr("S{i} – discontinuità per il criterio JRC (Barton-Bandis, 1991)").format(i=i),
                           widths=[1.4, 1.5, 1.9, 1.6, 1.6, 1.6, 1.6, 1.6, 2.6], size=8, first_col_left=False)
            if self.o.include_top10 and sc.slips:
                rows = []
                for s in sc.slips:
                    xs = [p[0] for p in s.points]
                    rows.append([str(s.n), self.fs(s.fs), self.n(s.lam, 4),
                                 self.n(min(xs), 2), self.n(max(xs), 2), str(len(s.points))])
                self.table(["N.", "Fs", "λ", tr("X iniziale (m)"), tr("X finale (m)"), tr("Nodi")], rows,
                           tr("S{i} – le 10 superfici con Fs minore").format(i=i),
                           widths=[1.2, 2.2, 2.2, 3.4, 2.4, 1.6], first_col_left=False)
            if self.o.include_deficit and sc.deficit is not None:
                rows, fills = [], {}
                for ri, r in enumerate(sc.deficit.itertuples()):
                    rows.append([str(r.n), self.fs(r.fs), self.n(r.ftr, 1), self.n(r.fta, 1),
                                 self.n(r.bilancio, 1), tv(r.esito)])
                    fills[(ri, 5)] = OK_FILL if r.esito.lower().startswith("surplus") else KO_FILL
                self.table(["N.", "Fs", "FTR (kN/m)", "FTA (kN/m)", tr("Bilancio (kN/m)"), tr("Esito")], rows,
                           tr("S{i} – analisi del deficit/surplus di resistenza rispetto al "
                              "Fs di riferimento = {fs}").format(i=i, fs=self.n(sc.fs_design, 2)),
                           widths=[1.2, 2.0, 2.6, 2.6, 2.8, 2.4], first_col_left=False, fills=fills)
            if self.o.include_shear and sc.shear is not None:
                self.figure(charts.shear_profile(sc, self.png(f"shear_{i}.png")),
                            tr("S{i} – sforzi di taglio agenti e resistenti lungo la superficie critica").format(i=i))
            if self.o.include_forces and cmp.force_checks(sc):
                self.forces_sheet(sc, i)
            if self.o.summary_surfaces and sc.surf_below:
                self.figure(charts.surfaces_below(sc, self.png(f"below_{i}.png")),
                            tr("S{i} – superfici generate da SSAP con Fs inferiore al Fs di riferimento "
                               "(file fregs.tmp), colorate per Fs").format(i=i))
            if self.o.include_fluid_map and ((self.o.fluid_map_redraw and sc.fluid_grid is not None)
                                             or (self.o.fluid_map_ssap and sc.fluid_map)):
                self.fluid_block(sc, i)
            if self.o.include_piles and sc.piles:
                self.piles_block(sc, i)
            if self.o.include_anchors and sc.anchors:
                self.anchors_block(sc, i)
            if self.o.include_meshes and sc.meshes:
                self.meshes_block(sc, i)
            if self.o.include_grids and sc.grids:
                self.grids_block(sc, i)
            if self.o.include_loads and sc.loads:
                self.loads_block(sc, i)
            if self.o.fs_map_redraw and sc.fsmap_grid is not None:
                self.progress(None, tr("Mappa Fs locale S{i}").format(i=i))
                self.figure(charts.fs_local_map(sc, self.png(f"fsmap_{i}.png"), f"S{i} – {sc.label}"),
                            tr("S{i} – mappa {tipo} locale ridisegnata dai dati di SSAP (fsmap_final.tmp; ultima "
                               "mappa calcolata: {metodo}, quantile {q}; scala e colori di SSAP, schiariti)").format(
                                i=i, tipo="OSR" if sc.fsmap_type == "OSR" else tr("del Fs"),
                                metodo=sc.fsmap_method or sc.fsmap_type, q=sc.fsmap_quantile))
            if self.o.fs_map_contours and sc.fsmap_grid is not None:
                self.figure(charts.fs_local_contours(sc, self.png(f"fsmap_iso_{i}.png"), f"S{i} – {sc.label}"),
                            tr("S{i} – mappa {tipo} locale a curve di livello, dai dati di SSAP (fsmap_final.tmp; "
                               "{metodo}, quantile {q}; curve ai valori fissi {liv}, uguali in tutti gli scenari)").format(
                                i=i, tipo="OSR" if sc.fsmap_type == "OSR" else tr("del Fs"),
                                metodo=sc.fsmap_method or sc.fsmap_type, q=sc.fsmap_quantile,
                                liv=self._num_list(charts.FSMAP_ISO_LEVELS)))
            maps = [(k, sc.fs_maps[k]) for k in self.o.fs_maps if k in sc.fs_maps]
            if maps:
                self.maps_grid(sc, i, maps)

    def water_text(self, sc):
        if not sc.water_table:
            return tr("Assente")
        t = tr("Presente")
        if sc.filtration_on:
            t += tr(", effetto di filtrazione attivo") + (f" ({sc.filtration_method})" if sc.filtration_method else "")
        else:
            t += tr(", effetto di filtrazione non considerato")
        if sc.u_max is not None:
            t += tr("; U max sulla superficie critica = {u} kPa").format(u=self.n(sc.u_max, 1))
        return t

    def fluid_block(self, sc, i):
        """Mappa delle pressioni dei fluidi: ridisegnata dai dati SSAP e/o mappa originale di SSAP."""
        self.progress(None, tr("Mappa pressioni fluidi S{i}").format(i=i))
        if sc.fluid_grid is not None and self.o.fluid_map_redraw:
            try:
                self.figure(charts.fluid_map(sc, self.png(f"fluid_{i}.png"), f"S{i} – {sc.label}"),
                            tr("S{i} – pressioni dei fluidi Uo nel pendio (dati SSAP fluidmap_final.tmp; "
                               "le celle vuote fra punti di calcolo vicini sono interpolate)").format(i=i))
            except Exception as exc:  # noqa: BLE001
                self.para(tr("Mappa delle pressioni dei fluidi non disegnata: {e}").format(e=exc),
                          italic=True, size=8.5)
        if sc.fluid_map and self.o.fluid_map_ssap:
            try:
                png = charts.pdf_to_png(sc.fluid_map, self.png(f"fluidmap_ssap_{i}.png"))
                self.figure(png, tr("S{i} – mappa delle pressioni dei fluidi Uo prodotta da SSAP "
                                    "(fluid_map_local.pdf)").format(i=i), width_cm=12.5)
            except Exception as exc:  # noqa: BLE001
                self.para(tr("Mappa pressioni fluidi SSAP non convertita: {e}").format(e=exc), italic=True, size=8.5)

    def piles_block(self, sc, i):
        o = self.o
        self.progress(None, tr("Palificate S{i}").format(i=i))
        self.doc.add_heading(tr("S{i} – Palificate").format(i=i), 3)
        if sc.pile_method:
            self.para(tr("Metodo di calcolo adottato da SSAP: {m}.").format(m=sc.pile_method), size=9.5)
        rows = [[str(p["n"]), self.n(p["x"], 2), self.n(p["y"], 2), self.n(p["L"], 2), self.n(p["D"], 2),
                 self.n(p["D1"], 2), self.n(p["D2"], 2), self.n(p["fNTC"], 2)] for p in sc.piles]
        self.table(["N.", tr("X testa (m)"), tr("Y testa (m)"), "L (m)", "D (m)", tr("Interasse D1 (m)"),
                    tr("Apertura D2 (m)"), "fNTC (-)"], rows, tr("S{i} – palificate presenti nel modello").format(i=i),
                   widths=[1.0, 2.2, 2.2, 1.6, 1.6, 2.6, 2.6, 1.8], first_col_left=False)
        for r in sc.pile_results:
            if r["text"]:
                txt = tv(r["text"])
                txt = txt[:1].upper() + txt[1:].lower() if txt == r["text"] else txt
                txt = txt.replace(" fs ", " Fs ")
                self.bullet(tr("Palificata N.{n} – {txt}.").format(n=r["n"], txt=txt.rstrip(".")))
            if r["values"]:
                vals = [[tv(lab), v.replace(".", ",") if o.decimal_comma and cmp_is_num(v) else tv(v)]
                        for lab, v in r["values"]]
                self.table([tr("Grandezza (report SSAP)"), tr("Valore")], vals,
                           tr("S{i} – palificata N.{n}: azioni e reazioni sulla superficie a Fs minimo")
                           .format(i=i, n=r["n"]),
                           widths=[13.5, 3.5], size=8, left_cols=(0,))
        keys = [k for k in o.pile_quantities if k in PILE_QUANTITIES]
        if not keys or (sc.pile_points is None and sc.pile_envelope is None):
            return
        path = charts.pile_envelopes(sc, self.png(f"piles_{i}.png"), keys, show_points=o.pile_points,
                                     log=o.pile_log)
        if path:
            n = 0 if sc.pile_points is None else len(sc.pile_points)
            self.figure(path, tr("S{i} – palificate: grandezze mobilitate in funzione della profondità H di "
                                 "intersezione delle superfici generate").format(i=i)
                        + (tr(" ({n} intersezioni)").format(n=n) if n else ""))
            self.para(tr("Ogni punto è l'intersezione tra una superficie generata e la palificata. Per Fpmob*, "
                         "alphaM*, Qzmin* (forza mobilitata in testa al palo) e Qzmax* (forza mobilitata alla "
                         "profondità H) il valore di progetto si legge sull'inviluppo superiore; per Fs "
                         "sull'inviluppo inferiore (Manuale SSAP, par. 2.4.5.3)."), italic=True, size=8.5)
        if o.pile_table and sc.pile_envelope is not None:
            self.pile_env_table(sc, i, keys)

    def pile_env_table(self, sc, i, keys):
        import numpy as np
        env = sc.pile_envelope
        keys = [k for k in keys if k in env]
        if not keys:
            return
        step = self.o.pile_step if self.o.pile_step and self.o.pile_step > 0 else 0.5
        h0, h1 = float(env["H"].min()), float(env["H"].max())
        hs = list(np.arange(np.ceil(h0 / step) * step, h1 + 1e-9, step))
        hs = sorted({round(h0, 3), *[round(h, 3) for h in hs], round(h1, 3)})
        rows = []
        for h in hs:
            row = [self.n(h, 2)]
            for k in keys:
                e = env[["H", k]].dropna()
                v = float(np.interp(h, e["H"], e[k]))
                row.append(self.fs(v) if k == "Fs" else self.n(v, 3 if k == "alphaM" else 1))
            rows.append(row)
        head = ["H (m)"] + [tr(PILE_QUANTITIES[k][2]) for k in keys]
        w = 17.0 / len(head)
        self.table(head, rows, tr("S{i} – valori degli inviluppi SSAP delle palificate (passo {step} m, "
                                  "interpolati dai nodi spline; Fs: inviluppo inferiore)")
                   .format(i=i, step=self.n(step, 2)),
                   widths=[w] * len(head), size=8, first_col_left=False)

    def reinf_text(self, sc):
        def plural(n, one, many):
            return tr(one if n == 1 else many).format(n=n)
        parts = []
        if sc.piles:
            parts.append(plural(len(sc.piles), "{n} palificata", "{n} palificate"))
        if sc.anchors:
            parts.append(plural(len(sc.anchors), "{n} tirante", "{n} tiranti")
                         + (f" ({tv(sc.anchor_type).lower()})" if sc.anchor_type else ""))
        if sc.meshes:
            parts.append(plural(len(sc.meshes), "{n} rete in aderenza (wiremesh)",
                                "{n} reti in aderenza (wiremesh)"))
        if sc.grids:
            parts.append(plural(len(sc.grids), "{n} geosintetico (terra armata)", "{n} geosintetici (terra armata)"))
        hit = [tr(k) for items, flag, k in ((sc.piles, sc.piles_hit, "palificate"),
                                            (sc.anchors, sc.anchors_hit, "tiranti"),
                                            (sc.meshes, sc.meshes_hit, "reti"),
                                            (sc.grids, sc.grids_hit, "geosintetici")) if items and flag]
        return ", ".join(parts) + (tr("; superficie a Fs minimo in interazione con: ") + ", ".join(hit) if hit
                                   else tr("; nessuna interazione con la superficie a Fs minimo"))

    def loads_text(self, sc):
        parts = []
        for ld in sc.loads:
            q = self.n(ld["q1"], 1) if ld["q1"] == ld["q2"] else f"{self.n(ld['q1'], 1)}–{self.n(ld['q2'], 1)}"
            parts.append(tr("Q{n}: {q} kPa da X = {x1} a {x2} m, α = {a}°").format(
                n=ld["n"], q=q, x1=self.n(ld["x1"], 2), x2=self.n(ld["x2"], 2), a=self.n(ld["alpha"], 0)))
        return "; ".join(parts)

    def loads_block(self, sc, i):
        """Sovraccarichi in superficie (TABELLA SOVRACCARICHI IN SUPERFICIE del report SSAP)."""
        self.progress(None, tr("Sovraccarichi S{i}").format(i=i))
        self.doc.add_heading(tr("S{i} – Sovraccarichi in superficie").format(i=i), 3)
        tot = sum(sc.load_resultant(ld) for ld in sc.loads)
        msg = ("{n} zona di carico; risultante complessiva {t} kN/m per metro di fronte." if len(sc.loads) == 1
               else "{n} zone di carico; risultante complessiva {t} kN/m per metro di fronte.")
        self.para(tr(msg).format(n=len(sc.loads), t=self.n(tot, 1)), size=9.5)
        rows = [["Q" + str(ld["n"]), self.n(ld["x1"], 2), self.n(ld["x2"], 2), self.n(ld["q1"], 2),
                 self.n(ld["q2"], 2), self.n(ld["alpha"], 1), self.n(ld["wsh1"], 2), self.n(ld["wsh2"], 2),
                 self.n(ld["wsv1"], 2), self.n(ld["wsv2"], 2)] for ld in sc.loads]
        self.table([tr(x) for x in LOAD_LABELS], rows,
                   tr("S{i} – sovraccarichi in superficie presenti nel modello").format(i=i),
                   widths=[1.0, 1.6, 1.6, 1.8, 1.8, 1.3, 1.9, 1.9, 1.9, 1.9], size=8, first_col_left=False)
        self.para(tr("X1, X2: estremi della zona di carico; q: carico distribuito agli estremi (kPa), con "
                     "variazione lineare; α: inclinazione del carico rispetto all'orizzontale (90° = verticale); "
                     "WsH, WsV: componenti orizzontale e verticale della forza unitaria agli estremi calcolate da "
                     "SSAP (Manuale SSAP, par. 3.4.2)."), italic=True, size=8)

    def interaction_block(self, res, caption, ncol_int=("NTir", "Tipo", "N", "No.", "NRete", "NWrm", "Ngrid", "NGrid")):
        """Messaggio e tabella "RISULTATI INTERAZIONI ..." del report SSAP."""
        if not res:
            return
        if res.get("text"):
            self.bullet(self.t(tv(res["text"]).rstrip(".") + "."))
        df = res.get("table")
        if df is None or df.empty:
            return
        cols = list(df.columns)
        rows = []
        for r in df.itertuples(index=False):
            rows.append([("–" if v is None or v != v else
                          str(int(v)) if c in ncol_int else self._fmt_auto(v, 3)) for c, v in zip(cols, r)])
        self.table(cols, rows, caption, size=7.5 if len(cols) > 9 else 8, first_col_left=False)
        legend = res.get("legend") or {}
        notes = [f"{c}: {tv(legend[c])}" for c in cols if c in legend]
        if notes:
            self.para("; ".join(notes) + ".", italic=True, size=8)

    def anchors_block(self, sc, i):
        self.progress(None, tr("Tiranti S{i}").format(i=i))
        self.doc.add_heading(tr("S{i} – Tiranti e ancoraggi").format(i=i), 3)
        sets = [("Tipo", sc.anchor_type), ("distribuzione della forza resistente", sc.anchor_distribution),
                ("calcolo automatico della mobilizzazione", sc.anchor_auto)]
        txt = "; ".join(f"{tr(k)}: {tv(v).lower() if j else tv(v)}" for j, (k, v) in enumerate(sets) if v)
        if txt:
            self.para(txt + ".", size=9.5)
        rows = [[str(a["n"]), self.n(a["x"], 2), self.n(a["y"], 2), self.n(a["beta"], 1), self.n(a["L"], 2),
                 self.n(a["T"], 1), self.n(a["Lc"], 0), self.n(a["K"], 2)] for a in sc.anchors]
        self.table([tr(x) for x in ANCHOR_LABELS], rows,
                   tr("S{i} – tiranti/ancoraggi presenti nel modello").format(i=i),
                   widths=[1.0, 2.2, 2.2, 1.6, 1.6, 2.6, 2.6, 1.6], first_col_left=False)
        self.para(tr("β: inclinazione rispetto all'orizzontale; T: tensione di progetto per metro di fronte; "
                     "L cementata: percentuale della lunghezza con fondazione cementata; K: coefficiente di "
                     "riduzione della forza in testa all'ancoraggio."), italic=True, size=8)
        self.interaction_block(sc.anchor_results,
                               tr("S{i} – interazioni dei tiranti con la superficie a Fs minimo (report SSAP)")
                               .format(i=i))

    def meshes_block(self, sc, i):
        self.progress(None, tr("Reti in aderenza S{i}").format(i=i))
        self.doc.add_heading(tr("S{i} – Reti in aderenza (wiremesh)").format(i=i), 3)
        rows = [[str(m["n"]), self.n(m["x1"], 2), self.n(m["x2"], 2), self.n(m["Tr"], 1), self.n(m["alpha"], 2),
                 self.n(m["epsR"], 3), self.n(m["FsT"], 2), self.n(m["Trt"], 1), self.n(m["epsRt"], 3)]
                for m in sc.meshes]
        self.table([tr(x) for x in MESH_LABELS], rows,
                   tr("S{i} – reti in aderenza ancorate presenti nel modello").format(i=i),
                   widths=[1.0, 1.9, 1.9, 1.9, 1.9, 1.7, 1.7, 1.9, 1.7], first_col_left=False)
        self.para(tr("Tr: resistenza limite a trazione della rete; α mob.: coefficiente di mobilizzazione della "
                     "resistenza a trazione; εR: deformazione limite a trazione; FsT: Fs di progetto della "
                     "resistenza allo sfilamento dei rinforzi di fissaggio; Trt, εRt: resistenza e deformazione "
                     "limite trasversali (Manuale SSAP, par. 2.4.6)."), italic=True, size=8)
        self.interaction_block(sc.mesh_results,
                               tr("S{i} – interazioni delle reti con la superficie a Fs minimo (report SSAP)")
                               .format(i=i))

    def grids_block(self, sc, i):
        """Terre armate: geosintetici/geogriglie (TABELLA GEOSINTETICI e interazioni del report SSAP)."""
        self.progress(None, tr("Terre armate S{i}").format(i=i))
        self.doc.add_heading(tr("S{i} – Terre armate: geosintetici e geogriglie").format(i=i), 3)
        g = sc.grids
        txt = tr("{n} livelli di rinforzo, teste da Y = {y0} a {y1} m; resistenza di progetto complessiva "
                 "ΣT = {t} kN/m").format(n=len(g), y0=self.n(min(r["y"] for r in g), 2),
                                         y1=self.n(max(r["y"] for r in g), 2), t=self.n(sum(r["T"] for r in g), 1))
        if sc.grid_auto:
            txt += "; " + tr("procedura automatica di mobilizzazione della forza: {v}").format(v=tv(sc.grid_auto).lower())
        self.para(txt + ".", size=9.5)
        rows = [[str(r["n"]), self.n(r["x"], 2), self.n(r["y"], 2), self.n(r["L"], 2), self.n(r["T"], 1),
                 self.n(r["fb"], 2), self.n(r["fds"], 2), self.n(r["Lws"], 2), self.n(r["Lwd"], 2),
                 self.n(r["omega"], 2)] for r in g]
        self.table([tr(x) for x in GRID_LABELS], rows,
                   tr("S{i} – geosintetici/geogriglie presenti nel modello").format(i=i),
                   widths=[1.0, 1.9, 1.9, 1.5, 2.0, 1.4, 1.4, 1.6, 1.6, 1.4], size=8, first_col_left=False)
        self.para(tr("X, Y: testa del geosintetico sul paramento; L: lunghezza del rinforzo (orizzontale, verso "
                     "l'interno del pendio); T: resistenza a trazione di progetto; fb: coefficiente di "
                     "interazione suolo-rinforzo per lo sfilamento (pullout); fds: coefficiente di riduzione per "
                     "lo scivolamento diretto (direct sliding); Lws, Lwd: lunghezze dei risvolti sinistro e "
                     "destro; ω: coefficiente di riduzione di T per la resistenza al punzonamento della faccia "
                     "del risvolto (Manuale SSAP, par. 2.4.4 e 3.4.4)."), italic=True, size=8)
        crossed = sc.grids_crossed()
        if crossed:
            self.bullet(tr("Controllo geometrico: la superficie a Fs minimo attraversa {n} geosintetici{elenco}.")
                        .format(n=len(crossed), elenco=" (" + ", ".join(f"G{k}" for k in crossed) + ")"))
        else:
            self.bullet(tr("Controllo geometrico: la superficie a Fs minimo non attraversa nessun geosintetico."))
        self.interaction_block(sc.grid_results,
                               tr("S{i} – interazioni dei geosintetici con la superficie a Fs minimo (report SSAP)")
                               .format(i=i))

    def maps_grid(self, sc, i, maps):
        imgs = []
        for k, pdf in maps:
            try:
                imgs.append((k, charts.pdf_to_png(pdf, self.png(f"map_{i}_{k}.png"))))
            except Exception as exc:  # noqa: BLE001
                self.para(tr("Mappa {k} non convertita: {e}").format(k=k, e=exc), italic=True, size=8.5)
        if not imgs:
            return
        cols = 2 if len(imgs) > 1 else 1
        nrows = (len(imgs) + cols - 1) // cols
        t = self.doc.add_table(rows=nrows, cols=cols)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        _no_borders(t)
        w = 8.2 if cols == 2 else 13.0
        for row in t.rows:
            _no_split(row)
        for j, (k, png) in enumerate(imgs):
            r, c = divmod(j, cols)
            cell = t.cell(r, c)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(png, width=Cm(w))
            lp = cell.add_paragraph()
            lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            lp.paragraph_format.keep_with_next = True
            rr = lp.add_run(f"({chr(97 + j)}) {tr(FSMAP_TYPES.get(k, k))}")
            rr.font.size = Pt(8)
            rr.italic = True
        self.caption("Figura", tr("S{i} – mappe del fattore di sicurezza locale prodotte da SSAP ({maps})")
                     .format(i=i, maps=", ".join(k for k, _ in imgs)))

    def sec_conclusions(self, chap):
        self.doc.add_heading(tr("{chap}. Conclusioni").format(chap=chap), 1)
        if self.o.conclusions.strip():
            self.text_block(self.o.conclusions)
        else:
            self.para(tr("[Inserire le considerazioni conclusive del tecnico.]"), italic=True,
                      color=RGBColor(0x80, 0x80, 0x80))

    def appendix(self):
        sec = self.doc.add_section()
        sec.different_first_page_header_footer = False
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
        self.doc.add_heading(tr("Appendice A – Tabelle complete della superficie critica"), 1)
        for i, sc in enumerate(self.scs, 1):
            self.progress(None, tr("Tabelle complete {i}/{n}").format(i=i, n=len(self.scs)))
            self.doc.add_heading(f"A.{i} S{i} – {sc.label}", 2)
            for df, cols, labels, title, nd in (
                    (sc.conci, CONCI_COLS, CONCI_LABELS, "parametri dei conci", 3),
                    (sc.forces, FORCES_COLS, FORCES_LABELS, "diagramma delle forze", 3),
                    (sc.shear, SHEAR_COLS, SHEAR_LABELS, "sforzi di taglio", 3)):
                if df is None:
                    continue
                rows = [[self._fmt_auto(v, nd) for v in r] for r in df[cols].itertuples(index=False)]
                self.table([tr(x) for x in labels], rows, f"S{i} – {tr(title)}", size=7, first_col_left=False)
            for st, df in sorted(sc.hoek.items()):
                rows = [[self.n(v, 2) for v in r] for r in df[HOEK_COLS].itertuples(index=False)]
                self.table([tr(x) for x in HOEK_LABELS], rows,
                           tr("S{i} – strato {st}: parametri equivalenti Hoek et al. (2002)").format(i=i, st=st),
                           size=7, first_col_left=False, widths=[4, 4, 4, 4])

    def _fmt_auto(self, v, nd):
        if v is None:
            return "–"
        if v != 0 and (abs(v) >= 1e5 or abs(v) < 1e-3):
            s = f"{v:.3e}"
            return s.replace(".", ",") if self.o.decimal_comma else s
        return self.n(v, nd)

    def sources(self):
        self.doc.add_heading(tr("Fonte dei dati"), 1 if not self.o.include_full_tables else 2)
        import hashlib
        paths = [os.path.abspath(sc.report_path) for sc in self.scs]
        try:
            base = os.path.commonpath([os.path.dirname(p) for p in paths])
            if len({os.path.dirname(p) for p in paths}) == 1:   # una sola cartella: mostrarne il nome
                base = os.path.dirname(base) or base
        except ValueError:          # unita' diverse
            base = ""
        rows = []
        for i, (sc, p) in enumerate(zip(self.scs, paths), 1):
            rel = os.path.relpath(p, base) if base else p
            try:
                with open(p, "rb") as f:
                    h = hashlib.sha256(f.read()).hexdigest()[:12]
                mt = _dt.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%d/%m/%Y %H:%M")
            except OSError:
                h, mt = "–", "–"
            rows.append([f"S{i}", sc.label, rel.replace("\\", "/"), mt, h])
        wide = self.o.include_full_tables
        self.table(["ID", tr("Scenario"), tr("Report SSAP di origine"), tr("Data del file"), "SHA-256"], rows,
                   tr("File di origine dei dati"), size=7.5,
                   widths=[1.0, 4.0, 7.2, 2.4, 2.4] if not wide else [1.0, 5, 13.1, 2.8, 2.6], left_cols=(1, 2))
        self.para(tr("Percorsi relativi alla cartella «{cartella}» che contiene gli scenari. SHA-256: prime 12 cifre "
                     "dell'impronta del file di report, per verificare che il file non sia cambiato dopo la "
                     "generazione di questo documento.").format(cartella=os.path.basename(base) or base),
                  italic=True, size=8.5)

    # ------------------------------------------------------------------ main
    def build(self, out_docx):
        self.setup()
        self.header_footer(self.doc.sections[0])
        steps = [("Copertina", self.cover), ("Indice", self.toc), ("Premessa", self.sec_intro),
                 ("Scenari", self.sec_scenarios), ("Sintesi", self.sec_summary),
                 ("Confronto input", self.sec_input_compare),
                 ("Confronto dettaglio", self.sec_detail_compare)]
        for k, (name, fn) in enumerate(steps):
            self.progress(5 + k * 6, tr(name))
            fn()
        chap = 6 if self._has_detail() else 5
        if self.o.include_scenario_sheets:
            self.progress(50, tr("Schede scenari"))
            self.sec_sheets(chap)
            chap += 1
            self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        self.sec_conclusions(chap)
        if self.o.include_full_tables:
            self.appendix()
        self.sources()
        self.progress(85, tr("Salvataggio documento Word"))
        self.doc.save(out_docx)
        return out_docx


def cmp_is_num(v):
    try:
        float(v)
        return True
    except ValueError:
        return False


def build_report(scenarios, opts: ReportOptions, out_docx: str, progress=None) -> dict:
    """Crea il DOCX (e PDF/RTF/ODT se richiesti). Ritorna {'docx', 'pdf', 'rtf', 'odt', 'messages'}."""
    import pdf_export

    if not scenarios:
        raise ValueError(tr("Nessuno scenario selezionato"))
    progress = progress or (lambda pct, msg: None)
    wd = tempfile.mkdtemp(prefix="ssap_report_")
    fs_format = dict(cmp.FS_FORMAT)   # i decimali dei Fs valgono per questo report; poi si ripristinano
    try:
        cmp.set_fs_format(getattr(opts, "fs_decimals", cmp.FS_DECIMALS_DEFAULT),
                          getattr(opts, "fs_rounding", "round"))
        with i18n.language(getattr(opts, "language", "it") or "it"):
            _Builder(scenarios, opts, wd, progress).build(out_docx)
        base = os.path.splitext(out_docx)[0]
        out = {"pdf": base + ".pdf" if opts.make_pdf else None,
               "rtf": base + ".rtf" if opts.make_rtf else None,
               "odt": base + ".odt" if opts.make_odt else None}
        names = [k.upper() for k, v in out.items() if v]
        progress(90, tr("Aggiornamento indice")
                 + (tr(" ed esportazione {names}").format(names=", ".join(names)) if names else ""))
        msgs = pdf_export.finalize(out_docx, out["pdf"], out["rtf"], out["odt"])
        progress(100, tr("Completato"))
        res = {k: (v if v and os.path.isfile(v) else None) for k, v in out.items()}
        return {"docx": out_docx, **res, "messages": msgs}
    finally:
        cmp.FS_FORMAT.update(fs_format)
        shutil.rmtree(wd, ignore_errors=True)
