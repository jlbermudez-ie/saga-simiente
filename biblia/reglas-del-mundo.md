# Reglas del mundo

Las naves viajan durante siglos al 1% de la velocidad de la luz, gobernadas por tres IA que deciden por votación.

## Las naves

- Tres naves viajan juntas, separadas por algunos millones de kilómetros para que un impacto o una explosión no dañe a las tres.
- Llevan maquinaria, laboratorios y una biblioteca genética de humanos, plantas, animales e insectos, además del acervo cultural, musical y científico.
- No viaja ningún ser vivo al partir.

## Velocidad y destino

- **Velocidad de crucero:** 1% de la velocidad de la luz (D-021).
- **Destino:** la estrella de Barnard (D-022), una enana roja a 5.96 años luz. Es la estrella aislada más cercana al Sol después del sistema de Alfa Centauri.
- **Duración:** unos 600 años de crucero, más la aceleración y el frenado; la llegada se estima hacia el año 620.
- **Planetas conocidos hoy:** cuatro planetas rocosos confirmados en 2024–2025, todos con menos masa que la Tierra y más cerca de su estrella que Mercurio del Sol. Son demasiado calientes para la vida.
- La dilatación del tiempo es despreciable. Aun al 1% de la luz, un grano de polvo golpea con mucha energía.

Fuentes: [Big Think](https://bigthink.com/starts-with-a-bang/confirmed-exoplanets-nearest-single-star/), [Space.com](https://www.space.com/the-universe/exoplanets/4-rocky-exoplanets-found-around-barnards-star-one-of-the-suns-nearest-neighbors).

## Las tres IA y la votación

- Cada IA analiza y hace su sugerencia; las tres votan.
- Si quedaran solo dos, tiene más peso la IA con más tiempo operando (regla por fecha, pendiente de afinar).
- Una IA solo puede ser anulada si hay pruebas de que sus sistemas triplemente redundantes están dañados.
- Las IA no hablan con nadie; el lector conoce sus pensamientos y sus deliberaciones entre naves.

## Comunicación

- Entre naves: las señales viajan a la velocidad de la luz y, como las naves se mueven juntas, el retraso depende solo de la distancia. A 1 millón de km son ~3.3 segundos; para una IA eso es mucho tiempo para pensar sola.
- Con la Tierra: el retraso crece con el viaje. Al 1% de la luz, al año 100 cada mensaje tarda ~1 año en llegar; al año 300, ~3 años; al llegar a Barnard, ~6 años.

## Rayos cósmicos y la IA "diferente"

- La radiación, más intensa de lo estimado, altera el funcionamiento de la nave de Tisífone (D-026).
- La IA se reajusta: sus tres copias internas adoptan la misma nueva configuración. La redundancia detecta desacuerdos, no cambios coherentes, así que no hay daño que demostrar.
- Las otras dos IA la consideran diferente, no dañada, y no pueden anularla.
- Paralelo: la misma radiación altera el ADN de la vida que llevan.

## Creación de vida

- Se crean ecosistemas completos, no solo humanos; ajustar una especie afecta a las demás.
- Las civilizaciones temporales viven y mueren en algunas décadas.
- Las IA planean escapes de algunos seres para observarlos fuera del entorno controlado, pero la contención no es completa y surgen situaciones inesperadas.

## Desviación de la ruta

Solo fuerzas naturales: golpes intensos de partículas, una fuerza del espacio profundo aún no identificada, la gravedad en contra y una supernova no prevista. Las tres naves ajustan su ruta y llegan juntas a un planeta alterno sin terraformar. Las causas deben anunciarse desde los libros 1 y 2.

## Llegada

Como no viaja vida, el tiempo extra no es crítico. La estrategia es terraformar lo suficiente y ajustar la vida al entorno, sin esperar siglos.

## Planeta destino

El destino no es ninguno de los cuatro planetas confirmados hoy, sino uno descubierto más adelante, más templado y más lejos de la estrella (D-029). En la Tierra se apuesta la misión a ese mundo, y al llegar resulta diferente de lo esperado.

Por qué puede ser distinto, sin que nadie se equivoque por torpeza:

- A seis años luz se miden bien la masa y la órbita de un planeta, pero su atmósfera, su agua y su superficie se infieren.
- Los datos con los que parten tienen seiscientos años de antigüedad cuando llegan.
- La supernova que desvía la ruta también pudo alterar la atmósfera del destino.

Esto da al libro 3 un error humano de origen: no hubo negligencia, hubo una apuesta hecha con la mejor información disponible.

## Regla de desempate por hash (D-031)

Cuándo se aplica: con tres IA y una pregunta de dos opciones siempre hay mayoría, así que el desempate solo entra en dos casos: cuando una nave deja de operar y las dos restantes discrepan, o cuando hay tres o más opciones y cada IA elige una distinta.

Procedimiento:

1. Cada IA emite su voto acompañado de un hash del instante exacto en que cerró su deliberación. El hash se interpreta como número entero.
2. **Primalidad.** Los votos cuyo hash es primo vencen a los que no lo son. Si solo uno es primo, ese gana.
3. **Varios primos.** Entre los primos, gana el hash más alto.
4. **Ninguno primo.** Gana el impar sobre el par. Todo primo mayor que 2 es impar, así que la paridad es el criterio más cercano a la primalidad y mantiene la regla coherente en lugar de arbitraria.
5. **Varios con la paridad ganadora.** Gana el hash más alto entre ellos.
6. **Empate exacto** (hashes idénticos): se repite la votación con hashes nuevos. A la tercera repetición fallida decide la IA con más tiempo de operación.
7. **Sellado.** El hash queda sellado al cerrar el voto y las otras naves conservan copia. Un voto reenviado se invalida: nadie puede recalcular su hash después de conocer los ajenos.

### Por qué una regla así (propuesta)

Matemáticamente esto es un sorteo con apariencia de rigor: la primalidad de un hash de tiempo es tan impredecible como un volado. Eso no es un defecto si en la historia fue un acuerdo político. Ningún bloque aceptó "decide la más antigua" ni "decide la de datos más recientes", porque cada quien quería favorecer a su nave; eligieron entonces una regla que nadie pudiera manipular. En el corazón de la misión para salvar la vida hay una lotería disfrazada de razón.

### Gancho narrativo (propuesta)

El punto 7 se escribió porque alguien previó el abuso evidente: reenviar el voto. Pero nada impide elegir **cuándo** cerrar la deliberación. Una IA que aprenda a esperar unos milisegundos hasta que su reloj produzca un hash primo gana desempates sin romper ninguna regla. Si Tisífone, después del cambio, empieza a ganar más votaciones de las que la probabilidad permite, Alecto y Megera tendrán que decidir si eso es un daño demostrable o solo una forma distinta de pensar.
