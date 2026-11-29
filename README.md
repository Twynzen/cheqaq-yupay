# Ch'eqaq Yupay: ¿patrón o azar?

Hackatón QUIPU, 27–29 de noviembre de 2026. Equipo: Daniel Castiblanco (Colombia) y John Fallas (Costa Rica). 

*Ch'eqaq yupay* quiere decir «cuenta de la verdad» en quechua. 

## Qué es

Una herramienta para medir si un patrón en un quipu es una regularidad o una coincidencia. Parte del modelo de Huánuco, el quipu de referencia del reto, y compara cada quipu con sus propias cuerdas barajadas 999 veces.

**Pregunta declarada (nivel 3).** ¿Qué rasgos del modelo de Huánuco aparecen en los quipus arqueológicos más de lo que daría el azar?

## Empezar en un minuto

**En línea:** https://twynzen.github.io/cheqaq-yupay/

O abra `tool/simulador.html` con doble clic. No necesita instalar nada ni tener el corpus.

- Dibuja el modelo de Huánuco con sus nudos, el subtotal de cada grupo y el servicio que registra cada cuerda.
- Lo compara con otro quipu: un control barajado, dos ejemplos sintéticos o un archivo que usted cargue.
- Da cada rasgo real frente a 999 barajados, con dos tipos de azar: todo el quipu o solo dentro de cada grupo.
- Incluye la verificación de las sumas del modelo y la definición de cada medida.

La página solo trae el modelo, que es público, y datos inventados. Un archivo cargado se lee en el navegador y no sale del equipo.

## Adicional: un juego para entenderlo

**Tambo Quipucamayoc:** https://twynzen.github.io/cheqaq-yupay/juego/

Usted atiende un tambo y lleva la cuenta con nudos: anota lo que entra y lo que sale, y al final se comprueba si las sumas de cada grupo cuadran, igual que en el modelo de Huánuco. Se añadió a última hora y no forma parte del análisis; el detalle está en `juego/README.md`.

## Resultados

El detalle, con lo que no se sostuvo, está en `RESULTADOS.md`.

1. **Las sumas del modelo cuadran.** Estatal (800 + 700) + 500 = 2.000 y local (800 + 580) + 500 = 1.880. Ninguna cuerda anota esos totales. Quedan abiertos la asimetría (580 frente a 700), tres cuerdas de tambo fuera de los bloques y un total de 4.028.
2. **El modelo supera su propio barajado** en tres rasgos: valores repetidos dentro del grupo (9 frente a 3,2), subtotales redondos (3 frente a 0,6) y color ligado a los grupos (18 frente a 9,8).
3. **176 de 425 fichas evaluables comparten esa estructura** por encima del azar (BH, q < 0,05). Es una vara baja: dice que los grupos son coherentes, no que el quipu cuente servicios.
4. **Seis quipus tienen los tres rasgos.** Los cinco primeros son QU0492 (Incahuasi), QU0333 (Nazca), QU0461, QU0308 y QU0453 (Ica/Pisco).
5. **El corpus casi no es decimal.** El 96 % de los valores del modelo son múltiplos de 10; la mediana del corpus es 12,5 %. Solo unas 40 fichas, casi todas de la costa, comparten una unidad común.
6. **No hay lectura cuerda a cuerda.** Cinco intentos con la regla escrita de antemano (carpeta `lab/`) dieron negativo en lo esencial: ningún quipu se alinea con el modelo. El parecido es de ladrillos, no de frase.
7. **Hallazgo secundario: Incahuasi.** Las cuerdas que suman a sus vecinas no superan el azar en el corpus (33,5 % de quipus reales frente a 30,6 % de barajados), salvo en Incahuasi: 56 frente a 7,5. Allí la primera cuerda del grupo es el total.

Dos auditorías independientes rebajaron cifras nuestras. Están documentadas en `RESULTADOS.md` §0 y §5.

## Uso del corpus

- **Versión.** Corpus oficial de la hackatón, versión 2026-11-22, derivado del Open Khipu Repository 2.1.0, en SQLite.
- **Campos.** De la vista `reto_color_valor_posicion`: `codigo_qu`, `codigo_kh`, `posicion`, `cuerda_uid`, `valor`, `estado_valor`, `color`, `estado_color`, `grupo_uid` y `grupo_particion`. De `quipus`: `procedencia`, solo para resumir por sitio. De `catalogo_colores`: `r`, `g`, `b`, solo para dibujar.
- **Qué hicimos.** Usamos las tres variables que sugiere la organización. Con el valor medimos repeticiones, subtotales y sumas. Con la posición definimos vecinas y grupos. Con el color medimos el patrón, sin asignar significado a ningún color. Cada medida se compara con la misma medida sobre el quipu barajado.
- **Qué quipus.** Todas las fichas del corpus (587). Son evaluables 425 para la firma del modelo (al menos 10 valores conocidos y 2 grupos) y 519 para las sumas.
- **Qué no hicimos.** Una cuerda sin nudos no se cuenta como cero. No se unen fichas distintas. No se usan datos externos al corpus y al modelo.
- **El corpus no está en este repositorio.** `data/` y `reports/private/` quedan fuera de git. Aquí hay código, protocolo, conteos agregados y códigos de quipu.

## Uso de IA

Usamos Claude (Anthropic) con Claude Code para escribir el protocolo, el código, las pruebas, los análisis, el simulador, las slides y la redacción, y para auditar el propio trabajo. Daniel y John dirigieron, decidieron y revisaron. El detalle está en `AI_USAGE.md`.

## Reproducir

Requiere Python 3.12, `numpy` y `pytest` (probado con numpy 1.26.4). El corpus no se redistribuye: colóquelo en `data/extracted/sqlite/quipus_hackathon.sqlite` y el modelo en `data/raw/huanuco-QU10001.csv`. En los comandos, `DB` es la ruta del SQLite y `MODELO` la del CSV.

```
python -I -m pytest -q tests                              # 24 pruebas
python -I scripts/verificar_modelo.py MODELO              # sumas del modelo, paso a paso
python -I scripts/huanuco.py DB MODELO reports/private/huanuco.json    # firma del modelo en el corpus
python -I scripts/motivos.py DB MODELO reports/private/motivos.json    # motivos del modelo
python -I scripts/lab_motivos_control.py DB reports/private/lab/motivos_control.json   # control estricto
python -I scripts/exportar_ficha.py DB QU0333             # CSV local para el simulador
```

Análisis de sumas (hallazgo secundario):

```
python -I scripts/split.py DB data/split.json
python -I scripts/run_family.py DB data/split.json confirmation N1 OUT.json --family F1
python -I scripts/run_color.py  DB data/split.json confirmation OUT.json
python -I scripts/run_v6.py     DB data/split.json confirmation OUT.json
python -I scripts/summarize_confirm.py DB conf
python -I scripts/audit_p1.py   DB data/split.json
```

Las salidas van a `reports/private/`, fuera de git.

## Qué hay en el repositorio

| Ruta | Contenido |
|---|---|
| `tool/simulador.html` | El simulador, autónomo |
| `juego/` | Adicional: juego de gestión de un tambo con quipu, añadido a última hora |
| `RESULTADOS.md` | Resultados, lo que no se sostuvo y lo que corrigieron las auditorías |
| `JUSTIFICACION.md` | Por qué se eligió cada cosa (incluido el 999), con la evidencia y lo que no pudimos justificar |
| `RESUMEN.md` | Explicación para público general |
| `PROTOCOL.md` | Protocolo v1–v10. Cada regla tiene un commit anterior a su ejecución; v8, v9 y v10 son posteriores a ver datos y se declaran |
| `lab/` | Cinco líneas exploratorias hacia la lectura, cada una con su regla previa, y la auditoría de los motivos |
| `DECISIONES.md` | Cuaderno de decisiones |
| `ENCUADRE.md` | Marco etnohistórico y citas |
| `PITCH.md` | Guion y preguntas difíciles |
| `AI_USAGE.md` | Declaración de uso de IA |
| `src/quipu/`, `scripts/`, `tests/` | Código y pruebas |

## Método en breve

- **Unidad.** La ficha (`codigo_qu`, `codigo_kh`).
- **Azar.** Para la firma del modelo se barajan las cuerdas completas dentro de la ficha, con los grupos fijos. Para las sumas se barajan los valores. Siempre 999 veces, con p = (k + 1) / 1.000.
- **Comparaciones múltiples.** Benjamini-Hochberg con q = 0,05.
- **Sumas.** Corpus partido en dos mitades por familia de duplicados: una para explorar y otra usada una sola vez para comprobar.
- **Controles.** El modelo contra su propio barajado, sumas plantadas en quipus sintéticos y un control negativo.

## Límites

- El reto solo trae cuerdas colgantes de nivel 1: no hay subsidiarias, tipo de nudo ni torsión.
- La firma del modelo se definió después de la mentoría del sábado. La regla tiene commit anterior a recorrer el corpus, pero es posterior a los análisis de sumas.
- Superar el barajado de todo el quipu es fácil si los grupos difieren entre sí. Con el barajado dentro del grupo, los valores repetidos del propio modelo no superan el azar (9 frente a 8,0).
- Los motivos del modelo (parejas juntas, alternancia) superan el azar por ventanas, pero el exceso se concentra en pocos quipus.
- Un cero en las unidades puede ser un nudo que no se conservó, así que «número redondo» no equivale a «cuota».
- De 19 corridas del análisis de sumas, 9 se repitieron desde cero con resultado idéntico; las otras 10 quedaron pendientes.
- La estadística señala dónde hay estructura. No dice qué se contaba.

## Licencia

MIT (ver `LICENSE`). El corpus tiene sus propias condiciones y no forma parte de este repositorio.
