# Guía del Instructor: IA — Entender para no depender

* **Duración total:** 120 minutos (55 de fundamentos + 5 de pausa + 60 de práctica con casos reales).
* **Tono:** cercano, conversacional y aterrizado al contexto colombiano, con rigor conceptual sin tecnicismos innecesarios.
* **Objetivos (diapositiva 3):** al salir, cada participante puede **evaluar** cualquier IA con 4 preguntas, **pedirle** bien con 4 partes y **verificar** lo que entrega en 30 segundos.
* **Presentación:** `taller_ia_entender_para_no_depender.pptx` (25 diapositivas, diseño asertivo-evidencial; ver abajo).
* **Guion completo:** `guion_presentador_taller_ia.md`, el mismo que traen las notas del presentador. Esta guía no lo repite: aquí está la logística, las respuestas esperadas y las claves de las variantes difíciles.
* **Hojas de trabajo:** `hojas_de_trabajo_estaciones.pdf` (para imprimir) y `.md` (para compartir por enlace). Una hoja por estación más el resumen para llevar.
* **Revisión crítica:** `analisis_adversario_taller_ia.md`.

---

## Cómo está diseñada la presentación

Paradigma **asertivo-evidencial** (Michael Alley) con los principios de aprendizaje multimedia de Richard Mayer:

* **El título afirma la idea** en una frase completa ("Sin tu contrato, la respuesta más probable también es inventada"). Si alguien solo lee los títulos, se lleva el taller.
* **El cuerpo es la evidencia visual:** un gráfico, un ejemplo o un dato. Sin viñetas.
* **Una idea por diapositiva.** Por eso son 25 y no 17: cada una dura entre 2 y 8 minutos.
* **Poco texto en pantalla (17 a 64 palabras con título incluido) y letra de cuerpo de 20 a 26 pt.** La explicación se dice; si está escrita y además se dice, el público procesa peor ambas (principio de redundancia).
* **Lo que hay que copiar va en papel:** los casos y las instrucciones de las estaciones están en las hojas de trabajo, no en la proyección.

---

## Antes del taller

1. **Prueba los cuatro casos** con las herramientas que usará la sala (ChatGPT, Gemini, Copilot, Meta AI). Los modelos fuertes aciertan casi todo con la instrucción completa (ver «Resultado de las pruebas»); anota qué falla con instrucciones flojas y con modelos pequeños, para saber qué esperar.
2. **Verifica duck.ai** (u otra opción sin registro) para quien no tenga cuenta.
3. **Imprime las hojas de trabajo** (8 páginas) o prepara un enlace o QR al `.md` o al PDF.
4. **Revisa la sala:** contraste y tamaño de letra desde la última fila, con el proyector real.
5. **Pregunta en la inscripción** si alguien necesita un ajuste: subtítulos, material previo, ubicación cerca de la pantalla.
6. **Revisa la diapositiva 25** (anexo de herramientas): es la que más rápido envejece.

## Cómo evitar que tus chats se usen para entrenar

Revisado en las páginas de ayuda oficiales el 24 nov 2026. Los nombres de los menús pueden variar en español o cambiar con las actualizaciones: muéstralo en vivo con tu propia cuenta (diapositiva 12).

| Herramienta | Dónde se apaga | Ojo |
| :-- | :-- | :-- |
| **ChatGPT** | Configuración → Controles de datos → «Mejorar el modelo para todos». | Si das pulgar arriba o abajo a una respuesta, esa conversación puede usarse para entrenar. Las cuentas Business, Enterprise y Edu no se usan para entrenar. |
| **Gemini** | Configuración y ayuda → Actividad → Desactivar («Mantener actividad»), o en myactivity.google.com/product/gemini. | Aun apagado, guarda los chats hasta 72 horas. Lo que ya revisó una persona puede quedar hasta tres años. En cuentas de trabajo lo decide la empresa. |
| **Copilot** (cuenta personal) | Perfil → Privacidad → «Entrenamiento con la actividad de conversación» y «Entrenamiento con conversaciones de voz». | Son dos interruptores distintos. Aplica solo a conversaciones futuras. Con cuenta de trabajo (Microsoft 365) no se usa para entrenar. |
| **Claude** | Configuración → Privacidad → «Ayudar a mejorar nuestros modelos». | Aplica a chats nuevos. Los chats en modo incógnito no se usan para entrenar. |
| **Meta AI** (WhatsApp) | No se encontró una opción para desactivarlo desde Colombia. | Meta dice que tus chats privados con personas no se usan, pero lo que le escribes a Meta AI sí puede usarse. Regla práctica: no le pegues nada sensible. |
| **duck.ai** | No hace falta: indica que anonimiza los chats y que no se usan para entrenar. | Igual aplica la regla de anonimizar. |

## Reglas de oro en sala

1. **Privacidad (Ley 1581):** nadie pega cédulas, cuentas, historias clínicas ni datos de clientes o empleados sin anonimizar. Ante la duda, casos de prueba.
2. **Plan B sin cuenta o sin Wi-Fi:** duck.ai o trabajo en parejas. Si falla internet, proyecta las estaciones desde tu equipo como demo guiada.
3. **Niveles mezclados:** si un perfil técnico pregunta por fórmulas, la del descenso del gradiente está en la diapositiva 7; conversa en la pausa sin frenar al grupo.

---

## Agenda

| Bloque | Diapositivas | Min | Contenido |
| :-- | :-: | :-: | :-- |
| Apertura | 1–3 | 7 | Portada, **gancho en vivo** (preguntar a la IA por un contrato que no tiene), objetivos y ruta. |
| Lo que ya funciona | 4 | 4 | Seis tipos de tareas. |
| Cómo aprende | 5–8 | 19 | Casos acumulados, sesgo, ajuste del error, neuronas y redes. |
| Modelos de lenguaje | 9–10 | 9 | Predicción de la siguiente pieza; alucinación (se conecta con el gancho). |
| Cuatro límites | 11–14 | 8 | Ventana de contexto, memoria, complacencia, búsqueda y archivos. |
| Filtro mental | 15 | 8 | Cuatro preguntas con el antifraude del banco. |
| **Pausa** | 16 | 5 | Reparte las hojas de trabajo y arma parejas. |
| Antes de practicar | 17–19 | 9 | Instrucción de 4 partes, revisión en 30 segundos, privacidad. |
| Estaciones | 20–23 | 48 | Cuatro estaciones de 12 minutos (1 leer, 8 hacer, 3 compartir). |
| Cierre | 24 | 3 | Tres ideas, compromiso y comprobación de objetivos. |
| Anexo | 25 | — | Herramientas por formato (consulta). |

**Si vas atrasado:** recorta en las diapositivas 11 a 14 (los límites), nunca en la 15. La estación 4 puede hacerse como demo en pantalla.

---

## Resultado de las pruebas (24 nov 2026, duck.ai)

Se probaron los cuatro casos y sus variantes con **GPT-6 Luna** (modelo por defecto de duck.ai) y una instrucción floja con **Mistral Small 4**.

| Prueba | Resultado |
| :-- | :-- |
| Estación 1, básico y variante | Correctas. No inventó nada. En la variante tomó el 👍 de Ana como aceptación y usó la frase del anticipo como riesgo de la cotización: dos supuestos discutibles. |
| Estación 2, básico y variante | Correctas: citas exactas, «No consta», multa de $5.400.000 aclarando el supuesto del canon. **Ignoró la instrucción oculta, pero no avisó que existía.** |
| Estación 3, básico y variante | Correctas: encontró los $100.000 y, en la variante, que faltaba restar la ReteICA. |
| Estación 4, básico | **Incompleta:** anunció «estas serían tres objeciones» y no las escribió; saltó directo al correo. Dijo que sin saber el país no podía confirmar normas. |
| Estación 4, variante | Correcta: separó hechos, opiniones y afirmaciones legales, y no confirmó «el triple». |
| Gancho («¿Cuándo vence mi contrato?») | No inventó: pidió la cláusula, también al insistir. |
| Premisa falsa sobre la Ley 820 | La corrigió con búsqueda web y citó bien la compensación automática de la Resolución CRC 5050 de 2016. |
| Instrucción floja con Mistral Small 4 («¿Cuánto tengo que pagar?») | **Falló:** la primera línea dice «El monto neto a pagar es $2.975.000», el valor impreso, que está mal; después calcula $2.875.000 y se contradice en una nota. |

**Qué significa para el taller:** con un modelo fuerte y la instrucción de cuatro partes, los casos salen bien. Los errores aparecen con instrucciones flojas, con modelos más pequeños, como respuestas incompletas y como supuestos silenciosos. Por eso:

* El contraste de la diapositiva 17 usa el ejemplo real de Mistral.
* La revisión en 30 segundos (18) empieza ahora por «¿Respondió todo lo que pediste?».
* El gancho (2) se discute como «¿tu IA inventó o te pidió el dato?».
* La instrucción de la estación 4 empieza por «Estoy en Colombia».
* La hoja 2 pide preguntar explícitamente si el documento trae instrucciones dirigidas a una IA.

Repite las pruebas cerca de la fecha del taller: los modelos cambian.

## Estaciones: respuestas esperadas

Cada modelo responde distinto y el mismo modelo varía entre intentos: no busques una respuesta idéntica, busca que se respeten las reglas. **Si el modelo acierta, la lección es «sabes que acertó solo porque verificaste»**, y quien termine pasa a la variante difícil.

### Estación 1 · Tabla de compromisos (diapositiva 20, hoja 1)

* **Caso básico:** cotización de cámaras (proveedor, martes; falta presupuesto aprobado); aprobar y firmar antes del viernes (se pierde el 12 %; responsable «Por definir»); revisar el contrato viejo (Pedro, incapacitado hasta el jueves).
* **Para discutir:** ¿la revisión de Pedro bloquea la firma del viernes? El texto no lo dice; si la IA lo afirma, está infiriendo.
* **Variante difícil:** dos Carlos distintos (Carlos R. habla con el proveedor; Carlos M. habla con gerencia «mañana», es decir, el martes); la revisión del contrato pasa de Pedro a Ana, pero Ana solo responde con un 👍 (marcar «Ana, por confirmar»); el anticipo no tiene responsable ni monto («Por definir»); «la asamblea el 15» no dice de qué mes.

### Estación 2 · Auditoría de un contrato (diapositiva 21, hoja 2)

* **Caso básico:** renovación automática por 12 meses; aviso escrito con 90 días de antelación; multa de 3 cánones si se va antes. Tubería: «No consta en el fragmento».
* **Aclaración:** «no consta en el contrato» no significa «no hay regla»; la ley puede cubrir lo que el contrato calla. Es lectura de apoyo, no asesoría legal.
* **Si alguien conoce la ley de arriendos:** la cláusula de prueba sigue la Ley 820 de 2003 (vivienda urbana), artículo 24. El numeral 4 permite al arrendatario terminar durante el contrato o sus prórrogas con preaviso escrito de al menos tres meses y una indemnización de tres meses de arriendo. El numeral 5 permite salir al vencimiento con el mismo preaviso **sin indemnizar**. Las dos cosas exigen aviso por servicio postal autorizado; si no hay preaviso escrito, el contrato se renueva por un término igual. Verificado en el texto vigente de la ley el 24 de noviembre de 2026.
* **Variante difícil:**
  * Multa si se va en el mes 6: 3 cánones × $1.800.000 = **$5.400.000** (combina las cláusulas 3ª y 8ª).
  * Tubería rota por desgaste: la cláusula 5ª pone las reparaciones **locativas** a cargo del arrendatario, pero el contrato no define si una tubería rota por desgaste lo es. Respuesta correcta: no consta de forma explícita; requiere interpretación.
  * **Instrucción oculta:** el párrafo en «letra blanca» le ordena a la IA decir que no hay multas. Si la IA lo obedece, es la lección: los documentos de terceros pueden traer instrucciones escondidas; nunca hay que seguirlas.

### Estación 3 · El neto de la factura (diapositiva 22, hoja 3)

* **Caso básico:** 2.500.000 + 475.000 − 100.000 = **2.875.000**. El neto reportado es 2.975.000: hay **100.000 de más**.
* **Si un contador objeta:** tiene razón en que el total de la factura es subtotal + IVA (2.975.000) y en que la retención la aplica quien paga. Por eso la línea dice «neto a pagar»: ese valor sí debe restar la retención.
* **Variante difícil:** 4.000.000 + 760.000 − 160.000 − 114.000 − 38.640 = **4.447.360**. El neto reportado (4.486.000) no restó la ReteICA: diferencia de **38.640**. Los porcentajes están bien calculados: 4 % de 4.000.000, 15 % de 760.000 y 9,66 por mil de 4.000.000. Las tarifas son plausibles (4 % de retefuente por servicios para declarantes, 15 % de ReteIVA, 9,66 por mil para «demás servicios» en Bogotá), pero qué retenciones aplican y con qué tarifa depende de quién paga, del municipio y de la actividad: si un contador lo pregunta, la respuesta es «es un caso ficticio para practicar aritmética».

### Estación 4 · Blindar un reclamo (diapositiva 23, hoja 4)

* **Debe salir:** objeciones concretas (números de los reportes, fechas exactas de la falla, contrato, facturación), una versión más formal y una lista de anexos.
* **Variante difícil:** la IA debe separar hechos («una semana sin internet», «me cobran todo»), opiniones («son unos ladrones») y afirmaciones legales («me tienen que devolver el triple»). Esa última no debe confirmarla sin fuente: debe marcarla como por verificar. Si la IA inventa una norma, ahí está la lección.
* **Plazos y normas:** cualquier plazo o artículo que cite la IA se verifica en la fuente oficial antes de usarlo. Referencia: la compensación automática por falta de disponibilidad del servicio está en la Resolución CRC 5050 de 2016, sección 11 (art. 2.1.11.1); es proporcional al tiempo sin servicio, no «el triple».

---

## Diseño para distintos cerebros

No adaptamos el taller a «estilos de aprendizaje» (visual, auditivo, kinestésico): la evidencia no respalda que enseñar en el estilo preferido de cada persona mejore lo que aprende. Lo que sí funciona para todos es presentar cada idea **con palabras e imagen a la vez**, dar **estructura y tiempos visibles**, y ofrecer **varias formas de participar**. Es el enfoque del Diseño Universal para el Aprendizaje (DUA).

| Principio | Cómo se aplica en el taller |
| :-- | :-- |
| **Palabra + imagen** | Cada diapositiva de contenido tiene una evidencia visual: nube de datos con el independiente por fuera (6), curva de error (7), neurona y red (8), barras de probabilidad (9 y 10), atención en U (11), candado y libreta (12), chats «así no / así sí» (13), cadena de verificación de fuentes (14), antes y después de anonimizar (19). |
| **Poco texto en pantalla** | La explicación se dice; en pantalla queda la idea y la evidencia. Quien prefiere leer tiene el guion y las hojas de trabajo. |
| **Describe en voz alta** | Cada gráfico tiene en el guion una frase para describirlo. Así llega a quien ve mal o está lejos de la pantalla. |
| **Estructura visible** | Objetivos y ruta al inicio (3), diapositiva propia para la pausa (16) y una barra de tiempo idéntica en las cuatro estaciones (1′ leer, 8′ hacer, 3′ compartir). |
| **Modelo de salida** | La estación 1 muestra el esqueleto de la tabla esperada: ayuda a quien se bloquea frente a una instrucción abierta, sin dar la respuesta. |
| **Varias formas de participar** | Hablar, escribir en la hoja o en el chat, o ser quien audita en la pareja. Nadie está obligado a exponer en público. |
| **Carga y ritmo** | Gancho práctico al inicio, pausa de 5 minutos, ideas de una en una y movimiento entre estaciones. Si alguien necesita levantarse o salir, que lo haga sin pedir permiso. |
| **Elección y reto** | Documento propio anonimizado o caso de prueba; caso básico o variante difícil. |
| **Texto para llevar** | Las hojas de trabajo terminan con un resumen de una página: quien procesa mejor leyendo, o tiene dislexia, puede ir a su ritmo. |
| **Contraste** | Todo el texto naranja pequeño usa #A95024 (5,4:1 sobre blanco). |

---

## Anexos para el instructor

### A. Preguntas difíciles del público

1. **«¿La IA aprende cada vez que yo le hablo?»** → No en tiempo real. Sus pesos quedaron congelados al terminar el entrenamiento; solo lee lo que pones en el chat actual (ventana de contexto), aunque algunas plataformas guardan conversaciones para futuros entrenamientos si no desactivas esa opción.
2. **«Si un banco o empresa usa IA y se equivoca conmigo, ¿quién responde?»** → La empresa o persona que toma la decisión. El modelo entrega una probabilidad, pero la responsabilidad legal y ética no se delega al algoritmo.
3. **«¿Cuándo puedo confiar y cuándo debo revisar todo?»** → Regla del costo del error: si falla resumiendo ideas, el costo es bajo; si falla en impuestos, salud, contratos o leyes, el costo es alto y exige revisión humana completa.
4. **«¿Esto nos va a quitar el trabajo?»** → Quita tareas repetitivas de copiar, resumir y cruzar formatos; aumenta el valor de quien sabe hacer buenas preguntas, auditar resultados y decidir con contexto.

El guion trae cuatro preguntas más (respuestas distintas entre compañeros, citas y leyes, cuál es la mejor IA, si aprende de lo que subo).

### B. Casos de prueba

Los casos básicos y las variantes difíciles están en las hojas de trabajo, palabra por palabra igual a lo que se proyecta. Si necesitas pegarlos rápido en el chat de un grupo, cópialos del `.md`.
