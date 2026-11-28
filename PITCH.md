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

## Once preguntas difíciles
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
11. **«¿Se hacían cálculos en los quipus?»** Nuestros datos no dicen dónde se calculaba. Dicen que las sumas registradas en cuerdas vecinas solo superan el azar en Incahuasi. Eso es compatible con la idea de que el quipu guardaba resultados y el cálculo se hacía aparte, por ejemplo en una yupana, pero no lo demuestra.

## Lo que pide la organización para el pitch (reglas del sábado)
3 minutos de exposición y 2 de preguntas. Piden tres cosas: cómo funciona el producto, qué técnicas se usaron y **cómo se ve el quipu en la solución**. Las variables sugeridas son valor, posición y color: son exactamente las nuestras.

Respuestas de la organización (Discord, sáb 28 nov, 17:09): citar códigos de quipu y conteos agregados en el repositorio público está permitido y es lo esperado; los valores que se muestren deben ser reales; slides y video se entregan por un formulario de Google.

## Guion del video de demo (2 min 30 s, grabando la pantalla)
Abrir `reports/private/demo.html` en el navegador a pantalla completa.
1. **(0:00–0:20) Qué es.** «Esto es un quipu de Incahuasi tal como lo ve nuestra herramienta: cada línea es una cuerda, en su posición, con su color y con su valor. En rojo, las cuerdas cuyo valor es la suma exacta de sus vecinas. Este tiene 16.»
2. **(0:20–0:40) La pregunta.** «¿Son 16 muchas? Depende de cuántas saldrían por casualidad con estos mismos números.» Pulsar **Barajar una vez** dos o tres veces. «Mismos números, otro orden: casi no queda ninguna.»
3. **(0:40–1:05) La técnica.** Pulsar **Barajar 999 veces**. «Repetimos la misma búsqueda sobre 999 copias barajadas. El promedio por azar es menor que 1 y ninguna copia llega a 16. Estas sumas son intencionales.» Señalar que la cuerda roja es siempre la primera del grupo: «el total va primero y luego las partes».
4. **(1:05–1:35) El contraste.** Elegir **QU0041 · Pachacamac** y pulsar **Barajar 999 veces**. «Este tiene 5 sumas. Pero barajado da 5 y media en promedio. Aquí las sumas son lo que produce el azar.»
5. **(1:35–2:10) El resultado.** Pasar al deck, slide 5. «Hicimos esto con 519 quipus, con una mitad guardada para comprobar. Fuera de Incahuasi: 488 sumas frente a 485 por azar. En Incahuasi: 56 frente a 7,5. El método no sabía de dónde venía cada quipu.»
6. **(2:10–2:30) Rigor y cierre.** Slide 8. «Una auditoría independiente corrigió tres de nuestras afirmaciones y está documentado. Todo es reproducible: código, protocolo y pruebas están en el repositorio.»

Para grabar en Windows: con el navegador en primer plano, `Win + Alt + R` inicia y detiene la grabación (queda en Videos\Capturas). El micrófono se activa con `Win + Alt + M`.
