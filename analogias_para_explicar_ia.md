# Analogías para explicar la IA sin matemáticas

Guía para el presentador. Cada concepto difícil del taller tiene una analogía tomada de la naturaleza o de la vida diaria en Colombia, lo que se corresponde con qué, y **dónde falla**. Las frases para decir en voz alta ya están en las notas de cada diapositiva.

---

## Cómo usar una analogía (método)

El método viene de la investigación en enseñanza de ciencias: el modelo *Teaching with Analogies* de Glynn y la guía FAR (*Focus, Action, Reflection*) de Treagust y Harrison. Adaptado a una diapositiva:

1. **Nombra el concepto** en una frase: «Así se ajusta una red».
2. **Trae lo conocido**: «¿Han visto cómo se forma una trocha en un potrero?». Deja que lo imaginen dos segundos.
3. **Di qué se corresponde con qué**, en voz alta y con pocas palabras: «La trocha es la conexión; lo marcada que está es el peso».
4. **Di dónde falla.** Es el paso que más se olvida y el que evita ideas equivocadas: «Pero ojo: en la red, el camino no se marca por usarlo mucho, sino por acertar».
5. **Cierra con la idea**, sin la analogía: «Nadie diseñó esas conexiones; se ajustaron solas con ejemplos».

**Tres reglas prácticas:**

* **Una analogía por idea.** Si mezclas río, hormigas y café en la misma diapositiva, la gente se queda con la imagen y pierde la idea.
* **Que la analogía sea de su mundo.** Potreros, quebradas, café, refranes y el pronóstico del campesino funcionan mejor que analogías de laboratorio.
* **No digas «es solo un autocompletar».** La investigación muestra que la gente lo compara con el teclado del celular y descarta la explicación porque la IA parece demasiado capaz. Di «predice la continuación más probable a partir de muchísimos ejemplos», y muestra por qué eso basta para sonar inteligente.

---

## Las analogías, concepto por concepto

### Diapositiva 6 · ¿Qué es ser inteligente?

**Analogía: el portero y el delantero.** Un portero excelente puede ser un mal delantero. Ser muy bueno en una posición no es serlo en todas. Con los modelos pasa igual: resumen y traducen muy bien y fallan en cosas que parecen simples, y la palabra «inteligente» sola no dice en cuáles.

**Dónde falla:** el portero y el delantero comparten un cuerpo y una carrera; el modelo es el mismo sistema de cálculo usado para tareas muy distintas, y su desempeño cambia de una tarea a otra de forma menos predecible.

**Vocabulario:** no digas que la IA «es inteligente» a secas: di qué tareas hace bien y cuáles no.

---

### Diapositiva 7 · Aprender de casos acumulados

**Analogía: el baquiano.** El guía que conoce el monte no tiene un mapa en la cabeza: lo ha caminado mil veces. Sabe por dónde se puede pasar en invierno porque lo vio muchas veces, no porque alguien se lo explicara.

| Baquiano | Modelo |
| :-- | :-- |
| Las veces que caminó el monte | Los ejemplos con que se entrenó |
| Saber por dónde pasar sin un mapa | Reconocer patrones sin reglas escritas |

**Dónde falla:** el baquiano conoce el monte por experiencia; el modelo solo encontró regularidades en los datos. Y el baquiano reconoce un monte que no conoce; el modelo mantiene el mismo tono aunque no tenga datos.

### Diapositiva 8 · El sesgo de los datos

**Analogía: el catador que solo ha probado café del Huila.** Un catador que se formó solo con café del Huila juzga un buen café de Nariño como «raro» o «defectuoso». No es mala intención: su paladar se hizo con una sola tierra.

| Catador | Modelo de crédito |
| :-- | :-- |
| Solo probó café del Huila | Solo vio empleados de nómina |
| Rechaza un buen café distinto | Rechaza a un independiente con buenos ingresos |

**Dónde falla:** el catador puede darse cuenta y probar otros cafés por su cuenta; el modelo no corrige su sesgo solo: alguien tiene que cambiar los datos.

### Diapositiva 9 · Aprender es bajar el error

**Analogía principal: el agua que baja la montaña.** El agua no sabe dónde queda el mar. En cada punto solo hace una cosa: ir hacia donde el terreno baja. Paso a paso termina en el fondo del valle. Entrenar un modelo es eso: en cada ronda, mover cada perilla un poquito hacia donde el error baja.

| Agua en la montaña | Entrenamiento |
| :-- | :-- |
| La altura del terreno | El error |
| Bajar hacia donde el terreno desciende | Mover cada peso hacia donde el error baja |
| El fondo del valle | El modelo calibrado |
| Una laguna en la mitad del cerro | Un punto que parece bueno, pero no es el mejor (un mínimo local) |

**Variante para quien hace montaña:** bajar del páramo en la niebla. No ves el pueblo; solo sientes con los pies hacia dónde baja el terreno y das un paso. El tamaño del paso es lo que en la fórmula se llama α: pasos muy largos te hacen pasar de largo; muy cortos, no llegas nunca.

**Dónde falla:** la montaña está quieta; el «terreno» del error cambia con los ejemplos que se usan en cada ronda. Y el agua no tiene perillas: la analogía muestra la dirección, no cómo se calcula.

Esta analogía está dibujada en la diapositiva 9: la montaña, las gotas, la laguna y el fondo del valle, con la correspondencia escrita abajo.

### Diapositiva 10 · Las conexiones se forman solas (pesos)

**Analogía principal: el río que se abre camino.** Queremos llevar agua de un punto a otro y no sabemos por dónde. Botamos el agua hacia allá. La mayoría no llega, pero un poquito sí. Por donde sí llegó, el agua vuelve a pasar y va tallando el cauce. Por donde dejó de pasar, se seca y se tapa de monte. Con el tiempo queda un río, y nadie lo diseñó.

| Río | Red neuronal |
| :-- | :-- |
| Cada cauce posible | Cada conexión entre neuronas |
| Lo hondo que está el cauce | El peso de esa conexión |
| El agua que sí llega | Los ejemplos donde el modelo acierta |
| El cauce que se seca | La conexión que se debilita |
| El río que nadie diseñó | «Ninguna regla escrita a mano» |

En la diapositiva 10, la red está dibujada como un río: el cauce azul es el que se talló; los punteados, los que se secaron.

**Variante: la trocha en el potrero.** Nadie la diseña: se marca de tanto pasar por donde es más fácil, y la que nadie usa se tapa de pasto. **Variante: las hormigas arrieras.** El camino que lleva a la comida se refuerza con su rastro; el que no lleva a nada se borra.

**Dónde falla, y es importante decirlo:** en el río y la trocha, el cauce se hace por donde pasa más agua o más gente. En la red, la conexión se refuerza por acertar, no por usarse: después de cada ejemplo, el error le dice a cada conexión si debe crecer o encogerse (eso es el agua bajando la montaña de la diapositiva 9). Y en la red no hay un solo río: hay millones de cauces que se tallan a la vez.

### Diapositiva 10 · La neurona (umbral)

**Analogía: la quebrada que se crece.** A una quebrada le llegan varios caños. Con poca lluvia no pasa nada. Cuando la suma de lo que traen los caños supera la orilla, se desborda. Unos caños aportan mucho, otros casi nada.

| Quebrada | Neurona |
| :-- | :-- |
| Cada caño que llega | Cada dato de entrada |
| Lo grande de cada caño | El peso de cada dato |
| La orilla | El umbral |
| Desbordarse | «Decidir», activarse |

**Dónde falla:** la quebrada no se ajusta; en la neurona, lo grande de cada «caño» cambia con el entrenamiento.

### Diapositiva 10 · Las capas

**Analogía: reconocer un pájaro.** Primero vemos manchas y líneas; después, pico, alas y cola; al final, «es un barranquero». Las primeras capas captan detalles sueltos, las siguientes los combinan y la última da el nombre.

**Dónde falla:** nosotros podemos explicar por qué es un barranquero («por la cola en raqueta»); en la red, lo que capta cada capa no siempre tiene un nombre que entendamos.

### Diapositivas 11 a 13 · Una red de verdad (la luz y el interruptor)

**Analogía para la diapositiva 12: la escalera con dos interruptores.** En una casa de dos pisos hay un interruptor arriba y otro abajo, y cualquiera de los dos cambia la luz. Es el mismo problema del pulsador: «la luz cambia cuando exactamente uno de los dos cambia». Una neurona sola no lo resuelve.

**Analogía para la diapositiva 13: el portero con dos preguntas.** Para decidir si abre, el portero se pregunta primero «¿viene alguien?» y después «¿vienen los dos?». Si viene alguien, pero no los dos, abre. Las dos neuronas del medio son esas dos preguntas, y la salida es la decisión.

**Dónde falla:** al portero se las dio el administrador; la red las encontró sola, ajustando nueve números con ejemplos. Y en una red grande las preguntas del medio rara vez se pueden poner en palabras tan claras.

### Diapositiva 16 · Palabras como puntos en un mapa

**Analogía: los pueblos en un mapa de Colombia.** Envigado queda cerca de Medellín y lejos de Leticia. En el mapa de significados, «crédito» y «cuota» quedan cerca; «río» y «orilla» quedan en otro lado. Con ese mapa se puede medir qué se parece a qué.

**Dónde falla:** el mapa de Colombia lo dibuja alguien y tiene dos coordenadas; el del modelo no lo dibujó nadie y tiene miles. Además, la posición de una palabra se ajusta según la frase: eso es la atención.

### Diapositiva 18 · Una pieza a la vez y la temperatura

**Analogía: quien cuenta una historia.** Con temperatura baja, repite la versión de siempre, casi igual cada vez. Con temperatura alta, la adorna distinto cada vez: es más variada, y a veces se le va un detalle.

**Dónde falla:** el narrador adorna por gusto; el modelo no tiene intención, solo deja pasar opciones menos probables.

### Diapositiva 19 · Cómo se entrena

**Analogía: el estudiante que resuelve miles de exámenes anteriores.** Aprende patrones de lo que suele preguntarse (procesar texto y predecir), después alguien le enseña a responder con orden (conversar) y al final un tutor premia las respuestas que más gustan (pulir).

**Dónde falla:** el estudiante estudia el temario con un propósito; el modelo solo encontró regularidades en los textos. Y el tutor premia lo que gusta, que no siempre es lo correcto: de ahí la tendencia a coincidir.

### Diapositiva 20 · Por qué predecir basta, y por qué no

No hay analogía: son tres ejemplos (un hecho, un patrón de razonamiento y un dato que no estuvo en sus datos). La regla para decir: cuenta con sus datos y con lo que le pegas; lo demás lo completa con lo plausible.

### Diapositiva 15 · Predecir la siguiente pieza

**Analogía principal: los refranes.** «Camarón que se duerme…»: nadie en la sala duda cómo sigue. No lo pensaron: lo han oído mil veces. El modelo hace eso con todo lo que ha leído, palabra por palabra.

**Analogía de la naturaleza: el campesino que mira el cielo.** «Si el cerro amaneció tapado, por la tarde llueve». No sabe el futuro: reconoce un patrón que ha visto muchas veces y da lo más probable. A veces se equivoca, y lo dice con el mismo tono.

| Campesino | Modelo de lenguaje |
| :-- | :-- |
| Años mirando el cielo | Millones de textos leídos |
| «Por la tarde llueve» | La continuación más probable |
| A veces no llueve | A veces la continuación es falsa |

**Dónde falla:** el campesino mira el cielo real de hoy; el modelo solo ve el texto que le diste, no el mundo. Si no le das el contrato, «predice» uno.

### Diapositiva 17 · La atención (cada pieza pondera a las demás)

**Analogía: oír tu nombre en una fiesta.** En medio del ruido, si alguien dice tu nombre al otro lado, lo oyes. Tu oído le da peso a lo que importa. La autoatención hace eso con las palabras: para entender «banco», le da peso a «cuota» y «crédito», o a «río» y «orilla».

**Dónde falla:** tú decides qué te importa; los pesos del modelo se ajustaron con datos para dar más peso a ciertas palabras para cuáles.

### Diapositiva 21 · La alucinación

**Analogía: el espejismo en la carretera caliente.** A mediodía la carretera parece mojada a lo lejos. No hay agua: el calor dobla la luz y produce una imagen muy convincente. No es una mentira; es un efecto del mecanismo, y se ve igual de real que el agua de verdad.

| Espejismo | Alucinación |
| :-- | :-- |
| La carretera parece mojada | La respuesta parece correcta |
| No hay agua | No hay dato detrás |
| Lo produce la física, sin intención | Lo produce la predicción, sin intención |
| Se descubre acercándose | Se descubre verificando la fuente |

**Dónde falla:** el espejismo siempre aparece en las mismas condiciones; la alucinación es más difícil de anticipar.

### Diapositiva 22 · La ventana de contexto

**Analogía: la homilía larga.** De una homilía larga las personas retienen mejor el inicio y el final; lo de la mitad se va. A las personas nos pasa (se llama efecto de posición) y a los modelos con textos muy largos también.

**Dónde falla:** a nosotros se nos olvida con el tiempo; el modelo tiene todo el texto delante, pero le da menos peso a lo de la mitad.

### Diapositiva 23 · Los pesos congelados

**Analogía: la luz de las estrellas.** Cuando miramos una estrella, vemos la luz que salió de ella hace años. La estrella puede haber cambiado, o ya no existir. El modelo refleja el mundo como era cuando terminó su entrenamiento: lo posterior no está en sus datos, salvo que la aplicación lo busque y lo agregue al texto.

**Dónde falla:** la luz de la estrella es un dato real del pasado; el modelo, además de saber cosas viejas, puede completar con cosas que nunca fueron ciertas.

### Diapositiva 24 · La complacencia

**Analogía: el perro que se entrena con premios.** Un perro repite lo que le da galleta, no lo que está bien. En el ajuste final, las respuestas que gustaban recibieron mayor puntaje, y los pesos se ajustaron hacia ellas.

**Dónde falla:** el perro quiere la galleta; el modelo no quiere nada. Solo quedó ajustado para producir respuestas que suelen gustar. Por eso hay que pedirle explícitamente que te contradiga.

---

### Diapositivas 29 y 30 · Pedir bien: iterar y técnicas (versión completa; en la versión 2, la 12)

**Analogía: el practicante nuevo.** La primera entrega de un practicante rara vez sale perfecta: se le dice «más corto», «para el gerente, no para el cliente», «agrega la tabla». Cada comentario corrige un fallo concreto de la entrega anterior; no se le pide empezar de cero. Con una IA es igual: se lee la respuesta, se identifica qué falló y se agrega una frase que lo corrige.

**Para las técnicas:** delimitar es como separar con una carpeta el documento de las instrucciones; dividir en pasos es dar una lista de tareas en orden; dar ejemplos es mostrar dos formularios ya llenos antes de entregar el vacío; pedir el razonamiento es la regla del colegio, «muestre el procedimiento».

**Dónde falla:** un practicante entiende lo que se quiso decir; el modelo solo procesa el texto que recibe, y no se modifica con los ejemplos: cuentan mientras estén en el mensaje. Por eso conviene decir todo lo necesario de forma explícita.

## Qué evitar

* **«Es solo un autocompletar»:** subestima la herramienta y la gente lo descarta.
* **«Piensa», «entiende», «sabe»:** di «calcula», «predice», «encontró patrones».
* **Dos analogías para la misma idea en la misma diapositiva.**
* **Dejar la analogía sin su límite:** quien se queda con «la red es como un cerebro» termina creyendo que la IA tiene intenciones.

## Fuentes

* Glynn, Teaching with Analogies (TWA): resumen en el *Science Teaching Series* de CSUN, csun.edu/science/books/sourcebook/chapters/10-analogies/teaching-analogies.html.
* Harrison y Coll, *Using Analogies in Middle and Secondary Science Classrooms: The FAR Guide* (Corwin, 2008); Treagust, Harrison y Venville (1998), *Journal of Science Teacher Education* 9(2).
* Analogía del excursionista para el descenso del gradiente: repositorio de TU Delft (repository.tudelft.nl) y ml4a, «How neural networks are trained» (ml4a.github.io).
* Por qué «es solo un autocompletar» no funciona: Commoncog, «The vaccine for anthropomorphism of AI» (commoncog.com/vaccine-anthropomorphism-of-ai).

---

## Analogías de fútbol y política (versión con ejemplos locales)

Sirven para que el público reconozca el mecanismo en algo que ya conoce, con un toque de humor. **No son opinión:** se usan para explicar, y cada una dice dónde falla.

**Criterio de uso**
- De política se usan los **mecanismos** (encuestas, incentivos, discursos), no personas ni partidos: el taller es para un grupo mixto y no debe volverse una discusión electoral.
- De fútbol sí se pueden nombrar jugadores y partidos, siempre con datos que se hayan verificado.
- Un chiste por diapositiva, como mucho, y no debe reemplazar la explicación.

| Diapositiva | Concepto | Analogía | Dónde falla |
| :-: | :-- | :-- | :-- |
| 7 (en pantalla) | Sesgo de los datos | Una encuesta electoral solo por teléfono fijo: describe bien a quienes contestan y mal al resto del país. | La encuestadora puede darse cuenta y corregir la muestra; el modelo no corrige solo. (Alternativa: el catador de café del Huila.) |
| 8 | Aprender bajando el error | El jugador que practica penales: cada fallo le corrige el pie. | El jugador identifica por qué falló; el modelo solo recibe cuánto se equivocó. |
| 14 | Predecir la siguiente pieza | El narrador que dice «va a centrar» cuando Luis Díaz arranca por la banda: predice por patrones. | El narrador también se equivoca y sigue hablando con la misma seguridad. |
| 16 | Atención | El arquero en un tiro de esquina mira al cobrador, al cabeceador y al balón, no a los 22. | El arquero se apoya en experiencia; el modelo pesa palabras con números ajustados en el entrenamiento. |
| 17 | Temperatura | El técnico conservador (repite la alineación) y el arriesgado (cambia el esquema). | El técnico decide; el modelo solo deja pasar opciones menos probables. |
| 20 | Alucinación | El hincha que dice con confianza «James metió 14 goles en el Mundial 2014» (fueron 6). | El hincha lo dice por orgullo; el modelo, porque completar texto plausible es su mecanismo. |
| 22 | Pesos congelados | Un modelo entrenado antes de junio de 2026 no tiene en sus datos que Colombia le ganó 3-1 a Uzbekistán en el debut del Mundial, salvo que la app busque en internet. | La app que busca en internet le agrega los datos, pero los pesos del modelo no cambiaron. |
| 23 (en pantalla) | Complacencia | Los «me gusta» en una red social: se produce más de lo que recibe «me gusta». | Los «me gusta» no miden verdad; el ajuste del modelo tampoco la mide cuando premia lo que gusta. (Alternativa: el perro con galletas.) |

**Datos verificados el 25 nov 2026:** Colombia 3-1 Uzbekistán en el debut del Mundial 2026 (17 de junio) y 1-0 a RD Congo, que la clasificó a dieciseisavos (prensa: RCN, El Gráfico). James Rodríguez marcó 6 goles en el Mundial 2014. **No se usaron** cifras de las encuestas de la elección presidencial de 2026: las fuentes consultadas eran parciales y no coincidían entre sí; si quieres usarlas, verifica con la Registraduría y un análisis posterior de las encuestadoras.
