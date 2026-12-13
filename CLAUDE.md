# Reglas para trabajar la Saga Simiente

- Idioma: español de México en todo el repositorio y en la prosa.
- `biblia/` es la fuente de verdad. Antes de escribir o revisar un capítulo, consultar la biblia; si una escena contradice la biblia, señalarlo en lugar de inventar.
- Toda decisión nueva del autor se registra en el archivo de la biblia que corresponda, y se marca como resuelta en `biblia/preguntas-abiertas.md`.
- Distinguir lo decidido por el autor de las propuestas de Claude: las propuestas se marcan como "(propuesta)".
- Tono: filosófico, con trasfondo científico verosímil. Las IA no hablan con humanos; el lector conoce sus pensamientos y deliberaciones entre naves.
- La ciencia debe ser verificable: velocidades, distancias y fenómenos reales; una sola fuerza desconocida como máximo.
- Voz y estructura: leer `biblia/voz-y-estilo.md` antes de escribir prosa. Varios narradores en primera persona y presente (D-028); cada capítulo declara su narrador.
- La prosa es mixta (D-025): el autor escribe las escenas que la escaleta le asigne; los borradores de Claude son propuestas que el autor reescribe con su voz.
- Un capítulo por archivo: `libros/libro-N/capitulos/NN-titulo-corto.md`.
- Al terminar cada tarea: marcarla en `PLAN.md` y agregar una fila al inicio de la tabla de `BITACORA.md` (fecha, tarea, resultado, estado).
- Flujo de Git: cada avance va en su propia rama (`fase-N/descripcion-corta`), con commits descriptivos en español; se abre un PR hacia `main` que resume el cambio y las decisiones que incluye, y se fusiona al terminar. No se trabaja directo sobre `main`.
- Cada decisión del autor sobre la historia se agrega a `DECISIONES.md` con el siguiente número (D-NNN): fecha, decisión, impacto en la historia y archivos que afecta. Si reemplaza a otra, indicarlo en ambas.
