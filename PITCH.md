# PITCH — guion y preguntas difíciles

El guion completo, slide por slide y con tiempos, está en las notas del orador del deck. Aquí va lo que hay que saber de memoria.

## Versión de 3 minutos (slides 1, 2, 3, 4, 5, 8, 10)
1. **Pregunta (20 s).** Tres de cada cuatro quipus tienen «sumas». Si se busca entre cientos de cuerdas, casi siempre sale alguna. ¿Cuántas son casualidad?
2. **Método (30 s).** Barajamos los números de cada quipu 999 veces y repetimos la misma búsqueda. Una mitad para explorar, la otra se usó una sola vez.
3. **Resultado 1 (25 s).** 33,5 % de quipus reales con sumas frente a 30,6 % de barajados. No hay diferencia.
4. **Resultado 2 (40 s).** Las sumas reales están en Incahuasi: 56 frente a 7,5. En el resto, 488 frente a 485. El método no usa la procedencia.
5. **Auditoría (30 s).** Una instancia independiente corrigió tres afirmaciones nuestras. Están documentadas.
6. **Cierre (15 s).** Contar coincidencias no basta; hay que medirlas contra el azar.

## Versión de 5 minutos
Las 10 slides. Se añaden la fórmula de Incahuasi (slide 6), el color (slide 7) y las candidatas con los límites (slide 9).

## Reparto sugerido
- **Daniel:** pregunta, método, resultados 1 y 2, auditoría.
- **John:** marco etnohistórico de Incahuasi (Urton y Chu 2015 y 2019), color (Radicati, Hyland, Clindaniel), límites.

## Diez preguntas difíciles
1. **«Que Incahuasi es contable ya estaba publicado.»** Sí, y por eso sirve de control. Lo nuevo es el método: lo recupera sin usar la procedencia y muestra que fuera de ahí las sumas vecinas no superan el azar.
2. **«¿Registraron la hipótesis de Incahuasi antes de mirar la confirmación?»** No lo podemos demostrar: hay 16 segundos entre la primera corrida y el commit. El desglose por sitio se calculó después. El efecto ya estaba en la primera mitad (p = 2 × 10⁻⁶) y se repitió en la segunda (p = 0,0003).
3. **«¿Están diciendo que el Khipu Field Guide se equivoca?»** No. Decimos que su porcentaje no distingue por sí solo lo intencional de lo casual. Además, nuestros criterios son una aproximación a los suyos y solo tenemos cuerdas de nivel 1.
4. **«¿Y las subsidiarias y las cuerdas superiores?»** El reto no las trae. Muchas sumas descritas por los Ascher usan esas cuerdas. Es nuestro límite principal.
5. **«¿Qué potencia tienen?»** Si un quipu tiene una sola suma real, la detectamos el 18–19 % de las veces; con cuatro, el 67–71 %. Por eso hablamos del agregado y no de cada quipu.
6. **«¿Por qué barajar es un buen azar?»** Conserva los valores de cada quipu y cambia solo el orden. También usamos un barajado más estricto, dentro de cada grupo: tampoco hay exceso (544 frente a 554,5).
7. **«¿Cuántas pruebas hicieron? ¿No es p-hacking?»** Cada familia de pruebas está en el protocolo con su commit. Corregimos por comparaciones múltiples y publicamos lo que no salió: A1, F3, F2b y F2a.
8. **«F2a dio exceso en confirmación.»** Sí: 453 frente a 294. No lo hubo en la otra mitad y se concentra en pocos quipus de Leymebamba. Lo declaramos no concluyente, y decimos que esa decisión fue posterior a ver los datos.
9. **«¿Cuánto hizo la IA?»** El código, el protocolo, los análisis y la redacción. Nosotros dirigimos, decidimos y revisamos. Está en `AI_USAGE.md`. La IA trabajó con conteos agregados, no con filas del corpus.
10. **«¿Qué harían con una semana más?»** Aplicar el mismo método a torsión, tipo de nudo y fibra; pedir las subsidiarias; y cotejar las candidatas con el Open Khipu Repository.
