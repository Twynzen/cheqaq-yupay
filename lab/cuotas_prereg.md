# CUOTAS — pre-registro

Escrito el sábado 28 nov 2026, **antes** de abrir el corpus con esta regla. El código (`scripts/lab_cuotas.py`) se desarrolló solo con el modelo público de Huánuco y con un corpus sintético (`--sint`). Es exploratorio y post hoc respecto de PROTOCOL v1–v10; se corre una vez sobre las 587 fichas. Todo lo que se añada después de ver resultados irá marcado como «posterior».

## Pregunta

En el modelo de Huánuco los valores son cuotas: proporciones simples de una población decimal (3 por 100 de 4.000 = 120; parejas 120/60). ¿Los valores de los quipus arqueológicos se comportan igual? Tres rasgos medibles: un cuanto común, razones simples entre vecinas y una base con tasas enteras.

## Datos y elegibilidad

- Unidad: la ficha (QU, KH). Nunca se concatenan fichas. NaN es desconocido, no cero. Se usan valores enteros positivos; los no enteros se descartan y se cuentan.
- Regla de la casa: ≥ 10 valores conocidos y ≥ 2 grupos resueltos.
- T1 y T3: además ≥ 8 valores **distintos**. T2: además ≥ 5 pares vecinos del mismo grupo, conocidos y desiguales. T4: además ≥ 8 valores distintos ≥ 10.
- Se trabaja con valores **distintos** en T1, T3 y T4, para que una repetición (ya medida por REP en v9) no cuente como cuota.

## Por qué hace falta un nulo nuevo

Barajar cuerdas no cambia el conjunto de valores, así que no dice nada sobre si los números son redondos o proporcionales. Comprobado en el modelo antes de mirar el corpus: sus razones simples entre vecinas **no** superan el barajado (6 frente a 6,9; p ≈ 0,8), porque cualquier emparejamiento de sus valores da razones simples. El barajado solo responde a «¿el orden junta razones simples?».

**Nulo principal, NV (vecindad en el corpus).** Cada valor distinto v de la ficha se sustituye por un valor sorteado entre los valores distintos por ficha de los **demás quipus** que caen en [v/1,25 ; 1,25·v], ponderados por el número de fichas que los usan. Si la ventana tiene menos de 5 entradas se amplía a [v/2 ; 2v]; si aún no llega, o solo contiene un valor, v queda fijo (se cuenta cuántos). Las colisiones se vuelven a sortear (6 rondas) para que el nulo conserve el número de valores distintos. Las repeticiones de la ficha se conservan (misma sustitución para todas las cuerdas con ese valor). 999 réplicas, p = (k+1)/(B+1).
- Qué conserva: la magnitud de cada valor (±25 %), las repeticiones, los grupos, y la preferencia general del corpus por ciertos números.
- Qué pregunta: ¿esta ficha tiene números más conmensurables que una ficha hecha con números corrientes del corpus de la misma magnitud? Es relativo al corpus: si todo el corpus fuera redondo, no lo vería. Por eso se da también NJ.
- Los valores 1, 2 y 3 quedan fijos por construcción: los números pequeños no aportan señal.

**Nulo secundario, NJ (sin preferencia).** Cada valor distinto se sustituye por un entero uniforme en [0,8·v ; 1,25·v]. No usa el corpus. Pregunta contra «conteos lisos».

**Nulo de referencia, N1 (barajado de la casa).** Solo para T2, y solo como descriptor del orden.

**Sensibilidad por sitio (solo T1).** NV con el sorteo restringido a otros quipus de la misma procedencia, en procedencias con ≥ 10 quipus (ventana insuficiente → corpus entero).

## Estadísticos

- **T1, cuanto común.** U = máx_q f(q)·ln q, con f(q) = fracción de valores distintos divisibles por q y q en una rejilla fija (2…60, 64, 70, 75, 80, 90, 100, 120, 125, 150, 200, 250, 300, 400, 500, 1000). ln q es la sorpresa de un acierto si los enteros fueran arbitrarios. La búsqueda de q se repite en cada réplica nula. Nulo: NV (principal), NJ (secundario).
- **T2, razones simples.** Pares de cuerdas vecinas del mismo grupo, ambas conocidas y desiguales. RS = número de pares cuya razón mayor:menor está en {2:1, 3:1, 3:2, 4:1, 4:3, 5:1, 5:2, 5:3, 5:4}. Nulo principal: NV. N1 se informa aparte. «2:1 es especial» = bajo NV, 2:1 tiene p ≤ 0,01, su factor real/azar es el mayor de las nueve razones y la cuota de 2:1 dentro de RS supera a la nula (p ≤ 0,05). La cuota de 2:1 bajo N1 no se usa: en sintético puro da falsos positivos.
- **T2-motivos.** Instancias únicas (ficha, tipo, par de valores) de AABB, ABAB y CAB con la regla de `scripts/motivos.py`. Se cuenta cuántas tienen sus dos valores en razón simple y cuántas en 2:1. Nulo: probabilidad exacta de razón simple para un par desigual sorteado en las vecindades NV de sus dos valores; el agregado se simula como suma de Bernoulli. Solo agregado.
- **T3, base y tasas.** Bases candidatas N ≥ 100: internas (valor máximo, total de la ficha, total de cada grupo completo con ≥ 2 cuerdas) y decimales (100, 500, 1000, 2000, …, 10000 que sean ≥ valor máximo). W = máx_N de la fracción de valores distintos v < N con 100·v/N entero entre 1 y 50. La búsqueda completa (bases recalculadas) se repite en cada réplica NV. Se informan W, W_int (solo internas) y W_dec (solo decimales). Aviso previo: con base decimal, T3 es casi lo mismo que «múltiplos de 10»; lo que añade es W_int.
- **T4, último dígito.** Entre los valores distintos ≥ 10: número de múltiplos de 10, prueba binomial exacta unilateral contra p0 = 0,12 (lo que da una ley 1/v; 0,10 sería uniforme). Descriptores por procedencia (≥ 5 fichas): fracción de múltiplos de 10 y de 5, fracción de primer dígito 1 (Benford: 0,30), mediana de z de T1.

## Corrección y qué cuenta como positivo

- BH q < 0,05 por prueba (familias T1, T2, T3, T4 separadas).
- **Corpus, positivo:** el agregado (suma del estadístico sobre fichas) supera NV con p ≤ 0,01 **y** las fichas con p < 0,05 superan el doble de las esperadas. Si el agregado no pasa pero hay fichas BH, se dice «no general; concentrado en N fichas».
- **Ficha compatible con cuotas:** pasa BH en T1 **y** en T4 (cuanto relativo al corpus y redondez absoluta).
- **Ranking de los más fuertes:** número de pruebas con BH entre T1, T2 (NV), T3, T4; desempate por z de T1; un quipu cuenta una vez (su mejor ficha).
- **Negativo:** agregado con p > 0,05 y fichas BH ≤ 1 % de las evaluables.

## Control con el modelo (hecho antes del corpus, con el pool sintético; se repite con el pool real)

El modelo pasa T1 (U = 2,33, cuanto 20; NJ p = 0,001), T3 (W = 0,89 con base decimal, 0,67 con base interna), T4 (8 de 9 valores distintos ≥ 10 son múltiplos de 10; p < 10⁻⁶), T2 bajo NV (6 pares simples, 3 en 2:1) y **no** pasa T2 bajo N1 (p ≈ 0,8). Sus motivos: 3 de 4 instancias en razón simple.

## Validación en sintético (300 fichas, sin tocar el corpus)

- Solo conteos lognormales con grupos y repeticiones (2 semillas): fichas con p < 0,05 entre 0 % y 3 % en T1, T2-NV, T3 y T4 (regla conservadora), 0 fichas BH. Agregados T1 p ≈ 0,99, T3 p ≈ 0,6–0,8, T2-NV p = 0,03 y 0,32, motivos p = 0,32 y 0,05. Por eso el umbral agregado es 0,01 y no 0,05: T2-NV y motivos son ligeramente liberales.
- Con 30 fichas de cuota mezcladas: BH detecta 26/26 (T1), 24/30 (T2), 25/26 (T3), 26/26 (T4).
- Versión descartada antes del corpus: un nulo por clases gruesas de magnitud (dígitos × primer dígito) daba falsos positivos en T2 y era conservador en T1; se cambió por NV.

## Debilidades conocidas de antemano

1. Un cero en las unidades es ausencia de nudos largos: una cuerda rota o con unidades perdidas se lee como número redondo. La redondez puede ser conservación, no administración.
2. NV depende de la composición del corpus (procedencias, museos, quién midió). Un sitio con una convención propia pasa NV sin ser «cuotas».
3. Cuanto, base decimal y último dígito miden casi lo mismo. No son tres evidencias independientes.
4. Cuotas y conteos redondeados son indistinguibles con números solos: sin texto al lado, un cuanto común no dice de qué es la cuota.
