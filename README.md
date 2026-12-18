# SSAP Scenario Manager – prototipo 1.0

Strumento indipendente di aggregazione e confronto dei risultati di **SSAP**
(Slope Stability Analysis Program, L. Borselli). Legge i file prodotti da SSAP per più
scenari e genera tabelle, grafici e un report di confronto in Word/PDF.
Non ricalcola i fattori di sicurezza e non sostituisce le verifiche eseguite con SSAP.

## Contenuto

| File / cartella | Descrizione |
|---|---|
| `Manuale_utente_SSAP_Scenario_Manager.pdf` | Manuale utente |
| `Esempio di Report_scenari_SSAP.pdf` | Report di esempio generato dal programma |
| `SSAP Scenario Manager/` | Codice del programma (Python) |

## Scaricare

Dal pulsante verde **Code → Download ZIP** di questa pagina, poi estrarre lo zip.

## Avviare

Serve **Python 3** installato su Windows. Fare doppio clic su
`SSAP Scenario Manager/Avvia SSAP Scenario Manager.bat`: al primo avvio installa da
solo le librerie necessarie (elencate in `requirements.txt`).
Istruzioni complete nel manuale e in `SSAP Scenario Manager/LEGGIMI.md`.

## Ultimo aggiornamento (dicembre 2026)

- **Mappe ΔFs**: scala dei colori comune a tutte le mappe o adattata a ciascuna; spiegazione nel report
  del quantile rappresentato e del rumore della ricerca casuale; mappa ΔFs filtrata con le sole celle che
  hanno almeno N campioni in entrambe le mappe (N a scelta, predefinito 30).
- **Mappa del Fs locale** anche a curve iso-Fs; colori di SSAP schiariti nella mappa ridisegnata.
- **Campioni per cella** della mappa nella scheda *Dettaglio scenario*, per scegliere N.
- **Decimali dei fattori di sicurezza** (da 1 a 4) arrotondati o approssimati per difetto, in report,
  grafici e tabella di riepilogo.

Il manuale utente (dicembre 2026) descrive tutte queste funzioni: mappa ΔFs filtrata nel par. 6.7,
campioni per cella nel par. 4.2, decimali dei fattori di sicurezza nel par. 4.5.

## Stato

Prototipo inviato per revisione. Autore: Alessandro Bergamo.
