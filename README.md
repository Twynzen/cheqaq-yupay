# Ch'eqaq Yupay: ¿patrón o azar?

Hackatón QUIPU, 27–29 nov 2026. Equipo: Daniel Castiblanco y John Fallas.

*Ch'eqaq yupay*: «cuenta de la verdad» en quechua (grafía revisada en la mentoría del 28 nov).

**Pregunta (nivel 3: regularidad frente a coincidencia).** ¿Qué rasgos del modelo de Huánuco aparecen en los quipus arqueológicos más de lo que daría el azar? La literatura reporta «relaciones de suma» en el 71–74 % de los quipus. ¿Cuántas superan lo que produce la misma búsqueda sobre quipus con los valores barajados?

## Resultado en cinco líneas
0. **Modelo de Huánuco.** Su estructura (valores repetidos dentro del grupo, subtotales redondos, color ligado a los grupos) supera su propio barajado, y 176 de 425 fichas evaluables del corpus también (BH, q < 0,05). Cinco candidatos tienen los tres componentes: QU0492, QU0333, QU0461, QU0308 y QU0453. El corpus es mucho menos decimal que el modelo (12,5 % frente a 96 %). Los motivos del modelo (parejas juntas, alternancia) superan el azar por ventanas, pero una auditoría mostró que el exceso se concentra en pocos quipus (QU0413, QU0107, QU0138, QU0333) y no es una regla del corpus. Seis intentos de pasar a una lectura cuerda a cuerda (carpeta `lab/`) dieron negativo en lo esencial: el parecido es de ladrillos, no de frase.
1. Con cuerdas colgantes de nivel 1, las sumas no superan el azar: 33,5 % de quipus reales con sumas frente a 30,6 % de barajados (confirmación).
2. La aritmética intencional se concentra en un archivo, **Incahuasi** (Cañete): 56 sumas frente a 7,5 esperadas. Fisher p = 2,9 × 10⁻⁴ en confirmación y 2 × 10⁻⁶ en descubrimiento. El método no usa la procedencia.
3. En Incahuasi la primera cuerda del grupo es la suma de las demás en 41 grupos de confirmación, frente a 1,7 con un nulo que conserva «el mayor primero». Coincide con la fórmula de Urton y Chu (2019). Casi todos los grupos están en 3 quipus.
4. En cerca de la mitad de los quipus comparables, color y posición forman una tabla: los grupos vecinos repiten el orden de colores el 42,9 % de las veces frente al 6,5 % del azar.

El detalle, con lo que no se sostuvo y lo que corrigió la auditoría adversarial (§5), está en `RESULTADOS.md`.

## Documentos
| Archivo | Contenido |
|---|---|
| `RESULTADOS.md` | Modelo de Huánuco (§0), hallazgos confirmados, resultados no concluyentes, candidatos, qué se afirma y qué no |
| `RESUMEN.md` | Versión para público general |
| `PROTOCOL.md` | Protocolo v1–v10 (v8, v9 y v10 son post hoc y se declaran); cada versión tiene commit anterior a su ejecución |
| `DECISIONES.md` | Cuaderno de decisiones, cada una marcada antes o después de ver datos |
| `ENCUADRE.md` | Marco etnohistórico y citas verificadas |
| `AI_USAGE.md` | Declaración de uso de IA |
| `ESTADO.md` | Estado del trabajo y resultados de descubrimiento |

## Simulador
`tool/simulador.html` es una página autónoma: se abre con doble clic, sin servidor. Dibuja el modelo de Huánuco con sus nudos y, debajo, otro quipu para compararlo: un control barajado, dos ejemplos sintéticos o un quipu cargado desde un CSV. La tabla da cada rasgo real frente a 999 barajados, con las mismas reglas que `scripts/huanuco.py` y `scripts/motivos.py`.

- Se puede cargar un quipu en cada uno de los dos lugares, así que también compara dos quipus entre sí o una transcripción con un quipu.
- Hay dos barajados: de todo el quipu (el de `PROTOCOL.md` v9 y v10) y solo dentro de cada grupo, que es más estricto. Con el estricto, los valores repetidos del propio modelo dejan de superar el azar (9 frente a 8,0); la página lo muestra tal cual.
- La página define cada rasgo y dice qué no mide: subsidiarias, tipo de nudo y torsión.
- La página solo incluye el modelo, que es público, y datos inventados. No incluye el corpus.
- Para ver un quipu del corpus: `python -I scripts/exportar_ficha.py data/extracted/sqlite/quipus_hackathon.sqlite QU0333` escribe `reports/private/fichas/QU0333.csv` (fuera de git); después, «Cargar un quipu (CSV)» en la página. El archivo se lee en el navegador y no sale del equipo.

## Uso del corpus
- **Versión:** corpus oficial de la hackatón, versión 2026-11-22 (derivado del Open Khipu Repository 2.1.0), en SQLite.
- **Campos usados:** de la vista `reto_color_valor_posicion`: `codigo_qu`, `codigo_kh`, `posicion`, `cuerda_uid`, `valor`, `estado_valor`, `color`, `estado_color`, `grupo_uid` y `grupo_particion`. De `quipus`: `procedencia`, solo para resumir resultados por sitio, nunca dentro de las pruebas. De `catalogo_colores`: `r`, `g`, `b`, solo para dibujar la demo.
- **Qué hicimos con ellos:** las tres variables sugeridas por la organización. Con el **valor** buscamos sumas; con la **posición** definimos vecindad y grupos; con el **color** medimos límites de grupo y orden repetido. Cada búsqueda se compara con la misma búsqueda sobre copias barajadas del mismo quipu.
- **Qué no hicimos:** una cuerda sin nudos no se cuenta como cero (salvo en un análisis de sensibilidad declarado). No se concatenan fichas KH distintas. No se usan datos externos.
- **El corpus no está en este repositorio.** `data/` y `reports/private/` están fuera de git. Aquí solo hay código, protocolo y conteos agregados.

## Uso de IA
Usamos Claude (Anthropic) mediante Claude Code para escribir el protocolo, el código, las pruebas, los análisis y la redacción, y para una auditoría adversarial del propio trabajo. Las personas dirigieron, decidieron y revisaron. El detalle está en `AI_USAGE.md`.

## Demo
```
python -I scripts/demo_view.py DB QU0488 QU0041 QU0489
```
Genera `reports/private/demo.html`: dibuja cada quipu con su valor, posición y color, marca en rojo las cuerdas suma y permite barajarlo 999 veces en el navegador para comparar con el azar. El archivo contiene valores del corpus y no se publica.

## Método
- **Unidad:** ficha (`codigo_qu`, `codigo_kh`). Partición 50/50 por familia de duplicados en descubrimiento y confirmación (`scripts/split.py`, semilla 20261127). La confirmación se ejecutó una sola vez.
- **Búsquedas:** F1 (cuerda = suma de 2 a 12 vecinas), F2a (cuerda = total de otro grupo), F2b (grupo = grupo + grupo), aproximación KFG, F3 (entre quipus del mismo sitio).
- **Nulos:** N1 baraja los valores conocidos dentro de la ficha; N2, dentro de cada grupo. Sobre cada réplica se repite la búsqueda completa. p = (k+1)/(B+1) con B = 999.
- **Multiplicidad:** Benjamini–Hochberg con q = 0,05 por familia; IC por bootstrap sobre fichas.
- **Color y estructura (v5–v6):** A1, A2, P1, C1, C2, T1, R1, definidas en `PROTOCOL.md`.
- **Controles:** sumas plantadas en quipus sintéticos y control negativo (`scripts/controls.py`).

## Reproducir
Requiere Python 3.12, `numpy` y `pytest` (probado con numpy 1.26.4). El corpus del reto no se redistribuye: debe colocarse en `data/extracted/sqlite/quipus_hackathon.sqlite`.

```
python -I -m pytest -q tests                      # 24 pruebas
python -I scripts/split.py DB data/split.json     # partición por grupo_particion
python -I scripts/run_family.py DB data/split.json confirmation N1 OUT.json --family F1
python -I scripts/run_color.py  DB data/split.json confirmation OUT.json
python -I scripts/run_v6.py     DB data/split.json confirmation OUT.json
python -I scripts/run_f3.py     DB OUT.json
python -I scripts/summarize_confirm.py DB conf    # tablas de RESULTADOS.md
python -I scripts/audit_p1.py   DB data/split.json                # nulo estricto de H3 (post hoc)
python -I scripts/reproduce.py                    # relanza todo y compara con lo guardado
```

Las salidas van a `reports/private/` (fuera de git): solo conteos agregados por ficha, sin valores de cuerdas.

## Límites
- El reto solo trae cuerdas de nivel 1; no hay subsidiarias ni cuerdas superiores.
- La potencia para detectar una sola suma en un quipu es del 18–19 %.
- El registro de la hipótesis de Incahuasi y la primera corrida de confirmación están separados por segundos en git (`RESULTADOS.md` §5).
- Los umbrales de la aproximación KFG no tienen fuente publicada verificada.
- La estadística señala dónde hay estructura, no qué se contaba.

## Licencia
MIT (ver `LICENSE`). El corpus tiene sus propias condiciones y no forma parte de este repositorio.
