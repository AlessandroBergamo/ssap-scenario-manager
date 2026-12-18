"""Traduzioni inglesi comuni: etichette del parser, frasi di confronto, grafici, export.

EN: frase italiana del programma -> inglese (usato da tr()).
EN_VALUES: testo scritto da SSAP nel report -> inglese (usato da tv(), confronto senza maiuscole/minuscole).
"""

EN = {
    # ---------------------------------------------------------------- etichette tabelle (ssap_parser)
    "φ' (°)": "φ' (°)", "c' (kPa)": "c' (kPa)", "Cu (kPa)": "Cu (kPa)", "γ (kN/m³)": "γ (kN/m³)",
    "γsat (kN/m³)": "γsat (kN/m³)", "σci (MPa)": "σci (MPa)",
    "τ agente (kPa)": "Acting τ (kPa)",
    "T agente (kN/m)": "Acting T (kN/m)",
    "τ resistente (kPa)": "Resisting τ (kPa)",
    "T resistente (kN/m)": "Resisting T (kN/m)",
    "τ resistenza (kPa)": "Shear strength τ (kPa)",
    "φ' eq. (°)": "Equivalent φ' (°)",
    "c' eq. (kPa)": "Equivalent c' (kPa)",
    "N.": "No.",
    "X testa (m)": "Head X (m)",
    "Y testa (m)": "Head Y (m)",
    "T prog. (kN/m)": "Design T (kN/m)",
    "L cementata (%)": "Grouted length (%)",
    "da X1 (m)": "From X1 (m)",
    "a X2 (m)": "To X2 (m)",
    "α mob. (-)": "Mobilisation α (-)",
    "Strato": "Layer",
    "Ponti di roccia (%)": "Rock bridges (%)",
    "Reazione mobilitata Fpmob*": "Mobilised reaction Fpmob*",
    "Spinta sui pali Qzmax*": "Thrust on piles Qzmax*",
    "Spinta sui pali Qzmin*": "Thrust on piles Qzmin*",
    "Alpha mobilitato alphaM*": "Mobilised alpha alphaM*",
    "Fattore di sicurezza delle superfici": "Factor of safety of the surfaces",
    "Mappa Fs locale – metodo LEM (Borselli 2018)": "Local FS map – LEM method (Borselli 2018)",
    "Mappa Fs locale – metodo qFEM": "Local FS map – qFEM method",
    "Mappa Fs locale – metodo p-qFEM": "Local FS map – p-qFEM method",
    "Mappa OSR (Over Stress Ratio)": "OSR map (Over Stress Ratio)",

    # ---------------------------------------------------------------- chiavi calc_params
    "File modello (.mod)": "Model file (.mod)",
    "Motore di ricerca": "Search engine",
    "Metodo di calcolo": "Calculation method",
    "Esplorazione (λ0, Fs0)": "Exploration (λ0, FS0)",
    "Superfici generate": "Generated surfaces",
    "Filtraggio superfici": "Surface filtering",
    "Lungh. media segmenti (m)": "Mean segment length (m)",
    "Intervallo inizio (Xmin..Xmax)": "Start range (Xmin..Xmax)",
    "Intervallo termine (Xmin..Xmax)": "End range (Xmin..Xmax)",
    "Ymin considerato": "Ymin considered",
    "Riduzione NTC2018/EC7": "NTC2018/EC7 reduction",
    "Fs di progetto": "Design FS",
    "ATTIVA": "ON",
    "NON ATTIVA": "OFF",

    # ---------------------------------------------------------------- chiavi water_params
    "Superficie piezometrica": "Piezometric surface",
    "Multifalda": "Multiple water tables",
    "Strati esclusi da acquifero": "Layers excluded from aquifer",
    "Escl. sovraccarico pendio sommerso": "Excl. submerged slope surcharge",
    "Tension crack riempito d'acqua": "Water-filled tension crack",
    "Peso unitario fluido (kN/m³)": "Fluid unit weight (kN/m³)",
    "Dissipazione: coefficiente A": "Dissipation: coefficient A",
    "Dissipazione: coefficiente K": "Dissipation: coefficient K",
    "Pressione minima Uo,min (kPa)": "Minimum pressure Uo,min (kPa)",
    "Coeff. di sovrapressione": "Overpressure coefficient",
    "Dissipazione limitata a press. idrostatica": "Dissipation limited to hydrostatic pressure",
    "Effetto di filtrazione": "Seepage effect",
    "Metodo di filtrazione": "Seepage method",
    "assente": "absent",
    "nessuno": "none",
    "{n} punti, Y {a}…{b} m": "{n} points, Y {a}…{b} m",

    # ---------------------------------------------------------------- chiavi reinf_params
    "Palificate (n.)": "Pile rows (no.)",
    "Tiranti/ancoraggi (n.)": "Anchors (no.)",
    "Tiranti: tipo": "Anchors: type",
    "Tiranti: distribuzione forza resistente": "Anchors: resisting force distribution",
    "Tiranti: mobilizzazione automatica": "Anchors: automatic mobilisation",
    "Tiranti: lunghezza L (m)": "Anchors: length L (m)",
    "Tiranti: inclinazione β (°)": "Anchors: inclination β (°)",
    "Tiranti: tensione di progetto T (kN/m)": "Anchors: design tension T (kN/m)",
    "Tiranti: somma T (kN/m)": "Anchors: total T (kN/m)",
    "Reti in aderenza (n.)": "Wire meshes (no.)",
    "Reti: estensione totale in X (m)": "Meshes: total extent in X (m)",
    "Reti: resistenza a trazione Tr (kN/m)": "Meshes: tensile strength Tr (kN/m)",
    "Reti: coeff. di mobilizzazione α": "Meshes: mobilisation coeff. α",
    "Interazione sup. Fs min – palificate": "Min-FS surface interaction – piles",
    "Interazione sup. Fs min – tiranti": "Min-FS surface interaction – anchors",
    "Interazione sup. Fs min – reti": "Min-FS surface interaction – meshes",
    "sì": "yes",
    "no": "no",

    # ---------------------------------------------------------------- avvisi del parser
    "fluid_map_local.pdf non corrisponde a questa analisi (Fs diverso): ignorata":
        "fluid_map_local.pdf does not match this analysis (different FS): ignored",
    "Mappa pressioni fluidi non letta: {exc}": "Fluid pressure map not read: {exc}",
    "fluidmap.gnuplot.plt: origine e passo della griglia non trovati":
        "fluidmap.gnuplot.plt: grid origin and spacing not found",
    "Dati della mappa pressioni fluidi non letti: {exc}": "Fluid pressure map data not read: {exc}",
    "Tabella parametri geomeccanici non trovata": "Geomechanical parameter table not found",
    "Fs SRM non letto dalle mappe: {exc}": "SRM FS not read from the maps: {exc}",
    "Tabella dei tiranti/ancoraggi non letta": "Anchor table not read",
    "Tabella delle reti in aderenza (wiremesh) non letta": "Wire mesh table not read",
    "Punti palificata non letti ({file}): {exc}": "Pile points not read ({file}): {exc}",
    "Nessuna superficie di scivolamento trovata nel report": "No slip surface found in the report",
    "Geometria del pendio non trovata nel report": "Slope geometry not found in the report",
    "Nessun report SSAP (.txt) trovato in {folder}": "No SSAP report (.txt) found in {folder}",

    # ---------------------------------------------------------------- compare.py
    "Falda – {k}: {a} → {b}": "Groundwater – {k}: {a} → {b}",
    "Strato {st} – {par}: {a} → {b}": "Layer {st} – {par}: {a} → {b}",
    "Interventi – tiranti/ancoraggi aggiunti: {n}": "Stabilisation works – anchors added: {n}",
    "Interventi – tiranti/ancoraggi eliminati: {n}": "Stabilisation works – anchors removed: {n}",
    "Interventi – reti in aderenza aggiunte: {n}": "Stabilisation works – wire meshes added: {n}",
    "Interventi – reti in aderenza eliminate: {n}": "Stabilisation works – wire meshes removed: {n}",
    "Interventi – {k}: {a} → {b}": "Stabilisation works – {k}: {a} → {b}",
    "Interventi – posizione o caratteristiche dei singoli tiranti modificate":
        "Stabilisation works – position or properties of individual anchors changed",
    "Interventi – posizione o caratteristiche delle singole reti modificate":
        "Stabilisation works – position or properties of individual meshes changed",
    "Discontinuità JRC (Barton-Bandis) modificate: {a} → {b} famiglie":
        "JRC discontinuities (Barton-Bandis) changed: {a} → {b} sets",
    "Geometria del pendio (superfici degli strati) modificata": "Slope geometry (layer boundaries) changed",
    "Superficie piezometrica (falda) modificata": "Piezometric surface (groundwater) changed",
    "le palificate": "the piles",
    "i tiranti": "the anchors",
    "le reti in aderenza": "the wire meshes",
    "interagisce con {elenco}": "interacts with {elenco}",
    "Nello scenario «{nome}» (Fs = {fs}) la superficie a Fs minimo ":
        "In scenario «{nome}» (FS = {fs}) the minimum-FS slip surface ",
    "L'effetto di filtrazione della falda è attivo negli scenari {nomi}; "
    "gli altri scenari con falda non lo considerano.":
        "The groundwater seepage effect is active in scenarios {nomi}; "
        "the other scenarios with groundwater do not consider it.",
    "A parità di tutti gli altri dati, l'effetto di filtrazione porta Fs da "
    "{fs1} («{n1}») a {fs2} («{n2}»), con una variazione del {d}%.":
        "With all other data unchanged, the seepage effect changes FS from "
        "{fs1} («{n1}») to {fs2} («{n2}»), a variation of {d}%.",
    "In tutti gli scenari è attivo l'effetto di filtrazione della falda.":
        "The groundwater seepage effect is active in all scenarios.",
    "La superficie critica interessa terreni in falda (pressione dei pori U > 0) negli scenari: ":
        "The critical surface crosses saturated soil (pore pressure U > 0) in scenarios: ",
    "In tutti gli scenari la pressione dei pori alla base dei conci della superficie "
    "a Fs minimo è nulla (U = 0).":
        "In all scenarios the pore pressure at the base of the slices of the minimum-FS "
        "surface is zero (U = 0).",
    "Il fattore di sicurezza minimo più basso si ottiene nello scenario «{n1}» "
    "(Fs = {fs1}), il più alto nello scenario «{n2}» (Fs = {fs2}).":
        "The lowest minimum factor of safety is obtained in scenario «{n1}» "
        "(FS = {fs1}), the highest in scenario «{n2}» (FS = {fs2}).",
    "La variazione massima fra gli scenari è pari al {p}% del valore minimo.":
        "The maximum variation between scenarios is {p}% of the minimum value.",
    "Gli scenari con Fs inferiore al valore di progetto sono: ":
        "Scenarios with FS below the design value: ",
    "In tutti gli scenari il fattore di sicurezza minimo risulta superiore "
    "al valore di progetto.":
        "In all scenarios the minimum factor of safety is higher than the design value.",
    "I valori di Fs ottenuti con il metodo SRM differiscono da quelli LEM "
    "al massimo del {p}%.":
        "FS values obtained with the SRM method differ from the LEM values by at most {p}%.",

    # ---------------------------------------------------------------- charts.py
    "Geometria strati": "Layer geometry",
    "Falda": "Water table",
    "Superficie Fs min = {fs}": "Min FS surface = {fs}",
    "Fs (10 superfici critiche)": "FS (10 critical surfaces)",
    "Superficie Fs min SRM": "SRM min FS surface",
    "Tirante (tratto libero)": "Anchor (free length)",
    "Tirante (tratto cementato)": "Anchor (grouted length)",
    "Rete in aderenza (wiremesh)": "Anchored wire mesh",
    "Confronto superfici a Fs minimo": "Comparison of minimum-FS surfaces",
    "Fs min (LEM)": "Min FS (LEM)",
    "Fs min (SRM)": "Min FS (SRM)",
    "Fs progetto = {fs}": "Design FS = {fs}",
    "Fattore di sicurezza": "Factor of safety",
    "Fs": "FS",
    "Fattore di sicurezza minimo per scenario": "Minimum factor of safety per scenario",
    "Dispersione dei Fs delle 10 superfici critiche": "Scatter of the FS of the 10 critical surfaces",
    "Fs locale qFEM lungo la superficie critica": "Local qFEM FS along the critical surface",
    "Fs locale p-qPATH lungo la superficie critica": "Local p-qPATH FS along the critical surface",
    "Fs locale": "Local FS",
    "Sforzi di taglio lungo la superficie critica – {nome}": "Shear stresses along the critical surface – {nome}",
    "Strato {n} – inviluppo di rottura": "Layer {n} – failure envelope",
    "φ' equivalente (°)": "Equivalent φ' (°)",
    "Strato {n} – φ' equivalente": "Layer {n} – equivalent φ'",
    "lo scenario «{nome}» non ha la mappa delle pressioni dei fluidi (fluidmap_final.tmp)":
        "scenario «{nome}» has no fluid pressure map (fluidmap_final.tmp)",
    "Pressioni dei fluidi – {nome}": "Fluid pressures – {nome}",
    " (uguale a una precedente)": " (same as a previous one)",
    "Superfici piezometriche a confronto": "Piezometric surfaces compared",
    "Pressione dei pori alla base dei conci lungo la superficie critica":
        "Pore pressure at the base of the slices along the critical surface",
    "Superfici generate ({n})": "Generated surfaces ({n})",
    "Inviluppo superiore (quantile 0.999)": "Upper envelope (0.999 quantile)",
    "Inviluppo inferiore": "Lower envelope",
    "H, profondità dalla testa del palo (m)": "H, depth below pile head (m)",
    "Intersezioni superfici generate – palificata ({n} punti)":
        "Generated surface – pile intersections ({n} points)",
    "Inviluppo SSAP (superiore; inferiore per Fs)": "SSAP envelope (upper; lower for FS)",
    " – inviluppo inferiore": " – lower envelope",
    " – inviluppo superiore": " – upper envelope",
    "Palificata": "Pile row",

    # ---------------------------------------------------------------- pdf_export.py
    "Errore di Word": "Word error",
    "Word non ha prodotto: ": "Word did not produce: ",
    "LibreOffice non trovato": "LibreOffice not found",
    "RTF non creato: {exc}": "RTF not created: {exc}",
    "{fmt} non creato: {exc}": "{fmt} not created: {exc}",
    "{fmt} creato con LibreOffice: aprire il Word e premere F9 per aggiornare il sommario.":
        "{fmt} created with LibreOffice: open the Word file and press F9 to update the table of contents.",
}

EN_VALUES = {
    # stati scritti da SSAP
    "ATTIVATO": "ENABLED", "ATTIVATA": "ENABLED", "ATTIVA": "ENABLED",
    "NON ATTIVATO": "DISABLED", "NON ATTIVATA": "DISABLED", "NON ATTIVA": "DISABLED",
    "DISATTIVATO": "DISABLED", "DISATTIVATA": "DISABLED", "DISATTIVA": "DISABLED",
    "Attivata": "Enabled", "Disattivata": "Disabled",
    "Passivi": "Passive", "Attivi": "Active",
    "Trapezoidale": "Trapezoidal", "Uniforme": "Uniform", "Triangolare": "Triangular",
    "A (rapido)": "A (fast)", "B (accurato)": "B (accurate)", "B (lento)": "B (slow)",
    "SURPLUS di RESISTENZA!": "RESISTANCE SURPLUS!",
    "DEFICIT di RESISTENZA!": "RESISTANCE DEFICIT!",
    "nessuno": "none",
    # messaggi di interazione (testo come prodotto da _parse_interaction / _parse_piles)
    "Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Tiranti e/o Chiodi":
        "No intersection or interaction between the minimum-FS surface and the anchor/nail system",
    "Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema Wiremesh. Oppure, sistema "
    "wiremesh + Tiranti messo in crisi da eccesso di resistenza rete rispetto a resistenza tiranti. In questo "
    "caso ridurre il coefficiente di mobilizzazione massima della resistenza delle rete":
        "No intersection or interaction between the minimum-FS surface and the wire mesh system. Alternatively, "
        "the wire mesh + anchor system fails because the mesh strength exceeds the anchor strength. In this "
        "case reduce the maximum mobilisation coefficient of the mesh strength",
    "NESSUNA INTERSEZIONE VALIDA CON LA SUPERFICIE di FS minimo":
        "No valid intersection with the minimum-FS surface",
    # voci dei risultati delle palificate (etichette del report SSAP)
    "Coordinata X Testa (m)": "Head X coordinate (m)",
    "Coordinata Y Testa (m)": "Head Y coordinate (m)",
    "Lunghezza pali L (m)*": "Pile length L (m)*",
    "Diametro pali D(m)": "Pile diameter D (m)",
    "Interasse tra pali D1(m)": "Pile spacing D1 (m)",
    "Lunghezza apertura tra pali D2(m)": "Clear opening between piles D2 (m)",
    "Fattore riduttivo resistenza palificata (NTC 2018)": "Pile row resistance reduction factor (NTC 2018)",
    "Massima % mobilizzazione di resistenza teorica plasticizzazione Suolo-Palo":
        "Maximum % mobilisation of theoretical soil-pile plastic resistance",
    "PROFONDITA' SUPERFICIE DI SCORRIMENTO H (m)": "Slip surface depth H (m)",
    "PENDENZA LOCALE INTERSEZIONE SUP. SCORRIMENTO-PALO alpha (gradi)":
        "Local slope at slip surface-pile intersection alpha (degrees)",
    "Procedura calcolo automatico forza mobilitata su palificata":
        "Automatic calculation of mobilised force on pile row",
    "CRITERIO DI SPINTA ASSUNTO": "Thrust criterion adopted",
    "MODELLO DI CALCOLO UTILIZZATO": "Calculation model used",
    "Minima tra mobilizzazione massima assunta e spinta E(x) reale":
        "Minimum between assumed maximum mobilisation and actual thrust E(x)",
    "FORZA UNITARIA SU PALO (Massima teorica) LOCALIZZATA ALLA TESTA PALO qz0 (kN/m)":
        "Unit force on pile (theoretical maximum) at pile head qz0 (kN/m)",
    "FORZA UNITARIA su PALO (Massima teorica) LOCALIZZATA ALLA BASE SUP. SCORRIMENTO qzmax (kN/m)":
        "Unit force on pile (theoretical maximum) at slip surface level qzmax (kN/m)",
    "FORZA REAZIONE TOTALE UNITARIA (massima teorica per fronte larghezza 1 m) SU PALIFICATA Fp (kN/m)":
        "Total unit reaction on pile row (theoretical maximum per 1 m width) Fp (kN/m)",
    "FORZA REAZIONE TOTALE UNITARIA (Mobilizzata per fronte larghezza 1 m) SU PALIFICATA Fpm (kN/m)":
        "Total unit reaction on pile row (mobilised per 1 m width) Fpm (kN/m)",
    "COEFFICIENTE DI MOBILIZZAZIONE TOTALE CALCOLATO E APPLICATO alphaM (-)":
        "Total mobilisation coefficient calculated and applied alphaM (-)",
    "FORZA UNITARIA SU PALO (mobilizzata) LOCALIZZATA ALLA TESTA PALO qz0m (kN/m)":
        "Unit force on pile (mobilised) at pile head qz0m (kN/m)",
    "FORZA UNITARIA SU PALO (mobilizzata) LOCALIZZATA ALLA BASE SUP SCORRIMENTO qzmaxm (kN/m)":
        "Unit force on pile (mobilised) at slip surface level qzmaxm (kN/m)",
    "SFORZO DI TAGLIO (Mobilizzato Stimato) SU PALO LOCALIZZATO SU SUP. SCORRIMENTO TAUpm (kPa)":
        "Shear stress on pile (estimated mobilised) at slip surface TAUpm (kPa)",
    # legenda della tabella interazioni tiranti (Manuale SSAP)
    "Numero Tirante": "Anchor number",
    "Progressiva intersezione tra Tirante e sup. di scivolamento": "X of anchor-slip surface intersection",
    "Quota intersezione tra Tirante e sup. di scivolamento": "Y of anchor-slip surface intersection",
    "Tipo tirante 1=PASSIVO , 2=ATTIVO": "Anchor type 1=PASSIVE, 2=ACTIVE",
    "Tensione di Progetto **": "Design tension **",
    "Tensione di Progetto": "Design tension",
    "Reazione Mobilitata - componente Orizzontale": "Mobilised reaction - horizontal component",
    "Reazione Mobilitata - componente Verticale": "Mobilised reaction - vertical component",
    "Deficit massimo di forze lungo la sup di scivolamento, calcolata per arrivare a un FS=2.0, senza rinforzi *":
        "Maximum force deficit along the slip surface to reach FS=2.0, without reinforcement *",
    "Angolo pendenza locale superficie scivolamento nel punto di intersezione":
        "Local slip surface inclination at the intersection",
    "Angolo Tirante": "Anchor angle",
    "Coefficiente distribuzione trazione lungo fondazione": "Tension distribution coefficient along the bond length",
    "Coefficiente mobilizzazione tensione nominale di progetto": "Mobilisation coefficient of the nominal design tension",
}

# modello del pendio e grafici di sintesi fra scenari
EN.update({
    "Surplus (+) / deficit (−) di resistenza": "Resistance surplus (+) / deficit (−)",
    "Dati di input modificati rispetto allo scenario di riferimento":
        "Input data changed with respect to the reference scenario",
    "Variazione di Fs rispetto al riferimento (%)": "FS change with respect to the reference (%)",
    "Forza (kN/m)": "Force (kN/m)",
    "Forze totali lungo la superficie a Fs minimo": "Total forces along the minimum-FS slip surface",
    "nessuno scenario contiene l'analisi deficit/surplus di resistenza":
        "no scenario contains the resistance deficit/surplus analysis",
    "FTR – forza resistente": "FTR – resisting force",
    "FTA – forza agente": "FTA – driving force",
    "nessuna superficie di scivolamento disponibile": "no slip surface available",
    "riferimento": "reference",
    "rif.": "ref.",
    "Variazione del fattore di sicurezza rispetto a «{s}»": "Change in factor of safety with respect to «{s}»",
    "Modello del pendio – {s}": "Slope model – {s}",
    "Modello del pendio": "Slope model",
    "rispetto a Fs progetto = {fs}": "with respect to design FS = {fs}",
    "Fs LEM": "FS LEM",
    "Fs SRM": "FS SRM",
    # categorie della matrice delle variazioni
    "Ricerca e calcolo": "Search and calculation",
    "Sisma (Kh, Kv)": "Seismic (Kh, Kv)",
    "Riduzione NTC": "NTC reduction",
    "Parametri geotecnici": "Geotechnical parameters",
    "Geometria": "Geometry",
    "Falda e acquiferi": "Groundwater and aquifers",
    "Interventi": "Stabilisation works",
    # dimensioni della massa instabile
    "Peso della massa instabile": "Weight of the sliding mass",
    "Area della massa instabile": "Area of the sliding mass",
    "Lunghezza della superficie": "Slip surface length",
    "Profondità massima": "Maximum depth",
    "W (kN/m)": "W (kN/m)",
    "A (m²/m)": "A (m²/m)",
    "L (m)": "L (m)",
    "D (m)": "D (m)",
})

# stratigrafia del modello
EN.update({
    "Strato {n}": "Layer {n}",
    "(lente)": "(lens)",
    "terreno": "soil",
    "terreno coesivo": "cohesive soil",
    "ammasso roccioso": "rock mass",
    "elemento rigido": "rigid element",
    "materiale": "material",
})


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
EN.update({
    'Geosintetici: coeff. di punzonamento del risvolto ω':
        'Geosynthetics: wrap-around punching coeff. ω',
    'Tabella dei geosintetici (terre armate) non letta':
        'Geosynthetic (reinforced soil) table not read',
    'Terre armate: geosintetici (n.)':
        'Reinforced soil: geosynthetics (no.)',
    'Geosintetici: mobilizzazione automatica':
        'Geosynthetics: automatic mobilisation',
    'Geosintetici: quote Y delle teste (m)':
        'Geosynthetics: head elevations Y (m)',
    'Geosintetici: lunghezza L (m)':
        'Geosynthetics: length L (m)',
    'Geosintetici: resistenza di progetto T (kN/m)':
        'Geosynthetics: design strength T (kN/m)',
    'Geosintetici: somma T (kN/m)':
        'Geosynthetics: sum of T (kN/m)',
    'Geosintetici: coeff. di interazione fb':
        'Geosynthetics: interaction coeff. fb',
    'Geosintetici: coeff. direct sliding fds':
        'Geosynthetics: direct sliding coeff. fds',
    'Geosintetici: risvolto sinistro Lws (m)':
        'Geosynthetics: left wrap-around Lws (m)',
    'Geosintetici: risvolto destro Lwd (m)':
        'Geosynthetics: right wrap-around Lwd (m)',
    'Interazione sup. Fs min – geosintetici':
        'Min-FS surface interaction – geosynthetics',
    'Interazione: geosintetici attraversati dalla sup. Fs min (n.)':
        'Interaction: geosynthetics crossed by the min-FS surface (no.)',
    'Geosintetico/geogriglia (terra armata)':
        'Geosynthetic/geogrid (reinforced soil)',
    'Risvolto del geosintetico':
        'Geosynthetic wrap-around',
    'Interventi – geosintetici (terre armate) aggiunti: {n}':
        'Stabilisation works – geosynthetics (reinforced soil) added: {n}',
    'Interventi – geosintetici (terre armate) eliminati: {n}':
        'Stabilisation works – geosynthetics (reinforced soil) removed: {n}',
    'Interventi – posizione o caratteristiche dei singoli geosintetici modificate':
        'Stabilisation works – position or properties of individual geosynthetics changed',
    'i geosintetici delle terre armate':
        'the reinforced-soil geosynthetics',
})


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
EN_VALUES.update({
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Geogriglie/Geosintetici':
        'No intersection or interaction between the minimum-FS surface and the geogrid/geosynthetic system',
})


# sovraccarichi in superficie, aggiunte 2026-11-12
EN.update({
    'q in X1 (kPa)':
        'q at X1 (kPa)',
    'q in X2 (kPa)':
        'q at X2 (kPa)',
    'Sovraccarichi (n.)':
        'Surcharges (no.)',
    'Sovraccarichi: tratti X1–X2 (m)':
        'Surcharges: X1–X2 ranges (m)',
    'Sovraccarichi: intensità q (kPa)':
        'Surcharges: intensity q (kPa)',
    'Sovraccarichi: inclinazione α (°)':
        'Surcharges: inclination α (°)',
    'Sovraccarichi: risultante complessiva (kN/m)':
        'Surcharges: total resultant (kN/m)',
    'Tabella dei sovraccarichi non letta':
        'Surcharge table not read',
    'Sovraccarico in superficie':
        'Surface surcharge',
    'Sovraccarichi aggiunti: {n}':
        'Surcharges added: {n}',
    'Sovraccarichi eliminati: {n}':
        'Surcharges removed: {n}',
    'Sovraccarichi – {k}: {a} → {b}':
        'Surcharges – {k}: {a} → {b}',
    'Sovraccarichi – posizione o distribuzione dei singoli carichi modificate':
        'Surcharges – position or distribution of individual loads changed',
    'Sovraccarichi':
        'Surcharges',
})

# Fs di riferimento dell'analisi deficit (non verifica NTC) e segno di Kv
EN.update({
    'Fs di riferimento (analisi deficit)':
        'Reference FS (deficit analysis)',
    'Fs rif. deficit = {fs}':
        'Deficit ref. FS = {fs}',
    'rispetto a Fs rif. = {fs}':
        'with respect to ref. FS = {fs}',
    "Gli scenari con Fs inferiore al Fs di riferimento dell'analisi deficit/surplus sono: ":
        'Scenarios with FS below the reference FS of the deficit/surplus analysis: ',
    "In tutti gli scenari il fattore di sicurezza minimo risulta superiore al Fs di riferimento dell'analisi deficit/surplus.":
        'In all scenarios the minimum factor of safety is higher than the reference FS of the deficit/surplus analysis.',
    'assunto positivo':
        'assumed positive',
    'assunto negativo':
        'assumed negative',
})

# riduzione NTC solo ammassi rocciosi e controllo mappe Fs / sup_min_SRM
EN.update({
    'Solo rocce':
        'Rock only',
    'ATTIVA (solo ammassi rocciosi)':
        'ON (rock masses only)',
    'Attiva (solo ammassi rocciosi)':
        'On (rock masses only)',
    'Mappa Fs {k} non letta: {exc}':
        'FS map {k} not read: {exc}',
    "Mappe Fs di un'altra analisi (Fs LEM diverso dal report), ignorate: {k}":
        'FS maps from another analysis (LEM FS differs from the report), ignored: {k}',
    'sup_min_SRM.tmp non corrisponde a una mappa Fs di questa analisi: ignorata':
        'sup_min_SRM.tmp does not match an FS map of this analysis: ignored',
})

# forze interconcio (B2) e tutte le superfici generate da fregs.tmp (B1), aggiunte 2026-11-12
EN.update({
    'fregs.tmp non letto: {exc}':
        'fregs.tmp not read: {exc}',
    'fregs.tmp non corrisponde a questa analisi (Fs minimo diverso): ignorato':
        'fregs.tmp does not match this analysis (different minimum FS): ignored',
    'Il coefficiente ρ(x) delle forze interconcio supera 1 negli scenari: ':
        'The interslice force coefficient ρ(x) exceeds 1 in scenarios: ',
    '{p}% delle verticali':
        '{p}% of the verticals',
    '. Secondo il manuale di SSAP (par. 2.10.2) ρ(x) dovrebbe restare minore di 1; il criterio può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo.':
        '. According to the SSAP manual (sect. 2.10.2) ρ(x) should stay below 1; the criterion may be too strict in pseudo-static analyses or with reinforcement works.',
    'In tutti gli scenari il coefficiente ρ(x) delle forze interconcio resta minore di 1 (Manuale SSAP, par. 2.10.2).':
        'In all scenarios the interslice force coefficient ρ(x) stays below 1 (SSAP Manual, sect. 2.10.2).',
    'La linea di spinta esce dalla massa scivolante negli scenari: ':
        'The thrust line falls outside the sliding mass in scenarios: ',
    'In tutti gli scenari nessuna delle superfici generate da SSAP ha Fs inferiore al Fs di riferimento.':
        'In all scenarios none of the surfaces generated by SSAP has an FS below the reference FS.',
    'Considerando tutte le superfici generate da SSAP (non solo le 10 critiche), quelle con Fs inferiore al Fs di riferimento sono: ':
        'Considering all the surfaces generated by SSAP (not only the 10 critical ones), those with FS below the reference FS are: ',
    '{k} su {tot} ({p}%) in «{n}» (deficit massimo {d} kN/m)':
        '{k} of {tot} ({p}%) in «{n}» (maximum deficit {d} kN/m)',
    'lo scenario «{s}» non ha la tabella delle forze interconcio':
        'scenario «{s}» has no interslice force table',
    'Topografia':
        'Topography',
    'Massa scivolante':
        'Sliding mass',
    'Superficie a Fs minimo':
        'Minimum-FS surface',
    'Linea di spinta (thrust line)':
        'Thrust line',
    '{s} – superficie a Fs minimo e linea di spinta':
        '{s} – minimum-FS surface and thrust line',
    'E(x) normale':
        'E(x) normal',
    'T(x) tangenziale':
        'T(x) shear',
    'E(x) < 0 (trazione)':
        'E(x) < 0 (tension)',
    'Forza (kN/m)':
        'Force (kN/m)',
    'Forze interconcio':
        'Interslice forces',
    'ρ(x) > 1':
        'ρ(x) > 1',
    'Soglia ρ = 1':
        'Threshold ρ = 1',
    'Coefficiente ρ(x) = Fs / Fsv(x) delle verticali interconcio':
        'Coefficient ρ(x) = FS / FSv(x) of the interslice verticals',
    'nessuno scenario selezionato ha il file fregs.tmp':
        'no selected scenario has the fregs.tmp file',
    'Fs della superficie (scala logaritmica)':
        'Surface FS (logarithmic scale)',
    '% di superfici con Fs ≤ x':
        '% of surfaces with FS ≤ x',
    'Distribuzione dei Fs di tutte le superfici generate':
        'Distribution of the FS of all generated surfaces',
    'lo scenario «{s}» non ha superfici con Fs inferiore al Fs di riferimento (o manca fregs.tmp)':
        'scenario «{s}» has no surfaces with FS below the reference FS (or fregs.tmp is missing)',
    '{s} – {n} superfici con Fs < Fs rif. = {fs}':
        '{s} – {n} surfaces with FS < ref. FS = {fs}',
    '(disegnate le {k} con Fs più basso)':
        '(the {k} with the lowest FS are drawn)',
})


# B3 mappa del Fs locale ridisegnata e mappe ΔFs, aggiunte 2026-11-13
EN.update({
    'OSR locale = 1':
        'Local OSR = 1',
    'Fs locale = 1':
        'Local FS = 1',
    'OSR locale':
        'Local OSR',
    'quantile {q}':
        'quantile {q}',
    'Mappa del Fs locale – {nome}':
        'Local FS map – {nome}',
    'Mappa OSR locale – {nome}':
        'Local OSR map – {nome}',
    'Superficie Fs min del riferimento = {fs}':
        'Reference min-FS surface = {fs}',
    'ΔFs locale (scenario − riferimento)':
        'Local ΔFS (scenario − reference)',
    'ΔOSR locale (scenario − riferimento)':
        'Local ΔOSR (scenario − reference)',
    'Differenza del Fs locale – {nome} rispetto a {rif}':
        'Local FS difference – {nome} vs {rif}',
    'mediana ΔFs = {m}; celle confrontate: {n}':
        'median ΔFS = {m}; cells compared: {n}',
    'lo scenario «{nome}» non ha i dati della mappa del Fs locale (fsmap_final.tmp)':
        'scenario «{nome}» has no local FS map data (fsmap_final.tmp)',
    'mappe non confrontabili: {motivo}':
        'maps not comparable: {motivo}',
    'mappa del Fs locale non disponibile':
        'local FS map not available',
    'mappa del Fs locale del riferimento non disponibile':
        'local FS map of the reference not available',
    'tipo di mappa diverso, {a} invece di {b}':
        'different map type, {a} instead of {b}',
    'quantile diverso, {a} invece di {b}':
        'different quantile, {a} instead of {b}',
    'griglia della mappa diversa: estensione del modello o passo diversi':
        'different map grid: different model extent or spacing',
    "fsmap_final.tmp è di un'altra analisi (Fs LEM diverso dal report): mappa del Fs locale non ridisegnata":
        'fsmap_final.tmp belongs to another analysis (LEM FS differs from the report): local FS map not redrawn',
    'fsmap.gnuplot.plt: origine e passo della griglia non trovati':
        'fsmap.gnuplot.plt: grid origin and spacing not found',
    'Dati della mappa del Fs locale non letti: {exc}':
        'Local FS map data not read: {exc}',
    # revisione tecnica 2026-11-14
    'In tutti gli scenari nessuna delle superfici registrate da SSAP nel file fregs.tmp ha Fs inferiore al Fs di riferimento.':
        'In all scenarios none of the surfaces recorded by SSAP in the fregs.tmp file has an FS lower than the reference FS.',
    '{dove} nessuna delle superfici registrate da SSAP nel file fregs.tmp ha Fs inferiore al Fs di riferimento.':
        '{dove} none of the surfaces recorded by SSAP in the fregs.tmp file has an FS lower than the reference FS.',
    'Fra le superfici registrate da SSAP nel file fregs.tmp (non solo le 10 critiche del report), quelle con Fs inferiore al Fs di riferimento sono: ':
        'Among the surfaces recorded by SSAP in the fregs.tmp file (not only the 10 critical ones of the report), those with an FS lower than the reference FS are: ',
    "{dove} il file fregs.tmp non è disponibile o non corrisponde all'analisi del report: mancano quindi le statistiche sulle superfici registrate.":
        '{dove} the fregs.tmp file is not available or does not match the analysis of the report, so statistics on the recorded surfaces are not available.',
    'Fra il Fs minimo più basso («{n1}») e il più alto («{n2}») la differenza è pari al {p}% del valore più basso.':
        'Between the lowest minimum FS («{n1}») and the highest («{n2}») the difference is {p}% of the lowest value.',
    '{dove} il report non contiene la tabella delle forze interconcio: ρ(x) e linea di spinta non sono controllati.':
        '{dove} the report does not contain the interslice force table: ρ(x) and the thrust line are not checked.',
    '{dove} il coefficiente ρ(x) delle forze interconcio resta minore di 1 (Manuale SSAP, par. 2.10.2).':
        '{dove} the interslice force coefficient ρ(x) remains below 1 (SSAP manual, sect. 2.10.2).',
    '(valori caratteristici)':
        '(characteristic values)',
    "Gli scenari «{n1}» e «{n2}» differiscono nei dati di input solo per l'effetto di filtrazione della falda: Fs = {fs1} in «{n1}» e {fs2} in «{n2}» (variazione del {d}%).":
        'Scenarios «{n1}» and «{n2}» differ in their input data only in the groundwater seepage effect: FS = {fs1} in «{n1}» and {fs2} in «{n2}» (change of {d}%).',
    'Il report di SSAP riporta solo le 10 superfici a Fs minimo; il file fregs.tmp contiene Fs e bilancio di resistenza (FTR − Fs rif. · FTA, come nella tabella deficit) delle superfici che SSAP vi registra, il cui numero può essere inferiore a quello delle superfici generate dichiarato nel report. Statistiche calcolate dallo Scenario Manager sui soli record del file. Bilancio negativo = deficit.':
        'The SSAP report lists only the 10 minimum-FS surfaces; the fregs.tmp file contains FS and resistance balance (FTR − ref. FS · FTA, as in the deficit table) of the surfaces SSAP records in it, whose number may be lower than the number of generated surfaces stated in the report. Statistics computed by Scenario Manager on the file records only. Negative balance = deficit.',
    'Superfici registrate da SSAP nel file fregs.tmp':
        'Surfaces recorded by SSAP in the fregs.tmp file',
    'Distribuzione cumulata dei Fs delle superfici registrate in fregs.tmp in ciascuno scenario: la curva indica la percentuale di superfici con Fs minore o uguale al valore in ascissa':
        'Cumulative FS distribution of the surfaces recorded in fregs.tmp in each scenario: the curve gives the percentage of surfaces with FS less than or equal to the abscissa value',
    'Elaborazioni dello Scenario Manager sulla superficie a Fs minimo del report SSAP. Peso: somma dei pesi dei conci riportati da SSAP, per metro di larghezza del pendio. Area: area della sezione compresa fra la superficie di scivolamento e la topografia (numericamente uguale al volume per metro di larghezza, m³/m). Lunghezza: sviluppo della superficie di scivolamento. Profondità: massima distanza verticale fra topografia e superficie.':
        'Scenario Manager processing of the minimum-FS surface of the SSAP report. Weight: sum of the slice weights reported by SSAP, per metre of slope width. Area: cross-section area between the slip surface and the topography (numerically equal to the volume per metre of width, m³/m). Length: developed length of the slip surface. Depth: maximum vertical distance between topography and surface.',
    "Interazione: SSAP segnala, nelle tabelle di interazione del report, che la superficie a Fs minimo dello scenario interseca l'intervento; l'indicazione non quantifica il contributo dell'intervento alla stabilità. Per tiranti e reti, lunghezze, inclinazioni e resistenze sono riportati come intervallo minimo…massimo.":
        'Interaction: SSAP reports, in the interaction tables of the report, that the minimum-FS surface of the scenario intersects the measure; this does not quantify the contribution of the measure to stability. For anchors and meshes, lengths, inclinations and strengths are given as a minimum…maximum range.',
    'Generate (report)':
        'Generated (report)',
    'In fregs.tmp':
        'In fregs.tmp',
    'Area (m²)':
        'Area (m²)',
    'A (m²)':
        'A (m²)',
    "Scenari esclusi (fregs.tmp assente o non corrispondente all'analisi del report): {elenco}.":
        'Excluded scenarios (fregs.tmp missing or not matching the analysis of the report): {elenco}.',
    'Distribuzione dei Fs delle superfici in fregs.tmp':
        'FS distribution of the surfaces in fregs.tmp',
    'Confronto di verifiche di stabilità eseguite con SSAP':
        'Comparison of slope stability analyses performed with SSAP',
    'Nello scenario {nomi}':
        'In scenario {nomi}',
    'Negli scenari {nomi}':
        'In scenarios {nomi}',
    'Per lo scenario {nomi}':
        'For scenario {nomi}',
    'Per gli scenari {nomi}':
        'For scenarios {nomi}',
    # revisione tecnica 2026-11-14 (2)
    "SSAP Scenario Manager è uno strumento indipendente di aggregazione e confronto dei risultati di SSAP: non è il motore di calcolo SSAP, non ricalcola i fattori di sicurezza e non sostituisce le verifiche eseguite con SSAP. Tutti i valori di input e i risultati sono letti dai file prodotti da SSAP; differenze, percentuali, statistiche, mappe ΔFs e grandezze geometriche sono elaborazioni dello Scenario Manager su quei dati e sono indicate come tali. L'interpretazione geotecnica dei risultati resta al progettista.":
        'SSAP Scenario Manager is an independent tool for aggregating and comparing SSAP results: it is not the SSAP calculation engine, it does not recompute factors of safety and it does not replace the analyses performed with SSAP. All input values and results are read from the files produced by SSAP; differences, percentages, statistics, ΔFS maps and geometric quantities are Scenario Manager processing of those data and are marked as such. The geotechnical interpretation of the results remains with the designer.',
    'I dati di input letti dai report non presentano differenze fra gli scenari.':
        'The input data read from the reports do not differ between the scenarios.',
    'Rispetto allo scenario di riferimento, i dati di input letti dai report differiscono per: {cat}.':
        'Compared with the reference scenario, the input data read from the reports differ in: {cat}.',
    'Trattamento dei dati delle mappe ΔFs':
        'Data processing of the ΔFS maps',
    "Elaborazione dello Scenario Manager. Saturate: celle con Fs locale maggiore di 10 (anche il valore 50 che SSAP scrive dove non c'è rottura), limitato a 10 come nella scala di SSAP; se la cella è saturata in entrambe le mappe la differenza vale 0 anche quando i valori originali sono diversi. Valore stimato: cella vuota isolata in una delle due mappe, riempita con la media delle celle vicine. Le percentuali sono riferite alle celle confrontate.":
        'Scenario Manager processing. Saturated: cells with local FS greater than 10 (including the value 50 written by SSAP where there is no failure), capped at 10 as in the SSAP scale; if the cell is saturated in both maps the difference is 0 even when the original values differ. Estimated value: isolated empty cell in one of the two maps, filled with the mean of the neighbouring cells. Percentages refer to the compared cells.',
    'Data del file':
        'File date',
    'Report generato con {app} {ver} (strumento indipendente di aggregazione e confronto) il {d} alle {h}':
        'Report generated with {app} {ver} (independent aggregation and comparison tool) on {d} at {h}',
    'Mappa':
        'Map',
    'Celle confrontate':
        'Compared cells',
    'Saturate (> 10) in almeno una mappa':
        'Saturated (> 10) in at least one map',
    'Saturate in entrambe (ΔFs = 0)':
        'Saturated in both (ΔFS = 0)',
    'Con valore stimato dal programma':
        'With value estimated by the program',
    'Escluse (valore in una sola mappa)':
        'Excluded (value in one map only)',
    "Percorsi relativi alla cartella «{cartella}» che contiene gli scenari. SHA-256: prime 12 cifre dell'impronta del file di report, per verificare che il file non sia cambiato dopo la generazione di questo documento.":
        'Paths relative to the folder «{cartella}» containing the scenarios. SHA-256: first 12 digits of the report file fingerprint, to check that the file has not changed since this document was generated.',
    'Per ciascuno scenario sono riportati i dati di input, i risultati principali, le superfici critiche e i diagrammi di dettaglio; il capitolo di confronto evidenzia le differenze di input rispetto allo scenario di riferimento («{ref}») e le corrispondenti variazioni dei fattori di sicurezza.':
        'For each scenario the input data, the main results, the critical surfaces and the detailed diagrams are given; the comparison chapter highlights the input differences with respect to the reference scenario («{ref}») and the corresponding changes in the factors of safety.',
    'Il presente documento riporta il confronto dei risultati di {n} verifiche di stabilità eseguite con il codice di calcolo SSAP (Slope Stability Analysis Program, L. Borselli).':
        'This document presents the comparison of the results of {n} slope stability analyses performed with the SSAP code (Slope Stability Analysis Program, L. Borselli).',
    'Elaborato comparativo – i risultati sono quelli calcolati da SSAP':
        'Comparative document – the results are those computed by SSAP',
})

# scala delle mappe ΔFs: comune / adattata / entrambe, aggiunte 2026-11-16
EN.update({
    'scala ±{l}, comune a tutte le mappe':
        'scale ±{l}, common to all maps',
    'scala ±{l}, adattata a questa mappa':
        'scale ±{l}, fitted to this map',
})

# mappa del Fs locale a curve iso-Fs, aggiunte 2026-11-16
EN.update({
    'curve iso-Fs':
        'iso-FS contours',
    'curve iso-OSR':
        'iso-OSR contours',
    'Curve iso-Fs locale – {nome}':
        'Local iso-FS contours – {nome}',
    'Curve iso-OSR locale – {nome}':
        'Local iso-OSR contours – {nome}',
})

# mappa ΔFs filtrata per numero di campioni per cella (fsmap.tmp), aggiunte 2026-11-17
EN.update({
    'campioni per cella non disponibili ({motivo})':
        'samples per cell not available ({motivo})',
    'solo celle con almeno {k} campioni in entrambe le mappe: {n} su {tot} ({p}%)':
        'only cells with at least {k} samples in both maps: {n} of {tot} ({p}%)',
    'nessuna cella con almeno {k} campioni in entrambe le mappe':
        'no cell with at least {k} samples in both maps',
    'fsmap.tmp non trovato':
        'fsmap.tmp not found',
    'fsmap.tmp vuoto':
        'fsmap.tmp empty',
    "fsmap.tmp è di un'altra analisi (Fs minimo {a} invece di {b})":
        'fsmap.tmp belongs to another analysis (minimum FS {a} instead of {b})',
    'fsmap.tmp non letto: {exc}':
        'fsmap.tmp not read: {exc}',
})

# decimali e approssimazione dei fattori di sicurezza, aggiunte 2026-11-29
EN.update({
    'arrotondati al valore più vicino':
        'rounded to the nearest value',
    'approssimati per difetto':
        'rounded down',
    '1 decimale':
        '1 decimal place',
    '{d} decimali':
        '{d} decimal places',
    'I fattori di sicurezza calcolati da SSAP sono riportati con {dec}, {come}; le variazioni percentuali e i confronti con il Fs di riferimento sono calcolati sui valori di SSAP non approssimati.':
        'The safety factors computed by SSAP are given with {dec}, {come}; percentage changes and comparisons with the reference FS are computed on the unrounded SSAP values.',
})
