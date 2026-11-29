# Tambo Quipucamayoc (adicional)

Un juego corto de gestión para entender, jugando, lo que el proyecto analiza: cómo se lleva una cuenta con nudos y por qué importa que las sumas de cada grupo de cuerdas cuadren.

**Jugar en línea:** https://twynzen.github.io/cheqaq-yupay/juego/

También funciona abriendo `juego/index.html` con doble clic (necesita conexión para cargar Three.js y las tipografías).

> Este juego se añadió a última hora, el domingo 29 de noviembre. Es material adicional de divulgación: no forma parte del análisis ni cambia ningún resultado.

## Cómo se juega

Usted atiende un tambo, la posada del camino inca, y hace de quipucamayoc (el contador).

1. Llega una persona por el camino. Un tributario **trae** una carga y dice para quién es; un viajero **reclama** provisiones del tambo.
2. Usted ata los nudos de una cuerda nueva: centenas arriba, decenas al medio, unidades abajo.
3. Envía la carga a su destino. Se ve cómo la dejan, a dónde viaja y cómo crece la cuerda en el quipu.
4. Al final del día llega la visita y compara el quipu con lo que hay de verdad en los depósitos.

Las cuatro primeras visitas son un tutorial guiado. El botón «Ver el imperio» sube la cámara para mostrar la comunidad, el tambo y la ciudad estatal.

## Qué es real y qué es ficción

| Elemento | Origen |
|---|---|
| Metas: 2.000 para el Estado, 1.880 para la comunidad, 148 para el tambo | Son las sumas del modelo de Huánuco (ver `RESULTADOS.md` §0 y `scripts/verificar_modelo.py`) |
| Grupos de cuerdas que se suman, con nudos por posición decimal | Es la forma en que se leen los quipus numéricos |
| Cargas individuales, productos, ayllus, personajes y viajeros | Ficción del juego |
| Grupo «Salidas» y cantidades que reclaman los viajeros | Ficción del juego, para mostrar entradas y salidas |
| Colores de las cuerdas | Elegidos para que se lea bien; no representan colores de quipus reales |

El juego no usa ningún dato del corpus de la hackatón.

## Cómo está hecho

Un solo archivo HTML. La escena es 3D con Three.js (r128, desde cdnjs), dibujada a baja resolución y ampliada sin suavizado para dar el aspecto de píxel. El quipu se dibuja en un lienzo 2D. No tiene dependencias que instalar ni servidor.

Se escribió con asistencia de IA (Claude), igual que el resto del código; ver `AI_USAGE.md`.
