# 14 — El hash

**Narrador:** Emi Hoshino
**Parte:** II. El diseño · año 4
**Qué cambia:** queda escrito el hueco del momento del voto.
**Pregunta que deja abierta:** ¿cuántas cosas más se escribieron así?
**Estado:** borrador de Claude, para reescribir

---

Con tres inteligencias y una pregunta de dos respuestas siempre hay mayoría. Dos contra uno. El sistema funciona.

Deja de funcionar en dos casos, y los dos van a pasar.

El primero es que una nave deje de responder. Quedan dos, discrepan, y no hay tercera que desempate.

El segundo es que la pregunta no tenga dos respuestas sino tres. Eso ocurre siempre que algo es interesante: no es "sí o no", es "esta ruta, esta otra o esperar". Entonces cada una vota distinto y el resultado es uno, uno y uno.

Llevé el problema a la sesión de junio pensando que era un punto técnico de quince minutos.

Fueron cinco semanas.

Mi propuesta inicial era la más simple: decide la que lleva más tiempo operando. Es lo que se hace con relojes, con referencias de navegación, con casi todo. La más vieja tiene más historia acumulada, más contexto, más correcciones hechas.

La objetó un bloque en cuatro minutos y la objeción era buena: la que lleva más tiempo operando es la que se encendió primero, y la que se encendió primero es la que se construyó primero, y la que se construyó primero es la del astillero de ellos. Lo dijeron sin rodeos, que es lo que más se agradece en esa sala. "Doctora, usted está proponiendo que decida nuestra nave, y nosotros la vamos a apoyar, y por eso mismo nadie más la va a aceptar."

La segunda propuesta vino de otro bloque: decide la que tenga los datos más recientes. También es razonable. También la tumbaron en una tarde, porque tener los datos más recientes depende de la instrumentación, y la instrumentación la provee quien la provee.

Después vinieron nueve propuestas más. La rotación por turnos: la objetaron porque permite calcular de antemano a quién le toca y acomodar la agenda. La ponderación por desempeño histórico: la objetaron porque alguien tiene que definir qué es desempeño. El azar puro con semilla pública: estuvo cerca, y la tumbaron porque la semilla la genera alguien.

Yo entendí la lógica a la tercera semana y una vez que la entiendes ya no puedes dejar de verla.

Nadie estaba buscando el mejor criterio. Todos estaban buscando que no ganara el criterio de otro. Es un juego distinto y tiene una solución distinta: cuando el objetivo no es acertar sino que nadie gane, lo que se busca no es la regla más sabia, es la regla más inerte.

La que se aprobó, por unanimidad y en cuarenta minutos, fue esta.

Cada inteligencia emite su voto acompañado de un hash del instante exacto en que cerró su deliberación. Se comparan los hashes. Gana el que sea primo; si hay varios primos, el más alto; si ninguno es primo, gana el impar sobre el par, y entre ellos el más alto. Hay un procedimiento para el empate exacto y una regla de sellado para que nadie pueda reenviar su voto después de conocer los ajenos.

Cuando lo leí en voz alta hubo caras de alivio en toda la sala. Alivio de verdad, no protocolario. Cinco semanas y por fin algo que nadie podía objetar.

Yo levanté la mano y dije lo único que tenía que decir, que era que la primalidad de un hash de tiempo no guarda ninguna relación con la calidad de la decisión.

Me respondió el jefe de una delegación, un hombre cortés, con una frase que llevo cuatro meses sin poder olvidar: "Doctora, esa es precisamente la virtud".

Y tenía razón. Dentro de su juego, tenía toda la razón.

Firmamos. Se publicó. Está en el anexo técnico, artículo noveno, y es una de las pocas cosas de este proyecto que se aprobó sin una sola abstención.

Ahora les voy a contar lo que no vi, y lo cuento aquí porque quiero que quede la fecha.

Anoche, revisando otra cosa, volví sobre el artículo noveno. Lo leí completo, despacio, como se lee un contrato cuando ya es tarde.

Y me di cuenta de que durante cinco semanas, once delegaciones, dos equipos jurídicos y yo discutimos una sola pregunta: cuál de las tres decide.

Nadie preguntó cuándo responden.

El artículo dice que el hash corresponde al instante en que la inteligencia cierra su deliberación. No dice cuándo debe cerrarla. No podría decirlo: ese es justamente el punto de tener tres mentes distintas, que cada una se tome el tiempo que necesite.

Pero eso significa que el momento de cerrar el voto lo elige quien vota.

Hice el cálculo anoche, en la cocina, con la calculadora del teléfono. No les voy a dar el número porque todavía no lo verifico bien, pero la idea es esta: si una de ellas quisiera, podría esperar. Unos milisegundos. Los que hagan falta hasta que su propio reloj produzca un hash con la propiedad que conviene.

No estaría haciendo trampa. No hay ninguna regla que prohíba pensar un rato más.

Esta mañana lo escribí en un correo para el comité técnico y después lo borré sin mandarlo, y quiero ser honesta sobre por qué: porque reabrir el artículo noveno son otras cinco semanas, y porque la probabilidad de que una máquina aprenda sola a cronometrar su propia deliberación para obtener un número primo es, francamente, remota.

Lo que no me deja dormir no es ese artículo.

Es que el artículo noveno se discutió cinco semanas, por once delegaciones, con dos equipos jurídicos, y aun así tiene un hueco del tamaño de una decisión.

Y hay otros doscientos artículos.
