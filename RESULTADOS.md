# RESULTADOS — Ch'eqaq Yupay: ¿patrón o azar?

Sábado 28 nov 2026, madrugada. La confirmación se ejecutó **una sola vez** con el protocolo congelado (`PROTOCOL.md` v1–v7). Aquí solo hay conteos agregados; los archivos por ficha están en `reports/private/`, fuera de git.

Las dos mitades son independientes: descubrimiento (256 fichas evaluables) y confirmación (263). Una hipótesis cuenta como confirmada solo si se registró antes y se sostiene en la mitad guardada.

**Auditoría (sáb 28).** Una instancia independiente auditó el código y estas afirmaciones. La maquinaria (partición, nulos, p-valores, BH) y las cifras se verificaron; `scripts/reproduce.py` relanza las corridas guardadas y compara; las 9 relanzadas hasta ahora son idénticas; faltan 10, pendientes por memoria del equipo. La auditoría obligó a corregir H3, a rebajar H4 y a precisar el pre-registro de H2. Los cambios están marcados con «(corregido)» y explicados en §5.

## 0. El modelo de Huánuco (PROTOCOL v9, tras la mentoría del sábado 28)

El centro del reto es el modelo etnohistórico de Huánuco (QU10001, Alejo Rojas): una cuenta de planificación de 1549 con valores decimales, servicios en parejas de igual valor, subtotales redondos por grupo que no se anotan en una cuerda de total, y colores en series que cambian con el grupo. La regla de parecido se fijó en `PROTOCOL.md` v9 (commit `6ef2225`, 18:52) antes de recorrer el corpus con ella. Es posterior a los análisis de sumas y color, así que es post hoc respecto de v1–v8 y se corrió una sola vez sobre todas las fichas. Se reproduce con `scripts/huanuco.py`.

**Las sumas del modelo, verificadas (`scripts/verificar_modelo.py`).**

| Bloque | Cuerdas | Suma | Total |
|---|---|---|---|
| Estatal: albañiles y agricultores | 1–2 | 400 + 400 | 800 |
| Estatal: yanaconas y mitmas | 3–6 | 150 + 150 + 200 + 200 | 700 |
| Estatal: soldados y hamaqueros | 25 | 500 | 500 |
| **Servicios estatales** | | (800 + 700) + 500 | **2.000** |
| Local: extractores, tejedores y tintoreros | 7–12 | 120 + 60 + 120 + 60 + 400 + 40 | 800 |
| Local: pastores, productores, cazadores y artesanos | 13–21 | 240 + 40 + 40 + 40 + 60 + 40 + 40 + 40 + 40 | 580 |
| Local: agricultores y otros servicios | 26 | 500 | 500 |
| **Servicios locales** | | (800 + 580) + 500 | **1.880** |
| Fuera de los dos bloques: servicios de tambo | 22–24 | 68 + 40 + 40 | 148 |
| **Las 26 cuerdas colgantes** | | 2.000 + 1.880 + 148 | **4.028** |

- **Lo que cuadra.** Los dos bloques dan 2.000 y 1.880, como dice la ficha del reto, y ninguna cuerda anota esos totales. Los mineros de oro son 120, que es «tres de cada cien» sobre 4.000 unidades domésticas. Veinticinco de los 26 valores son múltiplos de 10.
- **Lo que no cuadra o queda abierto.** El bloque local no es simétrico con el estatal (580 frente a 700). Las tres cuerdas de tambo no entran en ningún bloque y una vale 68, el único valor no redondo. Las dos subsidiarias (10 y 20) quedan fuera del resumen. El total es 4.028 y no 4.000. Para la sal, el texto de 1549 da cantidades variables («unas veces sesenta y otras cuarenta e cincuenta») y el modelo anota 40.
- **Fuentes.** Ficha QU10001 del reto y presentación «Quipu Huánuco» de Alejo Rojas, con las citas de la visita de 1549. No hemos podido cotejar las citas con la edición de Murra (1967).

**Azar.** Se barajan las cuerdas completas de cada ficha (valor y color juntos) con los grupos fijos, 999 veces.

**Control: el modelo supera su propio barajado.**

| Componente | Modelo real | Modelo barajado | p |
|---|---|---|---|
| REP: vecinas del mismo grupo con igual valor | 9 | 3,2 | 0,001 |
| SUB: grupos con subtotal múltiplo de 100 | 3 | 0,6 | 0,01 |
| COL: el color se mantiene dentro del grupo y cambia entre grupos | 18 | 9,8 | 0,001 |
| DEC: valores múltiplos de 10 (descriptor) | 96 % | no cambia | — |

**Nivel 1: qué quipus son compatibles.** De 587 fichas, 425 son evaluables (162 no tienen 10 valores conocidos o dos grupos resueltos). 176 superan su propio barajado tras BH (q < 0,05); por azar se esperarían unas 21 con p < 0,05 y hubo 207.

| Componente (425 fichas) | Real | Azar | p |
|---|---|---|---|
| REP | 2.302 | 1.341 | 0,001 |
| SUB | 40 | 19,7 | 0,001 |
| COL | 19.142 | 12.358 | 0,001 |

- **Lectura.** La estructura del modelo (grupos con valores repetidos y un patrón de color ligado a los grupos) está extendida en el corpus y no es casualidad. Es el contraste con las sumas: lo que el modelo sí tiene se replica; las sumas entre vecinas, que el modelo casi no tiene (una sola con nuestra regla, entre grupos distintos), no superan el azar fuera de Incahuasi.
- **Lo que es raro.** Los subtotales redondos son pocos: 40 grupos en todo el corpus. Y el corpus no es decimal como el modelo: la mediana de DEC es 12,5 % frente al 96 % del modelo.
- **Cautela.** REP y COL superan el barajado en cuanto los grupos de un quipu son distintos entre sí. Que 176 fichas pasen dice que comparten la estructura de grupos del modelo, no que sean cuentas de servicios como la de Huánuco.

**Motivos del modelo (PROTOCOL v10, commit `ceb8e69`, 19:07; post hoc).** El modelo es el único registro del reto con texto al lado de cada cuerda. Fijamos tres motivos de cuatro cuerdas seguidas del mismo grupo y los buscamos en el corpus con el mismo barajado. Se reproduce con `scripts/motivos.py`.

| Motivo | En el modelo | Corpus real | Corpus por azar | p |
|---|---|---|---|---|
| AABB, dos parejas | 150, 150, 200, 200 (yanaconas y mitmas) | 114 | 32,4 | 0,001 |
| ABAB, alternancia | 120, 60, 120, 60 (oro, plata, plumas, miel) | 102 | 32,7 | 0,001 |
| CAB, cabeza e iguales | 240, 40, 40, 40 (pastores y productores) | 133 | 67,2 | 0,001 |

**Aviso: la auditoría posterior rebaja esta tabla.** El exceso es por ventanas y se concentra en pocos quipus; ver «Control estricto» y «Auditoría independiente» más abajo.

- **Control.** El modelo tiene 1, 1 y 2 ventanas; barajado, 0,08, 0,13 y 0,33. El estadístico conjunto da p = 0,003. Por separado, con tan pocas cuerdas, solo CAB baja de 0,05 (0,08, 0,11 y 0,03).
- **Fichas.** 114 de 425 tienen algún motivo y 9 tienen los tres. 20 superan su barajado tras BH; 7 de ellas tienen los tres: QU0413 (Lima), QU0333 (Nazca), QU0140 (Nazca), QU0233 y QU0235 (Leymebamba), QU0158 (Ica) y QU0296 (Huaquerones).
- **Convergencia.** QU0333 (Nazca) es el único quipu con los tres rasgos de la firma y los tres motivos por encima del azar: 2, 4 y 8 ventanas frente a 0,17, 0,15 y 0,25. Aun así no se alinea cuerda a cuerda con el modelo (ver la línea Lectura, más abajo). QU0492 (Incahuasi), el primero del ranking, tiene 4 ventanas AABB frente a 0,01.
- **Visor.** `scripts/visor_huanuco.py` dibuja el modelo con el servicio de cada cuerda y, debajo, un quipu del corpus con los mismos motivos marcados y barajado en vivo. El HTML contiene valores del corpus y no se publica.
- **Qué no afirma.** Un motivo compartido es una forma compatible con la del modelo. No dice que esas cuerdas cuenten yanaconas ni pastores. Es un pasaje concreto que un arqueólogo puede cotejar.

**Control estricto de los motivos (posterior a v10; `scripts/lab_motivos_control.py`).** La ventaja de «unas tres veces» es contra el barajado de toda la ficha, que es una vara baja. Barajando solo dentro de cada grupo:

| Arreglo de cuatro cuerdas | Corpus real | Azar (toda la ficha) | Azar (dentro del grupo) | p (dentro del grupo) |
|---|---|---|---|---|
| AABB, dos parejas juntas | 114 | 32,5 | 65,7 | 0,001 |
| ABAB, alternancia | 102 | 32,2 | 66,0 | 0,001 |
| ABBA, espejo (señuelo: no está en el modelo) | 51 | 32,2 | 65,8 | 0,99 |
| A b b b, cabeza al inicio | 133 | 67,0 | 100,6 | 0,001 |
| b b b A, cabeza al final (señuelo) | 137 | 66,7 | 100,5 | 0,001 |

- **Auditoría independiente (`lab/auditoria_motivos.md`, `scripts/lab_auditoria_motivos.py`).** Reprodujo los conteos con código propio y comprobó que el barajado dentro del grupo es correcto. Después tumbó la lectura general:
  - **El exceso está concentrado en pocos quipus.** QU0413 (Huaca Pérez, Lima) aporta 35 de las 114 parejas juntas. QU0107 (Pachacamac) y QU0138 (Ica) aportan 39 de las 102 alternancias.
  - **Contado por quipu no hay exceso claro.** Parejas juntas: 48 fichas frente a 42,7 por azar (p = 0,16). Alternancia: 43 frente a 39,2 (p = 0,25). Sin las tres fichas mayores, la alternancia queda en 57 frente a 51,5 (p = 0,27).
  - **El espejo no se «evita».** ABBA entró como señuelo; su déficit es débil (p = 0,023 a una cola, no pasa la corrección por seis motivos) y desaparece con otro azar. El 92 % de las fichas no tiene ningún espejo, y por azar tampoco lo tendría.
  - **No se explica por orden ni por color.** Solo 15 de las 114 parejas juntas están en tramos ordenados y solo 13 de las 102 alternancias tienen colores alternos.
  - **Los señuelos ganan tanto como los motivos del modelo** (cabeza al final ×1,37; cuatro iguales ×1,35).
- **Lo que queda.** Por ventanas, las parejas juntas y alternadas superan al espejo (asimetría p = 0,001), pero es un rasgo de unos pocos quipus y no una regla del corpus. Los motivos sirven para señalar pasajes concretos en quipus concretos (QU0413, QU0107, QU0138, QU0333), no para decir que el corpus comparte la gramática del modelo.
- **Lo que cae.** «Los motivos del modelo aparecen tres veces más que por azar» como afirmación general, y «cabeza e iguales» como motivo específico.

**Seis intentos de pasar del parecido a la lectura (noche del sábado 28; carpeta `lab/`).** Cada línea escribió su regla antes de correrla sobre el corpus. Todas son exploratorias y post hoc.

| Línea | Qué se probó | Resultado |
|---|---|---|
| Lectura (`lab/lectura.md`) | Alinear cada ficha con el modelo, cuerda a cuerda; orden de los motivos; totales ocultos | **Negativo.** QU0333 no alinea (p = 0,335). Los motivos no siguen el orden del modelo (p = 0,87). Los totales ocultos se explican por magnitud. Mejor alineamiento: QU0164 (Ica), pero es de silueta y no de gramática |
| Dualidad (`lab/dualidad.md`) | Dos mitades paralelas, parejas con contraste de color | **Negativo.** Las mitades son menos paralelas que al azar (p = 0,999). Positivo menor: en 45 quipus los grupos vecinos coinciden cuerda a cuerda por posición (1.266 frente a 662), formato de tabla |
| Cuotas (`lab/cuotas.md`) | Unidad común, razones simples, base y tasas | **Mixto.** 40 de 373 fichas comparten una unidad común, casi siempre 10 (65 con p < 0,05 frente a 18,7 esperadas). No aparece la base interna (p = 0,15) ni 2:1 como firma. Los candidatos estructurales no están entre las fichas de números redondos; solo coincide QU0434 |
| Color como léxico (`lab/color_lexico.md`) | ¿El color predice el valor? ¿Se comparte entre quipus del sitio? | **Indicio.** Descontando grupo y puesto, el color informa del valor en 32 de 311 fichas (65 con p < 0,05 frente a 15,6). Convención compartida débil, solo en Pachacamac. El modelo no muestra este efecto |
| Géneros (`lab/generos.md`) | Tipología de 403 fichas | **Descriptivo.** 42 tipo Huánuco, 118 con escalas por grupo, 154 solo color, 89 sin estructura. Los géneros son cortes de un continuo. «Color sin número»: 95 fichas, no distinguible de la independencia (p = 0,06) |

- **Conclusión.** El parecido de los quipus arqueológicos con el modelo de Huánuco es de ladrillos (parejas, alternancias, grupos coherentes, color ligado a los grupos, números redondos en una minoría) y no de frase: ningún quipu del corpus reproduce la secuencia del modelo. No hay lectura cuerda a cuerda que proponer con cuerdas de nivel 1.
- Casi ningún quipu tiene a la vez la estructura y los números del modelo. Es la distancia medida entre «se parece» y «es del mismo género».

**Nivel 2: cinco candidatos según la regla registrada** (tres componentes con p < 0,05; después DEC).

| Quipu | Procedencia | REP real / azar | SUB real / azar | COL real / azar | DEC |
|---|---|---|---|---|---|
| **QU0492** | Incahuasi | 10 / 2,1 | 2 / 0,1 | 125 / 117,0 | 34 % |
| **QU0333** | Nazca | 50 / 8,6 | 1 / 0,0 | 237 / 73,4 | 27 % |
| **QU0461** | sin procedencia | 3 / 0,6 | 1 / 0,0 | 47 / 41,9 | 23 % |
| **QU0308** | sin procedencia | 3 / 0,6 | 1 / 0,0 | 61 / 36,2 | 17 % |
| **QU0453** | Ica/Pisco | 8 / 0,5 | 1 / 0,0 | 848 / 126,8 | 8 % |

- Solo seis quipus tienen los tres componentes por encima del azar; el sexto es QU0076 (sin procedencia, DEC 6 %).
- **Los más decimales.** Ninguno de los cinco se acerca al 96 % del modelo. Entre los que superan el azar, los de DEC más alto son QU0442 (Ica, 100 %, REP 44 / 22,2 y COL 12 / 3,8) y QU0434 (Ica/Pisco, 99 %, REP 38 / 25,2, SUB 2 / 0,6 y COL 88 / 23,3). No tienen los tres componentes, así que la regla no los pone entre los cinco. Los señalamos aparte, como lectura posterior a ver la lista.
- **Uso.** Son candidatos para que un arqueólogo los coteje con el modelo. Un parecido es una estructura compatible, no una traducción del quipu. No buscamos los totales 2.000 y 1.880 ni forzamos la simetría: el modelo mismo es asimétrico (700 frente a 580).

## 1. Los cuatro hallazgos sobre sumas y color (v1–v8)

### H1. Fuera de un sitio, las sumas de los quipus no se distinguen del azar
| Búsqueda (confirmación) | Quipus con suma, reales | Quipus con suma, barajados | Sumas reales / esperadas | Exceso (IC 95 %) |
|---|---|---|---|---|
| Aproximación KFG | 33,5 % | 30,6 % | 192 / 185,9 | +6 (−23 a +36) |
| F1, cuerda = suma de vecinas | 49,8 % | 49,3 % | 544 / 492,3 | +52 (−19 a +125) |
| F1 **sin Incahuasi** | — | — | 488 / 484,8 | **+3** |

- En descubrimiento el patrón es el mismo: KFG 37,1 % frente a 33,8 %, y F1 sin Incahuasi 423 / 448,2.
- Con el nulo estricto N2, que baraja solo dentro de cada grupo, F1 da 544 / 554,5 en confirmación. No hay exceso.
- Sumando las dos mitades, fuera de Incahuasi hay 911 sumas reales frente a 933 esperadas por azar (razón 0,98).

### H2. Las sumas reales se concentran en un archivo: Incahuasi (hipótesis registrada en v7; ver el margen temporal en §5)
| | Descubrimiento | Confirmación |
|---|---|---|
| Fichas de Incahuasi con p < 0,05 | 7 de 14 | **6 de 15** |
| Resto del corpus con p < 0,05 | 9 de 242 (3,7 %) | 14 de 248 (5,6 %) |
| Test exacto de Fisher | p = 2 × 10⁻⁶ | **p = 2,9 × 10⁻⁴** |
| Sumas en Incahuasi: reales / esperadas | 50 / 17,7 | **56 / 7,5** |

- En el resto del corpus, la proporción de fichas con p < 0,05 (3,7 % y 5,6 %) está cerca del 5 % nominal. Nuestro control negativo da 3,1 %, porque el p es discreto; contra esa tasa, el 5,6 % de confirmación queda algo alto. El exceso de sumas fuera de Incahuasi sigue siendo nulo (+3).
- De las 12 fichas F1 significativas tras BH en las dos mitades, 9 son de Incahuasi. El método **no usa la procedencia**.
- Incahuasi (Inkawasi, Cañete) es un centro inca de almacenes. Urton y Chu (2015, *LAQ* 26(4): 512–529) describen su archivo de quipus contables, hallados junto a productos agrícolas.
- Esto funciona como **control positivo ciego con datos reales**: el método encuentra por sí solo el contexto contable que la arqueología reconoce, y no «encuentra» nada parecido en los demás sitios.

### H3 (corregido). En Incahuasi el valor mayor va primero y es la suma del resto
La versión anterior decía «el total va primero, 41 de 41, p = 0,0001». La auditoría mostró que ese p no vale: el total es siempre el valor mayor del grupo, y en Incahuasi el valor mayor va primero **aunque no haya suma**.

| Grupos completos (m ≥ 3) **sin** total | Valor mayor en 1.ª posición | Esperado si la posición fuera al azar |
|---|---|---|
| Incahuasi, descubrimiento | 30 de 72 | 15,1 |
| Incahuasi, confirmación | 61 de 78 | 18,8 |
| Resto, descubrimiento | 151 de 554 | 109,3 |
| Resto, confirmación | 189 de 620 | 116,7 |

Lo que sí distingue a Incahuasi es que ese primer valor **es la suma de los demás**. Se mide con un nulo más estricto (post hoc, v8): se barajan los primeros valores entre los grupos de la misma ficha, lo que conserva «grande primero» y el resto de cada grupo.

| Grupos donde la 1.ª cuerda = suma del resto | Reales | Nulo estricto | p |
|---|---|---|---|
| Incahuasi, descubrimiento | 30 | 3,7 | 0,0005 |
| **Incahuasi, confirmación** | **41** | 1,7 | **0,0005** |
| Resto, descubrimiento | 2 | 5,5 | 0,99 |
| Resto, confirmación | 12 | 5,2 | 0,0015 |

- p = 0,0005 es el mínimo posible con B = 1.999. Reproducir: `scripts/audit_p1.py`.
- **Concentración.** En confirmación, 40 de los 41 grupos vienen de 3 fichas (15, 15 y 10). En descubrimiento, 26 de 30 vienen de 3 fichas. La evidencia es de pocos quipus muy regulares, no de todo el archivo.
- **No es evidencia independiente de H2.** Un grupo con el total en la primera cuerda es, a la vez, un acierto de F1.
- **Fuera de Incahuasi no concluye.** Con el estadístico registrado en v6 (total en un borde: primera o última), el resto del corpus da 24 de 31 en confirmación (esperado 16,8, p = 0,005) y 5 de 12 en descubrimiento (p = 0,87). No se replica entre mitades. Retiramos la frase «en el resto la posición es casi la del azar».
- Coincide con la fórmula que Urton y Chu (2019, *LAQ* 30(1): 1–16) describen para Inkawasi: primero un número grande, que leen como el total del depósito; después un «número fijo» y otros números que suman ese total.
- **Qué aportamos nosotros:** lo recuperamos sin usar la procedencia y lo medimos contra un nulo que ya descuenta la convención de orden.

### H4 (matizado). El color y la posición llevan información, en parte del corpus (v5–v6; todas se replican)
| Prueba | Descubrimiento: real / azar | Confirmación: real / azar | p (conf.) |
|---|---|---|---|
| **A2.** El color cambia en el límite de grupo | 72,0 % / 54,7 % | 75,7 % / 51,8 % | 0,001 |
| **C1.** Grupos vecinos repiten el mismo orden de colores | 50,6 % / 11,6 % | 42,9 % / 6,5 % | 0,001 |
| **C2.** El color predice la magnitud dentro del grupo (η²) | 0,325 / 0,240 | 0,296 / 0,174 | 0,001 |
| **T1.** Grupos vecinos con valores paralelos (correlación) | 0,73 / 0,00 | 0,69 / 0,01 | 0,001 |
| **A1.** Las sumas caen donde el color «marca» | 70,5 % / 70,3 % | 69,9 % / 69,0 % | 0,32 (no) |
| **R1.** Valores ≥ 20 múltiplos de 10 | 30,2 % | 31,4 % (IC 27–37 %) | referencia: 10 % |

- p = 0,001 es el mínimo posible con B = 999.
- **Lectura:** muchos quipus tienen **formato de tabla**. Los grupos son filas, la posición dentro del grupo es la columna y el color etiqueta la columna.
  - El orden de colores se repite de grupo en grupo entre 4 y 7 veces más que al azar.
  - El color dice algo del valor incluso dentro del mismo grupo.
- **Alcance (corregido).** Los estadísticos suman pares de todo el corpus y los dominan pocas fichas. En C1, 69 de las 130 fichas de confirmación con pares comparables no tienen ningún par idéntico, y las 5 mayores aportan 102 de los 290. Lo correcto es «en aproximadamente la mitad de los quipus con grupos comparables», no «en todo el corpus».
- **C1 resiste.** Según la auditoría, cuando dos grupos vecinos tienen los mismos colores, el orden coincide en 290 de 297 casos, y el efecto no depende de los grupos de tamaño 2.
- **T1 y C2 admiten una lectura más simple.** La correlación es 0,87 cuando el valor mayor cae en la misma posición en los dos grupos y 0,29 cuando no. Una convención de orden («el mayor primero») basta para producir buena parte de T1; no hace falta que las columnas sean categorías. La misma reserva vale para C2.
- Las sumas no siguen el color (A1), salvo en Incahuasi.
- La seriación de color está descrita en la literatura (Radicati; Hyland 2016; Clindaniel 2019). Aquí queda medida contra un nulo.
- Para el exceso de números redondos no encontramos ninguna publicación revisada por pares. La cautela es que un registro incompleto de unidades puede inflarlo.

## 2. Resultados que no se sostienen o no concluyen
- **F2a (cuerda = total de otro grupo).** En confirmación hay un exceso agregado: 453 / 293,9, IC de +59 a +278. En descubrimiento **no lo hubo** (261 / 288,3). La mitad del exceso viene de 3 fichas grandes de Leymebamba (p = 0,002, 0,24 y 0,003; ninguna pasa BH), y sin ellas el exceso sigue en +82. Según el protocolo v2, este agregado contaría como positivo; lo damos por **no concluyente** porque no se replica entre mitades. Esa decisión es posterior a ver los datos (`DECISIONES.md`, fila 15).
- **F2b (grupo = grupo + grupo).** Los conteos son mínimos: 3 frente a 0,6 en confirmación y 14 frente a 7,8 en descubrimiento. No concluye.
- **F3 (quipus del mismo sitio ligados por sumas).** Es nulo: 0,266 frente a 0,271 coincidencias por par, p = 0,59. Con este estadístico, ni siquiera Incahuasi muestra enlaces entre quipus (razón 1,23, p = 0,12).
- **S1 (cuerda sin nudos = 0).** F1 en confirmación da 850 / 735,1, IC de +33 a +212. Esta sensibilidad sí muestra exceso fuera de Incahuasi (+66). En descubrimiento no fue significativa (+33, IC de −34 a +100). Depende de leer los vacíos como ceros, y por eso no es el análisis principal.

## 3. Cinco quipus con sumas reales (ranking anterior a la mentoría; el del modelo está en §0)
| Quipu | Procedencia | Evidencia (sumas reales / esperadas por azar) |
|---|---|---|
| **QU0491** | Incahuasi | 17 / 0,16 (F1, confirmación), p = 0,0001 |
| **QU0488** | Incahuasi | 16 / 0,71 (F1, confirmación), p = 0,0001 |
| **QU0489** | Incahuasi | 13 / 0,43 (F1, descubrimiento); 12 de 12 grupos con el total primero |
| **QU0389** | Huando, Chancay | 4 / 0,11 (F1) y 3 / 0,03 (F2a). Es el mejor fuera de Incahuasi y sale en dos familias |
| **QU0110** | Ica | 5 / 0,35 (F2a, confirmación), p = 0,0001 |

- **Reservas:**
  - QU0499, QU0476 y QU0477 (Incahuasi).
  - QU0343 (Paracas): 6 / 1,16 y formato de tabla con r = 0,89.
  - QU0125 (entre Ica y Pisco): 9 / 2,26.
- **Uso:** son candidatos para estudio experto. La estadística no dice qué contaban.

## 4. Qué afirmamos y qué no
- **Afirmamos:**
  1. Con datos de cuerdas colgantes de nivel 1, la prevalencia de «relaciones de suma» entre cuerdas vecinas (F1 y aproximación KFG) no supera lo que produce la misma búsqueda en quipus barajados. Para F2a no concluimos. La cifra del 71–74 % de la literatura no distingue por sí sola la regularidad de la coincidencia.
  2. La aritmética intencional detectable se concentra en el archivo de Incahuasi, donde la primera cuerda del grupo es la suma de las demás en unos pocos quipus muy regulares.
  3. El orden de colores se repite entre grupos vecinos muy por encima del azar en cerca de la mitad de los quipus con grupos comparables.
- **No afirmamos:**
  - Que no existan sumas en otros quipus. El reto no trae subsidiarias ni cuerdas superiores, y nuestra potencia con 1 suma por quipu es del 18 % (F1) y del 19 % (KFG).
  - Que hayamos replicado exactamente los criterios del KFG.
  - Ningún significado histórico más allá del que ya propone la literatura citada.
- **Reproducción:** `python -I -m pytest -q tests` (24 pruebas) y los scripts `run_family.py`, `run_color.py`, `run_v6.py`, `run_f3.py` y `summarize_confirm.py`, con las semillas fijadas. `scripts/reproduce.py` relanza todo y compara.

## 5. Qué cambió la auditoría adversarial
| # | Hallazgo de la auditoría | Verificado por | Efecto |
|---|---|---|---|
| 1 | El nulo 1/m de P1 es inválido: el valor mayor va primero aunque no haya suma | `scripts/audit_p1.py` | H3 reescrita; se retira el p de posición y se sustituye por un nulo estricto |
| 2 | La frase sobre el resto del corpus contradecía el estadístico registrado (borde) | `conf_v6.json`, `disc_v6.json` | Retirada; «no concluyente fuera de Incahuasi» |
| 3 | **Margen temporal de v7.** La corrida F1 de confirmación terminó a las 00:39:54 y el commit de v7 es de las 00:40:10. El script que desglosa por sitio se subió a las 00:41:07 y `run_family.py` no imprime la procedencia | `git log`, fechas de archivo | El pre-registro de H-sitio **no es demostrable con el historial**: el margen es de segundos. Lo declaramos así. El efecto en descubrimiento (p = 2 × 10⁻⁶) es anterior e independiente |
| 4 | «En todo el corpus» estaba sobredicho en H4 | Conteos por ficha de `conf_v6.json` | Rebajado a «cerca de la mitad de los quipus comparables» |
| 5 | T1 no separa «tabla» de «el mayor en la misma posición» | Auditoría (no reverificado) | Lectura rebajada |
| 6 | T1 admite 3 pares con un grupo constante por residuo numérico | Auditoría (no reverificado) | Sin ellos r = 0,70 en lugar de 0,69. No se toca el código registrado |
| 7 | La referencia del 5 % es alta para un p discreto | `controls_F1.json` (3,1 %) | Frase precisada en H2 |
| 8 | F2a: degradarlo es una decisión post hoc; frase inexacta | `conf_F2a_N1_S0.json` | Frase corregida; afirmación 1 acotada a F1 y KFG |
| 9 | «Grupos consecutivos» salta cuerdas sin grupo; potencia del 19 % era la de KFG | Código | Declarado; cifra corregida |

Lo que la auditoría dio por bueno: la partición no tiene fugas (582 familias = 582 quipus, ninguno en las dos mitades), en Incahuasi cada ficha es un quipu distinto, los nulos conservan lo que dicen y lo observado pasa por el mismo código que lo barajado.
