# Declaración de uso de IA

## Qué herramienta
Claude (Anthropic), usado a través de Claude Code en el equipo de Daniel Castiblanco.

## Qué hizo la IA
- Redactó el protocolo (`PROTOCOL.md`), el código de `src/` y `scripts/`, las pruebas y los documentos de resultados.
- Ejecutó los scripts en local y leyó sus salidas agregadas.
- Buscó y verificó las citas bibliográficas de `ENCUADRE.md` contra las fuentes en línea. Las que no pudo verificar están marcadas como tales.
- Hizo una auditoría adversarial del código con una instancia separada, sin acceso a las conclusiones previas.

## Qué no hizo la IA
- No recibió filas crudas del corpus: trabajó con el esquema, el diccionario y conteos agregados. El corpus no salió del equipo local ni está en el repositorio.
- No interpretó el significado histórico de ningún quipu más allá de lo que dice la literatura citada.
- No envió mensajes ni aceptó condiciones en nombre del equipo.

## Qué hicieron las personas
- **Daniel Castiblanco:** dirección, elección de la pregunta, decisiones en cada puerta, checkpoints y presentación.
- **John Fallas:** revisión de resultados y de la coherencia etnohistórica; aportó literatura y críticas de método (controles negativos, clasificación antes de interpretación, variación por sitio) que dieron lugar a las pruebas v5–v7.

## Salvaguardas
- Cada hipótesis tiene un commit anterior a su ejecución; `DECISIONES.md` marca qué se decidió antes y qué después de ver datos.
- La mitad de confirmación se leyó una sola vez, con el protocolo congelado.
- Los resultados que no se sostuvieron están publicados junto a los que sí (`RESULTADOS.md` §2).
- Todo es reproducible con semillas fijas (`scripts/reproduce.py`).

## Autorización
Daniel Castiblanco confirmó el 28 nov 2026 que el uso de IA sobre el corpus es válido en la hackatón.
