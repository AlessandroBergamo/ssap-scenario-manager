"""Lettura dei risultati di una verifica SSAP (report .txt + file accessori).

Il formato di riferimento e' quello di SSAP 6.1
("Ultima Revisione struttura tabelle del report: 13 luglio 2026").
Tutta la logica che dipende dal formato del report e' in questo file:
se il formato cambia, va aggiornato solo qui.
"""
from __future__ import annotations

import glob
import os
import re
import tempfile
from dataclasses import dataclass, field

import pandas as pd

from i18n import tr, tv

REPORT_SIGNATURE = "# Report Generale Risultati di Verifica di stabilita"

STRATA_COLS = ["phi", "c", "cu", "gamma", "gamma_sat", "str_idx", "sigci", "gsi", "mi", "d"]
STRATA_LABELS = {
    "phi": "φ' (°)", "c": "c' (kPa)", "cu": "Cu (kPa)", "gamma": "γ (kN/m³)",
    "gamma_sat": "γsat (kN/m³)", "str_idx": "STR_IDX", "sigci": "σci (MPa)",
    "gsi": "GSI", "mi": "mi", "d": "D",
}

CONCI_COLS = ["X", "dx", "alpha", "W", "ru", "U", "phi", "c_cu"]
CONCI_LABELS = ["X (m)", "dx (m)", "α (°)", "W (kN/m)", "ru (-)", "U (kPa)", "φ' (°)", "c'/Cu (kPa)"]
FORCES_COLS = ["X", "ht", "yt", "yt1", "E", "T", "E1", "rho", "FS_qFEM", "FS_pqPATH"]
FORCES_LABELS = ["X (m)", "ht (m)", "yt (m)", "yt' (-)", "E (kN/m)", "T (kN/m)", "E' (kN)",
                 "ρ (-)", "Fs qFEM", "Fs p-qPATH"]
SHEAR_COLS = ["X", "dx", "dl", "alpha", "TauStress", "TauF", "TauStrength", "TauS"]
SHEAR_LABELS = ["X (m)", "dx (m)", "dl (m)", "α (°)", "τ agente (kPa)", "T agente (kN/m)",
                "τ resistente (kPa)", "T resistente (kN/m)"]
HOEK_COLS = ["sigmaN", "tau", "phi", "c"]
HOEK_LABELS = ["σn' (kPa)", "τ resistenza (kPa)", "φ' eq. (°)", "c' eq. (kPa)"]

# Palificate: grandezze lette da pile*.tmp (nuvola di punti) e nodi_spline_envelope_*.xls (inviluppo)
PILE_POINT_COLS = ["palo", "H", "Fp", "Fpmob", "E", "Fpmob_s", "alphaM", "Qzmin", "Qzmax", "Tstress", "Fs"]
PILE_QUANTITIES = {   # chiave -> (colonna nuvola, file inviluppo, etichetta asse, titolo, scala log)
    "Fmob": ("Fpmob_s", "Fmob", "Fpmob* (kN/m)", "Reazione mobilitata Fpmob*", True),
    "Qzmax": ("Qzmax", "Qzmax", "Qzmax* (kN/m)", "Spinta sui pali Qzmax*", True),
    "Qzmin": ("Qzmin", "Qzmin", "Qzmin* (kN/m)", "Spinta sui pali Qzmin*", True),
    "alphaM": ("alphaM", "alphaM", "alphaM* (-)", "Alpha mobilitato alphaM*", False),
    "Fs": ("Fs", "Fs", "Fs (-)", "Fattore di sicurezza delle superfici", False),
}
PILE_TABLE_COLS = ["n", "x", "y", "L", "D", "D2", "D1", "fNTC"]

# Tiranti/ancoraggi (TABELLA TIRANTI/ANCORAGGI) e reti in aderenza (TABELLA WIREMESH)
ANCHOR_COLS = ["n", "x", "y", "beta", "L", "T", "Lc", "K"]
ANCHOR_LABELS = ["N.", "X testa (m)", "Y testa (m)", "β (°)", "L (m)", "T prog. (kN/m)",
                 "L cementata (%)", "K (-)"]
MESH_COLS = ["n", "x1", "x2", "Tr", "alpha", "epsR", "FsT", "Trt", "epsRt"]
MESH_LABELS = ["N.", "da X1 (m)", "a X2 (m)", "Tr (kN/m)", "α mob. (-)", "εR (-)", "FsT (-)",
               "Trt (kN/m)", "εRt (-)"]
# Terre armate: geosintetici/geogriglie (TABELLA GEOSINTETICI, file .GRD; Manuale SSAP par. 2.4.4 e 3.4.4)
GRID_COLS = ["n", "x", "y", "L", "T", "fb", "fds", "Lws", "Lwd", "omega"]
GRID_LABELS = ["N.", "X testa (m)", "Y testa (m)", "L (m)", "T prog. (kN/m)", "fb (-)", "fds (-)",
               "Lws (m)", "Lwd (m)", "ω (-)"]
# Sovraccarichi in superficie (TABELLA SOVRACCARICHI IN SUPERFICIE, file .SVR; Manuale SSAP par. 3.4.2)
LOAD_COLS = ["n", "x1", "x2", "q1", "q2", "alpha", "wsh1", "wsh2", "wsv1", "wsv2"]
LOAD_LABELS = ["N.", "X1 (m)", "X2 (m)", "q in X1 (kPa)", "q in X2 (kPa)", "α (°)", "WsH1 (kN/m)",
               "WsH2 (kN/m)", "WsV1 (kN/m)", "WsV2 (kN/m)"]
# Discontinuita' per il criterio JRC (Barton-Bandis, 1991)
JRC_COLS = ["strato", "JRC", "JCS", "phir", "L0", "L", "beta", "dbeta", "rock_bridge"]
JRC_LABELS = ["Strato", "JRC", "JCS (MPa)", "φr (°)", "L0 (m)", "L (m)", "β (°)", "Δβ (°)",
              "Ponti di roccia (%)"]

FSMAP_TYPES = {
    "LEM": "Mappa Fs locale – metodo LEM (Borselli 2018)",
    "qFEM": "Mappa Fs locale – metodo qFEM",
    "p-qFEM": "Mappa Fs locale – metodo p-qFEM",
    "OSR": "Mappa OSR (Over Stress Ratio)",
}

_NUM = re.compile(r"^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$")


def _is_num(tok: str) -> bool:
    return bool(_NUM.match(tok))


def _f(tok: str):
    try:
        return float(tok)
    except (TypeError, ValueError):
        return None


@dataclass
class SlipSurface:
    n: int
    fs: float
    lam: float | None
    points: list  # [(x, y), ...]


@dataclass
class Scenario:
    folder: str
    report_path: str
    label: str = ""
    note: str = ""
    # intestazione
    ssap_version: str = ""
    build: str = ""
    date: str = ""
    location: str = ""
    description: str = ""
    model_file: str = ""
    # geometria
    surfaces: dict = field(default_factory=dict)   # nome -> [(x,y)]
    water_table: list = field(default_factory=list)
    multi_water: str = ""
    tension_crack: str = ""
    filtration: str = ""
    filtration_method: str = ""
    fluid_unit_weight: float | None = None
    excluded_strata: str = ""                       # strati esclusi da acquifero e pressione dei pori
    submerged_exclusion: str = ""                   # esclusione sovraccarico pendio sommerso
    dissip_a: float | None = None                   # funzione di dissipazione superficiale delle pressioni
    dissip_k: float | None = None
    u0_min: float | None = None
    overpressure: float | None = None               # coeff. di sovrapressione oltre l'idrostatica
    dissip_limit: str = ""                          # limitazione della dissipazione a pressione idrostatica
    fluid_map: str = ""                             # fluid_map_local.pdf prodotto da SSAP
    fluid_grid: object = None                       # numpy 2D di Uo (kPa): riga = Y, colonna = X
    fluid_extent: tuple | None = None               # (x0, dx, y0, dy) della griglia
    # ultima mappa del Fs locale calcolata da SSAP (fsmap_final.tmp + fsmap.gnuplot.plt)
    fsmap_grid: object = None                       # numpy 2D (riga = Y, colonna = X); 0 = nessun dato
    fsmap_extent: tuple | None = None               # (x0, dx, y0, dy) della griglia
    fsmap_type: str = ""                            # LEM / qFEM / p-qFEM / OSR (dal nome del PDF di uscita)
    fsmap_method: str = ""                          # testo di SSAP, es. "local LEM", "OSR p-qPATH"
    fsmap_quantile: float | None = None             # quantile usato da SSAP per la mappatura
    # campioni per cella della mappa (letti da fsmap.tmp solo quando servono: vedi fsmap_sample_counts)
    fsmap_counts: object = None                     # numpy 2D, stessa griglia di fsmap_grid
    fsmap_counts_why: str = ""                      # motivo per cui i campioni non sono disponibili
    # parametri geotecnici
    strata: pd.DataFrame | None = None
    ntc_reduction: bool = False      # True se SSAP ha applicato una riduzione NTC (a tutti gli strati o solo alle rocce)
    ntc_mode: str = ""               # "off" / "rock" (solo ammassi rocciosi, Manuale SSAP p. 217) / "all"
    ntc_text: str = ""
    # ricerca e calcolo
    engine: str = ""
    engine_full: str = ""
    filtering: str = ""
    seg_length: str = ""
    start_range: str = ""
    y_min: str = ""
    end_range: str = ""
    n_surfaces: int | None = None
    method: str = ""
    exploration: str = ""
    kh: float | None = None
    kv: float | None = None         # con segno (negativo se SSAP scrive "assunto Negativo")
    kv_sign: str = ""               # "+" / "-" come dichiarato da SSAP, "" se non indicato
    c_ratio: float | None = None
    f_top: float | None = None
    f_base: float | None = None
    # risultati
    slips: list = field(default_factory=list)       # [SlipSurface]
    fs_design: float | None = None
    deficit: pd.DataFrame | None = None
    outcome: str = ""
    outcome_kind: str = ""          # SURPLUS / DEFICIT
    outcome_value: float | None = None
    conci: pd.DataFrame | None = None
    forces: pd.DataFrame | None = None
    # tutte le superfici generate (fregs.tmp): Fs e bilancio FTR - Fs rif.*FTA per ciascuna
    surf_fs: object = None                          # numpy 1D
    surf_balance: object = None                     # numpy 1D (kN/m)
    surf_below: list = field(default_factory=list)  # [(fs, [(x, y), ...])] con Fs < Fs rif. (al massimo SURF_BELOW_MAX)
    surf_below_total: int = 0                       # quante sono in tutto le superfici con Fs < Fs rif.
    shear: pd.DataFrame | None = None
    hoek: dict = field(default_factory=dict)        # strato -> DataFrame
    fs_srm: float | None = None
    fs_maps: dict = field(default_factory=dict)     # tipo -> percorso pdf
    sup_min_srm: list = field(default_factory=list)
    anomalies: int | None = None
    piles: list = field(default_factory=list)            # [{n, x, y, L, D, D2, D1, fNTC}]
    pile_method: str = ""
    pile_results: list = field(default_factory=list)     # [{n, text, values: [(descrizione, valore)]}]
    pile_points: pd.DataFrame | None = None              # nuvola di punti (tutte le superfici)
    pile_envelope: pd.DataFrame | None = None            # H + una colonna per grandezza (quantile 0.999)
    # tiranti/ancoraggi
    anchors: list = field(default_factory=list)          # [{n, x, y, beta, L, T, Lc, K}]
    anchor_type: str = ""                                # Passivi / Attivi
    anchor_distribution: str = ""                        # distribuzione della forza resistente
    anchor_auto: str = ""                                # calcolo automatico mobilizzazione
    anchor_results: dict = field(default_factory=dict)   # {text, table: DataFrame|None, legend: {col: descr}}
    # reti in aderenza (wiremesh)
    meshes: list = field(default_factory=list)           # [{n, x1, x2, Tr, alpha, epsR, FsT, Trt, epsRt}]
    mesh_results: dict = field(default_factory=dict)
    # terre armate: geosintetici/geogriglie
    grids: list = field(default_factory=list)            # [{n, x, y, L, T, fb, fds, Lws, Lwd, omega}]
    grid_auto: str = ""                                  # procedura automatica di mobilizzazione della forza
    grid_results: dict = field(default_factory=dict)
    # sovraccarichi in superficie
    loads: list = field(default_factory=list)            # [{n, x1, x2, q1, q2, alpha, wsh1, wsh2, wsv1, wsv2}]
    # discontinuita' JRC
    jrc: pd.DataFrame | None = None
    warnings: list = field(default_factory=list)

    # ------------------------------------------------------------ comodita'
    @property
    def fs_min(self):
        return self.slips[0].fs if self.slips else None

    @property
    def lambda_min(self):
        return self.slips[0].lam if self.slips else None

    @property
    def folder_name(self):
        return os.path.basename(os.path.normpath(self.folder))

    @property
    def is_seismic(self):
        return bool((self.kh or 0) > 0 or abs(self.kv or 0) > 0)

    def calc_params(self) -> dict:
        """Parametri di calcolo confrontabili fra scenari (etichetta -> valore testo)."""
        return {
            "File modello (.mod)": self.model_file,
            "Motore di ricerca": self.engine_full or self.engine,
            "Metodo di calcolo": self.method,
            "Esplorazione (λ0, Fs0)": tv(self.exploration),
            "Superfici generate": "" if self.n_surfaces is None else f"{self.n_surfaces}",
            "Filtraggio superfici": tv(self.filtering),
            "Lungh. media segmenti (m)": self.seg_length,
            "Intervallo inizio (Xmin..Xmax)": self.start_range,
            "Intervallo termine (Xmin..Xmax)": self.end_range,
            "Ymin considerato": self.y_min,
            "Kh": _fmt(self.kh, 4),
            "Kv": _fmt(self.kv, 4) + (f" ({tr('assunto negativo') if self.kv_sign == '-' else tr('assunto positivo')})"
                                     if self.kv_sign and self.kv else ""),
            "c = Kv/Kh": _fmt(self.c_ratio, 3),
            "Riduzione NTC2018/EC7": self.ntc_label(upper=True),
            "Fs di riferimento (analisi deficit)": _fmt(self.fs_design, 3),
        }

    def ntc_label(self, upper=False, short=False) -> str:
        """Riduzione NTC per tabelle e confronti: distingue "solo ammassi rocciosi" da "tutti gli strati"."""
        if not self.ntc_reduction:
            return tr("No") if short else tr("NON ATTIVA") if upper else tr("Non attiva")
        if self.ntc_mode == "rock":
            return tr("Solo rocce") if short else (tr("ATTIVA (solo ammassi rocciosi)") if upper
                                                     else tr("Attiva (solo ammassi rocciosi)"))
        return tr("Sì") if short else tr("ATTIVA") if upper else tr("Attiva")

    @property
    def filtration_on(self):
        return self.filtration == "ATTIVATO"

    @property
    def u_max(self):
        """Pressione dei pori massima alla base dei conci della superficie critica (kPa)."""
        if self.conci is None or self.conci.empty:
            return None
        return float(self.conci["U"].max())

    def water_params(self) -> dict:
        """Falda e gestione acquiferi, confrontabili fra scenari (etichetta -> valore testo)."""
        wt = tr("assente")
        if self.water_table:
            ys = [p[1] for p in self.water_table]
            wt = tr("{n} punti, Y {a}…{b} m").format(n=len(self.water_table), a=_fmt(min(ys), 2), b=_fmt(max(ys), 2))
        return {
            "Superficie piezometrica": wt,
            "Multifalda": tv(self.multi_water),
            "Strati esclusi da acquifero": self.excluded_strata or tr("nessuno"),
            "Escl. sovraccarico pendio sommerso": tv(self.submerged_exclusion),
            "Tension crack riempito d'acqua": tv(self.tension_crack),
            "Peso unitario fluido (kN/m³)": _fmt(self.fluid_unit_weight, 2),
            "Dissipazione: coefficiente A": _fmt(self.dissip_a, 4),
            "Dissipazione: coefficiente K": _fmt(self.dissip_k, 6),
            "Pressione minima Uo,min (kPa)": _fmt(self.u0_min, 2),
            "Coeff. di sovrapressione": _fmt(self.overpressure, 2),
            "Dissipazione limitata a press. idrostatica": tv(self.dissip_limit),
            "Effetto di filtrazione": tv(self.filtration),
            "Metodo di filtrazione": tv(self.filtration_method) if self.filtration_on else "",
        }

    def load_resultant(self, ld):
        """Risultante (kN/m per metro di fronte) del carico trapezio q1-q2 fra X1 e X2."""
        return (ld["q1"] + ld["q2"]) / 2 * abs(ld["x2"] - ld["x1"])

    def load_params(self) -> dict:
        """Sovraccarichi in superficie, confrontabili fra scenari (etichetta -> valore testo)."""
        ls = self.loads

        def rng(keys, nd):
            vals = [p[k] for p in ls for k in keys if p.get(k) is not None]
            if not vals:
                return ""
            lo, hi = min(vals), max(vals)
            return _fmt(lo, nd) if lo == hi else f"{_fmt(lo, nd)}…{_fmt(hi, nd)}"
        return {
            "Sovraccarichi (n.)": str(len(ls)),
            "Sovraccarichi: tratti X1–X2 (m)": "; ".join(f"{_fmt(p['x1'], 2)}–{_fmt(p['x2'], 2)}" for p in ls),
            "Sovraccarichi: intensità q (kPa)": rng(("q1", "q2"), 2),
            "Sovraccarichi: inclinazione α (°)": rng(("alpha",), 1),
            "Sovraccarichi: risultante complessiva (kN/m)": _fmt(sum(self.load_resultant(p) for p in ls), 1)
            if ls else "",
        }

    @property
    def has_reinforcement(self):
        return bool(self.piles or self.anchors or self.meshes or self.grids)

    @property
    def grids_hit(self):
        """True se la superficie a Fs minimo interagisce con i geosintetici (tabella interazioni presente)."""
        t = self.grid_results.get("table")
        return t is not None and not t.empty

    def grid_extent(self, g):
        """(x_inizio, x_fine, y) del tratto principale del geosintetico, orizzontale dalla testa verso
        l'interno del pendio (verso +X, oppure -X se il pendio ha il monte a sinistra)."""
        sgn = self.grid_direction(g)
        return g["x"], g["x"] + sgn * g["L"], g["y"]

    def grid_direction(self, g):
        for sgn in (1, -1):
            ty = self.topo_y(g["x"] + sgn * g["L"] * 0.5)
            if ty is not None and ty >= g["y"] - 1e-6:
                return sgn
        return 1

    def grids_crossed(self) -> list:
        """Numeri dei geosintetici il cui tratto principale e' attraversato dalla superficie a Fs minimo
        (controllo geometrico, indipendente dalla tabella di interazione di SSAP)."""
        if not self.slips or not self.grids:
            return []
        pts = self.slips[0].points
        out = []
        for g in self.grids:
            xa, xb, y = self.grid_extent(g)
            lo, hi = min(xa, xb), max(xa, xb)
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if (y1 - y) * (y2 - y) > 0 or y1 == y2:
                    continue
                xc = x1 + (x2 - x1) * (y - y1) / (y2 - y1)
                if lo - 1e-6 <= xc <= hi + 1e-6:
                    out.append(g["n"])
                    break
        return out

    @property
    def anchors_hit(self):
        """True se la superficie a Fs minimo interagisce con i tiranti (tabella interazioni presente)."""
        t = self.anchor_results.get("table")
        return t is not None and not t.empty

    @property
    def meshes_hit(self):
        t = self.mesh_results.get("table")
        return t is not None and not t.empty

    @property
    def piles_hit(self):
        return any(r["values"] for r in self.pile_results)

    def reinf_params(self) -> dict:
        """Interventi di stabilizzazione, confrontabili fra scenari (etichetta -> valore testo)."""
        def rng(items, key, nd):
            vals = [p[key] for p in items if p.get(key) is not None]
            if not vals:
                return ""
            lo, hi = min(vals), max(vals)
            return _fmt(lo, nd) if lo == hi else f"{_fmt(lo, nd)}…{_fmt(hi, nd)}"

        def hit(present, flag):
            return "" if not present else (tr("sì") if flag else tr("no"))

        a, m, g = self.anchors, self.meshes, self.grids
        ext = sum(abs(r["x2"] - r["x1"]) for r in m) if m else None
        crossed = self.grids_crossed() if g else []
        return {
            "Palificate (n.)": str(len(self.piles)),
            "Tiranti/ancoraggi (n.)": str(len(a)),
            "Tiranti: tipo": tv(self.anchor_type) if a else "",
            "Tiranti: distribuzione forza resistente": tv(self.anchor_distribution) if a else "",
            "Tiranti: mobilizzazione automatica": tv(self.anchor_auto) if a else "",
            "Tiranti: lunghezza L (m)": rng(a, "L", 2),
            "Tiranti: inclinazione β (°)": rng(a, "beta", 1),
            "Tiranti: tensione di progetto T (kN/m)": rng(a, "T", 1),
            "Tiranti: somma T (kN/m)": _fmt(sum(p["T"] for p in a), 1) if a else "",
            "Reti in aderenza (n.)": str(len(m)),
            "Reti: estensione totale in X (m)": _fmt(ext, 2) if m else "",
            "Reti: resistenza a trazione Tr (kN/m)": rng(m, "Tr", 1),
            "Reti: coeff. di mobilizzazione α": rng(m, "alpha", 2),
            "Terre armate: geosintetici (n.)": str(len(g)),
            "Geosintetici: mobilizzazione automatica": tv(self.grid_auto) if g else "",
            "Geosintetici: quote Y delle teste (m)": rng(g, "y", 2),
            "Geosintetici: lunghezza L (m)": rng(g, "L", 2),
            "Geosintetici: resistenza di progetto T (kN/m)": rng(g, "T", 1),
            "Geosintetici: somma T (kN/m)": _fmt(sum(p["T"] for p in g), 1) if g else "",
            "Geosintetici: coeff. di interazione fb": rng(g, "fb", 2),
            "Geosintetici: coeff. direct sliding fds": rng(g, "fds", 2),
            "Geosintetici: risvolto sinistro Lws (m)": rng(g, "Lws", 2),
            "Geosintetici: risvolto destro Lwd (m)": rng(g, "Lwd", 2),
            "Geosintetici: coeff. di punzonamento del risvolto ω": rng(g, "omega", 2),
            "Interazione sup. Fs min – palificate": hit(self.piles, self.piles_hit),
            "Interazione sup. Fs min – tiranti": hit(a, self.anchors_hit),
            "Interazione sup. Fs min – reti": hit(m, self.meshes_hit),
            "Interazione sup. Fs min – geosintetici": hit(g, self.grids_hit),
            "Interazione: geosintetici attraversati dalla sup. Fs min (n.)": str(len(crossed)) if g else "",
        }

    # ------------------------------------------------------------ superficie critica
    @property
    def topography(self):
        return next((pts for name, pts in self.surfaces.items() if name.startswith("SUP 1")), [])

    def topo_y(self, x):
        """Quota massima della topografia all'ascissa x (None se fuori dalla sezione)."""
        pts, ys = self.topography, []
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            if min(xa, xb) <= x <= max(xa, xb):
                ys.append(max(ya, yb) if xa == xb else ya + (yb - ya) * (x - xa) / (xb - xa))
        return max(ys) if ys else None

    def critical_balance(self):
        """(FTR, FTA, bilancio) della superficie a Fs minimo dall'analisi deficit/surplus di SSAP."""
        if self.deficit is None or self.deficit.empty:
            return None
        rows = self.deficit[self.deficit["n"] == 1]
        r = (rows if not rows.empty else self.deficit).iloc[0]
        return float(r["ftr"]), float(r["fta"]), float(r["bilancio"])

    def slide_metrics(self) -> dict:
        """Dimensioni della massa instabile delimitata dalla superficie a Fs minimo.

        weight: somma dei pesi dei conci scritti da SSAP (kN/m); area: area fra superficie e
        topografia nella sezione (m², pari al volume per metro di fronte in m³/m); length: lunghezza della superficie (m); depth: massima profondita'
        verticale sotto la topografia (m); x_min/x_max: estensione in pianta.
        """
        out = {"weight": None, "area": None, "length": None, "depth": None, "x_min": None, "x_max": None}
        if self.conci is not None and not self.conci.empty:
            out["weight"] = float(self.conci["W"].sum())
        if not self.slips or len(self.slips[0].points) < 2:
            return out
        pts = self.slips[0].points
        out["length"] = sum(((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5 for (xa, ya), (xb, yb) in zip(pts, pts[1:]))
        xs = [p[0] for p in pts]
        out["x_min"], out["x_max"] = min(xs), max(xs)
        depth = 0.0
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for k in range(11):
                t = k / 10
                x, y = xa + (xb - xa) * t, ya + (yb - ya) * t
                ty = self.topo_y(x)
                if ty is not None:
                    depth = max(depth, ty - y)
        out["depth"] = depth
        # area: poligono superficie (andata) + topografia fra gli estremi (ritorno)
        x0, x1 = pts[0][0], pts[-1][0]
        lo, hi = min(x0, x1), max(x0, x1)
        top = [(x, y) for x, y in self.topography if lo < x < hi]
        top.sort(key=lambda p: p[0], reverse=x1 > x0)
        poly = list(pts) + top
        a = 0.0
        for (xa, ya), (xb, yb) in zip(poly, poly[1:] + poly[:1]):
            a += xa * yb - xb * ya
        out["area"] = abs(a) / 2
        return out


def _fmt(v, nd=3):
    if v is None:
        return ""
    return f"{v:.{nd}f}"


# ---------------------------------------------------------------- ricerca
def find_report(folder: str) -> str | None:
    """Ritorna il report SSAP .txt piu' recente contenuto nella cartella."""
    found = []
    for p in glob.glob(os.path.join(folder, "*.txt")):
        try:
            with open(p, "r", encoding="cp1252", errors="replace") as fh:
                head = fh.read(200)
        except OSError:
            continue
        if head.startswith(REPORT_SIGNATURE):
            found.append(p)
    if not found:
        return None
    return max(found, key=os.path.getmtime)


def _natural_key(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def scan_parent(parent: str) -> list[str]:
    """Sottocartelle (ordinate in modo naturale) che contengono un report SSAP."""
    out = []
    for name in sorted(os.listdir(parent), key=_natural_key):
        p = os.path.join(parent, name)
        if os.path.isdir(p) and find_report(p):
            out.append(p)
    return out


# ---------------------------------------------------------------- parsing
class _Lines:
    def __init__(self, lines):
        self.l = lines

    def find(self, text, start=0):
        for i in range(start, len(self.l)):
            if text in self.l[i]:
                return i
        return -1

    def value_after(self, label, sep=":"):
        i = self.find(label)
        if i < 0:
            return ""
        line = self.l[i]
        rest = line[line.index(label) + len(label):]
        if sep in rest:
            rest = rest[rest.index(sep) + 1:]
        return rest.strip()


def _numeric_block(lines, start, ncols_min=2):
    """Righe interamente numeriche a partire da start, fermandosi alla prima
    riga non numerica dopo che i dati sono cominciati."""
    rows, started = [], False
    for i in range(start, len(lines)):
        toks = lines[i].split()
        if toks and all(_is_num(t) for t in toks) and len(toks) >= ncols_min:
            rows.append([float(t) for t in toks])
            started = True
        elif started:
            break
        elif lines[i].startswith("---") and rows:
            break
    return rows


def _table_after(lines, marker, cols):
    i = _Lines(lines).find(marker)
    if i < 0:
        return None
    rows = _numeric_block(lines, i + 1, ncols_min=len(cols))
    rows = [r[: len(cols)] for r in rows if len(r) >= len(cols)]
    if not rows:
        return None
    return pd.DataFrame(rows, columns=cols)


def _parse_geometry(lines, sc: Scenario):
    lab_re = re.compile(r"SUP\s+(T\.|\d+)")
    i = 0
    while i < len(lines):
        line = lines[i]
        if "SUP FALDA" in line:
            rows = _numeric_block(lines, i + 1)
            sc.water_table = [(r[0], r[1]) for r in rows if len(r) >= 2]
            i += 1
            continue
        labels = lab_re.findall(line)
        if labels and "X" not in line and "FALDA" not in line:
            names = ["SUP 1 (topografia)" if l == "T." else f"SUP {l}" for l in labels]
            for n in names:
                sc.surfaces.setdefault(n, [])
            j = i + 1
            if j < len(lines) and "X" in lines[j]:
                j += 1
            while j < len(lines) and lines[j].strip():
                toks = lines[j].split()
                if len(toks) < 2 * len(names):
                    break
                for k, n in enumerate(names):
                    x, y = toks[2 * k], toks[2 * k + 1]
                    if _is_num(x) and _is_num(y):
                        sc.surfaces[n].append((float(x), float(y)))
                j += 1
            i = j
            continue
        if "GESTIONE ACQUIFERI" in line:
            break
        i += 1
    sc.surfaces = {k: v for k, v in sc.surfaces.items() if v}


def _parse_slips(lines, sc: Scenario):
    rx = re.compile(r"#Superficie N\.\s*(\d+).*?FS\)\s*=\s*([-\d.]+)\s*(?:#Lambda\s*=\s*([-\d.]+))?")
    for i, line in enumerate(lines):
        m = rx.search(line)
        if not m:
            continue
        pts = []
        for j in range(i + 1, len(lines)):
            toks = lines[j].split()
            if len(toks) == 2 and all(_is_num(t) for t in toks):
                pts.append((float(toks[0]), float(toks[1])))
            else:
                break
        sc.slips.append(SlipSurface(int(m.group(1)), float(m.group(2)), _f(m.group(3)), pts))
    sc.slips.sort(key=lambda s: s.n)


def _parse_deficit(lines, sc: Scenario):
    L = _Lines(lines)
    i = L.find("Analisi Deficit in riferimento a FS(progetto)")
    if i < 0:
        return
    m = re.search(r"=\s*([\d.]+)", lines[i])
    sc.fs_design = _f(m.group(1)) if m else None
    rows = []
    for j in range(i + 1, min(i + 40, len(lines))):
        toks = lines[j].split()
        if len(toks) == 6 and all(_is_num(t) for t in toks[:5]):
            rows.append([int(float(toks[0]))] + [float(t) for t in toks[1:5]] + [toks[5]])
        elif rows and not lines[j].strip():
            break
    if rows:
        sc.deficit = pd.DataFrame(rows, columns=["n", "fs", "ftr", "fta", "bilancio", "esito"])
    sc.outcome = L.value_after("Esito analisi")
    # SSAP scrive "Valore minimo di SURPLUS di RESISTENZA (kN/m): 37.8"
    #        oppure "Valore massimo di DEFICIT di RESISTENZA(kN/m): -23.1" (valore negativo)
    m = re.search(r"Valore (?:minimo|massimo) di\s+(\w+)\s+di RESISTENZA.*?:\s*([-\d.]+)", "\n".join(lines))
    if m:
        sc.outcome_kind = m.group(1).upper()
        v = _f(m.group(2))
        sc.outcome_value = None if v is None else abs(v)   # il segno e' dato da outcome_kind
    elif "DEFICIT" in sc.outcome.upper():
        sc.outcome_kind = "DEFICIT"
    elif "SURPLUS" in sc.outcome.upper():
        sc.outcome_kind = "SURPLUS"


def _num_after(line, label):
    """Primo numero dopo l'etichetta (anche attaccato, es. 'idrostatica1.00')."""
    rest = line[line.index(label) + len(label):]
    m = re.search(r"[-+]?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?", rest)
    return _f(m.group(0)) if m else None


def _parse_aquifer(lines, sc: Scenario):
    """Sezione GESTIONE ACQUIFERI del report (falda, dissipazione, filtrazione)."""
    L = _Lines(lines)
    i0 = L.find("GESTIONE ACQUIFERI")
    i1 = L.find("PARAMETRI GEOMECCANICI", max(i0, 0))
    block = lines[i0:(i1 if i1 > i0 else len(lines))] if i0 >= 0 else lines
    B = _Lines(block)
    sc.multi_water = B.value_after("Modalita' MuLTIFALDA")
    k = B.find("Strati esclusi da acquifero")
    if k >= 0:
        txt = B.value_after("Strati esclusi da acquifero")
        if not txt:   # elenco sulle righe successive, fino alla prima riga vuota
            parts = []
            for line in block[k + 1:k + 6]:
                if not line.strip() or "MuLTIFALDA" in line:
                    break
                parts.append(line.strip())
            txt = " ".join(parts)
        sc.excluded_strata = " ".join(txt.split())
    sc.submerged_exclusion = B.value_after("Esclusione sovraccarico pendio sommerso")
    sc.tension_crack = B.value_after("EFFETTO TENSION CRACK").replace("---->", "").strip()
    for line in block:
        if "Peso unitario fluido" in line:
            sc.fluid_unit_weight = _num_after(line, ":") if ":" in line else None
        elif "Coefficiente A" in line:
            sc.dissip_a = _num_after(line, "Coefficiente A")
        elif "Coefficiente K" in line:
            sc.dissip_k = _num_after(line, "Coefficiente K")
        elif "Uo_Min" in line:
            sc.u0_min = _num_after(line, "(kPa)" if "(kPa)" in line else "Uo_Min")
        elif "soprapressione" in line.lower() and "idrostatica" in line:
            sc.overpressure = _num_after(line, "idrostatica")
        elif "Limitazione" in line and "=" in line:
            sc.dissip_limit = line.split("=", 1)[1].strip()
    j = L.find("EFFETTO DI FILTRAZIONE")
    if j >= 0:
        sc.filtration = "NON ATTIVATO" if "NON ATTIVAT" in lines[j].upper() else "ATTIVATO"
        m = re.search(r"\((METODO.*)$", lines[j].strip())
        if m and sc.filtration_on:
            # "(METODO D King(1989),Sun et al.(2018)" -> "D – King (1989), Sun et al. (2018)"
            meth = re.sub(r"^METODO\s*", "", m.group(1).strip())
            while meth.endswith(")") and meth.count(")") > meth.count("("):
                meth = meth[:-1]
            meth = re.sub(r"\s*,\s*", ", ", meth)
            meth = re.sub(r"([\w.])\(", r"\1 (", meth)
            sc.filtration_method = re.sub(r"^(\w)\s+", r"\1 – ", meth)


def _read_fluid_map(sc: Scenario):
    """Mappa delle pressioni dei fluidi di SSAP: fluid_map_local.pdf e i dati fluidmap_final.tmp.

    La griglia e' una matrice (riga = Y, colonna = X); origine e passo si leggono da
    fluidmap.gnuplot.plt ("using (x0+dx*$1):(y0+dy*$2):3"). I file restano nella cartella anche
    dopo analisi successive: si usano solo se l'Fs scritto nella mappa coincide con quello del report.
    """
    folder = sc.folder
    pdf = os.path.join(folder, "fluid_map_local.pdf")
    plt_ = os.path.join(folder, "fluidmap.gnuplot.plt")
    tmp = os.path.join(folder, "fluidmap_final.tmp")
    fs_rx = re.compile(r"Fs minimo\)\s*:\s*([\d.]+)")

    def same_fs(text):
        m = fs_rx.search(text)
        return m is None or sc.fs_min is None or abs(float(m.group(1)) - sc.fs_min) < 5e-4

    if os.path.isfile(pdf):
        try:
            import fitz  # PyMuPDF
            with fitz.open(pdf) as doc:
                txt = doc[0].get_text()
            if same_fs(txt):
                sc.fluid_map = pdf
            else:
                sc.warnings.append(tr("fluid_map_local.pdf non corrisponde a questa analisi (Fs diverso): ignorata"))
        except Exception as exc:  # noqa: BLE001
            sc.warnings.append(tr("Mappa pressioni fluidi non letta: {exc}").format(exc=exc))
    if not (os.path.isfile(plt_) and os.path.isfile(tmp)):
        return
    with open(plt_, "r", encoding="cp1252", errors="replace") as fh:
        script = fh.read()
    if not same_fs(script):
        return
    m = re.search(r"using\s*\(\s*([-+\d.eE]+)\s*\+\s*([\d.eE]+)\s*\*\s*\$1\s*\)\s*:"
                  r"\s*\(\s*([-+\d.eE]+)\s*\+\s*([\d.eE]+)\s*\*\s*\$2\s*\)", script)
    if not m:
        sc.warnings.append(tr("fluidmap.gnuplot.plt: origine e passo della griglia non trovati"))
        return
    try:
        grid = pd.read_csv(tmp, sep=r"\s+", header=None, engine="c").to_numpy(dtype="float32")
    except Exception as exc:  # noqa: BLE001
        sc.warnings.append(tr("Dati della mappa pressioni fluidi non letti: {exc}").format(exc=exc))
        return
    sc.fluid_grid = grid
    sc.fluid_extent = tuple(float(g) for g in m.groups())


def _read_fs_grid(sc: Scenario):
    """Ultima mappa del Fs locale (o OSR) calcolata da SSAP: fsmap_final.tmp + fsmap.gnuplot.plt.

    SSAP conserva solo l'ultima mappa calcolata: il tipo si legge dal nome del PDF di uscita nel .plt
    ("Fs_map_local_<tipo>.pdf"), il quantile e il metodo dalle etichette. Come per la mappa dei fluidi,
    i dati si usano solo se il Fs LEM scritto nel .plt coincide con quello del report.
    """
    plt_ = os.path.join(sc.folder, "fsmap.gnuplot.plt")
    tmp = os.path.join(sc.folder, "fsmap_final.tmp")
    if not (os.path.isfile(plt_) and os.path.isfile(tmp)):
        return
    with open(plt_, "r", encoding="cp1252", errors="replace") as fh:
        script = fh.read()
    m = re.search(r"\)\s*LEM:\s*([\d.]+)", script)
    if m and sc.fs_min is not None and abs(float(m.group(1)) - sc.fs_min) >= 5e-4:
        sc.warnings.append(tr("fsmap_final.tmp è di un'altra analisi (Fs LEM diverso dal report): mappa del Fs "
                              "locale non ridisegnata"))
        return
    m = re.search(r"using\s*\(\s*([-+\d.eE]+)\s*\+\s*([\d.eE]+)\s*\*\s*\$1\s*\)\s*:"
                  r"\s*\(\s*([-+\d.eE]+)\s*\+\s*([\d.eE]+)\s*\*\s*\$2\s*\)", script)
    if not m:
        sc.warnings.append(tr("fsmap.gnuplot.plt: origine e passo della griglia non trovati"))
        return
    try:
        grid = pd.read_csv(tmp, sep=r"\s+", header=None, engine="c").to_numpy(dtype="float32")
    except Exception as exc:  # noqa: BLE001
        sc.warnings.append(tr("Dati della mappa del Fs locale non letti: {exc}").format(exc=exc))
        return
    t = re.search(r"Fs_map_local_([\w-]+)\.pdf", script)
    sc.fsmap_type = t.group(1) if t else ("OSR" if "MAPPA OSR" in script.upper() else "")
    q = re.search(r"Quantile\s+([\d.]+)", script)
    sc.fsmap_quantile = float(q.group(1)) if q else None
    a = re.search(r"algoritmo\s+(.+?)\s*-\s*\(", script.split("Mappa ottenuta", 1)[-1])
    sc.fsmap_method = a.group(1).strip() if a and "Mappa ottenuta" in script else ""
    sc.fsmap_grid = grid
    sc.fsmap_extent = tuple(float(g) for g in m.groups())


# cache dei conteggi letti da fsmap.tmp (file di 300-400 MB, circa 5 s per scenario): cartella temporanea
# di Windows, mai le cartelle degli scenari. La chiave contiene percorso, dimensione e data del file.
FSMAP_COUNTS_CACHE = os.path.join(tempfile.gettempdir(), "ssap_scenario_manager_cache")


def fsmap_sample_counts(sc: Scenario, cached_only: bool = False):
    """Numero di valori («campioni») registrati da SSAP in ogni cella della mappa del Fs locale.

    fsmap.tmp contiene un record per ogni punto di calcolo di ogni superficie generata (colonne 1-2 = x, y;
    colonna 7 = costante lungo la superficie, il suo Fs globale: il minimo coincide con il Fs del report in
    tutti gli scenari di prova). Il significato delle colonne non e' documentato nel manuale di SSAP.
    Ogni record viene assegnato alla cella piu' vicina della griglia di fsmap_final.tmp (stessa regola che
    fa coincidere le celle con dati e le celle della mappa). Il file si usa solo se il minimo della colonna 7
    coincide con il Fs del report (5e-4), come per le altre mappe.
    Restituisce la griglia dei conteggi (None se non disponibile; il motivo e' in sc.fsmap_counts_why).
    Lettura lenta: si chiama solo quando serve e il risultato resta in sc.fsmap_counts e nella cache.
    cached_only=True: usa solo la cache (veloce) e, se manca, restituisce None senza leggere il file e senza
    registrare un motivo (i campioni risultano «non ancora letti»)."""
    import hashlib

    import numpy as np
    if sc.fsmap_counts is not None or sc.fsmap_counts_why:
        return sc.fsmap_counts
    if sc.fsmap_grid is None or sc.fsmap_extent is None:
        sc.fsmap_counts_why = tr("mappa del Fs locale non disponibile")
        return None
    path = os.path.join(sc.folder, "fsmap.tmp")
    if not os.path.isfile(path):
        sc.fsmap_counts_why = tr("fsmap.tmp non trovato")
        return None
    ny, nx = np.asarray(sc.fsmap_grid).shape
    x0, dx, y0, dy = sc.fsmap_extent
    st = os.stat(path)
    key = hashlib.sha1(f"{os.path.abspath(path)}|{st.st_size}|{st.st_mtime_ns}|{sc.fsmap_extent}|{nx}x{ny}"
                       .encode("utf-8")).hexdigest()
    cache = os.path.join(FSMAP_COUNTS_CACHE, key + ".npz")
    if cached_only and not os.path.isfile(cache):
        return None
    counts = fs_min = None
    try:
        with np.load(cache) as z:
            counts, fs_min = z["counts"], float(z["fs_min"])
    except Exception:  # noqa: BLE001  (cache assente o illeggibile: si rilegge il file)
        try:
            r = pd.read_csv(path, sep=r"\s+", header=None, engine="c", usecols=[0, 1, 6],
                            dtype="float32").to_numpy()
        except Exception as exc:  # noqa: BLE001
            sc.fsmap_counts_why = tr("fsmap.tmp non letto: {exc}").format(exc=exc)
            return None
        if not len(r):
            sc.fsmap_counts_why = tr("fsmap.tmp vuoto")
            return None
        fs_min = float(r[:, 2].min())
        ix = np.rint((r[:, 0] - x0) / dx).astype(np.int64)
        iy = np.rint((r[:, 1] - y0) / dy).astype(np.int64)
        ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny)
        counts = np.bincount(iy[ok] * nx + ix[ok], minlength=nx * ny).reshape(ny, nx).astype(np.uint32)
        try:
            os.makedirs(FSMAP_COUNTS_CACHE, exist_ok=True)
            np.savez_compressed(cache, counts=counts, fs_min=fs_min)
        except OSError:
            pass
    if sc.fs_min is not None and abs(fs_min - sc.fs_min) >= 5e-4:
        sc.fsmap_counts_why = tr("fsmap.tmp è di un'altra analisi (Fs minimo {a} invece di {b})").format(
            a=f"{fs_min:.4f}", b=f"{sc.fs_min:.4f}")
        return None
    sc.fsmap_counts = counts
    return counts


FSMAP_COUNT_STEPS = (10, 30, 50, 100)   # soglie mostrate nel Dettaglio scenario per scegliere N


def fsmap_counts_summary(counts) -> dict:
    """Sintesi dei campioni per cella, sulle sole celle con almeno un campione: totale dei valori, mediana,
    90° percentile e percentuale di celle con almeno n campioni per ogni n di FSMAP_COUNT_STEPS."""
    import numpy as np
    c = np.asarray(counts)
    v = c[c > 0]
    if not v.size:
        return {"total": 0, "cells": 0, "median": 0, "p90": 0, "share": {n: 0.0 for n in FSMAP_COUNT_STEPS}}
    return {"total": int(v.sum()), "cells": int(v.size), "median": float(np.median(v)),
            "p90": float(np.percentile(v, 90)),
            "share": {n: float((v >= n).mean() * 100) for n in FSMAP_COUNT_STEPS}}


def _parse_strata(lines, sc: Scenario):
    L = _Lines(lines)
    i = L.find("PARAMETRI GEOMECCANICI")
    if i < 0:
        sc.warnings.append(tr("Tabella parametri geomeccanici non trovata"))
        return
    sc.ntc_reduction = "RIDOTTI" in lines[i].upper()
    sc.ntc_mode = _ntc_mode(lines[i]) if sc.ntc_reduction else "off"
    rows = []
    for j in range(i + 1, min(i + 60, len(lines))):
        m = re.match(r"^\s*STRATO\s+(\d+)\s+(.*)$", lines[j])
        if m:
            vals = [_f(t) for t in m.group(2).split()]
            vals = (vals + [None] * len(STRATA_COLS))[: len(STRATA_COLS)]
            rows.append([int(m.group(1))] + vals)
        elif "LEGENDA" in lines[j]:
            break
    if rows:
        sc.strata = pd.DataFrame(rows, columns=["strato"] + STRATA_COLS).set_index("strato")
    k = L.find("FATTORI DI RIDUZIONE NTC2018")
    if k >= 0:
        sc.ntc_text = " ".join(lines[k].split())
        up = lines[k].upper()
        if "DISATTIVAT" in up:
            sc.ntc_reduction, sc.ntc_mode = False, "off"
        elif "ATTIVAT" in up:
            sc.ntc_reduction, sc.ntc_mode = True, _ntc_mode(lines[k])


def _ntc_mode(line: str) -> str:
    """Modalita' della riduzione NTC attiva (Manuale SSAP p. 217): SSAP 6.1 scrive "(Per Tutti gli
    Strati)" / "(Per Tutti gli Srati)"; la modalita' legacy "solo per ammassi rocciosi" (versioni < 5.2)
    non compare nei report di prova e si riconosce da "ROCC" o "SOLO"."""
    up = line.upper()
    if "ROCC" in up or "SOLO" in up:
        return "rock"
    return "all"


def _parse_hoek(lines, sc: Scenario):
    rx = re.compile(r"^Strato\s+(\d+)\s+--\s+Parametri di resistenza")
    for i, line in enumerate(lines):
        m = rx.match(line)
        if m:
            rows = _numeric_block(lines, i + 1, ncols_min=4)
            if rows:
                sc.hoek[int(m.group(1))] = pd.DataFrame([r[:4] for r in rows], columns=HOEK_COLS)


def _parse_extras(sc: Scenario):
    """Mappe Fs locali e superficie SRM. Come per la mappa dei fluidi, i file restano nella cartella anche
    dopo analisi successive: una mappa si usa solo se il Fs LEM scritto da SSAP coincide con quello del
    report; sup_min_SRM.tmp (che non contiene il Fs) solo se e' stato scritto insieme a una mappa valida."""
    folder = sc.folder
    lem_rx = re.compile(r"\)\s*LEM:\s*([\d.]+)")
    srm_rx = re.compile(r"SRM:\s*([\d.]+)")
    stale, srm_values, map_times = [], [], []
    for key in FSMAP_TYPES:
        p = os.path.join(folder, f"Fs_map_local_{key}.pdf")
        if not os.path.isfile(p):
            continue
        try:
            import fitz  # PyMuPDF
            with fitz.open(p) as doc:
                txt = doc[0].get_text()
        except Exception as exc:  # noqa: BLE001
            sc.warnings.append(tr("Mappa Fs {k} non letta: {exc}").format(k=key, exc=exc))
            continue
        m = lem_rx.search(txt)
        if m and sc.fs_min is not None and abs(float(m.group(1)) - sc.fs_min) >= 5e-4:
            stale.append(key)
            continue
        sc.fs_maps[key] = p
        map_times.append(os.path.getmtime(p))
        m = srm_rx.search(txt)
        if m:
            srm_values.append(float(m.group(1)))
    if stale:
        sc.warnings.append(tr("Mappe Fs di un'altra analisi (Fs LEM diverso dal report), ignorate: {k}").format(
            k=", ".join(stale)))
    # Fs SRM: scritto da SSAP nel testo delle mappe Fs (si preferisce quello della mappa LEM)
    if srm_values:
        sc.fs_srm = srm_values[0] if "LEM" not in sc.fs_maps else srm_values[list(sc.fs_maps).index("LEM")]
    p = os.path.join(folder, "sup_min_SRM.tmp")
    if os.path.isfile(p):
        t = os.path.getmtime(p)
        if map_times and min(abs(t - mt) for mt in map_times) <= 600:
            with open(p, "r", encoding="cp1252", errors="replace") as fh:
                rows = _numeric_block(fh.read().splitlines(), 0)
            sc.sup_min_srm = [(r[0], r[1]) for r in rows if len(r) >= 2]
        else:
            sc.warnings.append(tr("sup_min_SRM.tmp non corrisponde a una mappa Fs di questa analisi: ignorata"))
    p = os.path.join(folder, "anomaly.log")
    if os.path.isfile(p):
        with open(p, "r", encoding="cp1252", errors="replace") as fh:
            al = fh.read().splitlines()
        k = next((i for i, l in enumerate(al) if "LISTA ANOMALIE" in l), None)
        if k is not None:
            sc.anomalies = sum(1 for l in al[k + 1:] if l.strip())


SURF_BELOW_MAX = 3000     # superfici sotto il Fs rif. conservate per il disegno (le piu' basse)


def _read_fregs(sc: Scenario):
    """fregs.tmp: tutte le superfici generate da SSAP. Per ogni superficie una riga
    "# n  Fs  bilancio" seguita dalle coordinate. Il bilancio (kN/m) coincide con la colonna
    FTR - Fs rif.*FTA della tabella deficit del report (verificato sulle 10 superfici dei 10 scenari
    di prova). Il file si usa solo se il suo Fs minimo coincide con quello del report."""
    import numpy as np

    p = os.path.join(sc.folder, "fregs.tmp")
    if not os.path.isfile(p):
        return
    fs, bal, below = [], [], []
    thr = sc.fs_design
    cur = None
    try:
        with open(p, "r", encoding="cp1252", errors="replace") as fh:
            for line in fh:
                if line.startswith("#"):
                    t = line[1:].split()
                    if len(t) < 3:
                        cur = None
                        continue
                    f, b = float(t[1]), float(t[2])
                    fs.append(f)
                    bal.append(b)
                    cur = [] if (thr and f < thr) else None
                    if cur is not None:
                        below.append((f, cur))
                elif cur is not None:
                    t = line.split()
                    if len(t) >= 2:
                        cur.append((float(t[0]), float(t[1])))
    except (OSError, ValueError) as exc:
        sc.warnings.append(tr("fregs.tmp non letto: {exc}").format(exc=exc))
        return
    if not fs:
        return
    if sc.fs_min is not None and abs(min(fs) - sc.fs_min) >= 5e-4:
        sc.warnings.append(tr("fregs.tmp non corrisponde a questa analisi (Fs minimo diverso): ignorato"))
        return
    sc.surf_fs = np.asarray(fs)
    sc.surf_balance = np.asarray(bal)
    below.sort(key=lambda r: r[0])
    sc.surf_below_total = len(below)
    sc.surf_below = [r for r in below[:SURF_BELOW_MAX] if len(r[1]) >= 2]


def _parse_piles(lines, sc: Scenario):
    L = _Lines(lines)
    i = L.find("TABELLA PALIFICATE")
    if i < 0:
        return
    sc.pile_method = " ".join(L.value_after("Metodo di calcolo adottato").split())
    for r in _numeric_block(lines, i + 1, ncols_min=len(PILE_TABLE_COLS)):
        d = dict(zip(PILE_TABLE_COLS, r[: len(PILE_TABLE_COLS)]))
        d["n"] = int(d["n"])
        sc.piles.append(d)
    j = L.find("FORZE APPLICATE/RESISTENTI SU PALIFICATE")
    if j < 0:
        return
    # Per ogni palificata: una riga "PALIFICATA N.k --> NESSUNA INTERSEZIONE ..." oppure un blocco
    # "PALIFICATA N.k-----" con righe "descrizione : valore" (H, alpha, Fp, Fpm, alphaM, qz0m, ...).
    cur = None
    for line in lines[j + 1: j + 200]:
        t = line.strip()
        if t.startswith("Strato") or t.startswith("RISULTATI INTERAZIONI") or t.startswith("TABELLA"):
            break
        m = re.match(r"PALIFICATA N\.\s*(\d+)\s*(-->)?\s*(.*)", t)
        if m:
            cur = {"n": int(m.group(1)), "text": "", "values": []}
            if m.group(2):
                cur["text"] = " ".join(m.group(3).replace("minmimo", "minimo").split())
            sc.pile_results.append(cur)
            continue
        if cur is None or ":" not in t or t.startswith("*"):
            continue
        label, _, val = t.rpartition(":")
        label, val = " ".join(label.split()), " ".join(val.split())
        if label and val and not label.startswith("Metodo di calcolo"):
            cur["values"].append((label, val))


def _table_rows(lines, marker, cols):
    """Righe numeriche della tabella che segue marker, come dizionari {col: valore}."""
    i = _Lines(lines).find(marker)
    if i < 0:
        return []
    out = []
    for r in _numeric_block(lines, i + 1, ncols_min=len(cols)):
        d = dict(zip(cols, r[: len(cols)]))
        d["n"] = int(d["n"]) if "n" in d else None
        out.append(d)
    return out


_SSAP_TYPOS = {"resietenza": "resistenza", "coeffiente": "coefficiente", "mobilizzioane": "mobilizzazione",
               "resienza": "resistenza", "Tiranate": "Tirante", "minmimo": "minimo"}


def _clean_text(t: str) -> str:
    t = " ".join(t.split())
    for a, b in _SSAP_TYPOS.items():
        t = t.replace(a, b)
    return t


def _parse_interaction(lines, marker) -> dict:
    """Sezione "RISULTATI INTERAZIONI CON SISTEMA ..." (tiranti o wiremesh).

    Ritorna {text, table, legend}: il messaggio di SSAP (es. nessuna intersezione), la tabella delle
    interazioni lungo la superficie a Fs minimo (intestazioni prese dal report) e la legenda dei simboli.
    """
    i = _Lines(lines).find(marker)
    if i < 0:
        return {}
    end = len(lines)
    for j in range(i + 1, len(lines)):
        t = lines[j].strip()
        if (t.startswith("RISULTATI INTERAZIONI") or t.startswith("FORZE APPLICATE")
                or re.match(r"^Strato\s+\d+\s+--", t)):
            end = j
            break
    block = [l.strip() for l in lines[i + 1:end]]
    text, header, rows, legend, in_legend = [], None, [], {}, False
    for k, t in enumerate(block):
        if not t or set(t) <= set("-"):
            continue
        if t.upper().startswith("LEGENDA"):
            in_legend = True
            continue
        if in_legend:   # "NTir(-)   : Numero Tirante"; le note "*..." dopo la legenda si ignorano
            if ":" in t and not t.startswith("*"):
                name, _, descr = t.partition(":")
                legend[re.sub(r"\(.*\)", "", name).strip()] = _clean_text(descr)
            continue
        toks = t.split()
        if len(toks) >= 3 and all(_is_num(x) for x in toks):
            rows.append([float(x) for x in toks])
            continue
        if t.startswith("(") or t.upper().startswith("TABELLA") or rows:
            continue
        nxt = next((b for b in block[k + 1:] if b), "")
        if nxt.startswith("("):      # riga delle intestazioni, seguita da quella delle unita'
            header = toks
            continue
        text.append(t)
    table = None
    if rows:
        ncol = max(len(r) for r in rows)
        cols = header if header and len(header) == ncol else [f"c{c + 1}" for c in range(ncol)]
        table = pd.DataFrame([r + [None] * (ncol - len(r)) for r in rows], columns=cols)
    # righe del messaggio andate a capo: punto fra una frase e la successiva se manca
    msg = ""
    for t in text:
        if msg and t[:1].isupper() and msg[-1] not in ".:;!?":
            msg += "."
        msg += (" " if msg else "") + t
    return {"text": _clean_text(msg), "table": table, "legend": legend}


def _parse_reinforcement(lines, sc: Scenario):
    """Tiranti/ancoraggi, reti in aderenza (wiremesh) e discontinuita' JRC."""
    L = _Lines(lines)
    if L.find("TIRANTI/ANCORAGGI PRESENTI") >= 0:
        sc.anchor_type = L.value_after("TIPO TIRANTI/ANCORAGGI")
        sc.anchor_distribution = L.value_after("DISTRIBUZIONE FORZA RESISTENTE TIPO")
        sc.anchor_auto = L.value_after("MOBILIZZAZIONE FORZA TIRANTI")
        sc.anchors = _table_rows(lines, "TABELLA TIRANTI/ANCORAGGI", ANCHOR_COLS)
        if not sc.anchors:
            sc.warnings.append(tr("Tabella dei tiranti/ancoraggi non letta"))
    if L.find("WIREMESH (RETI IN ADERENZA) PRESENTI") >= 0 or L.find("TABELLA WIREMESH") >= 0:
        sc.meshes = _table_rows(lines, "TABELLA WIREMESH", MESH_COLS)
        if not sc.meshes:
            sc.warnings.append(tr("Tabella delle reti in aderenza (wiremesh) non letta"))
    if sc.anchors:
        sc.anchor_results = _parse_interaction(lines, "RISULTATI INTERAZIONI CON SISTEMA DI CHIODI")
    if sc.meshes:
        sc.mesh_results = _parse_interaction(lines, "RISULTATI INTERAZIONI CON SISTEMA WIREMESH")
    if L.find("TABELLA SOVRACCARICHI") >= 0:
        sc.loads = _table_rows(lines, "TABELLA SOVRACCARICHI", LOAD_COLS)
        if not sc.loads:
            sc.warnings.append(tr("Tabella dei sovraccarichi non letta"))
    if L.find("GEOSINTETICI PRESENTI") >= 0 or L.find("TABELLA GEOSINTETICI") >= 0:
        auto = L.value_after("CALCOLO MOBILIZZAZIONE FORZA GEOSINTETICI")
        sc.grid_auto = re.sub(r"\s*\(.*$", "", auto).strip()
        sc.grids = _table_rows(lines, "TABELLA GEOSINTETICI", GRID_COLS)
        if not sc.grids:
            sc.warnings.append(tr("Tabella dei geosintetici (terre armate) non letta"))
        else:
            sc.grid_results = _parse_interaction(lines, "RISULTATI INTERAZIONI CON SISTEMA DI GEOGRIGLIE")
    i = L.find("PER APPLICAZIONE CRITERIO JRC")
    if i >= 0:
        rows = _numeric_block(lines, i + 1, ncols_min=len(JRC_COLS))
        if rows:
            df = pd.DataFrame([r[: len(JRC_COLS)] for r in rows], columns=JRC_COLS)
            df["strato"] = df["strato"].astype(int)
            sc.jrc = df


def _read_pile_files(sc: Scenario):
    """Nuvola di punti (pile*.tmp) e inviluppi (nodi_spline_envelope_*.xls, testo tabulato)."""
    if not sc.piles:   # file rimasti da analisi precedenti: validi solo se il report ha palificate
        return
    frames = []
    for p in sorted(glob.glob(os.path.join(sc.folder, "pile*.tmp"))):
        try:
            df = pd.read_csv(p, sep=r"\s+", comment="#", header=None, engine="c")
        except Exception as exc:  # noqa: BLE001
            sc.warnings.append(tr("Punti palificata non letti ({file}): {exc}").format(file=os.path.basename(p), exc=exc))
            continue
        if df.shape[1] >= len(PILE_POINT_COLS):
            df = df.iloc[:, : len(PILE_POINT_COLS)]
            df.columns = PILE_POINT_COLS
            frames.append(df)
    if frames:
        sc.pile_points = pd.concat(frames, ignore_index=True)
    env = None
    for key, (_, fname, *_rest) in PILE_QUANTITIES.items():
        p = os.path.join(sc.folder, f"nodi_spline_envelope_{fname}.xls")
        if not os.path.isfile(p):
            continue
        with open(p, "r", encoding="cp1252", errors="replace") as fh:
            rows = _numeric_block(fh.read().splitlines(), 0)
        df = pd.DataFrame([r[:2] for r in rows if len(r) >= 2], columns=["H", key])
        if df.empty:
            continue
        env = df if env is None else pd.merge(env, df, on="H", how="outer")
    if env is not None:
        sc.pile_envelope = env.sort_values("H").reset_index(drop=True)


def parse_scenario(folder: str, report_path: str | None = None) -> Scenario:
    report_path = report_path or find_report(folder)
    if not report_path:
        raise FileNotFoundError(tr("Nessun report SSAP (.txt) trovato in {folder}").format(folder=folder))
    with open(report_path, "r", encoding="cp1252", errors="replace") as fh:
        lines = fh.read().splitlines()
    sc = Scenario(folder=folder, report_path=report_path)
    sc.label = os.path.basename(os.path.normpath(folder))
    L = _Lines(lines)

    m = re.search(r"SSAP\s+([\d.]+)", "\n".join(lines[:10]))
    sc.ssap_version = m.group(1) if m else ""
    m = re.search(r"Build No\.\s*(\d+)", "\n".join(lines[:10]))
    sc.build = m.group(1) if m else ""
    sc.date = L.value_after("Data:")
    sc.location = L.value_after("Localita'")
    sc.description = L.value_after("Descrizione:")
    sc.model_file = L.value_after("Modello pendio:")

    _parse_geometry(lines, sc)
    _parse_aquifer(lines, sc)

    _parse_strata(lines, sc)

    sc.engine_full = " ".join(L.value_after("MOTORE DI RICERCA").split())
    sc.engine = sc.engine_full.split(" - ")[0].strip()
    sc.filtering = L.value_after("FILTRAGGIO SUPERFICI")
    sc.seg_length = " ".join(L.value_after("LUNGHEZZA MEDIA SEGMENTI").split())
    sc.start_range = " .. ".join(L.value_after("RANDOM STARTING POINT (Xmin .. Xmax)").split())
    sc.y_min = " ".join(L.value_after("LIVELLO MINIMO CONSIDERATO").split())
    sc.end_range = " .. ".join(L.value_after("AMMESSO PER LA TERMINAZIONE (Xmin .. Xmax)").split())
    ns = L.value_after("TOTALE SUPERFICI GENERATE")
    sc.n_surfaces = int(float(ns.split()[0])) if ns and _is_num(ns.split()[0]) else None
    sc.method = " ".join(L.value_after("METODO DI CALCOLO").split())
    sc.exploration = " ".join(L.value_after("METODO DI ESPLORAZIONE").split())
    sc.kh = _f(L.value_after("SISMICO UTILIZZATO Kh"))
    sc.kv = _f(L.value_after("SISMICO UTILIZZATO Kv"))
    # SSAP scrive "Kv (assunto Positivo)" o "(assunto Negativo)" e il valore assoluto: il segno
    # va conservato, altrimenti due scenari +Kv / -Kv (Manuale SSAP p. 31-35, 207) risultano uguali
    i = L.find("SISMICO UTILIZZATO Kv")
    if i >= 0:
        m = re.search(r"assunt[oa]\s+(positiv|negativ)", lines[i], re.I)
        if m:
            sc.kv_sign = "-" if m.group(1).lower() == "negativ" else "+"
            if sc.kv is not None:
                sc.kv = -abs(sc.kv) if sc.kv_sign == "-" else abs(sc.kv)
    sc.c_ratio = _f(L.value_after("c=Kv/Kh UTILIZZATO"))
    sc.f_top = _f(L.value_after("ADDIZIONALE IN TESTA"))
    sc.f_base = _f(L.value_after("ADDIZIONALE ALLA BASE"))

    _parse_slips(lines, sc)
    _parse_deficit(lines, sc)
    sc.conci = _table_after(lines, "TABELLA PARAMETRI CONCI", CONCI_COLS)
    sc.forces = _table_after(lines, "TABELLA  DIAGRAMMA DELLE FORZE", FORCES_COLS)
    if sc.forces is None:
        sc.forces = _table_after(lines, "DIAGRAMMA DELLE FORZE", FORCES_COLS)
    sc.shear = _table_after(lines, "TABELLA SFORZI DI TAGLIO", SHEAR_COLS)
    _parse_hoek(lines, sc)
    _parse_piles(lines, sc)
    _parse_reinforcement(lines, sc)
    _parse_extras(sc)
    _read_pile_files(sc)
    _read_fluid_map(sc)
    _read_fs_grid(sc)
    _read_fregs(sc)

    if not sc.slips:
        sc.warnings.append(tr("Nessuna superficie di scivolamento trovata nel report"))
    if not sc.surfaces:
        sc.warnings.append(tr("Geometria del pendio non trovata nel report"))
    return sc


if __name__ == "__main__":  # prova rapida da riga di comando
    import sys
    base = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    for f in scan_parent(base):
        s = parse_scenario(f)
        print(f"{s.label:40s} Fs={s.fs_min} SRM={s.fs_srm} {s.engine} Kh={s.kh} NTC={s.ntc_reduction} "
              f"sup={len(s.slips)} geo={list(s.surfaces)} conci={None if s.conci is None else len(s.conci)} "
              f"forze={None if s.forces is None else len(s.forces)} taglio={None if s.shear is None else len(s.shear)} "
              f"pali={len(s.piles)} punti={None if s.pile_points is None else len(s.pile_points)} inviluppo={None if s.pile_envelope is None else list(s.pile_envelope.columns[1:])} "
              f"tiranti={len(s.anchors)}/{s.anchor_type}/int={s.anchors_hit} reti={len(s.meshes)}/int={s.meshes_hit} "
              f"carichi={[(l['x1'], l['x2'], l['q1'], l['alpha']) for l in s.loads]} "
              f"geosint={len(s.grids)}/{s.grid_auto}/int={s.grids_hit}/attrav={s.grids_crossed()} "
              f"jrc={None if s.jrc is None else len(s.jrc)} "
              f"hoek={list(s.hoek)} mappe={list(s.fs_maps)} filtr={s.filtration} "
              f"fluidi={'pdf' if s.fluid_map else '-'}/{None if s.fluid_grid is None else s.fluid_grid.shape} "
              f"Umax={s.u_max} anomalie={s.anomalies} esito={s.outcome_kind} {s.outcome_value} warn={s.warnings}")
