"""Conversione DOCX -> RTF senza Word.

Word salva in RTF le immagini non compresse (decine di MB per grafico): un report di 7 MB
diventa un RTF di centinaia di MB. Qui le immagini restano PNG/JPEG compressi (\\pngblip,
\\jpegblip), quindi l'RTF pesa circa il doppio delle immagini e si apre con Word,
LibreOffice, WordPad e gli altri programmi di videoscrittura.

Si converte cio' che produce report_docx: titoli, paragrafi, grassetti/corsivi/colori,
elenchi, tabelle (larghezze, sfondi, bordi, riga di intestazione ripetuta), immagini,
interruzioni di pagina, sezioni verticali/orizzontali, intestazione e pie' di pagina,
campi (numero di pagina, numerazione figure). La formattazione viene letta da styles.xml,
quindi funziona anche con un DOCX salvato da Word in italiano (stili "Titolo1", ...).
"""
from __future__ import annotations

import posixpath
import zipfile

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"w": W, "r": R, "a": A, "wp": WP}


def _w(tag):
    return f"{{{W}}}{tag}"


def _val(el, tag, attr="val"):
    """Valore dell'attributo w:attr del figlio w:tag (None se manca)."""
    if el is None:
        return None
    c = el.find(_w(tag))
    if c is None:
        return None
    return c.get(_w(attr))


def _on(el, tag):
    """Proprieta' booleana (w:b, w:i ...): presente e non disattivata."""
    if el is None:
        return None
    c = el.find(_w(tag))
    if c is None:
        return None
    return c.get(_w("val")) not in ("0", "false", "off")


def _esc(text):
    out = []
    for ch in text:
        o = ord(ch)
        if ch in "\\{}":
            out.append("\\" + ch)
        elif ch == "\t":
            out.append("\\tab ")
        elif o < 128:
            out.append(ch)
        else:
            # \uN con carattere sostitutivo per i lettori che non gestiscono Unicode
            out.append(f"\\u{o if o < 32768 else o - 65536}?")
    return "".join(out)


class _Package:
    def __init__(self, path):
        self.z = zipfile.ZipFile(path)

    def xml(self, name):
        try:
            return etree.fromstring(self.z.read(name))
        except KeyError:
            return None

    def rels(self, part):
        d, f = posixpath.split(part)
        root = self.xml(posixpath.join(d, "_rels", f + ".rels"))
        out = {}
        if root is not None:
            for r in root.findall(f"{{{REL}}}Relationship"):
                out[r.get("Id")] = posixpath.normpath(posixpath.join(d, r.get("Target")))
        return out

    def blob(self, name):
        return self.z.read(name)


class _Styles:
    """Formattazione effettiva degli stili di paragrafo (con ereditarieta' basedOn)."""

    def __init__(self, root):
        self.by_id = {}
        self.default_p = None
        self.default_r = None
        self.default_para_style = None
        if root is None:
            return
        dd = root.find(_w("docDefaults"))
        if dd is not None:
            rp = dd.find(f"{_w('rPrDefault')}/{_w('rPr')}")
            pp = dd.find(f"{_w('pPrDefault')}/{_w('pPr')}")
            self.default_r, self.default_p = rp, pp
        for s in root.findall(_w("style")):
            sid = s.get(_w("styleId"))
            self.by_id[sid] = s
            if s.get(_w("type")) == "paragraph" and s.get(_w("default")) in ("1", "true"):
                self.default_para_style = sid

    def chain(self, sid):
        """Lista di stili dal piu' generico al piu' specifico."""
        out, seen = [], set()
        while sid and sid in self.by_id and sid not in seen:
            seen.add(sid)
            s = self.by_id[sid]
            out.append(s)
            sid = _val(s, "basedOn")
        return list(reversed(out))

    def name(self, sid):
        s = self.by_id.get(sid)
        return (_val(s, "name") or "").lower() if s is not None else ""


class _Writer:
    def __init__(self, docx_path):
        self.pkg = _Package(docx_path)
        self.styles = _Styles(self.pkg.xml("word/styles.xml"))
        self.colors = []        # tabella colori RTF (indice 1..n)
        self.doc_rels = self.pkg.rels("word/document.xml")
        self.bm = {}            # segnalibri aperti: id -> nome
        self.fld = []           # campi aperti (l'indice attraversa piu' paragrafi): [istruzione, formato, racchiuso]

    # ------------------------------------------------------------ colori
    def color(self, hexv):
        if not hexv or hexv in ("auto", "none"):
            return 0
        hexv = hexv.upper()
        if hexv not in self.colors:
            self.colors.append(hexv)
        return self.colors.index(hexv) + 1

    # ------------------------------------------------------------ proprieta'
    def _run_fmt(self, rpr_list):
        """Combina le proprieta' di carattere (dalla piu' generica alla piu' specifica)."""
        f = {"b": False, "i": False, "u": False, "sz": 21, "color": None}
        for rp in rpr_list:
            if rp is None:
                continue
            for k in ("b", "i"):
                v = _on(rp, k)
                if v is not None:
                    f[k] = v
            u = _val(rp, "u")
            if u is not None:
                f["u"] = u not in ("none", "0")
            sz = _val(rp, "sz")
            if sz:
                f["sz"] = int(float(sz))
            c = _val(rp, "color")
            if c:
                f["color"] = c
        return f

    def _rfmt_rtf(self, f):
        s = f"\\fs{f['sz']}"
        if f["b"]:
            s += "\\b"
        if f["i"]:
            s += "\\i"
        if f["u"]:
            s += "\\ul"
        ci = self.color(f["color"])
        if ci:
            s += f"\\cf{ci}"
        return s

    def _para_props(self, ppr):
        """Proprieta' di paragrafo effettive + rPr di stile + nome stile."""
        sid = _val(ppr, "pStyle") or self.styles.default_para_style
        chain = self.styles.chain(sid)
        pprs = [self.styles.default_p] + [s.find(_w("pPr")) for s in chain] + [ppr]
        rprs = [self.styles.default_r] + [s.find(_w("rPr")) for s in chain]
        p = {"jc": "left", "before": 0, "after": 0, "keep": False, "line": None, "ind": 0, "outline": None,
             "tabs": []}
        for pp in pprs:
            if pp is None:
                continue
            jc = _val(pp, "jc")
            if jc:
                p["jc"] = jc
            sp = pp.find(_w("spacing"))
            if sp is not None:
                for k, a in (("before", "before"), ("after", "after"), ("line", "line")):
                    v = sp.get(_w(a))
                    if v is not None:
                        p[k] = int(float(v))
            if _on(pp, "keepNext"):
                p["keep"] = True
            ind = pp.find(_w("ind"))
            if ind is not None:
                v = ind.get(_w("left")) or ind.get(_w("start"))
                if v is not None:
                    p["ind"] = int(float(v))
            tabs = pp.find(_w("tabs"))
            if tabs is not None:
                for t in tabs.findall(_w("tab")):
                    pos = int(float(t.get(_w("pos")) or 0))
                    p["tabs"] = [x for x in p["tabs"] if x[0] != pos]
                    if t.get(_w("val")) != "clear":
                        p["tabs"].append((pos, t.get(_w("val")), t.get(_w("leader"))))
            ol = _val(pp, "outlineLvl")
            if ol is not None:
                p["outline"] = int(ol)
        name = self.styles.name(sid)
        p["bullet"] = ("list bullet" in name or "elenco" in name or (ppr is not None and ppr.find(_w("numPr")) is not None)
                       or any(s.find(f"{_w('pPr')}/{_w('numPr')}") is not None for s in chain))
        return p, rprs

    def _pfmt_rtf(self, p):
        s = "\\pard\\plain"
        s += {"center": "\\qc", "right": "\\qr", "end": "\\qr", "both": "\\qj"}.get(p["jc"], "\\ql")
        s += f"\\sb{p['before']}\\sa{p['after']}"
        if p["line"]:
            s += f"\\sl{p['line']}\\slmult1"
        if p["keep"]:
            s += "\\keepn"
        if p["outline"] is not None:
            s += f"\\outlinelevel{p['outline']}"
        for pos, kind, leader in sorted(p["tabs"]):
            s += {"dot": "\\tldot", "hyphen": "\\tlhyph", "underscore": "\\tlul"}.get(leader, "")
            s += {"right": "\\tqr", "end": "\\tqr", "center": "\\tqc", "decimal": "\\tqdec"}.get(kind, "")
            s += f"\\tx{pos}"
        if p["bullet"]:
            s += "\\fi-283\\li" + str(max(p["ind"], 567))
        elif p["ind"]:
            s += f"\\li{p['ind']}"
        return s

    # ------------------------------------------------------------ contenuti
    def _picture(self, drawing, rels):
        blip = drawing.find(".//a:blip", NS)
        ext = drawing.find(".//wp:extent", NS)
        if blip is None:
            return ""
        part = rels.get(blip.get(f"{{{R}}}embed"))
        if not part:
            return ""
        data = self.pkg.blob(part)
        kind = "\\jpegblip" if data[:2] == b"\xff\xd8" else ("\\pngblip" if data[:4] == b"\x89PNG" else None)
        if kind is None:
            return ""
        size = ""
        if ext is not None:
            cx, cy = int(ext.get("cx")), int(ext.get("cy"))
            size = f"\\picwgoal{cx // 635}\\pichgoal{cy // 635}"
        hx = data.hex()
        lines = "\n".join(hx[i:i + 128] for i in range(0, len(hx), 128))
        return "{\\pict" + kind + size + "\n" + lines + "\n}"

    def _runs(self, p_el, rprs, rels):
        """Testo del paragrafo: run, tabulazioni, a capo, immagini e campi."""
        out = []
        fld = self.fld
        for r in p_el.iter():
            kind = etree.QName(r).localname if isinstance(r.tag, str) else ""
            if kind == "bookmarkStart" and r.get(_w("name")):
                self.bm[r.get(_w("id"))] = r.get(_w("name"))
                out.append("{\\*\\bkmkstart " + _esc(r.get(_w("name"))) + "}")
                continue
            if kind == "bookmarkEnd" and r.get(_w("id")) in self.bm:
                out.append("{\\*\\bkmkend " + _esc(self.bm.pop(r.get(_w("id")))) + "}")
                continue
            if kind != "r":
                continue
            rpr = r.find(_w("rPr"))
            char_style = [s.find(_w("rPr")) for s in self.styles.chain(_val(rpr, "rStyle"))]
            f = self._run_fmt(rprs + char_style + [rpr])
            for c in r:
                tag = etree.QName(c).localname
                if tag == "fldChar":
                    t = c.get(_w("fldCharType"))
                    if t == "begin":
                        fld.append(["", self._rfmt_rtf(f), False])
                    elif t == "separate" and fld:
                        instr = fld[-1][0].strip()
                        # i collegamenti restano testo; TOC, PAGEREF, SEQ, PAGE restano campi aggiornabili
                        wrap = not instr.upper().startswith("HYPERLINK")
                        fld[-1][2] = wrap
                        if wrap:
                            # Word ricalcola il campo con il formato del codice di campo
                            out.append("{\\field{\\*\\fldinst {" + fld[-1][1] + " " + _esc(instr)
                                       + "}}{\\fldrslt ")
                    elif t == "end" and fld:
                        _instr, _fmt, wrap = fld.pop()
                        if wrap:
                            out.append("}}")
                elif tag == "instrText":
                    if fld:
                        fld[-1][0] += c.text or ""
                        fld[-1][1] = self._rfmt_rtf(f)
                elif tag == "t":
                    out.append("{" + self._rfmt_rtf(f) + " " + _esc(c.text or "") + "}")
                elif tag == "tab":
                    out.append("\\tab ")
                elif tag == "br":
                    out.append("\\page " if c.get(_w("type")) == "page" else "\\line ")
                elif tag == "drawing":
                    out.append(self._picture(c, rels))
        return "".join(out)

    def _close_fields(self):
        """Chiude i campi rimasti aperti (alla fine di una cella, di un'intestazione o del documento)."""
        out = "".join("}}" for _i, _f, wrap in self.fld if wrap)
        self.fld = []
        return out

    def paragraph(self, p_el, rels, in_table=False):
        ppr = p_el.find(_w("pPr"))
        p, rprs = self._para_props(ppr)
        body = self._runs(p_el, rprs, rels)
        head = self._pfmt_rtf(p) + ("\\intbl" if in_table else "")
        if p["bullet"]:
            body = "\\bullet\\tab " + body
        return head + " " + body

    def table(self, tbl, rels):
        grid = [int(float(g.get(_w("w")) or 0)) for g in tbl.findall(f"{_w('tblGrid')}/{_w('gridCol')}")]
        tblpr = tbl.find(_w("tblPr"))
        borders = tblpr.find(_w("tblBorders")) if tblpr is not None else None
        has_border = borders is not None and any(
            (b.get(_w("val")) or "none") not in ("none", "nil") for b in borders)
        bcol = None
        if has_border:
            b0 = next((b for b in borders if (b.get(_w("val")) or "none") not in ("none", "nil")), None)
            bcol = self.color(b0.get(_w("color"))) if b0 is not None else 0
        center = _val(tblpr, "jc") == "center"
        total = sum(grid) or 9638
        page_w = self.page_width
        left = max(0, (page_w - total) // 2) if center else 0
        out = []
        for tr in tbl.findall(_w("tr")):
            trpr = tr.find(_w("trPr"))
            row = "\\trowd\\trgaph70\\trleft" + str(left)
            if trpr is not None and trpr.find(_w("tblHeader")) is not None:
                row += "\\trhdr"
            if trpr is not None and trpr.find(_w("cantSplit")) is not None:
                row += "\\trkeep"
            cells = tr.findall(_w("tc"))
            x, gi, defs, contents = left, 0, [], []
            for tc in cells:
                tcpr = tc.find(_w("tcPr"))
                span = int(_val(tcpr, "gridSpan") or 1)
                width = sum(grid[gi:gi + span]) if grid[gi:gi + span] else int(float(_val(tcpr, "tcW", "w") or 1500))
                gi += span
                x += width
                d = ""
                fill = _val(tcpr, "shd", "fill")
                if fill and fill not in ("auto", "none"):
                    d += f"\\clcbpat{self.color(fill)}"
                if has_border:
                    for side in ("t", "l", "b", "r"):
                        d += f"\\clbrdr{side}\\brdrs\\brdrw10" + (f"\\brdrcf{bcol}" if bcol else "")
                d += "\\clvertalc\\cellx" + str(x)
                defs.append(d)
                paras = [self.paragraph(p, rels, in_table=True) for p in tc.findall(_w("p"))]
                contents.append("\\par ".join(paras) + self._close_fields() + "\\cell")
            out.append(row + "".join(defs) + "\n" + "\n".join(contents) + "\n\\row")
        return "\n".join(out) + "\n\\pard\\plain "

    # ------------------------------------------------------------ sezioni
    def _sect_rtf(self, sp):
        pg = sp.find(_w("pgSz")) if sp is not None else None
        mar = sp.find(_w("pgMar")) if sp is not None else None
        w = int(float(pg.get(_w("w")))) if pg is not None else 11906
        h = int(float(pg.get(_w("h")))) if pg is not None else 16838
        land = pg is not None and pg.get(_w("orient")) == "landscape"
        m = {k: int(float(mar.get(_w(k)) or 1134)) if mar is not None else 1134
             for k in ("top", "bottom", "left", "right", "header", "footer")}
        self.page_width = w - m["left"] - m["right"]
        s = (f"\\sectd\\pgwsxn{w}\\pghsxn{h}\\marglsxn{m['left']}\\margrsxn{m['right']}"
             f"\\margtsxn{m['top']}\\margbsxn{m['bottom']}\\headery{m['header']}\\footery{m['footer']}")
        if land:
            s += "\\lndscpsxn"
        if sp is not None and sp.find(_w("titlePg")) is not None:
            s += "\\titlepg"
        for kind, tag, ctl in (("header", "headerReference", "header"), ("footer", "footerReference", "footer")):
            ref = None
            if sp is not None:
                for hr in sp.findall(_w(tag)):
                    if hr.get(_w("type")) in (None, "default"):
                        ref = hr.get(f"{{{R}}}id")
            if ref and ref in self.doc_rels:
                part = self.doc_rels[ref]
                root = self.pkg.xml(part)
                if root is not None:
                    rels = self.pkg.rels(part)
                    saved, self.fld = self.fld, []
                    paras = [self.paragraph(p, rels) for p in root.iter(_w("p"))]
                    s += "{\\" + ctl + " " + "\\par ".join(paras) + self._close_fields() + "\\par}"
                    self.fld = saved
                    if "\\titlepg" in s:
                        s += "{\\" + ctl + "f \\pard\\plain\\par}"   # prima pagina (copertina) senza
        return s

    def convert(self):
        doc = self.pkg.xml("word/document.xml")
        body = doc.find(_w("body"))
        blocks = list(body)
        # sezioni: sectPr nei paragrafi (fine sezione) + quella finale del body
        sects = [p.find(f"{_w('pPr')}/{_w('sectPr')}") for p in blocks if etree.QName(p).localname == "p"]
        sects = [s for s in sects if s is not None] + [body.find(_w("sectPr"))]
        si = 0
        parts = [self._sect_rtf(sects[0])]
        for el in blocks:
            tag = etree.QName(el).localname
            if tag == "p":
                parts.append(self.paragraph(el, self.doc_rels) + "\\par")
                if el.find(f"{_w('pPr')}/{_w('sectPr')}") is not None and si + 1 < len(sects):
                    si += 1
                    parts.append("\\sect" + self._sect_rtf(sects[si]))
            elif tag == "tbl":
                parts.append(self.table(el, self.doc_rels))
        parts.append(self._close_fields())
        colortbl = "{\\colortbl;" + "".join(
            f"\\red{int(c[0:2], 16)}\\green{int(c[2:4], 16)}\\blue{int(c[4:6], 16)};" for c in self.colors) + "}"
        head = ("{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1"
                "{\\fonttbl{\\f0\\fswiss\\fcharset0 Calibri;}{\\f1\\fnil\\fcharset2 Symbol;}}\n"
                + colortbl + "\n\\viewkind1\\paperw11906\\paperh16838\\fet0\n")
        return head + "\n".join(parts) + "\n}"


def docx_to_rtf(docx_path: str, rtf_path: str) -> str:
    text = _Writer(docx_path).convert()
    with open(rtf_path, "w", encoding="ascii", newline="\r\n") as fh:
        fh.write(text)
    return rtf_path
