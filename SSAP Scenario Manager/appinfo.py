"""Nome e dati identificativi del programma: per rinominarlo basta modificare questo file
(poi rigenerare il manuale con manuale/schermate.py e manuale/crea_manuale.py)."""

APP_NAME = "SSAP Scenario Manager"
APP_VERSION = "1.0"
APP_SUBTITLE = {"it": "Aggregazione e confronto di scenari SSAP",
                "en": "SSAP scenario aggregation and comparison",
                "es": "Agregación y comparación de escenarios SSAP"}

# file di progetto: estensione attuale e vecchie estensioni ancora leggibili
PROJECT_EXT = ".ssapsm"
LEGACY_PROJECT_EXTS = (".ssapcfr",)

# nome predefinito del report, per lingua del report
REPORT_FILE = {"it": "Report_scenari_SSAP.docx", "en": "SSAP_scenario_report.docx",
               "es": "Informe_escenarios_SSAP.docx"}

# impostazioni salvate (registro di Windows); le vecchie vengono copiate al primo avvio
SETTINGS_ORG = "SSAPScenarioManager"
LEGACY_SETTINGS_ORG = "SSAPConfronta"

LAUNCHER = "Avvia SSAP Scenario Manager.bat"


def subtitle(lang: str) -> str:
    return APP_SUBTITLE.get(lang, APP_SUBTITLE["it"])
