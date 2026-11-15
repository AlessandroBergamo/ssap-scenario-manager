# Integrazioni possibili: confronto fra manuale SSAP e SSAP Scenario Manager

Analisi del 2026-11-12. Fonti: `manualessap2010.pdf` (SSAP 2010 rel. 5.2, marzo 2023, 511 pagine),
i report SSAP 6.1 build 16322 dei 10 scenari di `Dati test\`, i file temporanei presenti nelle
cartelle e il codice del programma (`ssap_parser.py` e seguenti). Le pagine citate sono quelle del manuale.

**Sintesi.** Il report `.txt` di SSAP 6.1 è letto quasi per intero: nei 10 report di prova non c'è
una sezione che il programma ignori del tutto. Le integrazioni riguardano quindi quattro cose:
(A) tre punti in cui il programma **interpreta in modo impreciso** un dato; (B) file prodotti da SSAP
che contengono **più informazioni del report** e che il programma non legge; (C) poche righe minori;
(D) funzioni di SSAP che **nessuno scenario di prova usa** e che quindi non si possono ancora verificare.

---

## A. Da correggere (interpretazioni imprecise)

| # | Problema | Riferimento | Effetto |
|---|---|---|---|
| A1 ✅ | **Fatto il 2026-11-12** ("Fs rif.", esito Surplus/Deficit, nota sotto la tabella). Il valore "FS(progetto)" del report è chiamato **"Fs di progetto"** e usato per dire **"Verificato / Non verificato"** (tabella riassuntiva, grafici, frasi di sintesi). Il manuale precisa che è solo il riferimento dell'analisi deficit/surplus e che *"non ha niente a che vedere con la procedura di verifica agli stati limite della EC-7 e NTC2018"*. | §2.9, p. 133–134 | Un lettore (o il Prof. Borselli) può leggere "Verificato" come verifica NTC. Proposta: "Fs di riferimento (analisi deficit)" ed esito "Surplus / Deficit" invece di "Verificato / Non verificato". Il deficit usato è già il massimo fra le 10 superfici, come consiglia il manuale. |
| A2 ✅ | **Fatto il 2026-11-12** (Kv con segno e "assunto positivo/negativo"). **Segno di Kv perso.** SSAP scrive "Kv (assunto Positivo)" o "Negativo"; il programma tiene solo il numero. Il manuale consiglia due verifiche, con Kv positivo e negativo. | p. 31–35, 207 | Due scenari +Kv e −Kv risultano identici nel confronto e nella matrice dei dati modificati. Nessuno scenario di prova ha Kv negativo. |
| A3 ✅ | **Fatto il 2026-11-12** (modalità "Solo rocce"; nessun ritorno ai valori caratteristici). **Riduzione NTC "solo ammassi rocciosi".** SSAP ha tre modalità (disattivata / solo ammassi rocciosi / tutti gli strati); il programma ha solo sì/no. | p. 217 (setup) | Nella modalità "solo rocce" il programma riporterebbe ai valori caratteristici anche i terreni, che SSAP non ha ridotto: parametri e matrice dei dati modificati sbagliati. Modalità legacy, nessun dato di prova. |
| A4 ✅ | **Fatto il 2026-11-12** (mappe con Fs LEM diverso ignorate; sup_min_SRM legato a una mappa valida). **File non controllati rispetto al report.** Come già si fa per la mappa dei fluidi, anche `Fs_map_local_*.pdf` e `sup_min_SRM.tmp` andrebbero usati solo se corrispondono all'analisi del report (Fs/data). | — | Nelle cartelle di prova ci sono residui di analisi vecchie (es. cartella 8: `Fs_map_local.pdf`, `log_fails.txt` del 2023). Oggi il rischio è basso, ma un file vecchio con il nome giusto verrebbe preso per buono. |

## B. Dati che SSAP produce e il programma non usa (alto valore, dati disponibili in tutti i 10 scenari)

| # | Integrazione | Fonte | Cosa aggiunge al confronto |
|---|---|---|---|
| B1 ✅ | **Fatto il 2026-11-12** (tabella e distribuzione cumulata nel cap. 3, superfici sotto il Fs rif. nelle schede; la 3ª colonna coincide con la tabella deficit in 100 casi su 100). **Distribuzione di tutte le superfici generate** | `fregs.tmp` (per ogni superficie: n., Fs, bilancio FTR−FTA in kN/m, coordinate) | Il report riporta solo le 10 superfici a Fs minimo. Verificato sullo scenario 8: le prime 10 righe coincidono con la tabella deficit del report, ma su 15 000 superfici 5 246 hanno Fs < 1,20 e il deficit peggiore è −2 292 kN/m (contro −156 delle 10 del report). Possibili: istogramma dei Fs per scenario, % di superfici sotto il riferimento, deficit massimo su tutto il campione, mappa delle superfici sotto soglia. *Da far confermare al Prof. Borselli* il significato della 3ª colonna su tutto il campione. |
| B2 ✅ | **Fatto il 2026-11-12** (grafico nelle schede, tabella di controllo ρ(x)/linea di spinta/trazione nel cap. 5; N' e FS_OSR di table_forces.tmp non ancora letti). **Diagrammi delle forze interconcio**: E(x), T(x), linea di spinta yt, ρ(x) | già letti dal report (tabella "DIAGRAMMA DELLE FORZE"); `table_forces.tmp` ha in più N', FS_OSR(x), f(x), f0(x) | Il manuale (§7.2.2, §2.10) li indica come controllo di qualità della soluzione (linea di spinta fuori dalla massa, ρ > 1, N' < 0 segnalano analisi da scartare), soprattutto con pali e tiranti. Oggi il programma disegna solo il Fs locale. Si possono aggiungere il grafico e un avviso automatico. |
| B3 ✅ | **Fatto il 2026-11-13** (mappa ridisegnata nelle schede con palette e scala di SSAP; mappe ΔFs nel cap. 5 solo fra mappe dello stesso tipo, quantile e griglia; gli scenari esclusi sono elencati con il motivo; dati usati solo se il Fs LEM del `.plt` coincide con il report). **Mappa del Fs locale ridisegnata** e **mappe differenza fra scenari** | `fsmap_final.tmp` (griglia) + `fsmap.gnuplot.plt` (origine, passo, tipo di mappa) | Come già avviene per la mappa delle pressioni dei fluidi: mappa con la stessa scala colori in tutti gli scenari e, dove la griglia coincide (scenari 1–7), mappa ΔFs fra uno scenario e il riferimento. SSAP conserva solo l'ultima mappa calcolata (LEM in 9 scenari, OSR nello scenario 8). Da leggere anche il **quantile** usato (scritto nel PDF): mappe con quantili diversi non sono confrontabili. |
| B4 | **Fs LEM e Fs SRM per superficie** | `fsrmlog.tmp` | Fonte più robusta del Fs SRM (oggi letto dal testo del PDF) e grafico LEM-SRM. Le colonne 3–11 non sono documentate: chiedere al Prof. Borselli. |

## C. Righe del report non ancora lette (valore medio-basso)

- **Ostacolo** "COORDINATE X1,X2,Y OSTACOLO" (in tutti i report, sempre 0 nei dati di prova): da mostrare nei parametri di ricerca e nel confronto.
- **Variante del criterio di Hoek-Brown** ("Generalizzato secondo Lei et al. (2016)"): utile nella tabella dei parametri di calcolo.
- **Svaso rapido**: oggi è letto solo attivo/non attivo, non l'intervallo X e l'"effetto memoria" (Appendice E.6).
- **Palificate: risultati numerici dell'interazione** (H, alphaM, Fpm, criterio MIN/MAX) e tabella interazioni tiranti "versione 1.1": lette in modo generico; in tutti i report di prova SSAP scrive "nessuna intersezione".

## D. Funzioni SSAP che nessuno scenario di prova usa

Non si possono integrare né verificare senza un'analisi di esempio. Per ciascuna servirebbe una cartella in `Dati test`.

| Funzione | Manuale | Note |
|---|---|---|
| Verifica su superficie singola (`.SIN`, `.SIN.INFO`), **coefficiente sismico critico Kc** e **spostamenti sismici** (Newmark/Biondi 2011) | §2.3.4, §2.8, §3.6, p. 31–35, 177–180 | SSAP li calcola solo sulla superficie singola; il manuale non mostra il testo del report. Molto utili per scenari sismici. |
| **Liquefazione** (strati `.LIQ`, FSliq) | §2.5, §3.4.7, p. 104–113, 172 | Nessuna lettura nel programma. |
| Interazioni reali di pali, tiranti, reti e geosintetici con la superficie critica | §2.4 | Già nota (vedi STATO_DEL_LAVORO §4). |
| Metodi diversi da Morgenstern-Price, esplorazione (λ0, Fs0) B/C/D, tiranti attivi, pali Kumar-Hall, carichi trapezi/inclinati, falde sospese e acquiferi confinati, sovrapressioni B-bar di Skempton | vari | Lette in modo generico, mai viste in un report reale. |
| Report di versioni precedenti (≤ 5.x, come l'esempio dell'Appendice G) | App. G | Oggi rifiutati dal controllo del formato. Va deciso se supportarli. |

## E. Domande per il Prof. Borselli

1. Molte opzioni di verifica (generatore di tension crack, attrattore dinamico, smussatura delle superfici,
   stabilizzatore numerico, limite T/E, tolleranze su ρ e N', parametri SNIFF/NO-CONVEX, lunghezza segmenti
   costante) **non compaiono nel report .txt**: esistono solo nel file `.par`, che si salva a mano e nei dati
   di prova è spesso di un'altra analisi. È possibile far scrivere a SSAP un blocco "OPZIONI DI VERIFICA" nel
   report, o salvare automaticamente il `.par` accanto al report?
2. Significato delle colonne di `fsrmlog.tmp` e della 3ª colonna di `fregs.tmp` su tutto il campione.
3. SSAP 6.1 scrive ancora `log_fails.txt`? Nei dati di prova è del 2023; il programma legge `anomaly.log`.
4. È opportuno che il programma aggiunga un controllo NTC2018 vero e proprio (γR per tipo di opera,
   coppie +Kv/−Kv, avviso se in sismica sono attivi i coefficienti M2)?
5. Il segno di Kv: il testo esatto quando è negativo è "(assunto Negativo)"?
6. `fregs.tmp` con più di 15000 superfici: negli scenari di `Dati_per_manuale` (50000 superfici generate) il file
   ne contiene 15000 e in 3 casi su 4 non contiene la superficie a Fs minimo del report. Quali superfici vengono
   scritte (le prime 15000? un campione?) e il programma può usarle come campione rappresentativo? Oggi il file
   viene ignorato con un avviso se non contiene il Fs minimo del report.
7. Mappe del Fs locale (dalla revisione tecnica del 2026-11-14): come vanno interpretati i valori speciali (ad es. 50 =
   nessuna rottura) e le celle senza dati quando si fa la differenza fra due scenari? Oltre al Fs minimo e alla data
   dei file, c'è un modo per garantire che `fsmap_final.tmp` e `fsmap.gnuplot.plt` appartengano all'analisi del report?
8. Le tabelle di interazione di tiranti, reti, pali e geosintetici sono un indicatore affidabile di «interazione sì/no»
   in tutte le configurazioni e versioni?
9. A quali condizioni due ricerche casuali di superfici (es. NEW RANDOM SEARCH 2.3) sono confrontabili? Quali versioni/build
   di SSAP e quali file ausiliari è opportuno considerare supportati?

## F. Esaminati e senza valore aggiunto

`thrustfile.tmp`, `fald_file.tmp`, `strata_file.tmp`, `sup_min.tmp`, `envelope.tmp`, `bezier.tmp`,
`fsmap.tmp` (100 MB), `fluidmap.tmp` (160 MB), `temp_modello.dxf`, `temp_critzon.dxf`, report `.rtf/.pdf`:
ripetono dati che il programma ha già. `.mod`: oggi letto solo il nome. Aprendolo si potrebbe avvisare quando
un file di input è più recente del report (bassa priorità).

## Ordine consigliato

1. **A1–A4** (tutti fatti): correzioni piccole, nessun dato nuovo necessario, evitano letture sbagliate da parte del Prof. Borselli.
2. **B2** (diagrammi forze + avviso) e **B1** (distribuzione superfici): fatti.
3. **B3** (mappa Fs ridisegnata e differenze): fatto. Restano **B4**, **C**.
4. **D**: man mano che arrivano analisi di esempio; **E**: da inviare al Prof. Borselli con il materiale.
