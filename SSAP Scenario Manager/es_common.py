"""Traduzioni spagnole comuni: etichette del parser, frasi di confronto, grafici, export.

ES: frase italiana del programma -> spagnolo (usato da tr()).
ES_VALUES: testo scritto da SSAP nel report -> spagnolo (usato da tv()).
Spagnolo tecnico neutro / messicano. Generato dai dizionari inglesi en_*.py
(stesse chiavi): una frase nuova va aggiunta in entrambi."""

ES = {
    "φ' (°)": "φ' (°)",
    "c' (kPa)": "c' (kPa)",
    'Cu (kPa)': 'Cu (kPa)',
    'γ (kN/m³)': 'γ (kN/m³)',
    'γsat (kN/m³)': 'γsat (kN/m³)',
    'σci (MPa)': 'σci (MPa)',
    'τ agente (kPa)': 'τ actuante (kPa)',
    'T agente (kN/m)': 'T actuante (kN/m)',
    'τ resistente (kPa)': 'τ resistente (kPa)',
    'T resistente (kN/m)': 'T resistente (kN/m)',
    'τ resistenza (kPa)': 'τ resistencia al corte (kPa)',
    "φ' eq. (°)": "φ' equivalente (°)",
    "c' eq. (kPa)": "c' equivalente (kPa)",
    'N.': 'N.º',
    'X testa (m)': 'X cabeza (m)',
    'Y testa (m)': 'Y cabeza (m)',
    'T prog. (kN/m)': 'T de diseño (kN/m)',
    'L cementata (%)': 'Longitud de bulbo (%)',
    'da X1 (m)': 'Desde X1 (m)',
    'a X2 (m)': 'Hasta X2 (m)',
    'α mob. (-)': 'Movilización α (-)',
    'Strato': 'Estrato',
    'Ponti di roccia (%)': 'Puentes de roca (%)',
    'Reazione mobilitata Fpmob*': 'Reacción movilizada Fpmob*',
    'Spinta sui pali Qzmax*': 'Empuje sobre pilotes Qzmax*',
    'Spinta sui pali Qzmin*': 'Empuje sobre pilotes Qzmin*',
    'Alpha mobilitato alphaM*': 'Alpha movilizado alphaM*',
    'Fattore di sicurezza delle superfici': 'Factor de seguridad de las superficies',
    'Mappa Fs locale – metodo LEM (Borselli 2018)': 'Mapa de Fs local – método LEM (Borselli 2018)',
    'Mappa Fs locale – metodo qFEM': 'Mapa de Fs local – método qFEM',
    'Mappa Fs locale – metodo p-qFEM': 'Mapa de Fs local – método p-qFEM',
    'Mappa OSR (Over Stress Ratio)': 'Mapa OSR (Over Stress Ratio)',
    'File modello (.mod)': 'Archivo del modelo (.mod)',
    'Motore di ricerca': 'Motor de búsqueda',
    'Metodo di calcolo': 'Método de cálculo',
    'Esplorazione (λ0, Fs0)': 'Exploración (λ0, Fs0)',
    'Superfici generate': 'Superficies generadas',
    'Filtraggio superfici': 'Filtrado de superficies',
    'Lungh. media segmenti (m)': 'Long. media de segmentos (m)',
    'Intervallo inizio (Xmin..Xmax)': 'Intervalo de inicio (Xmin..Xmax)',
    'Intervallo termine (Xmin..Xmax)': 'Intervalo de término (Xmin..Xmax)',
    'Ymin considerato': 'Ymin considerado',
    'Riduzione NTC2018/EC7': 'Reducción NTC2018/EC7',
    'Fs di progetto': 'Fs de diseño',
    'ATTIVA': 'ACTIVA',
    'NON ATTIVA': 'NO ACTIVA',
    'Superficie piezometrica': 'Línea piezométrica',
    'Multifalda': 'Múltiples niveles freáticos',
    'Strati esclusi da acquifero': 'Estratos excluidos del acuífero',
    'Escl. sovraccarico pendio sommerso': 'Excl. sobrecarga de talud sumergido',
    "Tension crack riempito d'acqua": 'Grieta de tensión llena de agua',
    'Peso unitario fluido (kN/m³)': 'Peso unitario del fluido (kN/m³)',
    'Dissipazione: coefficiente A': 'Disipación: coeficiente A',
    'Dissipazione: coefficiente K': 'Disipación: coeficiente K',
    'Pressione minima Uo,min (kPa)': 'Presión mínima Uo,min (kPa)',
    'Coeff. di sovrapressione': 'Coef. de sobrepresión',
    'Dissipazione limitata a press. idrostatica': 'Disipación limitada a la presión hidrostática',
    'Effetto di filtrazione': 'Efecto de filtración',
    'Metodo di filtrazione': 'Método de filtración',
    'assente': 'ausente',
    'nessuno': 'ninguno',
    '{n} punti, Y {a}…{b} m': '{n} puntos, Y {a}…{b} m',
    'Palificate (n.)': 'Filas de pilotes (n.º)',
    'Tiranti/ancoraggi (n.)': 'Anclajes (n.º)',
    'Tiranti: tipo': 'Anclajes: tipo',
    'Tiranti: distribuzione forza resistente': 'Anclajes: distribución de la fuerza resistente',
    'Tiranti: mobilizzazione automatica': 'Anclajes: movilización automática',
    'Tiranti: lunghezza L (m)': 'Anclajes: longitud L (m)',
    'Tiranti: inclinazione β (°)': 'Anclajes: inclinación β (°)',
    'Tiranti: tensione di progetto T (kN/m)': 'Anclajes: tensión de diseño T (kN/m)',
    'Tiranti: somma T (kN/m)': 'Anclajes: suma T (kN/m)',
    'Reti in aderenza (n.)': 'Mallas ancladas (n.º)',
    'Reti: estensione totale in X (m)': 'Mallas: extensión total en X (m)',
    'Reti: resistenza a trazione Tr (kN/m)': 'Mallas: resistencia a tensión Tr (kN/m)',
    'Reti: coeff. di mobilizzazione α': 'Mallas: coef. de movilización α',
    'Interazione sup. Fs min – palificate': 'Interacción sup. Fs mín. – pilotes',
    'Interazione sup. Fs min – tiranti': 'Interacción sup. Fs mín. – anclajes',
    'Interazione sup. Fs min – reti': 'Interacción sup. Fs mín. – mallas',
    'sì': 'sí',
    'no': 'no',
    'fluid_map_local.pdf non corrisponde a questa analisi (Fs diverso): ignorata': 'fluid_map_local.pdf no corresponde a este análisis (Fs distinto): se ignora',
    'Mappa pressioni fluidi non letta: {exc}': 'Mapa de presiones de fluidos no leído: {exc}',
    'fluidmap.gnuplot.plt: origine e passo della griglia non trovati': 'fluidmap.gnuplot.plt: no se encontraron el origen y el paso de la malla',
    'Dati della mappa pressioni fluidi non letti: {exc}': 'Datos del mapa de presiones de fluidos no leídos: {exc}',
    'Tabella parametri geomeccanici non trovata': 'Tabla de parámetros geomecánicos no encontrada',
    'Fs SRM non letto dalle mappe: {exc}': 'Fs SRM no leído de los mapas: {exc}',
    'Tabella dei tiranti/ancoraggi non letta': 'Tabla de anclajes no leída',
    'Tabella delle reti in aderenza (wiremesh) non letta': 'Tabla de mallas ancladas (wiremesh) no leída',
    'Punti palificata non letti ({file}): {exc}': 'Puntos de la fila de pilotes no leídos ({file}): {exc}',
    'Nessuna superficie di scivolamento trovata nel report': 'No se encontró ninguna superficie de deslizamiento en el informe',
    'Geometria del pendio non trovata nel report': 'Geometría del talud no encontrada en el informe',
    'Nessun report SSAP (.txt) trovato in {folder}': 'No se encontró ningún informe SSAP (.txt) en {folder}',
    'Falda – {k}: {a} → {b}': 'Nivel freático – {k}: {a} → {b}',
    'Strato {st} – {par}: {a} → {b}': 'Estrato {st} – {par}: {a} → {b}',
    'Interventi – tiranti/ancoraggi aggiunti: {n}': 'Obras de estabilización – anclajes agregados: {n}',
    'Interventi – tiranti/ancoraggi eliminati: {n}': 'Obras de estabilización – anclajes eliminados: {n}',
    'Interventi – reti in aderenza aggiunte: {n}': 'Obras de estabilización – mallas ancladas agregadas: {n}',
    'Interventi – reti in aderenza eliminate: {n}': 'Obras de estabilización – mallas ancladas eliminadas: {n}',
    'Interventi – {k}: {a} → {b}': 'Obras de estabilización – {k}: {a} → {b}',
    'Interventi – posizione o caratteristiche dei singoli tiranti modificate': 'Obras de estabilización – posición o características de anclajes individuales modificadas',
    'Interventi – posizione o caratteristiche delle singole reti modificate': 'Obras de estabilización – posición o características de mallas individuales modificadas',
    'Discontinuità JRC (Barton-Bandis) modificate: {a} → {b} famiglie': 'Discontinuidades JRC (Barton-Bandis) modificadas: {a} → {b} familias',
    'Geometria del pendio (superfici degli strati) modificata': 'Geometría del talud (límites de los estratos) modificada',
    'Superficie piezometrica (falda) modificata': 'Línea piezométrica (nivel freático) modificada',
    'le palificate': 'los pilotes',
    'i tiranti': 'los anclajes',
    'le reti in aderenza': 'las mallas ancladas',
    'interagisce con {elenco}': 'interactúa con {elenco}',
    'Nello scenario «{nome}» (Fs = {fs}) la superficie a Fs minimo ': 'En el escenario «{nome}» (Fs = {fs}) la superficie de Fs mínimo ',
    "L'effetto di filtrazione della falda è attivo negli scenari {nomi}; gli altri scenari con falda non lo considerano.": 'El efecto de filtración del nivel freático está activo en los escenarios {nomi}; los demás escenarios con nivel freático no lo consideran.',
    "A parità di tutti gli altri dati, l'effetto di filtrazione porta Fs da {fs1} («{n1}») a {fs2} («{n2}»), con una variazione del {d}%.": 'Con todos los demás datos iguales, el efecto de filtración lleva el Fs de {fs1} («{n1}») a {fs2} («{n2}»), con una variación del {d}%.',
    "In tutti gli scenari è attivo l'effetto di filtrazione della falda.": 'En todos los escenarios está activo el efecto de filtración del nivel freático.',
    'La superficie critica interessa terreni in falda (pressione dei pori U > 0) negli scenari: ': 'La superficie crítica atraviesa suelos bajo el nivel freático (presión de poro U > 0) en los escenarios: ',
    'In tutti gli scenari la pressione dei pori alla base dei conci della superficie a Fs minimo è nulla (U = 0).': 'En todos los escenarios la presión de poro en la base de las dovelas de la superficie de Fs mínimo es nula (U = 0).',
    'Il fattore di sicurezza minimo più basso si ottiene nello scenario «{n1}» (Fs = {fs1}), il più alto nello scenario «{n2}» (Fs = {fs2}).': 'El factor de seguridad mínimo más bajo se obtiene en el escenario «{n1}» (Fs = {fs1}), y el más alto en el escenario «{n2}» (Fs = {fs2}).',
    'La variazione massima fra gli scenari è pari al {p}% del valore minimo.': 'La variación máxima entre los escenarios es del {p}% del valor mínimo.',
    'Gli scenari con Fs inferiore al valore di progetto sono: ': 'Escenarios con Fs inferior al valor de diseño: ',
    'In tutti gli scenari il fattore di sicurezza minimo risulta superiore al valore di progetto.': 'En todos los escenarios el factor de seguridad mínimo es superior al valor de diseño.',
    'I valori di Fs ottenuti con il metodo SRM differiscono da quelli LEM al massimo del {p}%.': 'Los valores de Fs obtenidos con el método SRM difieren de los LEM como máximo un {p}%.',
    'Geometria strati': 'Geometría de los estratos',
    'Falda': 'Nivel freático',
    'Superficie Fs min = {fs}': 'Superficie Fs mín. = {fs}',
    'Fs (10 superfici critiche)': 'Fs (10 superficies críticas)',
    'Superficie Fs min SRM': 'Superficie Fs mín. SRM',
    'Tirante (tratto libero)': 'Anclaje (longitud libre)',
    'Tirante (tratto cementato)': 'Anclaje (longitud de bulbo)',
    'Rete in aderenza (wiremesh)': 'Malla anclada (wiremesh)',
    'Confronto superfici a Fs minimo': 'Comparación de superficies de Fs mínimo',
    'Fs min (LEM)': 'Fs mín. (LEM)',
    'Fs min (SRM)': 'Fs mín. (SRM)',
    'Fs progetto = {fs}': 'Fs de diseño = {fs}',
    'Fattore di sicurezza': 'Factor de seguridad',
    'Fs': 'Fs',
    'Fattore di sicurezza minimo per scenario': 'Factor de seguridad mínimo por escenario',
    'Dispersione dei Fs delle 10 superfici critiche': 'Dispersión de los Fs de las 10 superficies críticas',
    'Fs locale qFEM lungo la superficie critica': 'Fs local qFEM a lo largo de la superficie crítica',
    'Fs locale p-qPATH lungo la superficie critica': 'Fs local p-qPATH a lo largo de la superficie crítica',
    'Fs locale': 'Fs local',
    'Sforzi di taglio lungo la superficie critica – {nome}': 'Esfuerzos cortantes a lo largo de la superficie crítica – {nome}',
    'Strato {n} – inviluppo di rottura': 'Estrato {n} – envolvente de falla',
    "φ' equivalente (°)": "φ' equivalente (°)",
    "Strato {n} – φ' equivalente": "Estrato {n} – φ' equivalente",
    'lo scenario «{nome}» non ha la mappa delle pressioni dei fluidi (fluidmap_final.tmp)': 'el escenario «{nome}» no tiene el mapa de presiones de fluidos (fluidmap_final.tmp)',
    'Pressioni dei fluidi – {nome}': 'Presiones de fluidos – {nome}',
    ' (uguale a una precedente)': ' (igual a una anterior)',
    'Superfici piezometriche a confronto': 'Comparación de líneas piezométricas',
    'Pressione dei pori alla base dei conci lungo la superficie critica': 'Presión de poro en la base de las dovelas a lo largo de la superficie crítica',
    'Superfici generate ({n})': 'Superficies generadas ({n})',
    'Inviluppo superiore (quantile 0.999)': 'Envolvente superior (cuantil 0.999)',
    'Inviluppo inferiore': 'Envolvente inferior',
    'H, profondità dalla testa del palo (m)': 'H, profundidad desde la cabeza del pilote (m)',
    'Intersezioni superfici generate – palificata ({n} punti)': 'Intersecciones superficies generadas – fila de pilotes ({n} puntos)',
    'Inviluppo SSAP (superiore; inferiore per Fs)': 'Envolvente SSAP (superior; inferior para Fs)',
    ' – inviluppo inferiore': ' – envolvente inferior',
    ' – inviluppo superiore': ' – envolvente superior',
    'Palificata': 'Fila de pilotes',
    'Errore di Word': 'Error de Word',
    'Word non ha prodotto: ': 'Word no generó: ',
    'LibreOffice non trovato': 'LibreOffice no encontrado',
    'RTF non creato: {exc}': 'RTF no creado: {exc}',
    '{fmt} non creato: {exc}': '{fmt} no creado: {exc}',
    '{fmt} creato con LibreOffice: aprire il Word e premere F9 per aggiornare il sommario.': '{fmt} creado con LibreOffice: abra el archivo de Word y presione F9 para actualizar el índice.',
    'Surplus (+) / deficit (−) di resistenza': 'Superávit (+) / déficit (−) de resistencia',
    'Dati di input modificati rispetto allo scenario di riferimento': 'Datos de entrada modificados respecto al escenario de referencia',
    'Variazione di Fs rispetto al riferimento (%)': 'Variación de Fs respecto a la referencia (%)',
    'Forza (kN/m)': 'Fuerza (kN/m)',
    'Forze totali lungo la superficie a Fs minimo': 'Fuerzas totales a lo largo de la superficie de Fs mínimo',
    "nessuno scenario contiene l'analisi deficit/surplus di resistenza": 'ningún escenario contiene el análisis de déficit/superávit de resistencia',
    'FTR – forza resistente': 'FTR – fuerza resistente',
    'FTA – forza agente': 'FTA – fuerza actuante',
    'nessuna superficie di scivolamento disponibile': 'no hay superficie de deslizamiento disponible',
    'riferimento': 'referencia',
    'rif.': 'ref.',
    'Variazione del fattore di sicurezza rispetto a «{s}»': 'Variación del factor de seguridad respecto a «{s}»',
    'Modello del pendio – {s}': 'Modelo del talud – {s}',
    'Modello del pendio': 'Modelo del talud',
    'rispetto a Fs progetto = {fs}': 'respecto a Fs de diseño = {fs}',
    'Fs LEM': 'Fs LEM',
    'Fs SRM': 'Fs SRM',
    'Ricerca e calcolo': 'Búsqueda y cálculo',
    'Sisma (Kh, Kv)': 'Sismo (Kh, Kv)',
    'Riduzione NTC': 'Reducción NTC',
    'Parametri geotecnici': 'Parámetros geotécnicos',
    'Geometria': 'Geometría',
    'Falda e acquiferi': 'Nivel freático y acuíferos',
    'Interventi': 'Obras de estabilización',
    'Peso della massa instabile': 'Peso de la masa inestable',
    'Area della massa instabile': 'Área de la masa inestable',
    'Lunghezza della superficie': 'Longitud de la superficie',
    'Profondità massima': 'Profundidad máxima',
    'W (kN/m)': 'W (kN/m)',
    'A (m²/m)': 'A (m²/m)',
    'L (m)': 'L (m)',
    'D (m)': 'D (m)',
    'Strato {n}': 'Estrato {n}',
    '(lente)': '(lente)',
    'terreno': 'suelo',
    'terreno coesivo': 'suelo cohesivo',
    'ammasso roccioso': 'macizo rocoso',
    'elemento rigido': 'elemento rígido',
    'materiale': 'material',
}

ES_VALUES = {
    'ATTIVATO': 'ACTIVADO',
    'ATTIVATA': 'ACTIVADA',
    'ATTIVA': 'ACTIVA',
    'NON ATTIVATO': 'NO ACTIVADO',
    'NON ATTIVATA': 'NO ACTIVADA',
    'NON ATTIVA': 'NO ACTIVA',
    'DISATTIVATO': 'DESACTIVADO',
    'DISATTIVATA': 'DESACTIVADA',
    'DISATTIVA': 'DESACTIVADA',
    'Attivata': 'Activada',
    'Disattivata': 'Desactivada',
    'Passivi': 'Pasivos',
    'Attivi': 'Activos',
    'Trapezoidale': 'Trapezoidal',
    'Uniforme': 'Uniforme',
    'Triangolare': 'Triangular',
    'A (rapido)': 'A (rápido)',
    'B (accurato)': 'B (preciso)',
    'B (lento)': 'B (lento)',
    'SURPLUS di RESISTENZA!': '¡SUPERÁVIT DE RESISTENCIA!',
    'DEFICIT di RESISTENZA!': '¡DÉFICIT DE RESISTENCIA!',
    'nessuno': 'ninguno',
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Tiranti e/o Chiodi': 'Ninguna intersección ni interacción entre la superficie de Fs mínimo y el sistema de anclajes/clavos',
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema Wiremesh. Oppure, sistema wiremesh + Tiranti messo in crisi da eccesso di resistenza rete rispetto a resistenza tiranti. In questo caso ridurre il coefficiente di mobilizzazione massima della resistenza delle rete': 'Ninguna intersección ni interacción entre la superficie de Fs mínimo y el sistema de mallas (wiremesh). O bien, el sistema mallas + anclajes falla porque la resistencia de la malla excede la de los anclajes. En este caso, reduzca el coeficiente de movilización máxima de la resistencia de la malla',
    'NESSUNA INTERSEZIONE VALIDA CON LA SUPERFICIE di FS minimo': 'Ninguna intersección válida con la superficie de Fs mínimo',
    'Coordinata X Testa (m)': 'Coordenada X cabeza (m)',
    'Coordinata Y Testa (m)': 'Coordenada Y cabeza (m)',
    'Lunghezza pali L (m)*': 'Longitud de pilotes L (m)*',
    'Diametro pali D(m)': 'Diámetro de pilotes D (m)',
    'Interasse tra pali D1(m)': 'Separación entre pilotes D1 (m)',
    'Lunghezza apertura tra pali D2(m)': 'Abertura libre entre pilotes D2 (m)',
    'Fattore riduttivo resistenza palificata (NTC 2018)': 'Factor de reducción de resistencia de la fila de pilotes (NTC 2018)',
    'Massima % mobilizzazione di resistenza teorica plasticizzazione Suolo-Palo': '% máximo de movilización de la resistencia teórica de plastificación suelo-pilote',
    "PROFONDITA' SUPERFICIE DI SCORRIMENTO H (m)": 'Profundidad de la superficie de deslizamiento H (m)',
    'PENDENZA LOCALE INTERSEZIONE SUP. SCORRIMENTO-PALO alpha (gradi)': 'Pendiente local en la intersección sup. de deslizamiento-pilote alpha (grados)',
    'Procedura calcolo automatico forza mobilitata su palificata': 'Cálculo automático de la fuerza movilizada en la fila de pilotes',
    'CRITERIO DI SPINTA ASSUNTO': 'Criterio de empuje adoptado',
    'MODELLO DI CALCOLO UTILIZZATO': 'Modelo de cálculo utilizado',
    'Minima tra mobilizzazione massima assunta e spinta E(x) reale': 'Mínimo entre la movilización máxima supuesta y el empuje E(x) real',
    'FORZA UNITARIA SU PALO (Massima teorica) LOCALIZZATA ALLA TESTA PALO qz0 (kN/m)': 'Fuerza unitaria sobre pilote (máxima teórica) en la cabeza del pilote qz0 (kN/m)',
    'FORZA UNITARIA su PALO (Massima teorica) LOCALIZZATA ALLA BASE SUP. SCORRIMENTO qzmax (kN/m)': 'Fuerza unitaria sobre pilote (máxima teórica) al nivel de la sup. de deslizamiento qzmax (kN/m)',
    'FORZA REAZIONE TOTALE UNITARIA (massima teorica per fronte larghezza 1 m) SU PALIFICATA Fp (kN/m)': 'Reacción unitaria total sobre la fila de pilotes (máxima teórica por 1 m de ancho) Fp (kN/m)',
    'FORZA REAZIONE TOTALE UNITARIA (Mobilizzata per fronte larghezza 1 m) SU PALIFICATA Fpm (kN/m)': 'Reacción unitaria total sobre la fila de pilotes (movilizada por 1 m de ancho) Fpm (kN/m)',
    'COEFFICIENTE DI MOBILIZZAZIONE TOTALE CALCOLATO E APPLICATO alphaM (-)': 'Coeficiente de movilización total calculado y aplicado alphaM (-)',
    'FORZA UNITARIA SU PALO (mobilizzata) LOCALIZZATA ALLA TESTA PALO qz0m (kN/m)': 'Fuerza unitaria sobre pilote (movilizada) en la cabeza del pilote qz0m (kN/m)',
    'FORZA UNITARIA SU PALO (mobilizzata) LOCALIZZATA ALLA BASE SUP SCORRIMENTO qzmaxm (kN/m)': 'Fuerza unitaria sobre pilote (movilizada) al nivel de la sup. de deslizamiento qzmaxm (kN/m)',
    'SFORZO DI TAGLIO (Mobilizzato Stimato) SU PALO LOCALIZZATO SU SUP. SCORRIMENTO TAUpm (kPa)': 'Esfuerzo cortante sobre pilote (movilizado estimado) en la sup. de deslizamiento TAUpm (kPa)',
    'Numero Tirante': 'Número de anclaje',
    'Progressiva intersezione tra Tirante e sup. di scivolamento': 'X de la intersección anclaje-superficie de deslizamiento',
    'Quota intersezione tra Tirante e sup. di scivolamento': 'Y de la intersección anclaje-superficie de deslizamiento',
    'Tipo tirante 1=PASSIVO , 2=ATTIVO': 'Tipo de anclaje 1=PASIVO, 2=ACTIVO',
    'Tensione di Progetto **': 'Tensión de diseño **',
    'Tensione di Progetto': 'Tensión de diseño',
    'Reazione Mobilitata - componente Orizzontale': 'Reacción movilizada - componente horizontal',
    'Reazione Mobilitata - componente Verticale': 'Reacción movilizada - componente vertical',
    'Deficit massimo di forze lungo la sup di scivolamento, calcolata per arrivare a un FS=2.0, senza rinforzi *': 'Déficit máximo de fuerzas a lo largo de la sup. de deslizamiento para alcanzar Fs=2.0, sin refuerzos *',
    'Angolo pendenza locale superficie scivolamento nel punto di intersezione': 'Inclinación local de la superficie de deslizamiento en la intersección',
    'Angolo Tirante': 'Ángulo del anclaje',
    'Coefficiente distribuzione trazione lungo fondazione': 'Coeficiente de distribución de tensión a lo largo del bulbo',
    'Coefficiente mobilizzazione tensione nominale di progetto': 'Coeficiente de movilización de la tensión nominal de diseño',
}


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
ES.update({
    'Geosintetici: coeff. di punzonamento del risvolto ω':
        'Geosintéticos: coef. de punzonamiento del retorno ω',
    'Tabella dei geosintetici (terre armate) non letta':
        'Tabla de geosintéticos (suelo reforzado) no leída',
    'Terre armate: geosintetici (n.)':
        'Suelo reforzado: geosintéticos (n.º)',
    'Geosintetici: mobilizzazione automatica':
        'Geosintéticos: movilización automática',
    'Geosintetici: quote Y delle teste (m)':
        'Geosintéticos: cotas Y de las cabezas (m)',
    'Geosintetici: lunghezza L (m)':
        'Geosintéticos: longitud L (m)',
    'Geosintetici: resistenza di progetto T (kN/m)':
        'Geosintéticos: resistencia de diseño T (kN/m)',
    'Geosintetici: somma T (kN/m)':
        'Geosintéticos: suma de T (kN/m)',
    'Geosintetici: coeff. di interazione fb':
        'Geosintéticos: coef. de interacción fb',
    'Geosintetici: coeff. direct sliding fds':
        'Geosintéticos: coef. de deslizamiento directo fds',
    'Geosintetici: risvolto sinistro Lws (m)':
        'Geosintéticos: retorno izquierdo Lws (m)',
    'Geosintetici: risvolto destro Lwd (m)':
        'Geosintéticos: retorno derecho Lwd (m)',
    'Interazione sup. Fs min – geosintetici':
        'Interacción sup. Fs mín. – geosintéticos',
    'Interazione: geosintetici attraversati dalla sup. Fs min (n.)':
        'Interacción: geosintéticos atravesados por la sup. de Fs mín. (n.º)',
    'Geosintetico/geogriglia (terra armata)':
        'Geosintético/geomalla (suelo reforzado)',
    'Risvolto del geosintetico':
        'Retorno del geosintético',
    'Interventi – geosintetici (terre armate) aggiunti: {n}':
        'Obras de estabilización – geosintéticos (suelo reforzado) agregados: {n}',
    'Interventi – geosintetici (terre armate) eliminati: {n}':
        'Obras de estabilización – geosintéticos (suelo reforzado) eliminados: {n}',
    'Interventi – posizione o caratteristiche dei singoli geosintetici modificate':
        'Obras de estabilización – posición o características de los geosintéticos individuales modificadas',
    'i geosintetici delle terre armate':
        'los geosintéticos del suelo reforzado',
})


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
ES_VALUES.update({
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Geogriglie/Geosintetici':
        'Ninguna intersección ni interacción entre la superficie de Fs mínimo y el sistema de geomallas/geosintéticos',
})


# sovraccarichi in superficie, aggiunte 2026-11-12
ES.update({
    'q in X1 (kPa)':
        'q en X1 (kPa)',
    'q in X2 (kPa)':
        'q en X2 (kPa)',
    'Sovraccarichi (n.)':
        'Sobrecargas (n.º)',
    'Sovraccarichi: tratti X1–X2 (m)':
        'Sobrecargas: tramos X1–X2 (m)',
    'Sovraccarichi: intensità q (kPa)':
        'Sobrecargas: intensidad q (kPa)',
    'Sovraccarichi: inclinazione α (°)':
        'Sobrecargas: inclinación α (°)',
    'Sovraccarichi: risultante complessiva (kN/m)':
        'Sobrecargas: resultante total (kN/m)',
    'Tabella dei sovraccarichi non letta':
        'Tabla de sobrecargas no leída',
    'Sovraccarico in superficie':
        'Sobrecarga en superficie',
    'Sovraccarichi aggiunti: {n}':
        'Sobrecargas agregadas: {n}',
    'Sovraccarichi eliminati: {n}':
        'Sobrecargas eliminadas: {n}',
    'Sovraccarichi – {k}: {a} → {b}':
        'Sobrecargas – {k}: {a} → {b}',
    'Sovraccarichi – posizione o distribuzione dei singoli carichi modificate':
        'Sobrecargas – posición o distribución de las cargas individuales modificadas',
    'Sovraccarichi':
        'Sobrecargas',
})

# Fs di riferimento dell'analisi deficit (non verifica NTC) e segno di Kv
ES.update({
    'Fs di riferimento (analisi deficit)':
        'Fs de referencia (análisis de déficit)',
    'Fs rif. deficit = {fs}':
        'Fs ref. déficit = {fs}',
    'rispetto a Fs rif. = {fs}':
        'respecto a Fs ref. = {fs}',
    "Gli scenari con Fs inferiore al Fs di riferimento dell'analisi deficit/surplus sono: ":
        'Escenarios con Fs inferior al Fs de referencia del análisis de déficit/superávit: ',
    "In tutti gli scenari il fattore di sicurezza minimo risulta superiore al Fs di riferimento dell'analisi deficit/surplus.":
        'En todos los escenarios el factor de seguridad mínimo es superior al Fs de referencia del análisis de déficit/superávit.',
    'assunto positivo':
        'asumido positivo',
    'assunto negativo':
        'asumido negativo',
})

# riduzione NTC solo ammassi rocciosi e controllo mappe Fs / sup_min_SRM
ES.update({
    'Solo rocce':
        'Solo rocas',
    'ATTIVA (solo ammassi rocciosi)':
        'ACTIVA (solo macizos rocosos)',
    'Attiva (solo ammassi rocciosi)':
        'Activa (solo macizos rocosos)',
    'Mappa Fs {k} non letta: {exc}':
        'Mapa de Fs {k} no leído: {exc}',
    "Mappe Fs di un'altra analisi (Fs LEM diverso dal report), ignorate: {k}":
        'Mapas de Fs de otro análisis (Fs LEM distinto del informe), ignorados: {k}',
    'sup_min_SRM.tmp non corrisponde a una mappa Fs di questa analisi: ignorata':
        'sup_min_SRM.tmp no corresponde a un mapa de Fs de este análisis: ignorado',
})

# forze interconcio (B2) e tutte le superfici generate da fregs.tmp (B1), aggiunte 2026-11-12
ES.update({
    'fregs.tmp non letto: {exc}':
        'fregs.tmp no leído: {exc}',
    'fregs.tmp non corrisponde a questa analisi (Fs minimo diverso): ignorato':
        'fregs.tmp no corresponde a este análisis (Fs mínimo distinto): ignorado',
    'Il coefficiente ρ(x) delle forze interconcio supera 1 negli scenari: ':
        'El coeficiente ρ(x) de las fuerzas entre dovelas supera 1 en los escenarios: ',
    '{p}% delle verticali':
        '{p}% de las verticales',
    '. Secondo il manuale di SSAP (par. 2.10.2) ρ(x) dovrebbe restare minore di 1; il criterio può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo.':
        '. Según el manual de SSAP (apdo. 2.10.2) ρ(x) debería mantenerse menor que 1; el criterio puede ser demasiado restrictivo en análisis pseudoestáticos o con obras de refuerzo.',
    'In tutti gli scenari il coefficiente ρ(x) delle forze interconcio resta minore di 1 (Manuale SSAP, par. 2.10.2).':
        'En todos los escenarios el coeficiente ρ(x) de las fuerzas entre dovelas se mantiene menor que 1 (Manual SSAP, apdo. 2.10.2).',
    'La linea di spinta esce dalla massa scivolante negli scenari: ':
        'La línea de empuje sale de la masa deslizante en los escenarios: ',
    'In tutti gli scenari nessuna delle superfici generate da SSAP ha Fs inferiore al Fs di riferimento.':
        'En todos los escenarios ninguna de las superficies generadas por SSAP tiene Fs inferior al Fs de referencia.',
    'Considerando tutte le superfici generate da SSAP (non solo le 10 critiche), quelle con Fs inferiore al Fs di riferimento sono: ':
        'Considerando todas las superficies generadas por SSAP (no solo las 10 críticas), las que tienen Fs inferior al Fs de referencia son: ',
    '{k} su {tot} ({p}%) in «{n}» (deficit massimo {d} kN/m)':
        '{k} de {tot} ({p}%) en «{n}» (déficit máximo {d} kN/m)',
    'lo scenario «{s}» non ha la tabella delle forze interconcio':
        'el escenario «{s}» no tiene la tabla de fuerzas entre dovelas',
    'Topografia':
        'Topografía',
    'Massa scivolante':
        'Masa deslizante',
    'Superficie a Fs minimo':
        'Superficie de Fs mínimo',
    'Linea di spinta (thrust line)':
        'Línea de empuje (thrust line)',
    '{s} – superficie a Fs minimo e linea di spinta':
        '{s} – superficie de Fs mínimo y línea de empuje',
    'E(x) normale':
        'E(x) normal',
    'T(x) tangenziale':
        'T(x) tangencial',
    'E(x) < 0 (trazione)':
        'E(x) < 0 (tracción)',
    'Forza (kN/m)':
        'Fuerza (kN/m)',
    'Forze interconcio':
        'Fuerzas entre dovelas',
    'ρ(x) > 1':
        'ρ(x) > 1',
    'Soglia ρ = 1':
        'Umbral ρ = 1',
    'Coefficiente ρ(x) = Fs / Fsv(x) delle verticali interconcio':
        'Coeficiente ρ(x) = Fs / Fsv(x) de las verticales entre dovelas',
    'nessuno scenario selezionato ha il file fregs.tmp':
        'ningún escenario seleccionado tiene el archivo fregs.tmp',
    'Fs della superficie (scala logaritmica)':
        'Fs de la superficie (escala logarítmica)',
    '% di superfici con Fs ≤ x':
        '% de superficies con Fs ≤ x',
    'Distribuzione dei Fs di tutte le superfici generate':
        'Distribución de los Fs de todas las superficies generadas',
    'lo scenario «{s}» non ha superfici con Fs inferiore al Fs di riferimento (o manca fregs.tmp)':
        'el escenario «{s}» no tiene superficies con Fs inferior al Fs de referencia (o falta fregs.tmp)',
    '{s} – {n} superfici con Fs < Fs rif. = {fs}':
        '{s} – {n} superficies con Fs < Fs ref. = {fs}',
    '(disegnate le {k} con Fs più basso)':
        '(se dibujan las {k} de Fs más bajo)',
})


# B3 mappa del Fs locale ridisegnata e mappe ΔFs, aggiunte 2026-11-13
ES.update({
    'OSR locale = 1':
        'OSR local = 1',
    'Fs locale = 1':
        'Fs local = 1',
    'OSR locale':
        'OSR local',
    'quantile {q}':
        'cuantil {q}',
    'Mappa del Fs locale – {nome}':
        'Mapa de Fs local – {nome}',
    'Mappa OSR locale – {nome}':
        'Mapa OSR local – {nome}',
    'Superficie Fs min del riferimento = {fs}':
        'Superficie de Fs mín. de la referencia = {fs}',
    'ΔFs locale (scenario − riferimento)':
        'ΔFs local (escenario − referencia)',
    'ΔOSR locale (scenario − riferimento)':
        'ΔOSR local (escenario − referencia)',
    'Differenza del Fs locale – {nome} rispetto a {rif}':
        'Diferencia del Fs local – {nome} respecto a {rif}',
    'mediana ΔFs = {m}; celle confrontate: {n}':
        'mediana ΔFs = {m}; celdas comparadas: {n}',
    'lo scenario «{nome}» non ha i dati della mappa del Fs locale (fsmap_final.tmp)':
        'el escenario «{nome}» no tiene datos del mapa de Fs local (fsmap_final.tmp)',
    'mappe non confrontabili: {motivo}':
        'mapas no comparables: {motivo}',
    'mappa del Fs locale non disponibile':
        'mapa de Fs local no disponible',
    'mappa del Fs locale del riferimento non disponibile':
        'mapa de Fs local de la referencia no disponible',
    'tipo di mappa diverso, {a} invece di {b}':
        'tipo de mapa distinto, {a} en lugar de {b}',
    'quantile diverso, {a} invece di {b}':
        'cuantil distinto, {a} en lugar de {b}',
    'griglia della mappa diversa: estensione del modello o passo diversi':
        'malla del mapa distinta: extensión del modelo o paso distintos',
    "fsmap_final.tmp è di un'altra analisi (Fs LEM diverso dal report): mappa del Fs locale non ridisegnata":
        'fsmap_final.tmp es de otro análisis (Fs LEM distinto del informe): mapa de Fs local no redibujado',
    'fsmap.gnuplot.plt: origine e passo della griglia non trovati':
        'fsmap.gnuplot.plt: origen y paso de la malla no encontrados',
    'Dati della mappa del Fs locale non letti: {exc}':
        'Datos del mapa de Fs local no leídos: {exc}',
    # revisione tecnica 2026-11-14
    'In tutti gli scenari nessuna delle superfici registrate da SSAP nel file fregs.tmp ha Fs inferiore al Fs di riferimento.':
        'En todos los escenarios ninguna de las superficies registradas por SSAP en el archivo fregs.tmp tiene un Fs inferior al Fs de referencia.',
    '{dove} nessuna delle superfici registrate da SSAP nel file fregs.tmp ha Fs inferiore al Fs di riferimento.':
        '{dove} ninguna de las superficies registradas por SSAP en el archivo fregs.tmp tiene un Fs inferior al Fs de referencia.',
    'Fra le superfici registrate da SSAP nel file fregs.tmp (non solo le 10 critiche del report), quelle con Fs inferiore al Fs di riferimento sono: ':
        'Entre las superficies registradas por SSAP en el archivo fregs.tmp (no solo las 10 críticas del informe), las que tienen un Fs inferior al Fs de referencia son: ',
    "{dove} il file fregs.tmp non è disponibile o non corrisponde all'analisi del report: mancano quindi le statistiche sulle superfici registrate.":
        '{dove} el archivo fregs.tmp no está disponible o no corresponde al análisis del informe, por lo que faltan las estadísticas sobre las superficies registradas.',
    'Fra il Fs minimo più basso («{n1}») e il più alto («{n2}») la differenza è pari al {p}% del valore più basso.':
        'Entre el Fs mínimo más bajo («{n1}») y el más alto («{n2}») la diferencia es del {p}% del valor más bajo.',
    '{dove} il report non contiene la tabella delle forze interconcio: ρ(x) e linea di spinta non sono controllati.':
        '{dove} el informe no contiene la tabla de fuerzas entre dovelas: ρ(x) y la línea de empuje no se controlan.',
    '{dove} il coefficiente ρ(x) delle forze interconcio resta minore di 1 (Manuale SSAP, par. 2.10.2).':
        '{dove} el coeficiente ρ(x) de las fuerzas entre dovelas se mantiene inferior a 1 (Manual SSAP, apdo. 2.10.2).',
    '(valori caratteristici)':
        '(valores característicos)',
    "Gli scenari «{n1}» e «{n2}» differiscono nei dati di input solo per l'effetto di filtrazione della falda: Fs = {fs1} in «{n1}» e {fs2} in «{n2}» (variazione del {d}%).":
        'Los escenarios «{n1}» y «{n2}» difieren en los datos de entrada solo por el efecto de filtración del nivel freático: Fs = {fs1} en «{n1}» y {fs2} en «{n2}» (variación del {d}%).',
    'Il report di SSAP riporta solo le 10 superfici a Fs minimo; il file fregs.tmp contiene Fs e bilancio di resistenza (FTR − Fs rif. · FTA, come nella tabella deficit) delle superfici che SSAP vi registra, il cui numero può essere inferiore a quello delle superfici generate dichiarato nel report. Statistiche calcolate dallo Scenario Manager sui soli record del file. Bilancio negativo = deficit.':
        'El informe de SSAP solo presenta las 10 superficies de Fs mínimo; el archivo fregs.tmp contiene Fs y balance de resistencia (FTR − Fs ref. · FTA, como en la tabla de déficit) de las superficies que SSAP registra en él, cuyo número puede ser inferior al de las superficies generadas declarado en el informe. Estadísticas calculadas por Scenario Manager solo sobre los registros del archivo. Balance negativo = déficit.',
    'Superfici registrate da SSAP nel file fregs.tmp':
        'Superficies registradas por SSAP en el archivo fregs.tmp',
    'Distribuzione cumulata dei Fs delle superfici registrate in fregs.tmp in ciascuno scenario: la curva indica la percentuale di superfici con Fs minore o uguale al valore in ascissa':
        'Distribución acumulada de los Fs de las superficies registradas en fregs.tmp en cada escenario: la curva indica el porcentaje de superficies con Fs menor o igual al valor de la abscisa',
    'Elaborazioni dello Scenario Manager sulla superficie a Fs minimo del report SSAP. Peso: somma dei pesi dei conci riportati da SSAP, per metro di larghezza del pendio. Area: area della sezione compresa fra la superficie di scivolamento e la topografia (numericamente uguale al volume per metro di larghezza, m³/m). Lunghezza: sviluppo della superficie di scivolamento. Profondità: massima distanza verticale fra topografia e superficie.':
        'Elaboraciones de Scenario Manager sobre la superficie de Fs mínimo del informe SSAP. Peso: suma de los pesos de las dovelas reportados por SSAP, por metro de ancho del talud. Área: área de la sección comprendida entre la superficie de deslizamiento y la topografía (numéricamente igual al volumen por metro de ancho, m³/m). Longitud: desarrollo de la superficie de deslizamiento. Profundidad: distancia vertical máxima entre la topografía y la superficie.',
    "Interazione: SSAP segnala, nelle tabelle di interazione del report, che la superficie a Fs minimo dello scenario interseca l'intervento; l'indicazione non quantifica il contributo dell'intervento alla stabilità. Per tiranti e reti, lunghezze, inclinazioni e resistenze sono riportati come intervallo minimo…massimo.":
        'Interacción: SSAP indica, en las tablas de interacción del informe, que la superficie de Fs mínimo del escenario intersecta la intervención; la indicación no cuantifica la contribución de la intervención a la estabilidad. Para anclajes y mallas, longitudes, inclinaciones y resistencias se indican como intervalo mínimo…máximo.',
    'Generate (report)':
        'Generadas (informe)',
    'In fregs.tmp':
        'En fregs.tmp',
    'Area (m²)':
        'Área (m²)',
    'A (m²)':
        'A (m²)',
    "Scenari esclusi (fregs.tmp assente o non corrispondente all'analisi del report): {elenco}.":
        'Escenarios excluidos (fregs.tmp ausente o no correspondiente al análisis del informe): {elenco}.',
    'Distribuzione dei Fs delle superfici in fregs.tmp':
        'Distribución de los Fs de las superficies en fregs.tmp',
    'Confronto di verifiche di stabilità eseguite con SSAP':
        'Comparación de análisis de estabilidad realizados con SSAP',
    'Nello scenario {nomi}':
        'En el escenario {nomi}',
    'Negli scenari {nomi}':
        'En los escenarios {nomi}',
    'Per lo scenario {nomi}':
        'Para el escenario {nomi}',
    'Per gli scenari {nomi}':
        'Para los escenarios {nomi}',
    # revisione tecnica 2026-11-14 (2)
    "SSAP Scenario Manager è uno strumento indipendente di aggregazione e confronto dei risultati di SSAP: non è il motore di calcolo SSAP, non ricalcola i fattori di sicurezza e non sostituisce le verifiche eseguite con SSAP. Tutti i valori di input e i risultati sono letti dai file prodotti da SSAP; differenze, percentuali, statistiche, mappe ΔFs e grandezze geometriche sono elaborazioni dello Scenario Manager su quei dati e sono indicate come tali. L'interpretazione geotecnica dei risultati resta al progettista.":
        'SSAP Scenario Manager es una herramienta independiente de agregación y comparación de los resultados de SSAP: no es el motor de cálculo SSAP, no recalcula los factores de seguridad y no sustituye los análisis realizados con SSAP. Todos los valores de entrada y los resultados se leen de los archivos producidos por SSAP; diferencias, porcentajes, estadísticas, mapas ΔFs y magnitudes geométricas son elaboraciones de Scenario Manager sobre esos datos y se indican como tales. La interpretación geotécnica de los resultados corresponde al proyectista.',
    'I dati di input letti dai report non presentano differenze fra gli scenari.':
        'Los datos de entrada leídos de los informes no presentan diferencias entre los escenarios.',
    'Rispetto allo scenario di riferimento, i dati di input letti dai report differiscono per: {cat}.':
        'Respecto al escenario de referencia, los datos de entrada leídos de los informes difieren en: {cat}.',
    'Trattamento dei dati delle mappe ΔFs':
        'Tratamiento de los datos de los mapas ΔFs',
    "Elaborazione dello Scenario Manager. Saturate: celle con Fs locale maggiore di 10 (anche il valore 50 che SSAP scrive dove non c'è rottura), limitato a 10 come nella scala di SSAP; se la cella è saturata in entrambe le mappe la differenza vale 0 anche quando i valori originali sono diversi. Valore stimato: cella vuota isolata in una delle due mappe, riempita con la media delle celle vicine. Le percentuali sono riferite alle celle confrontate.":
        'Elaboración de Scenario Manager. Saturadas: celdas con Fs local mayor que 10 (incluido el valor 50 que SSAP escribe donde no hay rotura), limitado a 10 como en la escala de SSAP; si la celda está saturada en ambos mapas la diferencia vale 0 aunque los valores originales sean distintos. Valor estimado: celda vacía aislada en uno de los dos mapas, rellenada con la media de las celdas vecinas. Los porcentajes se refieren a las celdas comparadas.',
    'Data del file':
        'Fecha del archivo',
    'Report generato con {app} {ver} (strumento indipendente di aggregazione e confronto) il {d} alle {h}':
        'Informe generado con {app} {ver} (herramienta independiente de agregación y comparación) el {d} a las {h}',
    'Mappa':
        'Mapa',
    'Celle confrontate':
        'Celdas comparadas',
    'Saturate (> 10) in almeno una mappa':
        'Saturadas (> 10) en al menos un mapa',
    'Saturate in entrambe (ΔFs = 0)':
        'Saturadas en ambos (ΔFs = 0)',
    'Con valore stimato dal programma':
        'Con valor estimado por el programa',
    'Escluse (valore in una sola mappa)':
        'Excluidas (valor en un solo mapa)',
    "Percorsi relativi alla cartella «{cartella}» che contiene gli scenari. SHA-256: prime 12 cifre dell'impronta del file di report, per verificare che il file non sia cambiato dopo la generazione di questo documento.":
        'Rutas relativas a la carpeta «{cartella}» que contiene los escenarios. SHA-256: primeras 12 cifras de la huella del archivo de informe, para comprobar que el archivo no ha cambiado después de generar este documento.',
    'Per ciascuno scenario sono riportati i dati di input, i risultati principali, le superfici critiche e i diagrammi di dettaglio; il capitolo di confronto evidenzia le differenze di input rispetto allo scenario di riferimento («{ref}») e le corrispondenti variazioni dei fattori di sicurezza.':
        'Para cada escenario se presentan los datos de entrada, los resultados principales, las superficies críticas y los diagramas de detalle; el capítulo de comparación destaca las diferencias de entrada respecto al escenario de referencia («{ref}») y las variaciones correspondientes de los factores de seguridad.',
    'Il presente documento riporta il confronto dei risultati di {n} verifiche di stabilità eseguite con il codice di calcolo SSAP (Slope Stability Analysis Program, L. Borselli).':
        'El presente documento presenta la comparación de los resultados de {n} análisis de estabilidad realizados con el código de cálculo SSAP (Slope Stability Analysis Program, L. Borselli).',
    'Elaborato comparativo – i risultati sono quelli calcolati da SSAP':
        'Documento comparativo – los resultados son los calculados por SSAP',
})

# scala delle mappe ΔFs: comune / adattata / entrambe, aggiunte 2026-11-16
ES.update({
    'scala ±{l}, comune a tutte le mappe':
        'escala ±{l}, común a todos los mapas',
    'scala ±{l}, adattata a questa mappa':
        'escala ±{l}, ajustada a este mapa',
})

# mappa del Fs locale a curve iso-Fs, aggiunte 2026-11-16
ES.update({
    'curve iso-Fs':
        'curvas iso-FS',
    'curve iso-OSR':
        'curvas iso-OSR',
    'Curve iso-Fs locale – {nome}':
        'Curvas iso-FS local – {nome}',
    'Curve iso-OSR locale – {nome}':
        'Curvas iso-OSR local – {nome}',
})

# mappa ΔFs filtrata per numero di campioni per cella (fsmap.tmp), aggiunte 2026-11-17
ES.update({
    'campioni per cella non disponibili ({motivo})':
        'muestras por celda no disponibles ({motivo})',
    'solo celle con almeno {k} campioni in entrambe le mappe: {n} su {tot} ({p}%)':
        'solo celdas con al menos {k} muestras en ambos mapas: {n} de {tot} ({p}%)',
    'nessuna cella con almeno {k} campioni in entrambe le mappe':
        'ninguna celda con al menos {k} muestras en ambos mapas',
    'fsmap.tmp non trovato':
        'fsmap.tmp no encontrado',
    'fsmap.tmp vuoto':
        'fsmap.tmp vacío',
    "fsmap.tmp è di un'altra analisi (Fs minimo {a} invece di {b})":
        'fsmap.tmp pertenece a otro análisis (FS mínimo {a} en lugar de {b})',
    'fsmap.tmp non letto: {exc}':
        'fsmap.tmp no leído: {exc}',
})

# decimali e approssimazione dei fattori di sicurezza, aggiunte 2026-11-29
ES.update({
    'arrotondati al valore più vicino':
        'redondeados al valor más cercano',
    'approssimati per difetto':
        'aproximados por defecto',
    '1 decimale':
        '1 decimal',
    '{d} decimali':
        '{d} decimales',
    'I fattori di sicurezza calcolati da SSAP sono riportati con {dec}, {come}; le variazioni percentuali e i confronti con il Fs di riferimento sono calcolati sui valori di SSAP non approssimati.':
        'Los factores de seguridad calculados por SSAP se presentan con {dec}, {come}; las variaciones porcentuales y las comparaciones con el FS de referencia se calculan sobre los valores de SSAP sin aproximar.',
})
