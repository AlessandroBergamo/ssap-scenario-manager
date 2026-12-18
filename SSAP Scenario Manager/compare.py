"""Confronto fra scenari: differenze di input rispetto allo scenario di riferimento."""
from __future__ import annotations

from i18n import is_en, is_es, tr
from ssap_parser import STRATA_COLS, STRATA_LABELS, Scenario


def num(v, nd=3, comma=True, dash="–"):
    if v is None:
        return dash
    try:
        s = f"{float(v):.{nd}f}"
    except (TypeError, ValueError):
        return str(v)
    return s.replace(".", ",") if comma else s


# Approssimazione dei fattori di sicurezza nei testi, nelle tabelle e nei grafici (opzione dell'utente: le norme
# chiedono per esempio Fs >= 1,1, quindi può servire un solo decimale). Vale solo per la scrittura dei Fs
# CALCOLATI da SSAP (Fs minimo LEM e SRM, Fs delle superfici, dei pali): le variazioni percentuali, i
# confronti (Fs < Fs rif.) e i grafici usano sempre i valori di SSAP non approssimati. Il Fs di riferimento
# dell'analisi deficit è un dato di input e resta con 2 decimali.
FS_DECIMALS_DEFAULT = 3
FS_FORMAT = {"decimals": FS_DECIMALS_DEFAULT, "mode": "round"}   # mode: "round" (al più vicino) / "floor" (per difetto)


def set_fs_format(decimals=FS_DECIMALS_DEFAULT, mode="round"):
    try:
        d = int(decimals)
    except (TypeError, ValueError):
        d = FS_DECIMALS_DEFAULT
    FS_FORMAT["decimals"] = min(4, max(1, d))
    FS_FORMAT["mode"] = mode if mode in ("round", "floor") else "round"


def fs_round(v):
    """Fs approssimato secondo FS_FORMAT, in aritmetica decimale (0,05 -> 0,1 e non 0,0 come con round()).
    "round": metà verso l'alto (0,95 -> 1,0); "floor": per difetto (0,96 -> 0,9; -> mai sopra il valore di SSAP)."""
    from decimal import ROUND_FLOOR, ROUND_HALF_UP, Decimal, InvalidOperation
    if v is None:
        return None
    try:
        q = Decimal(1).scaleb(-FS_FORMAT["decimals"])
        return float(Decimal(repr(float(v))).quantize(
            q, rounding=ROUND_FLOOR if FS_FORMAT["mode"] == "floor" else ROUND_HALF_UP))
    except (TypeError, ValueError, InvalidOperation):
        return v


def fs_num(v, comma=True, dash="–"):
    """Fattore di sicurezza scritto con i decimali e il modo di approssimazione scelti (FS_FORMAT)."""
    if v is None:
        return dash
    r = fs_round(v)
    if not isinstance(r, float):
        return str(v)
    return num(r, FS_FORMAT["decimals"], comma, dash)


def fs_format_note(comma=True) -> str:
    """Frase per il report: quanti decimali e quale approssimazione per i Fs."""
    d = FS_FORMAT["decimals"]
    how = tr("arrotondati al valore più vicino") if FS_FORMAT["mode"] == "round" else tr("approssimati per difetto")
    dec = tr("1 decimale") if d == 1 else tr("{d} decimali").format(d=d)
    return tr("I fattori di sicurezza calcolati da SSAP sono riportati con {dec}, {come}; le variazioni "
              "percentuali e i confronti con il Fs di riferimento sono calcolati sui valori di SSAP non "
              "approssimati.").format(dec=dec, come=how)


def same_geometry(a: Scenario, b: Scenario) -> bool:
    return a.surfaces == b.surfaces


def same_water(a: Scenario, b: Scenario) -> bool:
    return a.water_table == b.water_table


def all_strata(scs) -> list[int]:
    ids = set()
    for sc in scs:
        if sc.strata is not None:
            ids.update(int(i) for i in sc.strata.index)
    return sorted(ids)


def strata_value(sc: Scenario, strato: int, col: str):
    if sc.strata is None or strato not in sc.strata.index:
        return None
    v = sc.strata.loc[strato, col]
    return None if v is None else float(v)


def used_params(scs, strato) -> list[str]:
    """Parametri dello strato non nulli in almeno uno scenario."""
    out = []
    for c in STRATA_COLS:
        if c == "str_idx":
            continue
        if any((strata_value(sc, strato, c) or 0) != 0 for sc in scs):
            out.append(c)
    return out




def _join(items, last_it="e", last_en="and", last_es="y"):
    """Elenco leggibile: "a, b e c" / "a, b and c" / "a, b y c"."""
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    last = last_en if is_en() else last_es if is_es() else last_it
    return ", ".join(items[:-1]) + f" {last} " + items[-1]


def _diff_items(ref: Scenario, sc: Scenario, comma=True) -> list[tuple[str, str]]:
    """Differenze di input di sc rispetto a ref come (tipo, testo); tipo e' indipendente dalla lingua:
    calc, water, strata, reinf, jrc, geometry, watertable."""
    out = []
    pr, ps = ref.calc_params(), sc.calc_params()
    for k in pr:
        if pr[k] != ps[k]:
            out.append(("calc", f"{tr(k)}: {pr[k] or '–'} → {ps[k] or '–'}"))
    wr, ws = ref.water_params(), sc.water_params()
    for k in wr:
        if k == "Superficie piezometrica":   # riportata sotto, con le coordinate
            continue
        if wr[k] != ws[k]:
            out.append(("water", tr("Falda – {k}: {a} → {b}").format(k=tr(k), a=wr[k] or "–", b=ws[k] or "–")))
    # stessa base della matrice dei dati modificati: valori caratteristici (se la riduzione NTC e' attiva
    # SSAP stampa i valori di progetto); l'attivazione della riduzione compare a parte fra i dati di calcolo
    reduced = any(s.ntc_reduction and s.ntc_mode != "rock" for s in (ref, sc))
    for st in all_strata([ref, sc]):
        for c in STRATA_COLS:
            if c == "str_idx":
                continue
            a, b = characteristic_value(ref, st, c), characteristic_value(sc, st, c)
            if _values_differ(a, b):
                txt = tr("Strato {st} – {par}: {a} → {b}").format(
                    st=st, par=tr(STRATA_LABELS[c]), a=num(a, 2, comma), b=num(b, 2, comma))
                if reduced and c in ("phi", "c", "cu"):
                    txt += " " + tr("(valori caratteristici)")
                out.append(("strata", txt))
    rr, rs = ref.reinf_params(), sc.reinf_params()
    for prefix, a, b, what_add, what_del in (
            ("Tiranti", ref.anchors, sc.anchors, "Interventi – tiranti/ancoraggi aggiunti: {n}",
             "Interventi – tiranti/ancoraggi eliminati: {n}"),
            ("Reti", ref.meshes, sc.meshes, "Interventi – reti in aderenza aggiunte: {n}",
             "Interventi – reti in aderenza eliminate: {n}"),
            ("Geosintetici", ref.grids, sc.grids, "Interventi – geosintetici (terre armate) aggiunti: {n}",
             "Interventi – geosintetici (terre armate) eliminati: {n}")):
        if bool(a) != bool(b):          # intervento aggiunto o tolto: una sola riga riassuntiva
            p = rs if b else rr
            det = [f"{tr(k).split(': ', 1)[-1]} {p[k]}" for k in p if k.startswith(prefix + ":") and p[k]
                   and "somma" not in k and "estensione" not in k]
            out.append(("reinf", tr(what_add if b else what_del).format(n=len(b or a))
                        + (f" ({'; '.join(det)})" if det else "")))
    for k in rr:
        if k.startswith("Interazione"):   # e' un risultato, non un dato di input
            continue
        if (k.startswith("Tiranti") and bool(ref.anchors) != bool(sc.anchors)) or \
                (k.startswith("Reti") and bool(ref.meshes) != bool(sc.meshes)) or \
                (k.startswith(("Geosintetici", "Terre armate")) and bool(ref.grids) != bool(sc.grids)):
            continue
        if rr[k] != rs[k]:
            out.append(("reinf", tr("Interventi – {k}: {a} → {b}").format(k=tr(k), a=rr[k] or "–", b=rs[k] or "–")))
    if ref.anchors and sc.anchors and len(ref.anchors) == len(sc.anchors) and ref.anchors != sc.anchors:
        out.append(("reinf", tr("Interventi – posizione o caratteristiche dei singoli tiranti modificate")))
    if ref.meshes and sc.meshes and len(ref.meshes) == len(sc.meshes) and ref.meshes != sc.meshes:
        out.append(("reinf", tr("Interventi – posizione o caratteristiche delle singole reti modificate")))
    if ref.grids and sc.grids and len(ref.grids) == len(sc.grids) and ref.grids != sc.grids:
        out.append(("reinf", tr("Interventi – posizione o caratteristiche dei singoli geosintetici modificate")))
    lr, ls = ref.load_params(), sc.load_params()
    if bool(ref.loads) != bool(sc.loads):
        p = ls if sc.loads else lr
        det = [f"{tr(k).split(': ', 1)[-1]} {p[k]}" for k in p if k.startswith("Sovraccarichi:") and p[k]]
        out.append(("loads", tr("Sovraccarichi aggiunti: {n}" if sc.loads else "Sovraccarichi eliminati: {n}")
                    .format(n=len(sc.loads or ref.loads)) + (f" ({'; '.join(det)})" if det else "")))
    elif ref.loads:
        for k in lr:
            if lr[k] != ls[k]:
                out.append(("loads", tr("Sovraccarichi – {k}: {a} → {b}").format(
                    k=tr(k), a=lr[k] or "–", b=ls[k] or "–")))
        if len(ref.loads) == len(sc.loads) and ref.loads != sc.loads and lr == ls:
            out.append(("loads", tr("Sovraccarichi – posizione o distribuzione dei singoli carichi modificate")))
    if not same_jrc(ref, sc):
        na = 0 if ref.jrc is None else len(ref.jrc)
        nb = 0 if sc.jrc is None else len(sc.jrc)
        out.append(("jrc", tr("Discontinuità JRC (Barton-Bandis) modificate: {a} → {b} famiglie").format(a=na, b=nb)))
    if not same_geometry(ref, sc):
        out.append(("geometry", tr("Geometria del pendio (superfici degli strati) modificata")))
    if not same_water(ref, sc):
        out.append(("watertable", tr("Superficie piezometrica (falda) modificata")))
    return out


CHANGE_CATEGORIES = ["Ricerca e calcolo", "Sisma (Kh, Kv)", "Riduzione NTC", "Parametri geotecnici",
                     "Geometria", "Falda e acquiferi", "Sovraccarichi", "Interventi"]
_SEISMIC_KEYS = ("Kh", "Kv", "c = Kv/Kh")
_NTC_KEYS = ("Riduzione NTC2018/EC7",)


def characteristic_value(sc: Scenario, strato: int, col: str):
    """Valore caratteristico del parametro: se la riduzione NTC e' attiva SSAP riporta i valori di
    progetto (tan φ/1,25; c/1,25; Cu/1,4), qui riportati al valore caratteristico."""
    import math
    v = strata_value(sc, strato, col)
    # con la modalita' "solo ammassi rocciosi" (Manuale SSAP p. 217) i terreni non sono ridotti e per
    # le rocce SSAP riduce c' e φ' equivalenti calcolati lungo la superficie, non i valori in tabella
    if v is None or not sc.ntc_reduction or sc.ntc_mode == "rock":
        return v
    if col == "phi":
        return math.degrees(math.atan(math.tan(math.radians(v)) * 1.25))
    if col == "c":
        return v * 1.25
    if col == "cu":
        return v * 1.4
    return v


def _values_differ(a, b) -> bool:
    """Tolleranza sugli arrotondamenti dei valori caratteristici ricalcolati da quelli ridotti."""
    return abs((a or 0) - (b or 0)) > max(0.02, 0.002 * abs(a or 0))


def _strata_changed(ref: Scenario, sc: Scenario) -> bool:
    for st in all_strata([ref, sc]):
        for c in STRATA_COLS:
            if c == "str_idx":
                continue
            if _values_differ(characteristic_value(ref, st, c), characteristic_value(sc, st, c)):
                return True
    return False


def change_matrix(ref: Scenario, scs) -> dict:
    """Per ogni categoria di CHANGE_CATEGORIES, lista di bool (uno per scenario): input diverso da ref."""
    out = {c: [] for c in CHANGE_CATEGORIES}
    pr = ref.calc_params()
    for sc in scs:
        ps = sc.calc_params()
        diff = {k for k in pr if pr[k] != ps[k]}
        kinds = {k for k, _t in _diff_items(ref, sc, False)}
        out["Ricerca e calcolo"].append(bool(diff - set(_SEISMIC_KEYS) - set(_NTC_KEYS) - {"File modello (.mod)"}))
        out["Sisma (Kh, Kv)"].append(bool(diff & set(_SEISMIC_KEYS)))
        out["Riduzione NTC"].append(bool(diff & set(_NTC_KEYS)))
        out["Parametri geotecnici"].append(_strata_changed(ref, sc) or "jrc" in kinds)
        out["Geometria"].append("geometry" in kinds)
        out["Falda e acquiferi"].append(bool(kinds & {"water", "watertable"}))
        out["Sovraccarichi"].append("loads" in kinds)
        out["Interventi"].append("reinf" in kinds)
    return out


def differences(ref: Scenario, sc: Scenario, comma=True) -> list[str]:
    """Elenco leggibile delle differenze di input di sc rispetto a ref."""
    return [t for _k, t in _diff_items(ref, sc, comma)]


def fsmap_mismatch(ref: Scenario, sc: Scenario) -> str:
    """Motivo per cui la mappa del Fs locale di sc non si puo' sottrarre da quella di ref ("" = confrontabili).

    Le mappe di SSAP sono confrontabili cella per cella solo se sono dello stesso tipo (LEM, qFEM, ...),
    con lo stesso quantile e sulla stessa griglia (origine, passo e dimensioni).
    """
    if sc.fsmap_grid is None:
        return tr("mappa del Fs locale non disponibile")
    if ref.fsmap_grid is None:
        return tr("mappa del Fs locale del riferimento non disponibile")
    if sc.fsmap_type != ref.fsmap_type:
        return tr("tipo di mappa diverso, {a} invece di {b}").format(a=sc.fsmap_type or "?", b=ref.fsmap_type or "?")
    if (sc.fsmap_quantile or 0) != (ref.fsmap_quantile or 0):
        return tr("quantile diverso, {a} invece di {b}").format(a=sc.fsmap_quantile, b=ref.fsmap_quantile)
    if sc.fsmap_grid.shape != ref.fsmap_grid.shape or any(
            abs(a - b) > 1e-6 for a, b in zip(sc.fsmap_extent, ref.fsmap_extent)):
        return tr("griglia della mappa diversa: estensione del modello o passo diversi")
    return ""


def same_jrc(a: Scenario, b: Scenario) -> bool:
    if a.jrc is None or b.jrc is None:
        return a.jrc is None and b.jrc is None
    return a.jrc.shape == b.jrc.shape and bool((a.jrc.values == b.jrc.values).all())


def reinf_sentences(scs, comma=True) -> list[str]:
    """Frasi sugli interventi: se la superficie a Fs minimo interessa pali, tiranti e reti."""
    out = []
    for s in scs:
        if not s.has_reinforcement:
            continue
        kinds = [(s.piles, s.piles_hit, tr("le palificate")), (s.anchors, s.anchors_hit, tr("i tiranti")),
                 (s.meshes, s.meshes_hit, tr("le reti in aderenza")),
                 (s.grids, s.grids_hit, tr("i geosintetici delle terre armate"))]
        yes = [k for items, hit, k in kinds if items and hit]
        no = [k for items, hit, k in kinds if items and not hit]
        parts = []
        if yes:
            parts.append(tr("interagisce con {elenco}").format(elenco=_join(yes)))
        if no:
            if is_en():
                parts.append("does not intersect " + _join(no, last_en="or"))
            elif is_es():
                parts.append("no intersecta " + _join(no, last_es="ni"))
            else:
                parts.append("non interseca " + ("né " if len(no) > 1 else "") + " né ".join(no))
        # solo il fatto (interazione si/no dalle tabelle SSAP), nessun giudizio sul contributo degli interventi
        out.append(tr("Nello scenario «{nome}» (Fs = {fs}) la superficie a Fs minimo ").format(
            nome=s.label, fs=fs_num(s.fs_min, comma)) + "; ".join(parts) + ".")
    return out


def same_aquifer(a: Scenario, b: Scenario) -> bool:
    """Stessa falda e stessi parametri di gestione degli acquiferi."""
    return a.water_params() == b.water_params() and same_water(a, b)


def water_sentences(scs, comma=True) -> list[str]:
    """Frasi sulla falda: scenari con effetto di filtrazione e pressioni sulla superficie critica."""
    out = []
    names = lambda ss: ", ".join(f"«{s.label}» ({tr('Fs')} = {fs_num(s.fs_min, comma)})" for s in ss)  # noqa: E731
    on = [s for s in scs if s.filtration_on]
    off = [s for s in scs if not s.filtration_on and s.water_table]
    if on and off:
        out.append(tr("L'effetto di filtrazione della falda è attivo negli scenari {nomi}; "
                      "gli altri scenari con falda non lo considerano.").format(nomi=names(on)))
        # coppie che differiscono solo per la gestione della falda: effetto isolato della filtrazione
        twins = [(a, b) for a in on for b in off
                 if len(a.piles) == len(b.piles)
                 and all(k == "water" for k, _t in _diff_items(b, a, comma))]
        for a, b in twins:
            d = (a.fs_min - b.fs_min) / b.fs_min * 100
            out.append(tr("Gli scenari «{n1}» e «{n2}» differiscono nei dati di input solo per l'effetto di "
                          "filtrazione della falda: Fs = {fs1} in «{n1}» e {fs2} in «{n2}» (variazione del {d}%).").format(
                fs1=fs_num(b.fs_min, comma), n1=b.label, fs2=fs_num(a.fs_min, comma), n2=a.label,
                d=("+" if d >= 0 else "") + num(d, 1, comma)))
    elif on and len(on) == len(scs) and len(scs) > 1:
        out.append(tr("In tutti gli scenari è attivo l'effetto di filtrazione della falda."))
    wet = [s for s in scs if (s.u_max or 0) > 0]
    if wet:
        out.append(tr("La superficie critica interessa terreni in falda (pressione dei pori U > 0) negli scenari: ")
                   + ", ".join(f"«{s.label}» (U max = {num(s.u_max, 1, comma)} kPa)" for s in wet) + ".")
    elif any(s.water_table for s in scs):
        out.append(tr("In tutti gli scenari la pressione dei pori alla base dei conci della superficie "
                      "a Fs minimo è nulla (U = 0)."))
    return out


def summary_sentences(scs, comma=True) -> list[str]:
    """Frasi di sintesi automatiche sui risultati."""
    valid = [s for s in scs if s.fs_min is not None]
    if not valid:
        return []
    lo = min(valid, key=lambda s: s.fs_min)
    hi = max(valid, key=lambda s: s.fs_min)
    out = [tr("Il fattore di sicurezza minimo più basso si ottiene nello scenario «{n1}» "
              "(Fs = {fs1}), il più alto nello scenario «{n2}» (Fs = {fs2}).").format(
        n1=lo.label, fs1=fs_num(lo.fs_min, comma), n2=hi.label, fs2=fs_num(hi.fs_min, comma))]
    if len(valid) > 1:
        rng = (hi.fs_min - lo.fs_min) / lo.fs_min * 100
        out.append(tr("Fra il Fs minimo più basso («{n1}») e il più alto («{n2}») la differenza è pari al {p}% "
                      "del valore più basso.").format(n1=lo.label, n2=hi.label, p=num(rng, 1, comma)))
    under = [s for s in valid if s.fs_design and s.fs_min < s.fs_design]
    if under:
        out.append(tr("Gli scenari con Fs inferiore al Fs di riferimento dell'analisi deficit/surplus sono: ")
                   + ", ".join(f"«{s.label}» ({tr('Fs')} = {fs_num(s.fs_min, comma)} < {num(s.fs_design, 2, comma)})"
                               for s in under) + ".")
    elif all(s.fs_design for s in valid):
        out.append(tr("In tutti gli scenari il fattore di sicurezza minimo risulta superiore "
                      "al Fs di riferimento dell'analisi deficit/surplus."))
    out += water_sentences(valid, comma)
    out += reinf_sentences(valid, comma)
    out += surfaces_sentences(valid, comma)
    out += forces_sentences(valid, comma)
    srm = [s for s in valid if s.fs_srm]
    if srm:
        d = max(abs(s.fs_srm - s.fs_min) / s.fs_min * 100 for s in srm)
        out.append(tr("I valori di Fs ottenuti con il metodo SRM differiscono da quelli LEM "
                      "al massimo del {p}%.").format(p=num(d, 1, comma)))
    return out


# ------------------------------------------------------------------ forze interconcio (B2)
def _topo_y(sc: Scenario, x):
    """Quota della topografia (superficie "SUP 1") all'ascissa x; None se fuori dalla sezione."""
    pts = next((p for n, p in sc.surfaces.items() if n.startswith("SUP 1")), [])
    ys = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if min(xa, xb) <= x <= max(xa, xb):
            ys.append(max(ya, yb) if xa == xb else ya + (yb - ya) * (x - xa) / (xb - xa))
    return max(ys) if ys else None


def force_checks(sc: Scenario) -> dict | None:
    """Controlli di qualita' della soluzione sulla superficie a Fs minimo, dalla tabella
    "DIAGRAMMA DELLE FORZE" del report (Manuale SSAP par. 2.10.2 e 7.2.2):
    - rho(x) = Fs / Fsv(x) dovrebbe restare < 1 su ogni verticale interconcio;
    - la linea di spinta (thrust line) dovrebbe restare dentro la massa scivolante (0 <= ht <= H);
    - E(x) < 0 indica forze interconcio di trazione (tipiche in testa al pendio con c' o Cu > 0).
    Le percentuali sono riferite alle verticali interne (esclusi gli estremi, dove H = 0)."""
    f = sc.forces
    if f is None or f.empty or len(f) < 3:
        return None
    inner = f.iloc[1:-1]
    n = len(inner)
    out_n = 0
    for r in inner.itertuples():
        top = _topo_y(sc, r.X)
        if top is None:
            continue
        h = top - (r.yt - r.ht)
        if r.ht < -0.01 or r.ht > h + 0.01:
            out_n += 1
    rho_n = int((inner["rho"] > 1.0).sum())
    e_n = int((inner["E"] < 0).sum())
    return {"n": n, "rho_max": float(f["rho"].max()), "rho_over": rho_n, "rho_pct": rho_n / n * 100,
            "thrust_out": out_n, "thrust_pct": out_n / n * 100, "tension": e_n, "tension_pct": e_n / n * 100}


def forces_sentences(scs, comma=True) -> list[str]:
    rows = [(s, force_checks(s)) for s in scs]
    rows = [(s, c) for s, c in rows if c]
    if not rows:
        return []
    out = []
    missing = [s for s in scs if all(s is not r for r, _ in rows)]
    rho = [(s, c) for s, c in rows if c["rho_over"]]
    if rho:
        out.append(tr("Il coefficiente ρ(x) delle forze interconcio supera 1 negli scenari: ")
                   + ", ".join(f"«{s.label}» (ρ max = {num(c['rho_max'], 3, comma)}; "
                               + tr("{p}% delle verticali").format(p=num(c["rho_pct"], 0, comma)) + ")"
                               for s, c in rho)
                   + tr(". Secondo il manuale di SSAP (par. 2.10.2) ρ(x) dovrebbe restare minore di 1; il "
                        "criterio può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo."))
    elif not missing:
        out.append(tr("In tutti gli scenari il coefficiente ρ(x) delle forze interconcio resta minore di 1 "
                      "(Manuale SSAP, par. 2.10.2)."))
    else:
        out.append(tr("{dove} il coefficiente ρ(x) delle forze interconcio resta minore di 1 "
                      "(Manuale SSAP, par. 2.10.2).").format(dove=_in_scenarios([s for s, _ in rows])))
    thr = [s for s, c in rows if c["thrust_out"]]
    if thr:
        out.append(tr("La linea di spinta esce dalla massa scivolante negli scenari: ")
                   + ", ".join(f"«{s.label}»" for s in thr) + ".")
    if missing:
        out.append(tr("{dove} il report non contiene la tabella delle forze interconcio: "
                      "ρ(x) e linea di spinta non sono controllati.").format(dove=_for_scenarios(missing)))
    return out


# ------------------------------------------------------------------ tutte le superfici generate (B1)
def surfaces_stats(sc: Scenario) -> dict | None:
    """Statistiche delle superfici generate da SSAP (fregs.tmp)."""
    import numpy as np

    f, b = sc.surf_fs, sc.surf_balance
    if f is None or not len(f):
        return None
    thr = sc.fs_design
    below = int((f < thr).sum()) if thr else None
    return {"n": int(len(f)), "fs_min": float(f.min()), "p10": float(np.percentile(f, 10)),
            "median": float(np.median(f)), "below": below,
            "below_pct": None if below is None else below / len(f) * 100,
            "deficit_n": int((b < 0).sum()), "balance_min": float(b.min())}


def _labels(scs) -> str:
    return ", ".join(f"«{s.label}»" for s in scs)


def _in_scenarios(scs) -> str:
    """"Nello scenario «a»" / "Negli scenari «a», «b»" (inizio di frase)."""
    return (tr("Nello scenario {nomi}") if len(scs) == 1 else tr("Negli scenari {nomi}")).format(nomi=_labels(scs))


def _for_scenarios(scs) -> str:
    """"Per lo scenario «a»" / "Per gli scenari «a», «b»" (inizio di frase)."""
    return (tr("Per lo scenario {nomi}") if len(scs) == 1 else tr("Per gli scenari {nomi}")).format(nomi=_labels(scs))


def surfaces_sentences(scs, comma=True) -> list[str]:
    """Frasi sulle superfici di fregs.tmp. Le affermazioni valgono solo per gli scenari con dati
    utilizzabili: gli altri sono elencati a parte, mai inclusi in un «tutti gli scenari»."""
    rows = [(s, surfaces_stats(s)) for s in scs]
    rows = [(s, st) for s, st in rows if st and st["below"] is not None]
    if not rows:
        return []
    missing = [s for s in scs if all(s is not r for r, _ in rows)]
    bad = [(s, st) for s, st in rows if st["below"]]
    out = []
    if bad:
        out.append(tr("Fra le superfici registrate da SSAP nel file fregs.tmp (non solo le 10 critiche del "
                      "report), quelle con Fs inferiore al Fs di riferimento sono: ")
                   + ", ".join(tr("{k} su {tot} ({p}%) in «{n}» (deficit massimo {d} kN/m)").format(
                       k=st["below"], tot=st["n"], p=pct_text(st["below_pct"], comma), n=s.label,
                       d=num(-st["balance_min"], 1, comma))
                       for s, st in bad) + ".")
    ok = [s for s, st in rows if not st["below"]]
    if ok:
        if not missing and not bad:
            out.append(tr("In tutti gli scenari nessuna delle superfici registrate da SSAP nel file fregs.tmp "
                          "ha Fs inferiore al Fs di riferimento."))
        else:
            out.append(tr("{dove} nessuna delle superfici registrate da SSAP nel file fregs.tmp "
                          "ha Fs inferiore al Fs di riferimento.").format(dove=_in_scenarios(ok)))
    if missing:
        out.append(tr("{dove} il file fregs.tmp non è disponibile o non corrisponde all'analisi "
                      "del report: mancano quindi le statistiche sulle superfici registrate.")
                   .format(dove=_for_scenarios(missing)))
    return out


def pct_text(p, comma=True) -> str:
    """Percentuale con un decimale; "< 0,1" per valori piccoli ma non nulli."""
    if p is None:
        return "–"
    if 0 < p < 0.05:
        return "< " + num(0.1, 1, comma)
    return num(p, 1, comma)
