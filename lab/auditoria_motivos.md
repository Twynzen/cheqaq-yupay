# Auditoría adversarial: AABB / ABAB / ABBA

Implementación independiente (`scripts/lab_auditoria_motivos.py`, semilla 7731, B = 999; salida en
`reports/private/lab/auditoria_motivos.json`). 425 fichas, 425 quipus distintos, 8 962 ventanas válidas.
Solo agregados y códigos de quipu.

## Veredicto

La asimetría existe frente al barajado dentro del grupo, pero es un resultado de **ventanas**, sostenido por
**tres quipus y tres procedencias**. Contado por quipu, ni AABB ni ABAB superan al azar. El déficit de ABBA es débil
y desaparece con un nulo que respeta las repeticiones adyacentes. La comparación con Huánuco no aporta evidencia.

## Por punto

| # | Prueba | Resultado | ¿Sobrevive? |
|---|---|---|---|
| 1 | Reproducción propia, otra semilla | AABB 114 / 65,6; ABAB 102 / 65,8; ABBA 51 / 65,6; Abbb 133 / 100,4; bbbA 137 / 100,3; AAAA 368 / 272,4 | Sí, idéntico |
| 2 | `perm_within` | Biyección, conserva grupo, sin grupo fijas, 24/24 permutaciones equiprobables (chi2 31,5 < 49,7). Solo 2 grupos partidos de 6 038 y 6 cuerdas sin grupo; barajar por tramo contiguo da lo mismo | Sí, sin bug |
| 3 | Solapes y concentración | Ver abajo | **No** para ABAB; a medias para AABB |
| 4 | Asimetría directa | AABB+ABAB-2·ABBA = 114 frente a 0,1 (p = 0,001); sintético i.i.d. da 1:1:1 | Sí frente a este nulo; **no** frente al nulo de rachas |
| 5 | Orden | Solo 15 de 114 AABB caen en tramos monótonos (172 de 3 572 tramos). Sin ellos: AABB 99 / 60,1, ABAB 102 / 60,4 (p = 0,001) | Sí: el orden no lo explica |
| 6 | Color | ABAB: 13 de 102 con colores alternos, 47 en un solo color. Barajando dentro de grupo x color: ABAB 102 / 72,4 (p = 0,002), AABB 114 / 76,9 | Sí: el color no lo explica |
| 7 | Procedencia | Ver abajo | **No** como regla general |
| 8 | Otros | Ver abajo | Varias objeciones abiertas |

### 3. Concentración

| | Ventanas | Pasajes sin solape | Tramos con >= 1 | Fichas con >= 1 | Cuota de las 3 fichas mayores | Recortado (sin las 3 mayores, real y azar por igual) |
|---|---|---|---|---|---|---|
| AABB | 114 / 65,6 (p 0,001) | 101 / 58,6 (p 0,001) | 90 / 57,2 (p 0,001) | 48 / 42,7 (**p 0,16**) | 40 % (QU0413 solo: 35 ventanas) | 68 / 52,5 (p 0,021) |
| ABAB | 102 / 65,8 (p 0,001) | 61 / 51,9 (**p 0,10**) | 58 / 50,7 (**p 0,15**) | 43 / 39,2 (**p 0,25**) | 44 % (QU0107: 22; QU0138: 17) | 57 / 51,5 (**p 0,27**) |
| ABBA | 51 / 65,6 (p inf 0,023) | 48 / 61,9 (p inf 0,022) | 46 / 60,0 (p inf 0,017) | 36 / 43,8 (p inf 0,06) | 24 % | 39 / 52,9 (p inf 0,02) |

- El exceso de ABAB es un efecto de solape: 3 pasajes periódicos de 8 o más cuerdas (máximo 15) generan decenas de ventanas.
  Contado por pasaje, tramo o ficha no hay exceso.
- El exceso de AABB aguanta por pasaje y por tramo, pero un solo quipu (QU0413) aporta 35 de 114 ventanas; por ficha no hay exceso.
- La asimetría combinada por fichas (fichas con AABB + con ABAB - 2 con ABBA) es 19 frente a -5,7, p = 0,017: sobrevive, modesta.

### 4. Nulo de rachas

Reordenando rachas de valores iguales dentro del tramo (se conserva cuántas cuerdas vecinas repiten valor):
AABB 114 frente a 178,4 (por debajo), ABAB 102 frente a 21,7 (x4,7; fichas con >= 1: 43 frente a 16,3), ABBA 51 frente a 51,4 (p = 0,56).
Con este nulo el espejo no se evita y las parejas juntas no se prefieren. La lectura de «tres órdenes» depende del nulo elegido.

### 7. Procedencia

- AABB: Huaca Pérez (3 fichas) 35 frente a 3,3. Es QU0413. En el resto: sin procedencia 26 / 20,2 (p 0,12), Pachacamac 7 / 6,5, Ica 10 / 7,3.
- ABAB: Pachacamac 29 / 6,3 (p 0,001) e Ica 19 / 7,4 (p 0,004) concentran casi todo el exceso; sin procedencia 24 / 20,3 (p 0,26).
- ABBA: ninguna procedencia muestra déficit significativo por sí sola (Leymebamba 1 / 5,0 es la más marcada).
- Incahuasi: 8 AABB, 0 ABAB. Armatambo: 6 AABB, 0 ABAB, 5 ABBA. No hay un patrón común.

### 8. Otras objeciones

- **Huánuco no discrimina.** 389 de 425 fichas (92 %) no tienen ningún ABBA; por azar serían 381. Perfil «>= 1 AABB, >= 1 ABAB, 0 ABBA»:
  7 fichas frente a 4,4 por azar (p = 0,14). Un AABB y un ABAB en un solo objeto son n = 1 cada uno.
- **AABB y ABAB no van juntos.** Fichas con ambos: 12 frente a 15,3 por azar. Son quipus distintos, no una gramática compartida.
- **Lectura posterior.** ABBA entró como señuelo; convertir su p = 0,99 en hallazgo es post hoc. Bilateral p = 0,046; con 6 motivos el umbral es 0,008.
- **Los señuelos ganan igual.** bbbA (x1,37) y AAAA (x1,35) superan al azar tanto como los motivos del modelo: lo que se mide es
  que los valores vecinos se repiten, no un parecido específico con Huánuco.
- **Valores pequeños.** Entre 55 % y 66 % de las ventanas tienen valor máximo <= 9.
- **Sin procedencia:** 142 de 425 fichas; no se puede descartar que varias vengan del mismo hallazgo.
- No hay fichas duplicadas de un mismo quipu.

## Frases

**Se puede decir:** «En 8 962 ventanas de cuatro cuerdas, las dos parejas aparecen juntas (114) o alternadas (102) más que en espejo (51);
barajando dentro del grupo se esperan unas 66 de cada una (p = 0,001 para la asimetría). El efecto está concentrado: un quipu de Huaca Pérez
aporta un tercio de las parejas juntas, y dos quipus de Pachacamac e Ica, cuatro de cada diez alternancias. Contado por quipu, la diferencia es
pequeña (48 y 43 quipus frente a 36). El modelo de Huánuco tiene una de cada y ningún espejo, igual que el 92 % del corpus.»

**No se debe decir:** «Cuando un quipu tiene dos parejas de valores las ordena juntas o alternadas y evita el espejo, como el modelo de Huánuco.»
No es una regla de los quipus (por quipu no hay exceso, p = 0,16 y 0,25), el espejo no se «evita» (p bilateral 0,046, nulo con rachas 0,56)
y Huánuco no lo confirma.
