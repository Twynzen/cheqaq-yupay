# ESTADO — Ch'eqaq Yupay: ¿patrón o azar? (Hackatón QUIPU)

Equipo: Daniel Castiblanco (Colombia, dirección y demo) y John Fallas (Costa Rica, revisor). Resumen para cualquier público: `RESUMEN.md`.

Actualizado: sábado 28 nov 2026, madrugada (hora de Colombia). **La confirmación ya se ejecutó, una sola vez.** Los resultados completos están en `RESULTADOS.md`.

## 0. Resumen en 5 líneas (para checkpoints)
1. **Pregunta (nivel 3):** las «relaciones de suma» de los khipus (71–74 % en la literatura), ¿superan lo que produce la **misma búsqueda** en khipus barajados?
2. **Respuesta confirmada:** no. Con la aproximación KFG, el 33,5 % de los khipus tiene sumas frente al 30,6 % de los barajados. Fuera de un sitio, las sumas adyacentes son 488 reales frente a 484,8 esperadas por azar.
3. **Hallazgo:** las sumas reales se concentran en **Incahuasi**, los almacenes incas de Cañete. Allí hay 56 sumas frente a 7,5 esperadas (Fisher p = 2,9 × 10⁻⁴; en descubrimiento, p = 2 × 10⁻⁶). En 41 grupos la primera cuerda es la suma de las demás, frente a 1,7 con un nulo estricto; 40 de ellos están en 3 quipus. El método no usa la procedencia y recupera la fórmula contable de Urton y Chu (2019).
4. **Estructura:** en cerca de la mitad de los quipus comparables, los grupos vecinos repiten el orden de colores (43 % frente al 6,5 % del azar). El color marca los límites de grupo.
4b. **Auditoría adversarial hecha:** corrigió el p de «el total primero», rebajó «todo el corpus» y detectó que el registro de la hipótesis de Incahuasi y la primera corrida de confirmación están separados por segundos. Ver `RESULTADOS.md` §5. La reproducción desde cero va en 9 corridas idénticas; faltan 10.
5. **Límites:** el reto solo trae cuerdas de nivel 1, y la potencia con 1 suma por khipu es del 18–19 %. F2a es inconsistente entre las dos mitades.

## 1. La apuesta
Medimos **cuántas sumas sobreviven** cuando se repite exactamente la misma búsqueda sobre khipus nulos. Los nulos tienen los mismos valores y los mismos vacíos en otro orden; también hay un nulo que mantiene los valores dentro de cada grupo. Si casi todo es azar, eso mismo es el hallazgo: **la prevalencia citada de las sumas no distingue regularidad de coincidencia**. Las pocas fichas que sí superan el nulo después de la corrección son los candidatos reales del nivel 2.

## 2. Qué se ha ejecutado y qué viene
| Paso | Estado |
|---|---|
| Corpus oficial descargado y con hashes; queda en `data/`, fuera de git | ✅ |
| T2. Auditoría agregada (`scripts/audit_corpus.py`) | ✅ |
| T1. Literatura | ✅ Ver la sección 6 |
| Protocolo pre-registrado: v1 (F1), v2 (F2 entre grupos), v3 (sin relaciones triviales), v4 (réplica KFG), cada versión en su commit | ✅ `PROTOCOL.md` |
| Partición 291/291 familias, semilla 20261127. **Confirmación todavía sin tocar** | ✅ |
| Motores F1, F2a, F2b y KFG, con nulos N1 y N2 | ✅ |
| Pilotos en descubrimiento (B = 9.999 para F1 y F2; B = 999 para KFG) | ✅ |
| Controles positivo y negativo (`scripts/controls.py`) | ✅ |
| Protocolo v5 (color, sitio), v6 (posición, gramática de color, tabla) y v7 (Incahuasi) | ✅ |
| **Confirmación, una sola vez, con el protocolo congelado** | ✅ `RESULTADOS.md` |
| Ranking de 5 candidatas | ✅ `RESULTADOS.md` §3 |
| Auditoría adversarial | ✅ `RESULTADOS.md` §5 |
| Reproducción desde cero | ⏳ 9 corridas idénticas; faltan 10 |
| README y AI_USAGE | ✅ |
| Deck del pitch y `PITCH.md` (guion y 10 preguntas difíciles) | ✅ |
| **Siguiente:** demo, video y ensayo | ⏳ |

## 3. Pruebas automáticas: 24/24 pasan (las 12 de abajo, más 5 de color y F3 y 7 de v6) (`python -I -m pytest -q tests`)
1. Sumas simples hacia atrás y hacia adelante.
2. Una ventana con un ausente nunca cuenta; no se imputan ceros.
3. El motor rápido da lo mismo que la referencia ingenua en 300 casos aleatorios (tolerancia 0 y 1, con ceros).
4. El nulo conserva los ausentes y el multiconjunto de valores.
5. El nulo por grupos conserva los valores de cada grupo.
6. Huánuco QU10001: estatal 2.000 y local 1.880 (control documental).
7. Se excluyen relaciones triviales como x = x + 0.
8. F2a básica.
9. F2b básica.
10. F2a y F2b dan lo mismo que su referencia exacta en 200 casos.
11. La réplica KFG salta los ceros y exige al menos 3 sumandos.
12. Los parámetros `lmin` y `minval` dan lo mismo que la referencia.

## 4. Auditoría (conteos propios)
- 37.526 cuerdas de nivel 1 en 587 fichas, dentro de 582 familias de partición.
- **12.628 cuerdas no tienen nudos.** Las tratamos como desconocidas; leerlas como cero es la sensibilidad S1. El KFG usa la convención de cero.
- **Comprobaciones de que el orden es real:**
  - Los pares adyacentes iguales son 1,27 veces más que en el nulo, y los valores vecinos se parecen más.
  - El 100 % de los 2.619 grupos es contiguo.
  - Por tanto, la falta de exceso **no** se debe a un orden roto.

## 5. Resultados piloto de descubrimiento (los confirmados están en `RESULTADOS.md`)
| Familia | Datos | Fichas | Con suma (real) | Con suma (nulo) | Cuerdas suma real / nulo | Exceso (IC 95 %) | BH q < 0,05 |
|---|---|---|---|---|---|---|---|
| F1 adyacente (2–12) | S0 | 256 | 53,9 % | 50,2 % | 473 / 466 | +7 (−49 a +64) | 7 fichas |
| F1 | S1 | 279 | 59,1 % | 53,8 % | 812 / 779 | +33 (−34 a +100) | 7 |
| F2a cuerda = total de grupo | S0 | 226 | 23,9 % | 22,4 % | 261 / 288 | −27 | 2 |
| F2a | S1 | 240 | 37,5 % | 37,4 % | 818 / 855 | −37 | 3 |
| F2b grupo = grupo + grupo | S0 | 201 | 2,0 % | 1,5 % | 14 / 8 | +6 (−1 a +17) | 0 |
| **KFG réplica** | S1 | 256 | **37,1 %** | **33,8 %** | 208 / 192 | +16 (−9 a +42) | 0 |

### v5 (sábado 28, ~00:30): color y experimento natural
| Test | Datos | Real | Azar | p | Lectura |
|---|---|---|---|---|---|
| **A1:** ¿las sumas caen donde el color «marca»? | Descubrimiento, 485 relaciones | 70,5 % | 70,3 % (IC 66–74 %) | 0,46 | **No.** Las sumas reales no se alinean con el color más que las sumas por azar |
| **A2:** ¿el cambio de color marca el límite de grupo? | Descubrimiento, 2.645 límites | 72,0 % de los límites con cambio | 54,7 % | 0,001, el mínimo posible con B = 999 | **Sí, con fuerza.** D = 0,24 frente a 0,04 del azar. El color es un marcador de grupo, ahora medido contra el azar |
| **F3:** ¿khipus del mismo sitio ligados por sumas (archivo)? | 267 fichas en 15 sitios, 10.750 pares | 0,266 coincidencias por par | 0,271 | 0,59 | **No.** En ningún sitio hay un exceso significativo. El control con sitios distintos también es nulo (p = 0,57) |

- **Qué se deduce.** El color organiza **grupos**: es una variable estructural muy por encima del azar. Pero las **sumas** no siguen al color. Como las sumas apenas superan al azar, esto es coherente con que la mayoría sean coincidencias.
- **Puruchuco no es evaluable en este corpus.** Son 4 QU con procedencia «Puruchuco», y los otros 19 del museo vienen de Huaquerones (razón 0,83, p = 0,73).
- Detalle de cada decisión en `DECISIONES.md`.

**Lectura provisional:**
- La fracción de khipus con sumas es casi la misma en los datos reales que en los barajados.
- En el agregado no hay exceso significativo en ninguna familia.
- **Sí hay un puñado de fichas que superan el nulo después de la corrección BH** (7 en F1). Esas son las candidatas reales del nivel 2.

Nota técnica: el nulo N2 no puede cambiar F2a por construcción (exceso exactamente 0), así que F2a solo se evalúa con N1.

## 6. Literatura (revisión T1, puntos clave)
- **Khipu Field Guide:**
  - 70,9 % de khipus con al menos una relación de los Ascher.
  - **Sin nulo.**
  - El 70,9 % sale de 464/654; en su página de conclusiones da 74 % (482/650).
  - ⚠️ Los umbrales «suma ≥ 11, al menos 3 sumandos, ventana ≤ 250» **no están confirmados en la fuente**, así que nuestra KFG es una aproximación.
  - Su base para el «blanco como borde» (26 %) es marginal, no un nulo.
- **K-CAT** (MIT, sobre los Excel del KFG): 72,6 %. Su propio informe dice que el detector «tests arithmetic identity only», es decir, cuenta igual una coincidencia tipo 1+2=3.
- **Medrano y Khosla, *LAQ* 36(2): 497–516** (en línea en 2024, impreso en 2025; DOI 10.1017/laq.2024.5): «at least 74% of khipus». Ni el resumen ni la página visible mencionan un nulo. El texto completo está tras un muro de pago: John lo puede conseguir por la universidad.
- **Contreras, arXiv:2607.00185 (v2) y 2610.38580:** ✅ ambos existen. Usa un nulo por permutación de rasgos, pero sus p-valores son gaussianos. **No calibra la búsqueda de sumas.**
- **Corrección histórica:** la reconstrucción de Huánuco viene de la visita de 1549 a los Chupaychu («Mori y Malpartida [1549] 1967»; los nombres de pila no están confirmados). La interpretación decimal clásica es de Catherine Julien (1988, *Ethnohistory* 35(3): 257–279, DOI 10.2307/481802). La visita de Íñigo Ortiz de Zúñiga es de 1562, que es otra fuente distinta.

## 6b. Metadatos del corpus (agregados)
- 600 quipus de 49 museos. Procedencia conocida en 375, de 58 sitios.
- **No hay campo de época ni de género. No hay ningún quipu de Collata. Solo hay cuerdas de nivel 1** en toda la base.
- 24 quipus del Museo de Sitio Puruchuco: posible control positivo con las sumas que publicaron Urton y Brezine en 2005 [verificar].

## 7. Reglas que estamos cumpliendo
- El corpus no se publica ni va a git. Claude solo ve esquema y salidas agregadas.
- Cada familia queda registrada antes de su ejecución y la confirmación se ejecuta una sola vez.
- El p nunca es 0: se calcula como (k+1)/(B+1). Se aplica BH por familia y Bonferroni entre familias.
- Los resultados negativos se reportan igual que los positivos.

## 8. Humanos
- **Daniel:** checkpoint 1, con la sección 0. Confirmar con la organización si se permite IA sobre el corpus y si se pueden publicar figuras agregadas.
- **Compañero (revisor):** leer las secciones 0 y 5 y `PROTOCOL.md`. Tiene que poder explicar: «barajamos los valores de cada khipu miles de veces, repetimos la misma búsqueda y comparamos».
