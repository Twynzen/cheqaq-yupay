# Línea LECTURA: pre-registro

Sábado 28 nov 2026, noche. Escrito **antes** de correr las reglas 1 a 3 sobre el corpus. El código se desarrolló solo con el modelo público (QU10001) y con fichas sintéticas. Es post hoc respecto de PROTOCOL v1 a v10 y exploratorio: se corre una vez sobre todo el corpus. Todo lo que se añada después de ver resultados se marca «posterior».

## Definiciones comunes

- **Unidad:** la ficha (QU, KH). Nunca se concatenan fichas.
- **Evaluable:** al menos 10 valores conocidos y al menos 2 grupos resueltos (igual que v9 y v10).
- **Bloque:** tramo máximo de cuerdas seguidas con el mismo grupo resuelto. Dos bloques son contiguos si no hay entre ellos ninguna cuerda de grupo no resuelto.
- **Motivos (v10, sin cambios):** ventanas de 4 cuerdas seguidas del mismo grupo con los cuatro valores > 0. AABB (v1 = v2, v3 = v4, v1 ≠ v3), ABAB (v1 = v3, v2 = v4, v1 ≠ v2), CAB (v1 > v2 = v3 = v4).
- **Azar base (N1):** se barajan las cuerdas completas de la ficha (valor y color juntos); los grupos y sus posiciones quedan fijos. B = 999, semilla 20261130. p = (1 + nº de barajados ≥ real) / (B + 1). BH con q < 0,05 entre fichas elegibles.
- Un valor desconocido (NaN) nunca es cero. Un color es una ficha opaca: solo se compara igual / distinto.

## Regla 1. Orden de los motivos

- **Pregunta:** en el modelo los motivos aparecen en el orden AABB, ABAB, CAB. ¿Las fichas con varios tipos prefieren ese orden, u otro orden fijo?
- **Elegibles:** fichas evaluables con al menos 2 tipos de motivo.
- **Posición de un tipo:** media de los inicios de sus ventanas en la ficha. Así cada ficha da un solo voto por pareja de tipos y un pasaje repetitivo no cuenta muchas veces.
- **Estadístico O_modelo:** suma, sobre fichas y parejas de tipos presentes, de +1 si la pareja está en el orden del modelo y −1 si está al revés (0 si empatan).
- **Estadístico O_max:** máximo de ese mismo conteo sobre los 6 órdenes posibles de los tres tipos (incluye el orden inverso, porque el sentido de lectura es una convención).
- **Azar:** en cada ficha se permutan al azar las etiquetas de tipo entre sus posiciones (999 veces). Bajo H0 cualquier orden es igual de probable.
- **Positivo:** p(O_modelo) < 0,05 (una cola) para el orden del modelo; p(O_max) < 0,05 para «algún orden fijo». Se informa también cada pareja por separado (prueba de signos, descriptiva).

## Regla 2. Totales ocultos en los pasajes con motivo

- **Bloque con motivo:** bloque que contiene al menos una ventana de motivo en la ficha real. Se fija con los datos reales y no cambia al barajar.
- **Tramo:** de 1 a 3 bloques contiguos que incluyen al menos un bloque con motivo. Su total es válido si todas sus cuerdas tienen valor conocido y el total es > 0.
- **H2a (redondo):** nº de tramos con total múltiplo de 100. Sensibilidad declarada: múltiplo de 10.
- **H2b (total anotado en una cuerda):** nº de tramos cuyo total es igual al valor de alguna cuerda de la ficha fuera del tramo.
- **H2c (suma de grupos = otro grupo):** nº de tramos de 2 o 3 bloques cuyo total es igual al total válido de otro bloque fuera del tramo.
- **Elegibles:** fichas evaluables con al menos una ventana de motivo.
- **Azar:** N1. **Agregado:** suma sobre fichas, real frente a barajado.
- **Control declarado:** los mismos tres conteos sobre tramos que **no** contienen ningún bloque con motivo, en las mismas fichas. Motivo del control: un bloque con valores repetidos tiene, solo por aritmética, más probabilidad de sumar redondo (AABB suma 2(A+B)); si los tramos sin motivo dan la misma razón real/azar, el efecto no es propio de los pasajes con motivo.
- **Positivo:** alguna de H2a, H2b, H2c con p agregado < 0,0167 (Bonferroni por 3) **y** razón real/azar mayor en tramos con motivo que en tramos de control. Por ficha: Z suma de los tres componentes, p y BH.
- **Control sobre el modelo:** las mismas reglas aplicadas a QU10001 contra su barajado.

## Regla 3. Alineamiento local con el modelo

- **Ventanas del modelo:** grupos consecutivos del modelo (1-2, 3-6, 7-12, 13-21, 22-24, 25, 26), al menos 2 grupos y al menos 6 cuerdas: 18 ventanas.
- **Alineamiento:** una ventana del modelo de L grupos contra L bloques contiguos de la ficha, en los dos sentidos de lectura de la ficha. Condición de tamaño: en cada pareja de grupo y bloque, tamaño menor / tamaño mayor ≥ 0,5. Se alinean cuerda a cuerda las primeras m_k = min(tamaños) cuerdas de cada pareja (en el sentido de lectura elegido). Hacen falta al menos 6 cuerdas alineadas.
- **Similitud invariante de escala** sobre todas las parejas (i < j) de cuerdas alineadas:
  - valor: acuerdo si el signo de (v_i − v_j) en la ficha (menor, igual, mayor) coincide con el del modelo; una pareja con algún valor desconocido o ≤ 0 cuenta como desacuerdo;
  - color: acuerdo si «mismo color / distinto color» coincide con el modelo; una pareja con alguna cuerda sin color cuenta como desacuerdo.
  - A = acuerdos, D = desacuerdos (valor y color juntos). Cobertura c = Σ m_k / Σ max(tamaños).
  - **S = c · (A − D) / √(A + D).** Premia a la vez la tasa de acuerdo y la longitud.
- **Estadístico por ficha:** T = máximo de S sobre todos los alineamientos posibles (ventana del modelo × posición × sentido).
- **Azar 3a (N1):** en cada barajado se toma también el máximo sobre todos los alineamientos. Los tamaños de bloque no cambian, así que el conjunto de alineamientos posibles es el mismo: el p mide el patrón de valores y colores, **no** el parecido de tamaños.
- **Elegibles:** fichas evaluables con al menos un alineamiento posible.
- **Positivo 3a:** fichas con q < 0,05 (BH). Agregado: ΣT real frente a barajado.
- **Azar 3b (especificidad del modelo):** 99 modelos señuelo, cada uno con las cuerdas del modelo (valor y color juntos) permutadas dentro de cada grupo del modelo. Conservan tamaños, valores y colores de cada grupo y destruyen el orden interno (parejas, alternancia, cabeza). Se calcula T de cada ficha real contra cada señuelo. Estadístico agregado: ΣT sobre las fichas con q < 0,05 en 3a (si no hay ninguna, sobre todas las elegibles). p_señuelo = (1 + nº de señuelos con ΣT ≥ el del modelo real) / 100. Por ficha se informa su rango entre señuelos.
- **Positivo 3b:** p_señuelo < 0,05. Si 3a es positivo y 3b no, la conclusión es: las fichas comparten la estructura genérica de grupos (ya conocida por v9), no el orden interno del modelo, y no hay base para una lectura cuerda a cuerda.
- **Descriptores del mejor alineamiento** (no corregidos por el máximo, solo para la ficha de lectura): p del acuerdo de valor y p del acuerdo de color con ese alineamiento fijo.
- **Controles previos al corpus:** el modelo contra sí mismo; una ficha sintética que contiene el modelo multiplicado por 3 con otros nombres de color; fichas sintéticas sin estructura (el p debe ser aproximadamente uniforme).

## Regla 4. Fichas de lectura (privadas)

- Se escriben para QU0333 y para las dos fichas con menor q en 3a (desempate: mayor T), sin contar QU0333.
- Contenido: pasaje, segmento del modelo, lectura condicional («si el género coincidiera»), p, y motivos para dudar. Solo en `reports/private/lab/`.
- Una lectura es una hipótesis condicionada a que el género coincida. Nunca una traducción.

## Límites declarados de antemano

- El p mínimo con B = 999 es 0,001; BH exige varias fichas en ese mínimo para que alguna pase.
- 3a hereda la señal genérica de v9 (valores repetidos y color constante dentro del grupo). Por eso existe 3b.
- El corpus no es decimal (mediana de DEC 12,5 %): se esperan pocos múltiplos de 100 en H2a.
- El sentido de lectura y el punto de inicio de cada ficha son convenciones del registro.
