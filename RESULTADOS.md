# RESULTADOS — Chiqaq Yupay: ¿suma o azar?

Sábado 28 nov 2026, madrugada. La confirmación se ejecutó **una sola vez** con el protocolo congelado (`PROTOCOL.md` v1–v7). Aquí solo hay conteos agregados; los archivos por ficha están en `reports/private/`, fuera de git.

Las dos mitades son independientes: descubrimiento (256 fichas evaluables) y confirmación (263). Una hipótesis cuenta como confirmada solo si se registró antes y se sostiene en la mitad guardada.

**Auditoría (sáb 28).** Una instancia independiente auditó el código y estas afirmaciones. La maquinaria (partición, nulos, p-valores, BH) y las cifras se verificaron; `scripts/reproduce.py` relanza las corridas guardadas y compara; las 9 relanzadas hasta ahora son idénticas; faltan 10, pendientes por memoria del equipo. La auditoría obligó a corregir H3, a rebajar H4 y a precisar el pre-registro de H2. Los cambios están marcados con «(corregido)» y explicados en §5.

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
