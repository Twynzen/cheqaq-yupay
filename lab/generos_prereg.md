# GENEROS: pre-registro

Sábado 28 nov 2026, noche. Escrito **antes** de correr `scripts/lab_generos.py corpus`. Hasta aquí el código solo se ha ejecutado sobre el modelo público de Huánuco y sobre fichas sintéticas (modos `modelo` y `sintetico`). Del corpus solo se ha consultado el número de quipus por procedencia. Es una línea exploratoria y post hoc respecto de PROTOCOL v1–v10: se corre una sola vez sobre todas las fichas.

## Pregunta
1. ¿Las fichas se reparten en géneros reconocibles con reglas fijadas de antemano?
2. ¿Cuántas fichas tienen estructura de color por encima del azar y ninguna estructura numérica por encima del azar, y es ese número distinto del que da la independencia entre ambas?
3. ¿Dónde caen el modelo de Huánuco y las fichas de Incahuasi?

## Unidad y fichas evaluables
Ficha `(codigo_qu, codigo_kh)`, sin concatenar. Evaluable si cumple las tres condiciones: al menos 10 valores conocidos, al menos 2 grupos resueltos, y al menos 10 cuerdas con color conocido con 2 colores distintos o más. `NaN` es desconocido, nunca cero. Los colores son fichas opacas.

## Rasgos (B = 999 barajados por ficha, semilla 20261130)
Cada rasgo se compara con el barajado de su propia ficha: z = (real − media nula) / desviación nula, y p de cola superior = (réplicas ≥ real, contando la real) / 1000.

**Numéricos, nulo N1** (se permutan los valores conocidos dentro de la ficha; vacíos y grupos fijos):
- F1: cuerdas suma (`sum_cord_matrix`, L de 2 a 12, exacta).
- GTOT: grupos de 3 cuerdas o más cuya primera o última cuerda es la suma de las demás (al menos 2 sumandos no nulos).
- REP, SUB: como en `scripts/huanuco.py`.
- AABB, ABAB, CAB: como en `scripts/motivos.py`.
- MAG: suma de cuadrados entre grupos de los rangos de los valores (tipo Kruskal–Wallis): los grupos difieren en magnitud.

**Numéricos, nulo N2** (se permuta solo dentro de cada grupo): F1n2, GTOTn2, REPn2, AABBn2, ABABn2, CABn2. Mismos estadísticos.

**Color** (se permutan los colores conocidos entre cuerdas; grupos fijos):
- COL: como en `scripts/huanuco.py`.
- CGRP: pureza de color por grupo, Σ n(grupo, color)² / n(grupo).
- BAND: vecinas del mismo color (bandas), sin mirar los grupos.
- SERI: seriación; máximo para k de 2 a 8 del número de cuerdas i con color(i) = color(i+k) y color(i) ≠ color(i+1).

**Descriptores de dígitos (no entran en las reglas):** DEC (fracción de valores positivos múltiplos de 10), zDEC (exceso de último dígito 0 entre los valores ≥ 10 frente a una binomial con p = 0,1) y D1 (fracción de valores positivos con primer dígito 1).

## Familias
El p de una familia es un min-p de Westfall–Young: en cada réplica se toma el menor p entre sus rasgos y se compara con el de la ficha real. Es un solo contraste válido por ficha y familia.

| Familia | Rasgos | Nulo |
|---|---|---|
| A, aritmética explícita | F1n2, GTOTn2 | N2 |
| R, repetición y redondeo | REP, SUB, AABB, ABAB, CAB | N1 |
| M, magnitud por grupo | MAG | N1 |
| N, ómnibus numérico | F1, GTOT, REP, SUB, AABB, ABAB, CAB, MAG | N1 |
| C, color | COL, CGRP, BAND, SERI | permutación de colores |

Motivo de usar N2 en A (decidido con datos sintéticos, antes del corpus): con N1, las fichas sintéticas sin ningún total pero con grupos de magnitud distinta daban F1 positivo en el 52–68 % de los casos. Con N2 baja al 0–2,5 % y las fichas sintéticas con totales explícitos siguen detectándose al 100 %.

## Umbrales
- **Positiva** en una familia: q < 0,05 con Benjamini–Hochberg sobre las fichas evaluables, por familia (A, R, M, C).
- **Negativa numérica estricta**: p de la familia N ≥ 0,20 (sin corrección; es el criterio contrario, se quiere exigente).
- El modelo es un único contraste: positivo con p < 0,05.

## Reglas de género (jerarquía fija, la primera que se cumple)
1. **A, aritmética explícita:** A positiva.
2. **H, planificación tipo Huánuco:** R positiva (sin A).
3. **G, escalas por grupo:** M positiva (sin A ni R).
4. **C, tabla de color:** C positiva (sin A, R ni M).
5. **S, sin estructura detectable:** ninguna.

El color se informa además como marca en A, H y G. Descriptor secundario, fuera de las reglas: cuántas fichas H tienen además orden interno (familia R2 = REPn2, AABBn2, ABABn2, CABn2 con p < 0,05 bajo N2).

## Informes
- Conteo por género y tabla género × procedencia para los sitios con 8 fichas evaluables o más. Asociación género × sitio (sitios con nombre): χ² con 9.999 permutaciones.
- **Clustering de control.** Vector de 14 z (8 numéricos N1, F1n2, GTOTn2, 4 de color), recortados a [−3, 8]. Ward con k = 5 y k-medias con k = 5. Acuerdo con las reglas: índice de Rand ajustado (ARI). Silueta de Ward para k de 2 a 8. **Criterio:** los géneros son «no arbitrarios» si ARI ≥ 0,30 y la mejor silueta ≥ 0,25. Si no, se informa como un continuo cortado por umbrales. El acuerdo es en parte circular (reglas y clusters usan los mismos rasgos); la comprobación no circular es la asociación de los géneros con los descriptores de dígitos (Kruskal–Wallis por permutación) y con el sitio.

## Pregunta clave: color sin número
- **K** = fichas con C positiva (q < 0,05) y negativa numérica estricta (p_N ≥ 0,20). Es el resultado principal. El género C (regla 4) se informa como versión laxa.
- **Independencia.** Se permuta la marca «C positiva» entre fichas 9.999 veces. Principal: permutación dentro de terciles del número de cuerdas (las fichas grandes tienen más potencia en todo). Referencia: sin estratos. Se informan el esperado, el IC 95 % y las dos colas; el p bilateral es 2 × la cola menor.
- **Positivo** = K difiere de la independencia estratificada con p bilateral < 0,05. En cualquier otro caso se informa que no se distingue de la independencia.
- **Referencia de azar.** Si ninguna ficha tuviera estructura numérica, el 80 % cumpliría p_N ≥ 0,20. Se informa la fracción entre las de color positivo y el estimador de Storey (λ = 0,5) de la proporción de fichas con orden numérico compatible con el barajado, en todo el corpus y entre las de color positivo.
- Lista de códigos y sitios; subconjunto con 30 valores conocidos o más.
- **Lo que no se afirmará.** Que una ficha de K sea «no numérica» o narrativa. K dice que, en las colgantes de nivel 1 y con estos ocho estadísticos, el orden de los valores no se distingue de un barajado mientras que el de los colores sí. Un censo de cantidades sin relación entre vecinas daría lo mismo.

## Anclas
- Predicción: el modelo cae en H y no en A. Las fichas de Incahuasi caen en A más que el resto (Fisher unilateral).
- **Separan** si el modelo es H y al menos la mitad de las fichas evaluables de Incahuasi es A. Si no, se dice que no separan.

## Control sintético (hecho antes del corpus; fichas de 8 grupos de 3 a 7 cuerdas, umbral p < 0,05 sin corrección)

| Ficha sintética | n | A | R | M | N | C | p_N ≥ 0,20 | Género más frecuente |
|---|---|---|---|---|---|---|---|---|
| Nula | 200 | 2 % | 1 % | 8 % | 4 % | 6 % | 82,5 % | S (167) |
| Total al inicio del grupo | 40 | 100 % | 2,5 % | 0 % | 100 % | 2,5 % | 0 % | A (40) |
| Parejas y redondos | 40 | 0 % | 100 % | 100 % | 100 % | 7,5 % | 0 % | H (40) |
| Solo escalas por grupo | 40 | 2,5 % | 37,5 % | 100 % | 100 % | 5 % | 0 % | G (25), H (14) |
| Color por grupo, valores al azar | 40 | 5 % | 7,5 % | 5 % | 7,5 % | 100 % | 80 % | C (34) |
| Seriación de color, valores al azar | 40 | 0 % | 2,5 % | 7,5 % | 5 % | 67,5 % | 85 % | C (25), S (11) |

Modelo de Huánuco: A p = 0,82; R p = 0,004; M p = 0,001; N p = 0,001; C p = 0,005. Género H, con color. REP 9, SUB 3, COL 18 y motivos 1, 1, 2 coinciden con RESULTADOS §0.

## Debilidades conocidas de antemano
- H no distingue «parejas planificadas» de «valores que se repiten porque el grupo tiene pocas cifras distintas»: el 37,5 % de las fichas sintéticas de solo escalas cae en H.
- La familia M tuvo 8 % de falsos positivos en 200 fichas nulas (esperado 5 %, error típico 1,5 %).
- N2 quita potencia a A en grupos de 3 cuerdas (el total cae en un extremo dos de cada tres veces al barajar).
- Solo hay colgantes de nivel 1: sumas contra cuerdas superiores o subsidiarias no se ven.
- La calidad del campo `grupo` condiciona todo salvo F1, BAND y SERI.
