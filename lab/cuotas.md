# CUOTAS — informe

Sábado 28 nov 2026. Regla en `lab/cuotas_prereg.md`, escrita antes de abrir el corpus. Código: `scripts/lab_cuotas.py`. Salida por ficha: `reports/private/lab/cuotas.json` (fuera de git). Una sola corrida sobre el corpus, B = 999, semilla 20261130, 33 s. Exploratorio y post hoc respecto de PROTOCOL v1–v10. Aquí solo hay agregados, p-valores y códigos de quipu.

## Respuesta corta

Los quipus arqueológicos, en conjunto, **no** son cuotas como el modelo de Huánuco. Una minoría sí tiene números redondos en decenas muy por encima de lo que da el resto del corpus: **37 fichas de 373** pasan a la vez el cuanto común (T1) y el último dígito (T4). El cuanto es 10 en 34 de las 40 fichas que pasan T1. La base con tasas enteras escrita dentro del quipu (lo que haría de un número una *cuota* y no solo un número redondo) **no aparece**: 0 fichas tras BH. La razón 2:1 **no** es especial entre vecinas; sí asoma, débil, dentro de los motivos AABB y CAB.

## Qué se midió

| Prueba | Estadístico | Nulo |
|---|---|---|
| T1 cuanto común | máx_q f(q)·ln q sobre valores distintos | NV: cada valor se cambia por otro de ±25 % tomado de los demás quipus |
| T2 razones simples | pares vecinos del mismo grupo con razón 2:1 … 5:4 | NV (principal); N1, barajado de la casa (descriptor) |
| T3 base y tasas | mejor base N (interna o decimal): fracción de valores que son k % de N, k = 1…50 | NV, con la búsqueda de base repetida en cada réplica |
| T4 último dígito | múltiplos de 10 entre valores distintos ≥ 10 | binomial contra 0,12 |

425 fichas cumplen la regla de la casa. Evaluables: T1 y T3, 373; T2, 397; T4, 289. Ningún valor no entero. NV dejó fijos 722 de 10.676 valores distintos, casi todos 1, 2 y 3 por construcción; solo 4 de 8.771 valores ≥ 10 quedaron sin vecindad.

## Control: el modelo de Huánuco (con el pool real)

| Prueba | Modelo | Azar | p |
|---|---|---|---|
| T1 cuanto (sale q = 20) | U = 2,33 | 0,89 (NV); 0,76 (NJ) | 0,001; 0,001 |
| T2 razones simples, NV | 6 de 10 pares | 0,49 | 0,002 |
| T2 razones simples, N1 (barajado) | 6 | 6,9 | **0,78** |
| T2 solo 2:1, NV | 3 | 0,15 | 0,031 |
| T3 base, cualquiera | W = 0,89 | 0,27 | 0,001 |
| T3 base interna | W = 0,67 | 0,15 | 0,002 |
| T4 último dígito | 8 de 9 | 12 % | < 10⁻⁶ |
| Motivos en razón simple | 3 de 4 | 0,18 | 0,001 |

El modelo pasa todo salvo el barajado de la casa en T2, y eso es informativo: sus razones simples son propiedad de **los números**, no del orden. Cualquier emparejamiento de sus valores da razones simples. Barajar cuerdas no sirve para detectar cuotas.

## Corpus: real frente a azar

| Prueba | Real | Azar | p agregado | Fichas p < 0,05 (esperadas) | Fichas BH |
|---|---|---|---|---|---|
| T1 cuanto, NV | 232,2 | 199,4 | 0,001 | 65 (18,7) | **40** |
| T1 cuanto, NJ (sin preferencia) | 232,2 | 178,1 | 0,001 | 110 (18,7) | 77 |
| T1 cuanto, NV dentro del sitio (158 fichas) | 96,0 | 87,1 | 0,001 | 25 (7,9) | 14 |
| T2 razones simples, NV | 3.635 | 3.196,9 | 0,001 | 39 (19,9) | 8 |
| T2 razones simples, N1 | 3.635 | 3.164,3 | 0,001 | 63 (19,9) | 32 |
| T3 base, cualquiera | 158,8 | 148,9 | 0,001 | 37 (18,7) | 8 |
| T3 base interna | 18,2 | 15,8 | **0,148** | 20 (18,7) | **0** |
| T3 base decimal | 156,6 | 146,7 | 0,001 | — | — |
| T4 último dígito | 22,4 % múltiplos de 10 | 12 % | — | 108 (14,5) | **76** |

Veredicto con la regla registrada (agregado p ≤ 0,01 **y** más del doble de fichas esperadas con p < 0,05):

- **T1: positivo.** 65 frente a 18,7. Pero es un efecto de una minoría: 40 de 373 fichas (11 %), y el exceso agregado es del 16 %.
- **T4: positivo**, mismo fenómeno medido sin usar el corpus como referencia. La mediana por ficha es 20 % de múltiplos de 10; el modelo tiene 89 %. Solo 5 fichas llegan al 80 %.
- **T2: no general; concentrado en 8 fichas.** 39 frente a 19,9 no llega al doble. En sintético puro este agregado salió ligeramente liberal (p = 0,03 en una de dos semillas), así que el p = 0,001 agregado vale poco por sí solo. Las 8 fichas pasan BH justo en el suelo de resolución (q = 0,0496 con p = 0,001).
- **T3: no general.** 37 frente a 18,7. Todo lo que hay viene de la base decimal, que es T1 con otro nombre. La base interna (máximo, total de ficha, total de grupo) no supera el azar y ninguna ficha pasa BH. Es el resultado negativo más importante: no encontramos el número del que las demás cuerdas serían un porcentaje.

### ¿Es especial 2:1?

| Razón | Real | Azar NV | Factor | p NV |
|---|---|---|---|---|
| 2:1 | 1.053 | 910,5 | 1,16 | 0,001 |
| 4:3 | 295 | 232,3 | 1,27 | 0,001 |
| 5:3 | 234 | 194,2 | 1,21 | 0,017 |
| 5:1 | 286 | 238,8 | 1,20 | 0,014 |
| 5:4 | 224 | 186,4 | 1,20 | 0,011 |
| 5:2 | 261 | 220,0 | 1,19 | 0,014 |
| 4:1 | 314 | 273,7 | 1,15 | 0,029 |
| 3:2 | 488 | 464,6 | 1,05 | 0,112 |
| 3:1 | 480 | 476,5 | 1,01 | 0,410 |

**No.** 2:1 supera el azar, pero su factor (1,16) no es el mayor y su cuota dentro de las razones simples es la esperada (29,0 % frente a 28,5 %; p = 0,24). El exceso es parejo en casi todas las razones: es lo que produce la redondez, no una regla de «hombre y mujer» ni de mitades.

### Dentro de los motivos del modelo (253 instancias únicas en 114 fichas)

| Motivo | Instancias | En razón simple, real / azar (p) | En 2:1, real / azar (p) |
|---|---|---|---|
| AABB | 88 | 53 / 46,4 (0,013) | 25 / 18,5 (0,001) |
| ABAB | 54 | 35 / 31,8 (0,099) | 11 / 11,0 (0,64) |
| CAB | 111 | 63 / 59,0 (0,11) | 26 / 17,2 (0,001) |
| Todos | 253 | 151 / 137,2 (0,001) | 62 / 46,7 (0,001) |

Aquí 2:1 sí sobresale en AABB y CAB: 15 instancias más de las esperadas en todo el corpus. ABAB, que es justo el motivo que en el modelo lleva el 120/60, no muestra nada. Es un indicio pequeño, y este nulo salió algo liberal en sintético (p = 0,05 en una de dos semillas sin señal).

## Por procedencia (≥ 5 fichas; descriptores)

| Procedencia | Fichas | Evaluables T1 | Múltiplos de 10 | Múltiplos de 5 | Primer dígito 1 | BH T1 | BH T4 |
|---|---|---|---|---|---|---|---|
| sin procedencia | 142 | 122 | 23 % | 33 % | 31 % | 10 | 18 |
| Pachacamac | 70 | 63 | 25 % | 35 % | 30 % | 12 | 17 |
| Ica | 36 | 28 | 24 % | 33 % | 32 % | 3 | 5 |
| Incahuasi | 25 | 24 | 22 % | 30 % | 35 % | 3 | 6 |
| Leymebamba | 20 | 19 | 16 % | 26 % | 32 % | 0 | 1 |
| Huaquerones | 12 | 10 | 20 % | 23 % | 35 % | 0 | 0 |
| Nazca | 10 | 9 | 22 % | 34 % | 32 % | 0 | 2 |
| Between Ica and Pisco | 8 | 7 | 20 % | 29 % | 30 % | 0 | 2 |
| Callango, Ocucaje (valle de Ica) | 7 | 6 | 49 % | 53 % | 25 % | 2 | 3 |
| Hacienda Ullujalla y Callengo | 6 | 4 | 28 % | 41 % | 30 % | 0 | 2 |
| Armatambo, Huaca San Pedro | 6 | 5 | 53 % | 53 % | 30 % | 1 | 1 |
| Huacho | 5 | 5 | 29 % | 38 % | 31 % | 0 | 2 |
| Marquez | 5 | 5 | 49 % | 57 % | 26 % | 3 | 4 |

- El primer dígito es Benford en todas partes (30–35 % de unos): por magnitud, todos parecen conteos.
- El último dígito separa sitios. Marquez, Callango y Armatambo rondan el 50 % de decenas; Leymebamba (16 %) y Huaquerones no tienen ni una ficha con cuanto. Pachacamac concentra 12 de las 40 fichas T1.
- Son grupos de 5 a 7 fichas: descriptor, no prueba.

## Los quipus más fuertes (ranking registrado: pruebas con BH, desempate por z de T1)

| Quipu | Procedencia | Pruebas BH | T1: U real / azar (z) | T4: decenas | T2 real / azar NV | T3 W real / azar |
|---|---|---|---|---|---|---|
| **QU0425** | Pachacamac | 4 de 4 | 1,15 / 0,57 (5,6) | 13 de 24 | 13 / 2,2 | 0,46 / 0,19 |
| **QU0491** | Incahuasi | 4 de 4 | 0,81 / 0,52 (4,4) | 42 de 118 | 8 / 1,1 | 0,14 / 0,06 |
| **QU0184** | Pachacamac | 3 de 4 | 1,75 / 0,61 (9,4) | 16 de 17 | 4 / 1,7 (no BH) | 0,29 / 0,06 |

Otros nueve con 3 de 4: QU0420, QU0168, QU0431 y QU0113 (Pachacamac), QU0120 y QU0150 (Ica), QU0375 (Callango), QU0136 (Marquez), QU0569 (sin procedencia). En todos el cuanto es 10, salvo QU0136 (100).

- QU0184 y QU0168 son los únicos con base **interna** individualmente llamativa (W_int 0,29 y 0,82 frente a 0,06 y 0,05; p = 0,001 cada uno), pero no sobreviven a BH dentro de esa familia (q = 0,12). Son los dos donde un arqueólogo debería buscar un total del que las demás cuerdas sean tasas.
- QU0491 solo tiene 36 % de decenas. Pasa por tamaño (119 valores distintos), no por parecerse al modelo.

## Cruce con los candidatos de v9 y v10 (posterior)

Los candidatos por estructura no son los candidatos por cuotas. QU0492, QU0333, QU0461, QU0308, QU0453 y QU0076 no pasan T1 (p entre 0,14 y 0,86); solo QU0333 pasa T4, con 24 % de decenas. De los motivos, QU0413 y QU0140 tampoco. El único que coincide es **QU0434** (Ica/Pisco), ya señalado en RESULTADOS §0 por su 99 % decimal: pasa T1 (z = 7,0) y T4 (11 de 11). QU0442 no es evaluable aquí (7 valores distintos). Parecerse al modelo en forma y parecerse en números son dos cosas distintas, y casi ningún quipu tiene las dos.

## Comprobaciones posteriores (no registradas)

- **Daño.** Si la redondez viniera de cuerdas rotas, las fichas con más valores desconocidos serían más redondas. La correlación de rangos entre fracción de cuerdas sin valor y z de T1 es 0,06 (373 fichas); con la fracción de decenas, 0,11 (289). Débil. No descarta la pérdida de nudos de unidades cuerda a cuerda, que esta base no permite medir.
- **Sitio.** Con el sorteo restringido a quipus de la misma procedencia, 13 de las 19 fichas T1 evaluables así siguen pasando BH. La redondez no se explica solo por «Pachacamac es redondo».
- **NJ frente a NV.** Las 40 fichas T1 pasan también contra el nulo sin preferencia. NV es el más exigente de los dos.

## Punto débil de cada hallazgo

| Hallazgo | Lo que diría un revisor hostil |
|---|---|
| 40 fichas con cuanto común | «Es DEC otra vez.» Cierto: el cuanto es 10 en 34 de 40. Lo nuevo es que se compara con números de la misma magnitud de otros quipus y por valores distintos, no por cuerdas. No añade un fenómeno, lo acota. |
| 76 fichas con último dígito redondo | Un cero en unidades es ausencia de nudos. Unidades perdidas, no anotadas o no anudadas dan lo mismo que una cuota. Y p0 = 0,12 es una elección. |
| T2, 8 fichas | Agregado ligeramente liberal en sintético; BH en el suelo de B = 999; las razones simples son consecuencia aritmética de la redondez. No es evidencia independiente. |
| 2:1 en motivos | 15 instancias de exceso; nulo algo liberal; ABAB, el motivo de las parejas en el modelo, no lo muestra. |
| T3 | Con base decimal no añade nada a T1. Con base interna es negativo. |
| Sitios redondos | 5 a 7 fichas por sitio; pueden compartir colector, museo o quien midió. |
| Todo | Un número redondo no es una cuota. Cuota exige base y tasa, y la base no aparece. Un inventario redondeado o una asignación por lotes daría los mismos números. |

## Qué queda

1. Lo que distingue al modelo de Huánuco es que sus números son decimales y conmensurables. Eso es raro en el corpus: unas 40 fichas de 373, concentradas en la costa central y sur (Pachacamac, Ica, Marquez, Callango).
2. Para esas fichas hay una lectura contrastable: registros de asignación o planificación, del tipo del modelo, frente a conteos de cosas. La prueba es externa (contexto de hallazgo, cuerdas subsidiarias, conservación de los nudos de unidades).
3. La hipótesis fuerte de Julien, tasas enteras sobre una base decimal presente en el quipu, no se sostiene con estos datos: la base interna no supera el azar.
4. Para el pitch: sirve como **filtro** (qué quipus mirar primero con el modelo al lado) y como resultado negativo limpio (2:1 no es una firma general). No es una lectura.
