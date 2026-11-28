# Cuaderno de decisiones analíticas

En cada decisión se anota si se tomó **antes** o **después** de ver los resultados afectados. Las fechas y horas son de Colombia.

| # | Cuándo | Decisión | Motivo | ¿Antes de ver? |
|---|---|---|---|---|
| 1 | vie 27, ~20:00 | La unidad es la ficha (QU, KH). Nunca se concatenan fichas KH | Evitar relaciones entre objetos distintos | Antes |
| 2 | vie 27, ~20:00 | Una cuerda sin nudos es ausente (NaN), no 0. El caso 0 es la sensibilidad S1 | No mezclar valores observados con reconstruidos | Antes |
| 3 | vie 27, ~20:00 | Partición 50/50 por `grupo_particion`, con la semilla 20261127. Confirmación intacta | Validación por objeto completo, sin fugas | Antes |
| 4 | vie 27, ~20:45 | Se añaden F2a y F2b (v2) | F1 no mostró exceso en descubrimiento | **Después** de F1 en descubrimiento; antes de la confirmación |
| 5 | vie 27, ~21:10 | Relaciones no triviales (al menos 2 sumandos no nulos) y B = 9.999 (v3) | S1 se inflaba con relaciones del tipo x = x + 0; con B = 199, BH no podía rechazar nada | **Después** del piloto S1; antes de la confirmación |
| 6 | vie 27, ~21:40 | Aproximación KFG (v4) | Comparar con la cifra publicada | Antes de ejecutar KFG |
| 7 | sáb 28, ~00:00 | Los umbrales de la v4 no tienen fuente confirmada. La familia pasa a llamarse «aproximación KFG», sin cambiar la definición | Verificación de citas | Después de ejecutar KFG en descubrimiento; la definición no se tocó |
| 8 | sáb 28, ~00:10 | v5: A1 operativa, A2, F3 y robustez por sitio | Observaciones del revisor (John Fallas) | Antes de ejecutar A1, A2 y F3 |
| 9 | sáb 28, ~00:20 | En F3 se excluyen los pares X, Y del mismo `codigo_qu` (fichas KH de un mismo objeto) | Coherencia con la decisión 1 | Antes de ejecutar F3 (está en el código registrado) |
| 10 | sáb 28, ~00:25 | Corrida de humo de F3 con B = 9 y de A1/A2 con B = 19, solo para medir tiempos | Ingeniería | Se vieron sus salidas. Las corridas registradas usan B = 999 y semillas fijas, sin cambios de definición |
| 11 | sáb 28, ~00:30 | Corrida exploratoria **post hoc** de F3 con un mínimo de 4 fichas por sitio, para intentar incluir Puruchuco | Precedente de Urton y Brezine | **Después.** Se marca como exploratoria. Puruchuco sigue sin ser evaluable (procedencia «Puruchuco»: 4 QU, menos de 4 fichas con al menos 5 valores; los otros 19 del museo vienen de Huaquerones) |
| 12 | sáb 28, ~00:50 | v6: P1, C1, C2, T1 y R1 | El color marca los grupos (A2); se pregunta qué más lleva información | Antes de ejecutarlas |
| 13 | sáb 28, ~01:15 | v7: hipótesis de sitio Incahuasi (H-sitio y P1 por estrato) | En descubrimiento, 5 de las 7 fichas significativas son de Incahuasi | **Después** de descubrimiento. **Corregido tras la auditoría:** la corrida F1 de confirmación terminó 16 s antes del commit 22cc2f1 (00:39:54 frente a 00:40:10). El desglose por sitio no existía hasta las 00:41:07, pero «antes de leer la confirmación» no se puede demostrar con git |
| 14 | sáb 28, ~01:20 | La confirmación se lanza una sola vez, con v1–v7 congelados | Protocolo | No aplica |
| 15 | sáb 28, ~02:00 | F2a se declara «no concluyente», porque hay exceso en confirmación pero no en descubrimiento | No se replica entre mitades y se concentra en 3 fichas | Después (es interpretación, no cambia la definición) |
| 16 | sáb 28, tras la auditoría | P1 se reinterpreta: se retira el nulo 1/m y se añade un nulo estricto que baraja los primeros valores entre grupos (v8, `scripts/audit_p1.py`) | La auditoría mostró que el valor mayor va primero aunque no haya suma | **Después** de ver confirmación. Es post hoc y así se reporta |
| 17 | sáb 28, tras la auditoría | H4 se rebaja de «todo el corpus» a «cerca de la mitad de los quipus comparables»; T1 y C2 se leen con reserva | Pocas fichas dominan los estadísticos agrupados | Después (interpretación; las definiciones no cambian) |

**Horas.** Las horas de la columna «Cuándo» se anotaron de memoria y están desfasadas. Las que valen son las de git: v1 20:24, v2 20:26, v3 20:27 y v4 20:32 del viernes; v5 00:06, v6 00:37 y v7 00:40 del sábado; las corridas de confirmación, entre las 00:38 y las 00:54.
