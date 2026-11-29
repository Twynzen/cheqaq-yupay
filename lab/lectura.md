# Línea LECTURA: ¿se puede alinear un quipu con el modelo de Huánuco y leerlo cuerda a cuerda?

Sábado 28 nov 2026, noche. Reglas en `lab/lectura_prereg.md`, escritas antes de correr el corpus. Código: `scripts/lab_lectura.py`. Salidas por ficha y fichas de lectura con valores: `reports/private/lab/` (fuera de git). Aquí solo hay agregados, p-valores, códigos de quipu y posiciones de cuerda. Todo es post hoc respecto de PROTOCOL v1 a v10 y exploratorio.

**Respuesta corta.** No. Los motivos no siguen el orden del modelo. Los «totales ocultos» superan el barajado, pero un control posterior muestra que es un efecto de magnitud y no de exactitud. Ocho fichas tienen un alineamiento con el modelo que supera BH, y en cinco de ellas no se reproduce casi ninguna de las igualdades del modelo. QU0333, el candidato principal, no alinea (p = 0,34). Queda un método calibrado y tres pasajes concretos para cotejar, ninguna lectura.

## Controles antes del corpus

| Control | Resultado |
|---|---|
| Modelo contra sí mismo (regla 3) | T = 25,5 frente a 1,8 barajado; p = 0,001; puesto 1 de 100 entre señuelos |
| Ficha sintética con el modelo ×3 y otros nombres de color | T = 25,5 frente a 2,8; p = 0,001; recupera las cuerdas 1 a 26 |
| 40 fichas sintéticas sin estructura (regla 3) | 0 con p < 0,05; mediana de p = 0,49 |
| Modelo, regla 2, tramos redondos (múltiplo de 100) | 5 frente a 0,68; p = 0,005 |
| Modelo, regla 2, total igual a otra cuerda o a otro grupo | 0 y 0: el modelo no anota sus totales |

## Regla 1. Orden de los motivos: negativo

31 fichas tienen al menos dos tipos de motivo; 9 tienen los tres.

| Estadístico | Real | Azar | p |
|---|---|---|---|
| O_modelo (orden AABB, ABAB, CAB) | −7 | 0,3 (d. t. 7,3) | 0,871 |
| O_max (mejor de los 6 órdenes) | 7 | 9,1 | 0,721 |

- Por parejas: AABB antes que ABAB en 5 fichas y después en 7; AABB antes que CAB en 10 y después en 14; ABAB antes que CAB en 6 y después en 7.
- Ninguna de las 9 fichas con los tres tipos tiene el orden del modelo. QU0333 tiene AABB, CAB, ABAB.
- **Punto débil:** 31 fichas es poca potencia; solo se detectaría una preferencia fuerte. El orden real más frecuente es el inverso al del modelo, y tampoco supera el azar.

## Regla 2. Totales ocultos: positivo según la regla registrada, anulado por el control posterior

114 fichas con algún motivo; 1.047 tramos con motivo y 4.422 tramos de control.

| Conteo | Con motivo: real / azar | p | Control: real / azar | p |
|---|---|---|---|---|
| H2a, total múltiplo de 100 | 7 / 1,35 | 0,004 | 18 / 10,3 | 0,022 |
| H2a, múltiplo de 10 (sensibilidad) | 56 / 18,5 | 0,001 | 180 / 128,5 | 0,001 |
| H2b, total = una cuerda de fuera | 34 / 5,9 | 0,001 | 188 / 312,2 | 1,000 |
| H2c, suma de bloques = otro bloque | 8 / 2,4 | 0,004 | 26 / 26,7 | 0,580 |

- Con la regla registrada es positivo: los tres conteos tienen p < 0,0167 y la razón real/azar es mayor en los tramos con motivo (5,2, 5,8 y 3,3) que en el control (1,8, 0,6 y 1,0). Por ficha: 14 con p < 0,05 (se esperan 5,7) y ninguna pasa BH (mejor q = 0,057: QU0445, QU0076, QU0175, QU0120).
- **Posterior (casi-aciertos).** Si el efecto fuera aritmético, el total exacto debería acertar más que el total desplazado en ±1, ±2 o ±3. No ocurre:

| Conteo en tramos con motivo | Exacto | Desplazado (media) |
|---|---|---|
| H2b, total = una cuerda de fuera | 34 | 33,0 |
| H2c, suma de bloques = otro bloque | 8 | 8,5 |
| H2a, múltiplo de 100 frente a los otros nueve residuos múltiplos de 10 | 7 | 5,4 |

- **Lectura.** El exceso sobre el barajado es de magnitud: los bloques con motivo tienen valores pequeños y homogéneos, su total real cae en el rango donde hay muchas cuerdas, y el barajado mete valores grandes que lo sacan de ese rango. No hay evidencia de totales exactos anotados ni de sumas redondas propias de los pasajes con motivo.
- **Punto débil del pre-registro:** el control con tramos sin motivo no protegía de este artefacto. La crítica hostil es correcta: el barajado de toda la ficha no conserva las bandas de magnitud.

## Regla 3. Alineamiento local con el modelo

368 fichas elegibles (evaluables y con al menos un alineamiento posible; mediana de 26 alineamientos por ficha).

**3a, contra el barajado de la ficha.**

| | Real | Azar | p |
|---|---|---|---|
| ΣT sobre 368 fichas | 217,4 | 78,2 | 0,001 |
| Fichas con p < 0,05 | 74 | 18,4 esperadas | — |
| Fichas con q < 0,05 (BH) | **8** | — | — |

Las ocho están empatadas en el p mínimo (0,001; q = 0,046). T máximo posible en el modelo: 25,5.

| Quipu | Procedencia | Posiciones | Grupos del modelo | Sentido | T real / azar | Puesto entre 100 señuelos | Igualdades del modelo reproducidas |
|---|---|---|---|---|---|---|---|
| QU0164 | Ica | 28 a 8 | 2 a 7 (cuerdas 3 a 26) | inverso | 7,08 / 2,56 | 1 | 2 de 17 |
| QU0076 | sin procedencia | 145 a 170 | 2 a 4 (cuerdas 3 a 20) | directo | 4,94 / 2,12 | 8 | 17 de 27 |
| QU0271 | sin procedencia | 103 a 122 | 2 a 5 | directo | 4,29 / 0,70 | 31 | 0 de 21 |
| QU0077 | sin procedencia | 119 a 112 | 2 a 3 | inverso | 2,57 / −0,58 | 1 | 0 de 4 |
| QU0140 | Nazca | 269 a 251 | 3 a 4 | inverso | 1,86 / −1,19 | 76 | 15 de 32 |
| QU0257 | Atarco | 6 a 15 | 3 a 4 | directo | 1,83 / −0,58 | 1 | 7 de 7 |
| QU0451 | Ica | 22 a 3 | 3 a 4 | inverso | 0,75 / −2,41 | 27 | 0 de 32 |
| QU0483 | Incahuasi | 1 a 12 | 3 a 4 | directo | 0,61 / −1,99 | 24 | 0 de 23 |

La última columna es posterior (descriptiva).

**Los candidatos de v9 y v10 no alinean.** QU0333: p = 0,335, q = 0,69, puesto 94 de 100. QU0413: p = 0,053. QU0233: p = 0,028 (q = 0,18). QU0235: p = 0,020 (q = 0,14). QU0296: p = 0,41. QU0492: p = 0,80. De los siete con los tres motivos, solo QU0140 pasa, y con el modelo real en el puesto 76 de 100.

**3b, contra modelos señuelo** (mismos grupos, orden interno permutado).

| Conjunto | ΣT modelo real | ΣT señuelos (media / máximo) | p |
|---|---|---|---|
| Las 8 fichas de 3a (regla registrada) | 23,9 | 14,6 / 21,6 | 0,01 |
| Las 368 elegibles | 217,4 | 188,2 / 242,1 | 0,10 |
| Posterior: las 8 mejores de cada modelo | 36,3 | 30,7 / 36,4 | 0,02 |
| Posterior: las 20 mejores de cada modelo | 75,7 | 66,6 / 75,9 | 0,02 |
| Posterior: las 50 mejores de cada modelo | 147,9 | 139,2 / 153,5 | 0,09 |

- La regla registrada da positivo (p = 0,01), pero **está sesgada**: las 8 fichas se eligieron con el modelo real, así que el modelo real parte con ventaja frente a los señuelos. La versión simétrica (posterior) da p = 0,02 para las 8 y las 20 mejores, y 0,09 a 0,10 al ampliar. 24 de las 368 fichas ponen al modelo real entre los 5 primeros de 100 (se esperan 18,4).
- **Lectura.** Hay un indicio débil de que el orden interno del modelo importa en la cola de mejores encajes, y no en el corpus en general.

**Qué encaja en realidad.** En 5 de las 8 fichas el pasaje no reproduce ninguna o casi ninguna de las igualdades del modelo (parejas 150 = 150, 200 = 200, alternancia, colas iguales). El acuerdo viene del orden de magnitudes: una cuerda grande y varias pequeñas en cada bloque. En las otras tres (QU0076, QU0140, QU0257) el pasaje tiene valores casi constantes por bloque y reproduce las igualdades del modelo y también iguala lo que en el modelo es distinto: es la firma genérica de v9 (REP y COL).

## Fichas de lectura (privadas)

En `reports/private/lab/lectura_QU0333.md`, `lectura_QU0164.md` y `lectura_QU0076.md`. Resumen sin valores:

- **QU0333 (Nazca).** Sin alineamiento. Tiene los ladrillos del modelo (2 AABB, 4 ABAB, 8 CAB), en otro orden, sin totales redondos y con razones entre valores mucho más suaves que las del modelo. No hay lectura cuerda a cuerda que proponer.
- **QU0164 (Ica), posiciones 28 a 8, contra las cuerdas 3 a 26.** Mejor alineamiento del corpus. Si el género coincidiera: bloques con una partida dominante y varias menores, cerrados por dos cuerdas grandes sueltas; el bloque alineado con los guardas (cuerdas 13 a 17) repite la silueta «cabeza, tres mínimas y una intermedia». En contra: 2 de 17 igualdades, color sin acuerdo (p = 0,74) y una serie de colores que se repite en cada bloque, lo que apunta a la misma lista contada para varias unidades y no a categorías distintas.
- **QU0076 (sin procedencia), posiciones 145 a 170, contra las cuerdas 3 a 20.** Tres bloques de cuotas casi uniformes, con el corte de color en el mismo punto que entre extractores y tejedores. En contra: es la firma genérica; faltan la alternancia, la cabeza y el salto de tejedores; puesto 8 de 100 frente a señuelos.

## Puntos débiles y crítica hostil

1. **El p de 3a no mide el parecido de tamaños.** Los tamaños de bloque son fijos en el barajado; que una ficha tenga bloques de 4, 6 y 9 cuerdas no está probado contra nada.
2. **El p mínimo es 0,001** y las 8 fichas pasan BH por muy poco (q = 0,046). Con una ficha menos en el mínimo no pasaría ninguna.
3. **La similitud premia el orden grande / pequeño.** Las igualdades, que son lo propio del modelo, pesan poco frente a las muchas parejas «mayor que». Una similitud centrada en igualdades habría sido más específica; cambiarla ahora sería ajustar la regla tras ver los datos.
4. **Se alinean solo las primeras cuerdas de cada bloque** (cobertura de 0,5 a 0,8) y se elige el sentido de lectura que más conviene.
5. **Un solo modelo.** Con un único texto de referencia no se puede separar «género de Huánuco» de «estructura común de los quipus».
6. **Crítica hostil:** «han mostrado que algunos quipus tienen bloques con cabecera y partes, cosa sabida desde Ascher; llamarlo alineamiento con una visita de 1549 es poner nombre a una coincidencia de forma».

## Veredicto

No es un paso hacia leer quipus: es una prueba, honesta y negativa en lo esencial, de que el parecido con el modelo es de ladrillos y de silueta, no de frase. Lo que queda útil es el método (alineamiento calibrado con barajado y con modelos señuelo) y la advertencia de que QU0333 no se debe presentar como «el quipu que se parece a Huánuco cuerda a cuerda».

## Reproducir

```
python -I scripts/lab_lectura.py modelo data/raw/huanuco-QU10001.csv
python -I scripts/lab_lectura.py r1 DB MODELO OUT
python -I scripts/lab_lectura.py r2 DB MODELO OUT
python -I scripts/lab_lectura.py r3 DB MODELO OUT --parte i/8     (i = 1 a 8, unos 20 s cada una)
python -I scripts/lab_lectura.py r3fin OUT
python -I scripts/lab_lectura.py post2 DB MODELO OUT              (posterior)
python -I scripts/lab_lectura.py post3 DB MODELO OUT              (posterior)
python -I scripts/lab_lectura.py fichas DB MODELO OUT reports/private/lab --qus QU0333,QU0164,QU0076
```

`fichas` escribe `lectura_<QU>_tabla.md`; la prosa de las fichas de lectura se añadió a mano. B = 999, semilla 20261130.
