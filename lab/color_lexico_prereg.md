# COLOR-LEXICO: pre-registro

Escrito el sabado 28 nov 2026 **antes** de correr nada sobre el corpus. Hasta este punto solo se leyeron
`scripts/huanuco.py`, `scripts/motivos.py`, `RESULTADOS.md` §0, `src/quipu/data.py` y el modelo publico
`data/raw/huanuco-QU10001.csv`. El codigo se depura solo con el modelo y con datos sinteticos.
Post hoc respecto de PROTOCOL v1-v10 y exploratorio: se corre una vez sobre las 587 fichas.

## Pregunta

1. Dentro de una ficha, ¿el codigo de color de la cuerda predice su valor?
2. Entre fichas de quipus distintos de la misma procedencia, ¿el orden «que color lleva los valores grandes» se comparte (lexico de sitio)?
3. La cuerda de color distinto dentro de un grupo, ¿es la «cabeza» (el valor mayor)?

El codigo de color es una ficha opaca (`W`, `AB`, `W:KB` son tres codigos distintos). No se le asigna significado.

## Comun

- Unidad: la ficha (qu, kh). Nunca se concatenan fichas.
- Elegibilidad de la casa: n_known >= 10 y >= 2 grupos resueltos.
- «Cuerda util»: valor finito (NaN no es cero) y color != ''.
- Rango: rango medio (empates promediados) del valor entre las cuerdas utiles de la ficha. Todo se calcula sobre rangos, asi que la escala (log o no) no importa.
- B = 999, p = (k+1)/(B+1), semilla 20261130, BH q < 0,05.
- Control: cada regla se aplica al modelo QU10001 (26 cuerdas, 7 grupos del reto) y se dice lo que da.

## T1. Color predice valor dentro de la ficha

- Estadistico: eta^2 = SSB/SST de los rangos por codigo de color, con todas las cuerdas utiles y todos los codigos.
- Elegibilidad T1: regla de la casa, >= 10 cuerdas utiles, >= 2 codigos con >= 2 cuerdas utiles cada uno, y valores no todos iguales.
- **Nulo A** (laxo): se barajan los valores entre todas las cuerdas utiles; los colores quedan fijos.
- **Nulo B** (estricto): se barajan los valores solo dentro de cada grupo resuelto; las cuerdas sin grupo no se mueven. Elegibilidad B adicional: >= 10 cuerdas utiles en grupos que tengan >= 2 codigos de color y >= 2 valores distintos (si no, el barajado no puede cambiar nada).
- Salidas: fichas con q < 0,05 bajo A y bajo B (BH por separado); agregado = suma de eta^2 de las fichas, real frente a nulo, con p; conteo de p < 0,05 frente a lo esperado.
- **Positivo T1-A**: p agregado < 0,05 y mas fichas BH que el 5 % esperado. Se espera que pase: es casi lo ya establecido (color ligado a grupos, grupos de valores distintos). No es un hallazgo nuevo por si solo.
- **Positivo T1-B** (el que importa): p agregado < 0,05 **y** al menos 5 fichas con q < 0,05. Significa que el color informa del valor mas alla de «los grupos difieren».

## T2. Lexico compartido entre quipus

- Puntuacion de un codigo en una ficha: media del rango normalizado (rango/n, en (0,1]) de sus cuerdas utiles. Solo codigos con >= 2 cuerdas utiles en la ficha. Fichas con elegibilidad de la casa.
- Par valido: dos fichas de **quipus distintos** (codigo_qu distinto) con >= 3 codigos puntuados en comun. r del par = correlacion de Pearson de las puntuaciones sobre los codigos comunes (0 si alguna varianza es 0).
- Sitio: cadena `procedencia` exacta. Los quipus sin procedencia (vacia o nula) no entran en T2.
- Estadisticos: R_mismo = media de r en pares del mismo sitio; R_dist = media en pares de sitios distintos; D = R_mismo - R_dist.
- **Nulo L** (etiquetas): dentro de cada ficha se permutan las puntuaciones entre sus codigos puntuados. Conserva la estructura de cada ficha y rompe solo la alineacion entre fichas.
- **Nulo V** (valores): se barajan los valores entre las cuerdas utiles de cada ficha y se recalculan las puntuaciones.
- **Nulo S** (sitios): se permutan las procedencias entre quipus (las fichas de un quipu van juntas); se recalcula D.
- **Positivo «lexico»**: R_mismo > nulo con p < 0,05 bajo L **y** bajo V.
- **Positivo «de sitio»**: lo anterior **y** D > 0 con p < 0,05 bajo S. Si R_dist tambien supera L y V y D no supera S, la lectura es «convencion general (o artefacto comun), no de sitio».
- Por sitio: sitios con >= 3 quipus y >= 10 pares validos; p bajo L (y V como informe); BH entre sitios sobre el p de L. Un sitio cuenta si q < 0,05 y ademas p_V < 0,05.
- Control con el modelo: r medio entre el modelo y las fichas del corpus con >= 3 codigos comunes, con nulo V aplicado al modelo. Descriptivo.

## T3. La cuerda de color distinto como cabeza

- Unidad: grupo resuelto de una ficha elegible, con >= 3 cuerdas utiles, en el que exactamente una cuerda tiene un codigo distinto y todas las demas (>= 2) comparten un mismo codigo. Esa cuerda es la «distinta».
- Acierto: la distinta tiene el valor estrictamente mayor del grupo.
- Nulo: barajado de valores dentro del grupo. Es exacto: P = 1/m si el grupo (m cuerdas) tiene maximo unico, 0 si no; el total nulo se simula como suma de Bernoullis independientes, B = 999.
- Primario: aciertos totales frente al nulo, una cola (mayor). Secundario declarado: lo mismo con el minimo estricto. Por sitio: descriptivo.
- **Positivo T3**: p < 0,05 en el primario. Si el minimo tambien supera el azar, la lectura cambia a «la distinta es un valor extremo», no «la cabeza».

## Que no se hara

- No se cambia ninguna regla tras ver el corpus. Cualquier analisis anadido despues se rotula **posterior**.
- No se interpretan colores («blanco = X»). Un positivo dice que existe una convencion, no cual es su significado.
- El informe solo lleva agregados, p-valores y codigos de quipu.

## Posterior 2 (regla escrita antes de correrla)

Escrita tras ver T1-T3 y a peticion del coordinador. Es **posterior**: no cuenta como confirmacion. Objetivo: separar color de puesto dentro del grupo.

- Puesto: ordinal de la cuerda dentro de su grupo resuelto, contando todas las cuerdas del grupo en el orden de la ficha (utiles o no). Las cuerdas sin grupo no tienen puesto.
- **T1-C (nulo por puesto).** Mismo estadistico que T1 (eta^2 de los rangos por color, todas las cuerdas utiles). Nulo: se barajan los valores solo entre cuerdas utiles con el mismo puesto (puesto 1 con puesto 1 de otros grupos, etc.). Las cuerdas sin grupo no se mueven. **No** se restringe a grupos del mismo tamano: dejaria demasiados estratos de una sola cuerda. Limite declarado: este nulo conserva la forma por puesto pero rompe el nivel de cada grupo, asi que un positivo puede deberse a «el color va con el grupo y los grupos difieren» (lo ya sabido).
- **T1-D (doble control, el decisivo).** Solo cuerdas utiles con grupo. Se centra el rango de cada cuerda restando la media de su grupo (quita el nivel del grupo). Estadistico: eta^2 de los rangos centrados por color. Nulo: se barajan los rangos centrados entre cuerdas del mismo puesto. Un positivo significa que el color informa del valor mas alla del grupo **y** del puesto. Limite: el centrado hace que el barajado sea solo aproximadamente exacto.
- Elegibilidad C y D: elegible en T1 y >= 10 cuerdas utiles en puestos que tengan >= 2 cuerdas utiles, >= 2 codigos de color y >= 2 valores distintos. Se informa cuantas fichas caen.
- Salidas para C y D: suma de eta^2 real frente a nulo, p agregado, fichas con p < 0,05 frente a esperadas, fichas con q < 0,05 (BH). Ademas: cuantas de las 81 fichas de T1-B son evaluables en D y cuantas pasan D.
- Lectura fijada: «sobrevive» si D tiene p agregado < 0,05 y pasan D al menos la mitad de las 81 evaluables; «se encoge» si p agregado < 0,05 pero pasan menos de la mitad; «desaparece» si p agregado >= 0,05.
- Tres fichas: las que pasan B y D, ordenadas por exceso de eta^2 (real menos nulo) en D.
- El punto 3 pedido (eta^2 dentro de cada puesto) es T1-C con el estadistico estratificado y tampoco quita el nivel de grupo; no se corre. T1-D lo sustituye.
- Semilla propia (20261131) y corrida despues de todo lo anterior, para no alterar los numeros ya informados.

**Enmienda a T1-D, antes de correrla sobre el corpus.** En datos sinteticos sin efecto de color, T1-D tal como estaba escrita daba p agregado = 1,0: los rangos centrados suman cero dentro de cada grupo en los datos reales pero no tras barajar, y como el color va con el grupo el eta^2 real quedaba sistematicamente por debajo del nulo. Correccion: tras cada barajado se **vuelve a centrar por grupo** antes de calcular eta^2 (en los datos reales no cambia nada). El resto de la regla queda igual. El corpus no se habia corrido con T1-C ni T1-D cuando se escribio esto.
