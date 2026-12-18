"""SSAP Scenario Manager – interfaccia grafica.

Carica le cartelle dei risultati SSAP contenute in una cartella madre,
mostra un riepilogo e genera il report di confronto in Word e PDF.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import traceback
from dataclasses import asdict

# Le librerie che usano "six" (matplotlib -> dateutil, pandas) vanno caricate PRIMA di PySide6:
# con PySide6 >= 6.8 l'ordine inverso fa chiudere il programma all'avvio
# (AttributeError: '_SixMetaPathImporter' object has no attribute '_path').
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot  # noqa: E402,F401
import dateutil.tz  # noqa: E402,F401
try:
    import pandas  # noqa: E402,F401
except ImportError:
    pass

from PySide6.QtCore import QObject, QSettings, Qt, QUrl, Signal
from PySide6.QtGui import QAction, QColor, QDesktopServices, QFont, QIcon, QPixmap
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox, QFileDialog,
                               QFormLayout, QGridLayout, QGroupBox, QHBoxLayout, QHeaderView, QLabel,
                               QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox,
                               QDoubleSpinBox, QSpinBox, QPlainTextEdit, QProgressBar, QPushButton, QScrollArea, QSizePolicy,
                               QSplitter, QStyle, QTableWidget, QTableWidgetItem, QTabWidget,
                               QToolBar, QVBoxLayout, QWidget)

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

import charts  # noqa: E402
import compare as cmp  # noqa: E402
from report_docx import ReportOptions, build_report  # noqa: E402
from ssap_parser import FSMAP_TYPES, PILE_QUANTITIES, STRATA_COLS, STRATA_LABELS, parse_scenario, scan_parent  # noqa: E402
import i18n  # noqa: E402
from i18n import LANGS, tr, tv  # noqa: E402

_WINDOWS = []   # finestre aperte (la finestra ricreata al cambio lingua deve restare referenziata)
SCENARIO_CHARTS = (4, 5, 6, 7, 9, 14, 15, 17, 18, 19, 20, 21)   # grafici della combo riferiti allo scenario selezionato

import appinfo  # noqa: E402
from appinfo import APP_NAME, APP_VERSION, PROJECT_EXT  # noqa: E402

PROJECT_FILTER_EXTS = " ".join(f"*{e}" for e in (PROJECT_EXT,) + appinfo.LEGACY_PROJECT_EXTS)


def open_settings():
    """Impostazioni salvate; al primo avvio copia quelle della versione precedente (SSAP Confronta)."""
    s = QSettings(appinfo.SETTINGS_ORG, appinfo.SETTINGS_ORG)
    if not s.allKeys():
        old = QSettings(appinfo.LEGACY_SETTINGS_ORG, appinfo.LEGACY_SETTINGS_ORG)
        for k in old.allKeys():
            s.setValue(k, old.value(k))
    return s

STYLE = """
QMainWindow, QWidget { font-family: 'Segoe UI'; font-size: 9.5pt; }
QToolBar { background: #1f4e79; spacing: 4px; padding: 4px; border: none; }
QToolBar QToolButton { color: white; padding: 5px 10px; border-radius: 4px; }
QToolBar QToolButton:hover { background: #2d6aa3; }
QToolBar QToolButton#genera { background: #e08e0b; font-weight: bold; }
QToolBar QToolButton#genera:hover { background: #f0a020; }
QGroupBox { font-weight: bold; border: 1px solid #c8d3df; border-radius: 6px; margin-top: 10px; padding-top: 6px; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 4px; color: #1f4e79; }
QTabWidget::pane { border: 1px solid #c8d3df; border-radius: 4px; }
QTabBar::tab { padding: 6px 14px; }
QTabBar::tab:selected { color: #1f4e79; font-weight: bold; }
QTableWidget { gridline-color: #dde5ee; alternate-background-color: #f4f7fb; }
QHeaderView::section { background: #1f4e79; color: white; padding: 4px; border: none; font-weight: bold; }
QPushButton { padding: 5px 12px; }
QListWidget::item { padding: 4px; }
QListWidget::item:selected { background: #d6e4f2; color: black; }
"""


# ======================================================================== worker

def _surf_text(sc) -> str:
    st = cmp.surfaces_stats(sc)
    if not st:
        return tr("file non disponibile")
    t = tr("{n} superfici, Fs mediano {m}").format(n=st["n"], m=cmp.num(st["median"], 3, False))
    if st["below"] is not None:
        t += "; " + tr("{k} con Fs < Fs rif.; bilancio min {b} kN/m").format(
            k=st["below"], b=cmp.num(st["balance_min"], 1, False))
    return t


def _samples_text(sc) -> str:
    """Campioni per cella della mappa del Fs locale (fsmap.tmp), per scegliere N della mappa ΔFs filtrata.
    Usa solo i conteggi già letti o in cache: la lettura del file si fa con il pulsante del Dettaglio."""
    import ssap_parser as P
    if sc.fsmap_grid is None:
        return tr("nessuna mappa del Fs locale")
    c = sc.fsmap_counts if sc.fsmap_counts is not None else P.fsmap_sample_counts(sc, cached_only=True)
    if c is None:
        return sc.fsmap_counts_why or tr("non ancora letti (pulsante «Leggi i campioni per cella»)")
    s = P.fsmap_counts_summary(c)
    return tr("{tot} valori; per cella: mediana {m}, 90° percentile {p}; celle con almeno {soglie} campioni: "
              "{quote}").format(
        tot=str(s["total"]), m=f"{s['median']:.0f}", p=f"{s['p90']:.0f}",
        soglie=" / ".join(str(n) for n in s["share"]), quote=" / ".join(f"{v:.0f}%" for v in s["share"].values()))


def _forces_text(sc) -> str:
    c = cmp.force_checks(sc)
    if not c:
        return "–"
    t = f"{cmp.num(c['rho_max'], 3, False)} / {c['rho_over']} " + tr("su {n}").format(n=c["n"])
    if c["thrust_out"]:
        t += "; " + tr("linea di spinta fuori su {k}").format(k=c["thrust_out"])
    return t

class ReportWorker(QObject):
    """Genera il report in un thread Python; comunica con la GUI tramite segnali Qt."""
    progress = Signal(int, str)
    finished = Signal(dict)
    failed = Signal(str)

    def __init__(self, scenarios, opts, out_docx):
        super().__init__()
        self.scenarios, self.opts, self.out_docx = scenarios, opts, out_docx
        self._last = 0
        self._thread = None

    def start(self):
        self._thread = threading.Thread(target=self.run, daemon=True)
        self._thread.start()

    def is_running(self):
        return bool(self._thread and self._thread.is_alive())

    def run(self):
        def cb(pct, msg):
            if pct is not None:
                self._last = pct
            self.progress.emit(self._last, msg)
        try:
            res = build_report(self.scenarios, self.opts, self.out_docx, cb)
            self.finished.emit(res)
        except Exception:  # noqa: BLE001
            self.failed.emit(traceback.format_exc())


# ===================================================================== widgets
class ImageView(QLabel):
    """Immagine che si ridimensiona mantenendo le proporzioni."""

    def __init__(self):
        super().__init__()
        self._pix = None
        self.setAlignment(Qt.AlignCenter)
        self.setMinimumSize(200, 150)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
        self.setStyleSheet("background: white; border: 1px solid #c8d3df;")

    def set_image(self, path):
        self._path = path if path else None
        self._pix = QPixmap(path) if path else None
        self._rescale()

    def image_path(self):
        return getattr(self, "_path", None) if self._pix and not self._pix.isNull() else None

    def resizeEvent(self, e):  # noqa: N802
        super().resizeEvent(e)
        self._rescale()

    def _rescale(self):
        if self._pix and not self._pix.isNull():
            # Scala ai pixel fisici dello schermo (ridimensionamento Windows 125-150%),
            # altrimenti Qt ingrandisce l'immagine e il grafico appare sfocato.
            dpr = self.devicePixelRatioF()
            target = self.size() * dpr
            pix = self._pix.scaled(target, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            pix.setDevicePixelRatio(dpr)
            self.setPixmap(pix)
        else:
            self.clear()
            self.setText(tr("Nessun grafico"))


def _ro_item(text, bold=False, bg=None, align=Qt.AlignCenter):
    it = QTableWidgetItem("" if text is None else str(text))
    it.setFlags(it.flags() & ~Qt.ItemIsEditable)
    it.setTextAlignment(align | Qt.AlignVCenter)
    if bold:
        f = it.font()
        f.setBold(True)
        it.setFont(f)
    if bg:
        it.setBackground(QColor(bg))
    return it


# ================================================================== main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} {APP_VERSION} – " + appinfo.subtitle(i18n.gui_language()))
        self.resize(1400, 860)
        self.settings = open_settings()
        self.scenarios = {}          # id(scenario) -> Scenario
        self.parent_dir = ""
        self.tmpdir = tempfile.mkdtemp(prefix="ssapsm_prev_")
        self.worker = None
        self._build_ui()
        self._load_settings()
        self._refresh_all()

    # ------------------------------------------------------------------ UI
    def _build_ui(self):
        st = self.style()
        tb = QToolBar(tr("Principale"))
        tb.setMovable(False)
        tb.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.addToolBar(tb)

        def act(text, icon, slot, tip=""):
            a = QAction(st.standardIcon(icon), tr(text), self)
            a.triggered.connect(slot)
            a.setToolTip(tr(tip or text))
            tb.addAction(a)
            return a

        act("Apri cartella madre…", QStyle.SP_DirOpenIcon, self.open_parent,
            "Carica tutte le sottocartelle che contengono un report SSAP")
        act("Aggiungi scenario…", QStyle.SP_FileDialogNewFolder, self.add_folder,
            "Aggiungi una singola cartella di risultati SSAP")
        act("Ricarica", QStyle.SP_BrowserReload, self.reload_all, "Rilegge i report dalle cartelle")
        tb.addSeparator()
        act("Apri progetto…", QStyle.SP_DialogOpenButton, self.load_project)
        act("Salva progetto…", QStyle.SP_DialogSaveButton, self.save_project)
        tb.addSeparator()
        self.act_gen = act("Genera report", QStyle.SP_DialogApplyButton, self.generate,
                           "Crea il report Word/PDF")
        tb.widgetForAction(self.act_gen).setObjectName("genera")
        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        tb.addWidget(spacer)
        lab = QLabel("Lingua / Language / Idioma: ")
        lab.setStyleSheet("color: white;")
        tb.addWidget(lab)
        self.cmb_gui_lang = QComboBox()
        for code, name in LANGS.items():
            self.cmb_gui_lang.addItem(name, code)
        self.cmb_gui_lang.setCurrentIndex(max(0, self.cmb_gui_lang.findData(i18n.gui_language())))
        self.cmb_gui_lang.setToolTip(tr("Lingua dell'interfaccia"))
        self.cmb_gui_lang.currentIndexChanged.connect(lambda *_: self._change_gui_language())
        tb.addWidget(self.cmb_gui_lang)
        act("Informazioni", QStyle.SP_MessageBoxInformation, self.about)

        split = QSplitter()
        self.setCentralWidget(split)

        # ----------------------------------------------- pannello scenari
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.setContentsMargins(8, 8, 4, 8)
        g = QGroupBox(tr("Scenari"))
        gl = QVBoxLayout(g)
        self.lbl_parent = QLabel(tr("Nessuna cartella caricata"))
        self.lbl_parent.setWordWrap(True)
        self.lbl_parent.setStyleSheet("color:#555;")
        gl.addWidget(self.lbl_parent)
        self.list = QListWidget()
        self.list.setDragDropMode(QAbstractItemView.InternalMove)
        self.list.setEditTriggers(QAbstractItemView.DoubleClicked | QAbstractItemView.EditKeyPressed)
        self.list.currentItemChanged.connect(lambda *_: self._show_scenario())
        self.list.itemChanged.connect(self._item_changed)
        self.list.model().rowsMoved.connect(lambda *_: self._refresh_all())
        gl.addWidget(self.list, 1)
        hint = QLabel(tr("Spunta = incluso nel report · trascina per riordinare · doppio clic per rinominare"))
        hint.setWordWrap(True)
        hint.setStyleSheet("color:#777; font-size:8.5pt;")
        gl.addWidget(hint)
        row = QHBoxLayout()
        for text, icon, slot in (("Su", QStyle.SP_ArrowUp, lambda: self._move(-1)),
                                 ("Giù", QStyle.SP_ArrowDown, lambda: self._move(1)),
                                 ("Rimuovi", QStyle.SP_TrashIcon, self._remove)):
            b = QPushButton(st.standardIcon(icon), tr(text))
            b.clicked.connect(slot)
            row.addWidget(b)
        gl.addLayout(row)
        rf = QFormLayout()
        self.cmb_ref = QComboBox()
        self.cmb_ref.currentIndexChanged.connect(lambda *_: self._refresh_views())
        rf.addRow(tr("Riferimento:"), self.cmb_ref)
        gl.addLayout(rf)
        lv.addWidget(g)
        split.addWidget(left)

        # ----------------------------------------------- tabs
        self.tabs = QTabWidget()
        split.addWidget(self.tabs)
        split.setSizes([340, 1060])
        self.tabs.addTab(self._tab_summary(), tr("Riepilogo e grafici"))
        self.tabs.addTab(self._tab_scenario(), tr("Dettaglio scenario"))
        self.tabs.addTab(self._tab_compare(), tr("Confronto parametri"))
        self.tabs.addTab(self._tab_report(), tr("Dati del report"))
        self.tabs.addTab(self._tab_options(), tr("Opzioni e uscita"))

        self.progress = QProgressBar()
        self.progress.setMaximumWidth(300)
        self.progress.setVisible(False)
        self.statusBar().addPermanentWidget(self.progress)
        self.statusBar().showMessage(tr("Apri la cartella madre che contiene le cartelle dei risultati SSAP."))

    def _tab_summary(self):
        w = QWidget()
        v = QVBoxLayout(w)
        self.tbl_sum = QTableWidget()
        self.tbl_sum.setAlternatingRowColors(True)
        self.tbl_sum.verticalHeader().setVisible(False)
        self.tbl_sum.setMaximumHeight(230)
        v.addWidget(self.tbl_sum)
        row = QHBoxLayout()
        row.addWidget(QLabel(tr("Grafico:")))
        self.cmb_chart = QComboBox()
        self.cmb_chart.addItems([tr(t) for t in ["Fs minimo per scenario", "Superfici a Fs minimo a confronto",
                                 "Dispersione Fs 10 superfici", "Fs locale lungo la superficie",
                                 "Sezione dello scenario selezionato", "Sforzi di taglio (scenario selezionato)",
                                 "Palificate (scenario selezionato)",
                                 "Pressioni dei fluidi (scenario selezionato)",
                                 "Superfici piezometriche a confronto",
                                 "Zona degli interventi: pali, tiranti, reti, terre armate (scenario selezionato)",
                                 "Matrice dei dati di input modificati",
                                 "Variazione di Fs rispetto al riferimento",
                                 "Forze resistenti/agenti e bilancio",
                                 "Dimensioni della massa instabile",
                                 "Modello del pendio (scenario selezionato)",
                                 "Forze interconcio e ρ(x) (scenario selezionato)",
                                 "Distribuzione dei Fs delle superfici in fregs.tmp",
                                 "Superfici con Fs inferiore al Fs rif. (scenario selezionato)",
                                 "Mappa del Fs locale ridisegnata (scenario selezionato)",
                                 "Mappa del Fs locale a curve iso-Fs (scenario selezionato)",
                                 "Differenza ΔFs locale rispetto al riferimento (scenario selezionato)",
                                 "Differenza ΔFs locale, solo celle con almeno N campioni (scenario selezionato)"]])
        self.cmb_chart.currentIndexChanged.connect(lambda *_: self._update_chart())
        row.addWidget(self.cmb_chart)
        row.addStretch()
        b_copy = QPushButton(tr("Copia grafico"))
        b_copy.setToolTip(tr("Copia il grafico negli appunti (300 dpi) per incollarlo nella relazione"))
        b_copy.clicked.connect(self._copy_chart)
        b_save = QPushButton(tr("Salva PNG…"))
        b_save.setToolTip(tr("Salva il grafico come immagine PNG a 300 dpi"))
        b_save.clicked.connect(self._save_chart)
        row.addWidget(b_copy)
        row.addWidget(b_save)
        v.addLayout(row)
        self.img = ImageView()
        v.addWidget(self.img, 1)
        return w

    def _tab_scenario(self):
        w = QWidget()
        v = QVBoxLayout(w)
        f = QFormLayout()
        self.ed_label = QLineEdit()
        self.ed_label.editingFinished.connect(self._label_edited)
        f.addRow(tr("Nome nel report:"), self.ed_label)
        self.lbl_folder = QLabel()
        self.lbl_folder.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.lbl_folder.setWordWrap(True)
        f.addRow(tr("Cartella:"), self.lbl_folder)
        self.ed_note = QPlainTextEdit()
        self.ed_note.setPlaceholderText(tr("Descrizione/commento dello scenario da riportare nel report "
                                           "(es. motivazione dell'affinamento, ipotesi adottate)…"))
        self.ed_note.setMaximumHeight(90)
        self.ed_note.textChanged.connect(self._note_edited)
        f.addRow(tr("Nota:"), self.ed_note)
        v.addLayout(f)
        r = QHBoxLayout()
        self.btn_samples = QPushButton(tr("Leggi i campioni per cella"))
        self.btn_samples.setToolTip(tr("Legge fsmap.tmp dello scenario e conta i valori registrati da SSAP in ogni "
                                       "cella della mappa del Fs locale (alcuni secondi; poi restano in memoria). "
                                       "Serve a scegliere il numero minimo di campioni della mappa ΔFs filtrata."))
        self.btn_samples.clicked.connect(self._read_samples)
        r.addWidget(self.btn_samples)
        r.addStretch()
        v.addLayout(r)
        sp = QSplitter(Qt.Vertical)
        self.tbl_info = QTableWidget()
        self.tbl_info.verticalHeader().setVisible(False)
        self.tbl_info.setAlternatingRowColors(True)
        sp.addWidget(self.tbl_info)
        self.tbl_strata = QTableWidget()
        self.tbl_strata.setAlternatingRowColors(True)
        sp.addWidget(self.tbl_strata)
        self.txt_diff = QPlainTextEdit()
        self.txt_diff.setReadOnly(True)
        sp.addWidget(self.txt_diff)
        sp.setSizes([330, 170, 140])
        v.addWidget(sp, 1)
        return w

    def _tab_compare(self):
        w = QWidget()
        v = QVBoxLayout(w)
        lab = QLabel(tr("Celle in giallo: valori diversi dallo scenario di riferimento."))
        lab.setStyleSheet("color:#555;")
        v.addWidget(lab)
        self.tbl_cmp = QTableWidget()
        self.tbl_cmp.setAlternatingRowColors(False)
        v.addWidget(self.tbl_cmp, 1)
        return w

    def _tab_report(self):
        sa = QScrollArea()
        sa.setWidgetResizable(True)
        w = QWidget()
        sa.setWidget(w)
        v = QVBoxLayout(w)
        g = QGroupBox(tr("Intestazione"))
        f = QFormLayout(g)
        self.f = {}
        for key, label in (("title", "Titolo"), ("subtitle", "Sottotitolo"), ("project", "Progetto / Lavoro"),
                           ("client", "Committente"), ("location", "Località"), ("author", "Tecnico"),
                           ("date", "Data"), ("revision", "Revisione")):
            e = QLineEdit()
            self.f[key] = e
            f.addRow(tr(label) + ":", e)
        lr = QHBoxLayout()
        self.ed_logo = QLineEdit()
        self.ed_logo.setPlaceholderText(tr("Facoltativo: immagine PNG/JPG per la copertina"))
        b = QPushButton(tr("Sfoglia…"))
        b.clicked.connect(self._pick_logo)
        lr.addWidget(self.ed_logo)
        lr.addWidget(b)
        f.addRow("Logo:", lr)
        v.addWidget(g)
        g = QGroupBox(tr("Premessa"))
        gl = QVBoxLayout(g)
        self.ed_intro = QPlainTextEdit()
        self.ed_intro.setPlaceholderText(tr("Lasciare vuoto per usare la premessa standard. "
                                            "Riga vuota = nuovo paragrafo."))
        self.ed_intro.setMinimumHeight(130)
        gl.addWidget(self.ed_intro)
        v.addWidget(g)
        g = QGroupBox(tr("Conclusioni"))
        gl = QVBoxLayout(g)
        self.ed_concl = QPlainTextEdit()
        self.ed_concl.setPlaceholderText(tr("Considerazioni conclusive del tecnico. Riga vuota = nuovo paragrafo."))
        self.ed_concl.setMinimumHeight(160)
        gl.addWidget(self.ed_concl)
        v.addWidget(g)
        return sa

    def _tab_options(self):
        w = QWidget()
        v = QVBoxLayout(w)
        g = QGroupBox(tr("Contenuti del report"))
        gl = QGridLayout(g)
        self.chk = {}
        items = [("include_scenario_sheets", "Schede dei singoli scenari"),
                 ("include_top10", "Tabella delle 10 superfici critiche"),
                 ("include_deficit", "Tabella deficit/surplus di resistenza"),
                 ("include_shear", "Grafico sforzi di taglio lungo la superficie"),
                 ("include_local_fs", "Grafico Fs locale (qFEM, p-qPATH) a confronto"),
                 ("include_forces", "Forze interconcio, linea di spinta e controllo di ρ(x)"),
                 ("include_hoek", "Curve Hoek-Brown degli ammassi rocciosi"),
                 ("include_jrc", "Discontinuità JRC (Barton-Bandis) nelle schede"),
                 ("include_full_tables", "Appendice con tabelle complete (conci, forze, taglio)"),
                 ("decimal_comma", "Virgola come separatore decimale")]
        for k, (key, text) in enumerate(items):
            c = QCheckBox(tr(text))
            self.chk[key] = c
            gl.addWidget(c, k // 2, k % 2)
        # decimali dei fattori di sicurezza (report, grafici e tabella di riepilogo)
        r = QHBoxLayout()
        r.addWidget(QLabel(tr("Fattori di sicurezza con")))
        self.sp_fs_dec = QSpinBox()
        self.sp_fs_dec.setRange(1, 4)
        self.sp_fs_dec.setValue(cmp.FS_DECIMALS_DEFAULT)
        r.addWidget(self.sp_fs_dec)
        r.addWidget(QLabel(tr("decimali,")))
        self.cmb_fs_round = QComboBox()
        for code, text in (("round", "arrotondati al valore più vicino"), ("floor", "approssimati per difetto")):
            self.cmb_fs_round.addItem(tr(text), code)
        r.addWidget(self.cmb_fs_round)
        r.addStretch()
        tip = tr("Vale per i fattori di sicurezza calcolati da SSAP (Fs minimo LEM e SRM, Fs delle superfici e dei "
                 "pali) nel report, nei grafici e nella tabella di riepilogo. Per approssimazione per difetto "
                 "0,96 diventa 0,9 con un decimale: il valore scritto non supera mai quello di SSAP. Le variazioni "
                 "percentuali e i confronti con il Fs di riferimento usano sempre i valori di SSAP non "
                 "approssimati. Le schede «Dettaglio scenario» e «Confronto parametri» mostrano i valori completi.")
        for wdg in (self.sp_fs_dec, self.cmb_fs_round):
            wdg.setToolTip(tip)
        self.sp_fs_dec.valueChanged.connect(lambda *_: self._fs_format_changed())
        self.cmb_fs_round.currentIndexChanged.connect(lambda *_: self._fs_format_changed())
        gl.addLayout(r, (len(items) + 1) // 2, 0, 1, 2)
        v.addWidget(g)
        v.addWidget(self._group_summary())
        v.addWidget(self._group_water())
        g = QGroupBox(tr("Mappe Fs prodotte da SSAP da inserire nelle schede"))
        gv = QVBoxLayout(g)
        gl = QHBoxLayout()
        gv.addLayout(gl)
        self.chk_maps = {}
        for k, text in FSMAP_TYPES.items():
            c = QCheckBox(k)
            c.setToolTip(tr(text))
            self.chk_maps[k] = c
            gl.addWidget(c)
        gl.addSpacing(18)
        for key, text, tip in (
                ("fs_map_redraw", "mappa ridisegnata dai dati SSAP",
                 "Ultima mappa calcolata da SSAP (fsmap_final.tmp), con la scala e i colori di SSAP, schiariti"),
                ("fs_map_contours", "mappa a curve iso-Fs",
                 "Stessi dati (fsmap_final.tmp) disegnati a curve di livello iso-Fs con l'etichetta del valore "
                 "(0,5; 0,8; 1; 1,2; 1,5; 2; 3; 5), su sfondo con i colori di SSAP schiariti"),
                ("fs_map_delta", "mappe ΔFs rispetto al riferimento (cap. 5)",
                 "Differenza cella per cella fra le mappe dello stesso tipo, quantile e griglia")):
            c = QCheckBox(tr(text))
            c.setToolTip(tr(tip))
            self.chk[key] = c
            gl.addWidget(c)
        gl.addStretch()
        gl = QHBoxLayout()           # seconda riga: scala delle mappe ΔFs (in spagnolo una riga sola non basta)
        gv.addLayout(gl)
        gl.addSpacing(18)
        gl.addWidget(QLabel(tr("scala ΔFs:")))
        self.cmb_delta_scale = QComboBox()
        for code, text in (("common", "comune a tutte le mappe"), ("single", "adattata a ogni mappa"),
                           ("both", "entrambe")):
            self.cmb_delta_scale.addItem(tr(text), code)
        self.cmb_delta_scale.setToolTip(tr("Comune: stessi colori = stessa differenza in tutti gli scenari, per "
                                           "confrontarli. Adattata: ogni mappa ha la sua scala (±98° percentile), "
                                           "per vedere le differenze minori. Entrambe: due mappe per scenario."))
        self.cmb_delta_scale.currentIndexChanged.connect(lambda *_: self._update_chart())
        self.chk["fs_map_delta"].toggled.connect(self.cmb_delta_scale.setEnabled)
        gl.addWidget(self.cmb_delta_scale)
        gl.addSpacing(18)
        # mappa ΔFs filtrata: solo le celle con almeno N campioni (valori di fsmap.tmp) in entrambe le mappe
        c = QCheckBox(tr("aggiungi la mappa ΔFs con le sole celle con almeno"))
        tip = tr("Per ogni scenario aggiunge una seconda mappa ΔFs che mostra solo le celle con almeno N campioni "
                 "(valori registrati da SSAP in fsmap.tmp, circa il numero di superfici che attraversano la cella) "
                 "in entrambe le mappe. Dove i campioni sono pochi il ΔFs è dominato dal rumore della ricerca "
                 "casuale. La soglia N è una scelta dell'utente, non un valore di SSAP; la lettura di fsmap.tmp "
                 "richiede alcuni secondi per scenario.")
        c.setToolTip(tip)
        self.chk["fs_map_delta_filter"] = c
        gl.addWidget(c)
        self.sp_min_samples = QSpinBox()
        self.sp_min_samples.setRange(1, 100000)
        self.sp_min_samples.setValue(charts.FSMAP_MIN_SAMPLES)
        self.sp_min_samples.setToolTip(tip)
        self.sp_min_samples.valueChanged.connect(
            lambda *_: self._update_chart() if self.cmb_chart.currentIndex() == 21 else None)
        gl.addWidget(self.sp_min_samples)
        gl.addWidget(QLabel(tr("campioni")))
        self.chk["fs_map_delta"].toggled.connect(c.setEnabled)
        gl.addStretch()
        v.addWidget(g)
        v.addWidget(self._group_piles())
        v.addWidget(self._group_reinf())
        v.addWidget(self._group_loads())
        g = QGroupBox(tr("File di uscita"))
        f = QFormLayout(g)
        r = QHBoxLayout()
        self.ed_out = QLineEdit()
        b = QPushButton(tr("Sfoglia…"))
        b.clicked.connect(self._pick_out)
        r.addWidget(self.ed_out)
        r.addWidget(b)
        f.addRow(tr("File Word (.docx):"), r)
        rl = QHBoxLayout()
        self.cmb_rep_lang = QComboBox()
        for code, name in LANGS.items():
            self.cmb_rep_lang.addItem(name, code)
        self.cmb_rep_lang.setToolTip(tr("Lingua di testi, tabelle e grafici del report"))
        # solo un cambio fatto dall'utente aggiorna il separatore decimale (non l'applicazione delle opzioni)
        # virgola solo per l'italiano: inglese e spagnolo del Messico usano il punto
        self.cmb_rep_lang.activated.connect(lambda *_: self._report_language_changed())
        rl.addWidget(self.cmb_rep_lang)
        rl.addStretch()
        f.addRow(tr("Lingua del report:"), rl)
        self.chk_pdf = QCheckBox(tr("Crea anche il PDF (richiede Microsoft Word o LibreOffice)"))
        f.addRow("", self.chk_pdf)
        self.chk_rtf = QCheckBox(tr("Crea anche l'RTF (formato aperto, leggibile da qualsiasi programma di videoscrittura)"))
        self.chk_odt = QCheckBox(tr("Crea anche l'ODT (OpenDocument: LibreOffice, OpenOffice)"))
        self.chk_rtf.setToolTip(tr("Creato direttamente dal programma, non richiede Word"))
        self.chk_odt.setToolTip(tr("Richiede Microsoft Word o LibreOffice"))
        f.addRow("", self.chk_rtf)
        f.addRow("", self.chk_odt)
        v.addWidget(g)
        v.addStretch()
        sa = QScrollArea()
        sa.setWidgetResizable(True)
        sa.setFrameShape(QScrollArea.NoFrame)
        sa.setWidget(w)
        return sa

    def _group_summary(self):
        """Modello del pendio e grafici di sintesi fra scenari."""
        g = QGroupBox(tr("Modello e sintesi fra scenari (cap. 2 e 3)"))
        gl = QGridLayout(g)
        items = [("model_figure", "Modello del pendio a inizio report (cap. 2)",
                  "Geometria degli strati, falda e interventi; una figura per ogni modello diverso"),
                 ("summary_matrix", "Matrice dei dati di input modificati",
                  "Quali categorie di input cambiano in ogni scenario rispetto al riferimento"),
                 ("summary_delta", "Variazione % di Fs rispetto al riferimento", "Fs LEM e SRM"),
                 ("summary_balance", "Forze resistenti/agenti e bilancio sulla superficie critica",
                  "FTR, FTA e surplus/deficit dall'analisi di SSAP"),
                 ("summary_slide", "Dimensioni della massa instabile (tabella e grafico)",
                  "Peso, area, lunghezza della superficie e profondità massima"),
                 ("summary_surfaces", "Superfici registrate in fregs.tmp",
                  "Distribuzione dei Fs delle superfici registrate da SSAP, % sotto il Fs rif. e superfici in deficit nelle schede")]
        for k, (key, text, tip) in enumerate(items):
            c = QCheckBox(tr(text))
            c.setToolTip(tr(tip))
            self.chk[key] = c
            gl.addWidget(c, k // 2, k % 2)
        return g

    def _group_water(self):
        """Falda, pressione dei pori e mappa delle pressioni dei fluidi."""
        g = QGroupBox(tr("Falda e pressioni dei fluidi (solo per gli scenari con falda)"))
        gl = QGridLayout(g)
        for r, (key, text, tip) in enumerate((
                ("include_water", "Tabella di confronto della falda e della gestione degli acquiferi (cap. 4)",
                 "Multifalda, dissipazione, sovrapressione, filtrazione; piezometriche a confronto se diverse"),
                ("include_pore", "Pressione dei pori U lungo la superficie critica a confronto (cap. 5)",
                 "Solo se almeno uno scenario ha U > 0 alla base dei conci della superficie a Fs minimo"))):
            c = QCheckBox(tr(text))
            c.setToolTip(tr(tip))
            self.chk[key] = c
            gl.addWidget(c, r, 0, 1, 3)
        main = QCheckBox(tr("Mappa delle pressioni dei fluidi nelle schede:"))
        self.chk["include_fluid_map"] = main
        gl.addWidget(main, 2, 0)
        subs = []
        for col, (key, text, tip) in enumerate((
                ("fluid_map_redraw", "ridisegnata dai dati SSAP", "Grafico a colori da fluidmap_final.tmp"),
                ("fluid_map_ssap", "originale SSAP (PDF)", "Immagine di fluid_map_local.pdf")), 1):
            c = QCheckBox(tr(text))
            c.setToolTip(tr(tip))
            self.chk[key] = c
            subs.append(c)
            gl.addWidget(c, 2, col)
        gl.setColumnStretch(3, 1)
        main.toggled.connect(lambda on: [c.setEnabled(on) for c in subs])
        return g

    def _group_reinf(self):
        """Tiranti/ancoraggi, reti in aderenza (wiremesh) e terre armate (geosintetici/geogriglie)."""
        g = QGroupBox(tr("Tiranti, reti in aderenza e terre armate (solo per gli scenari che li contengono)"))
        gl = QGridLayout(g)
        rows = [
            [("include_anchors", "Tiranti/ancoraggi nelle schede: impostazioni, tabella e interazione con la "
                                 "superficie a Fs minimo", "Dati della TABELLA TIRANTI/ANCORAGGI e dei "
                                 "RISULTATI INTERAZIONI CON SISTEMA DI CHIODI e/o TIRANTI")],
            [("include_meshes", "Reti in aderenza (wiremesh) nelle schede: tabella e interazione con la "
                                "superficie a Fs minimo", "Dati della TABELLA WIREMESH e dei "
                                "RISULTATI INTERAZIONI CON SISTEMA WIREMESH")],
            [("include_grids", "Terre armate (geosintetici/geogriglie) nelle schede: tabella, controllo "
                               "geometrico e interazione con la superficie a Fs minimo",
              "Dati della TABELLA GEOSINTETICI (file .GRD) e dei RISULTATI INTERAZIONI CON SISTEMA DI "
              "GEOGRIGLIE/GEOSINTETICI")],
            [("reinf_on_section", "Disegna tiranti, reti e geosintetici sulle sezioni",
              "Tiranti: tratto libero sottile, tratto cementato spesso; reti lungo la topografia; "
              "geosintetici orizzontali dalla testa, risvolti tratteggiati"),
             ("reinf_zoom", "Sezione di dettaglio della zona degli interventi",
              "Seconda sezione ingrandita su tiranti, reti, geosintetici e palificate")],
            [("include_reinf_compare", "Tabella degli interventi a confronto tra scenari (cap. 4, "
                                       "comprese le palificate)",
              "Numero, caratteristiche principali e interazione con la superficie a Fs minimo")],
        ]
        for r, row in enumerate(rows):
            for col, (key, text, tip) in enumerate(row):
                c = QCheckBox(tr(text))
                c.setToolTip(tr(tip))
                self.chk[key] = c
                gl.addWidget(c, r, col, 1, 1 if len(row) > 1 else 2)
        self.chk["reinf_on_section"].toggled.connect(
            lambda *_: self.cmb_chart.currentIndex() == 4 and self._update_chart())
        return g

    def _group_loads(self):
        """Sovraccarichi in superficie (TABELLA SOVRACCARICHI IN SUPERFICIE del report SSAP)."""
        g = QGroupBox(tr("Sovraccarichi in superficie (solo per gli scenari che li contengono)"))
        gl = QGridLayout(g)
        for col, (key, text, tip) in enumerate((
                ("include_loads", "Sovraccarichi nelle schede e confronto tra scenari (cap. 4)",
                 "Dati della TABELLA SOVRACCARICHI IN SUPERFICIE (file .SVR): posizione, intensità, inclinazione"),
                ("loads_on_section", "Disegna i sovraccarichi su sezioni e modello",
                 "Frecce sulla topografia fra X1 e X2, lunghe in proporzione al carico e inclinate di α"))):
            c = QCheckBox(tr(text))
            c.setToolTip(tr(tip))
            self.chk[key] = c
            gl.addWidget(c, 0, col)
        self.chk["loads_on_section"].toggled.connect(
            lambda *_: self.cmb_chart.currentIndex() in (4, 9, 14) and self._update_chart())
        return g

    def _group_piles(self):
        """Opzioni dei grafici delle palificate (file pile*.tmp e nodi_spline_envelope_*.xls di SSAP)."""
        g = QGroupBox(tr("Palificate (solo per gli scenari con pali)"))
        gl = QGridLayout(g)
        main = QCheckBox(tr("Inserisci le palificate nelle schede: dati, risultati e grafici in funzione della profondità H"))
        self.chk["include_piles"] = main
        gl.addWidget(main, 0, 0, 1, 3)
        row = QHBoxLayout()
        row.addWidget(QLabel(tr("Grafici:")))
        self.chk_pile = {}
        for k, (_c, _f, _lab, title, _log) in PILE_QUANTITIES.items():
            c = QCheckBox({"Fmob": "Fpmob*", "Qzmax": "Qzmax*", "Qzmin": "Qzmin*",
                           "alphaM": "alphaM*", "Fs": "Fs"}[k])
            c.setToolTip(tr(title))
            self.chk_pile[k] = c
            row.addWidget(c)
        row.addStretch()
        gl.addLayout(row, 1, 0, 1, 3)
        sub = [("pile_points", "Nuvola di punti di tutte le superfici generate"),
               ("pile_log", "Scala logaritmica per Fpmob*, Qzmax*, Qzmin* (come SSAP)"),
               ("include_piles_compare", "Inviluppi a confronto tra scenari (cap. 5, se ≥ 2 scenari con pali)")]
        for j, (key, text) in enumerate(sub):
            c = QCheckBox(tr(text))
            self.chk[key] = c
            gl.addWidget(c, 2 + j // 2, j % 2)
        rt = QHBoxLayout()
        c = QCheckBox(tr("Tabella dei valori dell'inviluppo, passo (m):"))
        self.chk["pile_table"] = c
        self.sp_pile_step = QDoubleSpinBox()
        self.sp_pile_step.setRange(0.1, 5.0)
        self.sp_pile_step.setSingleStep(0.25)
        self.sp_pile_step.setDecimals(2)
        rt.addWidget(c)
        rt.addWidget(self.sp_pile_step)
        rt.addStretch()
        gl.addLayout(rt, 3, 1)
        widgets = list(self.chk_pile.values()) + [self.chk[k] for k, _ in sub] + [c, self.sp_pile_step]

        def toggle(on):
            for wdg in widgets:
                wdg.setEnabled(on)
        main.toggled.connect(toggle)
        return g

    # -------------------------------------------------------------- scenari
    def _ordered(self, only_checked=False):
        out = []
        for i in range(self.list.count()):
            it = self.list.item(i)
            if only_checked and it.checkState() != Qt.Checked:
                continue
            out.append(self.scenarios[it.data(Qt.UserRole)])
        return out

    def _current(self):
        it = self.list.currentItem()
        return self.scenarios.get(it.data(Qt.UserRole)) if it else None

    def _ref(self, scs):
        if not scs:
            return None
        key = self.cmb_ref.currentData()
        for sc in scs:
            if id(sc) == key:
                return sc
        return scs[0]

    def _add_scenario(self, sc, checked=True):
        self.scenarios[id(sc)] = sc
        it = QListWidgetItem(sc.label)
        it.setData(Qt.UserRole, id(sc))
        it.setFlags(it.flags() | Qt.ItemIsUserCheckable | Qt.ItemIsEditable | Qt.ItemIsDragEnabled)
        it.setCheckState(Qt.Checked if checked else Qt.Unchecked)
        it.setToolTip(sc.folder)
        self.list.blockSignals(True)
        self.list.addItem(it)
        self.list.blockSignals(False)

    def _load_folder(self, folder, label=None, note="", checked=True):
        try:
            sc = parse_scenario(folder)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, APP_NAME, tr("Impossibile leggere la cartella:\n{folder}\n\n{exc}").format(folder=folder, exc=exc))
            return None
        if label:
            sc.label = label
        sc.note = note
        self._add_scenario(sc, checked)
        return sc

    def open_parent(self):
        d = QFileDialog.getExistingDirectory(self, tr("Cartella madre con i risultati SSAP"),
                                             self.settings.value("last_dir", ""))
        if d:
            self._open_parent(d)

    def _open_parent(self, d):
        folders = scan_parent(d)
        if not folders:
            QMessageBox.information(self, APP_NAME, tr("Nessuna sottocartella con un report SSAP (.txt) trovata."))
            return
        self.list.clear()
        self.scenarios.clear()
        self.parent_dir = d
        self.settings.setValue("last_dir", d)
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            for f in folders:
                self._load_folder(f)
        finally:
            QApplication.restoreOverrideCursor()
        self.ed_out.setText(os.path.join(d, self._default_out_name()))
        self.list.setCurrentRow(0)
        self._refresh_all()
        self.statusBar().showMessage(tr("{n} scenari caricati da {d}").format(n=len(folders), d=d), 8000)

    def add_folder(self):
        d = QFileDialog.getExistingDirectory(self, tr("Cartella di risultati SSAP"),
                                             self.parent_dir or self.settings.value("last_dir", ""))
        if not d:
            return
        if self._load_folder(d):
            if not self.ed_out.text():
                self.ed_out.setText(os.path.join(os.path.dirname(d), self._default_out_name()))
            self.list.setCurrentRow(self.list.count() - 1)
            self._refresh_all()

    def reload_all(self):
        state = [(sc.folder, sc.label, sc.note, self.list.item(i).checkState() == Qt.Checked)
                 for i, sc in enumerate(self._ordered())]
        self.list.clear()
        self.scenarios.clear()
        for folder, label, note, chk in state:
            self._load_folder(folder, label, note, chk)
        self.list.setCurrentRow(0)
        self._refresh_all()

    def _move(self, delta):
        r = self.list.currentRow()
        n = r + delta
        if r < 0 or n < 0 or n >= self.list.count():
            return
        it = self.list.takeItem(r)
        self.list.insertItem(n, it)
        self.list.setCurrentRow(n)
        self._refresh_all()

    def _remove(self):
        r = self.list.currentRow()
        if r < 0:
            return
        it = self.list.takeItem(r)
        self.scenarios.pop(it.data(Qt.UserRole), None)
        self._refresh_all()

    def _item_changed(self, it):
        sc = self.scenarios.get(it.data(Qt.UserRole))
        if sc and it.text().strip() and it.text() != sc.label:
            sc.label = it.text().strip()
            self._refresh_all()
        else:
            self._refresh_views()

    def _label_edited(self):
        sc = self._current()
        if sc and self.ed_label.text().strip():
            sc.label = self.ed_label.text().strip()
            self.list.blockSignals(True)
            self.list.currentItem().setText(sc.label)
            self.list.blockSignals(False)
            self._refresh_all()

    def _note_edited(self):
        sc = self._current()
        if sc:
            sc.note = self.ed_note.toPlainText()

    # -------------------------------------------------------------- viste
    def _refresh_all(self):
        scs = self._ordered()
        keep = self.cmb_ref.currentData()
        self.cmb_ref.blockSignals(True)
        self.cmb_ref.clear()
        for sc in scs:
            self.cmb_ref.addItem(sc.label, id(sc))
        idx = self.cmb_ref.findData(keep)
        self.cmb_ref.setCurrentIndex(idx if idx >= 0 else 0)
        self.cmb_ref.blockSignals(False)
        self.lbl_parent.setText(self.parent_dir or (tr("Scenari aggiunti singolarmente") if scs else
                                                    tr("Nessuna cartella caricata")))
        self.act_gen.setEnabled(bool(scs))
        self._refresh_views()

    def _refresh_views(self):
        self._fill_summary()
        self._fill_compare()
        self._show_scenario()
        self._update_chart()

    def _fill_summary(self):
        scs = self._ordered(only_checked=True)
        ref = self._ref(scs)
        n = lambda v, d=3: cmp.num(v, d, False)  # noqa: E731
        hdr = [tr(h) for h in ("ID", "Scenario", "Fs min LEM", "λ", "Fs min SRM", "ΔFs vs rif.", "Fs rif.",
                               "Analisi deficit", "Motore di ricerca", "Kh", "Kv", "Rid. NTC", "Avvisi")]
        t = self.tbl_sum
        t.clear()
        t.setColumnCount(len(hdr))
        t.setHorizontalHeaderLabels(hdr)
        t.setRowCount(len(scs))
        for r, sc in enumerate(scs):
            d = ""
            if ref and ref.fs_min and sc.fs_min and sc is not ref:
                d = f"{(sc.fs_min - ref.fs_min) / ref.fs_min * 100:+.1f}%"
            # esito dell'analisi deficit/surplus di SSAP (non e' una verifica NTC: Manuale SSAP p. 134)
            ok = None if not sc.outcome_kind else sc.outcome_kind != "DEFICIT"
            vals = [f"S{r + 1}", sc.label + (tr(" (rif.)") if sc is ref else ""), cmp.fs_num(sc.fs_min, False),
                    n(sc.lambda_min, 3), cmp.fs_num(sc.fs_srm, False), d or "–", n(sc.fs_design, 2),
                    ("–" if ok is None else tr("Surplus") if ok else tr("Deficit")), sc.engine, n(sc.kh, 3), n(sc.kv, 3),
                    sc.ntc_label(short=True), "; ".join(sc.warnings)]
            for c, v in enumerate(vals):
                bg = ("#d9f2d9" if ok else "#f8d7da") if c == 7 and ok is not None else None
                t.setItem(r, c, _ro_item(v, bold=(c == 2), bg=bg,
                                         align=Qt.AlignLeft if c in (1, 8, 12) else Qt.AlignCenter))
        t.resizeColumnsToContents()
        t.horizontalHeader().setStretchLastSection(True)

    def _fill_compare(self):
        scs = self._ordered(only_checked=True)
        t = self.tbl_cmp
        t.clear()
        if not scs:
            t.setRowCount(0)
            t.setColumnCount(0)
            return
        ref = self._ref(scs)
        rows = []   # (label, [values], is_section)
        pr = [sc.calc_params() for sc in scs]
        rows.append(("PARAMETRI DI CALCOLO", None, True))
        for k in pr[0]:
            rows.append((k, [p[k] for p in pr], False))
        wp = [sc.water_params() for sc in scs]
        rows.append(("FALDA E GESTIONE ACQUIFERI", None, True))
        for k in wp[0]:
            rows.append((k, [p[k] for p in wp], False))
        if any(sc.loads for sc in scs):
            lp = [sc.load_params() for sc in scs]
            rows.append(("SOVRACCARICHI IN SUPERFICIE", None, True))
            for k in lp[0]:
                rows.append((k, [p[k] for p in lp], False))
        if any(sc.has_reinforcement for sc in scs):
            rp = [sc.reinf_params() for sc in scs]
            rows.append(("INTERVENTI DI STABILIZZAZIONE", None, True))
            for k in rp[0]:
                if any(p[k] not in ("", "0") for p in rp):
                    rows.append((k, [p[k] for p in rp], False))
        for st in cmp.all_strata(scs):
            used = cmp.used_params(scs, st)
            if not used:
                continue
            rows.append((tr("STRATO {st}").format(st=st), None, True))
            for c in used:
                rows.append((tr(STRATA_LABELS[c]), [cmp.num(cmp.strata_value(sc, st, c), 2, False) for sc in scs], False))
        rows.append(("RISULTATI", None, True))
        rows.append(("Fs min LEM", [cmp.num(sc.fs_min, 4, False) for sc in scs], False))
        rows.append(("Fs min SRM", [cmp.num(sc.fs_srm, 4, False) for sc in scs], False))
        ri = scs.index(ref)
        t.setColumnCount(len(scs) + 1)
        t.setHorizontalHeaderLabels([tr("Parametro")] + [f"S{i + 1} – {sc.label}" for i, sc in enumerate(scs)])
        t.setRowCount(len(rows))
        for r, (lab, vals, sec) in enumerate(rows):
            if sec:
                t.setItem(r, 0, _ro_item(tr(lab), bold=True, bg="#dbe5f1", align=Qt.AlignLeft))
                t.setSpan(r, 0, 1, len(scs) + 1)
                continue
            t.setItem(r, 0, _ro_item(tr(lab), bold=True, align=Qt.AlignLeft))
            for c, v in enumerate(vals):
                diff = v != vals[ri] and lab not in ("Fs min LEM", "Fs min SRM")
                t.setItem(r, c + 1, _ro_item(v or "–", bold=diff, bg="#ffe699" if diff else None))
        t.verticalHeader().setVisible(False)
        t.resizeColumnsToContents()
        for c in range(1, t.columnCount()):
            t.setColumnWidth(c, min(max(t.columnWidth(c), 140), 260))

    def _fs_format_changed(self):
        """Decimali/approssimazione dei Fs cambiati: valgono subito per la tabella di riepilogo e l'anteprima."""
        cmp.set_fs_format(self.sp_fs_dec.value(), self.cmb_fs_round.currentData() or "round")
        if hasattr(self, "tbl_sum"):
            self._fill_summary()
        if hasattr(self, "cmb_chart"):
            self._update_chart()

    def _read_samples(self):
        """Pulsante del Dettaglio: legge i campioni per cella (fsmap.tmp) dello scenario selezionato."""
        import ssap_parser as P
        sc = self._current()
        if not sc:
            return
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            P.fsmap_sample_counts(sc)
        finally:
            QApplication.restoreOverrideCursor()
        self._show_scenario()

    def _show_scenario(self):
        import ssap_parser as P
        sc = self._current()
        if sc and sc.fsmap_grid is not None and sc.fsmap_counts is None:
            P.fsmap_sample_counts(sc, cached_only=True)    # veloce: solo se i conteggi sono già in cache
        self.btn_samples.setEnabled(bool(sc) and sc.fsmap_grid is not None and sc.fsmap_counts is None
                                    and not sc.fsmap_counts_why)
        for w in (self.ed_label, self.ed_note):
            w.blockSignals(True)
        if not sc:
            self.ed_label.clear()
            self.ed_note.clear()
            self.lbl_folder.clear()
            self.tbl_info.setRowCount(0)
            self.tbl_strata.setRowCount(0)
            self.txt_diff.clear()
        else:
            self.ed_label.setText(sc.label)
            self.ed_note.setPlainText(sc.note)
            self.lbl_folder.setText(sc.report_path)
            yes = lambda flag: tr("sì") if flag else tr("no")  # noqa: E731
            info = [(tr(k), v) for k, v in sc.calc_params().items()] + [
                (tr("Falda") + " – " + tr(k), v) for k, v in sc.water_params().items()] + [
                (tr(k), v) for k, v in [

                ("Fs minimo LEM", cmp.num(sc.fs_min, 4, False)), ("λ", cmp.num(sc.lambda_min, 4, False)),
                ("Fs minimo SRM", cmp.num(sc.fs_srm, 4, False)), ("Esito", tv(sc.outcome)),
                ("Surplus/deficit min (kN/m)", cmp.num(sc.outcome_value, 1, False)),
                ("Superfici di scivolamento lette", str(len(sc.slips))),
                ("Superfici generate (fregs.tmp)", _surf_text(sc)),
                ("Forze interconcio: ρ max / verticali con ρ > 1", _forces_text(sc)),
                ("Mappe Fs disponibili", ", ".join(sc.fs_maps) or tr("nessuna")),
                ("U max sulla superficie critica (kPa)", cmp.num(sc.u_max, 1, False)),
                ("Mappa pressioni fluidi", ", ".join(x for x in (
                    "PDF SSAP" if sc.fluid_map else "",
                    tr("dati griglia") if sc.fluid_grid is not None else "") if x) or tr("nessuna")),
                ("Mappa Fs locale (dati SSAP)", tr("{tipo}, {metodo}, quantile {q}").format(
                    tipo=sc.fsmap_type, metodo=sc.fsmap_method or "–", q=sc.fsmap_quantile)
                 if sc.fsmap_grid is not None else tr("nessuna")),
                ("Campioni per cella della mappa (fsmap.tmp)", _samples_text(sc)),
                ("Palificate", tr("{n} – punti: {p}, inviluppi: {e}").format(
                    n=len(sc.piles), p=0 if sc.pile_points is None else len(sc.pile_points),
                    e=yes(sc.pile_envelope is not None)) if sc.piles else tr("nessuna")),
                ("Tiranti/ancoraggi", tr("{n} {tipo} – interazione con sup. Fs min: {hit}").format(
                    n=len(sc.anchors), tipo=tv(sc.anchor_type).lower(), hit=yes(sc.anchors_hit))
                 if sc.anchors else tr("nessuno")),
                ("Reti in aderenza (wiremesh)", tr("{n} – interazione con sup. Fs min: {hit}").format(
                    n=len(sc.meshes), hit=yes(sc.meshes_hit)) if sc.meshes else tr("nessuna")),
                ("Sovraccarichi", tr("{n} – risultante {t} kN/m").format(
                    n=len(sc.loads), t=cmp.num(sum(sc.load_resultant(x) for x in sc.loads), 1, False))
                 if sc.loads else tr("nessuno")),
                ("Terre armate (geosintetici)", tr("{n} – interazione con sup. Fs min: {hit}").format(
                    n=len(sc.grids), hit=yes(sc.grids_hit)) if sc.grids else tr("nessuna")),
                ("Discontinuità JRC", tr("{n} famiglie").format(n=len(sc.jrc)) if sc.jrc is not None else tr("nessuna")),
                ("Anomalie di calcolo", "–" if sc.anomalies is None else str(sc.anomalies)),
                ("Versione SSAP", f"{sc.ssap_version} build {sc.build}"), ("Data analisi", sc.date)]]
            t = self.tbl_info
            t.clear()
            t.setColumnCount(2)
            t.setHorizontalHeaderLabels([tr("Voce"), tr("Valore")])
            t.setRowCount(len(info))
            for r, (k, v) in enumerate(info):
                t.setItem(r, 0, _ro_item(k, bold=True, align=Qt.AlignLeft))
                t.setItem(r, 1, _ro_item(v or "–", align=Qt.AlignLeft))
            t.resizeColumnToContents(0)
            t.horizontalHeader().setStretchLastSection(True)
            t = self.tbl_strata
            t.clear()
            if sc.strata is not None:
                cols = [c for c in STRATA_COLS]
                t.setColumnCount(len(cols))
                t.setHorizontalHeaderLabels([tr(STRATA_LABELS[c]) for c in cols])
                t.setRowCount(len(sc.strata))
                t.setVerticalHeaderLabels([tr("Strato {i}").format(i=i) for i in sc.strata.index])
                for r, (_, row) in enumerate(sc.strata.iterrows()):
                    for c, col in enumerate(cols):
                        t.setItem(r, c, _ro_item(cmp.num(row[col], 2, False)))
                t.resizeColumnsToContents()
            scs = self._ordered()
            ref = self._ref(self._ordered(only_checked=True)) or (scs[0] if scs else None)
            if ref is None or ref is sc:
                self.txt_diff.setPlainText(tr("Questo è lo scenario di riferimento."))
            else:
                diffs = cmp.differences(ref, sc, False)
                self.txt_diff.setPlainText(tr("Differenze rispetto al riferimento «{ref}»:").format(ref=ref.label) + "\n"
                                           + ("\n".join("• " + d for d in diffs) if diffs else "• " + tr("nessuna")))
            if sc.warnings:
                self.txt_diff.appendPlainText("\n" + tr("Avvisi di lettura:") + "\n" + "\n".join("⚠ " + w for w in sc.warnings))
        for w in (self.ed_label, self.ed_note):
            w.blockSignals(False)
        if self.cmb_chart.currentIndex() in SCENARIO_CHARTS:
            self._update_chart()

    def _render_chart(self, path) -> bool:
        """Disegna il grafico scelto nella combo; False se non ci sono dati."""
        scs = self._ordered(only_checked=True)
        i = self.cmb_chart.currentIndex()
        fsd = next((s.fs_design for s in scs if s.fs_design), None)
        if i in SCENARIO_CHARTS:
            sc = self._current()
            if not sc:
                return False
            if i == 7:
                charts.fluid_map(sc, path)
            elif i == 4:
                charts.section_scenario(sc, path, reinf=self.chk["reinf_on_section"].isChecked(),
                                        loads=self.chk["loads_on_section"].isChecked())
            elif i == 9:
                if not sc.has_reinforcement:
                    raise ValueError(tr("lo scenario «{s}» non contiene palificate, tiranti, reti o geosintetici").format(s=sc.label))
                charts.section_scenario(sc, path, sc.label + ": " + tr("zona degli interventi"), zoom=True,
                                        loads=self.chk["loads_on_section"].isChecked())
            elif i == 14:
                charts.model_section(sc, path, loads=self.chk["loads_on_section"].isChecked())
            elif i == 5:
                charts.shear_profile(sc, path)
            elif i == 15:
                charts.interslice_forces(sc, path)
            elif i == 17:
                charts.surfaces_below(sc, path)
            elif i == 18:
                charts.fs_local_map(sc, path)
            elif i == 19:
                charts.fs_local_contours(sc, path)
            elif i == 20:
                ref = self._ref(self._ordered(only_checked=True)) or self._ref(self._ordered())
                if ref is None or ref is sc:
                    raise ValueError(tr("lo scenario selezionato è il riferimento: scegliere un altro scenario"))
                if self.cmb_delta_scale.currentData() == "single":
                    charts.fs_local_delta(sc, ref, path)
                else:   # anteprima con la scala comune agli scenari spuntati (in "entrambe" si mostra questa)
                    lim = charts.fsmap_delta_common_limit(self._ordered(only_checked=True) + [sc], ref)
                    charts.fs_local_delta(sc, ref, path, lim=lim, common=lim is not None)
            elif i == 21:
                ref = self._ref(self._ordered(only_checked=True)) or self._ref(self._ordered())
                if ref is None or ref is sc:
                    raise ValueError(tr("lo scenario selezionato è il riferimento: scegliere un altro scenario"))
                n = self.sp_min_samples.value()
                if self.cmb_delta_scale.currentData() == "single":
                    lim = None
                else:   # stessa scala della mappa completa (voce precedente), per confrontarle
                    lim = charts.fsmap_delta_common_limit(self._ordered(only_checked=True) + [sc], ref)
                QApplication.setOverrideCursor(Qt.WaitCursor)   # la prima lettura di fsmap.tmp richiede alcuni secondi
                try:
                    charts.fs_local_delta(sc, ref, path, lim=lim, common=lim is not None, min_samples=n)
                finally:
                    QApplication.restoreOverrideCursor()
            else:
                if not sc.piles:
                    raise ValueError(tr("lo scenario «{s}» non contiene palificate").format(s=sc.label))
                o = self._options()
                keys = o.pile_quantities or list(PILE_QUANTITIES)
                if not charts.pile_envelopes(sc, path, keys, show_points=o.pile_points, log=o.pile_log):
                    raise ValueError(tr("nessun dato delle palificate (pile*.tmp, nodi_spline_envelope_*.xls)"))
        elif not scs:
            return False
        elif i == 0:
            charts.fs_bars(scs, path, fsd)
        elif i == 1:
            charts.section_compare(scs, path)
        elif i == 2:
            charts.fs_top10(scs, path, fsd)
        elif i == 3:
            charts.local_fs(scs, path)
        elif i == 8:
            if not any(sc.water_table for sc in scs):
                raise ValueError(tr("nessuno scenario selezionato contiene la superficie piezometrica"))
            charts.water_compare(scs, path)
        elif i == 10:
            ref = self._ref(scs)
            charts.change_matrix_chart(scs, ref, cmp.change_matrix(ref, scs), path)
        elif i == 11:
            charts.fs_delta(scs, self._ref(scs), path)
        elif i == 12:
            charts.forces_balance(scs, path, fsd)
        elif i == 13:
            charts.slide_size(scs, path)
        elif i == 16:
            charts.fs_distribution(scs, path, fsd)
        return True

    def _update_chart(self):
        path = os.path.join(self.tmpdir, f"prev_{self.cmb_chart.currentIndex()}.png")
        try:
            # anteprima più definita del report, così resta nitida anche a schermo intero
            with charts.render_dpi(450):
                ok = self._render_chart(path)
            self.img.set_image(path if ok else None)
        except ValueError as exc:   # dati mancanti per il grafico scelto: avviso, non errore
            self.img.set_image(None)
            self.img.setText(str(exc)[:1].upper() + str(exc)[1:] + ".")
        except Exception as exc:  # noqa: BLE001
            self.img.set_image(None)
            self.img.setText(tr("Errore nel grafico: {e}").format(e=exc))

    def _chart_for_export(self):
        """Grafico corrente a 300 dpi (come nel report), oppure None."""
        path = os.path.join(self.tmpdir, f"export_{self.cmb_chart.currentIndex()}.png")
        try:
            with charts.render_dpi(300):
                ok = self._render_chart(path)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, tr("Grafico"), tr("Errore nel grafico: {e}").format(e=exc))
            return None
        if not ok:
            QMessageBox.information(self, tr("Grafico"), tr("Nessun grafico da esportare."))
            return None
        return path

    def _copy_chart(self):
        path = self._chart_for_export()
        if path:
            QApplication.clipboard().setPixmap(QPixmap(path))
            self.statusBar().showMessage(tr("Grafico copiato negli appunti: incollalo nella relazione con Ctrl+V"), 5000)

    def _save_chart(self):
        path = self._chart_for_export()
        if not path:
            return
        name = self.cmb_chart.currentText().replace(" ", "_").replace("(", "").replace(")", "")
        last = self.settings.value("last_png_dir", "")
        dest, _ = QFileDialog.getSaveFileName(self, tr("Salva grafico"), os.path.join(last or "", f"{name}.png"),
                                              tr("Immagine PNG (*.png)"))
        if dest:
            import shutil
            shutil.copyfile(path, dest)
            self.settings.setValue("last_png_dir", os.path.dirname(dest))
            self.statusBar().showMessage(tr("Grafico salvato: {p}").format(p=dest), 5000)

    # -------------------------------------------------------------- opzioni
    def _options(self) -> ReportOptions:
        o = ReportOptions()
        for k, e in self.f.items():
            setattr(o, k, e.text().strip())
        o.logo_path = self.ed_logo.text().strip()
        o.intro = self.ed_intro.toPlainText()
        o.conclusions = self.ed_concl.toPlainText()
        for k, c in self.chk.items():
            setattr(o, k, c.isChecked())
        o.fs_maps = [k for k, c in self.chk_maps.items() if c.isChecked()]
        o.pile_quantities = [k for k, c in self.chk_pile.items() if c.isChecked()]
        o.pile_step = round(self.sp_pile_step.value(), 2)
        o.make_pdf = self.chk_pdf.isChecked()
        o.make_rtf = self.chk_rtf.isChecked()
        o.make_odt = self.chk_odt.isChecked()
        o.language = self.cmb_rep_lang.currentData() or "it"
        o.fs_map_delta_scale = self.cmb_delta_scale.currentData() or "common"
        o.fs_map_delta_min_samples = self.sp_min_samples.value()
        o.fs_decimals = self.sp_fs_dec.value()
        o.fs_rounding = self.cmb_fs_round.currentData() or "round"
        scs = self._ordered(only_checked=True)
        ref = self._ref(scs)
        o.ref_index = scs.index(ref) if ref in scs else 0
        return o

    def _apply_options(self, d: dict):
        o = ReportOptions(**{k: v for k, v in d.items() if k in ReportOptions.__dataclass_fields__})
        for k, e in self.f.items():
            e.setText(getattr(o, k) or "")
        self.ed_logo.setText(o.logo_path)
        self.ed_intro.setPlainText(o.intro)
        self.ed_concl.setPlainText(o.conclusions)
        for k, c in self.chk.items():
            c.setChecked(bool(getattr(o, k)))
        for k, c in self.chk_maps.items():
            c.setChecked(k in o.fs_maps)
        for k, c in self.chk_pile.items():
            c.setChecked(k in o.pile_quantities)
        self.sp_pile_step.setValue(float(o.pile_step or 0.5))
        for k in ("include_piles", "include_fluid_map"):
            self.chk[k].toggled.emit(self.chk[k].isChecked())
        self.chk_pdf.setChecked(o.make_pdf)
        self.chk_rtf.setChecked(o.make_rtf)
        self.chk_odt.setChecked(o.make_odt)
        lang = d.get("language") or "it"
        self.cmb_rep_lang.setCurrentIndex(max(0, self.cmb_rep_lang.findData(lang)))
        self.cmb_delta_scale.setCurrentIndex(max(0, self.cmb_delta_scale.findData(o.fs_map_delta_scale)))
        self.cmb_delta_scale.setEnabled(self.chk["fs_map_delta"].isChecked())
        self.sp_min_samples.setValue(int(o.fs_map_delta_min_samples or charts.FSMAP_MIN_SAMPLES))
        for wdg in (self.sp_fs_dec, self.cmb_fs_round):
            wdg.blockSignals(True)
        self.sp_fs_dec.setValue(int(o.fs_decimals or cmp.FS_DECIMALS_DEFAULT))
        self.cmb_fs_round.setCurrentIndex(max(0, self.cmb_fs_round.findData(o.fs_rounding)))
        for wdg in (self.sp_fs_dec, self.cmb_fs_round):
            wdg.blockSignals(False)
        self._fs_format_changed()
        self.chk["fs_map_delta_filter"].setEnabled(self.chk["fs_map_delta"].isChecked())

    def _default_out_name(self):
        return appinfo.REPORT_FILE.get(self.cmb_rep_lang.currentData(), appinfo.REPORT_FILE["it"])

    def _report_language_changed(self):
        """Cambio della lingua del report fatto dall'utente: separatore decimale e, se il nome del
        file e' ancora uno di quelli predefiniti, nome predefinito della nuova lingua."""
        self.chk["decimal_comma"].setChecked(self.cmb_rep_lang.currentData() == "it")
        cur = self.ed_out.text().strip()
        if cur and os.path.basename(cur) in appinfo.REPORT_FILE.values():
            self.ed_out.setText(os.path.join(os.path.dirname(cur), self._default_out_name()))

    # -------------------------------------------------------------- lingua
    def _change_gui_language(self):
        code = self.cmb_gui_lang.currentData()
        if code == i18n.gui_language():
            return
        if self.worker and self.worker.is_running():   # protezione: il combo e' disattivato durante la generazione
            self.cmb_gui_lang.blockSignals(True)
            self.cmb_gui_lang.setCurrentIndex(self.cmb_gui_lang.findData(i18n.gui_language()))
            self.cmb_gui_lang.blockSignals(False)
            return
        i18n.set_gui_language(code)
        self.settings.setValue("gui_lang", code)
        self._save_settings()
        new = MainWindow()
        self._transfer_to(new)
        new.setWindowIcon(self.windowIcon())
        if self.isMaximized():
            new.showMaximized()
        else:
            new.setGeometry(self.geometry())
            new.show()
        _WINDOWS.append(new)
        self.close()

    def _transfer_to(self, new):
        """Copia nella nuova finestra scenari, opzioni e stato della vista."""
        new.parent_dir = self.parent_dir
        for i in range(self.list.count()):
            it = self.list.item(i)
            new._add_scenario(self.scenarios[it.data(Qt.UserRole)], it.checkState() == Qt.Checked)
        opts = asdict(self._options())
        opts["language"] = self.cmb_rep_lang.currentData() or "it"
        new._apply_options(opts)
        new.ed_out.setText(self.ed_out.text())
        new._refresh_all()
        ref = self.cmb_ref.currentData()
        idx = new.cmb_ref.findData(ref)
        if idx >= 0:
            new.cmb_ref.setCurrentIndex(idx)
        new.list.setCurrentRow(self.list.currentRow())
        new.cmb_chart.setCurrentIndex(self.cmb_chart.currentIndex())
        new.tabs.setCurrentIndex(self.tabs.currentIndex())

    def _pick_logo(self):
        p, _ = QFileDialog.getOpenFileName(self, tr("Logo"), "", tr("Immagini (*.png *.jpg *.jpeg *.bmp)"))
        if p:
            self.ed_logo.setText(p)

    def _pick_out(self):
        p, _ = QFileDialog.getSaveFileName(self, tr("Salva report come"), self.ed_out.text() or self.parent_dir,
                                           tr("Documento Word (*.docx)"))
        if p:
            if not p.lower().endswith(".docx"):
                p += ".docx"
            self.ed_out.setText(p)

    # -------------------------------------------------------------- progetto
    def _project_dict(self):
        return {
            "app": APP_NAME, "version": APP_VERSION, "parent_dir": self.parent_dir,
            "scenarios": [{"folder": sc.folder, "label": sc.label, "note": sc.note,
                           "checked": self.list.item(i).checkState() == Qt.Checked}
                          for i, sc in enumerate(self._ordered())],
            "reference": getattr(self._ref(self._ordered(only_checked=True)), "folder", None),
            "output": self.ed_out.text(),
            "options": asdict(self._options()),
        }

    def save_project(self):
        start = os.path.join(self.parent_dir or "", tr("scenari") + PROJECT_EXT)
        p, _ = QFileDialog.getSaveFileName(self, tr("Salva progetto"), start,
                                           tr("Progetto {name}").format(name=APP_NAME) + f" (*{PROJECT_EXT})")
        if not p:
            return
        if not p.endswith(PROJECT_EXT):
            p += PROJECT_EXT
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(self._project_dict(), fh, ensure_ascii=False, indent=2)
        self.statusBar().showMessage(tr("Progetto salvato: {p}").format(p=p), 6000)

    def load_project(self):
        p, _ = QFileDialog.getOpenFileName(self, tr("Apri progetto"), self.parent_dir or self.settings.value("last_dir", ""),
                                           tr("Progetto {name}").format(name=APP_NAME) + f" ({PROJECT_FILTER_EXTS})")
        if not p:
            return
        try:
            with open(p, "r", encoding="utf-8") as fh:
                d = json.load(fh)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, APP_NAME, tr("Progetto non leggibile:") + f"\n{exc}")
            return
        self.list.clear()
        self.scenarios.clear()
        self.parent_dir = d.get("parent_dir", "")
        missing = []
        for s in d.get("scenarios", []):
            if os.path.isdir(s["folder"]):
                self._load_folder(s["folder"], s.get("label"), s.get("note", ""), s.get("checked", True))
            else:
                missing.append(s["folder"])
        self._apply_options(d.get("options", {}))
        self.ed_out.setText(d.get("output", ""))
        self._refresh_all()
        ref = d.get("reference")
        for i in range(self.cmb_ref.count()):
            if self.scenarios[self.cmb_ref.itemData(i)].folder == ref:
                self.cmb_ref.setCurrentIndex(i)
        self.list.setCurrentRow(0)
        if missing:
            QMessageBox.warning(self, APP_NAME, tr("Cartelle non trovate:") + "\n" + "\n".join(missing))

    # -------------------------------------------------------------- report
    def generate(self):
        scs = self._ordered(only_checked=True)
        if not scs:
            QMessageBox.information(self, APP_NAME, tr("Seleziona almeno uno scenario."))
            return
        out = self.ed_out.text().strip()
        if not out:
            self._pick_out()
            out = self.ed_out.text().strip()
            if not out:
                return
        if not out.lower().endswith(".docx"):
            out += ".docx"
            self.ed_out.setText(out)
        for p in (out, os.path.splitext(out)[0] + ".pdf"):
            if os.path.exists(p):
                try:
                    with open(p, "a"):
                        pass
                except OSError:
                    QMessageBox.warning(self, APP_NAME, tr("Il file è aperto in un altro programma:\n{p}\n\n"
                                                           "Chiudilo e riprova.").format(p=p))
                    return
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        self._save_settings()
        opts = self._options()
        self.act_gen.setEnabled(False)
        self.cmb_gui_lang.setEnabled(False)
        self.progress.setVisible(True)
        self.progress.setValue(0)
        self.worker = ReportWorker(scs, opts, out)
        self.worker.progress.connect(self._on_progress, Qt.QueuedConnection)
        self.worker.finished.connect(self._on_done, Qt.QueuedConnection)
        self.worker.failed.connect(self._on_fail, Qt.QueuedConnection)
        self.worker.start()

    def _on_progress(self, pct, msg):
        self.progress.setValue(pct)
        self.statusBar().showMessage(msg)

    def _on_done(self, res):
        self.progress.setVisible(False)
        self.act_gen.setEnabled(True)
        self.cmb_gui_lang.setEnabled(True)
        self.statusBar().showMessage(tr("Report creato"), 8000)
        box = QMessageBox(self)
        box.setWindowTitle(APP_NAME)
        box.setIcon(QMessageBox.Information)
        txt = tr("Report creato:") + f"\n{res['docx']}"
        for k in ("pdf", "rtf", "odt"):
            if res.get(k):
                txt += f"\n{res[k]}"
        if res.get("messages"):
            txt += "\n\n" + tr("Note:") + "\n" + "\n".join(res["messages"])
        box.setText(txt)
        b_word = box.addButton(tr("Apri Word"), QMessageBox.ActionRole)
        b_pdf = box.addButton(tr("Apri PDF"), QMessageBox.ActionRole) if res.get("pdf") else None
        b_dir = box.addButton(tr("Apri cartella"), QMessageBox.ActionRole)
        box.addButton(tr("Chiudi"), QMessageBox.RejectRole)
        box.exec()
        c = box.clickedButton()
        target = {b_word: res["docx"], b_dir: os.path.dirname(res["docx"])}
        if b_pdf:
            target[b_pdf] = res["pdf"]
        if c in target:
            QDesktopServices.openUrl(QUrl.fromLocalFile(target[c]))

    def _on_fail(self, err):
        self.progress.setVisible(False)
        self.act_gen.setEnabled(True)
        self.cmb_gui_lang.setEnabled(True)
        self.statusBar().showMessage(tr("Errore nella generazione del report"))
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Critical)
        box.setWindowTitle(APP_NAME)
        box.setText(tr("Errore durante la generazione del report."))
        box.setDetailedText(err)
        box.exec()

    # -------------------------------------------------------------- settings
    def _load_settings(self):
        d = self.settings.value("options_json", "")
        try:
            opts = json.loads(d) if d else {}
        except ValueError:
            opts = {}
        base = asdict(ReportOptions())
        # i testi del singolo lavoro non vengono ricordati, solo i dati ricorrenti
        for k in ("project", "client", "location", "intro", "conclusions", "date"):
            opts.pop(k, None)
        # titolo e sottotitolo predefiniti delle versioni precedenti: sostituiti dai nuovi (2026-11-14)
        for k, old in (("title", "Verifica di stabilità del pendio"),
                       ("subtitle", "Confronto dei risultati delle analisi SSAP")):
            if opts.get(k) == old:
                opts.pop(k)
        if "language" not in opts:   # prima installazione: report nella lingua dell'interfaccia
            base["language"] = i18n.gui_language()
            base["decimal_comma"] = i18n.gui_language() == "it"
        base.update(opts)
        self._apply_options(base)

    def _save_settings(self):
        self.settings.setValue("options_json", json.dumps(asdict(self._options()), ensure_ascii=False))

    def about(self):
        QMessageBox.about(self, APP_NAME,
                          f"<b>{APP_NAME} {APP_VERSION}</b><br>{appinfo.subtitle(i18n.gui_language())}<br><br>"
                          + tr("Confronto dei risultati di più verifiche di stabilità eseguite con "
                               "SSAP (L. Borselli, www.ssap.eu) e generazione di un report Word/PDF.") + "<br><br>"
                          + tr("Formato report supportato: SSAP 6.1 (struttura tabelle del 13/07/2026)."))

    def closeEvent(self, e):  # noqa: N802
        if self.worker and self.worker.is_running():
            QMessageBox.information(self, APP_NAME, tr("Attendi la fine della generazione del report."))
            e.ignore()
            return
        self._save_settings()
        if self in _WINDOWS and len(_WINDOWS) > 1:
            _WINDOWS.remove(self)
        super().closeEvent(e)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)
    app.setFont(QFont("Segoe UI", 9))
    i18n.set_gui_language(open_settings().value("gui_lang", "it") or "it")
    w = MainWindow()
    _WINDOWS.append(w)
    w.setWindowIcon(app.style().standardIcon(QStyle.SP_FileDialogDetailedView))
    w.show()
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
        w._open_parent(sys.argv[1])
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
