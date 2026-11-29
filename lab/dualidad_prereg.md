# Pre-registro: línea DUALIDAD

Escrito el sábado 28 nov 2026, **antes** de correr nada sobre el corpus. Solo se usó el modelo público de Huánuco (QU10001) y datos sintéticos para diseñar y depurar. Es post hoc respecto de PROTOCOL v1–v10 y exploratorio: se corre una sola vez sobre todas las fichas.

## Pregunta

¿La estructura dual del modelo de Huánuco (parejas de igual valor en dos colores que se repiten, dos bloques paralelos, grupos emparejados) aparece en los quipus arqueológicos por encima del azar?

## Datos y reglas comunes

- Unidad: la ficha (QU, KH). Nunca se concatenan fichas. Carga solo con `src/quipu/data.py`.
- Elegibilidad base: `n_known >= 10` y al menos 2 grupos resueltos (igual que v9 y v10). Cada prueba añade su propio requisito.
- Valor desconocido = NaN, nunca cero. El color es una etiqueta opaca; no se le asigna significado.
- Grupos: en orden de primera aparición. «Consecutivos» = consecutivos en ese orden.
- B = 999, p = (k + 1) / (B + 1) con k = barajados con estadístico >= el real (los empates cuentan en contra). Semilla 20261130.
- Agregado: suma del estadístico sobre las fichas elegibles, fila a fila de barajado (como en v9).
- Por ficha: Benjamini-Hochberg q = 0,05 sobre todas las fichas elegibles de la prueba (incluidas las que no pueden variar, con p = 1).

## Nulos

- **N1** (el de la casa): se barajan cuerdas completas (valor y color) dentro de la ficha, grupos fijos.
- **NS** (desfase): los valores quedan en su sitio y la secuencia de colores se desplaza circularmente un número aleatorio de posiciones (0 a n − 1, incluido el desfase nulo). Conserva la autocorrelación de valores (parejas iguales) y la de colores (series); solo rompe la alineación valor–color.
- **NW** (dentro del grupo): se barajan las cuerdas dentro de cada grupo. Conserva el contenido de cada grupo; solo rompe el orden interno.
- **NG** (orden de grupos): se baraja el orden de los grupos completos. Conserva cada grupo intacto; solo rompe la secuencia de grupos.

## Pruebas (8 estadísticos, cada uno con un nulo primario)

**D1. Parejas de contraste recurrentes (CPR). Nulo primario: NS. Secundario: N1.**
Pareja de contraste = dos cuerdas vecinas (sin exigir mismo grupo), ambas con valor conocido > 0 e igual, ambas con color, colores distintos. Su tipo es el par ordenado de colores. CPR = número de parejas de contraste cuyo tipo aparece al menos 2 veces en la ficha. Elegibilidad: base.
N1 está contaminado por lo que ya se sabe (valores repetidos y color ligado al grupo, v9), por eso el primario es NS.

**D2. Mitades paralelas.** Se quitan las cuerdas sin valor conocido o sin grupo resuelto (limitación declarada: los totales son los de las cuerdas legibles). Cada grupo k tiene tamaño m_k y total t_k. Elegibilidad: G >= 4 grupos. Fronteras candidatas: solo las centrales, b de ceil(G/3) a floor(2G/3), con mitad A = grupos 1..b y B = b+1..G. Se toma **la mejor frontera tanto en el real como en cada barajado** (corrige el barrido). L = min(b, G − b); se alinea el grupo k de A con el grupo k de B (k = 1..L, desde el inicio de cada mitad).
- **D2a BAL** = máx_b mín(T_A, T_B) / máx(T_A, T_B). Primario NG; secundario N1.
- **D2b PS** = máx_b (fracción de parejas alineadas con igual tamaño). Primario NG.
- **D2c PT** = máx_b de −media_k |ln((t_Ak + 1) / (t_Bk + 1))|. Primario NG.
Sensibilidad declarada: repetir los agregados solo con las fichas que no pierden ninguna cuerda al filtrar.

**D3. Grupos emparejados.** Parejas de grupos consecutivos del mismo tamaño m >= 2, comparados cuerda a cuerda (posición j con posición j). Solo cuentan valores conocidos > 0. Elegibilidad: al menos una pareja así.
- **D3a PGm** = número de posiciones con igual valor, sumado sobre todas las parejas. Primario NW; secundario N1.
- **D3b PGx** = número de parejas idénticas en todas sus posiciones. Primario NW; secundario N1.
- **D3c PROP** (m >= 3) = número de parejas donde B_j / A_j es la misma constante distinta de 1 en todas las posiciones y A no es constante. Primario NW; secundario N1.
- Descriptor PG1 (fuera de la familia, solo N1): grupos consecutivos de una sola cuerda con igual valor, como el cierre 500 / 500 del modelo.

**D4. Eco de grupos (ECO). Primario NW; secundario N1.**
Número de grupos (m >= 2, todos los valores conocidos > 0, no constantes) que tienen al menos un gemelo idéntico cuerda a cuerda en cualquier otro lugar de la ficha (no hace falta que sea vecino). Elegibilidad: al menos dos grupos del mismo tamaño m >= 2. Generaliza D3b a bloques paralelos no contiguos, que es como el modelo intercala sus dos bloques.

## Qué cuenta como positivo

- **Agregado:** p primario < 0,05 / 8 = 0,00625 (Bonferroni sobre los 8 estadísticos). Con p entre 0,00625 y 0,05 se informa como «sugerente, no supera la corrección».
- **Por ficha:** al menos una ficha con q < 0,05 bajo el nulo primario. Se informa además cuántas tienen p < 0,05 frente a las esperadas (5 %).
- Un positivo solo bajo el nulo secundario N1 se informa como «compatible con lo ya conocido (v9), no es evidencia nueva de dualidad».
- **Ranking de quipus:** número de estadísticos de la familia con q < 0,05 bajo su nulo primario; desempate por el menor p primario mínimo; un quipu cuenta una vez (su mejor ficha).

## Control: el modelo

Cada regla se aplica al modelo con sus 7 grupos (1-2, 3-6, 7-12, 13-21, 22-24, 25, 26). Antes de mirar el corpus se sabe, por construcción:
- D1: el modelo tiene 3 parejas de contraste; dos son del tipo (W, W:KB) y la tercera es de otro tipo: CPR = 2.
- D2: los dos bloques del modelo **no son contiguos** (estatal = 1-6 + 25; local = 7-21 + 26) y sus tamaños de grupo no coinciden. No se espera que el modelo pase D2; se dirá tal cual.
- D3 y D4: el modelo no tiene grupos consecutivos del mismo tamaño >= 2; D3 y D4 valen 0. Solo PG1 = 1 (500 / 500).
Es decir: de las cuatro pruebas, el modelo solo puede mostrar D1 y el descriptor PG1. D2–D4 prueban una dualidad más fuerte (bloques paralelos) que el propio modelo no exhibe en su forma literal.

## Debilidades previstas

- D1: NS tiene poca resolución en fichas cortas (n − 1 desfases distintos).
- D2: NG necesita muchos grupos; con G = 4 el p mínimo por ficha es alto. La potencia está en el agregado.
- D3 y D4 bajo NW: si los grupos están ordenados por una convención (por ejemplo, de mayor a menor), dos grupos con el mismo contenido salen idénticos sin que haya «dualidad». Un positivo aquí dice «mismo contenido, mismo orden», no «dos mitades».
- Ninguna prueba distingue dualidad (dos) de repetición periódica (tres o más). Si sale positivo, se medirá aparte y se etiquetará como posterior.

Cualquier análisis añadido después de ver los resultados se etiqueta «posterior».

## Enmiendas hechas antes de tocar el corpus (prueba con el modelo y con sintéticos)

1. NS incluye el desfase 0. Con el desfase excluido, una ficha corta tiene solo n − 1 desfases distintos y el p muestreado bajaba a 0,001 en datos sintéticos sin señal (3 de 120 fichas pasaban BH). Con el desfase 0 incluido, el p por ficha no puede bajar de aproximadamente 1 / n.
2. El borrador decía que el modelo tiene 2 parejas de contraste; tiene 3 (CPR = 2 no cambia).
3. Calibración en sintéticos sin señal (120 fichas, 4 semillas): ningún estadístico primario pasa BH y los p agregados se reparten sin sesgo. En sintéticos con mitades idénticas plantadas salen positivos CPR, BAL, PS, PT y ECO; con grupos proporcionales plantados sale PROP.
