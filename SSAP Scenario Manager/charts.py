"""Grafici del report (matplotlib -> PNG)."""
from __future__ import annotations

import os
import threading
from contextlib import contextmanager

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import cm, colors  # noqa: E402

from i18n import tr  # noqa: E402

DPI = 300  # risoluzione dei grafici nel report Word/PDF
_local = threading.local()  # risoluzione diversa per thread (anteprima dell'interfaccia)


@contextmanager
def render_dpi(dpi):
    """Usa una risoluzione diversa da DPI per i grafici creati in questo blocco."""
    old = getattr(_local, "dpi", None)
    _local.dpi = dpi
    try:
        yield
    finally:
        _local.dpi = old
SCEN_COLORS = ["#1f5fa8", "#d1495b", "#2e933c", "#e08e0b", "#7b4fa0",
               "#00798c", "#8c564b", "#c2185b", "#5d6d7e", "#9e9d24"]
GEO_COLOR = "#555555"
WATER_COLOR = "#2b8cd8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "axes.grid": True,
    "grid.color": "#dddddd",
    "grid.linewidth": 0.4,
    "axes.axisbelow": True,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.minor.width": 0.4,
    "ytick.minor.width": 0.4,
    "lines.linewidth": 0.8,
    "patch.linewidth": 0.5,
    "hatch.linewidth": 0.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.fontsize": 8,
    "legend.frameon": False,
})


# Spessore delle linee: tutti i disegni usano _lw(), cosi' basta cambiare LINE_SCALE
# per renderli piu' sottili o piu' marcati (0.55 = linee sottili, aspetto tecnico).
LINE_SCALE = 0.55


def _fs(v) -> str:
    """Fattore di sicurezza nelle etichette dei grafici: decimali e approssimazione scelti dall'utente
    (compare.FS_FORMAT), punto decimale come negli altri numeri dei grafici."""
    import compare as cmp
    return cmp.fs_num(v, False)


def _lw(v: float) -> float:
    return round(max(0.35, v * LINE_SCALE), 2)


def scen_color(i: int) -> str:
    return SCEN_COLORS[i % len(SCEN_COLORS)]


def _fig(figsize, nrows=1, ncols=1, **kw):
    """Figura con layout automatico: tiene la legenda esterna senza sovrapposizioni."""
    return plt.subplots(nrows, ncols, figsize=figsize, layout="constrained", **kw)


def _legend_out(fig, ax=None, handles=None, ncol=None):
    """Legenda fuori dall'area del grafico, centrata sotto, senza coprire i dati."""
    if handles is None:
        handles, labels = (ax or fig.axes[0]).get_legend_handles_labels()
    else:
        labels = [h.get_label() for h in handles]
    if not handles:
        return
    if ncol is None:
        longest = max(len(t) for t in labels)
        ncol = len(labels) if sum(len(t) for t in labels) <= 90 else (1 if longest > 55 else 2)
    fig.legend(handles, labels, loc="outside lower center", ncol=max(1, ncol), frameon=False)


def _save(fig, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    dpi = getattr(_local, "dpi", None) or DPI
    fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)
    return path


def _draw_geometry(ax, sc, alpha=1.0, label=True, water=True):
    first = True
    for name, pts in sc.surfaces.items():
        xs, ys = zip(*pts)
        topo = name.startswith("SUP 1")
        ax.plot(xs, ys, color="black" if topo else GEO_COLOR,
                lw=_lw(1.4) if topo else _lw(0.9), alpha=alpha, zorder=2,
                label=(tr("Geometria strati") if (label and first and not topo) else None))
        if not topo:
            first = False
    if water and sc.water_table:
        xs, ys = zip(*sc.water_table)
        ax.plot(xs, ys, color=WATER_COLOR, lw=_lw(1.1), ls="--", alpha=alpha, zorder=2,
                label=tr("Falda") if label else None)


def _frame(ax, scs, margin=0.04):
    xs, ys = [], []
    for sc in scs:
        for pts in sc.surfaces.values():
            xs += [p[0] for p in pts]
            ys += [p[1] for p in pts]
    if xs:
        dx, dy = max(xs) - min(xs), max(ys) - min(ys)
        ax.set_xlim(min(xs) - dx * margin, max(xs) + dx * margin)
        ax.set_ylim(min(ys) - dy * 0.08, max(ys) + dy * 0.15)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")


def section_scenario(sc, path, title=None, reinf=True, zoom=False, loads=True):
    """Sezione con geometria, falda e le 10 superfici a minor Fs colorate per Fs.

    reinf: disegna tiranti, reti e geosintetici; zoom: inquadra solo la zona degli interventi;
    loads: disegna i sovraccarichi in superficie.
    """
    fig, ax = _fig((9, 4.6) if not zoom else (9, 5.4))
    _draw_geometry(ax, sc)
    if sc.slips:
        fss = [s.fs for s in sc.slips]
        lo, hi = min(fss), max(fss)
        norm = colors.Normalize(vmin=lo, vmax=hi if hi > lo else lo + 0.01)
        cmap = matplotlib.colormaps["autumn"]
        for s in reversed(sc.slips[1:]):
            xs, ys = zip(*s.points)
            ax.plot(xs, ys, color=cmap(norm(s.fs)), lw=_lw(0.9), alpha=0.9, zorder=3)
        s0 = sc.slips[0]
        xs, ys = zip(*s0.points)
        ax.plot(xs, ys, color="#c00000", lw=_lw(2.4), zorder=4, label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(s0.fs)}"))
        sm = cm.ScalarMappable(norm=norm, cmap=cmap)
        cb = fig.colorbar(sm, ax=ax, shrink=0.8, aspect=30, pad=0.01)
        cb.set_label(tr("Fs (10 superfici critiche)"))
    if sc.sup_min_srm and sc.slips and sc.sup_min_srm != sc.slips[0].points:
        xs, ys = zip(*sc.sup_min_srm)
        ax.plot(xs, ys, color="#6a1b9a", lw=_lw(1.5), ls=":", zorder=4,
                label=tr("Superficie Fs min SRM") + ('' if sc.fs_srm is None else f' = {_fs(sc.fs_srm)}'))
    _draw_piles(ax, sc)
    if reinf or zoom:
        _draw_anchors(ax, sc, labels=zoom or len(sc.anchors) <= 12)
        _draw_meshes(ax, sc, labels=zoom or len(sc.meshes) <= 12)
        _draw_grids(ax, sc, labels=zoom)
    ytop = _draw_loads(ax, sc) if loads else None
    _frame(ax, [sc])
    if not zoom:
        _fit_loads(ax, ytop)
    if zoom:
        box = reinf_bbox(sc)
        if box:
            x0, x1, y0, y1 = box
            ax.set_xlim(x0, x1)
            ax.set_ylim(y0, y1)
    ax.set_title(title or sc.label)
    _legend_out(fig, ax)
    return _save(fig, path)


def _topo(sc):
    return next((pts for name, pts in sc.surfaces.items() if name.startswith("SUP 1")), [])


def _topo_y(sc, x):
    """Quota massima della topografia all'ascissa x (None se fuori dalla sezione)."""
    pts, ys = _topo(sc), []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if min(xa, xb) <= x <= max(xa, xb):
            ys.append(max(ya, yb) if xa == xb else ya + (yb - ya) * (x - xa) / (xb - xa))
    return max(ys) if ys else None


def _topo_between(sc, x1, x2):
    """Tratto della topografia compreso fra x1 e x2 (per disegnare le reti in aderenza)."""
    lo, hi = min(x1, x2), max(x1, x2)
    pts, out = _topo(sc), []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if max(xa, xb) < lo or min(xa, xb) > hi:
            continue
        for x, y in ((xa, ya), (xb, yb)):
            if xa != xb and (x < lo or x > hi):
                xc = lo if x < lo else hi
                y = ya + (yb - ya) * (xc - xa) / (xb - xa)
                x = xc
            if not out or out[-1] != (x, y):
                out.append((x, y))
    return out


def anchor_line(sc, a):
    """Testa, inizio del tratto cementato e fondo del tirante.

    SSAP misura beta dall'orizzontale verso l'interno del pendio (pendio con monte a destra);
    se il tirante uscirebbe dal terreno si usa la direzione opposta.
    """
    import math
    b = math.radians(a["beta"])
    for sgn in (1, -1):
        dx, dy = sgn * math.cos(b), math.sin(b)
        xe, ye = a["x"] + dx * a["L"], a["y"] + dy * a["L"]
        ty = _topo_y(sc, xe)
        if ty is None or ye <= ty + 1e-6:
            break
    else:
        dx, dy = math.cos(b), math.sin(b)
    lf = a["L"] * (1 - max(0.0, min(100.0, a.get("Lc") or 0)) / 100)
    head = (a["x"], a["y"])
    return head, (a["x"] + dx * lf, a["y"] + dy * lf), (a["x"] + dx * a["L"], a["y"] + dy * a["L"])


ANCHOR_COLOR = "#8a5a00"
MESH_COLOR = "#2e933c"


def _draw_anchors(ax, sc, labels=True):
    for k, a in enumerate(sc.anchors):
        head, mid, end = anchor_line(sc, a)
        ax.plot([head[0], mid[0]], [head[1], mid[1]], color=ANCHOR_COLOR, lw=_lw(1.0), zorder=5,
                label=tr("Tirante (tratto libero)") if k == 0 else None)
        ax.plot([mid[0], end[0]], [mid[1], end[1]], color=ANCHOR_COLOR, lw=_lw(2.6), zorder=5,
                solid_capstyle="butt", label=tr("Tirante (tratto cementato)") if k == 0 else None)
        ax.plot(*head, marker="s", ms=3, color=ANCHOR_COLOR, zorder=6)
        if labels:
            ax.annotate(f"T{a['n']}", end, xytext=(3, -3), textcoords="offset points", fontsize=6.5,
                        color=ANCHOR_COLOR, ha="left", va="top", zorder=6)


def _draw_meshes(ax, sc, labels=True):
    for k, m in enumerate(sc.meshes):
        pts = _topo_between(sc, m["x1"], m["x2"])
        if len(pts) < 2:
            continue
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=MESH_COLOR, lw=_lw(4.0), alpha=0.75, solid_capstyle="butt", zorder=4,
                label=tr("Rete in aderenza (wiremesh)") if k == 0 else None)
        if labels:
            ax.annotate(f"R{m['n']}", pts[len(pts) // 2], xytext=(-4, 5), textcoords="offset points",
                        fontsize=6.5, color=MESH_COLOR, ha="right", va="bottom", fontweight="bold", zorder=6)


LOAD_COLOR = "#a0306e"


def _draw_loads(ax, sc, labels=True):
    """Sovraccarichi in superficie: frecce sulla topografia fra X1 e X2, lunghe in proporzione a q.

    Convenzione del Manuale SSAP (par. 3.4.2, fig. 3.4.1): alpha e' misurato dall'orizzontale
    (0 < alpha < 180, 90 = verticale) e la forza e' diretta verso il pendio: direzione (cos a, -sin a).
    """
    import math
    import numpy as np
    topo = _topo(sc)
    if not sc.loads or not topo:
        return None
    ytop = None
    xs_t = [p[0] for p in topo]
    width = max(xs_t) - min(xs_t) or 1.0
    qmax = max(max(abs(ld["q1"]), abs(ld["q2"])) for ld in sc.loads) or 1.0
    lmax = 0.07 * width
    for k, ld in enumerate(sc.loads):
        a = math.radians(ld["alpha"] or 90.0)
        dx, dy = math.cos(a), -math.sin(a)
        span = abs(ld["x2"] - ld["x1"])
        n = int(max(3, min(9, round(span / width * 60) + 1)))
        tails = []
        for j, x in enumerate(np.linspace(ld["x1"], ld["x2"], n)):
            y = _topo_y(sc, x)
            if y is None:
                continue
            t = j / (n - 1)
            q = ld["q1"] + (ld["q2"] - ld["q1"]) * t
            length = lmax * max(0.25, abs(q) / qmax)
            tail = (x - dx * length, y - dy * length)
            tails.append(tail)
            ax.annotate("", (x, y), xytext=tail, zorder=6,
                        arrowprops=dict(arrowstyle="-|>", color=LOAD_COLOR, lw=_lw(1.0),
                                        shrinkA=0, shrinkB=0, mutation_scale=7))
        if tails:
            hi = max(p[1] for p in tails)
            ytop = hi if ytop is None else max(ytop, hi)
        if len(tails) >= 2:
            ax.plot(*zip(*tails), color=LOAD_COLOR, lw=_lw(1.0), zorder=6,
                    label=tr("Sovraccarico in superficie") if k == 0 else None)
        if labels and tails:
            q = (f"{ld['q1']:.1f}" if ld["q1"] == ld["q2"] else f"{ld['q1']:.1f}–{ld['q2']:.1f}")
            top = max(tails, key=lambda p: p[1])
            ax.annotate(f"Q{ld['n']}: {q} kPa", (sum(p[0] for p in tails) / len(tails), top[1]),
                        xytext=(0, 3), textcoords="offset points", ha="center", va="bottom",
                        fontsize=6.5, color=LOAD_COLOR, zorder=6)
    return ytop


def _fit_loads(ax, ytop):
    """Allarga l'asse Y perche' frecce ed etichette dei sovraccarichi restino nel riquadro."""
    if ytop is None:
        return
    y0, y1 = ax.get_ylim()
    need = ytop + 0.08 * (y1 - y0)
    if need > y1:
        ax.set_ylim(y0, need)


GRID_COLOR = "#1f5fa8"


def grid_lines(sc, g):
    """Tratto principale e risvolti di un geosintetico (terra armata), come liste di punti.

    Convenzione del Manuale SSAP (par. 2.4.4, 3.4.4): il geosintetico e' orizzontale, parte dalla testa
    (X, Y sul paramento) ed entra nel pendio per la lunghezza L. Il risvolto sinistro (Lws) risale lungo
    il paramento fino al livello superiore e rientra orizzontalmente; il risvolto destro (Lwd) e' disegnato
    in modo analogo all'estremita' interna. Il disegno dei risvolti e' schematico.
    """
    import math
    sgn = sc.grid_direction(g)
    x, y, L = g["x"], g["y"], g["L"]
    end = (x + sgn * L, y)
    above = [o for o in sc.grids if o is not g and o["y"] > y + 1e-6]
    nxt = min(above, key=lambda o: o["y"]) if above else None
    gap = (nxt["y"] - y) if nxt else None

    def wrap(base, length, follow_face):
        if not length or length <= 0:
            return []
        if gap:
            h = min(gap, length)
        else:   # livello piu' alto: il risvolto non deve uscire dal terreno
            ty = sc.topo_y(base[0] + sgn * 0.5) if follow_face else sc.topo_y(base[0])
            room = (ty - base[1]) if ty is not None else 0.5
            h = min(0.5, length / 2, max(0.05, room * 0.8))
        if follow_face and nxt and abs(nxt["x"] - x) <= 2 * gap and h == gap:
            top = (nxt["x"], nxt["y"])
        else:
            top = (base[0], base[1] + h)
        rest = length - math.dist(base, top)
        back = sgn if follow_face else -sgn
        return [base, top] + ([(top[0] + back * rest, top[1])] if rest > 0 else [])

    return [(x, y), end], wrap((x, y), g.get("Lws"), True), wrap(end, g.get("Lwd"), False)


def _draw_grids(ax, sc, labels=True):
    for k, g in enumerate(sc.grids):
        main, lw_s, lw_d = grid_lines(sc, g)
        ax.plot(*zip(*main), color=GRID_COLOR, lw=_lw(1.6), zorder=5, solid_capstyle="butt",
                label=tr("Geosintetico/geogriglia (terra armata)") if k == 0 else None)
        for j, w in enumerate((lw_s, lw_d)):
            if w:
                ax.plot(*zip(*w), color=GRID_COLOR, lw=_lw(0.9), ls="--", zorder=5,
                        label=tr("Risvolto del geosintetico") if k == 0 and j == 0 else None)
        ax.plot(*main[0], marker="o", ms=2, color=GRID_COLOR, zorder=6)
        if labels:
            ax.annotate(f"G{g['n']}", main[1], xytext=(3, 0), textcoords="offset points", fontsize=6,
                        color=GRID_COLOR, ha="left" if main[1][0] >= main[0][0] else "right",
                        va="center", zorder=6)


def reinf_bbox(sc, margin=0.12):
    """Riquadro (x0, x1, y0, y1) che contiene palificate, tiranti, reti e geosintetici; None se assenti."""
    xs, ys = [], []
    for p in sc.piles:
        xs += [p["x"]]
        ys += [p["y"], p["y"] - p["L"]]
    for a in sc.anchors:
        for x, y in anchor_line(sc, a):
            xs.append(x)
            ys.append(y)
    for m in sc.meshes:
        for x, y in _topo_between(sc, m["x1"], m["x2"]):
            xs.append(x)
            ys.append(y)
    for g in sc.grids:
        for part in grid_lines(sc, g):
            for x, y in part:
                xs.append(x)
                ys.append(y)
    if not xs:
        return None
    dx = max(max(xs) - min(xs), 10.0)
    dy = max(max(ys) - min(ys), 6.0)
    return (min(xs) - dx * margin, max(xs) + dx * margin, min(ys) - dy * margin, max(ys) + dy * margin * 2)


def section_compare(scs, path):
    """Sovrapposizione delle superfici a Fs minimo di tutti gli scenari."""
    fig, ax = _fig((9, 4.8))
    geos = []
    for sc in scs:
        key = tuple(tuple(v) for v in sc.surfaces.values())
        if key not in geos:
            geos.append(key)
    _draw_geometry(ax, scs[0])
    if len(geos) > 1:
        for sc in scs[1:]:
            _draw_geometry(ax, sc, alpha=0.35, label=False, water=False)
    for i, sc in enumerate(scs):
        if not sc.slips:
            continue
        xs, ys = zip(*sc.slips[0].points)
        ax.plot(xs, ys, color=scen_color(i), lw=_lw(2.0), zorder=4,
                label=f"{sc.label}  ({tr('Fs')} = {_fs(sc.fs_min)})")
    _frame(ax, scs)
    ax.set_title(tr("Confronto superfici a Fs minimo"))
    _legend_out(fig, ax)
    return _save(fig, path)


def fs_bars(scs, path, fs_design=None):
    import numpy as np

    n = len(scs)
    has_srm = any(sc.fs_srm for sc in scs)
    fig, ax = _fig((max(6, 1.3 * n + 3), 4.2))
    x = np.arange(n)
    w = 0.38 if has_srm else 0.6
    lem = [sc.fs_min or 0 for sc in scs]
    b1 = ax.bar(x - (w / 2 if has_srm else 0), lem, w, color=[scen_color(i) for i in range(n)],
                label=tr("Fs min (LEM)"))
    for r, v in zip(b1, lem):
        ax.annotate(_fs(v), (r.get_x() + r.get_width() / 2, v), ha="center", va="bottom",
                    fontsize=8, xytext=(0, 2), textcoords="offset points")
    if has_srm:
        srm = [sc.fs_srm or 0 for sc in scs]
        b2 = ax.bar(x + w / 2, srm, w, color=[scen_color(i) for i in range(n)], alpha=0.45,
                    hatch="//", edgecolor="white", label=tr("Fs min (SRM)"))
        for r, v in zip(b2, srm):
            if v:
                ax.annotate(_fs(v), (r.get_x() + r.get_width() / 2, v), ha="center",
                            va="bottom", fontsize=8, xytext=(0, 2), textcoords="offset points")
    if fs_design:
        ax.axhline(fs_design, color="#c00000", ls="--", lw=_lw(1.2), label=tr("Fs rif. deficit = {fs}").format(fs=f"{fs_design:.2f}"))
    ax.set_xticks(x)
    ax.set_xticklabels([_wrap(sc.label) for sc in scs], fontsize=8)
    ax.set_ylabel(tr("Fattore di sicurezza"))
    top = max(lem + [fs_design or 0] + [sc.fs_srm or 0 for sc in scs])
    ax.set_ylim(0, top * 1.15)
    ax.set_title(tr("Fattore di sicurezza minimo per scenario"))
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    handles = [Patch(facecolor="#777777", label=tr("Fs min (LEM)"))]
    if has_srm:
        handles.append(Patch(facecolor="#777777", alpha=0.45, hatch="//", edgecolor="white",
                             label=tr("Fs min (SRM)")))
    if fs_design:
        handles.append(Line2D([], [], color="#c00000", ls="--", label=tr("Fs rif. deficit = {fs}").format(fs=f"{fs_design:.2f}")))
    _legend_out(fig, handles=handles)
    ax.grid(axis="x", visible=False)
    return _save(fig, path)


def fs_top10(scs, path, fs_design=None):
    fig, ax = _fig((max(6, 1.3 * len(scs) + 3), 4.0))
    for i, sc in enumerate(scs):
        fss = [s.fs for s in sc.slips]
        if not fss:
            continue
        ax.scatter([i] * len(fss), fss, color=scen_color(i), s=22, alpha=0.75, zorder=3)
        ax.plot([i - 0.25, i + 0.25], [fss[0]] * 2, color=scen_color(i), lw=_lw(2.4))
        ax.plot([i, i], [min(fss), max(fss)], color=scen_color(i), lw=_lw(0.8), alpha=0.6)
    if fs_design:
        ax.axhline(fs_design, color="#c00000", ls="--", lw=_lw(1.1), label=tr("Fs rif. deficit = {fs}").format(fs=f"{fs_design:.2f}"))
        _legend_out(fig, ax)
    ax.set_xticks(range(len(scs)))
    ax.set_xticklabels([_wrap(sc.label) for sc in scs], fontsize=8)
    ax.set_ylabel(tr("Fs"))
    ax.set_title(tr("Dispersione dei Fs delle 10 superfici critiche"))
    ax.grid(axis="x", visible=False)
    return _save(fig, path)


def local_fs(scs, path):
    fig, axs = _fig((9, 5.8), 2, 1, sharex=True)
    any_data = False
    for i, sc in enumerate(scs):
        f = sc.forces
        if f is None or f.empty:
            continue
        any_data = True
        axs[0].plot(f["X"], f["FS_qFEM"], color=scen_color(i), lw=_lw(1.4), label=sc.label)
        axs[1].plot(f["X"], f["FS_pqPATH"], color=scen_color(i), lw=_lw(1.4), label=sc.label)
    for ax, t in zip(axs, [tr("Fs locale qFEM lungo la superficie critica"),
                           tr("Fs locale p-qPATH lungo la superficie critica")]):
        ax.axhline(1.0, color="#c00000", lw=_lw(0.9), ls=":")
        ax.set_title(t)
        ax.set_ylabel(tr("Fs locale"))
    axs[1].set_xlabel("X (m)")
    if any_data:
        _legend_out(fig, axs[0])
    return _save(fig, path)


def shear_profile(sc, path, color="#1f5fa8"):
    f = sc.shear
    fig, ax = _fig((9, 3.6))
    if f is not None and not f.empty:
        ax.plot(f["X"], f["TauStrength"], color="#2e933c", lw=_lw(1.6), label=tr("τ resistente (kPa)"))
        ax.plot(f["X"], f["TauStress"], color="#c00000", lw=_lw(1.6), label=tr("τ agente (kPa)"))
        ax.fill_between(f["X"], f["TauStress"], f["TauStrength"],
                        where=f["TauStrength"] >= f["TauStress"], color="#2e933c", alpha=0.12)
        ax.fill_between(f["X"], f["TauStress"], f["TauStrength"],
                        where=f["TauStrength"] < f["TauStress"], color="#c00000", alpha=0.18)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("τ (kPa)")
    ax.set_title(tr("Sforzi di taglio lungo la superficie critica – {nome}").format(nome=sc.label))
    _legend_out(fig, ax)
    return _save(fig, path)


def hoek_curves(scs, strato, path):
    fig, axs = _fig((9, 3.8), 1, 2)
    for i, sc in enumerate(scs):
        h = sc.hoek.get(strato)
        if h is None:
            continue
        axs[0].plot(h["sigmaN"], h["tau"], color=scen_color(i), lw=_lw(1.5), label=sc.label)
        axs[1].plot(h["sigmaN"], h["phi"], color=scen_color(i), lw=_lw(1.5), label=sc.label)
    axs[0].set_xlabel("σn' (kPa)")
    axs[0].set_ylabel(tr("τ resistenza (kPa)"))
    axs[0].set_title(tr("Strato {n} – inviluppo di rottura").format(n=strato))
    axs[1].set_xlabel("σn' (kPa)")
    axs[1].set_ylabel(tr("φ' equivalente (°)"))
    axs[1].set_title(tr("Strato {n} – φ' equivalente").format(n=strato))
    _legend_out(fig, axs[0])
    return _save(fig, path)


# ------------------------------------------------------------------ falda
def fluid_map(sc, path, title=None):
    """Mappa delle pressioni dei fluidi Uo (dati fluidmap_final.tmp di SSAP) con geometria,
    superficie piezometrica e superficie a Fs minimo."""
    import numpy as np

    if sc.fluid_grid is None or not sc.fluid_extent:
        raise ValueError(tr("lo scenario «{nome}» non ha la mappa delle pressioni dei fluidi "
                            "(fluidmap_final.tmp)").format(nome=sc.label))
    x0, dx, y0, dy = sc.fluid_extent
    g = _fill_sparse(np.asarray(sc.fluid_grid, dtype=float), radius=max(2, int(round(0.8 / dx))))
    ny, nx = g.shape
    xs = x0 + dx * np.arange(nx)
    ys = y0 + dy * np.arange(ny)
    z = np.ma.masked_less_equal(g, 0.0)
    fig, ax = _fig((9, 4.8))
    vmax = float(z.max()) if z.count() else 1.0
    im = ax.imshow(z, origin="lower", cmap="YlGnBu", vmin=0, vmax=vmax, interpolation="nearest",
                   extent=(x0 - dx / 2, xs[-1] + dx / 2, y0 - dy / 2, ys[-1] + dy / 2),
                   zorder=1, rasterized=True)
    if z.count():
        step = _nice_step(vmax / 6)
        levels = np.arange(step, vmax, step)
        if len(levels):
            cs = ax.contour(xs, ys, g, levels=levels, colors="#1b3a5c", linewidths=0.45, alpha=0.7, zorder=2)
            ax.clabel(cs, fmt=lambda v: f"{v:g}", fontsize=6, inline=True)
    _draw_geometry(ax, sc)
    if sc.slips:
        px, py = zip(*sc.slips[0].points)
        ax.plot(px, py, color="#c00000", lw=_lw(2.0), zorder=4, label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(sc.fs_min)}"))
    _draw_piles(ax, sc)
    _frame(ax, [sc])
    rows = np.where((g > 0).any(axis=1))[0]
    if len(rows):   # i dati possono scendere sotto il limite inferiore del modello
        lo, hi = ax.get_ylim()
        ax.set_ylim(min(lo, ys[rows[0]] - dy), hi)
    ax.grid(False)
    cb = fig.colorbar(im, ax=ax, shrink=0.8, aspect=30, pad=0.01)
    cb.set_label("Uo (kPa)")
    ax.set_title(title or tr("Pressioni dei fluidi – {nome}").format(nome=sc.label))
    _legend_out(fig, ax)
    return _save(fig, path)


# Palette delle mappe di SSAP (fsmap.gnuplot.plt, cbrange 0.1..10, scala lineare)
FSMAP_RANGE = (0.1, 10.0)
_FSMAP_STOPS = {
    "FS": [(0.0, "purple"), (0.05556, "red"), (0.09091, "yellow"), (0.18182, "green"), (1.0, "blue")],
    "OSR": [(0.0, "blue"), (0.05556, "green"), (0.09091, "yellow"), (0.19192, "red"), (1.0, "purple")],
}


# Schiarimento della palette di SSAP nella mappa ridisegnata (0 = colori pieni di SSAP, 1 = bianco): stessi
# colori nello stesso ordine e alla stessa scala, ma mescolati col bianco perché quelli pieni sono troppo carichi.
FSMAP_LIGHTEN = 0.40


def _fsmap_cmap(kind, lighten=0.0):
    stops = [(v, tuple(c + (1.0 - c) * lighten for c in colors.to_rgb(col))) for v, col in _FSMAP_STOPS[kind]]
    return colors.LinearSegmentedColormap.from_list(f"ssap_{kind}_{lighten:g}", stops)


def _fsmap_filled(sc):
    """Griglia del Fs locale con le celle vuote isolate riempite (come per la mappa dei fluidi);
    i valori sono limitati a 10, il massimo della scala di SSAP (SSAP scrive 50 dove non c'e' rottura)."""
    import numpy as np
    x0, dx, y0, dy = sc.fsmap_extent
    g = np.asarray(sc.fsmap_grid, dtype=float)
    g = np.where(g > 0, np.minimum(g, FSMAP_RANGE[1]), 0.0)
    return _fill_sparse(g, radius=2)


def _fsmap_axes_extent(sc, g):
    import numpy as np
    x0, dx, y0, dy = sc.fsmap_extent
    ny, nx = g.shape
    xs = x0 + dx * np.arange(nx)
    ys = y0 + dy * np.arange(ny)
    return xs, ys, (x0 - dx / 2, xs[-1] + dx / 2, y0 - dy / 2, ys[-1] + dy / 2)


def _fsmap_ylim(ax, g, ys, dy):
    import numpy as np
    rows = np.where((g != 0).any(axis=1))[0]
    if len(rows):   # i dati possono scendere sotto il limite inferiore del modello
        lo, hi = ax.get_ylim()
        ax.set_ylim(min(lo, ys[rows[0]] - dy), hi)


def fsmap_kind(sc):
    return "OSR" if sc.fsmap_type == "OSR" else "FS"


def fs_local_map(sc, path, title=None):
    """Mappa del Fs locale (o OSR) di SSAP ridisegnata da fsmap_final.tmp, con la scala e la palette di
    SSAP (0.1..10) schiarita (FSMAP_LIGHTEN), la curva Fs locale = 1, la geometria e le superfici a Fs minimo LEM e SRM."""
    import numpy as np
    if sc.fsmap_grid is None or not sc.fsmap_extent:
        raise ValueError(tr("lo scenario «{nome}» non ha i dati della mappa del Fs locale "
                            "(fsmap_final.tmp)").format(nome=sc.label))
    kind = fsmap_kind(sc)
    g = _fsmap_filled(sc)
    xs, ys, ext = _fsmap_axes_extent(sc, g)
    z = np.ma.masked_less_equal(g, 0.0)
    fig, ax = _fig((9, 4.8))
    im = ax.imshow(z, origin="lower", cmap=_fsmap_cmap(kind, FSMAP_LIGHTEN), vmin=FSMAP_RANGE[0],
                   vmax=FSMAP_RANGE[1], interpolation="nearest", extent=ext, zorder=1, rasterized=True)
    if z.count() and float(z.min()) < 1.0 < float(z.max()):
        ax.contour(xs, ys, np.where(g > 0, g, np.nan), levels=[1.0], colors="#5a0000", linewidths=0.6,
                   linestyles="--", zorder=2)
        ax.plot([], [], color="#5a0000", lw=0.6, ls="--",
                label=tr("OSR locale = 1") if kind == "OSR" else tr("Fs locale = 1"))
    _draw_geometry(ax, sc)
    if sc.slips:
        px, py = zip(*sc.slips[0].points)
        ax.plot(px, py, color="#00b7c7", lw=_lw(1.6), zorder=4,
                label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(sc.fs_min)}"))
    if sc.sup_min_srm:
        px, py = zip(*sc.sup_min_srm)
        ax.plot(px, py, color="black", lw=_lw(1.0), ls=":", zorder=4, label=tr("Superficie Fs min SRM"))
    _frame(ax, [sc])
    _fsmap_ylim(ax, g, ys, sc.fsmap_extent[3])
    ax.grid(False)
    cb = fig.colorbar(im, ax=ax, shrink=0.8, aspect=30, pad=0.01)
    cb.set_label(tr("OSR locale") if kind == "OSR" else tr("Fs locale"))
    sub = ", ".join(t for t in (sc.fsmap_method,
                                tr("quantile {q}").format(q=sc.fsmap_quantile) if sc.fsmap_quantile else "") if t)
    ax.set_title(title or (tr("Mappa del Fs locale – {nome}") if kind == "FS" else tr("Mappa OSR locale – {nome}"))
                 .format(nome=sc.label))
    if sub:
        ax.text(0.01, 0.98, sub, transform=ax.transAxes, ha="left", va="top", fontsize=7, color="#333333",
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5), zorder=7)
    _legend_out(fig, ax)
    return _save(fig, path)


# Curve iso-Fs: livelli fissi (uguali in tutti gli scenari, quindi confrontabili); si disegnano quelli compresi
# fra il minimo e il massimo della mappa. 10 = massimo della scala di SSAP (nessuna rottura), non si disegna.
FSMAP_ISO_LEVELS = (0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0)


def fs_local_contours(sc, path, title=None):
    """Mappa del Fs locale (o OSR) di SSAP da fsmap_final.tmp disegnata a curve di livello iso-Fs (livelli
    fissi FSMAP_ISO_LEVELS, con l'etichetta del valore), su uno sfondo con la palette di SSAP schiarita;
    curva Fs locale = 1 in evidenza, geometria e superfici a Fs minimo LEM e SRM. Stessi dati di fs_local_map."""
    import numpy as np
    if sc.fsmap_grid is None or not sc.fsmap_extent:
        raise ValueError(tr("lo scenario «{nome}» non ha i dati della mappa del Fs locale "
                            "(fsmap_final.tmp)").format(nome=sc.label))
    kind = fsmap_kind(sc)
    g = _fsmap_filled(sc)
    xs, ys, ext = _fsmap_axes_extent(sc, g)
    z = np.ma.masked_less_equal(g, 0.0)
    gn = np.where(g > 0, g, np.nan)
    fig, ax = _fig((9, 4.8))
    im = ax.imshow(z, origin="lower", cmap=_fsmap_cmap(kind), vmin=FSMAP_RANGE[0], vmax=FSMAP_RANGE[1],
                   interpolation="nearest", extent=ext, zorder=1, rasterized=True, alpha=0.30)
    lv = []
    if z.count():
        lo, hi = float(z.min()), float(z.max())
        lv = [v for v in FSMAP_ISO_LEVELS if lo < v < hi]
    one = tr("OSR locale = 1") if kind == "OSR" else tr("Fs locale = 1")
    others = [v for v in lv if v != 1.0]
    fmt = lambda v: f"{v:g}"   # noqa: E731  (punto decimale come negli altri grafici)
    if others:
        cs = ax.contour(xs, ys, gn, levels=others, colors="#333333", linewidths=0.7, zorder=2)
        ax.clabel(cs, fmt=fmt, fontsize=6.5, inline=True, inline_spacing=2)
        ax.plot([], [], color="#333333", lw=0.7,
                label=(tr("curve iso-OSR") if kind == "OSR" else tr("curve iso-Fs")) + " ("
                + "; ".join(fmt(v) for v in others) + ")")
    if 1.0 in lv:
        cs = ax.contour(xs, ys, gn, levels=[1.0], colors="#b00000", linewidths=1.4, zorder=3)
        ax.clabel(cs, fmt=fmt, fontsize=7, inline=True, inline_spacing=2)
        ax.plot([], [], color="#b00000", lw=1.4, label=one)
    _draw_geometry(ax, sc)
    if sc.slips:
        px, py = zip(*sc.slips[0].points)
        ax.plot(px, py, color="#00b7c7", lw=_lw(1.6), zorder=4,
                label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(sc.fs_min)}"))
    if sc.sup_min_srm:
        px, py = zip(*sc.sup_min_srm)
        ax.plot(px, py, color="black", lw=_lw(1.0), ls=":", zorder=4, label=tr("Superficie Fs min SRM"))
    _frame(ax, [sc])
    _fsmap_ylim(ax, g, ys, sc.fsmap_extent[3])
    ax.grid(False)
    cb = fig.colorbar(im, ax=ax, shrink=0.8, aspect=30, pad=0.01)
    cb.set_label(tr("OSR locale") if kind == "OSR" else tr("Fs locale"))
    for v in lv:
        cb.ax.axhline(v, color="#b00000" if v == 1.0 else "#333333", lw=1.2 if v == 1.0 else 0.6)
    sub = ", ".join(t for t in (sc.fsmap_method,
                                tr("quantile {q}").format(q=sc.fsmap_quantile) if sc.fsmap_quantile else "") if t)
    ax.set_title(title or (tr("Curve iso-Fs locale – {nome}") if kind == "FS" else tr("Curve iso-OSR locale – {nome}"))
                 .format(nome=sc.label))
    if sub:
        ax.text(0.01, 0.98, sub, transform=ax.transAxes, ha="left", va="top", fontsize=7, color="#333333",
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5), zorder=7)
    _legend_out(fig, ax)
    return _save(fig, path)


FSMAP_MIN_SAMPLES = 30    # soglia predefinita dei campioni per cella della mappa ΔFs filtrata (scelta, non da SSAP)


def fsmap_samples_why(sc, ref) -> str:
    """Motivo per cui la mappa ΔFs filtrata non si può fare ("" se i campioni per cella di entrambe le mappe
    sono disponibili). Legge fsmap.tmp alla prima chiamata (lento)."""
    import ssap_parser as P
    for s in (ref, sc):
        if P.fsmap_sample_counts(s) is None:
            return f"{s.label}: {s.fsmap_counts_why}"
    return ""


def _fsmap_sample_mask(sc, ref, min_samples):
    """Celle con almeno min_samples campioni in entrambe le mappe (None se i conteggi non sono disponibili)."""
    import ssap_parser as P
    ca, cb = P.fsmap_sample_counts(sc), P.fsmap_sample_counts(ref)
    if ca is None or cb is None:
        return None
    return (ca >= min_samples) & (cb >= min_samples)


def fsmap_delta_counts(sc, ref, min_samples=None) -> dict:
    """Conteggio delle celle usate per la mappa ΔFs (sc − ref), per dichiarare il trattamento dei dati:
    compared: celle con valore in entrambe le mappe (dopo il riempimento);
    sat_any / sat_both: celle con Fs locale > 10 (limitato a 10) in almeno una / in entrambe le mappe
        (se in entrambe la differenza vale 0 per costruzione);
    filled: celle confrontate in cui almeno uno dei due valori e' stato stimato dal programma
        (cella vuota nella mappa di SSAP, riempita con la media delle celle vicine);
    excluded: celle con valore in una sola delle due mappe;
    few (solo se min_samples): celle confrontate con meno di min_samples campioni in almeno una mappa,
        escluse dalla mappa filtrata (None se i campioni non sono disponibili)."""
    import numpy as np
    ra = np.asarray(sc.fsmap_grid, dtype=float)
    rb = np.asarray(ref.fsmap_grid, dtype=float)
    a, b = _fsmap_filled(sc), _fsmap_filled(ref)
    both = (a > 0) & (b > 0)
    sat_a, sat_b = (ra > FSMAP_RANGE[1]) & both, (rb > FSMAP_RANGE[1]) & both
    filled = both & ((ra <= 0) | (rb <= 0))
    out = {"compared": int(both.sum()), "sat_any": int((sat_a | sat_b).sum()),
           "sat_both": int((sat_a & sat_b).sum()), "filled": int(filled.sum()),
           "excluded": int(((a > 0) ^ (b > 0)).sum())}
    if min_samples:
        keep = _fsmap_sample_mask(sc, ref, min_samples)
        out["few"] = None if keep is None else int((both & ~keep).sum())
    return out


def fsmap_delta_limit(sc, ref) -> float:
    """Scala «adattata» di una mappa ΔFs: ±(98° percentile di |ΔFs|), arrotondato a un valore tondo."""
    import numpy as np
    a, b = _fsmap_filled(sc), _fsmap_filled(ref)
    both = (a > 0) & (b > 0)
    vals = np.abs((a - b)[both])
    p = float(np.percentile(vals, 98)) if vals.size else 0.0
    return _nice_step(p) if p > 0 else 0.1


def fsmap_delta_common_limit(scs, ref) -> float | None:
    """Scala «comune» a tutte le mappe ΔFs confrontabili con il riferimento: la più ampia fra le scale
    adattate, così che nessuna mappa resti saturata più che con la propria scala. None se non ce ne sono."""
    import compare as cmp
    lims = [fsmap_delta_limit(sc, ref) for sc in scs
            if sc is not ref and sc.fsmap_grid is not None and not cmp.fsmap_mismatch(ref, sc)]
    return max(lims) if lims else None


def fs_local_delta(sc, ref, path, title=None, lim=None, common=False, min_samples=None):
    """Differenza cella per cella fra le mappe del Fs locale di sc e del riferimento (stessa griglia, tipo e
    quantile: vedi compare.fsmap_mismatch). Rosso = Fs locale minore che nel riferimento.
    lim: semiampiezza della scala dei colori (None = scala adattata a questa mappa, vedi fsmap_delta_limit,
    calcolata sempre su tutte le celle, così la mappa filtrata ha gli stessi colori di quella completa);
    common: True se lim è la scala comune a tutte le mappe del confronto (lo dichiara nel grafico);
    min_samples: se indicato, solo le celle con almeno min_samples campioni (valori registrati da SSAP in
    fsmap.tmp) in entrambe le mappe; le altre restano senza colore."""
    import numpy as np
    import compare as cmp
    why = cmp.fsmap_mismatch(ref, sc)
    if why:
        raise ValueError(tr("mappe non confrontabili: {motivo}").format(motivo=why))
    a, b = _fsmap_filled(sc), _fsmap_filled(ref)
    both = (a > 0) & (b > 0)
    n_all = int(both.sum())
    if min_samples:
        keep = _fsmap_sample_mask(sc, ref, min_samples)
        if keep is None:
            raise ValueError(tr("campioni per cella non disponibili ({motivo})").format(
                motivo=fsmap_samples_why(sc, ref)))
        if lim is None:
            lim, common = fsmap_delta_limit(sc, ref), False
        both = both & keep
    d = np.where(both, a - b, np.nan)
    xs, ys, ext = _fsmap_axes_extent(sc, a)
    vals = np.abs(d[both])
    if lim is None:
        lim, common = fsmap_delta_limit(sc, ref), False
    fig, ax = _fig((9, 4.8))
    im = ax.imshow(np.ma.masked_invalid(d), origin="lower", cmap="RdBu", vmin=-lim, vmax=lim,
                   interpolation="nearest", extent=ext, zorder=1, rasterized=True)
    _draw_geometry(ax, sc)
    if ref.slips:
        px, py = zip(*ref.slips[0].points)
        ax.plot(px, py, color="#444444", lw=_lw(1.3), ls="--", zorder=4,
                label=tr("Superficie Fs min del riferimento = {fs}").format(fs=f"{_fs(ref.fs_min)}"))
    if sc.slips:
        px, py = zip(*sc.slips[0].points)
        ax.plot(px, py, color="#c00000", lw=_lw(1.6), zorder=4,
                label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(sc.fs_min)}"))
    _frame(ax, [sc, ref])
    _fsmap_ylim(ax, np.nan_to_num(d), ys, sc.fsmap_extent[3])
    ax.grid(False)
    cb = fig.colorbar(im, ax=ax, shrink=0.8, aspect=30, pad=0.01, extend="both")
    cb.set_label(tr("ΔFs locale (scenario − riferimento)") if fsmap_kind(sc) == "FS"
                 else tr("ΔOSR locale (scenario − riferimento)"))
    ax.set_title(title or tr("Differenza del Fs locale – {nome} rispetto a {rif}").format(nome=sc.label, rif=ref.label))
    if vals.size:
        scale = (tr("scala ±{l}, comune a tutte le mappe") if common
                 else tr("scala ±{l}, adattata a questa mappa")).format(l=f"{lim:g}")
        box = tr("mediana ΔFs = {m}; celle confrontate: {n}").format(
            m=f"{float(np.median(d[both])):+.2f}", n=int(both.sum()))
        if min_samples:
            box += "\n" + tr("solo celle con almeno {k} campioni in entrambe le mappe: {n} su {tot} ({p}%)").format(
                k=min_samples, n=int(both.sum()), tot=n_all, p=f"{both.sum() / n_all * 100:.0f}" if n_all else "0")
        ax.text(0.01, 0.98, box + "\n" + scale,
                transform=ax.transAxes, ha="left", va="top", fontsize=7, color="#333333",
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5), zorder=7)
    elif min_samples:
        ax.text(0.01, 0.98, tr("nessuna cella con almeno {k} campioni in entrambe le mappe").format(k=min_samples),
                transform=ax.transAxes, ha="left", va="top", fontsize=7, color="#333333",
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5), zorder=7)
    _legend_out(fig, ax)
    return _save(fig, path)


def _box_sum(a, r):
    """Somma su una finestra quadrata (2r+1)x(2r+1), con somme cumulate (senza scipy)."""
    import numpy as np
    p = np.pad(a, ((r + 1, r), (r + 1, r)))   # riga/colonna di zeri iniziale per le differenze
    c = p.cumsum(0).cumsum(1)
    k = 2 * r + 1
    return c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]


def _fill_sparse(g, radius=4):
    """La mappa SSAP e' campionata in modo sparso (celle a 0 sparse dentro la falda).
    Le celle vuote vengono riempite con la media delle celle valide vicine; le celle con un
    valore restano invariate e le zone senza dati vicini restano vuote."""
    import numpy as np
    valid = g > 0
    s = _box_sum(np.where(valid, g, 0.0), radius)
    n = _box_sum(valid.astype(float), radius)
    out = np.where(valid, g, 0.0)
    fill = (~valid) & (n >= 0.25 * (2 * radius + 1) ** 2)
    out[fill] = s[fill] / n[fill]
    return out


def _nice_step(v):
    import math
    if v <= 0:
        return 1.0
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if v <= m * e:
            return m * e
    return 10 * e


def water_compare(scs, path):
    """Superfici piezometriche dei diversi scenari sovrapposte alla geometria."""
    fig, ax = _fig((9, 4.6))
    _draw_geometry(ax, scs[0], water=False)
    seen = []
    for i, sc in enumerate(scs):
        if not sc.water_table:
            continue
        xs, ys = zip(*sc.water_table)
        dup = sc.water_table in seen
        seen.append(sc.water_table)
        ax.plot(xs, ys, color=scen_color(i), lw=_lw(1.6), ls=":" if dup else "--", zorder=3,
                label=f"{sc.label}" + (tr(" (uguale a una precedente)") if dup else ""))
    _frame(ax, scs)
    ax.set_title(tr("Superfici piezometriche a confronto"))
    _legend_out(fig, ax)
    return _save(fig, path)


def pore_pressure(scs, path):
    """Pressione dei pori U alla base dei conci lungo la superficie critica di ciascuno scenario."""
    fig, ax = _fig((9, 3.6))
    for i, sc in enumerate(scs):
        c = sc.conci
        if c is None or c.empty or not (c["U"] > 0).any():
            continue
        ax.plot(c["X"], c["U"], color=scen_color(i), lw=_lw(1.5), label=sc.label)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("U (kPa)")
    ax.set_ylim(bottom=0)
    ax.set_title(tr("Pressione dei pori alla base dei conci lungo la superficie critica"))
    _legend_out(fig, ax)
    return _save(fig, path)


# ------------------------------------------------------------------ palificate
PILE_COLOR = "#1f3fbf"
ENV_COLOR = "#d00000"


def _log_axis(ax):
    """Scala log con etichette numeriche normali (0.1, 1, 10, 60...) invece di 6x10^1."""
    from matplotlib import ticker
    ax.set_yscale("log")
    fmt = ticker.FuncFormatter(lambda v, _: f"{v:g}")
    ax.yaxis.set_major_formatter(fmt)
    ax.yaxis.set_minor_formatter(ticker.NullFormatter())


def _log_ticks(ax):
    """Con poche decadi aggiunge le etichette intermedie 2 e 5 (es. 2, 5, 10, 20)."""
    import math
    from matplotlib import ticker
    lo, hi = ax.get_ylim()
    if lo > 0 and hi > lo and math.log10(hi / lo) <= 2.5:
        ax.yaxis.set_major_locator(ticker.LogLocator(base=10, subs=(1.0, 2.0, 5.0)))


def _pile_meta(key):
    from ssap_parser import PILE_QUANTITIES
    return PILE_QUANTITIES[key]


def _pile_ylim(ax, key, vals, env, log):
    """Fs: le superfici senza effetto del palo arrivano a valori molto alti (es. 50):
    si limita l'asse in modo da leggere bene l'inviluppo inferiore, che è quello di interesse."""
    if key == "Fs" and env is not None and len(env):
        top = max(float(env.max()) * 1.8, float(env.min()) + 1.0)
        ax.set_ylim(max(0.0, float(env.min()) * 0.85), top)
    elif log:
        pos = [v for v in list(vals) + (list(env) if env is not None else []) if v > 0]
        if pos:
            ax.set_ylim(min(pos) * 0.8, max(pos) * 1.3)


def _pile_axis(ax, sc, key, show_points, log, pile_no=None):
    col, _f, ylab, title, is_log = _pile_meta(key)
    log = log and is_log
    pts = sc.pile_points
    if pts is not None and pile_no is not None:
        pts = pts[pts["palo"] == pile_no]
    vals = []
    if show_points and pts is not None and len(pts):
        vals = pts[col].values
        ax.scatter(pts["H"], pts[col], s=2.5, color=PILE_COLOR, alpha=0.35, linewidths=0,
                   rasterized=True, zorder=2, label=tr("Superfici generate ({n})").format(n=len(pts)))
    env = None
    if sc.pile_envelope is not None and key in sc.pile_envelope:
        e = sc.pile_envelope[["H", key]].dropna()
        env = e[key]
        ax.plot(e["H"], e[key], color=ENV_COLOR, lw=_lw(1.8), zorder=3,
                label=tr("Inviluppo superiore (quantile 0.999)") if key != "Fs" else tr("Inviluppo inferiore"))
    if log:
        _log_axis(ax)
    _pile_ylim(ax, key, vals, env, log)
    if log:
        _log_ticks(ax)
    ax.set_title(tr(title), fontsize=9)
    ax.set_xlabel(tr("H, profondità dalla testa del palo (m)"))
    ax.set_ylabel(tr(ylab))
    ax.set_xlim(left=0)


def pile_envelopes(sc, path, keys, show_points=True, log=True, pile_no=None, title=None):
    """Grafici SSAP delle palificate (nuvola di punti + inviluppo) in griglia a 2 colonne."""
    keys = [k for k in keys if (sc.pile_envelope is not None and k in sc.pile_envelope)
            or sc.pile_points is not None]
    if not keys:
        return None
    ncols = 1 if len(keys) == 1 else 2
    nrows = (len(keys) + ncols - 1) // ncols
    fig, axs = _fig((9, 3.3 * nrows + 0.4), nrows, ncols, squeeze=False)
    for k, ax in zip(keys, axs.flat):
        _pile_axis(ax, sc, k, show_points, log, pile_no)
    for ax in list(axs.flat)[len(keys):]:
        ax.set_visible(False)
    if title:
        fig.suptitle(title, fontsize=10, fontweight="bold")
    from matplotlib.lines import Line2D
    handles = []
    if show_points and sc.pile_points is not None:
        n = len(sc.pile_points) if pile_no is None else int((sc.pile_points["palo"] == pile_no).sum())
        handles.append(Line2D([], [], ls="", marker="o", ms=4, color=PILE_COLOR, alpha=0.6,
                              label=tr("Intersezioni superfici generate – palificata ({n} punti)").format(n=n)))
    if sc.pile_envelope is not None:
        handles.append(Line2D([], [], color=ENV_COLOR, lw=_lw(1.8),
                              label=tr("Inviluppo SSAP (superiore; inferiore per Fs)")))
    _legend_out(fig, handles=handles)
    return _save(fig, path)


def pile_envelopes_compare(scs, path, keys, log=True):
    """Inviluppi delle palificate di più scenari sovrapposti, una grandezza per riquadro."""
    pairs = [(i, sc) for i, sc in enumerate(scs) if sc.pile_envelope is not None]
    keys = [k for k in keys if any(k in sc.pile_envelope for _, sc in pairs)]
    if not pairs or not keys:
        return None
    ncols = 1 if len(keys) == 1 else 2
    nrows = (len(keys) + ncols - 1) // ncols
    fig, axs = _fig((9, 3.3 * nrows + 0.4), nrows, ncols, squeeze=False)
    for k, ax in zip(keys, axs.flat):
        _col, _f, ylab, title, is_log = _pile_meta(k)
        for i, sc in pairs:
            if k in sc.pile_envelope:
                e = sc.pile_envelope[["H", k]].dropna()
                ax.plot(e["H"], e[k], color=scen_color(i), lw=_lw(1.6), label=sc.label)
        if log and is_log:
            _log_axis(ax)
        ax.set_title(tr(title) + (tr(" – inviluppo inferiore") if k == "Fs" else tr(" – inviluppo superiore")), fontsize=9)
        ax.set_xlabel("H (m)")
        ax.set_ylabel(tr(ylab))
        ax.set_xlim(left=0)
        if log and is_log:
            _log_ticks(ax)
    for ax in list(axs.flat)[len(keys):]:
        ax.set_visible(False)
    first = next(ax for ax in axs.flat if ax.get_visible())
    _legend_out(fig, first)
    return _save(fig, path)


def _draw_piles(ax, sc):
    first = True
    for p in sc.piles:
        ax.plot([p["x"], p["x"]], [p["y"], p["y"] - p["L"]], color="#333333", lw=_lw(3.0),
                solid_capstyle="butt", zorder=5, label=tr("Palificata") if first else None)
        ax.annotate(f"P{p['n']}", (p["x"], p["y"]), xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom", fontsize=7, zorder=6)
        first = False


# ------------------------------------------------------------------ modello e sintesi fra scenari
SOIL_FILL = "#efe8dc"
OK_COLOR = "#2e933c"
KO_COLOR = "#c00000"


# Colori tenui "da terre" per la stratigrafia, per tipo di materiale (piu' tonalita' per tipo)
STRATA_PALETTE = {
    "granular": ["#e8d8b4", "#d8c191", "#efe3c8", "#cfb385", "#e2cc9f"],   # sabbie, ghiaie: ocra/sabbia
    "cohesive": ["#cfcaa6", "#bdb98f", "#dcd8bd", "#c4bc96", "#b3ae8a"],   # argille, limi: grigio-oliva
    "rock":     ["#c9c3b8", "#aea69a", "#d6d0c6", "#b8ae9f", "#9f978c"],   # ammassi rocciosi: grigi caldi
    "rigid":    ["#dedede", "#cfcfcf", "#e6e6e6"],                         # muri, strutture: cemento
    "other":    ["#e3d9cb", "#d6cab8", "#ebe3d6"],
}
STRATA_HATCH = {"rigid": "////"}
STRATA_NAMES = {"granular": "terreno", "cohesive": "terreno coesivo", "rock": "ammasso roccioso",
                "rigid": "elemento rigido", "other": "materiale"}


def stratum_kind(sc, n):
    """Tipo di materiale dello strato n, dai parametri del report SSAP."""
    if sc.strata is None or n not in sc.strata.index:
        return "other"
    r = sc.strata.loc[n]
    gsi, cu, phi, c = (float(r.get(k) or 0) for k in ("gsi", "cu", "phi", "c"))
    if gsi > 0:
        return "rock"
    if cu >= 500:
        return "rigid"
    if cu > 0:
        return "cohesive"
    if phi > 0 or c > 0:
        return "granular"
    return "other"


def _strata_surfaces(sc):
    """{numero strato: (punti, lente?)}. La superficie n e' il tetto dello strato n; lente = poligono chiuso."""
    import re
    out = {}
    for name, pts in sc.surfaces.items():
        m = re.match(r"SUP\s+(\d+)", name)
        if not m or len(pts) < 2:
            continue
        out[int(m.group(1))] = (pts, len(pts) >= 4 and pts[0] == pts[-1])
    return out


def strata_colors(sc):
    """{numero strato: (tipo, colore)}: tonalita' diverse per strati dello stesso tipo."""
    used, out = {}, {}
    for n in sorted(_strata_surfaces(sc)):
        k = stratum_kind(sc, n)
        pal = STRATA_PALETTE[k]
        out[n] = (k, pal[used.get(k, 0) % len(pal)])
        used[k] = used.get(k, 0) + 1
    return out


def _model_bottom(sc):
    ys = [p[1] for pts in sc.surfaces.values() for p in pts]
    return min(ys) - 0.04 * (max(ys) - min(ys) or 1)


def strata_regions(sc):
    """Regioni da colorare, nell'ordine di disegno (convenzioni SSAP, manuale par. 3.3.5-3.3.7).

    Strati normali dall'alto verso il basso: lo strato n occupa la zona sotto il suo tetto (superficie n)
    e sotto la topografia; dove lo strato affiora (fuori dall'estensione del tetto) il tetto e' la
    topografia. Gli strati piu' profondi coprono quelli sopra; le lenti (poligoni chiusi) per ultime.
    Ritorna [(n, 'band', x, y_tetto, y_fondo) | (n, 'lens', xs, ys)].
    """
    import numpy as np
    surf = _strata_surfaces(sc)
    topo = _topo(sc)
    if not topo or 1 not in surf:
        return []
    tx = np.array([p[0] for p in topo])
    ty = np.array([p[1] for p in topo])
    vx = [p[0] for pts, _l in surf.values() for p in pts if tx.min() <= p[0] <= tx.max()]
    x = np.unique(np.concatenate([np.array(vx), np.linspace(tx.min(), tx.max(), 2500)]))
    yt = np.interp(x, tx, ty)
    y0 = _model_bottom(sc)
    out = [(1, "band", x, yt, y0)]
    for n in sorted(k for k, (_p, lens) in surf.items() if k > 1 and not lens):
        pts = sorted(surf[n][0])
        sx = np.array([p[0] for p in pts])
        sy = np.array([p[1] for p in pts])
        top = np.where((x >= sx.min()) & (x <= sx.max()), np.interp(x, sx, sy), yt)
        out.append((n, "band", x, np.minimum(top, yt), y0))
    for n in sorted(k for k, (_p, lens) in surf.items() if lens):
        xs, ys = zip(*surf[n][0])
        out.append((n, "lens", np.array(xs), np.array(ys)))
    return out


def _strata_label_points(regions, nx=360, ny=180):
    """Per ogni strato, il punto piu' interno della sua zona (dove scrivere il numero)."""
    import numpy as np
    from matplotlib.path import Path
    if not regions:
        return {}
    gx = np.linspace(regions[0][2].min(), regions[0][2].max(), nx)
    gy = np.linspace(regions[0][4], regions[0][3].max(), ny)
    X, Y = np.meshgrid(gx, gy)
    ids = np.zeros(X.shape, dtype=int)
    for reg in regions:
        if reg[1] == "band":
            t = np.interp(gx, reg[2], reg[3])
            ids[(Y < t[None, :]) & (Y > reg[4])] = reg[0]
        else:
            inside = Path(np.column_stack([reg[2], reg[3]])).contains_points(
                np.column_stack([X.ravel(), Y.ravel()])).reshape(X.shape)
            ids[inside] = reg[0]
    out = {}
    for n in sorted({r[0] for r in regions}):
        cur = ids == n
        if cur.sum() < 3:
            continue
        last = cur
        while cur.any():   # erosione successiva: resta la parte piu' lontana dai bordi
            last = cur
            sh = cur.copy()
            sh[1:, :] &= cur[:-1, :]
            sh[:-1, :] &= cur[1:, :]
            sh[:, 1:] &= cur[:, :-1]
            sh[:, :-1] &= cur[:, 1:]
            sh[0, :] = sh[-1, :] = False   # il bordo del disegno conta come bordo della zona
            sh[:, 0] = sh[:, -1] = False
            cur = sh
        cells = np.argwhere(last)
        iy, ix = cells[len(cells) // 2]
        out[n] = (gx[ix], gy[iy])
    return out


def stratum_legend_text(sc, n, kind):
    """Descrizione breve dello strato per la legenda (valori caratteristici)."""
    import compare as cmp
    lens = _strata_surfaces(sc).get(n, (None, False))[1]
    head = tr("Strato {n}").format(n=n) + (" " + tr("(lente)") if lens else "") + " – " + tr(STRATA_NAMES[kind])

    def v(c):
        return cmp.characteristic_value(sc, n, c) or 0
    if kind == "rock":
        par = f"GSI {v('gsi'):.0f}, σci {v('sigci'):.0f} MPa, mi {v('mi'):.0f}"
    elif kind in ("cohesive", "rigid"):
        par = f"Cu {v('cu'):.0f} kPa"
    elif kind == "granular":
        par = f"φ' {v('phi'):.0f}°, c' {v('c'):.0f} kPa"
    else:
        par = ""
    gam = v("gamma")
    par = ", ".join(t for t in (par, f"γ {gam:.0f} kN/m³" if gam else "") if t)
    return head + (f" ({par})" if par else "")


def _draw_strata(ax, sc):
    """Campitura degli strati con colori tenui e numero dello strato; ritorna le voci di legenda."""
    from matplotlib.patches import Patch
    regions = strata_regions(sc)
    if not regions:
        return []
    cols = strata_colors(sc)
    for reg in regions:
        kind, col = cols.get(reg[0], ("other", STRATA_PALETTE["other"][0]))
        hatch = STRATA_HATCH.get(kind)
        if reg[1] == "band":
            ax.fill_between(reg[2], reg[3], reg[4], where=reg[3] > reg[4] + 1e-9, color=col, lw=0,
                            zorder=1, interpolate=True)
        else:
            ax.fill(reg[2], reg[3], facecolor=col, edgecolor="#8a8a8a" if hatch else col, lw=0,
                    hatch=hatch, zorder=1.2)
    for n, (x, y) in _strata_label_points(regions).items():
        ax.annotate(str(n), (x, y), ha="center", va="center", fontsize=6.5, fontweight="bold",
                    color="#3a3a3a", zorder=6,
                    bbox=dict(boxstyle="circle,pad=0.22", fc="white", ec="#7a7a7a", lw=_lw(0.9), alpha=0.9))
    return [Patch(facecolor=cols[n][1], edgecolor="#7a7a7a", lw=_lw(0.8), hatch=STRATA_HATCH.get(cols[n][0]),
                  label=stratum_legend_text(sc, n, cols[n][0])) for n in sorted(cols)]


def model_section(sc, path, title=None, loads=True):
    """Modello del pendio: stratigrafia a colori, falda e interventi, senza superfici di scivolamento."""
    fig, ax = _fig((9, 5.0))
    strata_handles = _draw_strata(ax, sc)
    if not strata_handles and _topo(sc):
        xs, ys = zip(*_topo(sc))
        ax.fill_between(xs, ys, _model_bottom(sc), color=SOIL_FILL, lw=0, zorder=1)
    _draw_geometry(ax, sc, label=False)
    _draw_piles(ax, sc)
    _draw_anchors(ax, sc, labels=len(sc.anchors) <= 12)
    _draw_meshes(ax, sc, labels=len(sc.meshes) <= 12)
    _draw_grids(ax, sc, labels=False)
    ytop = _draw_loads(ax, sc) if loads else None
    if sc.water_table:   # voce di legenda della falda (la linea e' gia' disegnata)
        ax.plot([], [], color=WATER_COLOR, lw=_lw(1.1), ls="--", label=tr("Falda"))
    _frame(ax, [sc])
    _fit_loads(ax, ytop)
    ax.grid(False)
    ax.set_title(title or tr("Modello del pendio – {s}").format(s=sc.label))
    other, _labels_ = ax.get_legend_handles_labels()
    _legend_out(fig, handles=strata_handles + other, ncol=2)
    return _save(fig, path)


def _labels(scs):
    return [f"S{i + 1}" for i in range(len(scs))]


def change_matrix_chart(scs, ref, matrix, path):
    """Matrice scenari x categorie di input modificate rispetto al riferimento, con Fs a destra."""
    import numpy as np
    cats = list(matrix)
    n = len(scs)
    fig, ax = _fig((max(6.5, 1.0 * len(cats) + 3.2), 0.42 * n + 1.9))
    ax.grid(False)
    for j in range(len(cats) + 1):
        ax.axvline(j - 0.5, color="#d0d7e1", lw=_lw(1.0), zorder=0)
    for i in range(n + 1):
        ax.axhline(i - 0.5, color="#d0d7e1", lw=_lw(1.0), zorder=0)
    for j, c in enumerate(cats):
        for i, on in enumerate(matrix[c]):
            if on:
                ax.scatter(j, i, s=70, marker="s", color=scen_color(i), zorder=3, linewidths=0)
    for i, sc in enumerate(scs):
        txt = "rif." if sc is ref else ("–" if sc.fs_min is None else f"{_fs(sc.fs_min)}")
        ax.text(len(cats) - 0.5 + 0.25, i, tr(txt) if sc is ref else txt, va="center", ha="left", fontsize=8,
                fontweight="bold" if sc is ref else "normal")
    ax.text(len(cats) - 0.5 + 0.25, -0.85, "Fs", va="center", ha="left", fontsize=8, fontweight="bold")
    ax.set_xlim(-0.5, len(cats) + 0.6)
    ax.set_ylim(n - 0.5, -1.1)
    ax.set_xticks(np.arange(len(cats)))
    ax.set_xticklabels([_wrap(tr(c), 14) for c in cats], fontsize=7.5)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(n))
    ax.set_yticklabels([f"S{i + 1} – {sc.label}" for i, sc in enumerate(scs)], fontsize=8)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title(tr("Dati di input modificati rispetto allo scenario di riferimento"), pad=34)
    return _save(fig, path)


def fs_delta(scs, ref, path):
    """Variazione percentuale di Fs (LEM e SRM) rispetto allo scenario di riferimento."""
    import numpy as np
    n = len(scs)
    fig, ax = _fig((9, 0.38 * n + 1.6))
    y = np.arange(n)
    has_srm = bool(ref.fs_srm) and any(sc.fs_srm for sc in scs)
    h = 0.36 if has_srm else 0.6
    lem = [((sc.fs_min - ref.fs_min) / ref.fs_min * 100) if sc.fs_min and ref.fs_min else 0 for sc in scs]
    cols = [OK_COLOR if v >= 0 else KO_COLOR for v in lem]
    ax.barh(y - (h / 2 if has_srm else 0), lem, h, color=cols, label="LEM")
    if has_srm:
        srm = [((sc.fs_srm - ref.fs_srm) / ref.fs_srm * 100) if sc.fs_srm else 0 for sc in scs]
        ax.barh(y + h / 2, srm, h, color=[OK_COLOR if v >= 0 else KO_COLOR for v in srm], alpha=0.4,
                hatch="//", edgecolor="white", label="SRM")
    span = max([abs(v) for v in lem] + [1])
    for yi, v, sc in zip(y, lem, scs):
        if sc is ref:
            ax.text(span * 0.02, yi, tr("riferimento"), va="center", ha="left", fontsize=7.5, color="#555555")
        else:
            ax.text(v + (span * 0.02 if v >= 0 else -span * 0.02), yi - (h / 2 if has_srm else 0),
                    f"{v:+.1f}%", va="center", ha="left" if v >= 0 else "right", fontsize=7.5)
    ax.axvline(0, color="#333333", lw=_lw(1.2))
    ax.set_xlim(-span * 1.25, span * 1.25)
    ax.set_yticks(y)
    ax.set_yticklabels([f"S{i + 1} – {_short(sc.label)}" for i, sc in enumerate(scs)], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel(tr("Variazione di Fs rispetto al riferimento (%)"))
    ax.set_title(tr("Variazione del fattore di sicurezza rispetto a «{s}»").format(s=ref.label))
    ax.grid(axis="y", visible=False)
    if has_srm:
        from matplotlib.patches import Patch
        _legend_out(fig, handles=[Patch(facecolor="#777777", label=tr("Fs LEM")),
                                  Patch(facecolor="#777777", alpha=0.4, hatch="//", edgecolor="white",
                                        label=tr("Fs SRM"))])
    return _save(fig, path)


def _short(s, n=34):
    return s if len(s) <= n else s[: n - 1] + "…"


def forces_balance(scs, path, fs_design=None):
    """Forze resistenti (FTR) e agenti (FTA) sulla superficie critica e bilancio rispetto al Fs di riferimento dell'analisi deficit."""
    import numpy as np
    data = [(i, sc, sc.critical_balance()) for i, sc in enumerate(scs)]
    data = [d for d in data if d[2]]
    if not data:
        raise ValueError(tr("nessuno scenario contiene l'analisi deficit/surplus di resistenza"))
    n = len(data)
    fig, axs = _fig((max(7, 1.2 * n + 4), 6.2), 2, 1, sharex=True, height_ratios=[1.4, 1])
    x = np.arange(n)
    w = 0.38
    ftr = [d[2][0] for d in data]
    fta = [d[2][1] for d in data]
    bal = [d[2][2] for d in data]
    axs[0].bar(x - w / 2, ftr, w, color=OK_COLOR, alpha=0.85, label=tr("FTR – forza resistente"))
    axs[0].bar(x + w / 2, fta, w, color=KO_COLOR, alpha=0.85, label=tr("FTA – forza agente"))
    if max(ftr + fta) / max(1e-9, min(v for v in ftr + fta if v > 0)) > 30:
        _log_axis(axs[0])
    axs[0].set_ylabel(tr("Forza (kN/m)"))
    axs[0].set_title(tr("Forze totali lungo la superficie a Fs minimo"))
    axs[0].grid(axis="x", visible=False)
    axs[0].legend(loc="upper right", fontsize=7.5)
    axs[1].bar(x, bal, 0.55, color=[OK_COLOR if v >= 0 else KO_COLOR for v in bal])
    for xi, v in zip(x, bal):
        axs[1].annotate(f"{v:+.1f}", (xi, v), ha="center", va="bottom" if v >= 0 else "top", fontsize=7.5,
                        xytext=(0, 2 if v >= 0 else -2), textcoords="offset points")
    axs[1].axhline(0, color="#333333", lw=_lw(1.2))
    lo, hi = min(bal + [0]), max(bal + [0])
    pad = (hi - lo or 1) * 0.18
    axs[1].set_ylim(lo - pad, hi + pad)
    axs[1].set_ylabel(tr("Bilancio (kN/m)"))
    t = tr("Surplus (+) / deficit (−) di resistenza")
    if fs_design:
        t += " " + tr("rispetto a Fs rif. = {fs}").format(fs=f"{fs_design:.2f}")
    axs[1].set_title(t)
    axs[1].grid(axis="x", visible=False)
    axs[1].set_xticks(x)
    axs[1].set_xticklabels([f"S{d[0] + 1}\n" + _wrap(d[1].label) for d in data], fontsize=7.5)
    return _save(fig, path)


SLIDE_QUANTITIES = [("weight", "Peso della massa instabile", "W (kN/m)"),
                    ("area", "Area della massa instabile", "A (m²)"),
                    ("length", "Lunghezza della superficie", "L (m)"),
                    ("depth", "Profondità massima", "D (m)")]


def slide_size(scs, path):
    """Dimensioni della massa instabile delimitata dalla superficie a Fs minimo, per scenario."""
    import numpy as np
    mets = [sc.slide_metrics() for sc in scs]
    if not any(m["length"] for m in mets):
        raise ValueError(tr("nessuna superficie di scivolamento disponibile"))
    n = len(scs)
    fig, axs = _fig((9, 5.6), 2, 2)
    x = np.arange(n)
    for ax, (key, title, unit) in zip(axs.flat, SLIDE_QUANTITIES):
        vals = [m[key] or 0 for m in mets]
        bars = ax.bar(x, vals, 0.62, color=[scen_color(i) for i in range(n)])
        for r, v in zip(bars, vals):
            ax.annotate(f"{v:.0f}" if v >= 100 else f"{v:.1f}" if v >= 10 else f"{v:.2f}",
                        (r.get_x() + r.get_width() / 2, v), ha="center", va="bottom", fontsize=7,
                        xytext=(0, 1.5), textcoords="offset points")
        if max(vals) / max(1e-9, min(v for v in vals if v > 0) if any(vals) else 1) > 30:
            _log_axis(ax)
        else:
            ax.set_ylim(0, max(vals + [1e-9]) * 1.18)
        ax.set_title(tr(title), fontsize=9)
        ax.set_ylabel(tr(unit))
        ax.set_xticks(x)
        ax.set_xticklabels(_labels(scs), fontsize=8)
        ax.grid(axis="x", visible=False)
    from matplotlib.patches import Patch
    _legend_out(fig, handles=[Patch(color=scen_color(i), label=f"S{i + 1} – {_short(sc.label, 28)}")
                              for i, sc in enumerate(scs)], ncol=min(4, n))
    return _save(fig, path)


def pdf_to_png(pdf_path, png_path, dpi=150):
    import fitz

    with fitz.open(pdf_path) as doc:
        pix = doc[0].get_pixmap(dpi=dpi)
        os.makedirs(os.path.dirname(png_path), exist_ok=True)
        pix.save(png_path)
    _trim_white(png_path)
    return png_path


def _trim_white(png_path, pad=12):
    """Elimina i margini bianchi attorno all'immagine."""
    from PIL import Image, ImageChops

    im = Image.open(png_path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).point(lambda v: 255 if v > 12 else 0).getbbox()
    if bbox:
        l, t, r, b = bbox
        im = im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))
        im.save(png_path)


def _wrap(s, width=16):
    words, lines, cur = s.replace("_", " ").replace("-", " ").split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return "\n".join(lines)


# ------------------------------------------------------------------ forze interconcio (B2)
def interslice_forces(sc, path):
    """Diagrammi delle forze interconcio sulla superficie a Fs minimo (tabella "DIAGRAMMA DELLE FORZE"
    del report SSAP): sezione con linea di spinta, E(x) e T(x), ρ(x) con la soglia 1 (Manuale SSAP
    par. 2.10.2 e 7.2.2)."""
    import numpy as np

    f = sc.forces
    if f is None or f.empty:
        raise ValueError(tr("lo scenario «{s}» non ha la tabella delle forze interconcio").format(s=sc.label))
    x = f["X"].to_numpy()
    fig, axs = _fig((9, 7.4), 3, 1, sharex=True, gridspec_kw={"height_ratios": [1.5, 1, 0.9]})
    # a) sezione: topografia, superficie critica, linea di spinta
    ax = axs[0]
    topo = _topo(sc)
    if topo:
        tx, ty = zip(*topo)
        ax.plot(tx, ty, color="black", lw=_lw(1.4), label=tr("Topografia"))
    base = (f["yt"] - f["ht"]).to_numpy()
    top = np.array([(_topo_y(sc, xi) if _topo_y(sc, xi) is not None else b) for xi, b in zip(x, base)])
    ax.fill_between(x, base, top, color="#d9c7a3", alpha=0.45, lw=0, label=tr("Massa scivolante"))
    ax.plot(x, base, color="#c00000", lw=_lw(2.0), label=tr("Superficie a Fs minimo"))
    ax.plot(x, f["yt"], color="#1f5fa8", lw=_lw(1.5), ls="--", label=tr("Linea di spinta (thrust line)"))
    pad = (x.max() - x.min()) * 0.04
    ax.set_xlim(x.min() - pad, x.max() + pad)
    lo, hi = min(base.min(), top.min()), max(base.max(), top.max())
    ax.set_ylim(lo - (hi - lo) * 0.08, hi + (hi - lo) * 0.12)
    ax.set_ylabel("Y (m)")
    ax.set_title(tr("{s} – superficie a Fs minimo e linea di spinta").format(s=sc.label))
    ax.legend(loc="best", fontsize=7, frameon=False)
    # b) E(x) e T(x)
    ax = axs[1]
    ax.plot(x, f["E"], color="#1f5fa8", lw=_lw(1.6), label=tr("E(x) normale"))
    ax.plot(x, f["T"], color="#e08a00", lw=_lw(1.6), label=tr("T(x) tangenziale"))
    ax.fill_between(x, f["E"], 0, where=f["E"] < 0, color="#c00000", alpha=0.25, lw=0,
                    label=tr("E(x) < 0 (trazione)") if (f["E"] < 0).any() else None)
    ax.axhline(0, color="#333333", lw=_lw(0.9))
    ax.set_ylabel(tr("Forza (kN/m)"))
    ax.set_title(tr("Forze interconcio"))
    ax.legend(loc="best", fontsize=7, frameon=False)
    # c) rho(x)
    ax = axs[2]
    rho = f["rho"].to_numpy()
    ax.plot(x, rho, color="#2e933c", lw=_lw(1.6), label="ρ(x)")
    ax.fill_between(x, rho, 1, where=rho > 1, color="#c00000", alpha=0.3, lw=0,
                    label=tr("ρ(x) > 1") if (rho > 1).any() else None)
    ax.axhline(1, color="#c00000", ls="--", lw=_lw(1.1), label=tr("Soglia ρ = 1"))
    ax.set_ylim(0, max(1.15, rho.max() * 1.08))
    ax.set_ylabel("ρ (-)")
    ax.set_xlabel("X (m)")
    ax.set_title(tr("Coefficiente ρ(x) = Fs / Fsv(x) delle verticali interconcio"))
    ax.legend(loc="best", fontsize=7, frameon=False)
    return _save(fig, path)


# ------------------------------------------------------------------ tutte le superfici generate (B1)
def fs_distribution(scs, path, fs_design=None):
    """Distribuzione cumulata dei Fs di tutte le superfici generate da SSAP (fregs.tmp), scala log."""
    import numpy as np

    data = [(i, sc) for i, sc in enumerate(scs) if sc.surf_fs is not None and len(sc.surf_fs)]
    if not data:
        raise ValueError(tr("nessuno scenario selezionato ha il file fregs.tmp"))
    fig, ax = _fig((9, 4.4))
    lo, hi = [], []
    for i, sc in data:
        v = np.sort(sc.surf_fs)
        y = np.arange(1, len(v) + 1) / len(v) * 100
        ax.step(v, y, where="post", color=scen_color(i), lw=_lw(1.6),
                label=f"S{i + 1} – {sc.label} (n = {len(v)})")
        lo.append(v[0])
        hi.append(np.percentile(v, 99))
    if fs_design:
        ax.axvline(fs_design, color="#c00000", ls="--", lw=_lw(1.2),
                   label=tr("Fs rif. deficit = {fs}").format(fs=f"{fs_design:.2f}"))
    ax.set_xscale("log")
    ax.set_xlim(min(lo) * 0.9, min(max(hi), 50))
    ax.set_ylim(0, 100)
    ax.set_xlabel(tr("Fs della superficie (scala logaritmica)"))
    ax.set_ylabel(tr("% di superfici con Fs ≤ x"))
    ax.set_title(tr("Distribuzione dei Fs delle superfici in fregs.tmp"))
    from matplotlib.ticker import FuncFormatter
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.xaxis.set_minor_formatter(FuncFormatter(lambda v, _: f"{v:g}" if v in (0.5, 2, 3, 5, 20, 30) else ""))
    _legend_out(fig, ax)
    return _save(fig, path)


def surfaces_below(sc, path):
    """Sezione con le superfici generate da SSAP che hanno Fs inferiore al Fs di riferimento."""
    from matplotlib.collections import LineCollection

    if not sc.surf_below:
        raise ValueError(tr("lo scenario «{s}» non ha superfici con Fs inferiore al Fs di riferimento "
                            "(o manca fregs.tmp)").format(s=sc.label))
    fig, ax = _fig((9, 4.8))
    _draw_geometry(ax, sc)
    fss = [r[0] for r in sc.surf_below]
    norm = colors.Normalize(vmin=min(fss), vmax=sc.fs_design or max(fss))
    cmap = matplotlib.colormaps["autumn"]
    lc = LineCollection([r[1] for r in reversed(sc.surf_below)], cmap=cmap, norm=norm,
                        linewidths=_lw(0.6), alpha=0.55, zorder=3)
    lc.set_array([r[0] for r in reversed(sc.surf_below)])
    ax.add_collection(lc)
    if sc.slips:
        xs, ys = zip(*sc.slips[0].points)
        ax.plot(xs, ys, color="#7a0000", lw=_lw(2.2), zorder=4,
                label=tr("Superficie Fs min = {fs}").format(fs=f"{_fs(sc.slips[0].fs)}"))
    cb = fig.colorbar(lc, ax=ax, shrink=0.8, aspect=30, pad=0.01)
    cb.set_label("Fs")
    _frame(ax, [sc])
    t = tr("{s} – {n} superfici con Fs < Fs rif. = {fs}").format(
        s=sc.label, n=sc.surf_below_total, fs=f"{sc.fs_design:.2f}")
    if sc.surf_below_total > len(sc.surf_below):
        t += "\n" + tr("(disegnate le {k} con Fs più basso)").format(k=len(sc.surf_below))
    ax.set_title(t)
    _legend_out(fig, ax)
    return _save(fig, path)
