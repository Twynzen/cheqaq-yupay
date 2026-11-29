# COLOR-LEXICO: ¿el color marca una categoria que predice el valor, y se comparte dentro de un sitio?

Sabado 28 nov 2026. Regla escrita antes de tocar el corpus: `lab/color_lexico_prereg.md`. Codigo: `scripts/lab_color_lexico.py`.
Salida por ficha: `reports/private/lab/color_lexico.json` (fuera de git). Aqui solo hay agregados, p-valores y codigos de quipu.
Post hoc respecto de PROTOCOL v1-v10 y exploratorio: una pasada sobre las 587 fichas, B = 999, semilla 20261130, 9 s.

Se reproduce con:
`python -I scripts/lab_color_lexico.py data/extracted/sqlite/quipus_hackathon.sqlite data/raw/huanuco-QU10001.csv reports/private/lab/color_lexico.json`

## Resumen

| Prueba | Real | Azar | p | Regla registrada |
|---|---|---|---|---|
| T1-A: color predice valor (barajado libre) | suma eta^2 121,0 | 67,5 | 0,001 | positivo, 132 de 387 fichas tras BH |
| T1-B: lo mismo, barajando solo dentro del grupo | suma eta^2 103,3 | 72,6 | 0,001 | **positivo**, 81 de 317 fichas tras BH |
| T2: orden color-valor compartido, mismo sitio | r medio 0,113 (372 pares) | 0,00 | 0,003 (L) y 0,003 (V) | **positivo «lexico»** |
| T2: mismo sitio frente a sitios distintos | D = 0,094 | 0,00 | 0,023 (S) | **positivo «de sitio»**, justo |
| T3: la cuerda de color distinto es el maximo del grupo | 92 de 422 grupos | 98,4 | 0,79 | **negativo** |
| T3 secundario: es el minimo | 104 de 422 | 84,1 | 0,008 | supera el azar; por sitio va en sentidos opuestos |

El modelo de Huanuco **no** muestra por si solo ninguna de las tres reglas (26 cuerdas no dan potencia). Ver «Control».

## T1. El color predice el valor dentro de la ficha

Estadistico: eta^2 de los rangos del valor por codigo de color. 387 fichas elegibles (de 425 con la regla de la casa).

- **Nulo A (libre).** Mediana de eta^2: 0,27 real frente a 0,12 barajado. 163 fichas con p < 0,05 (esperadas 19,4); 132 con q < 0,05.
  Esto es casi lo que §0 ya decia: el color va con el grupo y los grupos difieren. No es nuevo.
- **Nulo B (dentro del grupo).** 317 fichas tienen al menos 10 cuerdas en grupos con dos colores y dos valores. 116 con p < 0,05 (esperadas 15,9); **81 con q < 0,05**. Agregado 103,3 frente a 72,6, p = 0,001.
  Esto si es nuevo: dentro de un mismo grupo, las cuerdas de un color llevan valores sistematicamente distintos de las de otro color.
- Por procedencia (fichas BH bajo B / evaluables bajo B): Pachacamac 19/48, Incahuasi 10/20, Huacho 4/5, Ica 4/24, Leymebamba 4/19, sin procedencia 26/106.
- Fichas mas fuertes bajo B (todas con p = 0,001, el minimo posible con B = 999; ordenadas por exceso de eta^2): QU0107 (Pachacamac, 0,96 frente a 0,34), QU0395 (sin procedencia, 0,78 / 0,19), QU0411 (sin procedencia, 0,72 / 0,14), QU0131 (Ica, 0,85 / 0,28), QU0539 (Pachacamac, 0,74 / 0,18), QU0275 (sin procedencia, 0,62 / 0,06).

**Punto debil.** El nulo B no separa color de **posicion dentro del grupo**. Si cada grupo repite la misma serie de colores (seriacion) y la misma forma de valores (por ejemplo el primero grande), el color predice el valor solo porque marca el puesto. Un revisor hostil dira: «han medido que la primera cuerda de cada grupo es distinta, no que el color signifique algo». Es correcto que no lo distinguimos. Lo que si queda: color, puesto y valor estan atados dentro del grupo en una de cada cuatro fichas evaluables.

## T2. ¿Se comparte el orden entre quipus del mismo sitio?

Por ficha y codigo: media del rango normalizado del valor (solo codigos con >= 2 cuerdas). Por par de quipus distintos con >= 3 codigos comunes: correlacion de esas puntuaciones. 203 fichas de 203 quipus con procedencia, 270 codigos, 372 pares del mismo sitio y 3.016 de sitios distintos.

| | r medio real | Nulo L (etiquetas) | Nulo V (valores) |
|---|---|---|---|
| Pares del mismo sitio | **0,113** | 0,00, p = 0,003 | 0,00, p = 0,003 |
| Pares de sitios distintos | 0,020 | 0,00, p = 0,046 | 0,00, p = 0,068 |
| Diferencia D | 0,094 | permutando sitios entre quipus: p = 0,023 | |

- Segun la regla: positivo «lexico» y positivo «de sitio». Entre sitios distintos la alineacion es casi nula: no hay una convencion general clara.
- **Tamano del efecto: pequeno.** r medio 0,11; solo el 56 % de los pares del mismo sitio tiene r > 0. No es «el color X significa grande en todo el sitio»; es una tendencia.
- Por sitio (>= 3 quipus y >= 10 pares; BH entre 5 sitios):

| Sitio | Quipus | Pares | r medio | p (L) | p (V) | q | Pasa |
|---|---|---|---|---|---|---|---|
| Pachacamac | 47 | 179 | 0,142 | 0,006 | 0,007 | 0,03 | si |
| Huaquerones | 9 | 18 | 0,283 | 0,047 | 0,053 | 0,12 | no |
| Leymebamba | 17 | 95 | 0,045 | 0,20 | 0,22 | 0,34 | no |
| Incahuasi | 17 | 44 | 0,023 | 0,37 | 0,36 | 0,46 | no |
| Ica | 27 | 10 | 0,010 | 0,48 | 0,49 | 0,48 | no |

- **Solo Pachacamac pasa.** Aporta 179 de los 372 pares, asi que el resultado global es en buena parte Pachacamac.
- Incahuasi, el sitio de las sumas (H2), **no** muestra lexico compartido (0,02). Leymebamba tampoco.

**Posterior (anadido tras ver el resultado; no cuenta como confirmacion).**
- Sin Pachacamac quedan 193 pares del mismo sitio con r medio 0,087; p = 0,037 (L) y 0,032 (V). El efecto baja pero no desaparece.
- En Pachacamac, r mediano 0,26 y 58 % de pares con r > 0. De 19 quipus con >= 8 pares, 16 tienen r medio positivo: no depende de dos o tres quipus. Los mas alineados con el resto del sitio: QU0520 (0,57), QU0106 (0,40) y QU0425.

**Punto debil.** (1) Un solo sitio sostiene el resultado, y p = 0,023 en la comparacion entre sitios no resiste una correccion por las tres pruebas de este informe. (2) «Procedencia» es una cadena de catalogo: Pachacamac puede reunir un solo lote, un solo taller o incluso quipus emparejados (copias de un mismo registro); eso seria una convencion de lote, no de sitio, y no lo hemos descartado. (3) Como en T1, el color puede estar marcando el puesto en el grupo: quipus del mismo formato compartirian «lexico» sin que el color signifique una categoria. (4) Solo entran 203 de las 425 fichas evaluables (las demas no tienen procedencia o no llegan a 3 codigos con >= 2 cuerdas); la muestra son los quipus con procedencia y de colores mas corrientes.

## T3. La cuerda de color distinto, ¿es la cabeza?

422 grupos (en fichas elegibles) tienen exactamente una cuerda de color distinto y el resto de un mismo color.

- **Global: no.** La distinta es el maximo estricto en 92 grupos; por azar, 98,4 (p = 0,79). Es el minimo estricto en 104; por azar, 84,1 (p = 0,008).
- **Por sitio (declarado descriptivo en el pre-registro) los sentidos son opuestos:**

| Sitio | Grupos | Es el maximo: real / azar | p | Es el minimo: real / azar | p |
|---|---|---|---|---|---|
| Incahuasi | 102 | **44 / 28,6** | 0,002 | 11 / 28,9 | 1,0 |
| Ica | 26 | **12 / 5,0** | 0,001 | 2 / 4,4 | 0,95 |
| Pachacamac | 63 | 5 / 15,3 | 1,0 | **34 / 13,1** | 0,001 |
| Leymebamba | 31 | 7 / 5,9 | 0,37 | 4 / 4,0 | 0,59 |
| sin procedencia | 121 | 16 / 26,0 | 1,0 | 30 / 20,2 | 0,01 |

- Lectura: en Incahuasi e Ica la cuerda distinta tiende a ser la mayor; en Pachacamac, la menor. La hipotesis unica «distinta = cabeza» es falsa para el corpus; lo que aparece es una regla **distinta en cada sitio**, que por eso se anula al sumar.
- Quipus con mas aciertos «cabeza» sobre el azar: QU0491 (Incahuasi, 12 de 15 grupos; azar 5,0), QU0499 (Incahuasi, 9 de 9; azar 3,0), QU0487 (Incahuasi, 4 de 4; azar 1,3).

**Punto debil.** El contraste por sitio no era la prueba primaria: son diez p-valores descriptivos (aguantan Bonferroni x10, pero se miraron despues del global negativo). En Incahuasi la explicacion mas barata ya esta en H2: es el sitio de las sumas, y una cuerda de total es a la vez la mayor y de otro color. Eso es «cuerda de suma marcada con color», coherente con lo sabido, no un lexico nuevo. Los grupos proceden de pocos quipus (QU0491 y QU0499 solos dan 21 de los 44 aciertos de Incahuasi).

## Control: el modelo de Huanuco (QU10001)

| Regla | Modelo | Barajado | p |
|---|---|---|---|
| T1-A, eta^2 | 0,30 | 0,20 | 0,17 |
| T1-B, eta^2 | 0,30 | 0,31 | 0,62 |
| T3, distinta = maximo | 1 de 1 grupo (cuerdas 22-24) | 0,33 | 0,35 |
| T2, modelo frente a 42 fichas con >= 3 codigos comunes | r medio 0,08 | -0,01 | 0,36 |

**El modelo no muestra ninguna de las tres reglas por encima de su barajado.** En el modelo el color no predice el valor: `W` aparece con valores de todos los tamanos, y lo que el color marca alli es el tipo de servicio y el grupo, no la magnitud. Por tanto estas reglas no miden «parecerse al modelo»; miden otra cosa que el corpus tiene y el modelo, con 26 cuerdas, no deja ver.

## Veredicto

- **Solido:** en 81 fichas el color distingue valores dentro del mismo grupo (T1-B). Es mas fino que lo establecido en §0.
- **Indicio, no prueba:** quipus del mismo sitio ordenan sus colores de forma parecida (T2), con efecto pequeno y sostenido sobre todo por Pachacamac.
- **Negativo:** la cuerda de color distinto no es la cabeza en general (T3). El sentido depende del sitio.
- **Que no afirma:** no se ha leido ningun color. No sabemos que categoria marca ninguno, ni si el color marca categoria o solo puesto en el grupo.

Paso siguiente que si seria una prueba: fijar ahora la regla de T2 y el contraste Incahuasi/Ica frente a Pachacamac de T3, y probarlos sobre quipus de Pachacamac no usados aqui o con un nulo que controle el puesto dentro del grupo.

## Posterior 2: ¿color o puesto dentro del grupo?

**Posterior.** Regla escrita en `lab/color_lexico_prereg.md` («Posterior 2») antes de correrla, despues de ver T1-T3. Una enmienda a T1-D (recentrar por grupo tras barajar) se hizo con datos sinteticos, antes de tocar el corpus. Los numeros de T1-T3 no cambian (semilla aparte, 20261131).

Puesto = ordinal de la cuerda dentro de su grupo. De las 387 fichas de T1, 311 tienen al menos 10 cuerdas en puestos con dos colores y dos valores; **caen 76**.

| Prueba (311 fichas) | Suma eta^2 real | Azar | p | p < 0,05 (esperadas 15,6) | Pasan BH |
|---|---|---|---|---|---|
| T1-C: barajar solo entre cuerdas del mismo puesto | 93,2 | 66,8 | 0,001 | 111 | 80 |
| T1-D: ademas se quita el nivel de cada grupo | 78,1 | 66,1 | 0,001 | 65 | **32** |

- T1-C conserva la forma por puesto pero no el nivel del grupo; por si sola no dice nada nuevo. T1-D controla las dos cosas a la vez y es la decisiva.
- **De las 81 fichas de T1-B, 67 son evaluables en T1-D y 26 la pasan** (39 con p < 0,05). Segun la lectura fijada de antemano (menos de la mitad): **el resultado se encoge, no desaparece.**
- Lectura: en la mayoria de las 81 fichas, lo que parecia «el color predice el valor dentro del grupo» no se distingue de «el color marca el puesto». En 32 fichas (26 de ellas ya en T1-B) el color informa del valor mas alla del grupo y del puesto.
- Las tres donde sobrevive con mas fuerza (pasan B y D; eta^2 centrado real frente a nulo): **QU0551** (Ullujaya, Ocucaje, Ica; 0,82 / 0,08), **QU0157** (Pachacamac; 0,69 / 0,34) y **QU0087** (sin procedencia; 0,67 / 0,32).
- Por procedencia, fichas que pasan T1-D: sin procedencia 8, Pachacamac 7, Incahuasi 3, y dos en Huacho, Ica, Nazca y Leymebamba.
- Control: el modelo tampoco pasa (T1-D 0,16 frente a 0,14, p = 0,29).
- El punto 3 pedido (eta^2 dentro de cada puesto) no se corrio: es T1-C con el estadistico estratificado y no quita el nivel del grupo. T1-D lo sustituye.

**Punto debil.** T1-D no es un barajado exacto: el centrado por grupo deja dependencias entre cuerdas, y en sinteticos calibro bien pero con potencia moderada (detecto 19 de 34 fichas con un efecto fuerte plantado), asi que 26 de 67 es probablemente un minimo. El «puesto» depende de como el catalogo delimita los grupos; un grupo mal cortado desplaza todos los puestos. Y sigue sin controlarse la interaccion grupo x puesto (grupos con formas distintas).
