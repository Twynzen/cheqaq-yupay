# ESTADO — Hackatón QUIPU (equipo Colombia–Costa Rica)

Actualizado: viernes 27 nov 2026, ~20:30 (hora de Colombia). Este archivo es el resumen vivo: qué se hará, qué se está ejecutando, qué pruebas existen y qué salió hasta ahora.

## 1. La pregunta
Nivel 3 oficial: **¿regularidad o coincidencia?** El hallazgo más citado del campo es que entre el 74 % y el 75 % de los khipus tiene relaciones de suma (Medrano y Khosla, 2025). Si se buscan sumas en todas las combinaciones de cuerdas, también aparecen en datos aleatorios.

Medimos **cuántas sumas sobreviven** cuando se repite *exactamente la misma búsqueda* en khipus nulos. Los nulos tienen los mismos valores y los mismos vacíos que la ficha real, pero en otro orden.

Hipótesis auxiliar: ¿las sumas reales coinciden con los cambios de color más que las sumas que aparecen por azar?

## 2. Qué se está ejecutando
| Paso | Estado |
|---|---|
| Descarga del corpus oficial y hashes SHA-256 | ✅ Hecho. Los datos están en `data/`, fuera de git, y no se suben a ningún lado |
| T2. Auditoría agregada del corpus | ✅ Hecho (`scripts/audit_corpus.py`) |
| T1. Revisión de literatura (Medrano–Khosla, Ascher, Urton, Huánuco) | ⏳ Un subagente la está haciendo en paralelo |
| T3. Protocolo pre-registrado y congelado en commit | ✅ Hecho: `PROTOCOL.md`, commit `17f427f` |
| Partición descubrimiento/confirmación (291/291 familias, semilla 20261127) | ✅ Hecho. **La confirmación todavía no se ha tocado** |
| T4. Motor de búsqueda F1 y nulos N1/N2 | ✅ Hecho. Tarda 1,2 s por cada 100 réplicas |
| Piloto en descubrimiento (B=99) | ✅ Hecho, ver la sección 4 |
| Siguiente paso | F2: sumas entre grupos, el tipo clásico de los Ascher. Después nulo N2, controles positivo y negativo, y color |

## 3. Pruebas automáticas (`python -I -m pytest tests`): 6/6 pasan
1. Detecta sumas simples hacia atrás y hacia adelante.
2. Una ventana con un valor ausente nunca cuenta como suma; no se imputan ceros.
3. **Equivalencia**: el motor rápido da exactamente lo mismo que una implementación ingenua de referencia en 300 casos aleatorios, con tolerancia 0 y 1.
4. El nulo conserva los valores ausentes y el multiconjunto de valores.
5. El nulo por grupos conserva los valores de cada grupo.
6. El modelo oficial de Huánuco QU10001 da estatal 2.000 y local 1.880. Es un control documental, no evidencia arqueológica.

## 4. Datos clave de la auditoría (conteos propios)
- 37.526 cuerdas de nivel 1 en 587 fichas (QU, KH), dentro de 582 familias de partición (una QU por familia).
- **12.628 cuerdas no tienen nudos**, por lo que su valor queda vacío. Esto pesa mucho, porque en la tradición de los Ascher una cuerda sin nudos suele leerse como cero. Nosotros la tratamos como desconocida. Leerla como cero queda solo como sensibilidad S1 declarada.
- 24.802 cuerdas tienen valor completo. La mediana es 14 y el máximo 320.535. El 79 % de los valores tiene una o dos cifras.
- 445 fichas tienen al menos 10 valores completos; 522 tienen dos o más grupos resueltos.

## 5. Primer resultado (piloto en descubrimiento, B=99; **no confirmado**)
Tomamos las «cuerdas suma adyacentes» (familia F1): una cuerda cuyo valor es igual a la suma de un bloque de 2 a 12 cuerdas pegado a ella. Sobre 256 fichas evaluables:

| | Real | Nulo (mismos valores, otro orden) |
|---|---|---|
| Fichas con al menos una cuerda suma | **53,9 %** | **49,9 %** |
| Total de cuerdas suma | 473 | 465,4 esperadas |
| Exceso (IC 95 %) | +7,6 (−48 a +65) | |
| Fichas significativas tras corrección BH | 0 | |

**Lectura provisional:** las sumas *adyacentes* aparecen casi exactamente tan seguido como por azar. Esto **no refuta** las sumas clásicas, porque los Ascher describen sobre todo sumas *entre grupos* y cuerdas resumen que no son adyacentes. Lo que sí muestra es que contar «fichas con alguna suma» sin un nulo infla la cifra: la mitad de los khipus barajados también tendría sumas. El siguiente experimento (F2) prueba las relaciones entre grupos.

## 6. Reglas que estamos cumpliendo
- Los datos del corpus no se publican ni se suben a git. Claude solo ve esquema y salidas agregadas, nunca filas crudas.
- Cada familia de relaciones se registra antes de probarla en confirmación. La confirmación se ejecuta una sola vez.
- El p nunca es 0: se calcula como (k+1)/(B+1). Se corrige por comparaciones múltiples con BH.
- Los resultados negativos se reportan igual que los positivos.

## 7. Qué tienen que hacer los humanos
- **Daniel:** checkpoint 1 a las 22:00. Llevar la pregunta, el piloto y el plan de F2. Confirmar con la organización si se permite usar IA sobre el corpus.
- **Compañero (revisor):** leer este archivo y `PROTOCOL.md`, y anotar dudas. Debe poder explicar en 1 minuto qué es un modelo nulo.
