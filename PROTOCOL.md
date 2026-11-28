# PROTOCOL — v1 (pre-registro, congelado antes de ver la partición de confirmación)

Fecha de congelación: 2026-11-27, viernes por la noche (hora de Colombia). Cualquier cambio posterior se registra como v2 en `DECISIONS.md`, con su motivo; v1 no se borra.

## Pregunta (nivel 3: regularidad frente a coincidencia)
Las relaciones de «cuerda suma» que se observan en los khipus del corpus, ¿superan lo que produce **la misma búsqueda** sobre khipus nulos que conservan exactamente los valores, los vacíos y la estructura?

- **H0:** dado el multiconjunto de valores de cada ficha (y de cada grupo, en N2), el orden observado no produce más cuerdas suma que un orden intercambiable.
- **H1:** el orden observado produce más cuerdas suma que el nulo.

## Unidad
La unidad es la ficha `(codigo_qu, codigo_kh)`. Nunca se concatenan fichas KH. Solo entran cuerdas colgantes de nivel 1, ordenadas por `posicion` y `cuerda_uid`. Una ficha es evaluable si tiene al menos 5 valores completos.

## Datos ausentes
`valor` vacío se trata como desconocido, no como cero. Una ventana que contenga un desconocido no es evaluable.

**Sensibilidad S1**, declarada aparte: `sin_nudos_registrados` se trata como 0. Nunca es el resultado principal.

## Familia de relaciones F1 (búsqueda completa, la misma en reales y en nulos)
La cuerda i es una cuerda suma si `v[i]` es igual a la suma de un bloque contiguo de L cuerdas inmediatamente antes o inmediatamente después de ella, con 2 ≤ L ≤ 12. La tolerancia es 0 (coincidencia exacta).

Sensibilidades declaradas: L máximo ∈ {6, 20} y tolerancia ∈ {1}.

## Estadístico
- `S` = número de cuerdas suma de la ficha.
- `p` por ficha = (k+1)/(B+1), donde k es el número de réplicas nulas con S ≥ S_obs y B = 999.
- La corrección por comparaciones múltiples se hace con Benjamini–Hochberg, q = 0,05, sobre las fichas evaluables de cada partición.
- Agregados: fracción de fichas con al menos una cuerda suma (observada frente a nula); exceso total = ΣS_obs − ΣE[S_nulo], con IC 95 % por bootstrap sobre fichas; número de fichas significativas tras BH.

## Modelos nulos
- **N1**: permutación de valores conocidos dentro de la ficha. Conserva el multiconjunto de valores y las posiciones de los vacíos.
- **N2**: permutación dentro de cada grupo resuelto (conserva la magnitud de cada grupo); las cuerdas sin grupo se permutan entre sí. Es el nulo más exigente para las sumas dentro de un grupo.

## Partición
Se divide por `grupo_particion` (582 familias, una QU cada una). La partición es aleatoria 50/50 con semilla 20261127, en `scripts/split.py`.

- **Descubrimiento:** se usa para el piloto, el benchmark y para ajustar únicamente los aspectos de ingeniería.
- **Confirmación:** se ejecuta **una sola vez** con este protocolo.

## Hipótesis auxiliar A1 (color, H4/H9)
Entre las relaciones observadas, la fracción cuyo bloque sumado es homogéneo en color, o cuya cuerda suma tiene un color distinto de sus vecinas, ¿es mayor que la de las relaciones que encuentra la misma búsqueda en réplicas N1, con los colores fijos? El p se calcula por permutación, como (k+1)/(B+1).

## Controles
- **Positivo sintético:** se plantan cuerdas suma en réplicas N1 y se mide la potencia de detección.
- **Negativo:** réplicas N1 analizadas como si fueran reales; la tasa de rechazo debe quedar cerca de 5 %.
- **Documental:** QU10001, modelo de Huánuco, verificado (2.000 / 1.880). Es una reconstrucción moderna y no cuenta como evidencia arqueológica.

## Reglas de parada e interpretación
Si el exceso no es significativo en confirmación, se reporta como resultado negativo. La significancia estadística no se interpreta como significado histórico: solo indica que el orden aritmético no es atribuible al azar intercambiable.

## v2 — Familias F2, registradas antes de ejecutarlas (viernes ~20:45)
El motivo es que el piloto F1 en descubrimiento no mostró exceso. Como las sumas clásicas de los Ascher son sobre todo relaciones entre grupos, se añaden dos familias. F1 se mantiene sin cambios.

- **F2a**: una cuerda i, fuera del grupo G, cumple v[i] = suma(G), con |G| ≥ 2 y G completamente conocido. El estadístico es el número de esas cuerdas.
- **F2b**: un grupo A de tamaño m ≥ 2 cumple A_j = B_j + C_j para todo j, siendo B y C otros dos grupos distintos de tamaño m. El estadístico es el número de esos grupos A.
- Los grupos son los `grupo_uid` resueltos; los no resueltos se ignoran.
- Nulos N1 y N2, B = 999, p = (k+1)/(B+1), corrección BH q = 0,05, igual que en v1.
- Ambas familias se evalúan en confirmación una sola vez, junto con F1. El resultado principal es el conjunto {F1, F2a, F2b} × N1, con Bonferroni ×3 sobre los tests agregados.

## v3 — Relaciones no triviales (viernes ~21:10, antes de confirmación)
El motivo es que, bajo S1 (vacío = 0), aparecen relaciones triviales como x = x + 0 o 0 = 0 + 0. Esas relaciones se agrupan donde se agrupan los vacíos y podrían inflar el exceso. Desde v3 se exige:

- **F1:** el bloque sumado tiene al menos 2 sumandos mayores que 0.
- **F2a:** el grupo tiene al menos 2 valores mayores que 0.
- **F2b:** A, B y C tienen suma mayor que 0.

En el análisis principal (sin ceros, todos los valores ≥ 1) estas condiciones no cambian nada. Solo afectan a S1. B por ficha = 9.999, para que BH pueda detectar algo, ya que con B = 199 el p mínimo es 0,005.

## v4 — Familia KFG: réplica del Khipu Field Guide (viernes ~21:40, antes de confirmación)
Es la definición operativa publicada para las sumas colgante-colgante, verificada en khipufieldguide.com por la revisión T1:

- las cuerdas de valor 0 se eliminan, porque las ventanas las saltan;
- al menos 3 sumandos contiguos;
- valor suma ≥ 11;
- ventana de hasta 250 cuerdas;
- coincidencia exacta.

La familia KFG se ejecuta siempre con S1 (vacío = 0), que es la convención del KFG; no se presenta como análisis bajo nuestra política S0. Su nulo N1 permuta los valores no nulos conocidos dentro de la secuencia comprimida.

El objetivo es comparar la cifra publicada (70,9 % de khipus con alguna relación según KFG; 74 % según Medrano y Khosla) con la cifra que produce la misma búsqueda en khipus nulos. Se evalúa en confirmación una sola vez, como test principal número 4 (Bonferroni ×4).
