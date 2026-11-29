# Justificación de cada decisión y evidencia de lo hecho

Este documento responde a una pregunta del mentor: por qué se eligió cada cosa y dónde está la prueba de lo que se hizo. Cada decisión tiene su razón, lo que pasaría si se cambiara y el archivo donde se puede comprobar. Al final hay una lista de lo que no pudimos justificar del todo.

## 1. La idea en una frase

Un patrón en un quipu solo cuenta como regularidad si aparece más veces en el quipu real que en el mismo quipu con las cuerdas en otro orden. Todo lo demás son decisiones sobre cómo hacer esa comparación de forma justa.

## 2. Por qué 999 barajados

Es la decisión por la que más se pregunta, así que va primero y con números.

**Qué significa.** Cada quipu se compara con 999 copias de sí mismo en las que solo cambia el orden. El valor p es la fracción de copias que igualan o superan al quipu real.

**Razón 1: el quipu real también cuenta.** El valor p se calcula como (k + 1) / (B + 1), donde k es el número de barajados que igualan o superan al real y B el número de barajados. El «+ 1» incluye al propio quipu real como un orden posible más. Así el p nunca es cero, que sería afirmar algo imposible de saber con un número finito de barajados (Phipson y Smyth 2010). Con B = 999 el divisor es 1.000 y los valores p son milésimas exactas: 0,001, 0,002, y así.

**Razón 2: la precisión alcanza para lo que afirmamos.** El error de un valor p estimado con B barajados es √(p(1 − p) / B).

| Valor p real | Error con 99 barajados | Error con 999 | Error con 9.999 |
|---|---|---|---|
| 0,05 | 0,022 | 0,007 | 0,002 |
| 0,01 | 0,010 | 0,003 | 0,001 |

Con 99 barajados, un p de 0,05 podría ser en realidad 0,03 o 0,07: no sirve para decidir. Con 999, el error es de siete milésimas. Pasar a 9.999 lo reduce a dos, pero cuesta diez veces más tiempo.

**Razón 3: lo comprobamos.** Repetimos el análisis del modelo de Huánuco con 9.999 barajados y con otra semilla.

| Corrida | Fichas que superan el azar (BH) | Azar en el modelo (repetidos, subtotales, color) | Seis primeros candidatos |
|---|---|---|---|
| 999 barajados, semilla 20261128 (la registrada) | 176 | 3,2 · 0,6 · 9,8 | QU0492, QU0333, QU0461, QU0308, QU0453, QU0076 |
| 9.999 barajados, misma semilla | 178 | 3,2 · 0,6 · 9,8 | los mismos, en el mismo orden |
| 9.999 barajados, semilla 7 | 174 | 3,2 · 0,6 · 9,8 | los mismos, en el mismo orden |

El resultado no depende de haber elegido 999 ni de la semilla. Comando: `python -I scripts/huanuco.py DB MODELO OUT.json --B 9999 --seed 7`.

**Razón 4: debe caber en un navegador.** El simulador hace el cálculo en el equipo de quien lo usa. Con 999 barajados, un quipu de 332 cuerdas se calcula en menos de un segundo.

**El límite de 999, dicho claro.** El p más pequeño posible es 0,001. Al corregir por comparaciones múltiples sobre 425 fichas, eso significa que el método solo puede declarar fichas cuando al menos 9 llegan a ese mínimo (0,001 ≤ k × 0,05 / 425 exige k ≥ 9). Para la firma de Huánuco no es un problema, porque pasan 176. Para el análisis de sumas, donde pasan pocas, el protocolo v3 subió a 9.999 barajados por ficha por esa misma razón. Y las fichas que empatan en 0,001 no se pueden ordenar entre sí por su p: por eso el ranking usa otros criterios.

## 3. Las demás decisiones

| Decisión | Qué elegimos | Por qué | Si se cambiara |
|---|---|---|---|
| Cómo medir el azar | Barajar el propio quipu | Cada quipu tiene sus números. Uno con muchos valores pequeños y repetidos produce coincidencias con facilidad. Compararlo consigo mismo es justo para cada objeto y no exige suponer cómo «debería» ser un quipu | Con un azar teórico (por ejemplo, números al azar) habría que inventar una distribución, y el resultado dependería de ella |
| Qué se baraja en la firma de Huánuco | Cuerdas completas: valor y color viajan juntos | Es el barajado que proponen las bases para el nivel 3. Conserva la relación entre color y valor de cada cuerda y rompe solo el orden | Barajar valor y color por separado rompería algo más que el orden y haría más fácil superar el azar |
| Qué se deja fijo | Los grupos, en su posición | Los grupos son un hecho físico del quipu (los espacios entre cuerdas). La pregunta es si el contenido está ordenado respecto de ellos | Si también se barajaran los grupos, no se podría decir si el patrón viene del contenido o de la forma |
| Dos tipos de barajado | Todo el quipu, y solo dentro de cada grupo | El primero es una vara baja: basta con que los grupos difieran entre sí. El segundo es más exigente. Mostrar los dos enseña cuánto depende la conclusión de esa elección | Con solo el primero se sobrestima; con solo el segundo no se puede evaluar nada que dependa de qué cuerdas van en qué grupo, como los subtotales |
| Dirección de la prueba | Una cola: solo cuenta tener más que el azar | La hipótesis es que el orden real produce más patrón, no menos | A dos colas los p serían aproximadamente el doble; los resultados principales (p = 0,001) no cambian |
| Umbral | 0,05 | Es la convención. No lo ajustamos | Con 0,01 pasarían menos fichas; los agregados (p = 0,001) no cambian |
| Comparaciones múltiples | Benjamini-Hochberg, q = 0,05 | Con 425 fichas, unas 21 darían p < 0,05 por pura casualidad. BH limita al 5 % la proporción esperada de falsos hallazgos entre los declarados (Benjamini y Hochberg 1995) | Sin corrección se declararían 207 fichas en vez de 176. Bonferroni sería tan estricto que casi no detectaría nada |
| Unidad | La ficha (`codigo_qu`, `codigo_kh`) | Un mismo quipu puede tener más de un registro. Unirlos crearía relaciones entre descripciones distintas del mismo objeto | Se inflarían las coincidencias |
| Cuerda sin valor | «Sin dato», nunca cero | Lo piden las bases: un campo vacío no es un cero. Un cero inventado crea sumas triviales (x = x + 0) | En el análisis de sumas, tratar los vacíos como cero hace aparecer un exceso que no está en el análisis principal. Está reportado como sensibilidad S1 |
| Qué cuerdas | Solo las colgantes de nivel 1 | Es lo que trae el reto, y el mentor confirmó que solo cuentan las cuerdas mostradas | No aplicable: no tenemos subsidiarias |
| Mínimo para evaluar una ficha | 5 valores conocidos (sumas); 10 valores y 2 grupos (firma de Huánuco) | Con menos cuerdas hay tan pocos órdenes posibles que el barajado no puede distinguir nada. Sin dos grupos no existe «dentro» ni «entre» grupos | Bajar el mínimo añade fichas que nunca podrían dar un resultado; subirlo descarta quipus pequeños. Se reporta cuántas quedan fuera: 162 de 587 |
| Los tres rasgos de la firma | Valores repetidos, subtotales múltiplos de 100, color ligado a los grupos | Se leyeron del modelo, no del corpus: parejas como 400 y 400; grupos que suman 800, 700 y 800; colores que cambian con el grupo | Otros rasgos del modelo, como sus dos mitades, no se pueden medir con valor, posición y color (ver `lab/dualidad.md`) |
| Subtotal «redondo» | Múltiplo de 100 | Es la escala de los subtotales del modelo | Con múltiplos de 10 casi cualquier grupo decimal contaría y el rasgo no distinguiría nada |
| Motivos | Ventanas de cuatro cuerdas del mismo grupo | Son los dos casos del modelo: 150, 150, 200, 200 y 120, 60, 120, 60 | Ventanas más largas no aparecen en el modelo |
| Color | El código tal cual, sin significado | Lo pidió el mentor: el patrón del color, no su significado. Las bases dicen lo mismo | Asignar significados sería una interpretación que los datos no sostienen |
| Sumas: coincidencia | Exacta | Una tolerancia hace que casi cualquier número «sume» a algo | Sensibilidad con tolerancia 1 declarada en el protocolo |
| Sumas: tamaño del bloque | De 2 a 12 cuerdas vecinas, con al menos dos sumandos distintos de cero | Un bloque de 1 es una repetición, no una suma. Los sumandos nulos crean sumas triviales | Sensibilidades con máximo 6 y 20 declaradas en el protocolo |
| Dos mitades (análisis de sumas) | 50/50 por familia de duplicados; la segunda se usó una sola vez | Explorar y comprobar con los mismos datos hace parecer real lo que es casual. Separar por familia evita que un duplicado esté en las dos mitades | Sin la mitad guardada no se podría decir que Incahuasi «se repite» |
| Semillas | Fijas y escritas | Para que cualquiera obtenga exactamente los mismos números | Con otra semilla los números cambian en el último decimal (ver la tabla de la sección 2) |
| Procedencia | Fuera de las pruebas; solo para resumir después | Si el método supiera de dónde viene cada quipu, no tendría mérito que señalara un sitio | Incahuasi dejaría de ser un control a ciegas |
| La regla, antes | Cada regla queda en git antes de correrla | Así nadie, tampoco nosotros, puede ajustar la regla al resultado | Sin eso, el resultado no se distingue de haber buscado hasta encontrar algo |

## 4. Evidencia: dónde está cada cosa

| Afirmación | Dónde se comprueba |
|---|---|
| Las sumas del modelo cuadran: 2.000 y 1.880 | `scripts/verificar_modelo.py`; `RESULTADOS.md` §0; `tests/test_relations.py` |
| El modelo supera su propio barajado: 9 / 3,2 · 3 / 0,6 · 18 / 9,8 | `scripts/huanuco.py`; `tool/simulador.html` lo recalcula a la vista |
| 176 de 425 fichas comparten la estructura | `scripts/huanuco.py`; regla en `PROTOCOL.md` v9 |
| Seis quipus tienen los tres rasgos | `scripts/huanuco.py`; `RESULTADOS.md` §0 |
| El corpus casi no es decimal: mediana 12,5 % | `scripts/huanuco.py`; `lab/cuotas.md` |
| Los motivos se concentran en pocos quipus | `scripts/motivos.py`; `scripts/lab_motivos_control.py`; `lab/auditoria_motivos.md` |
| Ningún quipu se alinea con el modelo cuerda a cuerda | `lab/lectura_prereg.md` y `lab/lectura.md`; `scripts/lab_lectura.py` |
| No aparecen las dos mitades | `lab/dualidad_prereg.md` y `lab/dualidad.md` |
| El color informa del valor en 32 fichas | `lab/color_lexico_prereg.md` y `lab/color_lexico.md` |
| Las sumas no superan el azar: 33,5 % frente a 30,6 % | `scripts/run_family.py`; `RESULTADOS.md` §1 |
| Incahuasi: 56 sumas frente a 7,5 | `scripts/summarize_confirm.py`; `RESULTADOS.md` §1 |
| En Incahuasi la primera cuerda es el total: 41 frente a 1,7 | `scripts/audit_p1.py`; `RESULTADOS.md` §1 y §5 |
| El método detecta sumas plantadas y no las inventa | `scripts/controls.py` |
| El resultado no depende de 999 ni de la semilla | Sección 2 de este documento |

**Qué no está en el repositorio y por qué.** El corpus, las salidas por ficha y los videos con quipus reales quedan en `data/` y `reports/private/`, fuera de git, porque el corpus es privado hasta el 30 de noviembre. Los scripts los regeneran.

## 5. Historial: qué se hizo y cuándo

Las horas son las de los commits de git, en hora de Colombia.

| Cuándo | Qué | Commit |
|---|---|---|
| Vie 27, 20:24–20:35 | Protocolo v1 a v4, motor de sumas, barajados, pruebas y controles | `17f427f` a `b176b16` |
| Vie 27, 23:46–23:49 | Marco etnohistórico y verificación de citas | `4d8fa20`, `c0f621c` |
| Sáb 28, 00:06–00:41 | Protocolo v5 a v7: color, estructura e hipótesis de Incahuasi | `36e10aa` a `7a34833` |
| Sáb 28, 00:56 | Confirmación ejecutada una sola vez | `9226a4b` |
| Sáb 28, 06:54 | Primera auditoría: corrige tres afirmaciones sobre Incahuasi | `e62c203` |
| Sáb 28, 18:52 | Tras la mentoría: firma del modelo de Huánuco, registrada antes de recorrer el corpus | `6ef2225` |
| Sáb 28, 19:07 | Motivos del modelo, registrados antes de buscarlos | `ceb8e69` |
| Sáb 28, 19:11–19:27 | Cinco líneas exploratorias hacia la lectura, cada una con su regla previa | `057e52f`, `57fbf8c` |
| Sáb 28, 19:32 | Segunda auditoría: rebaja la cifra de los motivos | `594a82c` |
| Sáb 28, 19:43–20:14 | Simulador y verificación de las sumas del modelo | `d88f666` a `1b0ebac` |

`git log` muestra el historial completo, y `DECISIONES.md` anota para cada decisión si se tomó antes o después de ver los datos.

## 6. Lo que no pudimos justificar del todo

- **El máximo de 12 cuerdas en una suma.** Se fijó antes de mirar los datos como una ventana moderada, con sensibilidades a 6 y 20. No hay una razón histórica para el 12.
- **Los mínimos de 5 y 10 valores.** Son umbrales razonables fijados de antemano, no optimizados. Otros valores cercanos serían igual de defendibles.
- **La firma de Huánuco es posterior a la mentoría.** La regla se escribió antes de recorrer el corpus con ella, pero después de haber visto el corpus en los análisis de sumas. No hubo mitad guardada para esta parte.
- **La hipótesis de Incahuasi.** Entre la primera corrida de confirmación y el commit de la hipótesis hay 16 segundos. No se puede demostrar con git que se registró antes. El efecto ya estaba en la primera mitad.
- **Los criterios parecidos a los del Khipu Field Guide.** Sus umbrales no tienen una fuente publicada que hayamos podido verificar. Por eso se llama «aproximación».
- **Las citas de la visita de 1549.** Vienen de la presentación de Alejo Rojas. No las hemos cotejado con la edición de Murra de 1967.
- **La reproducción del análisis de sumas.** De 19 corridas, 9 se repitieron desde cero con resultado idéntico. Las otras 10 quedaron pendientes por memoria del equipo.

## Referencias de método

- Benjamini, Y. y Hochberg, Y. (1995). «Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing». *Journal of the Royal Statistical Society, Series B* 57(1): 289–300.
- Phipson, B. y Smyth, G. K. (2010). «Permutation P-values Should Never Be Zero: Calculating Exact P-values When Permutations Are Randomly Drawn». *Statistical Applications in Genetics and Molecular Biology* 9(1): artículo 39.
