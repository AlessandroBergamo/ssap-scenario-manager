"""Traduzioni inglesi dei testi del report Word (report_docx.py). Chiave = frase italiana."""

EN = {
    # ---------------------------------------------------------------- base
    "Figura": "Figure",
    "Tabella": "Table",
    "Pagina": "Page",
    "di": "of",
    "Verifica di stabilità del pendio": "Slope stability analysis",
    "Confronto dei risultati delle analisi SSAP": "Comparison of SSAP analysis results",
    # ---------------------------------------------------------------- copertina e indice
    "Committente": "Client",
    "Località": "Location",
    "Tecnico": "Engineer",
    "Data": "Date",
    "Revisione": "Revision",
    "Scenari confrontati": "Scenarios compared",
    "Analisi di stabilità eseguite con SSAP {ver} (build {build}) – L. Borselli, www.ssap.eu":
        "Stability analyses performed with SSAP {ver} (build {build}) – L. Borselli, www.ssap.eu",
    "Report generato con {app} {ver} il {d} alle {h}": "Report generated with {app} {ver} on {d} at {h}",
    "Indice": "Contents",
    "Sommario: aprire il documento in Word e premere F9 per aggiornarlo.":
        "Table of contents: open the document in Word and press F9 to update it.",
    # ---------------------------------------------------------------- 1-2
    "1. Premessa": "1. Introduction",
    "Il presente documento riporta il confronto dei risultati di {n} "
    "verifiche di stabilità eseguite con il codice di calcolo SSAP (Slope Stability "
    "Analysis Program, L. Borselli). Gli scenari differiscono per i parametri del "
    "modello, i valori dei parametri geotecnici, le condizioni di carico e/o il motore "
    "di ricerca delle superfici di scivolamento adottato.\n\n"
    "Per ciascuno scenario sono riportati i dati di input, i risultati principali, "
    "le superfici critiche e i diagrammi di dettaglio; il capitolo di confronto "
    "evidenzia le differenze di input rispetto allo scenario di riferimento "
    "(«{ref}») e l'effetto sui fattori di sicurezza.":
        "This document compares the results of {n} slope stability analyses performed with the "
        "SSAP code (Slope Stability Analysis Program, L. Borselli). The scenarios differ in model "
        "parameters, geotechnical parameter values, loading conditions and/or the search engine "
        "used to generate the slip surfaces.\n\n"
        "For each scenario the input data, the main results, the critical slip surfaces and the "
        "detailed diagrams are reported; the comparison chapter highlights the input differences "
        "with respect to the reference scenario («{ref}») and their effect on the factors of safety.",
    "2. Scenari analizzati": "2. Analysed scenarios",
    "(rif.)": "(ref.)",
    "Sì": "Yes",
    "No": "No",
    "Scenario": "Scenario",
    "Motore di ricerca": "Search engine",
    "Metodo": "Method",
    "Rid. NTC": "NTC red.",
    "Elenco degli scenari analizzati": "List of the analysed scenarios",
    "Note sugli scenari:": "Notes on the scenarios:",
    # ---------------------------------------------------------------- 3
    "3. Sintesi dei risultati": "3. Summary of results",
    "Verificato": "Verified",
    "Non verificato": "Not verified",
    "rif.": "ref.",
    "Fs progetto": "Design FS",
    "ΔFs vs rif.": "ΔFS vs ref.",
    "Margine (kN/m)": "Margin (kN/m)",
    "Esito": "Outcome",
    "Riepilogo dei fattori di sicurezza minimi": "Summary of the minimum factors of safety",
    "Margine: surplus minimo (+) o deficit massimo (−) di resistenza fra le 10 "
    "superfici critiche rispetto a Fs di progetto, per metro di fronte.":
        "Margin: minimum resistance surplus (+) or maximum resistance deficit (−) among the 10 "
        "critical surfaces with respect to the design FS, per metre of slope width.",
    "Grafici di sintesi": "Summary charts",
    "Fattore di sicurezza minimo per scenario (LEM e SRM) e confronto con Fs di progetto":
        "Minimum factor of safety per scenario (LEM and SRM) compared with the design FS",
    "Sovrapposizione delle superfici di scivolamento a Fs minimo dei diversi scenari":
        "Overlay of the minimum-FS slip surfaces of the scenarios",
    "Dispersione dei Fs delle 10 superfici critiche di ciascuno scenario "
    "(il segmento orizzontale indica il minimo)":
        "Spread of the FS of the 10 critical surfaces of each scenario "
        "(the horizontal segment marks the minimum)",
    # ---------------------------------------------------------------- 4
    "4. Confronto dei dati di input": "4. Comparison of input data",
    "Nelle tabelle seguenti le celle evidenziate in giallo indicano i valori "
    "che differiscono dallo scenario di riferimento S{i} («{ref}»).":
        "In the following tables, cells highlighted in yellow show values that differ from "
        "the reference scenario S{i} («{ref}»).",
    "4.1 Parametri di ricerca e di calcolo": "4.1 Search and calculation parameters",
    "Parametro": "Parameter",
    "Confronto dei parametri di ricerca e di calcolo": "Comparison of search and calculation parameters",
    "4.2 Parametri geotecnici degli strati": "4.2 Geotechnical parameters of the layers",
    "Per gli scenari con riduzione NTC2018/EC7 attiva i valori riportati sono "
    "quelli di progetto, già ridotti con i coefficienti parziali "
    "(γφ = 1.25; γc = 1.25; γcu = 1.4), così come riportati nel report di SSAP.":
        "For the scenarios with the NTC2018/EC7 reduction enabled, the values shown are design "
        "values, already reduced by the partial factors (γφ = 1.25; γc = 1.25; γcu = 1.4), as "
        "reported in the SSAP report.",
    "Strato {st} – parametri geotecnici": "Layer {st} – geotechnical parameters",
    "Discontinuità per il criterio JRC (Barton-Bandis, 1991) presenti negli scenari {names}":
        "Discontinuities for the JRC criterion (Barton-Bandis, 1991) present in scenarios {names}",
    "; i dati sono gli stessi in tutti questi scenari": "; the data are the same in all these scenarios",
    " (tabelle nelle schede dei singoli scenari).": " (tables in the individual scenario sheets).",
    "4.3 Geometria, falda e gestione degli acquiferi": "4.3 Geometry, groundwater and aquifer settings",
    "La geometria del pendio (superfici degli strati) è la stessa in tutti gli scenari.":
        "The slope geometry (layer boundaries) is the same in all scenarios.",
    "Geometria modificata rispetto al riferimento negli scenari:":
        "Geometry changed with respect to the reference in scenarios:",
    "La superficie piezometrica è la stessa in tutti gli scenari.":
        "The piezometric surface is the same in all scenarios.",
    "Superficie piezometrica modificata negli scenari:": "Piezometric surface changed in scenarios:",
    "4.{sub} Interventi di stabilizzazione": "4.{sub} Stabilisation works",
    "4.{sub} Variazioni rispetto allo scenario di riferimento": "4.{sub} Changes with respect to the reference scenario",
    "S{i} – {label}  (Fs = {fs}; rif. {fs_ref})": "S{i} – {label}  (FS = {fs}; ref. {fs_ref})",
    "Nessuna differenza nei dati di input riportati nel report.":
        "No differences in the input data reported in the SSAP report.",
    "Confronto della falda e dei parametri di gestione degli acquiferi":
        "Comparison of groundwater and aquifer settings",
    "Dissipazione: funzione di dissipazione superficiale della pressione dei fluidi di SSAP "
    "(coefficienti A e K, pressione minima Uo,min). Filtrazione: effetto delle forze di "
    "filtrazione legate al moto della falda.":
        "Dissipation: SSAP near-surface fluid pressure dissipation function (coefficients A and K, "
        "minimum pressure Uo,min). Seepage: effect of the seepage forces due to groundwater flow.",
    "Superfici piezometriche dei diversi scenari a confronto": "Piezometric surfaces of the scenarios compared",
    "Intervento": "Stabilisation work",
    "Confronto degli interventi di stabilizzazione": "Comparison of the stabilisation works",
    "Interazione: la superficie a Fs minimo di ciascuno scenario interseca l'intervento e ne "
    "mobilita la reazione (risultati di interazione del report SSAP). Per tiranti e reti, "
    "lunghezze, inclinazioni e resistenze sono riportati come intervallo minimo…massimo.":
        "Interaction: the minimum-FS slip surface of each scenario intersects the work and "
        "mobilises its reaction (interaction results of the SSAP report). For anchors and wire "
        "meshes, lengths, inclinations and strengths are given as a minimum…maximum range.",
    # ---------------------------------------------------------------- 5
    "5. Confronto dei risultati di dettaglio": "5. Comparison of detailed results",
    "Grafico Fs locale": "Local FS chart",
    "Fattore di sicurezza locale (qFEM e p-qPATH) lungo la superficie critica di ciascuno scenario":
        "Local factor of safety (qFEM and p-qPATH) along the critical slip surface of each scenario",
    "Pressione dei pori U alla base dei conci lungo la superficie critica (scenari con U > 0)":
        "Pore pressure U at the base of the slices along the critical slip surface (scenarios with U > 0)",
    "Strato {st} – inviluppo di rottura non lineare Hoek et al. (2002) e angolo di attrito equivalente":
        "Layer {st} – Hoek et al. (2002) non-linear failure envelope and equivalent friction angle",
    "Confronto palificate": "Pile comparison",
    "Palificate – inviluppi SSAP a confronto in funzione della profondità H (scenari {names})":
        "Pile rows – SSAP envelopes compared as a function of depth H (scenarios {names})",
    # ---------------------------------------------------------------- schede
    "{chap}. Schede dei singoli scenari": "{chap}. Individual scenario sheets",
    "Scheda scenario {i}/{total}: {label}": "Scenario sheet {i}/{total}: {label}",
    "Cartella": "Folder",
    "Report SSAP": "SSAP report",
    "File modello": "Model file",
    "Data analisi": "Analysis date",
    "Metodo di calcolo": "Calculation method",
    "Superfici generate": "Generated surfaces",
    "Kh / Kv": "Kh / Kv",
    "Riduzione NTC2018/EC7": "NTC2018/EC7 reduction",
    "Attiva": "Enabled",
    "Non attiva": "Disabled",
    "Falda": "Groundwater",
    "Fs minimo (LEM)": "Minimum FS (LEM)",
    "Fs minimo (SRM)": "Minimum FS (SRM)",
    "Esito analisi": "Analysis outcome",
    "Interventi": "Stabilisation works",
    "Discontinuità JRC": "JRC discontinuities",
    "{n} famiglie (strati {strata})": "{n} sets (layers {strata})",
    "Anomalie di calcolo": "Calculation anomalies",
    "Voce": "Item",
    "Valore": "Value",
    "S{i} – dati principali": "S{i} – main data",
    "S{i} – sezione del pendio con le 10 superfici a minor Fs":
        "S{i} – slope section with the 10 lowest-FS slip surfaces",
    " e gli interventi di stabilizzazione": " and the stabilisation works",
    "S{i} – {label}: zona degli interventi": "S{i} – {label}: stabilisation works area",
    "S{i} – dettaglio della zona degli interventi (T = tiranti, tratto spesso "
    "cementato; R = reti in aderenza; P = palificate)":
        "S{i} – detail of the stabilisation works area (T = anchors, thick line = grouted "
        "length; R = wire meshes; P = pile rows)",
    "S{i} – discontinuità per il criterio JRC (Barton-Bandis, 1991)":
        "S{i} – discontinuities for the JRC criterion (Barton-Bandis, 1991)",
    "X iniziale (m)": "X start (m)",
    "X finale (m)": "X end (m)",
    "Nodi": "Nodes",
    "S{i} – le 10 superfici con Fs minore": "S{i} – the 10 surfaces with the lowest FS",
    "Bilancio (kN/m)": "Balance (kN/m)",
    "S{i} – analisi del deficit/surplus di resistenza rispetto a Fs progetto = {fs}":
        "S{i} – resistance deficit/surplus analysis with respect to design FS = {fs}",
    "S{i} – sforzi di taglio agenti e resistenti lungo la superficie critica":
        "S{i} – acting and resisting shear stresses along the critical slip surface",
    # falda
    "Assente": "Absent",
    "Presente": "Present",
    ", effetto di filtrazione attivo": ", seepage effect enabled",
    ", effetto di filtrazione non considerato": ", seepage effect not considered",
    "; U max sulla superficie critica = {u} kPa": "; max U on the critical surface = {u} kPa",
    "Mappa pressioni fluidi S{i}": "Fluid pressure map S{i}",
    "S{i} – pressioni dei fluidi Uo nel pendio (dati SSAP fluidmap_final.tmp; "
    "le celle vuote fra punti di calcolo vicini sono interpolate)":
        "S{i} – fluid pressures Uo in the slope (SSAP data fluidmap_final.tmp; empty cells "
        "between nearby calculation points are interpolated)",
    "Mappa delle pressioni dei fluidi non disegnata: {e}": "Fluid pressure map not drawn: {e}",
    "S{i} – mappa delle pressioni dei fluidi Uo prodotta da SSAP (fluid_map_local.pdf)":
        "S{i} – fluid pressure map Uo produced by SSAP (fluid_map_local.pdf)",
    "Mappa pressioni fluidi SSAP non convertita: {e}": "SSAP fluid pressure map not converted: {e}",
    # palificate
    "Palificate S{i}": "Pile rows S{i}",
    "S{i} – Palificate": "S{i} – Pile rows",
    "Metodo di calcolo adottato da SSAP: {m}.": "Calculation method used by SSAP: {m}.",
    "X testa (m)": "X head (m)",
    "Y testa (m)": "Y head (m)",
    "Interasse D1 (m)": "Spacing D1 (m)",
    "Apertura D2 (m)": "Opening D2 (m)",
    "S{i} – palificate presenti nel modello": "S{i} – pile rows in the model",
    "Palificata N.{n} – {txt}.": "Pile row no. {n} – {txt}.",
    "Grandezza (report SSAP)": "Quantity (SSAP report)",
    "S{i} – palificata N.{n}: azioni e reazioni sulla superficie a Fs minimo":
        "S{i} – pile row no. {n}: actions and reactions on the minimum-FS surface",
    "S{i} – palificate: grandezze mobilitate in funzione della profondità H di "
    "intersezione delle superfici generate":
        "S{i} – pile rows: mobilised quantities as a function of the intersection depth H "
        "of the generated surfaces",
    " ({n} intersezioni)": " ({n} intersections)",
    "Ogni punto è l'intersezione tra una superficie generata e la palificata. Per Fpmob*, "
    "alphaM*, Qzmin* (forza mobilitata in testa al palo) e Qzmax* (forza mobilitata alla "
    "profondità H) il valore di progetto si legge sull'inviluppo superiore; per Fs "
    "sull'inviluppo inferiore (Manuale SSAP, par. 2.4.5.3).":
        "Each point is the intersection between a generated surface and the pile row. For Fpmob*, "
        "alphaM*, Qzmin* (mobilised force at the pile head) and Qzmax* (mobilised force at depth H) "
        "the design value is read on the upper envelope; for FS on the lower envelope "
        "(SSAP Manual, sect. 2.4.5.3).",
    "S{i} – valori degli inviluppi SSAP delle palificate (passo {step} m, "
    "interpolati dai nodi spline; Fs: inviluppo inferiore)":
        "S{i} – values of the SSAP pile envelopes (step {step} m, interpolated from the spline "
        "nodes; FS: lower envelope)",
    # interventi
    "{n} palificata": "{n} pile row",
    "{n} palificate": "{n} pile rows",
    "{n} tirante": "{n} anchor",
    "{n} tiranti": "{n} anchors",
    "{n} rete in aderenza (wiremesh)": "{n} anchored wire mesh",
    "{n} reti in aderenza (wiremesh)": "{n} anchored wire meshes",
    "palificate": "pile rows",
    "tiranti": "anchors",
    "reti": "wire meshes",
    "; superficie a Fs minimo in interazione con: ": "; minimum-FS surface interacting with: ",
    "; nessuna interazione con la superficie a Fs minimo": "; no interaction with the minimum-FS surface",
    "Tiranti S{i}": "Anchors S{i}",
    "S{i} – Tiranti e ancoraggi": "S{i} – Anchors and tiebacks",
    "Tipo": "Type",
    "distribuzione della forza resistente": "resisting force distribution",
    "calcolo automatico della mobilizzazione": "automatic mobilisation calculation",
    "S{i} – tiranti/ancoraggi presenti nel modello": "S{i} – anchors in the model",
    "β: inclinazione rispetto all'orizzontale; T: tensione di progetto per metro di fronte; "
    "L cementata: percentuale della lunghezza con fondazione cementata; K: coefficiente di "
    "riduzione della forza in testa all'ancoraggio.":
        "β: inclination from the horizontal; T: design tension per metre of slope width; "
        "grouted L: percentage of the length with grouted bond; K: reduction factor of the "
        "force at the anchor head.",
    "S{i} – interazioni dei tiranti con la superficie a Fs minimo (report SSAP)":
        "S{i} – interaction of the anchors with the minimum-FS surface (SSAP report)",
    "Reti in aderenza S{i}": "Wire meshes S{i}",
    "S{i} – Reti in aderenza (wiremesh)": "S{i} – Anchored wire meshes",
    "S{i} – reti in aderenza ancorate presenti nel modello": "S{i} – anchored wire meshes in the model",
    "Tr: resistenza limite a trazione della rete; α mob.: coefficiente di mobilizzazione della "
    "resistenza a trazione; εR: deformazione limite a trazione; FsT: Fs di progetto della "
    "resistenza allo sfilamento dei rinforzi di fissaggio; Trt, εRt: resistenza e deformazione "
    "limite trasversali (Manuale SSAP, par. 2.4.6).":
        "Tr: ultimate tensile strength of the mesh; α mob.: tensile strength mobilisation factor; "
        "εR: ultimate tensile strain; FsT: design FS against pull-out of the fixing "
        "reinforcements; Trt, εRt: ultimate transverse strength and strain (SSAP Manual, sect. 2.4.6).",
    "S{i} – interazioni delle reti con la superficie a Fs minimo (report SSAP)":
        "S{i} – interaction of the wire meshes with the minimum-FS surface (SSAP report)",
    # mappe, conclusioni, appendice
    "Mappa {k} non convertita: {e}": "Map {k} not converted: {e}",
    "S{i} – mappe del fattore di sicurezza locale prodotte da SSAP ({maps})":
        "S{i} – local factor of safety maps produced by SSAP ({maps})",
    "{chap}. Conclusioni": "{chap}. Conclusions",
    "[Inserire le considerazioni conclusive del tecnico.]": "[Insert the engineer's concluding remarks.]",
    "Appendice A – Tabelle complete della superficie critica": "Appendix A – Full tables of the critical slip surface",
    "Tabelle complete {i}/{n}": "Full tables {i}/{n}",
    "parametri dei conci": "slice parameters",
    "diagramma delle forze": "force diagram",
    "sforzi di taglio": "shear stresses",
    "S{i} – strato {st}: parametri equivalenti Hoek et al. (2002)":
        "S{i} – layer {st}: Hoek et al. (2002) equivalent parameters",
    "Fonte dei dati": "Data sources",
    "Report SSAP di origine": "Source SSAP report",
    "File di origine dei dati": "Source data files",
    # ---------------------------------------------------------------- avanzamento
    "Copertina": "Cover",
    "Premessa": "Introduction",
    "Scenari": "Scenarios",
    "Sintesi": "Summary",
    "Confronto input": "Input comparison",
    "Confronto dettaglio": "Detailed comparison",
    "Schede scenari": "Scenario sheets",
    "Salvataggio documento Word": "Saving Word document",
    "Nessuno scenario selezionato": "No scenario selected",
    "Aggiornamento indice": "Updating table of contents",
    " ed esportazione {names}": " and exporting {names}",
    "Completato": "Completed",
}

# Testi scritti da SSAP nel report e riportati nel documento (confronto senza maiuscole/minuscole)
EN_VALUES = {
    "Surplus": "Surplus",
    "Deficit": "Deficit",
    "SURPLUS di RESISTENZA!": "Resistance SURPLUS!",
    "DEFICIT di RESISTENZA!": "Resistance DEFICIT!",
    "NESSUNA INTERSEZIONE VALIDA CON LA SUPERFICIE di FS minimo":
        "No valid intersection with the minimum-FS surface",
    "Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Tiranti e/o Chiodi":
        "No intersection or interaction between the minimum-FS surface and the anchor/nail system",
    "Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema Wiremesh. Oppure, "
    "sistema wiremesh + Tiranti messo in crisi da eccesso di resistenza rete rispetto a resistenza "
    "tiranti. In questo caso ridurre il coefficiente di mobilizzazione massima della resistenza delle rete":
        "No intersection or interaction between the minimum-FS surface and the wire mesh system. "
        "Alternatively, the wire mesh + anchor system failed because the mesh strength exceeds the "
        "anchor strength; in this case reduce the maximum mobilisation factor of the mesh strength",
    "Passivi": "Passive",
    "Attivi": "Active",
    "Trapezoidale": "Trapezoidal",
    "Uniforme": "Uniform",
    "Triangolare": "Triangular",
    "Attivata": "Enabled",
    "Disattivata": "Disabled",
    # legenda tabella interazioni tiranti (manuale SSAP)
    "Numero Tirante": "Anchor number",
    "Progressiva intersezione tra Tirante e sup. di scivolamento":
        "Chainage of the anchor–slip surface intersection",
    "Quota intersezione tra Tirante e sup. di scivolamento": "Elevation of the anchor–slip surface intersection",
    "Tipo tirante 1=PASSIVO , 2=ATTIVO": "Anchor type 1=PASSIVE, 2=ACTIVE",
    "Tensione di Progetto **": "Design tension **",
    "Reazione Mobilitata - componente Orizzontale": "Mobilised reaction – horizontal component",
    "Reazione Mobilitata - componente Verticale": "Mobilised reaction – vertical component",
    "Angolo pendenza locale superficie scivolamento nel punto di intersezione":
        "Local slip surface inclination at the intersection point",
    "Angolo Tirante": "Anchor angle",
    "Coefficiente distribuzione trazione lungo fondazione": "Tension distribution factor along the bond length",
    "Coefficiente mobilizzazione tensione nominale di progetto": "Mobilisation factor of the nominal design tension",
}

# modello del pendio e sintesi fra scenari
EN.update({
    "Report generato con {app} {ver} il {d} alle {h}": "Report generated with {app} {ver} on {d} at {h}",
    "Modello del pendio": "Slope model",
    "Dimensioni della massa instabile delimitata dalla superficie a Fs minimo":
        "Size of the sliding mass bounded by the minimum-FS slip surface",
    "Peso: somma dei pesi dei conci riportati da SSAP. Area: area compresa fra la superficie di "
    "scivolamento e la topografia. Profondità: massima distanza verticale fra topografia e superficie. "
    "Valori per metro di larghezza del pendio.":
        "Weight: sum of the slice weights reported by SSAP. Area: area between the slip surface and the "
        "ground surface. Depth: maximum vertical distance between ground surface and slip surface. Values "
        "per metre of slope width.",
    "La figura seguente mostra il modello del pendio: geometria degli strati, falda e interventi di "
    "stabilizzazione, uguali in tutti gli scenari.":
        "The following figure shows the slope model: layer geometry, groundwater and stabilisation works, "
        "which are the same in all scenarios.",
    "Gli scenari non condividono tutti lo stesso modello (geometria, falda o interventi): le figure "
    "seguenti mostrano ciascun modello e gli scenari che lo utilizzano.":
        "The scenarios do not all share the same model (geometry, groundwater or stabilisation works): the "
        "following figures show each model and the scenarios that use it.",
    "Variazione percentuale del fattore di sicurezza rispetto allo scenario di riferimento":
        "Percentage change in the factor of safety with respect to the reference scenario",
    "Categorie di dati di input modificate in ciascuno scenario rispetto al riferimento, con il Fs minimo "
    "ottenuto (per i parametri geotecnici si confrontano i valori caratteristici, indipendentemente dalla "
    "riduzione NTC)":
        "Input data categories changed in each scenario with respect to the reference, with the resulting "
        "minimum FS (geotechnical parameters are compared as characteristic values, regardless of the NTC "
        "reduction)",
    "Forze resistenti (FTR) e agenti (FTA) lungo la superficie a Fs minimo e bilancio di resistenza "
    "rispetto a Fs di progetto (analisi deficit/surplus di SSAP)":
        "Resisting (FTR) and driving (FTA) forces along the minimum-FS slip surface and resistance balance "
        "with respect to the design FS (SSAP deficit/surplus analysis)",
    "Fs min": "Min FS",
    "Peso W (kN/m)": "Weight W (kN/m)",
    "Area (m²/m)": "Area (m²/m)",
    "Lunghezza (m)": "Length (m)",
    "Prof. max (m)": "Max depth (m)",
    "Estensione X (m)": "X extent (m)",
    "Dimensioni della massa instabile per scenario": "Size of the sliding mass for each scenario",
    "Modello del pendio: stratigrafia (strati e lenti numerati come in SSAP, parametri caratteristici in legenda), falda e interventi":
        "Slope model: stratigraphy (layers and lenses numbered as in SSAP, characteristic parameters in the legend), groundwater and stabilisation works",
    "Modello del pendio: geometria degli strati, falda e interventi":
        "Slope model: layer geometry, groundwater and stabilisation works",
    "(scenari {s})": "(scenarios {s})",
    "Grafici di sintesi": "Summary charts",
})


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
EN.update({
    ' G = geosintetici (terre armate), tratteggio = risvolti.':
        ' G = geosynthetics (reinforced soil), dashed = wrap-arounds.',
    '{n} geosintetico (terra armata)':
        '{n} geosynthetic (reinforced soil)',
    '{n} geosintetici (terra armata)':
        '{n} geosynthetics (reinforced soil)',
    'geosintetici':
        'geosynthetics',
    'Geosintetici attraversati: numero di geosintetici il cui tratto principale è intersecato geometricamente dalla superficie a Fs minimo (controllo del programma, indipendente dalla tabella di interazione di SSAP).':
        'Geosynthetics crossed: number of geosynthetics whose main length is geometrically intersected by the minimum-FS surface (check made by this program, independent of the SSAP interaction table).',
    'Terre armate S{i}':
        'Reinforced soil S{i}',
    'S{i} – Terre armate: geosintetici e geogriglie':
        'S{i} – Reinforced soil: geosynthetics and geogrids',
    '{n} livelli di rinforzo, teste da Y = {y0} a {y1} m; resistenza di progetto complessiva ΣT = {t} kN/m':
        '{n} reinforcement layers, heads from Y = {y0} to {y1} m; total design strength ΣT = {t} kN/m',
    'procedura automatica di mobilizzazione della forza: {v}':
        'automatic force mobilisation procedure: {v}',
    'S{i} – geosintetici/geogriglie presenti nel modello':
        'S{i} – geosynthetics/geogrids in the model',
    "X, Y: testa del geosintetico sul paramento; L: lunghezza del rinforzo (orizzontale, verso l'interno del pendio); T: resistenza a trazione di progetto; fb: coefficiente di interazione suolo-rinforzo per lo sfilamento (pullout); fds: coefficiente di riduzione per lo scivolamento diretto (direct sliding); Lws, Lwd: lunghezze dei risvolti sinistro e destro; ω: coefficiente di riduzione di T per la resistenza al punzonamento della faccia del risvolto (Manuale SSAP, par. 2.4.4 e 3.4.4).":
        'X, Y: geosynthetic head on the facing; L: reinforcement length (horizontal, into the slope); T: design tensile strength; fb: soil-reinforcement interaction coefficient for pullout; fds: reduction coefficient for direct sliding; Lws, Lwd: left and right wrap-around lengths; ω: reduction coefficient of T for the punching resistance of the wrapped face (SSAP Manual, sect. 2.4.4 and 3.4.4).',
    'Controllo geometrico: la superficie a Fs minimo attraversa {n} geosintetici{elenco}.':
        'Geometric check: the minimum-FS surface crosses {n} geosynthetics{elenco}.',
    'S{i} – interazioni dei geosintetici con la superficie a Fs minimo (report SSAP)':
        'S{i} – interactions of the geosynthetics with the minimum-FS surface (SSAP report)',
    'Controllo geometrico: la superficie a Fs minimo non attraversa nessun geosintetico.':
        'Geometric check: the minimum-FS surface does not cross any geosynthetic.',
})


# sovraccarichi in superficie, aggiunte 2026-11-12
EN.update({
    ', sovraccarichi in superficie (Q)':
        ', surface surcharges (Q)',
    '; Q = sovraccarichi in superficie':
        '; Q = surface surcharges',
    '4.{sub} Sovraccarichi in superficie':
        '4.{sub} Surface surcharges',
    'Confronto dei sovraccarichi in superficie':
        'Comparison of surface surcharges',
    "q: intensità del carico distribuito (da q in X1 a q in X2, variazione lineare); α: inclinazione del carico rispetto all'orizzontale (90° = verticale); risultante: (q1 + q2)/2 × (X2 − X1) per metro di fronte.":
        'q: intensity of the distributed load (from q at X1 to q at X2, linear variation); α: load inclination from the horizontal (90° = vertical); resultant: (q1 + q2)/2 × (X2 − X1) per metre of slope width.',
    'Q{n}: {q} kPa da X = {x1} a {x2} m, α = {a}°':
        'Q{n}: {q} kPa from X = {x1} to {x2} m, α = {a}°',
    'Sovraccarichi S{i}':
        'Surcharges S{i}',
    'S{i} – Sovraccarichi in superficie':
        'S{i} – Surface surcharges',
    '{n} zone di carico; risultante complessiva {t} kN/m per metro di fronte.':
        '{n} loaded zones; total resultant {t} kN/m per metre of slope width.',
    'S{i} – sovraccarichi in superficie presenti nel modello':
        'S{i} – surface surcharges in the model',
    "X1, X2: estremi della zona di carico; q: carico distribuito agli estremi (kPa), con variazione lineare; α: inclinazione del carico rispetto all'orizzontale (90° = verticale); WsH, WsV: componenti orizzontale e verticale della forza unitaria agli estremi calcolate da SSAP (Manuale SSAP, par. 3.4.2).":
        'X1, X2: ends of the loaded zone; q: distributed load at the ends (kPa), varying linearly; α: load inclination from the horizontal (90° = vertical); WsH, WsV: horizontal and vertical components of the unit force at the ends computed by SSAP (SSAP Manual, sect. 3.4.2).',
    '{n} zona di carico; risultante complessiva {t} kN/m per metro di fronte.':
        '{n} loaded zone; total resultant {t} kN/m per metre of slope width.',
})

# Fs di riferimento dell'analisi deficit (non verifica NTC) e segno di Kv
EN.update({
    'Fs rif.':
        'Ref. FS',
    'Analisi deficit':
        'Deficit analysis',
    'Surplus':
        'Surplus',
    'Deficit':
        'Deficit',
    "Fs rif.: fattore di sicurezza di riferimento dell'analisi deficit/surplus di SSAP («FS progetto» nel report SSAP). Margine: surplus minimo (+) o deficit massimo (−) di resistenza fra le 10 superfici critiche rispetto a Fs rif., per metro di fronte. Come precisa il manuale di SSAP (par. 2.9), questa analisi non costituisce una verifica agli stati limite secondo EC7/NTC2018.":
        'Ref. FS: reference factor of safety of the SSAP deficit/surplus analysis (“FS progetto” in the SSAP report). Margin: minimum surplus (+) or maximum deficit (−) of resistance among the 10 critical surfaces with respect to Ref. FS, per metre of slope width. As stated in the SSAP manual (sect. 2.9), this analysis is not a limit-state verification according to EC7/NTC2018.',
    "Fattore di sicurezza minimo per scenario (LEM e SRM) e confronto con il Fs di riferimento dell'analisi deficit/surplus":
        'Minimum factor of safety per scenario (LEM and SRM) compared with the reference FS of the deficit/surplus analysis',
    'Forze resistenti (FTR) e agenti (FTA) lungo la superficie a Fs minimo e bilancio di resistenza rispetto al Fs di riferimento (analisi deficit/surplus di SSAP)':
        'Resisting (FTR) and driving (FTA) forces along the minimum-FS surface and resistance balance with respect to the reference FS (SSAP deficit/surplus analysis)',
    'S{i} – analisi del deficit/surplus di resistenza rispetto al Fs di riferimento = {fs}':
        'S{i} – resistance deficit/surplus analysis with respect to the reference FS = {fs}',
})

# riduzione NTC solo ammassi rocciosi e controllo mappe Fs / sup_min_SRM
EN.update({
    'Solo rocce':
        'Rock only',
    'ATTIVA (solo ammassi rocciosi)':
        'ON (rock masses only)',
    'Attiva (solo ammassi rocciosi)':
        'On (rock masses only)',
    "Negli scenari con riduzione NTC2018/EC7 «solo ammassi rocciosi» (opzione mantenuta per compatibilità con le versioni precedenti di SSAP) i terreni non sono ridotti; per gli ammassi rocciosi SSAP riduce i valori di c' e φ' equivalenti calcolati lungo la superficie (Manuale SSAP, p. 217).":
        "In the scenarios with NTC2018/EC7 reduction “rock masses only” (option kept for compatibility with earlier SSAP versions) soils are not reduced; for rock masses SSAP reduces the equivalent c' and φ' computed along the surface (SSAP Manual, p. 217).",
})

# forze interconcio (B2) e tutte le superfici generate da fregs.tmp (B1), aggiunte 2026-11-12
EN.update({
    'Superfici':
        'Surfaces',
    'Fs 10° perc.':
        'FS 10th perc.',
    'Fs mediano':
        'Median FS',
    'Fs < Fs rif.':
        'FS < ref. FS',
    'Bilancio min (kN/m)':
        'Min. balance (kN/m)',
    'Tutte le superfici generate da SSAP (file fregs.tmp)':
        'All surfaces generated by SSAP (fregs.tmp file)',
    'Il report di SSAP riporta solo le 10 superfici a Fs minimo; il file fregs.tmp contiene Fs e bilancio di resistenza (FTR − Fs rif. · FTA, come nella tabella deficit) di tutte le superfici generate. Bilancio negativo = deficit.':
        'The SSAP report lists only the 10 minimum-FS surfaces; the fregs.tmp file contains the FS and resistance balance (FTR − ref. FS · FTA, as in the deficit table) of all generated surfaces. Negative balance = deficit.',
    'Distribuzione cumulata dei Fs di tutte le superfici generate da SSAP in ciascuno scenario: la curva indica la percentuale di superfici con Fs minore o uguale al valore in ascissa':
        'Cumulative distribution of the FS of all surfaces generated by SSAP in each scenario: the curve gives the percentage of surfaces with FS lower than or equal to the abscissa value',
    'Verticali':
        'Verticals',
    'Linea di spinta fuori':
        'Thrust line outside',
    'E < 0 (trazione)':
        'E < 0 (tension)',
    'Controllo della soluzione sulla superficie a Fs minimo (forze interconcio)':
        'Check of the solution on the minimum-FS surface (interslice forces)',
    'ρ(x) = Fs / Fsv(x): rapporto fra il Fs globale e il Fs della verticale interconcio; secondo il manuale di SSAP (par. 2.10.2) dovrebbe restare minore di 1, ma il criterio può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo. Linea di spinta fuori: verticali in cui il punto di applicazione delle forze interconcio è fuori dalla massa scivolante. Percentuali riferite alle verticali interne della superficie.':
        'ρ(x) = FS / FSv(x): ratio between the global FS and the FS of the interslice vertical; according to the SSAP manual (sect. 2.10.2) it should stay below 1, but the criterion may be too strict in pseudo-static analyses or with reinforcement works. Thrust line outside: verticals where the point of application of the interslice forces lies outside the sliding mass. Percentages refer to the internal verticals of the surface.',
    'S{i} – superficie a Fs minimo con linea di spinta, forze interconcio E(x) e T(x) e coefficiente ρ(x) (tabella «Diagramma delle forze» di SSAP)':
        'S{i} – minimum-FS surface with thrust line, interslice forces E(x) and T(x) and coefficient ρ(x) (SSAP “Diagramma delle forze” table)',
    'ρ(x) massimo = {r}; ρ(x) > 1 su {k} verticali su {n} ({p}%).':
        'Maximum ρ(x) = {r}; ρ(x) > 1 on {k} of {n} verticals ({p}%).',
    'ρ(x) massimo = {r}: minore di 1 su tutte le verticali.':
        'Maximum ρ(x) = {r}: below 1 on all verticals.',
    'La linea di spinta esce dalla massa scivolante su {k} verticali.':
        'The thrust line falls outside the sliding mass on {k} verticals.',
    'La linea di spinta resta dentro la massa scivolante.':
        'The thrust line stays within the sliding mass.',
    'Forze interconcio di trazione (E < 0) su {k} verticali.':
        'Tensile interslice forces (E < 0) on {k} verticals.',
    'S{i} – superfici generate da SSAP con Fs inferiore al Fs di riferimento (file fregs.tmp), colorate per Fs':
        'S{i} – surfaces generated by SSAP with FS below the reference FS (fregs.tmp file), coloured by FS',
})


# B3 mappa del Fs locale ridisegnata e mappe ΔFs, aggiunte 2026-11-13
EN.update({
    'Mappe del Fs locale a confronto: differenza cella per cella fra la mappa dello scenario e quella del riferimento S{r} («{ref}»), calcolata sui dati delle mappe di SSAP (fsmap_final.tmp). In rosso le zone in cui il Fs locale è minore che nel riferimento, in blu quelle in cui è maggiore; i valori sopra 10 sono limitati a 10 come nella scala di SSAP. Il confronto è possibile solo fra mappe dello stesso tipo, con lo stesso quantile e sulla stessa griglia.':
        'Local FS maps compared: cell-by-cell difference between the map of each scenario and that of the reference S{r} («{ref}»), computed from the SSAP map data (fsmap_final.tmp). Red marks zones where the local FS is lower than in the reference, blue where it is higher; values above 10 are capped at 10 as in the SSAP scale. The comparison is only possible between maps of the same type, with the same quantile and on the same grid.',
    'Mappa ΔFs S{i}':
        'ΔFS map S{i}',
    'S{i} − S{r}: differenza del Fs locale':
        'S{i} − S{r}: local FS difference',
    'S{i} – differenza del Fs locale rispetto al riferimento S{r} ({tipo}, quantile {q})':
        'S{i} – local FS difference with respect to the reference S{r} ({tipo}, quantile {q})',
    'S{i} – {label}: mappa ΔFs non calcolata ({motivo}).':
        'S{i} – {label}: ΔFS map not computed ({motivo}).',
    'Mappa Fs locale S{i}':
        'Local FS map S{i}',
    'S{i} – mappa {tipo} locale ridisegnata dai dati di SSAP (fsmap_final.tmp; ultima mappa calcolata: {metodo}, quantile {q}; scala e colori di SSAP, schiariti)':
        'S{i} – local {tipo} map redrawn from SSAP data (fsmap_final.tmp; last map computed: {metodo}, quantile {q}; SSAP scale and colours, lightened)',
    'del Fs':
        'FS',
})

# scala delle mappe ΔFs: comune / adattata / entrambe, aggiunte 2026-11-16
EN.update({
    'Scala dei colori adattata a ciascuna mappa (±98° percentile delle differenze): i colori di mappe diverse non sono confrontabili fra loro; leggere sempre il valore della scala.':
        'Colour scale fitted to each map (±98th percentile of the differences): colours of different maps are not comparable with each other; always read the scale value.',
    'Scala dei colori comune a tutte le mappe, ±{l}: lo stesso colore indica la stessa differenza di Fs locale in tutti gli scenari.':
        'Colour scale common to all maps, ±{l}: the same colour means the same local FS difference in all scenarios.',
    'Per ogni scenario sono riportate due mappe: con la scala comune a tutte le mappe (±{l}), per confrontare gli scenari fra loro, e con la scala adattata alla singola mappa, che mette in evidenza le differenze minori.':
        'Two maps are given for each scenario: with the scale common to all maps (±{l}), to compare the scenarios with each other, and with the scale fitted to the single map, which highlights the smaller differences.',
    'scala comune':
        'common scale',
    'scala adattata alla mappa':
        'scale fitted to the map',
})

# mappa del Fs locale a curve iso-Fs, aggiunte 2026-11-16
EN.update({
    'S{i} – mappa {tipo} locale a curve di livello, dai dati di SSAP (fsmap_final.tmp; {metodo}, quantile {q}; curve ai valori fissi {liv}, uguali in tutti gli scenari)':
        'S{i} – local {tipo} map with contour lines, from SSAP data (fsmap_final.tmp; {metodo}, quantile {q}; contours at the fixed values {liv}, the same in all scenarios)',
})

# mappe ΔFs: quantile e numero di superfici per cella (rumore), aggiunte 2026-11-16
EN.update({
    'Che cosa rappresenta il valore di una cella. Ogni cella della mappa di SSAP riassume tutti i valori di Fs locale registrati nella cella dalle superfici generate che la attraversano (nella mappa LEM ogni superficie porta il proprio Fs globale). SSAP rappresenta il quantile {q} di questi valori, cioè il valore sotto il quale cade una frazione {q} dei valori registrati nella cella ({qp} su 100; Manuale SSAP, p. 228): con il quantile {q} il valore della cella è vicino al più basso dei valori registrati.':
        'What the value of a cell represents. Each cell of the SSAP map summarises all the local FS values recorded in the cell by the generated surfaces that cross it (in the LEM map each surface carries its own global FS). SSAP plots the {q} quantile of these values, i.e. the value below which {qp}% of the values recorded in the cell fall (SSAP manual, p. 228): with the {q} quantile the value of the cell is close to the lowest of the recorded values.',
    "Numero di superfici per cella e rumore della ricerca casuale. Il numero di valori registrati in una cella dipende da quante superfici generate la attraversano e cambia molto da zona a zona: è alto vicino alla zona critica, dove la ricerca di SSAP concentra le superfici, e basso in profondità e ai margini della zona esplorata, dove una cella può essere attraversata da poche superfici o da una sola. Con pochi valori il quantile coincide di fatto con il valore più basso fra quelli registrati, e questo valore tende a scendere quando le superfici che attraversano la cella aumentano. Poiché la ricerca delle superfici è casuale e in ogni scenario si concentra attorno alla zona critica di quello scenario, la stessa cella può essere attraversata da un numero di superfici molto diverso nei due scenari. Ne derivano due effetti, indipendenti dalle modifiche fra gli scenari: dove lo scenario ha molte più superfici del riferimento la differenza tende a essere negativa (rossa); dove entrambe le mappe hanno poche superfici la differenza può cambiare segno da una cella all'altra (rumore). Le differenze estese e vicine alla modifica introdotta o alle superfici a Fs minimo sono quelle che si leggono con maggiore sicurezza.":
        "Number of surfaces per cell and noise of the random search. The number of values recorded in a cell depends on how many generated surfaces cross it and varies widely from zone to zone: it is high near the critical zone, where the SSAP search concentrates the surfaces, and low at depth and at the edges of the explored zone, where a cell may be crossed by few surfaces or by only one. With few values the quantile in practice coincides with the lowest of the recorded values, and this value tends to decrease as the number of surfaces crossing the cell increases. Since the search for surfaces is random and in each scenario concentrates around that scenario's critical zone, the same cell may be crossed by a very different number of surfaces in the two scenarios. This produces two effects that do not depend on the changes between the scenarios: where the scenario has many more surfaces than the reference the difference tends to be negative (red); where both maps have few surfaces the difference may change sign from one cell to the next (noise). Differences that are extensive and close to the change introduced or to the minimum-FS surfaces are the ones that can be read with the greatest confidence.",
})

# mappa ΔFs filtrata per numero di campioni per cella (fsmap.tmp), aggiunte 2026-11-17
EN.update({
    "Mappe ΔFs filtrate. Per ogni scenario è riportata anche la mappa ΔFs limitata alle celle con almeno {n} campioni in entrambe le mappe, cioè alle celle attraversate da un numero sufficiente di superfici generate; le altre celle restano senza colore. Il numero di campioni di una cella è il numero di valori registrati da SSAP nel file fsmap.tmp che cadono nella cella (elaborazione dello Scenario Manager: il contenuto del file non è documentato nel manuale di SSAP). La soglia di {n} campioni è scelta dall'utente e non viene da SSAP: il filtro riduce il rumore della ricerca casuale ma non lo elimina, e lascia fuori una parte del pendio. La scala dei colori è la stessa della mappa completa.":
        'Filtered ΔFS maps. For each scenario the ΔFS map restricted to the cells with at least {n} samples in both maps is also given, i.e. to the cells crossed by a sufficient number of generated surfaces; the other cells are left uncoloured. The number of samples of a cell is the number of values recorded by SSAP in the file fsmap.tmp that fall in the cell (processing by the Scenario Manager: the content of the file is not documented in the SSAP manual). The threshold of {n} samples is chosen by the user and does not come from SSAP: the filter reduces the noise of the random search but does not remove it, and leaves out part of the slope. The colour scale is the same as that of the full map.',
    'S{i} – {label}: mappa ΔFs filtrata non calcolata ({motivo}).':
        'S{i} – {label}: filtered ΔFS map not computed ({motivo}).',
    'Campioni per cella S{i} (fsmap.tmp)':
        'Samples per cell S{i} (fsmap.tmp)',
    'Con meno di {n} campioni in almeno una mappa (escluse dalla mappa filtrata)':
        'With fewer than {n} samples in at least one map (excluded from the filtered map)',
    'S{i} − S{r}: differenza del Fs locale, celle con almeno {n} campioni':
        'S{i} − S{r}: local FS difference, cells with at least {n} samples',
    'solo celle con almeno {n} campioni in entrambe le mappe':
        'only cells with at least {n} samples in both maps',
})
