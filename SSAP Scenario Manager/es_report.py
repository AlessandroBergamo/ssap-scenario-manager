"""Traduzioni spagnole del report Word.

ES: frase italiana del programma -> spagnolo (usato da tr()).
ES_VALUES: testo scritto da SSAP nel report -> spagnolo (usato da tv()).
Spagnolo tecnico neutro / messicano. Generato dai dizionari inglesi en_*.py
(stesse chiavi): una frase nuova va aggiunta in entrambi."""

ES = {
    'Figura': 'Figura',
    'Tabella': 'Tabla',
    'Pagina': 'Página',
    'di': 'de',
    'Verifica di stabilità del pendio': 'Análisis de estabilidad del talud',
    'Confronto dei risultati delle analisi SSAP': 'Comparación de los resultados de los análisis SSAP',
    'Committente': 'Cliente',
    'Località': 'Ubicación',
    'Tecnico': 'Responsable técnico',
    'Data': 'Fecha',
    'Revisione': 'Revisión',
    'Scenari confrontati': 'Escenarios comparados',
    'Analisi di stabilità eseguite con SSAP {ver} (build {build}) – L. Borselli, www.ssap.eu': 'Análisis de estabilidad realizados con SSAP {ver} (build {build}) – L. Borselli, www.ssap.eu',
    'Report generato con {app} {ver} il {d} alle {h}': 'Informe generado con {app} {ver} el {d} a las {h}',
    'Indice': 'Índice',
    'Sommario: aprire il documento in Word e premere F9 per aggiornarlo.': 'Índice: abra el documento en Word y presione F9 para actualizarlo.',
    '1. Premessa': '1. Introducción',
    "Il presente documento riporta il confronto dei risultati di {n} verifiche di stabilità eseguite con il codice di calcolo SSAP (Slope Stability Analysis Program, L. Borselli). Gli scenari differiscono per i parametri del modello, i valori dei parametri geotecnici, le condizioni di carico e/o il motore di ricerca delle superfici di scivolamento adottato.\n\nPer ciascuno scenario sono riportati i dati di input, i risultati principali, le superfici critiche e i diagrammi di dettaglio; il capitolo di confronto evidenzia le differenze di input rispetto allo scenario di riferimento («{ref}») e l'effetto sui fattori di sicurezza.": 'El presente documento compara los resultados de {n} análisis de estabilidad realizados con el código de cálculo SSAP (Slope Stability Analysis Program, L. Borselli). Los escenarios difieren en los parámetros del modelo, los valores de los parámetros geotécnicos, las condiciones de carga y/o el motor de búsqueda adoptado para las superficies de deslizamiento.\n\nPara cada escenario se presentan los datos de entrada, los resultados principales, las superficies críticas y los diagramas de detalle; el capítulo de comparación destaca las diferencias de entrada respecto al escenario de referencia («{ref}») y su efecto en los factores de seguridad.',
    '2. Scenari analizzati': '2. Escenarios analizados',
    '(rif.)': '(ref.)',
    'Sì': 'Sí',
    'No': 'No',
    'Scenario': 'Escenario',
    'Motore di ricerca': 'Motor de búsqueda',
    'Metodo': 'Método',
    'Rid. NTC': 'Red. NTC',
    'Elenco degli scenari analizzati': 'Lista de los escenarios analizados',
    'Note sugli scenari:': 'Notas sobre los escenarios:',
    '3. Sintesi dei risultati': '3. Síntesis de resultados',
    'Verificato': 'Verificado',
    'Non verificato': 'No verificado',
    'rif.': 'ref.',
    'Fs progetto': 'Fs de diseño',
    'ΔFs vs rif.': 'ΔFS vs ref.',
    'Margine (kN/m)': 'Margen (kN/m)',
    'Esito': 'Resultado',
    'Riepilogo dei fattori di sicurezza minimi': 'Resumen de los factores de seguridad mínimos',
    'Margine: surplus minimo (+) o deficit massimo (−) di resistenza fra le 10 superfici critiche rispetto a Fs di progetto, per metro di fronte.': 'Margen: superávit mínimo (+) o déficit máximo (−) de resistencia entre las 10 superficies críticas respecto al Fs de diseño, por metro de ancho del talud.',
    'Grafici di sintesi': 'Gráficas de síntesis',
    'Fattore di sicurezza minimo per scenario (LEM e SRM) e confronto con Fs di progetto': 'Factor de seguridad mínimo por escenario (LEM y SRM) y comparación con el Fs de diseño',
    'Sovrapposizione delle superfici di scivolamento a Fs minimo dei diversi scenari': 'Superposición de las superficies de deslizamiento de Fs mínimo de los escenarios',
    'Dispersione dei Fs delle 10 superfici critiche di ciascuno scenario (il segmento orizzontale indica il minimo)': 'Dispersión de los Fs de las 10 superficies críticas de cada escenario (el segmento horizontal indica el mínimo)',
    '4. Confronto dei dati di input': '4. Comparación de los datos de entrada',
    'Nelle tabelle seguenti le celle evidenziate in giallo indicano i valori che differiscono dallo scenario di riferimento S{i} («{ref}»).': 'En las tablas siguientes, las celdas resaltadas en amarillo indican los valores que difieren del escenario de referencia S{i} («{ref}»).',
    '4.1 Parametri di ricerca e di calcolo': '4.1 Parámetros de búsqueda y de cálculo',
    'Parametro': 'Parámetro',
    'Confronto dei parametri di ricerca e di calcolo': 'Comparación de los parámetros de búsqueda y de cálculo',
    '4.2 Parametri geotecnici degli strati': '4.2 Parámetros geotécnicos de los estratos',
    'Per gli scenari con riduzione NTC2018/EC7 attiva i valori riportati sono quelli di progetto, già ridotti con i coefficienti parziali (γφ = 1.25; γc = 1.25; γcu = 1.4), così come riportati nel report di SSAP.': 'Para los escenarios con la reducción NTC2018/EC7 activa, los valores mostrados son de diseño, ya reducidos con los factores parciales (γφ = 1.25; γc = 1.25; γcu = 1.4), tal como aparecen en el informe de SSAP.',
    'Strato {st} – parametri geotecnici': 'Estrato {st} – parámetros geotécnicos',
    'Discontinuità per il criterio JRC (Barton-Bandis, 1991) presenti negli scenari {names}': 'Discontinuidades para el criterio JRC (Barton-Bandis, 1991) presentes en los escenarios {names}',
    '; i dati sono gli stessi in tutti questi scenari': '; los datos son los mismos en todos estos escenarios',
    ' (tabelle nelle schede dei singoli scenari).': ' (tablas en las fichas de cada escenario).',
    '4.3 Geometria, falda e gestione degli acquiferi': '4.3 Geometría, nivel freático y gestión de acuíferos',
    'La geometria del pendio (superfici degli strati) è la stessa in tutti gli scenari.': 'La geometría del talud (límites de los estratos) es la misma en todos los escenarios.',
    'Geometria modificata rispetto al riferimento negli scenari:': 'Geometría modificada respecto a la referencia en los escenarios:',
    'La superficie piezometrica è la stessa in tutti gli scenari.': 'La superficie piezométrica es la misma en todos los escenarios.',
    'Superficie piezometrica modificata negli scenari:': 'Superficie piezométrica modificada en los escenarios:',
    '4.{sub} Interventi di stabilizzazione': '4.{sub} Obras de estabilización',
    '4.{sub} Variazioni rispetto allo scenario di riferimento': '4.{sub} Cambios respecto al escenario de referencia',
    'S{i} – {label}  (Fs = {fs}; rif. {fs_ref})': 'S{i} – {label}  (Fs = {fs}; ref. {fs_ref})',
    'Nessuna differenza nei dati di input riportati nel report.': 'Sin diferencias en los datos de entrada reportados en el informe.',
    'Confronto della falda e dei parametri di gestione degli acquiferi': 'Comparación del nivel freático y de los parámetros de gestión de acuíferos',
    'Dissipazione: funzione di dissipazione superficiale della pressione dei fluidi di SSAP (coefficienti A e K, pressione minima Uo,min). Filtrazione: effetto delle forze di filtrazione legate al moto della falda.': 'Disipación: función de disipación superficial de la presión de fluidos de SSAP (coeficientes A y K, presión mínima Uo,min). Filtración: efecto de las fuerzas de filtración debidas al flujo del agua subterránea.',
    'Superfici piezometriche dei diversi scenari a confronto': 'Superficies piezométricas de los escenarios comparadas',
    'Intervento': 'Obra de estabilización',
    'Confronto degli interventi di stabilizzazione': 'Comparación de las obras de estabilización',
    "Interazione: la superficie a Fs minimo di ciascuno scenario interseca l'intervento e ne mobilita la reazione (risultati di interazione del report SSAP). Per tiranti e reti, lunghezze, inclinazioni e resistenze sono riportati come intervallo minimo…massimo.": 'Interacción: la superficie de Fs mínimo de cada escenario intersecta la obra y moviliza su reacción (resultados de interacción del informe SSAP). Para anclajes y mallas, longitudes, inclinaciones y resistencias se indican como intervalo mínimo…máximo.',
    '5. Confronto dei risultati di dettaglio': '5. Comparación de los resultados de detalle',
    'Grafico Fs locale': 'Gráfica de Fs local',
    'Fattore di sicurezza locale (qFEM e p-qPATH) lungo la superficie critica di ciascuno scenario': 'Factor de seguridad local (qFEM y p-qPATH) a lo largo de la superficie crítica de cada escenario',
    'Pressione dei pori U alla base dei conci lungo la superficie critica (scenari con U > 0)': 'Presión de poro U en la base de las dovelas a lo largo de la superficie crítica (escenarios con U > 0)',
    'Strato {st} – inviluppo di rottura non lineare Hoek et al. (2002) e angolo di attrito equivalente': 'Estrato {st} – envolvente de falla no lineal de Hoek et al. (2002) y ángulo de fricción equivalente',
    'Confronto palificate': 'Comparación de pilotes',
    'Palificate – inviluppi SSAP a confronto in funzione della profondità H (scenari {names})': 'Filas de pilotes – envolventes SSAP comparadas en función de la profundidad H (escenarios {names})',
    '{chap}. Schede dei singoli scenari': '{chap}. Fichas de cada escenario',
    'Scheda scenario {i}/{total}: {label}': 'Ficha del escenario {i}/{total}: {label}',
    'Cartella': 'Carpeta',
    'Report SSAP': 'Informe SSAP',
    'File modello': 'Archivo del modelo',
    'Data analisi': 'Fecha del análisis',
    'Metodo di calcolo': 'Método de cálculo',
    'Superfici generate': 'Superficies generadas',
    'Kh / Kv': 'Kh / Kv',
    'Riduzione NTC2018/EC7': 'Reducción NTC2018/EC7',
    'Attiva': 'Activa',
    'Non attiva': 'No activa',
    'Falda': 'Nivel freático',
    'Fs minimo (LEM)': 'Fs mínimo (LEM)',
    'Fs minimo (SRM)': 'Fs mínimo (SRM)',
    'Esito analisi': 'Resultado del análisis',
    'Interventi': 'Obras de estabilización',
    'Discontinuità JRC': 'Discontinuidades JRC',
    '{n} famiglie (strati {strata})': '{n} familias (estratos {strata})',
    'Anomalie di calcolo': 'Anomalías de cálculo',
    'Voce': 'Concepto',
    'Valore': 'Valor',
    'S{i} – dati principali': 'S{i} – datos principales',
    'S{i} – sezione del pendio con le 10 superfici a minor Fs': 'S{i} – sección del talud con las 10 superficies de menor Fs',
    ' e gli interventi di stabilizzazione': ' y las obras de estabilización',
    'S{i} – {label}: zona degli interventi': 'S{i} – {label}: zona de las obras de estabilización',
    'S{i} – dettaglio della zona degli interventi (T = tiranti, tratto spesso cementato; R = reti in aderenza; P = palificate)': 'S{i} – detalle de la zona de las obras (T = anclajes, trazo grueso = longitud de bulbo; R = mallas ancladas; P = filas de pilotes)',
    'S{i} – discontinuità per il criterio JRC (Barton-Bandis, 1991)': 'S{i} – discontinuidades para el criterio JRC (Barton-Bandis, 1991)',
    'X iniziale (m)': 'X inicial (m)',
    'X finale (m)': 'X final (m)',
    'Nodi': 'Nodos',
    'S{i} – le 10 superfici con Fs minore': 'S{i} – las 10 superficies con menor Fs',
    'Bilancio (kN/m)': 'Balance (kN/m)',
    'S{i} – analisi del deficit/surplus di resistenza rispetto a Fs progetto = {fs}': 'S{i} – análisis de déficit/superávit de resistencia respecto al Fs de diseño = {fs}',
    'S{i} – sforzi di taglio agenti e resistenti lungo la superficie critica': 'S{i} – esfuerzos cortantes actuantes y resistentes a lo largo de la superficie crítica',
    'Assente': 'Ausente',
    'Presente': 'Presente',
    ', effetto di filtrazione attivo': ', efecto de filtración activo',
    ', effetto di filtrazione non considerato': ', efecto de filtración no considerado',
    '; U max sulla superficie critica = {u} kPa': '; U máx. en la superficie crítica = {u} kPa',
    'Mappa pressioni fluidi S{i}': 'Mapa de presiones de fluidos S{i}',
    'S{i} – pressioni dei fluidi Uo nel pendio (dati SSAP fluidmap_final.tmp; le celle vuote fra punti di calcolo vicini sono interpolate)': 'S{i} – presiones de fluidos Uo en el talud (datos SSAP fluidmap_final.tmp; las celdas vacías entre puntos de cálculo cercanos se interpolan)',
    'Mappa delle pressioni dei fluidi non disegnata: {e}': 'Mapa de presiones de fluidos no dibujado: {e}',
    'S{i} – mappa delle pressioni dei fluidi Uo prodotta da SSAP (fluid_map_local.pdf)': 'S{i} – mapa de presiones de fluidos Uo generado por SSAP (fluid_map_local.pdf)',
    'Mappa pressioni fluidi SSAP non convertita: {e}': 'Mapa de presiones de fluidos SSAP no convertido: {e}',
    'Palificate S{i}': 'Pilotes S{i}',
    'S{i} – Palificate': 'S{i} – Pilotes',
    'Metodo di calcolo adottato da SSAP: {m}.': 'Método de cálculo adoptado por SSAP: {m}.',
    'X testa (m)': 'X cabeza (m)',
    'Y testa (m)': 'Y cabeza (m)',
    'Interasse D1 (m)': 'Separación D1 (m)',
    'Apertura D2 (m)': 'Abertura D2 (m)',
    'S{i} – palificate presenti nel modello': 'S{i} – filas de pilotes presentes en el modelo',
    'Palificata N.{n} – {txt}.': 'Fila de pilotes n.º {n} – {txt}.',
    'Grandezza (report SSAP)': 'Magnitud (informe SSAP)',
    'S{i} – palificata N.{n}: azioni e reazioni sulla superficie a Fs minimo': 'S{i} – fila de pilotes n.º {n}: acciones y reacciones sobre la superficie de Fs mínimo',
    'S{i} – palificate: grandezze mobilitate in funzione della profondità H di intersezione delle superfici generate': 'S{i} – filas de pilotes: magnitudes movilizadas en función de la profundidad H de intersección de las superficies generadas',
    ' ({n} intersezioni)': ' ({n} intersecciones)',
    "Ogni punto è l'intersezione tra una superficie generata e la palificata. Per Fpmob*, alphaM*, Qzmin* (forza mobilitata in testa al palo) e Qzmax* (forza mobilitata alla profondità H) il valore di progetto si legge sull'inviluppo superiore; per Fs sull'inviluppo inferiore (Manuale SSAP, par. 2.4.5.3).": 'Cada punto es la intersección entre una superficie generada y la fila de pilotes. Para Fpmob*, alphaM*, Qzmin* (fuerza movilizada en la cabeza del pilote) y Qzmax* (fuerza movilizada a la profundidad H) el valor de diseño se lee en la envolvente superior; para Fs en la envolvente inferior (Manual SSAP, apdo. 2.4.5.3).',
    'S{i} – valori degli inviluppi SSAP delle palificate (passo {step} m, interpolati dai nodi spline; Fs: inviluppo inferiore)': 'S{i} – valores de las envolventes SSAP de los pilotes (paso {step} m, interpolados de los nodos spline; Fs: envolvente inferior)',
    '{n} palificata': '{n} fila de pilotes',
    '{n} palificate': '{n} filas de pilotes',
    '{n} tirante': '{n} anclaje',
    '{n} tiranti': '{n} anclajes',
    '{n} rete in aderenza (wiremesh)': '{n} malla anclada (wiremesh)',
    '{n} reti in aderenza (wiremesh)': '{n} mallas ancladas (wiremesh)',
    'palificate': 'filas de pilotes',
    'tiranti': 'anclajes',
    'reti': 'mallas',
    '; superficie a Fs minimo in interazione con: ': '; superficie de Fs mínimo en interacción con: ',
    '; nessuna interazione con la superficie a Fs minimo': '; sin interacción con la superficie de Fs mínimo',
    'Tiranti S{i}': 'Anclajes S{i}',
    'S{i} – Tiranti e ancoraggi': 'S{i} – Anclajes y tirantes',
    'Tipo': 'Tipo',
    'distribuzione della forza resistente': 'distribución de la fuerza resistente',
    'calcolo automatico della mobilizzazione': 'cálculo automático de la movilización',
    'S{i} – tiranti/ancoraggi presenti nel modello': 'S{i} – anclajes presentes en el modelo',
    "β: inclinazione rispetto all'orizzontale; T: tensione di progetto per metro di fronte; L cementata: percentuale della lunghezza con fondazione cementata; K: coefficiente di riduzione della forza in testa all'ancoraggio.": 'β: inclinación respecto a la horizontal; T: tensión de diseño por metro de ancho del talud; L cementada: porcentaje de la longitud con bulbo cementado; K: factor de reducción de la fuerza en la cabeza del anclaje.',
    'S{i} – interazioni dei tiranti con la superficie a Fs minimo (report SSAP)': 'S{i} – interacción de los anclajes con la superficie de Fs mínimo (informe SSAP)',
    'Reti in aderenza S{i}': 'Mallas ancladas S{i}',
    'S{i} – Reti in aderenza (wiremesh)': 'S{i} – Mallas ancladas (wiremesh)',
    'S{i} – reti in aderenza ancorate presenti nel modello': 'S{i} – mallas ancladas presentes en el modelo',
    'Tr: resistenza limite a trazione della rete; α mob.: coefficiente di mobilizzazione della resistenza a trazione; εR: deformazione limite a trazione; FsT: Fs di progetto della resistenza allo sfilamento dei rinforzi di fissaggio; Trt, εRt: resistenza e deformazione limite trasversali (Manuale SSAP, par. 2.4.6).': 'Tr: resistencia última a tracción de la malla; α mob.: factor de movilización de la resistencia a tracción; εR: deformación última a tracción; FsT: Fs de diseño contra el arrancamiento de los refuerzos de fijación; Trt, εRt: resistencia y deformación últimas transversales (Manual SSAP, apdo. 2.4.6).',
    'S{i} – interazioni delle reti con la superficie a Fs minimo (report SSAP)': 'S{i} – interacción de las mallas con la superficie de Fs mínimo (informe SSAP)',
    'Mappa {k} non convertita: {e}': 'Mapa {k} no convertido: {e}',
    'S{i} – mappe del fattore di sicurezza locale prodotte da SSAP ({maps})': 'S{i} – mapas del factor de seguridad local generados por SSAP ({maps})',
    '{chap}. Conclusioni': '{chap}. Conclusiones',
    '[Inserire le considerazioni conclusive del tecnico.]': '[Insertar las consideraciones finales del responsable técnico.]',
    'Appendice A – Tabelle complete della superficie critica': 'Apéndice A – Tablas completas de la superficie crítica',
    'Tabelle complete {i}/{n}': 'Tablas completas {i}/{n}',
    'parametri dei conci': 'parámetros de las dovelas',
    'diagramma delle forze': 'diagrama de fuerzas',
    'sforzi di taglio': 'esfuerzos cortantes',
    'S{i} – strato {st}: parametri equivalenti Hoek et al. (2002)': 'S{i} – estrato {st}: parámetros equivalentes Hoek et al. (2002)',
    'Fonte dei dati': 'Fuente de los datos',
    'Report SSAP di origine': 'Informe SSAP de origen',
    'File di origine dei dati': 'Archivos de origen de los datos',
    'Copertina': 'Portada',
    'Premessa': 'Introducción',
    'Scenari': 'Escenarios',
    'Sintesi': 'Síntesis',
    'Confronto input': 'Comparación de entrada',
    'Confronto dettaglio': 'Comparación de detalle',
    'Schede scenari': 'Fichas de escenarios',
    'Salvataggio documento Word': 'Guardando documento Word',
    'Nessuno scenario selezionato': 'Ningún escenario seleccionado',
    'Aggiornamento indice': 'Actualizando índice',
    ' ed esportazione {names}': ' y exportando {names}',
    'Completato': 'Completado',
    'Modello del pendio': 'Modelo del talud',
    'Dimensioni della massa instabile delimitata dalla superficie a Fs minimo': 'Dimensiones de la masa inestable delimitada por la superficie de Fs mínimo',
    'Peso: somma dei pesi dei conci riportati da SSAP. Area: area compresa fra la superficie di scivolamento e la topografia. Profondità: massima distanza verticale fra topografia e superficie. Valori per metro di larghezza del pendio.': 'Peso: suma de los pesos de las dovelas reportados por SSAP. Área: área comprendida entre la superficie de deslizamiento y la topografía. Profundidad: distancia vertical máxima entre la topografía y la superficie. Valores por metro de ancho del talud.',
    'La figura seguente mostra il modello del pendio: geometria degli strati, falda e interventi di stabilizzazione, uguali in tutti gli scenari.': 'La figura siguiente muestra el modelo del talud: geometría de los estratos, nivel freático y obras de estabilización, iguales en todos los escenarios.',
    'Gli scenari non condividono tutti lo stesso modello (geometria, falda o interventi): le figure seguenti mostrano ciascun modello e gli scenari che lo utilizzano.': 'No todos los escenarios comparten el mismo modelo (geometría, nivel freático u obras de estabilización): las figuras siguientes muestran cada modelo y los escenarios que lo utilizan.',
    'Variazione percentuale del fattore di sicurezza rispetto allo scenario di riferimento': 'Variación porcentual del factor de seguridad respecto al escenario de referencia',
    'Categorie di dati di input modificate in ciascuno scenario rispetto al riferimento, con il Fs minimo ottenuto (per i parametri geotecnici si confrontano i valori caratteristici, indipendentemente dalla riduzione NTC)': 'Categorías de datos de entrada modificadas en cada escenario respecto a la referencia, con el Fs mínimo obtenido (los parámetros geotécnicos se comparan como valores característicos, independientemente de la reducción NTC)',
    'Forze resistenti (FTR) e agenti (FTA) lungo la superficie a Fs minimo e bilancio di resistenza rispetto a Fs di progetto (analisi deficit/surplus di SSAP)': 'Fuerzas resistentes (FTR) y actuantes (FTA) a lo largo de la superficie de Fs mínimo y balance de resistencia respecto al Fs de diseño (análisis de déficit/superávit de SSAP)',
    'Fs min': 'Fs mín',
    'Peso W (kN/m)': 'Peso W (kN/m)',
    'Area (m²/m)': 'Área (m²/m)',
    'Lunghezza (m)': 'Longitud (m)',
    'Prof. max (m)': 'Prof. máx. (m)',
    'Estensione X (m)': 'Extensión X (m)',
    'Dimensioni della massa instabile per scenario': 'Dimensiones de la masa inestable por escenario',
    'Modello del pendio: stratigrafia (strati e lenti numerati come in SSAP, parametri caratteristici in legenda), falda e interventi': 'Modelo del talud: estratigrafía (estratos y lentes numerados como en SSAP, parámetros característicos en la leyenda), nivel freático y obras de estabilización',
    'Modello del pendio: geometria degli strati, falda e interventi': 'Modelo del talud: geometría de los estratos, nivel freático y obras de estabilización',
    '(scenari {s})': '(escenarios {s})',
}

ES_VALUES = {
    'Surplus': 'Superávit',
    'Deficit': 'Déficit',
    'SURPLUS di RESISTENZA!': '¡SUPERÁVIT de RESISTENCIA!',
    'DEFICIT di RESISTENZA!': '¡DÉFICIT de RESISTENCIA!',
    'NESSUNA INTERSEZIONE VALIDA CON LA SUPERFICIE di FS minimo': 'No hay intersección válida con la superficie de Fs mínimo',
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema di Tiranti e/o Chiodi': 'No hay intersección ni interacción entre la superficie de Fs mínimo y el sistema de anclajes/clavos',
    'Nessuna Intersezione e interazione tra superficie con FS minimo e Sistema Wiremesh. Oppure, sistema wiremesh + Tiranti messo in crisi da eccesso di resistenza rete rispetto a resistenza tiranti. In questo caso ridurre il coefficiente di mobilizzazione massima della resistenza delle rete': 'No hay intersección ni interacción entre la superficie de Fs mínimo y el sistema de malla anclada. O bien, el sistema malla + anclajes falló porque la resistencia de la malla supera la resistencia de los anclajes; en este caso reduzca el factor de movilización máxima de la resistencia de la malla',
    'Passivi': 'Pasivos',
    'Attivi': 'Activos',
    'Trapezoidale': 'Trapezoidal',
    'Uniforme': 'Uniforme',
    'Triangolare': 'Triangular',
    'Attivata': 'Activada',
    'Disattivata': 'Desactivada',
    'Numero Tirante': 'Número de anclaje',
    'Progressiva intersezione tra Tirante e sup. di scivolamento': 'Cadenamiento de la intersección anclaje–superficie de deslizamiento',
    'Quota intersezione tra Tirante e sup. di scivolamento': 'Cota de la intersección anclaje–superficie de deslizamiento',
    'Tipo tirante 1=PASSIVO , 2=ATTIVO': 'Tipo de anclaje 1=PASIVO, 2=ACTIVO',
    'Tensione di Progetto **': 'Tensión de diseño **',
    'Reazione Mobilitata - componente Orizzontale': 'Reacción movilizada – componente horizontal',
    'Reazione Mobilitata - componente Verticale': 'Reacción movilizada – componente vertical',
    'Angolo pendenza locale superficie scivolamento nel punto di intersezione': 'Inclinación local de la superficie de deslizamiento en el punto de intersección',
    'Angolo Tirante': 'Ángulo del anclaje',
    'Coefficiente distribuzione trazione lungo fondazione': 'Factor de distribución de tensión a lo largo del bulbo',
    'Coefficiente mobilizzazione tensione nominale di progetto': 'Factor de movilización de la tensión nominal de diseño',
}


# terre armate (geosintetici/geogriglie), aggiunte 2026-11-12
ES.update({
    ' G = geosintetici (terre armate), tratteggio = risvolti.':
        ' G = geosintéticos (suelo reforzado), trazos = retornos.',
    '{n} geosintetico (terra armata)':
        '{n} geosintético (suelo reforzado)',
    '{n} geosintetici (terra armata)':
        '{n} geosintéticos (suelo reforzado)',
    'geosintetici':
        'geosintéticos',
    'Geosintetici attraversati: numero di geosintetici il cui tratto principale è intersecato geometricamente dalla superficie a Fs minimo (controllo del programma, indipendente dalla tabella di interazione di SSAP).':
        'Geosintéticos atravesados: número de geosintéticos cuyo tramo principal es intersectado geométricamente por la superficie de Fs mínimo (control del programa, independiente de la tabla de interacción de SSAP).',
    'Terre armate S{i}':
        'Suelo reforzado S{i}',
    'S{i} – Terre armate: geosintetici e geogriglie':
        'S{i} – Suelo reforzado: geosintéticos y geomallas',
    '{n} livelli di rinforzo, teste da Y = {y0} a {y1} m; resistenza di progetto complessiva ΣT = {t} kN/m':
        '{n} niveles de refuerzo, cabezas de Y = {y0} a {y1} m; resistencia de diseño total ΣT = {t} kN/m',
    'procedura automatica di mobilizzazione della forza: {v}':
        'procedimiento automático de movilización de la fuerza: {v}',
    'S{i} – geosintetici/geogriglie presenti nel modello':
        'S{i} – geosintéticos/geomallas presentes en el modelo',
    "X, Y: testa del geosintetico sul paramento; L: lunghezza del rinforzo (orizzontale, verso l'interno del pendio); T: resistenza a trazione di progetto; fb: coefficiente di interazione suolo-rinforzo per lo sfilamento (pullout); fds: coefficiente di riduzione per lo scivolamento diretto (direct sliding); Lws, Lwd: lunghezze dei risvolti sinistro e destro; ω: coefficiente di riduzione di T per la resistenza al punzonamento della faccia del risvolto (Manuale SSAP, par. 2.4.4 e 3.4.4).":
        'X, Y: cabeza del geosintético en el paramento; L: longitud del refuerzo (horizontal, hacia el interior del talud); T: resistencia a tracción de diseño; fb: coeficiente de interacción suelo-refuerzo para el arrancamiento (pullout); fds: coeficiente de reducción por deslizamiento directo (direct sliding); Lws, Lwd: longitudes de los retornos izquierdo y derecho; ω: coeficiente de reducción de T para la resistencia al punzonamiento de la cara del retorno (Manual SSAP, sec. 2.4.4 y 3.4.4).',
    'Controllo geometrico: la superficie a Fs minimo attraversa {n} geosintetici{elenco}.':
        'Control geométrico: la superficie de Fs mínimo atraviesa {n} geosintéticos{elenco}.',
    'S{i} – interazioni dei geosintetici con la superficie a Fs minimo (report SSAP)':
        'S{i} – interacciones de los geosintéticos con la superficie de Fs mínimo (informe SSAP)',
    'Controllo geometrico: la superficie a Fs minimo non attraversa nessun geosintetico.':
        'Control geométrico: la superficie de Fs mínimo no atraviesa ningún geosintético.',
})


# sovraccarichi in superficie, aggiunte 2026-11-12
ES.update({
    ', sovraccarichi in superficie (Q)':
        ', sobrecargas en superficie (Q)',
    '; Q = sovraccarichi in superficie':
        '; Q = sobrecargas en superficie',
    '4.{sub} Sovraccarichi in superficie':
        '4.{sub} Sobrecargas en superficie',
    'Confronto dei sovraccarichi in superficie':
        'Comparación de las sobrecargas en superficie',
    "q: intensità del carico distribuito (da q in X1 a q in X2, variazione lineare); α: inclinazione del carico rispetto all'orizzontale (90° = verticale); risultante: (q1 + q2)/2 × (X2 − X1) per metro di fronte.":
        'q: intensidad de la carga distribuida (de q en X1 a q en X2, variación lineal); α: inclinación de la carga respecto a la horizontal (90° = vertical); resultante: (q1 + q2)/2 × (X2 − X1) por metro de frente.',
    'Q{n}: {q} kPa da X = {x1} a {x2} m, α = {a}°':
        'Q{n}: {q} kPa de X = {x1} a {x2} m, α = {a}°',
    'Sovraccarichi S{i}':
        'Sobrecargas S{i}',
    'S{i} – Sovraccarichi in superficie':
        'S{i} – Sobrecargas en superficie',
    '{n} zone di carico; risultante complessiva {t} kN/m per metro di fronte.':
        '{n} zonas de carga; resultante total {t} kN/m por metro de frente.',
    'S{i} – sovraccarichi in superficie presenti nel modello':
        'S{i} – sobrecargas en superficie presentes en el modelo',
    "X1, X2: estremi della zona di carico; q: carico distribuito agli estremi (kPa), con variazione lineare; α: inclinazione del carico rispetto all'orizzontale (90° = verticale); WsH, WsV: componenti orizzontale e verticale della forza unitaria agli estremi calcolate da SSAP (Manuale SSAP, par. 3.4.2).":
        'X1, X2: extremos de la zona de carga; q: carga distribuida en los extremos (kPa), con variación lineal; α: inclinación de la carga respecto a la horizontal (90° = vertical); WsH, WsV: componentes horizontal y vertical de la fuerza unitaria en los extremos calculadas por SSAP (Manual SSAP, sec. 3.4.2).',
    '{n} zona di carico; risultante complessiva {t} kN/m per metro di fronte.':
        '{n} zona de carga; resultante total {t} kN/m por metro de frente.',
})

# Fs di riferimento dell'analisi deficit (non verifica NTC) e segno di Kv
ES.update({
    'Fs rif.':
        'Fs ref.',
    'Analisi deficit':
        'Análisis de déficit',
    'Surplus':
        'Superávit',
    'Deficit':
        'Déficit',
    "Fs rif.: fattore di sicurezza di riferimento dell'analisi deficit/surplus di SSAP («FS progetto» nel report SSAP). Margine: surplus minimo (+) o deficit massimo (−) di resistenza fra le 10 superfici critiche rispetto a Fs rif., per metro di fronte. Come precisa il manuale di SSAP (par. 2.9), questa analisi non costituisce una verifica agli stati limite secondo EC7/NTC2018.":
        'Fs ref.: factor de seguridad de referencia del análisis de déficit/superávit de SSAP («FS progetto» en el informe de SSAP). Margen: superávit mínimo (+) o déficit máximo (−) de resistencia entre las 10 superficies críticas respecto al Fs ref., por metro de frente. Como precisa el manual de SSAP (apdo. 2.9), este análisis no constituye una verificación de estados límite según EC7/NTC2018.',
    "Fattore di sicurezza minimo per scenario (LEM e SRM) e confronto con il Fs di riferimento dell'analisi deficit/surplus":
        'Factor de seguridad mínimo por escenario (LEM y SRM) y comparación con el Fs de referencia del análisis de déficit/superávit',
    'Forze resistenti (FTR) e agenti (FTA) lungo la superficie a Fs minimo e bilancio di resistenza rispetto al Fs di riferimento (analisi deficit/surplus di SSAP)':
        'Fuerzas resistentes (FTR) y actuantes (FTA) a lo largo de la superficie de Fs mínimo y balance de resistencia respecto al Fs de referencia (análisis de déficit/superávit de SSAP)',
    'S{i} – analisi del deficit/surplus di resistenza rispetto al Fs di riferimento = {fs}':
        'S{i} – análisis de déficit/superávit de resistencia respecto al Fs de referencia = {fs}',
})

# riduzione NTC solo ammassi rocciosi e controllo mappe Fs / sup_min_SRM
ES.update({
    'Solo rocce':
        'Solo rocas',
    'ATTIVA (solo ammassi rocciosi)':
        'ACTIVA (solo macizos rocosos)',
    'Attiva (solo ammassi rocciosi)':
        'Activa (solo macizos rocosos)',
    "Negli scenari con riduzione NTC2018/EC7 «solo ammassi rocciosi» (opzione mantenuta per compatibilità con le versioni precedenti di SSAP) i terreni non sono ridotti; per gli ammassi rocciosi SSAP riduce i valori di c' e φ' equivalenti calcolati lungo la superficie (Manuale SSAP, p. 217).":
        "En los escenarios con reducción NTC2018/EC7 «solo macizos rocosos» (opción mantenida por compatibilidad con versiones anteriores de SSAP) los suelos no se reducen; en los macizos rocosos SSAP reduce los valores de c' y φ' equivalentes calculados a lo largo de la superficie (Manual SSAP, p. 217).",
})

# forze interconcio (B2) e tutte le superfici generate da fregs.tmp (B1), aggiunte 2026-11-12
ES.update({
    'Superfici':
        'Superficies',
    'Fs 10° perc.':
        'Fs perc. 10',
    'Fs mediano':
        'Fs mediana',
    'Fs < Fs rif.':
        'Fs < Fs ref.',
    'Bilancio min (kN/m)':
        'Balance mín. (kN/m)',
    'Tutte le superfici generate da SSAP (file fregs.tmp)':
        'Todas las superficies generadas por SSAP (archivo fregs.tmp)',
    'Il report di SSAP riporta solo le 10 superfici a Fs minimo; il file fregs.tmp contiene Fs e bilancio di resistenza (FTR − Fs rif. · FTA, come nella tabella deficit) di tutte le superfici generate. Bilancio negativo = deficit.':
        'El informe de SSAP presenta solo las 10 superficies de Fs mínimo; el archivo fregs.tmp contiene el Fs y el balance de resistencia (FTR − Fs ref. · FTA, como en la tabla de déficit) de todas las superficies generadas. Balance negativo = déficit.',
    'Distribuzione cumulata dei Fs di tutte le superfici generate da SSAP in ciascuno scenario: la curva indica la percentuale di superfici con Fs minore o uguale al valore in ascissa':
        'Distribución acumulada de los Fs de todas las superficies generadas por SSAP en cada escenario: la curva indica el porcentaje de superficies con Fs menor o igual al valor de la abscisa',
    'Verticali':
        'Verticales',
    'Linea di spinta fuori':
        'Línea de empuje fuera',
    'E < 0 (trazione)':
        'E < 0 (tracción)',
    'Controllo della soluzione sulla superficie a Fs minimo (forze interconcio)':
        'Control de la solución en la superficie de Fs mínimo (fuerzas entre dovelas)',
    'ρ(x) = Fs / Fsv(x): rapporto fra il Fs globale e il Fs della verticale interconcio; secondo il manuale di SSAP (par. 2.10.2) dovrebbe restare minore di 1, ma il criterio può essere troppo restrittivo in analisi pseudostatiche o con opere di rinforzo. Linea di spinta fuori: verticali in cui il punto di applicazione delle forze interconcio è fuori dalla massa scivolante. Percentuali riferite alle verticali interne della superficie.':
        'ρ(x) = Fs / Fsv(x): relación entre el Fs global y el Fs de la vertical entre dovelas; según el manual de SSAP (apdo. 2.10.2) debería mantenerse menor que 1, pero el criterio puede ser demasiado restrictivo en análisis pseudoestáticos o con obras de refuerzo. Línea de empuje fuera: verticales en las que el punto de aplicación de las fuerzas entre dovelas queda fuera de la masa deslizante. Porcentajes referidos a las verticales internas de la superficie.',
    'S{i} – superficie a Fs minimo con linea di spinta, forze interconcio E(x) e T(x) e coefficiente ρ(x) (tabella «Diagramma delle forze» di SSAP)':
        'S{i} – superficie de Fs mínimo con línea de empuje, fuerzas entre dovelas E(x) y T(x) y coeficiente ρ(x) (tabla «Diagramma delle forze» de SSAP)',
    'ρ(x) massimo = {r}; ρ(x) > 1 su {k} verticali su {n} ({p}%).':
        'ρ(x) máximo = {r}; ρ(x) > 1 en {k} de {n} verticales ({p}%).',
    'ρ(x) massimo = {r}: minore di 1 su tutte le verticali.':
        'ρ(x) máximo = {r}: menor que 1 en todas las verticales.',
    'La linea di spinta esce dalla massa scivolante su {k} verticali.':
        'La línea de empuje sale de la masa deslizante en {k} verticales.',
    'La linea di spinta resta dentro la massa scivolante.':
        'La línea de empuje se mantiene dentro de la masa deslizante.',
    'Forze interconcio di trazione (E < 0) su {k} verticali.':
        'Fuerzas entre dovelas de tracción (E < 0) en {k} verticales.',
    'S{i} – superfici generate da SSAP con Fs inferiore al Fs di riferimento (file fregs.tmp), colorate per Fs':
        'S{i} – superficies generadas por SSAP con Fs inferior al Fs de referencia (archivo fregs.tmp), coloreadas según el Fs',
})


# B3 mappa del Fs locale ridisegnata e mappe ΔFs, aggiunte 2026-11-13
ES.update({
    'Mappe del Fs locale a confronto: differenza cella per cella fra la mappa dello scenario e quella del riferimento S{r} («{ref}»), calcolata sui dati delle mappe di SSAP (fsmap_final.tmp). In rosso le zone in cui il Fs locale è minore che nel riferimento, in blu quelle in cui è maggiore; i valori sopra 10 sono limitati a 10 come nella scala di SSAP. Il confronto è possibile solo fra mappe dello stesso tipo, con lo stesso quantile e sulla stessa griglia.':
        'Mapas de Fs local comparados: diferencia celda a celda entre el mapa de cada escenario y el de la referencia S{r} («{ref}»), calculada con los datos de los mapas de SSAP (fsmap_final.tmp). En rojo las zonas donde el Fs local es menor que en la referencia, en azul donde es mayor; los valores superiores a 10 se limitan a 10 como en la escala de SSAP. La comparación solo es posible entre mapas del mismo tipo, con el mismo cuantil y en la misma malla.',
    'Mappa ΔFs S{i}':
        'Mapa ΔFs S{i}',
    'S{i} − S{r}: differenza del Fs locale':
        'S{i} − S{r}: diferencia del Fs local',
    'S{i} – differenza del Fs locale rispetto al riferimento S{r} ({tipo}, quantile {q})':
        'S{i} – diferencia del Fs local respecto a la referencia S{r} ({tipo}, cuantil {q})',
    'S{i} – {label}: mappa ΔFs non calcolata ({motivo}).':
        'S{i} – {label}: mapa ΔFs no calculado ({motivo}).',
    'Mappa Fs locale S{i}':
        'Mapa de Fs local S{i}',
    'S{i} – mappa {tipo} locale ridisegnata dai dati di SSAP (fsmap_final.tmp; ultima mappa calcolata: {metodo}, quantile {q}; scala e colori di SSAP, schiariti)':
        'S{i} – mapa {tipo} local redibujado con datos de SSAP (fsmap_final.tmp; último mapa calculado: {metodo}, cuantil {q}; escala y colores de SSAP, aclarados)',
    'del Fs':
        'de Fs',
})

# scala delle mappe ΔFs: comune / adattata / entrambe, aggiunte 2026-11-16
ES.update({
    'Scala dei colori adattata a ciascuna mappa (±98° percentile delle differenze): i colori di mappe diverse non sono confrontabili fra loro; leggere sempre il valore della scala.':
        'Escala de colores ajustada a cada mapa (±percentil 98 de las diferencias): los colores de mapas distintos no son comparables entre sí; leer siempre el valor de la escala.',
    'Scala dei colori comune a tutte le mappe, ±{l}: lo stesso colore indica la stessa differenza di Fs locale in tutti gli scenari.':
        'Escala de colores común a todos los mapas, ±{l}: el mismo color indica la misma diferencia de Fs local en todos los escenarios.',
    'Per ogni scenario sono riportate due mappe: con la scala comune a tutte le mappe (±{l}), per confrontare gli scenari fra loro, e con la scala adattata alla singola mappa, che mette in evidenza le differenze minori.':
        'Para cada escenario se presentan dos mapas: con la escala común a todos los mapas (±{l}), para comparar los escenarios entre sí, y con la escala ajustada al mapa individual, que resalta las diferencias menores.',
    'scala comune':
        'escala común',
    'scala adattata alla mappa':
        'escala ajustada al mapa',
})

# mappa del Fs locale a curve iso-Fs, aggiunte 2026-11-16
ES.update({
    'S{i} – mappa {tipo} locale a curve di livello, dai dati di SSAP (fsmap_final.tmp; {metodo}, quantile {q}; curve ai valori fissi {liv}, uguali in tutti gli scenari)':
        'S{i} – mapa {tipo} local con curvas de nivel, a partir de los datos de SSAP (fsmap_final.tmp; {metodo}, cuantil {q}; curvas en los valores fijos {liv}, iguales en todos los escenarios)',
})

# mappe ΔFs: quantile e numero di superfici per cella (rumore), aggiunte 2026-11-16
ES.update({
    'Che cosa rappresenta il valore di una cella. Ogni cella della mappa di SSAP riassume tutti i valori di Fs locale registrati nella cella dalle superfici generate che la attraversano (nella mappa LEM ogni superficie porta il proprio Fs globale). SSAP rappresenta il quantile {q} di questi valori, cioè il valore sotto il quale cade una frazione {q} dei valori registrati nella cella ({qp} su 100; Manuale SSAP, p. 228): con il quantile {q} il valore della cella è vicino al più basso dei valori registrati.':
        'Qué representa el valor de una celda. Cada celda del mapa de SSAP resume todos los valores de FS local registrados en la celda por las superficies generadas que la atraviesan (en el mapa LEM cada superficie lleva su propio FS global). SSAP representa el cuantil {q} de estos valores, es decir, el valor por debajo del cual se encuentra el {qp}% de los valores registrados en la celda (Manual de SSAP, p. 228): con el cuantil {q} el valor de la celda es cercano al más bajo de los valores registrados.',
    "Numero di superfici per cella e rumore della ricerca casuale. Il numero di valori registrati in una cella dipende da quante superfici generate la attraversano e cambia molto da zona a zona: è alto vicino alla zona critica, dove la ricerca di SSAP concentra le superfici, e basso in profondità e ai margini della zona esplorata, dove una cella può essere attraversata da poche superfici o da una sola. Con pochi valori il quantile coincide di fatto con il valore più basso fra quelli registrati, e questo valore tende a scendere quando le superfici che attraversano la cella aumentano. Poiché la ricerca delle superfici è casuale e in ogni scenario si concentra attorno alla zona critica di quello scenario, la stessa cella può essere attraversata da un numero di superfici molto diverso nei due scenari. Ne derivano due effetti, indipendenti dalle modifiche fra gli scenari: dove lo scenario ha molte più superfici del riferimento la differenza tende a essere negativa (rossa); dove entrambe le mappe hanno poche superfici la differenza può cambiare segno da una cella all'altra (rumore). Le differenze estese e vicine alla modifica introdotta o alle superfici a Fs minimo sono quelle che si leggono con maggiore sicurezza.":
        'Número de superficies por celda y ruido de la búsqueda aleatoria. El número de valores registrados en una celda depende de cuántas superficies generadas la atraviesan y cambia mucho de una zona a otra: es alto cerca de la zona crítica, donde la búsqueda de SSAP concentra las superficies, y bajo en profundidad y en los bordes de la zona explorada, donde una celda puede ser atravesada por pocas superficies o por una sola. Con pocos valores el cuantil coincide en la práctica con el valor más bajo entre los registrados, y este valor tiende a disminuir cuando aumentan las superficies que atraviesan la celda. Como la búsqueda de superficies es aleatoria y en cada escenario se concentra alrededor de la zona crítica de ese escenario, la misma celda puede ser atravesada por un número de superficies muy distinto en los dos escenarios. De ello se derivan dos efectos, independientes de las modificaciones entre los escenarios: donde el escenario tiene muchas más superficies que la referencia la diferencia tiende a ser negativa (roja); donde ambos mapas tienen pocas superficies la diferencia puede cambiar de signo de una celda a otra (ruido). Las diferencias extensas y cercanas a la modificación introducida o a las superficies de FS mínimo son las que se leen con mayor seguridad.',
})

# mappa ΔFs filtrata per numero di campioni per cella (fsmap.tmp), aggiunte 2026-11-17
ES.update({
    "Mappe ΔFs filtrate. Per ogni scenario è riportata anche la mappa ΔFs limitata alle celle con almeno {n} campioni in entrambe le mappe, cioè alle celle attraversate da un numero sufficiente di superfici generate; le altre celle restano senza colore. Il numero di campioni di una cella è il numero di valori registrati da SSAP nel file fsmap.tmp che cadono nella cella (elaborazione dello Scenario Manager: il contenuto del file non è documentato nel manuale di SSAP). La soglia di {n} campioni è scelta dall'utente e non viene da SSAP: il filtro riduce il rumore della ricerca casuale ma non lo elimina, e lascia fuori una parte del pendio. La scala dei colori è la stessa della mappa completa.":
        'Mapas ΔFS filtrados. Para cada escenario se presenta también el mapa ΔFS limitado a las celdas con al menos {n} muestras en ambos mapas, es decir, a las celdas atravesadas por un número suficiente de superficies generadas; las demás celdas quedan sin color. El número de muestras de una celda es el número de valores registrados por SSAP en el archivo fsmap.tmp que caen en la celda (elaboración del Scenario Manager: el contenido del archivo no está documentado en el manual de SSAP). El umbral de {n} muestras lo elige el usuario y no proviene de SSAP: el filtro reduce el ruido de la búsqueda aleatoria pero no lo elimina, y deja fuera una parte del talud. La escala de colores es la misma del mapa completo.',
    'S{i} – {label}: mappa ΔFs filtrata non calcolata ({motivo}).':
        'S{i} – {label}: mapa ΔFS filtrado no calculado ({motivo}).',
    'Campioni per cella S{i} (fsmap.tmp)':
        'Muestras por celda S{i} (fsmap.tmp)',
    'Con meno di {n} campioni in almeno una mappa (escluse dalla mappa filtrata)':
        'Con menos de {n} muestras en al menos un mapa (excluidas del mapa filtrado)',
    'S{i} − S{r}: differenza del Fs locale, celle con almeno {n} campioni':
        'S{i} − S{r}: diferencia del FS local, celdas con al menos {n} muestras',
    'solo celle con almeno {n} campioni in entrambe le mappe':
        'solo celdas con al menos {n} muestras en ambos mapas',
})
