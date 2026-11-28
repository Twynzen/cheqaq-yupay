# RESULTADOS — Chiqaq Yupay: ¿suma o azar?

Sábado 28 nov 2026, madrugada. La confirmación se ejecutó **una sola vez** con el protocolo congelado (`PROTOCOL.md` v1–v7). Aquí solo hay conteos agregados; los archivos por ficha están en `reports/private/`, fuera de git.

Las dos mitades son independientes: descubrimiento (256 fichas evaluables) y confirmación (263). Una hipótesis cuenta como confirmada solo si se registró antes y se sostiene en la mitad guardada.

## 1. Los cuatro hallazgos

### H1. Fuera de un sitio, las sumas de los quipus no se distinguen del azar
| Búsqueda (confirmación) | Quipus con suma, reales | Quipus con suma, barajados | Sumas reales / esperadas | Exceso (IC 95 %) |
|---|---|---|---|---|
| Aproximación KFG | 33,5 % | 30,6 % | 192 / 185,9 | +6 (−23 a +36) |
| F1, cuerda = suma de vecinas | 49,8 % | 49,3 % | 544 / 492,3 | +52 (−19 a +125) |
| F1 **sin Incahuasi** | — | — | 488 / 484,8 | **+3** |

- En descubrimiento el patrón es el mismo: KFG 37,1 % frente a 33,8 %, y F1 sin Incahuasi 423 / 448,2.
- Con el nulo estricto N2, que baraja solo dentro de cada grupo, F1 da 544 / 554,5 en confirmación. No hay exceso.
- Sumando las dos mitades, fuera de Incahuasi hay 911 sumas reales frente a 933 esperadas por azar (razón 0,98).

### H2. Las sumas reales se concentran en un archivo: Incahuasi (hipótesis registrada en v7 antes de leer la confirmación)
| | Descubrimiento | Confirmación |
|---|---|---|
| Fichas de Incahuasi con p < 0,05 | 7 de 14 | **6 de 15** |
| Resto del corpus con p < 0,05 | 9 de 242 (3,7 %) | 14 de 248 (5,6 %) |
| Test exacto de Fisher | p = 2 × 10⁻⁶ | **p = 2,9 × 10⁻⁴** |
| Sumas en Incahuasi: reales / esperadas | 50 / 17,7 | **56 / 7,5** |

- En el resto del corpus, la proporción de fichas con p < 0,05 es la que se espera por azar (5 %).
- De las 12 fichas F1 significativas tras BH en las dos mitades, 9 son de Incahuasi. El método **no usa la procedencia**.
- Incahuasi (Inkawasi, Cañete) es un centro inca de almacenes. Urton y Chu (2015, *LAQ* 26(4): 512–529) describen su archivo de quipus contables, hallados junto a productos agrícolas.
- Esto funciona como **control positivo ciego con datos reales**: el método encuentra por sí solo el contexto contable que la arqueología reconoce, y no «encuentra» nada parecido en los demás sitios.

### H3. En Incahuasi el total va primero (P1, registrada en v6; estrato registrado en v7)
| Grupos que contienen su propio total | Total en 1.ª posición | Esperado por azar | p |
|---|---|---|---|
| Incahuasi, descubrimiento (33 grupos) | 30 | 11,0 | 0,0001 |
| **Incahuasi, confirmación (41 grupos)** | **41** | 13,3 | **0,0001** |
| Resto, confirmación (31 grupos) | 13 | 8,4 | 0,05 |

- En Incahuasi, 71 de 74 grupos tienen el total en la primera cuerda y ninguno en la última.
- Coincide con la fórmula que Urton y Chu (2019, *LAQ* 30(1): 1–16) describen para Inkawasi: primero un número grande, que leen como el total del depósito; después un «número fijo» y otros números que suman ese total. Ellos interpretan el número fijo como un impuesto.
- **Qué aportamos nosotros:** lo recuperamos a ciegas, lo medimos contra el azar y mostramos que es una convención **local**. En el resto del corpus la posición del total es casi la del azar.

### H4. El color y la posición sí llevan información en todo el corpus (v5–v6; todas se replican)
| Prueba | Descubrimiento: real / azar | Confirmación: real / azar | p (conf.) |
|---|---|---|---|
| **A2.** El color cambia en el límite de grupo | 72,0 % / 54,7 % | 75,7 % / 51,8 % | 0,001 |
| **C1.** Grupos vecinos repiten el mismo orden de colores | 50,6 % / 11,6 % | 42,9 % / 6,5 % | 0,001 |
| **C2.** El color predice la magnitud dentro del grupo (η²) | 0,325 / 0,240 | 0,296 / 0,174 | 0,001 |
| **T1.** Grupos vecinos con valores paralelos (correlación) | 0,73 / 0,00 | 0,69 / 0,01 | 0,001 |
| **A1.** Las sumas caen donde el color «marca» | 70,5 % / 70,3 % | 69,9 % / 69,0 % | 0,32 (no) |
| **R1.** Valores ≥ 20 múltiplos de 10 | 30,2 % | 31,4 % (IC 27–37 %) | referencia: 10 % |

- p = 0,001 es el mínimo posible con B = 999.
- **Lectura:** los quipus tienen **formato de tabla**. Los grupos son filas, la posición dentro del grupo es la columna y el color etiqueta la columna.
  - El orden de colores se repite de grupo en grupo entre 4 y 7 veces más que al azar.
  - El color dice algo del valor incluso dentro del mismo grupo.
- Esa estructura existe en todo el corpus. Las sumas no la siguen (A1), salvo en Incahuasi.
- La seriación de color está descrita en la literatura (Radicati; Hyland 2016; Clindaniel 2019). Aquí queda medida contra un nulo.
- Para el exceso de números redondos no encontramos ninguna publicación revisada por pares. La cautela es que un registro incompleto de unidades puede inflarlo.

## 2. Resultados que no se sostienen o no concluyen
- **F2a (cuerda = total de otro grupo).** En confirmación hay un exceso agregado: 453 / 293,9, IC de +59 a +278. En descubrimiento **no lo hubo** (261 / 288,3). La mitad del exceso viene de 3 fichas grandes de Leymebamba, y ninguna es significativa por sí sola. Como no se replica entre mitades, lo damos por **no concluyente**.
- **F2b (grupo = grupo + grupo).** Los conteos son mínimos: 3 frente a 0,6 en confirmación y 14 frente a 7,8 en descubrimiento. No concluye.
- **F3 (quipus del mismo sitio ligados por sumas).** Es nulo: 0,266 frente a 0,271 coincidencias por par, p = 0,59. Con este estadístico, ni siquiera Incahuasi muestra enlaces entre quipus (razón 1,23, p = 0,12).
- **S1 (cuerda sin nudos = 0).** F1 en confirmación da 850 / 735,1, IC de +33 a +212. Esta sensibilidad sí muestra exceso fuera de Incahuasi (+66). En descubrimiento no fue significativa (+33, IC de −34 a +100). Depende de leer los vacíos como ceros, y por eso no es el análisis principal.

## 3. Nivel 2: cinco quipus candidatos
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
  1. Con datos de cuerdas colgantes de nivel 1, la prevalencia de «relaciones de suma» no supera lo que produce la misma búsqueda en quipus barajados. La cifra del 71–74 % de la literatura no distingue por sí sola la regularidad de la coincidencia.
  2. La aritmética intencional detectable se concentra en el archivo de Incahuasi, con la convención «el total primero».
  3. El color y la posición forman una estructura tabular muy por encima del azar en todo el corpus.
- **No afirmamos:**
  - Que no existan sumas en otros quipus. El reto no trae subsidiarias ni cuerdas superiores, y nuestra potencia con 1 suma por quipu es del 19 %.
  - Que hayamos replicado exactamente los criterios del KFG.
  - Ningún significado histórico más allá del que ya propone la literatura citada.
- **Reproducción:** `python -I -m pytest -q tests` (24 pruebas) y los scripts `run_family.py`, `run_color.py`, `run_v6.py`, `run_f3.py` y `summarize_confirm.py`, con las semillas fijadas.
