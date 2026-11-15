"""Lingua dell'interfaccia e del report (italiano / inglese / spagnolo).

Uso:  from i18n import tr, tv
      tr("Testo italiano")                       -> testo nella lingua corrente
      tr("Scenario {n} di {tot}").format(n=1, tot=3)
      tv("NON ATTIVATO")                         -> valore letto dal report SSAP, tradotto se noto

Le chiavi sono le frasi italiane: se manca la traduzione si usa l'italiano.
La lingua dell'interfaccia e' globale; quella del report si imposta per il solo thread
che genera il documento con  `with language("en"): ...`, cosi' le due lingue possono differire.

Ogni lingua ha tre moduli di dizionari: <codice>_common.py, <codice>_report.py, <codice>_gui.py
(es. en_gui.py, es_gui.py), con il dizionario <CODICE> (frasi) e <CODICE>_VALUES (valori SSAP).
Per aggiungere una lingua: crearne i tre moduli e aggiungerla a LANGS.
"""
from __future__ import annotations

import threading
from contextlib import contextmanager

LANGS = {"it": "Italiano", "en": "English", "es": "Español"}

_gui_lang = "it"
_local = threading.local()
_TABLES: dict[str, tuple[dict, dict, dict]] = {}    # codice -> (gui, report, valori)


def set_gui_language(code: str):
    global _gui_lang
    _gui_lang = code if code in LANGS else "it"


def gui_language() -> str:
    return _gui_lang


def current() -> str:
    """Lingua attiva nel thread corrente (report) o, altrimenti, quella dell'interfaccia."""
    return getattr(_local, "lang", None) or _gui_lang


@contextmanager
def language(code: str):
    """Usa la lingua `code` nel thread corrente per la durata del blocco."""
    old = getattr(_local, "lang", None)
    _local.lang = code if code in LANGS else "it"
    try:
        yield
    finally:
        _local.lang = old


def _load(code: str) -> tuple[dict, dict, dict]:
    tables = _TABLES.get(code)
    if tables is not None:
        return tables
    import importlib
    var = code.upper()
    mods = {}
    for part in ("common", "report", "gui"):
        try:
            mods[part] = importlib.import_module(f"{code}_{part}")
        except ImportError:
            mods[part] = None

    def merged(order):
        d = {}
        for part in order:
            if mods[part] is not None:
                d.update(getattr(mods[part], var, {}))
        return d

    values = {}
    for m in mods.values():
        if m is not None:
            values.update(getattr(m, f"{var}_VALUES", {}))
    # la stessa frase italiana puo' avere una resa diversa nell'interfaccia e nel report
    tables = (merged(("report", "common", "gui")), merged(("gui", "common", "report")),
              {k.upper(): v for k, v in values.items()})
    _TABLES[code] = tables
    return tables


def _table(code: str) -> dict:
    """Dizionario del contesto: report se il thread ha una lingua propria, altrimenti interfaccia."""
    gui, report, _ = _load(code)
    return report if getattr(_local, "lang", None) else gui


def tr(text: str) -> str:
    code = current()
    if not text or code == "it":
        return text
    return _table(code).get(text, text)


def tv(value) -> str:
    """Valore testuale scritto da SSAP nel report (ATTIVATO, Passivi, ...), tradotto se noto."""
    code = current()
    if value is None or code == "it":
        return value
    s = str(value)
    if not s.strip():
        return s
    hit = _load(code)[2].get(s.strip().upper())
    if hit is not None:
        return hit
    return _table(code).get(s, s)


def is_en() -> bool:
    return current() == "en"


def is_es() -> bool:
    return current() == "es"
