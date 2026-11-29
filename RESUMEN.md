# Ch'eqaq Yupay: ¿patrón o azar?

**Equipo:** Daniel Castiblanco (Colombia) y John Fallas (Costa Rica). Hackatón QUIPU, noviembre de 2026.

*Ch'eqaq yupay* quiere decir en quechua «cuenta de la verdad». La grafía se revisó en la mentoría del 28 de noviembre.

---

## ¿Qué es un quipu?
Los incas no escribían con letras. Llevaban sus cuentas con **cuerdas de colores llenas de nudos**: cuántas personas había en un pueblo, cuánto maíz se guardaba, cuántas llamas había. Cada nudo y su posición en la cuerda representaba un número, igual que nuestras unidades, decenas y centenas.

Hoy se conservan cientos de quipus en museos. Sabemos leer sus números, pero **todavía no entendemos del todo cómo se organizaba la información**.

## ¿Qué se creía hasta ahora?
Los investigadores observaron que en muchos quipus **una cuerda vale exactamente la suma de otras**, como el total al final de una factura. Estudios recientes dicen que esto aparece en **unos 3 de cada 4 quipus**, y se toma como prueba de que eran libros de contabilidad muy organizados.

## Nuestra pregunta
**¿Cuántas de esas sumas son reales y cuántas son pura casualidad?**

Un ejemplo: si escribe muchos números pequeños en una hoja, tarde o temprano algunos van a coincidir por suerte (2 + 3 = 5). Encontrar sumas no prueba que alguien las hizo a propósito. Para saberlo hay que comparar con lo que daría el azar, y **nadie había hecho esa comparación**.

## Cómo lo hicimos
1. Tomamos los datos oficiales de la hackatón: unos 580 quipus de museos de todo el mundo.
2. Buscamos sumas en cada quipu con **reglas como las que usan los expertos**.
3. Después **barajamos los números de cada quipu**, como un mazo de cartas: los mismos números, en desorden. Repetimos la búsqueda miles de veces.
4. Comparamos los dos resultados. Si los quipus reales tienen muchas más sumas que los barajados, las sumas son intencionales. Si tienen casi las mismas, buena parte es casualidad.

Para no engañarnos:
- Dividimos los quipus en dos mitades. Con la primera exploramos y la segunda queda guardada para comprobar el resultado una sola vez, al final.
- Antes de mirar los datos, dejamos por escrito y con fecha cómo íbamos a medir.
- Probamos el método escondiendo sumas a propósito en datos falsos, y las encontró. O sea, el método funciona.

## Qué encontramos (ya comprobado con la mitad guardada)

**1. Casi todas las sumas son casualidad.**

| | Quipus reales | Quipus barajados al azar |
|---|---|---|
| Quipus con al menos una suma | **34 de cada 100** | **31 de cada 100** |

La diferencia es mínima. La cifra de «3 de cada 4 quipus» no demuestra que esas sumas se hicieran a propósito.

**2. Pero en un lugar las sumas sí son reales: Incahuasi.**
Incahuasi era un gran centro de almacenes incas en Cañete, Perú. Nuestro método no sabía de dónde venía cada quipu, y aun así señaló justo a los de ese sitio. Allí encontramos 56 sumas donde el azar daría unas 7. Los arqueólogos ya sabían que esos quipus eran cuentas de almacén, así que el método encontró por su cuenta lo que debía encontrar.

**3. En Incahuasi la primera cuerda del grupo es el total de las demás.**
En la mitad guardada pasa en 41 grupos, cuando el azar daría menos de 2. Es como una factura que empieza por el total. Casi todos esos grupos están en 3 quipus muy ordenados. Una revisión independiente nos corrigió aquí: poner el número grande primero es una costumbre general, así que lo especial de Incahuasi no es el orden sino que ese número sea la suma.

**4. Muchos quipus son tablas de colores.**
Los grupos de cuerdas repiten el mismo orden de colores, como las columnas de una hoja de cálculo. Pasa 43 de cada 100 veces, cuando el azar daría 6. Ocurre en cerca de la mitad de los quipus que se pueden comparar, no en todos. O sea, **el color sí lleva información**, aunque las sumas casi nunca la lleven.

## ¿Por qué importa?
- **Para la ciencia:** cambia la forma de estudiar los quipus. En lugar de contar coincidencias, hay que separar lo real de lo casual. Con ese filtro, la contabilidad con sumas aparece en un archivo concreto y no en todas partes.
- **Para la historia andina:** señala qué quipus merecen estudio a fondo (damos una lista de 5) y muestra que cada lugar podía tener sus propias reglas.
- **Para cualquiera:** es un ejemplo de cómo comprobar si un patrón es real o si solo lo estamos imaginando.

## Lo que todavía falta
- Preparar la presentación y la demo.

## Límites honestos
- Los datos del reto no incluyen las cuerdas secundarias ni las cuerdas superiores, donde podrían estar otras sumas.
- Que algo «no sea casualidad» no nos dice **qué significaba** para los incas. Eso requiere historia, arqueología y diálogo con las comunidades andinas.
- Usamos inteligencia artificial como herramienta de programación y análisis. Lo declaramos completo en la entrega.
