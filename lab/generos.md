# GENEROS: mapa de géneros y fichas con color sin número

Sábado 28 nov 2026, noche. Reglas en `lab/generos_prereg.md`, escritas antes de la corrida. Código en `scripts/lab_generos.py`. Salida por ficha en `reports/private/lab/generos.json`. Una sola corrida sobre el corpus (B = 999, semilla 20261130, 96 s). Exploratorio y post hoc respecto de PROTOCOL v1–v10. Las secciones marcadas **posterior** se añadieron después de ver los resultados y no cuentan como confirmación.

## Resumen
- **403 de 587 fichas son evaluables.** Reparto con las reglas registradas: aritmética explícita 0, planificación tipo Huánuco 42, escalas por grupo 118, tabla de color 154, sin estructura detectable 89.
- **Color sin número: 95 fichas** (color por encima del azar con q < 0,05 y orden numérico compatible con el barajado, p ≥ 0,20). La independencia entre color y número, estratificada por tamaño, predice 103,5 (IC 95 %: 95 a 112). p bilateral = 0,06: **no se distingue de la independencia**.
- **Las anclas no separan con la regla registrada.** El modelo cae en planificación, como se predijo. Ninguna ficha de Incahuasi cae en aritmética explícita: la regla dio cero positivos en todo el corpus. El clustering sí aísla a Incahuasi (posterior, §5).
- **Los géneros por reglas son cortes de un continuo.** Acuerdo con el clustering: ARI 0,18 (Ward) y 0,24 (k-medias), por debajo del 0,30 fijado.

## 1. Fichas evaluables
De 587 fichas se excluyen 142 con menos de 10 valores conocidos, 20 con menos de 2 grupos resueltos y 22 sin 10 cuerdas de color conocido o con un solo color. Quedan 403.

## 2. Tipología por reglas

| Familia | Positivas (q < 0,05) | Con p < 0,05 sin corregir | Esperadas por azar con p < 0,05 |
|---|---|---|---|
| A, aritmética explícita (nulo dentro de grupo) | 0 | 12 | 20 |
| R, repetición y redondeo | 42 | 89 | 20 |
| M, magnitud por grupo | 151 | 175 | 20 |
| C, color | 280 | 291 | 20 |
| N, ómnibus numérico (sin corrección) | — | 189 | 20 |

| Género | Fichas | De ellas, con color positivo | Mediana de valores conocidos |
|---|---|---|---|
| A, aritmética explícita | 0 | — | — |
| H, planificación tipo Huánuco | 42 | 33 | 83 |
| G, escalas por grupo | 118 | 93 | 44,5 |
| C, tabla de color | 154 | 154 | 32 |
| S, sin estructura detectable | 89 | 0 | 24 |

- 22 de las 42 fichas H tienen además orden interno dentro del grupo (familia R2, p < 0,05 con el nulo dentro de grupo). Las otras 20 repiten valores sin que el orden dentro del grupo supere el azar.
- El color es el rasgo más extendido: 280 de 403 fichas (69 %).

**Género × procedencia** (sitios con 8 fichas evaluables o más):

| Procedencia | Fichas | A | H | G | C | S | Color positivo |
|---|---|---|---|---|---|---|---|
| sin procedencia | 136 | 0 | 11 | 34 | 57 | 34 | 91 |
| Pachacamac | 63 | 0 | 7 | 17 | 24 | 15 | 43 |
| Ica | 34 | 0 | 6 | 18 | 6 | 4 | 27 |
| Incahuasi | 25 | 0 | 4 | 5 | 11 | 5 | 19 |
| Leymebamba | 20 | 0 | 0 | 8 | 9 | 3 | 14 |
| Nazca | 10 | 0 | 2 | 4 | 4 | 0 | 9 |
| Huaquerones | 10 | 0 | 2 | 5 | 2 | 1 | 5 |
| Between Ica and Pisco | 8 | 0 | 2 | 2 | 4 | 0 | 7 |

Asociación género × sitio (sitios con nombre): χ² = 23,3, p = 0,18 por permutación, V de Cramér 0,21. **No hay asociación detectable entre género y sitio.** Ica tiene más escalas por grupo (18 de 34) y menos tablas de color (6 de 34) que el resto, pero el contraste global no lo sostiene.

**Clustering de control.**

| Medida | Valor | Criterio registrado |
|---|---|---|
| ARI reglas frente a Ward (k = 5) | 0,18 | ≥ 0,30 |
| ARI reglas frente a k-medias (k = 5) | 0,24 | ≥ 0,30 |
| ARI Ward frente a k-medias | 0,72 | — |
| Mejor silueta de Ward | 0,35 con k = 2; 0,21 con k = 5 | ≥ 0,25 |
| Silueta de los géneros por reglas | 0,02 | — |

El ARI supera al azar (p = 0,001), pero no llega al umbral. Veredicto según el criterio: **los géneros por reglas son un continuo cortado por umbrales**. Los dos clusterings coinciden entre sí mucho más que con las reglas, así que los datos tienen una partición propia y es distinta de la registrada:

| Cluster de Ward | Fichas | Perfil (z medio) | Géneros por reglas que contiene |
|---|---|---|---|
| 1 | 65 | bandas de color ligadas al grupo (COL 5,1; BAND 5,5), número plano | C 59 |
| 2 | 80 | color por grupo (COL 6,6) más magnitud por grupo (MAG 5,5) y repetición (REP 2,5) | G 45, H 26, C 9 |
| 3 | 161 | todo débil | S 82, G 37, C 31, H 11 |
| 4 | 14 | sumas con el nulo N1 (F1 6,2; GTOT 7,7) | C 9, S 4, G 1 |
| 5 | 83 | seriación de color (SERI 6,7), sin bandas | C 46, G 31, H 5 |

La partición de los datos separa dos formatos de color (bandas y seriación) que la regla junta en «tabla de color», y encuentra un grupo aritmético que la regla no ve.

**Comprobación no circular.** Los descriptores de dígitos, que no entran en las reglas, difieren entre géneros: DEC p = 0,001 (medianas: S 20 %, H 14 %, G 14 %, C 9 %), zDEC p = 0,010, primer dígito 1 p = 0,027. Los efectos son pequeños.

## 3. Pregunta clave: color sin número

| | Valor |
|---|---|
| Fichas con color positivo (q < 0,05) | 280 de 403 |
| Fichas con orden numérico compatible con el barajado (p_N ≥ 0,20) | 155 de 403 |
| **K, color sin número** | **95** (23,6 % de las evaluables; 16,2 % de las 587) |
| Esperado por independencia, estratificado por tamaño | 103,5 (IC 95 %: 95 a 112); p bilateral 0,060 |
| Esperado por independencia, sin estratos | 107,7 (IC 95 %: 99 a 117); p bilateral 0,010 |
| Versión laxa: género C (color positivo, ninguna familia numérica positiva tras BH) | 154 |
| K con 30 valores conocidos o más | 53 |

- **Lectura.** K queda algo por debajo de la independencia, y la diferencia se reduce al controlar el tamaño. Con el criterio registrado (estratificado, p < 0,05) **no se distingue de la independencia**. El color y el número no se excluyen: las fichas con color tienen estructura numérica tan a menudo como las demás, o algo más (144 de 280 frente a 45 de 123 con p_N < 0,05).
- **Referencia de azar.** Si ninguna ficha tuviera estructura numérica, el 80 % de las de color cumpliría p_N ≥ 0,20. Lo cumple el 34 %.
- **Estimador de Storey.** La proporción de fichas cuyo orden numérico es compatible con el barajado se estima en 44 % en todo el corpus evaluable, 41 % entre las de color positivo y 50 % entre las demás.

**Relación con Urton.** Urton sostiene desde hace años que una parte de los khipus, que suele cifrar en torno a un tercio, no sigue la convención numérica. Nuestros números son del mismo orden (24 % de fichas con color y sin orden numérico; 44 % sin orden numérico según Storey), pero **no miden lo mismo**. El criterio de Urton mira los nudos (tipos y disposición anómalos). El nuestro mira el orden de valores ya leídos como números: si barajarlos cambia algo. Una lista de cantidades independientes (un censo) da «sin estructura» y es plenamente numérica. Esta línea no confirma ni refuta la cifra de Urton. Aporta una lista concreta de fichas donde el orden de los colores lleva información y el de los valores, con estas pruebas, no.

**Las 95 fichas** (un quipu cada una; * = 30 valores conocidos o más):

| Procedencia | Fichas | Códigos |
|---|---|---|
| sin procedencia | 37 | QU0001, QU0005*, QU0006*, QU0010, QU0012*, QU0032*, QU0035, QU0049*, QU0051*, QU0058*, QU0060*, QU0070, QU0072, QU0081, QU0087*, QU0165, QU0218, QU0265*, QU0267*, QU0275*, QU0276*, QU0277, QU0279, QU0325*, QU0336*, QU0337, QU0350, QU0352, QU0365, QU0374, QU0384, QU0385, QU0395, QU0426*, QU0438*, QU0473*, QU0567* |
| Pachacamac | 15 | QU0106*, QU0109*, QU0112, QU0156*, QU0170, QU0422*, QU0464, QU0465*, QU0474*, QU0522, QU0524, QU0529, QU0534*, QU0536, QU0540 |
| Leymebamba | 4 | QU0230*, QU0232*, QU0235*, QU0238* |
| Santa | 4 | QU0310*, QU0312*, QU0313*, QU0314* |
| Nazca | 4 | QU0033*, QU0229, QU0334*, QU0346* |
| Between Ica and Pisco | 4 | QU0108*, QU0119, QU0172, QU0186 |
| Ica | 4 | QU0131*, QU0141, QU0213, QU0417* |
| Playa Miller #6, Arica | 2 | QU0281*, QU0353* |
| Puruchuco | 2 | QU0287*, QU0297* |
| Incahuasi | 2 | QU0484*, QU0485* |
| Armatambo, Huaca San Pedro | 2 | QU0507, QU0512 |
| Huacho | 2 | QU0098*, QU0455* |
| Otros 13 sitios, una ficha cada uno | 13 | QU0361 (Chancay), QU0379 (Callango Ocucaje), QU0562 (Armatambo, Lima), QU0270* (Pueblo Libre), QU0416* (Pachacamac, otra etiqueta), QU0421* (Santa Clara, Nazca), QU0433 (Ica/Pisco), QU0449 (Pisco), QU0288* (Huaquerones), QU0414 (Huaca Pérez), QU0565 (Cerro Solar), QU0341 (Paracas), QU0399* (Chuquitanta) |

Santa tiene 4 fichas evaluables y las 4 están en la lista, todas con bandas de color por grupo. Son pocas fichas para un contraste, pero es el único sitio donde ocurre.

**Posterior: formato y tamaño de las 95.**
- 58 tienen bandas o color por grupo, 34 solo seriación y 3 ambos.
- Por tercil de valores conocidos: 36 de 127 (10 a 23 valores), 32 de 140 (24 a 56) y 27 de 136 (57 a 340). En el tercil grande la potencia numérica es mayor y K baja, pero no desaparece.
- Subconjunto más defendible, con 30 valores o más y p_N ≥ 0,5 (34 fichas): QU0005, QU0012, QU0033, QU0049, QU0051, QU0058, QU0060, QU0087, QU0109, QU0156, QU0230, QU0232, QU0267, QU0275, QU0276, QU0281, QU0287, QU0288, QU0297, QU0310, QU0312, QU0313, QU0314, QU0325, QU0336, QU0353, QU0399, QU0417, QU0421, QU0422, QU0473, QU0474, QU0484, QU0534.

## 4. Anclas (regla registrada)

**Modelo de Huánuco.** Cae en H, planificación, con color: R p = 0,004; M p = 0,001; C p = 0,005; A p = 0,82. Predicción cumplida. Bajo el nulo dentro de grupo, su orden interno no supera el azar (R2 p = 0,15): con 26 cuerdas, lo que lo distingue es que los grupos difieren entre sí. En el espacio del clustering, el modelo queda más cerca del cluster 3 (todo débil) que del 2, porque los z crecen con el número de cuerdas y el modelo es corto.

**Incahuasi.** 25 fichas evaluables: A 0, H 4, G 5, C 11, S 5. Predicción incumplida. **Con la regla registrada las anclas no separan**: el modelo es H y ninguna ficha de Incahuasi es A.

Dos causas, ambas de diseño y no del corpus:
1. **Resolución.** Con B = 999 el p mínimo es 0,001. Con 403 fichas, BH exige al menos 9 fichas con p = 0,001 para declarar una sola. La familia A no podía dar un positivo aislado.
2. **Nulo dentro de grupo.** Quita potencia cuando los grupos son cortos, como se advirtió en el pre-registro. Con N2 solo 12 fichas bajan de p < 0,05, menos que las 20 que da el azar.

## 5. Posterior: Incahuasi sí se separa, por otra vía

Nada de esto estaba registrado. Se calcula releyendo el JSON, sin nuevos barajados.

| Criterio | Incahuasi | Resto | Fisher unilateral |
|---|---|---|---|
| Cluster 4 de Ward (sumas) | 10 de 25 | 4 de 378 | p = 1 × 10⁻¹⁰ |
| F1 o GTOT con nulo N1, p < 0,05 (Bonferroni entre los dos) | 13 de 25 | 20 de 378 | p = 2 × 10⁻⁹ |
| Familia A registrada (N2), p < 0,05 sin BH | 4 de 25 | 8 de 378 | p = 0,004 |

- El cluster 4 son 14 fichas: QU0476, QU0477, QU0487, QU0488, QU0489, QU0490, QU0491, QU0497, QU0498, QU0499 (Incahuasi), QU0057, QU0351, QU0411 (sin procedencia) y QU0432 (Pisco). Las cuatro de fuera son candidatas a compartir el formato de almacén de Incahuasi.
- El modelo no está en ese cluster ni cerca. **En el mapa de los datos las dos anclas sí caen en regiones distintas**; en el mapa de las reglas, no.
- Fuera de Incahuasi, 20 fichas con p < 0,05 frente a 19 esperadas por azar: coincide con H1 de RESULTADOS (las sumas no superan el azar fuera de Incahuasi).
- Ni siquiera con N1 sobrevive ninguna ficha a BH con B = 999, por el mismo límite de resolución.

## 6. Debilidades y lo que diría un revisor hostil

| Hallazgo | Punto más débil | Objeción hostil |
|---|---|---|
| Tipología de 5 géneros | ARI 0,18–0,24 y silueta 0,02: no son clases naturales | «Son umbrales sobre un continuo. Otra jerarquía daría otros conteos.» Es cierto. |
| Género y tamaño | La mediana de valores conocidos va de 24 (S) a 83 (H); p = 0,0001. Tamaño y evidencia numérica correlacionan (Spearman 0,34) | «Su género S son fichas pequeñas sin potencia, no un género.» En buena parte, sí. |
| H, planificación | 20 de 42 no tienen orden interno; la repetición puede venir de grupos con pocas cifras distintas | «No son cuentas como la de Huánuco, son grupos homogéneos.» El control sintético ya lo mostró (37,5 %). |
| K = 95 | No se distingue de la independencia (p = 0,06). Ausencia de estructura en el nivel 1 es evidencia débil: no se ven subsidiarias, cuerdas superiores ni relaciones entre fichas | «Un censo de cantidades independientes da lo mismo. No han encontrado khipus narrativos.» Correcto: son candidatos, no un hallazgo. |
| K y potencia | 36 de las 95 tienen 23 valores o menos | «Con 15 cuerdas no se detecta nada.» Por eso se da el subconjunto de 34. |
| Color positivo en el 69 % | COL, CGRP y BAND se disparan en cuanto el encargado cambió de hilo por grupo; dependen de cómo se codificó `grupo` | «El color separa grupos, eso ya se sabía.» Sí; el aporte es la lista cruzada con el número. |
| Incahuasi en el cluster 4 | Posterior. Se vio el resultado antes de formular el contraste | «Eligieron el criterio después.» Sí, y así está rotulado. Requiere un pre-registro nuevo con B mayor. |
| Sin efecto de sitio | Solo 8 sitios con 8 fichas o más; 136 fichas sin procedencia | «No tienen potencia para ver diferencias regionales.» Es probable. |

## 7. Qué queda

- **Negativo firme:** color y número no se excluyen en el corpus. El número de fichas con color y sin orden numérico es el que da la independencia.
- **Negativo de diseño:** la regla registrada para la aritmética explícita no detecta a Incahuasi. La lección es técnica: BH con B = 999 no puede declarar familias raras.
- **Útil para un arqueólogo:** 34 fichas grandes donde el color está ordenado y los valores no, y 4 fichas de fuera de Incahuasi que se agrupan con sus khipus de almacén.
- **Siguiente paso, si se hace:** registrar el contraste de Incahuasi con N1, B ≥ 9.999 y sin mirar de nuevo; y repetir K cuando haya cuerdas subsidiarias.
