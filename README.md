# Chiqaq Yupay: ¿suma o azar?

Hackatón QUIPU, 27–29 nov 2026. Equipo: Daniel Castiblanco y John Fallas.

**Pregunta (nivel 3: regularidad frente a coincidencia).** La literatura reporta «relaciones de suma» en el 71–74 % de los quipus. ¿Cuántas superan lo que produce la misma búsqueda sobre quipus con los valores barajados?

## Resultado en cuatro líneas
1. Con cuerdas colgantes de nivel 1, las sumas no superan el azar: 33,5 % de quipus reales con sumas frente a 30,6 % de barajados (confirmación).
2. La aritmética intencional se concentra en un archivo, **Incahuasi** (Cañete): 56 sumas frente a 7,5 esperadas. Fisher p = 2,9 × 10⁻⁴ en confirmación y 2 × 10⁻⁶ en descubrimiento. El método no usa la procedencia.
3. En Incahuasi la primera cuerda del grupo es la suma de las demás en 41 grupos de confirmación, frente a 1,7 con un nulo que conserva «el mayor primero». Coincide con la fórmula de Urton y Chu (2019). Casi todos los grupos están en 3 quipus.
4. En cerca de la mitad de los quipus comparables, color y posición forman una tabla: los grupos vecinos repiten el orden de colores el 42,9 % de las veces frente al 6,5 % del azar.

El detalle, con lo que no se sostuvo y lo que corrigió la auditoría adversarial (§5), está en `RESULTADOS.md`.

## Documentos
| Archivo | Contenido |
|---|---|
| `RESULTADOS.md` | Hallazgos confirmados, resultados no concluyentes, 5 quipus candidatos, qué se afirma y qué no |
| `RESUMEN.md` | Versión para público general |
| `PROTOCOL.md` | Protocolo v1–v7; cada versión tiene commit anterior a su ejecución |
| `DECISIONES.md` | Cuaderno de decisiones, cada una marcada antes o después de ver datos |
| `ENCUADRE.md` | Marco etnohistórico y citas verificadas |
| `AI_USAGE.md` | Declaración de uso de IA |
| `ESTADO.md` | Estado del trabajo y resultados de descubrimiento |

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
TODO: confirmar con Daniel y con la organización.
