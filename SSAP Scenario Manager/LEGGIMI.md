# SSAP Scenario Manager

*Aggregazione e confronto di scenari SSAP*

Programma per confrontare i risultati di più verifiche di stabilità eseguite con **SSAP**
(L. Borselli, www.ssap.eu) e generare un report unico in **Word** e **PDF**.

## Avvio

Fare doppio clic su **`Avvia SSAP Scenario Manager.bat`**.
In alternativa si può trascinare la cartella madre sopra il file `.bat`, oppure da terminale:

```
python app.py "C:\percorso\cartella_madre"
```

Alla prima esecuzione, se mancano librerie, il `.bat` le installa da `requirements.txt`.

## Come organizzare le cartelle

```
cartella_madre\
    1-modello base\              <- un'analisi SSAP (report .txt + file prodotti da SSAP)
    2-modello_affinato_1\
    3-modello_base_sismica\
    ...
```

In ogni sottocartella il programma cerca il report SSAP in formato **.txt** (quello che inizia con
"# Report Generale Risultati di Verifica di stabilita'"). Se ce ne sono più di uno usa il più recente.
Le sottocartelle vengono ordinate per numero iniziale (1-, 2-, 10-...).

Dati letti da ogni cartella:

| Fonte | Contenuto |
|---|---|
| report `.txt` | modello, geometria e falda, gestione acquiferi (multifalda, dissipazione, sovrapressione, filtrazione), parametri geotecnici, motore di ricerca, metodo, Kh/Kv, riduzione NTC, 10 superfici a minor Fs, analisi deficit/surplus, tabelle conci/forze/taglio, curve Hoek-Brown |
| `Fs_map_local_*.pdf` | mappe Fs locale (LEM, qFEM, p-qFEM, OSR) e Fs globale SRM |
| `sup_min_SRM.tmp` | superficie critica SRM |
| `fluid_map_local.pdf` | mappa delle pressioni dei fluidi prodotta da SSAP |
| `fsmap_final.tmp` + `fsmap.gnuplot.plt` | dati dell'ultima mappa del Fs locale (o OSR) calcolata da SSAP: ridisegnata nelle schede (a colori e, a scelta, a curve iso-Fs) e usata per le mappe ΔFs rispetto al riferimento (solo se il Fs LEM coincide con il report) |
| `fsmap.tmp` | solo se è attiva la mappa ΔFs filtrata: numero di campioni (valori registrati da SSAP) per cella della mappa; usato solo se il minimo della 7ª colonna coincide con il Fs del report. File grande (300–400 MB, circa 5 s per scenario): i conteggi restano in una cache nella cartella temporanea di Windows (`ssap_scenario_manager_cache`), mai nelle cartelle degli scenari |
| `fluidmap_final.tmp` + `fluidmap.gnuplot.plt` | dati della mappa delle pressioni dei fluidi (griglia Uo), ridisegnata dal programma |
| `anomaly.log` | numero di anomalie di calcolo |
| `fregs.tmp` | Fs e bilancio di resistenza di tutte le superfici generate (non solo le 10 del report); usato solo se il suo Fs minimo coincide con quello del report |
| `pile*.tmp` | palificate: punti di intersezione di tutte le superfici generate (H, Fpmob\*, alphaM\*, Qzmin\*, Qzmax\*, Fs) |
| `nodi_spline_envelope_*.xls` | palificate: inviluppi SSAP (Fmob, Qzmax, Qzmin, alphaM, Fs) in funzione della profondità H |
| report `.txt` – tiranti | tipo (passivi/attivi), distribuzione della forza resistente, mobilizzazione automatica, tabella tiranti (X, Y, β, L, T, L cementata, K) e tabella delle interazioni con la superficie a Fs minimo |
| report `.txt` – wiremesh | tabella delle reti in aderenza (X1, X2, Tr, α, εR, FsT, Trt, εRt) e risultati delle interazioni con la superficie a Fs minimo |
| report `.txt` – terre armate | procedura di mobilizzazione automatica, TABELLA GEOSINTETICI (X, Y testa, L, T, fb, fds, Lws, Lwd, ω) e risultati delle interazioni con il sistema di geogriglie/geosintetici |
| report `.txt` – sovraccarichi | tabella dei sovraccarichi in superficie (X1, X2, q in X1 e X2, α, WsH, WsV) |
| report `.txt` – JRC | discontinuità per il criterio JRC di Barton-Bandis (JRC, JCS, φr, L0, L, β, Δβ, ponti di roccia) |

## Uso

1. **Apri cartella madre…**: carica tutti gli scenari.
2. Nel pannello a sinistra: spunta gli scenari da includere, trascinali per cambiarne l'ordine,
   fai doppio clic per rinominarli (il nome è quello usato nel report) e scegli lo **scenario di riferimento**.
3. **Dettaglio scenario**: dati letti e differenze rispetto al riferimento; si può scrivere una **nota** per ogni scenario.
4. **Confronto parametri**: tabella affiancata con evidenziati in giallo i valori cambiati.
5. **Dati del report**: titolo, committente, località, tecnico, logo, premessa e conclusioni.
6. **Opzioni e uscita**: modello del pendio e grafici di sintesi fra scenari, sezioni da includere, discontinuità JRC, **falda e pressioni dei fluidi** (tabella di
   confronto, pressione dei pori U, mappa ridisegnata e/o originale SSAP), mappe Fs, **palificate** (grafici,
   nuvola di punti, scala log, tabella dell'inviluppo, confronto tra scenari), **tiranti, reti in aderenza e terre
   armate** (tabelle e interazioni nelle schede, controllo geometrico dei geosintetici attraversati, disegno sulle sezioni, sezione di dettaglio della zona degli interventi,
   tabella degli interventi a confronto), **sovraccarichi in superficie** (tabella nelle schede,
   confronto tra scenari, disegno su sezioni e modello), appendice con tabelle complete, nome del file, PDF.
7. **Genera report**.

**Decimali dei fattori di sicurezza**: *Opzioni e uscita → Contenuti del report → Fattori di sicurezza con
[n] decimali*, da 1 a 4 (predefinito 3), arrotondati al valore più vicino oppure approssimati per difetto (il
valore scritto non supera mai quello di SSAP: utile per controlli come Fs ≥ 1,1). Vale per i Fs calcolati da
SSAP (minimo LEM e SRM, superfici, pali) nel report, nei grafici e nella tabella di riepilogo; le variazioni
percentuali e i confronti usano i valori non approssimati, il Fs di riferimento dell'analisi deficit (un dato di
input) resta con 2 decimali, e le schede *Dettaglio scenario* e *Confronto parametri* mostrano i valori
completi. Il report lo dichiara in una nota sotto la tabella riassuntiva.

**Lingua**: il menu *Lingua / Language / Idioma* nella barra in alto cambia la lingua dell'interfaccia
(italiano/inglese/spagnolo) senza perdere gli scenari caricati. La lingua del report si sceglie a parte in
*Opzioni e uscita → File di uscita → Lingua del report*: cambiandola si imposta anche il separatore
decimale (virgola per l'italiano; punto per inglese e spagnolo, come in Messico) e il nome predefinito
del file. Le traduzioni sono nei file `<lingua>_gui.py` (interfaccia), `<lingua>_report.py` (report) e
`<lingua>_common.py` (grafici, confronti, valori letti da SSAP), con `<lingua>` = `en` o `es`;
una frase senza traduzione resta in italiano. Nomi dei metodi e dei motori di ricerca di SSAP
restano come scritti nel report SSAP. Lo spagnolo è tecnico neutro/messicano (talud, anclajes,
malla anclada, filas de pilotes). **Una frase nuova del programma va aggiunta sia nei file `en_*`
sia negli `es_*`** (stessa chiave italiana). Per un'altra lingua: creare i tre file `xx_*.py` e
aggiungerla a `LANGS` in `i18n.py` (e ad `APP_SUBTITLE`/`REPORT_FILE` in `appinfo.py`).

**Salva progetto / Apri progetto** (file `.ssapsm`; si aprono anche i vecchi `.ssapcfr`) conserva scenari, nomi, note e testi per riprendere il lavoro.

## Struttura del report

1. Premessa
2. Scenari analizzati, con l'immagine del modello del pendio (una per ogni combinazione di geometria, falda e interventi)
3. Sintesi dei risultati: tabella riassuntiva (con il Fs di riferimento e l'esito Surplus/Deficit dell'analisi deficit di SSAP, che non è una verifica EC7/NTC2018: Manuale SSAP par. 2.9), frasi di sintesi automatiche, grafico Fs LEM/SRM, variazione % di Fs rispetto al riferimento, matrice dei dati di input modificati, superfici critiche sovrapposte, dispersione dei Fs, forze resistenti/agenti (FTR/FTA) e bilancio, dimensioni della massa instabile (peso, area, lunghezza, profondità), tutte le superfici generate da `fregs.tmp` (tabella e distribuzione cumulata dei Fs)
4. Confronto dei dati di input: parametri di calcolo, parametri geotecnici per strato (differenze evidenziate), geometria, falda e gestione acquiferi (tabella, piezometriche a confronto se diverse), sovraccarichi in superficie, interventi di stabilizzazione (palificate, tiranti, reti, terre armate), elenco delle variazioni
5. Confronto di dettaglio: Fs locale lungo la superficie, controllo della soluzione (ρ(x) > 1, linea di spinta fuori dalla massa, trazione E < 0; Manuale SSAP par. 2.10.2), mappe ΔFs locale rispetto al riferimento (stesso tipo di mappa, quantile e griglia; scala dei colori comune a tutte le mappe, adattata a ciascuna o entrambe, opzione «scala ΔFs»; a scelta anche la mappa filtrata con le sole celle che hanno almeno N campioni in entrambe le mappe, N = 30 predefinito, per ridurre il rumore della ricerca casuale; come leggerle: capitolo 6 del manuale utente), pressione dei pori U lungo la superficie critica (se U > 0), curve Hoek-Brown
6. Schede dei singoli scenari: dati, sezione con le 10 superfici e gli interventi (più il dettaglio della zona degli interventi), discontinuità JRC, tabelle, sforzi di taglio, forze interconcio con linea di spinta e ρ(x), superfici con Fs inferiore al Fs di riferimento, mappa delle pressioni dei fluidi (ridisegnata e originale SSAP), palificate, tiranti, reti in aderenza, terre armate (geosintetici), sovraccarichi in superficie, mappa del Fs locale ridisegnata dai dati SSAP (e, a scelta, a curve di livello iso-Fs), mappe Fs di SSAP

Nella sezione i tiranti sono disegnati dalla testa con l'inclinazione β verso l'interno del pendio
(tratto sottile = libero, tratto spesso = cementato); le reti seguono la topografia fra X1 e X2.
I geosintetici delle terre armate (G1, G2, …) sono orizzontali: dalla testa (X, Y sul paramento) entrano
nel pendio per la lunghezza L (Manuale SSAP par. 3.4.4); i risvolti Lws/Lwd sono tratteggiati e schematici.
Oltre alla tabella di interazione di SSAP, il programma controlla geometricamente quali geosintetici sono
attraversati dalla superficie a Fs minimo.
I sovraccarichi in superficie (Q1, Q2, …) sono frecce sulla topografia fra X1 e X2, lunghe in proporzione
al carico e inclinate di α come in SSAP (Manuale par. 3.4.2: α dall'orizzontale, 90° = verticale).
7. Conclusioni
8. Appendice (facoltativa) con le tabelle complete, e fonte dei dati

Formati di uscita: **Word** (sempre), **PDF**, **ODT** (OpenDocument, per LibreOffice/OpenOffice) e **RTF**.
PDF, ODT e l'aggiornamento del sommario richiedono **Microsoft Word** (oppure LibreOffice).
L'RTF è creato direttamente dal programma (`rtf_export.py`) con le immagini compresse: Word, se usato per
salvare in RTF, scrive le immagini non compresse e produce file di centinaia di MB.

## File

| File | Ruolo |
|---|---|
| `app.py` | interfaccia grafica |
| `ssap_parser.py` | lettura dei report SSAP. **Se cambia il formato del report di SSAP va aggiornato solo questo file** |
| `compare.py` | confronto fra scenari |
| `charts.py` | grafici |
| `report_docx.py` | composizione del documento Word |
| `pdf_export.py` | aggiornamento del sommario e conversione in PDF e ODT |
| `rtf_export.py` | conversione del report Word in RTF |
| `appinfo.py` | nome del programma, versione, estensione dei progetti e nome predefinito del report: **per rinominare il programma basta modificare questo file** (poi rigenerare il manuale) |
| `i18n.py` | gestione della lingua (italiano/inglese/spagnolo) |
| `manuale\` | manuale utente (Word e PDF). Per rigenerarlo dopo modifiche al programma: `python manuale\schermate.py` (schermate) e `python manuale\crea_manuale.py` (documento) |
| `en_gui.py`, `en_report.py`, `en_common.py` | traduzioni in inglese |
| `es_gui.py`, `es_report.py`, `es_common.py` | traduzioni in spagnolo |

Formato verificato: SSAP 6.1 build 16322 (struttura tabelle del 13 luglio 2026).

### Falda

I file della mappa delle pressioni dei fluidi restano nella cartella anche dopo analisi successive:
vengono usati solo se il Fs scritto nella mappa coincide con quello del report. Lo stesso vale per le mappe
`Fs_map_local_*.pdf` (Fs LEM scritto nella mappa); `sup_min_SRM.tmp` si usa solo se è stato scritto insieme
a una mappa Fs valida. La mappa di SSAP è
campionata a punti sparsi; nel grafico ridisegnato le celle vuote fra punti di calcolo vicini sono
riempite con la media dei vicini (i valori calcolati da SSAP non vengono modificati).

### Grafici

Lo spessore delle linee di tutti i disegni e grafici è regolato da `LINE_SCALE` in `charts.py`
(0,55 = linee sottili; 1,0 = spessori originali).

### Dimensioni della massa instabile

Peso = somma dei pesi dei conci scritti da SSAP; area = area fra superficie a Fs minimo e topografia;
profondità = massima distanza verticale fra topografia e superficie. Nella matrice dei dati modificati
i parametri geotecnici sono confrontati come valori caratteristici (se la riduzione NTC è attiva per tutti gli strati SSAP
riporta i valori di progetto: tan φ'/1,25, c'/1,25, Cu/1,4; nella modalità «solo ammassi rocciosi» delle
versioni precedenti i terreni non sono ridotti).
