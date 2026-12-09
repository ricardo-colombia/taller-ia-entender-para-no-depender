# Análisis adversario v3: ¿cuál es la mejor forma de enseñar este contenido?

Fecha: 9 dic 2026. Alcance: las dos presentaciones (v1 de 42 diapositivas, v2 de 27) y sus guiones, sin sunk costs. Pregunta de partida: *dado lo que queremos que el público sepa y haga, ¿esta es la forma más eficaz de enseñarlo?*

**Límites de este análisis.** Lo leí a partir de los guiones y la guía del instructor, que dicen ser copia de las notas del .pptx; no abrí los .pptx. No pude verificar las respuestas de modelos citadas ni los nombres de modelo. Los principios de aprendizaje que uso (predecir antes de ver, ejemplos resueltos, práctica temprana, redundancia texto-voz) son generales; no cito cifras de estudios.

---

## 1. Qué debe cambiar en el público (el criterio para juzgar todo)

El título promete «entender para no depender». Traducido a conductas observables, el público debería salir pudiendo:

1. **Pedir** de forma que la respuesta sea revisable (fuente, tarea, reglas, formato).
2. **Verificar** una respuesta contra la fuente, con un esfuerzo proporcional a lo que cuesta equivocarse.
3. **Proteger** datos propios y ajenos antes de pegar nada.

Todo lo demás es medio. Una diapositiva se queda si cambia una de esas tres conductas o si es la explicación mínima que las justifica. Con ese criterio, gran parte del deck no pasa.

## 2. Diapositivas 2 y 3: por qué no cuadran

### Diapositiva 2 · «Misma factura, dos respuestas»

| # | Ataque | Gravedad |
| :-: | :-- | :-: |
| A1 | **La afirmación central no se puede replicar ni mostrar.** «Respuestas reales de dos modelos» sin captura, transcripción ni enlace; los modelos pueden no estar disponibles. Si alguien del público lo prueba y sale distinto, se cae la credibilidad de las dos horas. | Alta |
| A2 | **Es una anécdota contada, no vivida.** El público solo recibe un resultado («una acertó, otra no»). No predice, no calcula, no se equivoca. Es la forma más débil de abrir. | Alta |
| A3 | **Gasta el mejor material.** La factura es la demostración 3; abrir con ella obliga a ocultar el renglón («[…]») y deja el caso a medio contar. | Media |
| A4 | **Pone marcas en juego.** Aunque el guion diga «no es una competencia», dos nombres de modelo en pantalla invitan a esa lectura. | Media |
| A5 | **El mensaje que importa no depende de la anécdota.** «La IA suena igual de segura cuando se equivoca» se demuestra en vivo, con cualquier modelo, o con una respuesta congelada. | — |

**Cómo enseñar esto mejor.** Que el público sea el verificador. Se muestra la factura, se da 90 segundos con calculadora y se pide por el chat el renglón que está mal. Luego se muestra una respuesta de IA que dice «el total está correcto». La lección («tú podías comprobarlo y ella sonó segura») la vive cada persona. Con un modelo en vivo se intenta; si acierta o falla, cualquiera de los dos resultados enseña algo (ver sección 4). Si hay captura, se rotula con modelo y fecha. Si no, se rotula «respuesta de ejemplo».

### Diapositiva 3 · «La regla del colegio: muestre el procedimiento»

| # | Ataque | Gravedad |
| :-: | :-- | :-: |
| B1 | **La analogía enseña una regla que no es la correcta.** «Muestre el procedimiento» sugiere que el procedimiento escrito por la IA es lo que hizo. Pedir «muestra cada cálculo» ayuda porque obliga a calcular línea por línea y te deja algo comprobable, no porque la explicación sea fiel a su proceso interno. La regla útil es **comprueba contra la fuente**. | Alta |
| B2 | **Mezcla tres cosas en una diapositiva:** una analogía, los tres objetivos y la agenda. Ninguna queda clara. | Media |
| B3 | **El tercer objetivo es vago y no medible** («detectar cuándo la IA genera algo sin respaldo»). El cierre no puede comprobarlo. | Media |
| B4 | **Es retórica antes de tener contenido.** A los 6 minutos aún no se ha enseñado nada, y ya hay una moraleja. | Baja |

**Cómo enseñar esto mejor.** Eliminar la diapositiva como unidad. La regla («una respuesta vale lo que puedas comprobar») sale de la actividad de la diapositiva 2 como conclusión, en una frase. Los objetivos se enuncian como tres verbos y se vuelven a tocar en la salida (sección 5).

## 3. Hallazgos sobre todo el deck

| # | Hallazgo | Gravedad |
| :-: | :-- | :-: |
| G1 | **La v1 no cumple su propia promesa.** 54 minutos de neuronas, la luz y el interruptor, XOR, mapas de palabras y atención antes de cualquier práctica. Ninguna de esas ideas cambia lo que hace el público al usar la IA el lunes. «Entender cómo funciona» se redujo a algo que no se usa. Para el comportamiento basta una idea: calcula qué sigue, por eso inventa con tono seguro cuando falta el dato. | Alta |
| G2 | **Se enseña la teoría antes de la práctica.** En la v2 son 46 minutos de exposición antes de la primera demostración. Los ejemplos resueltos y la predicción antes de ver funcionan mejor que la regla primero: la instrucción de cuatro partes debería salir del arreglo de un fallo ya visto, no antes. | Alta |
| G3 | **Las «cuatro limitaciones» no coinciden con las «cuatro demostraciones».** Límites: ventana de contexto, no aprende de tu chat, complacencia, búsqueda y archivos. Demostraciones: omisión (acta), fidelidad ≠ validez legal (contrato), error aritmético con tono seguro (factura), complacencia (reclamo). Solo la complacencia aparece en ambas. El público aprende una lista y practica otra. | Alta |
| G4 | **Falta la idea más útil: cuánto verificar.** Se enseña «revisar en 30 segundos» como si fuera siempre igual. La decisión real es proporcional: un borrador de correo no pide lo que pide una cifra de factura o una cláusula. Sin esa regla el público verifica todo (no lo hace) o nada. | Alta |
| G5 | **Las demostraciones dependen de lo que haga un modelo ese día.** «Lo que se vio en la prueba» (tabla sin el compromiso del viernes, GPT-6 Luna que no advirtió de la ley) no se reproduce. Si hoy acierta, la demostración pierde su punto; la guía lo reconoce («si acierta, comenta»). Un diseño que se cae cuando el modelo mejora no es robusto. | Alta |
| G6 | **El público mira, no practica.** En la v2 el presentador opera y el público vota por el chat. En clase virtual cada persona tiene su herramienta: pueden ejecutar la misma instrucción a la vez y comparar resultados. Que salgan distintos es en sí una lección (no hay «la respuesta»). | Media |
| G7 | **Demasiados temas y un solo hilo flojo.** Cinco casos distintos (acta, contrato, factura, reclamo, secretaría) cada uno con su preparación (chat de 28 mensajes, contrato de 10 cláusulas). Alto costo de contexto por cada lección. | Media |
| G8 | **Tarea opcional oculta = la práctica real.** «Tu caso» está oculta; la transferencia a su propio trabajo, que es lo que hace que el taller sirva, es lo primero que se recorta. | Alta |
| G9 | **Contenido de pronóstico sin efecto en la conducta.** «Tres escuelas sobre el futuro» (8 min): opiniones de personas citadas de memoria, no cambian lo que se hace el lunes. Ya se marcó en M8 (citas sin verificar). | Media |
| G10 | **Dos decks que se mantienen en paralelo.** Ya hubo renumeraciones masivas; cada cambio se hace dos veces (M7 de la ronda 20, sigue abierto). | Media |
| G11 | **Muchas analogías, ninguna compartida.** Río, montaña, refrán, espejismo, colegio, tostadora. Cada una funciona sola, pero su suma obliga al público a aprender el vocabulario de las analogías además del contenido. | Baja |
| G12 | **Sin evaluación.** El cierre repite el resumen en vez de comprobar si el público puede hacer las tres cosas. No sabes si funcionó. | Media |
| G13 | **Datos legales sin verificar por mí.** Ley 820 de 2003 art. 16 (depósitos) coincide con lo que conozco; la Resolución CRC 5050 de 2016 art. 2.1.11.1 y las cifras de compensación no las puedo confirmar. Verifícalas en la fuente oficial antes de proyectarlas. | Media |

## 4. Principio de diseño que resuelve G5: la demostración debe enseñar con cualquier resultado

En vez de «el modelo falla así», cada demostración se diseña con un **resultado verificable por el público** y dos ramas:

- **El modelo se equivoca:** se muestra cómo lo detectó la comprobación.
- **El modelo acierta:** se muestra qué dato lo hizo posible (la instrucción, el documento) y se prueba una variante más difícil (la pregunta floja, el dato oculto, el documento sin la respuesta).

Y un complemento que no depende de ningún modelo: **ejercicios de auditoría sobre una respuesta congelada**. Se entrega al público una respuesta de IA (real con captura, o construida y rotulada como tal) que contiene un error de cada tipo: dato inventado, cosa omitida, cuenta mal hecha, acuerdo servil. Su tarea es encontrarlos con la fuente delante. Esto se puede repetir idéntico, calificar y usar como prueba de salida.

## 5. Propuesta: estructura nueva (120 min, clase virtual)

Principio rector: **auditar antes de explicar; cada concepto aparece cuando un fallo concreto lo pide.**

| Bloque | Min | Qué pasa | Conducta que entrena |
| :-- | :-: | :-- | :-: |
| 0 · Reto | 8 | La factura en pantalla. 90 s con calculadora: ¿qué renglón está mal? (chat). Se muestra una respuesta de IA que dice «correcto». Conclusión en una frase: *una respuesta vale lo que puedas comprobar.* Tres verbos como objetivos: pedir, verificar, proteger. | Verificar |
| 1 · Una idea | 10 | «Calcula qué sigue». Prueba en vivo: se le pide un dato que no está en ningún documento. Tres consecuencias, una por diapositiva: inventa con el mismo tono, no sabe lo que no se le dio, tiende a coincidir. Cada una con su prueba de 1 minuto. | Verificar |
| 2 · Cuatro auditorías | 40 | Una por tipo de fallo, 10 min cada una: **omisión** (acta), **fidelidad ≠ verdad** (contrato), **cuenta mal hecha** (factura), **acuerdo servil** (reclamo). En cada una: predicen, **todos ejecutan a la vez** en su herramienta, comparan en el chat, se corrige con una sola instrucción. Fallback: respuesta congelada. | Pedir + verificar |
| Pausa | 5 | | |
| 3 · Pedir bien | 12 | La instrucción de cuatro partes **se arma con lo que se corrigió en las auditorías** (fuente, tarea, reglas, formato). Una sola diapositiva de iterar por versiones. | Pedir |
| 4 · Cuánto verificar y qué no pegar | 10 | Matriz: costo de equivocarse × costo de comprobar → qué revisar y cuánto. Más datos: anonimizar, qué app guarda qué. | Verificar + proteger |
| 5 · Tu caso | 25 | Cada persona (o pareja) elige una tarea de su cargo, escribe la instrucción, la ejecuta, la audita y la corrige una vez. Se comparte un hallazgo por el chat. Reemplaza las dos diapositivas de roles: la lista de tareas de un cargo es el primer paso del ejercicio. | Las tres |
| 6 · Salida | 10 | Auditoría de una respuesta congelada nueva (cuatro errores, fuente a la vista); se corrige por chat. Un compromiso por persona: qué voy a hacer esta semana. Una diapositiva final con las tres conductas y la regla de cuánto verificar. | Evaluación |
| Margen | 5 | Fallas de conexión. | |

**Diapositivas:** unas 14, más las hojas de auditoría (la factura, el acta, el contrato, el reclamo, las respuestas congeladas) como materiales aparte.

### Destino de las 27 diapositivas de la v2

| Actual | Veredicto |
| :-- | :-- |
| 1 Portada | Conservar, 1 min. |
| 2 Misma factura | Rehacer como reto (bloque 0). |
| 3 Regla del colegio | Eliminar; la regla sale del reto, los objetivos pasan a tres verbos. |
| 4 Computador e instrucciones | Eliminar; el matiz «una frase admite varias lecturas» pasa a una línea en «Pedir bien». |
| 5 Seis tareas | Eliminar; las tareas se ven en las auditorías. |
| 6 Calcula qué sigue | Conservar, con prueba en vivo (bloque 1). |
| 7 Alucinación | Fusionar con 6 como primera consecuencia. |
| 8 Ventana de contexto | Pasar a nota de la auditoría 1 (chat largo) y al anexo. |
| 9 No se modifica con tu chat | Pasar a bloque 4 (datos): es una cuestión de privacidad. |
| 10 Complacencia | Conservar como consecuencia 3 y ligar a la auditoría 4. |
| 11 Búsqueda y archivos | Fusionar con la regla «comprueba contra la fuente». |
| 12 Cuatro partes + 13 Versiones | Fusionar en bloque 3, después de las auditorías. |
| 14 Revisar en 30 s | Reemplazar por la matriz de cuánto verificar (bloque 4); las cuatro preguntas pasan a la hoja de auditoría. |
| 15 Datos | Conservar, ampliar. |
| 16 Pausa | Conservar. |
| 17 y 23 Roles | Fusionar en el primer paso de «Tu caso». |
| 18–21 Demostraciones | Rehacer como auditorías con participación simultánea y respaldo congelado. |
| 22 Tarea opcional (oculta) | Pasa a ser el bloque 5, visible. |
| 24 Tres escuelas | Eliminar de la presentación; una línea en el cierre o lectura opcional verificada. |
| 25 Cómo prepararse | Reducir a un compromiso individual en el bloque 6. |
| 26 Cierre | Reemplazar por la salida con evaluación. |
| 27 Anexo | Conservar. |

### Qué hacer con la v1
Retirarla como taller de dos horas. Su contenido «por dentro» (neurona, entrenamiento, atención) se puede mantener como una **sesión opcional aparte de 40–45 minutos** para quien quiera entender el mecanismo, sin que condicione al taller principal. Esto resuelve G10: una sola presentación base más un módulo.

## 6. Riesgos de esta propuesta (el adversario también la ataca)

| # | Riesgo | Mitigación |
| :-: | :-- | :-- |
| R1 | **Que todos ejecuten a la vez** exige que todos tengan herramienta y conexión. | Plan B: el presentador ejecuta y comparte pantalla; respuestas congeladas. |
| R2 | **Se pierde la «magia» del mecanismo** que algunos asistentes (perfil técnico) esperan. | Módulo opcional «por dentro» y anuncio previo; una diapositiva de «lo que no veremos». |
| R3 | **Respuestas congeladas construidas** pueden parecer trucadas. | Rotularlas con claridad («ejemplo construido») y, donde se pueda, usar capturas reales con fecha y modelo. |
| R4 | **El bloque «Tu caso» de 25 min** depende de que traigan un caso. | Casos de respaldo por rol; sin datos personales. |
| R5 | **Cuatro auditorías de 10 min** es ajustado. | La cuarta (reclamo) es la omitible, como ya está en la guía. |
| R6 | **Hay que construir materiales nuevos** (respuestas congeladas, hoja de auditoría). Costo real. | Se aprovechan los casos ya hechos: acta, contrato, factura, reclamo. |
