# Saga Simiente

Saga de ciencia ficción filosófica en cuatro libros. La humanidad, sin poder garantizar su supervivencia en una Tierra dañada, lanza tres naves sin seres vivos, gobernadas por tres IA, con el conocimiento para crear vida en otro mundo.

## Los cuatro libros

| Libro | Tema | Estado |
| --- | --- | --- |
| 1 — La partida | Los dilemas de dejar la Tierra, la corrupción de la misión y el lanzamiento | Planeación |
| 2 — La civilización temporal | Una generación de prueba imperfecta dentro de la nave | Idea |
| 3 — La llegada | Desviación de la ruta y llegada a un planeta sin terraformar | Idea |
| 4 — La causa (precuela) | Cómo la humanidad destruyó los planetas vecinos | Idea |

## Estructura del repositorio

```
README.md            Este archivo
PLAN.md              Plan de trabajo por fases y estado
BITACORA.md          Bitácora de tareas realizadas, la más reciente primero
DECISIONES.md        Decisiones sobre la historia y su impacto (D-001, D-002…)
CLAUDE.md            Reglas para trabajar la saga con IA
herramientas/        Scripts del proyecto
  compilar.py        Arma el EPUB, DOCX o PDF a partir de los capítulos
biblia/              Documento base de la saga (fuente de verdad)
  premisa.md
  reglas-del-mundo.md
  personajes.md
  adoctrinamiento.md
  linea-de-tiempo.md
  estructura-libros.md
  preguntas-abiertas.md
libros/              Escaletas y manuscritos (se crean en las fases 4 y 5)
  libro-1/
    escaleta.md
    capitulos/
```

## Cómo generar el libro

```
python3 herramientas/compilar.py 1
```

Sale en `salida/libro-1-lectura.epub`. Requiere pandoc.

- `--formato epub docx pdf html` para elegir formatos. El PDF necesita además xelatex.
- `--modo trabajo` conserva las fichas de cada capítulo y las notas de base real, para revisar con el contexto a la vista. Por defecto sale solo el texto, con el narrador y el año bajo el título.
- El título y el autor se editan en `libros/libro-N/metadatos.yaml`.
- `salida/` no se versiona.

## Cómo se trabaja

1. Toda decisión de la saga vive en `biblia/`. Si algo cambia, se actualiza ahí primero.
2. Cada libro tiene su escaleta antes de escribir capítulos.
3. Los capítulos se escriben uno por archivo en `libros/libro-N/capitulos/` y se revisan contra la biblia.
