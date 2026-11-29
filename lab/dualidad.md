# Línea DUALIDAD: informe

Sábado 28 nov 2026. Regla escrita antes de tocar el corpus en `lab/dualidad_prereg.md`. Código: `scripts/lab_dualidad.py`. Salida por ficha: `reports/private/lab/dualidad.json` y `dualidad_posterior.json` (fuera de git). Aquí solo hay agregados, p-valores y códigos de quipu. Exploratorio y post hoc respecto de PROTOCOL v1–v10; se corrió una vez sobre todo el corpus (12 s, B = 999, semilla 20261130).

## Resumen

La dualidad en sentido estricto **no aparece**. Las parejas de contraste de color no se repiten más que al desplazar los colores, y los quipus no se parten en dos mitades paralelas ni equilibradas: salen incluso menos paralelas que con los grupos en orden aleatorio. Lo que sí supera el azar es otra cosa: **grupos vecinos del mismo tamaño que repiten el mismo valor en la misma posición**. Los controles posteriores indican que es repetición en serie de una plantilla, no emparejamiento de dos en dos. El modelo de Huánuco no supera ninguna de las pruebas.

## Resultados registrados

587 fichas, 425 elegibles (n_known >= 10 y 2 grupos). Umbral agregado: p < 0,00625 (Bonferroni, 8 estadísticos).

| Prueba | Nulo primario | Fichas | Real | Azar | p | Fichas BH | p < 0,05 / esperadas |
|---|---|---|---|---|---|---|---|
| D1 CPR, parejas de contraste recurrentes | desfase de colores | 425 | 394 | 415,7 | 0,87 | 0 | 4 / 21 |
| D2a BAL, mitades de total parecido | orden de grupos | 348 | 237,9 | 247,2 | 0,999 | 0 | 9 / 17 |
| D2b PS, mitades con los mismos tamaños | orden de grupos | 348 | 133,7 | 142,9 | 0,999 | 0 | 4 / 17 |
| D2c PT, mitades con totales alineados | orden de grupos | 348 | −340,5 | −312,0 | 1,000 | 0 | 15 / 17 |
| **D3a PGm, posiciones iguales entre grupos vecinos** | dentro del grupo | 290 | **1.266** | 661,6 | **0,001** | **45** | 62 / 14,5 |
| D3b PGx, grupos vecinos idénticos | dentro del grupo | 290 | 46 | 24,1 | 0,001 | 0 | 5 / 14,5 |
| D3c PROP, grupos vecinos proporcionales | dentro del grupo | 260 | 3 | 0,34 | 0,001 | 0 | 1 / 13 |
| D4 ECO, grupos con gemelo en la ficha | dentro del grupo | 350 | 104 | 58,8 | 0,001 | 0 | 5 / 17,5 |

Nulos secundarios (barajado de cuerdas, N1): CPR 394 / 319,9 (p = 0,001, 15 fichas BH); BAL 237,9 / 257,1 (p = 1,0); PGm 1.266 / 460,3 (61 fichas BH); PGx 46 / 8,2 (6 fichas BH); PROP 3 / 0,04; ECO 104 / 22,8. Descriptor PG1 (grupos de una cuerda vecinos e iguales, como el cierre del modelo): 15 / 15,2, p = 0,57, en 83 fichas.

Sensibilidad de D2 (42 fichas que no pierden cuerdas al filtrar): BAL 27,3 / 27,4 (p = 0,55), PS 24,0 / 24,8 (p = 0,75), PT −40,4 / −32,0 (p = 1,0). Mismo signo.

### Lectura, prueba por prueba

- **D1, negativo.** Con el barajado de la casa parece positivo (394 frente a 320), pero ese exceso es lo ya conocido en v9: valores repetidos y color ligado al grupo. Al dejar los valores en su sitio y solo desplazar la secuencia de colores, desaparece (394 frente a 416). La pareja W / W:KB que abre y cierra el modelo no es un recurso extendido en el corpus con esta regla.
- **D2, negativo en las tres medidas.** Además, el real queda por debajo del orden aleatorio de grupos (p de cola derecha 0,999). Lectura posterior, no registrada: el orden de los grupos tiene tendencia (grupos parecidos van juntos), así que cortar por el centro separa bloques distintos. Es lo contrario de dos mitades paralelas.
- **D3a, positivo.** 45 fichas de 45 quipus distintos pasan BH. Por procedencia: sin procedencia 9, Pachacamac 9, Incahuasi 7, Huacho 4, Ica 4, Santa 2 y diez sitios con 1.
- **D3b, D3c y D4, positivos solo en agregado.** Superan el umbral, pero ninguna ficha pasa BH y los conteos son pequeños. PROP son 3 parejas en 2 quipus (QU0027 y QU0098): anécdota, no patrón.

## Control: el modelo de Huánuco

| Prueba | Modelo | Modelo bajo el nulo | p |
|---|---|---|---|
| D1 CPR (desfase) | 2 | 1,7 | 0,67 |
| D1 CPR (barajado de cuerdas) | 2 | 0,34 | 0,16 |
| D2a BAL | 0,75 | 0,88 | 0,95 |
| D2b PS | 0 | 0,09 | 1,0 |
| D2c PT | −0,78 | −0,51 | 1,0 |
| D3, D4 | no aplicable: no hay grupos vecinos del mismo tamaño >= 2 | | |
| PG1 (500 / 500) | 1 | 0,19 | 0,19 |

**El modelo no supera ninguna prueba.** Sus dos bloques no son contiguos (estatal = cuerdas 1-6 más la 25; local = 7-21 más la 26), sus grupos no tienen los mismos tamaños y sus dos parejas W / W:KB son solo dos casos en 26 cuerdas. La dualidad del modelo se ve con el texto de las visitas al lado; con valor, color y grupo no se distingue del azar. Es la advertencia principal de esta línea: buscamos en el corpus una forma más regular que la del propio modelo.

## Controles posteriores sobre D3a (añadidos después de ver los resultados)

Etiqueta: **posterior**. Responden a tres objeciones previstas en el pre-registro.

| Control posterior | Real | Azar | p |
|---|---|---|---|
| P1. Barajar grupos enteros entre los de su mismo tamaño (conserva el orden interno de cada grupo) | 1.266 | 908,2 | 0,001 |
| P3. Solo parejas con los dos grupos no monótonos (413 de 1.891), nulo dentro del grupo | 384 | 187,6 | 0,001 |
| P2. Paridad: las coincidencias se concentran en parejas 1-2, 3-4, 5-6 | 368 | 390,8 | 0,85 |

- **Convención de orden.** Si cada grupo se ordena de mayor a menor, las coincidencias son 1.208, casi las 1.266 reales. La mayor parte del positivo de D3a es compatible con «contenido parecido y valores ordenados». El resto sobrevive: en las parejas donde ningún grupo es monótono, las coincidencias doblan al azar (P3), y la vecindad importa más allá del tamaño (P1).
- **Dos o muchos.** No hay señal de paridad (P2), y 21 de las 46 parejas idénticas están en rachas de tres o más grupos. Es una plantilla que se repite en serie, no un emparejamiento de dos en dos.
- De las 45 fichas, 22 superan P1 con p < 0,05, 21 superan P3 (de 24 que tienen parejas no monótonas) y 11 superan las dos.

## Quipus

La regla registrada de ranking empata: las 45 fichas tienen un solo estadístico con q < 0,05 y casi todas el p mínimo. El desempate es **posterior**: superar P1 y P3, y después el tamaño del efecto en P3.

| Quipu | Procedencia | PGm real / azar | P1 real / azar | P3 real / azar | Idénticas |
|---|---|---|---|---|---|
| **QU0120** | Ica | 85 / 32,9 | 85 / 28,3 | 37 / 11,8 | 3 |
| **QU0161** | Ocucaje | 28 / 7,5 | 28 / 9,0 | 27 / 6,9 | 3 (en racha) |
| **QU0342** | Paracas | 17 / 4,4 | 17 / 10,9 | 12 / 3,1 | 0 |

Siguen QU0187 (Pachacamac), QU0488 (Incahuasi), QU0267 (sin procedencia), QU0422 y QU0431 (Pachacamac), QU0270 (Pueblo Libre, Lima), QU0421 (Santa Clara, Nazca) y QU0219 (sin procedencia). QU0098 (Huacho) tiene el mayor número de parejas idénticas (6 frente a 0,5) y una de las tres proporcionales, pero no supera P1.

## Punto débil de cada resultado

- **D1.** El desfase circular tiene poca resolución en fichas cortas y es conservador si el color es periódico. Un revisor diría que un nulo tan estricto no puede ver una señal de dos parejas por quipu. Es cierto: lo que se descarta es un recurso frecuente, no un caso aislado como el del modelo.
- **D2.** Solo se probaron fronteras centrales y alineación en paralelo desde el inicio de cada mitad. No se probó la simetría en espejo ni bloques intercalados, que es como está hecho el modelo. Además se quitaron las cuerdas sin valor; solo 42 fichas quedan intactas.
- **D3a.** Un revisor hostil diría: «han redescubierto que los quipus tienen formato». Tiene razón en lo esencial. Grupos vecinos con la misma plantilla es periodicidad, emparentada con C1 de H4 (los grupos vecinos repiten el orden de colores) y con REP de v9. Lo nuevo es que ocurre en los valores, posición por posición, y que resiste el control de orden.
- **D3b, D3c y D4.** Conteos pequeños y ninguna ficha tras BH. No sostienen nada por sí solos.
- **General.** Ocho estadísticos, tres controles posteriores y un desempate posterior sobre un corpus sin mitad guardada. El positivo de D3a necesitaría replicarse con la partición descubrimiento / confirmación para contar como confirmado.

## Veredicto

No hay evidencia de organización dual (dos mitades, parejas de contraste) en el corpus con valor, color y grupo de las cuerdas colgantes de nivel 1; hay evidencia de formato en serie. Sirve para leer quipus en un sentido modesto: dice que en unos 45 quipus la posición dentro del grupo es una columna con significado estable, y señala dónde mirar. No dice qué significa cada columna.

## Reproducir

```
python -I scripts/lab_dualidad.py selftest data/raw/huanuco-QU10001.csv
python -I scripts/lab_dualidad.py data/extracted/sqlite/quipus_hackathon.sqlite data/raw/huanuco-QU10001.csv reports/private/lab/dualidad.json
python -I scripts/lab_dualidad.py data/extracted/sqlite/quipus_hackathon.sqlite data/raw/huanuco-QU10001.csv reports/private/lab/dualidad_posterior.json --posterior
```
