# PROTOCOL — v1 (pre-registro, congelado antes de ver la partición de confirmación)

Fecha de congelación: 2026-11-27, viernes por la noche (hora de Colombia). Cualquier cambio posterior se registra como v2 en `DECISIONS.md`, con su motivo; v1 no se borra.

## Pregunta (nivel 3: regularidad frente a coincidencia)
Las relaciones de «cuerda suma» que se observan en los khipus del corpus, ¿superan lo que produce **la misma búsqueda** sobre khipus nulos que conservan exactamente los valores, los vacíos y la estructura?

- **H0:** dado el multiconjunto de valores de cada ficha (y de cada grupo, en N2), el orden observado no produce más cuerdas suma que un orden intercambiable.
- **H1:** el orden observado produce más cuerdas suma que el nulo.

## Unidad
La unidad es la ficha `(codigo_qu, codigo_kh)`. Nunca se concatenan fichas KH. Solo entran cuerdas colgantes de nivel 1, ordenadas por `posicion` y `cuerda_uid`. Una ficha es evaluable si tiene al menos 5 valores completos.

## Datos ausentes
`valor` vacío se trata como desconocido, no como cero. Una ventana que contenga un desconocido no es evaluable.

**Sensibilidad S1**, declarada aparte: `sin_nudos_registrados` se trata como 0. Nunca es el resultado principal.

## Familia de relaciones F1 (búsqueda completa, la misma en reales y en nulos)
La cuerda i es una cuerda suma si `v[i]` es igual a la suma de un bloque contiguo de L cuerdas inmediatamente antes o inmediatamente después de ella, con 2 ≤ L ≤ 12. La tolerancia es 0 (coincidencia exacta).

Sensibilidades declaradas: L máximo ∈ {6, 20} y tolerancia ∈ {1}.

## Estadístico
- `S` = número de cuerdas suma de la ficha.
- `p` por ficha = (k+1)/(B+1), donde k es el número de réplicas nulas con S ≥ S_obs y B = 999.
- La corrección por comparaciones múltiples se hace con Benjamini–Hochberg, q = 0,05, sobre las fichas evaluables de cada partición.
- Agregados: fracción de fichas con al menos una cuerda suma (observada frente a nula); exceso total = ΣS_obs − ΣE[S_nulo], con IC 95 % por bootstrap sobre fichas; número de fichas significativas tras BH.

## Modelos nulos
- **N1**: permutación de valores conocidos dentro de la ficha. Conserva el multiconjunto de valores y las posiciones de los vacíos.
- **N2**: permutación dentro de cada grupo resuelto (conserva la magnitud de cada grupo); las cuerdas sin grupo se permutan entre sí. Es el nulo más exigente para las sumas dentro de un grupo.

## Partición
Se divide por `grupo_particion` (582 familias, una QU cada una). La partición es aleatoria 50/50 con semilla 20261127, en `scripts/split.py`.

- **Descubrimiento:** se usa para el piloto, el benchmark y para ajustar únicamente los aspectos de ingeniería.
- **Confirmación:** se ejecuta **una sola vez** con este protocolo.

## Hipótesis auxiliar A1 (color, H4/H9)
Entre las relaciones observadas, la fracción cuyo bloque sumado es homogéneo en color, o cuya cuerda suma tiene un color distinto de sus vecinas, ¿es mayor que la de las relaciones que encuentra la misma búsqueda en réplicas N1, con los colores fijos? El p se calcula por permutación, como (k+1)/(B+1).

## Controles
- **Positivo sintético:** se plantan cuerdas suma en réplicas N1 y se mide la potencia de detección.
- **Negativo:** réplicas N1 analizadas como si fueran reales; la tasa de rechazo debe quedar cerca de 5 %.
- **Documental:** QU10001, modelo de Huánuco, verificado (2.000 / 1.880). Es una reconstrucción moderna y no cuenta como evidencia arqueológica.

## Reglas de parada e interpretación
Si el exceso no es significativo en confirmación, se reporta como resultado negativo. La significancia estadística no se interpreta como significado histórico: solo indica que el orden aritmético no es atribuible al azar intercambiable.

## v2 — Familias F2, registradas antes de ejecutarlas (viernes ~20:45)
El motivo es que el piloto F1 en descubrimiento no mostró exceso. Como las sumas clásicas de los Ascher son sobre todo relaciones entre grupos, se añaden dos familias. F1 se mantiene sin cambios.

- **F2a**: una cuerda i, fuera del grupo G, cumple v[i] = suma(G), con |G| ≥ 2 y G completamente conocido. El estadístico es el número de esas cuerdas.
- **F2b**: un grupo A de tamaño m ≥ 2 cumple A_j = B_j + C_j para todo j, siendo B y C otros dos grupos distintos de tamaño m. El estadístico es el número de esos grupos A.
- Los grupos son los `grupo_uid` resueltos; los no resueltos se ignoran.
- Nulos N1 y N2, B = 999, p = (k+1)/(B+1), corrección BH q = 0,05, igual que en v1.
- Ambas familias se evalúan en confirmación una sola vez, junto con F1. El resultado principal es el conjunto {F1, F2a, F2b} × N1, con Bonferroni ×3 sobre los tests agregados.

## v3 — Relaciones no triviales (viernes ~21:10, antes de confirmación)
El motivo es que, bajo S1 (vacío = 0), aparecen relaciones triviales como x = x + 0 o 0 = 0 + 0. Esas relaciones se agrupan donde se agrupan los vacíos y podrían inflar el exceso. Desde v3 se exige:

- **F1:** el bloque sumado tiene al menos 2 sumandos mayores que 0.
- **F2a:** el grupo tiene al menos 2 valores mayores que 0.
- **F2b:** A, B y C tienen suma mayor que 0.

En el análisis principal (sin ceros, todos los valores ≥ 1) estas condiciones no cambian nada. Solo afectan a S1. B por ficha = 9.999, para que BH pueda detectar algo, ya que con B = 199 el p mínimo es 0,005.

## v4 — Familia KFG: réplica del Khipu Field Guide (viernes ~21:40, antes de confirmación)
Es la definición operativa publicada para las sumas colgante-colgante, verificada en khipufieldguide.com por la revisión T1:

- las cuerdas de valor 0 se eliminan, porque las ventanas las saltan;
- al menos 3 sumandos contiguos;
- valor suma ≥ 11;
- ventana de hasta 250 cuerdas;
- coincidencia exacta.

La familia KFG se ejecuta siempre con S1 (vacío = 0), que es la convención del KFG; no se presenta como análisis bajo nuestra política S0. Su nulo N1 permuta los valores no nulos conocidos dentro de la secuencia comprimida.

El objetivo es comparar la cifra publicada (70,9 % de khipus con alguna relación según KFG; 74 % según Medrano y Khosla) con la cifra que produce la misma búsqueda en khipus nulos. Se evalúa en confirmación una sola vez, como test principal número 4 (Bonferroni ×4).

## v5 — Color, experimentos naturales y robustez por sitio (sábado 28 nov, ~00:10, antes de ejecutar A1, A2 y F3 y antes de la confirmación)
El motivo son las observaciones metodológicas del revisor (John Fallas):
- comparar distribuciones condicionales;
- comprobar si un color delimita grupos más de lo que daría el azar;
- respetar las dependencias jerárquicas en las permutaciones;
- usar experimentos naturales, como khipus hallados juntos;
- validar por sitio sin fugas de información;
- llevar un cuaderno de decisiones.

**Nota de fuente sobre v4.** Una segunda verificación (28 nov) **no encontró** los umbrales «suma ≥ 11, al menos 3 sumandos, ventana ≤ 250» en la página del KFG ni en Contreras 2610.38580, y K-CAT usa otros. Desde ahora la familia KFG se llama **«aproximación KFG»**. Su definición operativa no cambia; solo cambia cómo se presenta.

### A1 (definida en v1; aquí se fija la operación)
- **Base:** relaciones F1 bajo S0, con lmax = 12, evaluadas en descubrimiento y después una sola vez en confirmación. Cada relación es un evento (i, lado, L).
- **Cuándo se evalúa una relación:** solo si conocemos el color de la cuerda suma y de todas las cuerdas del bloque.
- **Cuándo está «acoplada al color»:** (a) si todas las cuerdas del bloque tienen el mismo color, o (b) si el color de la cuerda suma no aparece en ninguna cuerda del bloque.
- **Estadístico:** la fracción agrupada C/R, donde C son las relaciones acopladas y R las evaluables.
- **Nulo:** N1 sobre los valores, con los colores fijos. El acoplamiento depende solo de las posiciones, así que la comparación mide si **las sumas reales caen donde el color «marca»** más que las sumas que aparecen por azar.
- **Cálculo:** B = 999, con p = (k+1)/(B+1) y k = número de réplicas con fracción ≥ la observada.

### A2: ¿el cambio de color marca el límite de grupo?
- **Base:** pares adyacentes (i, i+1) en los que conocemos los colores de las dos cuerdas y los dos grupos están resueltos. Se usan fichas con al menos 2 grupos.
- **Estadístico:** D = P(cambio de color | límite de grupo) − P(cambio de color | dentro de un grupo), agrupado sobre las fichas.
- **Nulo:** en cada ficha se aplica un desplazamiento circular aleatorio de la secuencia de etiquetas de grupo. Así se conservan el tamaño de los grupos y la autocorrelación del color, y se rompe solo la alineación entre los dos.
- **Cálculo:** B = 999.
- **Para qué sirve:** se espera un resultado positivo, porque la literatura describe el color como marcador de grupo. Por eso A2 funciona sobre todo como **control positivo de la maquinaria de color**. Se evalúa en descubrimiento y en confirmación.

### F3: relaciones entre khipus del mismo sitio (experimento natural; el precedente es Urton y Brezine 2005, Puruchuco)
- **Objetos:** fichas con al menos 5 valores conocidos, en sitios (campo `procedencia`, cadena exacta) con al menos 5 fichas. Cada ficha cuenta como un objeto.
- **Estadístico por par:** para cada par ordenado (X, Y) de fichas distintas, M(X, Y) es el número de cuerdas de X (con valor conocido ≥ 11) cuyo valor coincide con el total de un grupo resuelto y completo de Y. Ese grupo debe tener al menos 2 cuerdas, al menos 2 valores no nulos y un total ≥ 11.
- **Nulo:** N1 sobre Y. Conserva la distribución de magnitudes de Y y rompe sus totales de grupo.
- **Test principal:** S_same, la media de M sobre los pares del mismo sitio, comparada con su réplica. B = 999 y p = (k+1)/(B+1).
- **Control negativo:** S_cross, sobre pares de sitios distintos. Para cada Y se toman 20 fichas X al azar de otros sitios, con la semilla 20261128. Debe salir no significativo.
- **Cómo se lee:** si S_same supera al nulo y S_cross no, hay evidencia de **archivo**, es decir, khipus del mismo sitio aritméticamente ligados. Si los dos superan al nulo, se trata como confusión estructural y se reporta así.
- **Desglose:** se reporta por sitio, y Puruchuco es el positivo esperado.
- **Partición:** F3 no usa la partición de descubrimiento y confirmación, porque su unidad es el par. Se ejecuta **una sola vez** con esta definición congelada y se presenta como test secundario. No contamina la confirmación de F1, F2 ni KFG, porque es otro estadístico.

### Robustez por sitio
Para cada familia principal en confirmación se reporta lo siguiente:
- el exceso agregado **dejando fuera un sitio cada vez** (*leave-one-site-out*), dando el rango;
- el exceso por sitio, con IC bootstrap;
- las fichas sin procedencia, que forman un estrato propio.

La partición sigue siendo por objeto completo, así que ninguna cuerda de un objeto queda en las dos mitades.

### Cuaderno de decisiones
`DECISIONES.md` registra cada decisión analítica con su fecha, su motivo y si se tomó antes o después de ver los datos.

## v6 — Qué variables llevan información: posición, color y formato (sábado 28, ~00:50, antes de ejecutarlas)
El motivo es el resultado de A2: el color marca los grupos muy por encima del azar. A partir de ahí se registran cinco pruebas sobre qué más lleva información. Todas usan S0, se evalúan primero en descubrimiento y después **una sola vez** en confirmación, junto con las v1 a v5. Los estadísticos se agrupan sobre fichas, con p = (k+1)/(B+1).

### P1: la cuerda suma, ¿ocupa el borde de su grupo?
- **Base:** grupos resueltos, completos y con m ≥ 3 cuerdas, que contienen una cuerda igual a la suma de las demás (las demás con al menos 2 valores no nulos).
- **Estadístico:** el número de esos grupos en los que la cuerda suma es la **primera** o la **última**.
- **Nulo:** exacto. Si el orden dentro del grupo fuera intercambiable, la cuerda suma caería en el borde con probabilidad 2/m. Se simula la suma de Bernoulli(2/m) con B = 9.999.
- **Desglose:** primera y última se reportan por separado.

### C1: gramática de color (orden de colores repetido entre grupos)
- **Base:** pares de grupos **consecutivos** del mismo tamaño m ≥ 2, con todos los colores conocidos y al menos 2 colores distintos en el primero.
- **Estadístico:** el número de pares con secuencia de color idéntica.
- **Nulo:** permutación de los colores dentro de cada grupo, que conserva su composición. B = 999.

### C2: ¿el color predice la magnitud?
- **Estadístico:** η² agrupado = ΣSSB/ΣSST de log(1+valor) por color. Se usan las cuerdas con valor y color conocidos, en fichas con al menos 2 colores.
- **Nulo (a):** desplazamiento circular de la secuencia de color sobre la ficha.
- **Nulo (b):** permutación de los colores dentro de cada grupo resuelto. Es más estricto, porque mide si el color informa del valor **dentro** del grupo.
- **Cálculo:** B = 999.

### T1: formato de tabla (grupos paralelos)
- **Base:** pares de grupos consecutivos del mismo tamaño m ≥ 3, completos y con valores no constantes.
- **Estadístico:** la media de la correlación de Pearson entre log(1+A_j) y log(1+B_j).
- **Nulo:** N2, que permuta dentro de cada grupo. B = 999.

### R1: números redondos (firma decimal del tipo Huánuco)
- **Base:** valores conocidos ≥ 20.
- **Estadístico:** la fracción de múltiplos de 10.
- **Referencia:** 10 %, que corresponde a un último dígito uniforme.
- **Cálculo:** IC bootstrap por fichas. Además se reporta la distribución del último dígito.
- **Uso:** es un descriptor sin nulo de permutación. Sirve para ordenar las candidatas del nivel 2, no como test principal.
- **Cautela:** una decena sin nudo de unidades produce un 0 final, así que un registro incompleto podría inflar la fracción.

### Candidatas del nivel 2
El ranking combina tres criterios:
1. Fichas con sumas significativas tras BH (F1 y F2a, tanto en descubrimiento como en confirmación).
2. Fracción de números redondos.
3. Correlación T1 de la ficha.

Se reporta además su procedencia. El ranking es descriptivo.

## v7 — Hipótesis de sitio: Incahuasi (sábado 28, ~01:15; registrada antes de leer ningún resultado de confirmación)
- **Qué se vio en descubrimiento.** De las 7 fichas F1 significativas tras BH, 5 tienen procedencia «Incahuasi». De los 33 grupos con la cuerda suma en primera posición (P1), 28 son también de Incahuasi. El método no usa la procedencia.
- **H-sitio (confirmatoria).** En la partición de confirmación, con F1 × N1 × S0, la proporción de fichas con p < 0,05 es mayor en Incahuasi que en el resto. Se mide con el test exacto de Fisher a una cola. Se reportan además el p combinado de Fisher del estrato Incahuasi y el exceso por estrato.
- **H-P1-sitio.** P1 (cuerda suma en la primera posición) se reporta en confirmación para Incahuasi y para el resto por separado. La predicción es que el efecto «la suma va primero» se replica en las fichas de Incahuasi de confirmación.
- **Cómo se lee.** Si se confirma, las relaciones de suma reales se concentran en un archivo administrativo concreto (los depósitos de Incahuasi) y no son un rasgo general del corpus. Sirve además como **control positivo ciego**: el método localiza por sí solo un contexto contable que la arqueología ya reconoce.

## v8 — Fe de erratas y análisis post hoc tras la auditoría (sábado 28; **después** de leer la confirmación)
- **Margen temporal de v7.** El commit de v7 (00:40:10) es 16 s posterior al archivo de resultados F1 de confirmación (00:39:54). El desglose por sitio se calculó después (script subido a las 00:41:07). La frase «registrada antes de leer ningún resultado de confirmación» no es demostrable con el historial y se retira como garantía.
- **P1.** El nulo 1/m (v6) supone que la posición del total es uniforme. No lo es: el total es el valor mayor y el valor mayor tiende a ir primero. Nulo post hoc: dentro de cada ficha, barajar los primeros valores entre los grupos completos con m ≥ 3, y contar los grupos donde la primera cuerda es la suma de las demás (al menos 2 sumandos no nulos). B = 1.999, semilla 20261129, `scripts/audit_p1.py`.
- **Nada de esto es confirmatorio.** Se reporta como exploratorio en `RESULTADOS.md` §1 (H3) y §5.

## v9 — Firma del modelo de Huánuco (sábado 28, tras la mentoría; post hoc respecto de v1–v8)
- **Por qué.** El mentor indicó que el centro del reto es el modelo etnohistórico de Huánuco (QU10001, Alejo Rojas) y que del color interesa el patrón, no el significado. Esta sección fija la regla de parecido **antes de recorrer el corpus con ella**. Es posterior a todos los análisis de sumas y color, que ya habían usado las dos mitades; por eso se corre una sola vez sobre todas las fichas y se declara post hoc.
- **Qué define al modelo (leído de la ficha y del protocolo de Rojas, no del corpus).** Es una cuenta de planificación: valores decimales, servicios en parejas de igual valor, subtotales redondos por grupo que **no** se anotan en una cuerda de total, y colores en series que cambian cuando cambia el grupo.
- **Componentes (solo cuerdas de nivel 1; valor, posición y color).**
  1. **REP, valores repetidos.** Número de pares de cuerdas vecinas del mismo grupo con el mismo valor conocido y mayor que cero.
  2. **SUB, subtotales redondos.** Número de grupos con al menos dos cuerdas, todas con valor conocido, cuyo total es mayor que cero y múltiplo de 100.
  3. **COL, patrón de color ligado a los grupos.** Pares vecinos del mismo grupo con el mismo código de color, más pares vecinos de grupos distintos con código distinto. Se compara el código tal cual; no se asigna significado a ningún color.
  4. **DEC (descriptor).** Fracción de valores conocidos y mayores que cero que son múltiplos de 10. No cambia al barajar; solo ordena.
- **Azar.** Se barajan las cuerdas completas dentro de la ficha (valor y color viajan juntos), con los grupos fijos en su posición. B = 999, semilla 20261128. Es el barajado que sugieren las bases para el nivel 3.
- **Estadístico por ficha.** Z = z(REP) + z(SUB) + z(COL), con la media y la desviación de los 999 barajados de la propia ficha (un componente sin variación aporta 0). El p de Z y el de cada componente son (k+1)/(B+1), a una cola. BH con q = 0,05 sobre las fichas evaluables.
- **Fichas evaluables.** Al menos 10 valores conocidos y al menos 2 grupos resueltos. Se reporta cuántas quedan fuera.
- **Control.** La misma regla se aplica a la ficha del modelo con sus siete grupos (1–2, 3–6, 7–12, 13–21, 22–24, 25, 26). Si el modelo no supera su propio barajado, la firma no sirve y se dice.
- **Nivel 1 (qué quipus son compatibles).** Fichas con q < 0,05 en Z. Se reporta el agregado real frente al azar por componente y por procedencia.
- **Nivel 2 (cinco candidatos).** Entre las fichas arqueológicas con q < 0,05, se ordena por: (1) número de componentes con p < 0,05, de 3 a 0; (2) DEC de mayor a menor; (3) Z. Un quipu aparece una vez (su mejor ficha).
- **Qué no afirma.** Un parecido es una estructura compatible con el género del modelo, no una lectura del quipu. No se buscan los totales 2.000 y 1.880 ni se fuerza la simetría: el propio modelo es asimétrico (700 frente a 580).

## v10 — Motivos del modelo de Huánuco (sábado 28, noche; post hoc, tras v9)
- **Por qué.** El modelo es el único registro del reto donde cada cuerda tiene un texto al lado (la visita de 1549). Si su «gramática» aparece en quipus arqueológicos más que por azar, el modelo sugiere cómo leer esos pasajes. Esta sección fija los motivos **antes de buscarlos en el corpus**. Es posterior a v9 y se declara post hoc.
- **Motivos.** Ventanas de cuatro cuerdas seguidas del mismo grupo, todas con valor conocido y mayor que cero. Se leen del modelo, no del corpus.
  1. **AABB, dos parejas:** v1 = v2, v3 = v4 y v1 ≠ v3. En el modelo: 150, 150, 200, 200 (yanaconas y mitmas).
  2. **ABAB, alternancia:** v1 = v3, v2 = v4 y v1 ≠ v2. En el modelo: 120, 60, 120, 60 (oro, plata, plumas, miel).
  3. **CAB, cabeza e iguales:** v1 > v2 y v2 = v3 = v4. En el modelo: 240, 40, 40, 40 (pastores y productores).
- **Azar.** El mismo de v9: cuerdas completas barajadas dentro de la ficha, grupos fijos, B = 999, semilla 20261129.
- **Estadísticos.** Por motivo, el número de ventanas en la ficha. Por ficha, M = suma de los z de los tres motivos; p por permutación, (k+1)/(B+1), a una cola; BH con q = 0,05 sobre las fichas evaluables de v9.
- **Control.** El modelo con sus siete grupos.
- **Reporte.** Agregado real frente al azar por motivo; fichas con q < 0,05; cuántas tienen los tres motivos; cruce con los candidatos de v9; conteo por procedencia.
- **Qué no afirma.** Un motivo compartido es una forma compatible con la del modelo. No dice que esas cuerdas cuenten yanaconas ni pastores.
