# Guía del Instructor: IA — Entender para no depender

* **Duración total:** 120 minutos (55 de fundamentos + 5 de pausa + 60 de práctica con casos reales).
* **Tono:** Cercano, conversacional y aterrizado al contexto colombiano, con rigor conceptual sin tecnicismos innecesarios.
* **Meta:** Que cada participante pueda desarmar cualquier sistema de IA en sus partes y aplicarlo hoy mismo, protegiendo sus datos y su criterio.
* **Presentación:** `taller_ia_entender_para_no_depender.pptx` (17 diapositivas). Cada bloque de esta guía indica la diapositiva exacta y los minutos asignados.
* **Guion completo:** `guion_presentador_taller_ia.md` (también en las notas del presentador). Los riesgos y gaps de la presentación están en `analisis_adversario_taller_ia.md`.
* **Pausa:** 5 minutos tras la diapositiva 10. Por eso el Bloque 1 dura 55 minutos efectivos.

---

## Reglas de Oro Antes de Empezar (Logística y Privacidad)

1. **Protocolo de privacidad en 30 segundos (Ley 1581 / Habeas Data):** Antes del Bloque 2, advierte que **nadie suba cédulas, números de cuenta, historias clínicas ni contratos confidenciales sin tapar nombres y datos sensibles**, o que usen el *Kit de Emergencia* del final.
2. **Plan B sin cuenta o sin Wi-Fi:** Quien no tenga cuenta creada puede entrar a **duck.ai** (sin registro) o trabajar en parejas. Si falla internet, proyecta los ejercicios desde tu equipo como demo guiada.
3. **Control de niveles en sala:** Si un perfil técnico pregunta por fórmulas, invítalo a revisar la ecuación de la diapositiva 5 y el esquema de la neurona de la 6 sin frenar el ritmo del grupo.

---

## Diseño para distintos cerebros

No adaptamos el taller a "estilos de aprendizaje" (visual, auditivo, kinestésico): la evidencia no respalda que enseñar en el estilo preferido de cada persona mejore lo que aprende. Lo que sí funciona para todos es presentar cada idea **con palabras e imagen a la vez**, dar **estructura y tiempos visibles**, y ofrecer **varias formas de participar**. Es el enfoque del Diseño Universal para el Aprendizaje (DUA).

| Principio | Cómo se aplica en el taller |
| :-- | :-- |
| **Palabra + imagen** | Diagramas en las diapositivas 4 (casos → patrón; datos que dejan por fuera al independiente), 5 a 8 (error, neurona, red, Transformer), 9 (atención en U, candado y libreta, pulgar arriba), 10 (barra de riesgo 87 %) y 11 (antes y después de anonimizar). |
| **Describe en voz alta** | Cada gráfico tiene en el guion una frase para describirlo. Así llega a quien ve mal o está lejos de la pantalla. |
| **Estructura visible** | Los iconos repiten la idea de cada tarjeta. La barra de tiempo de las estaciones (1′ leer, 8′ hacer, 3′ compartir) es idéntica en las cuatro, para quien necesita saber qué viene y cuánto dura. |
| **Modelo de salida** | La estación 1 muestra el esqueleto de la tabla esperada: ayuda a quien se bloquea frente a una instrucción abierta, sin dar la respuesta. |
| **Varias formas de participar** | Hablar en voz alta, escribir en el chat o en un papel, o ser quien audita en la pareja. Nadie está obligado a exponer en público. |
| **Carga y ritmo** | Pausa de 5 minutos, bloques cortos y movimiento entre estaciones. Si alguien necesita levantarse o salir, que lo haga sin pedir permiso. |
| **Elección** | Documento propio anonimizado o caso de prueba; IA con cuenta, duck.ai o en pareja. |
| **Texto para llevar** | Comparte el guion o las diapositivas antes o después: quien procesa mejor leyendo, o tiene dislexia, puede ir a su ritmo. |

**Antes del taller:** prueba la sala con el proyector real (contraste y tamaño de letra desde la última fila), y pregunta en la inscripción si alguien necesita un ajuste (subtítulos, material previo, ubicación cerca de la pantalla).

---

## BLOQUE 1: LA BASE FUNDAMENTAL (55 min + 5 de pausa)

### 1. Apertura y mapa del taller · Diapositivas 1 y 2 (6 min)
* **Qué decir:** *"Hoy abrimos el capó de la IA. No hace falta ser mecánico para saber qué necesita un carro para andar; hoy veremos las piezas básicas para que nadie nos eche cuento y sepamos usarla con criterio."*
* **Interacción:** *"Levanten la mano: ¿quién usó ChatGPT o Gemini esta semana para un correo, una duda o un trabajo?"* Conecta sus ejemplos con los dos bloques: una hora para entender el motor y una hora para practicar en cuatro estaciones de 12 minutos.
* **Enfatiza:** la regla de privacidad de la diapositiva 2 antes de cualquier ejercicio.

### 2. Las seis tareas que ya funcionan · Diapositiva 3 (6 min)
* **Qué decir:** *"No hace falta programar. La ventaja está en reconocer qué tipo de tarea tienes entre manos y pedirla bien."*
* **Dinámica:** pide tres ejemplos del grupo y ubícalos en una de las seis familias: ordenar el caos, revisar documentos, leer fotos y facturas, redactar con el tono justo, probar argumentos y armar plantillas o fórmulas.

### 3. Cerebro, datos y matemática · Diapositivas 4 y 5 (13 min)
* **Qué decir (diap. 4):** *"Aprender en nuestro cerebro es estructurar experiencias previas para decidir rápido. Un médico veterano cruza síntomas, exámenes y miles de historias clínicas para dar un diagnóstico. Sin datos no hay aprendizaje, y si los datos tienen sesgos, la decisión falla."*
* **Pregunta dinamizadora:** *"¿Qué pasa si un banco en Colombia entrena su sistema de crédito solo con empleados de nómina fija y evalúa a un trabajador independiente?"* Cierre: lo rechaza injustamente porque su realidad no está representada en los datos.
* **Qué decir (diap. 5):** *"La máquina convierte el mundo en números y entrena por ensayo y error. Como en una curva de tostión de café: mides temperatura y tiempo, pruebas el resultado, ajustas las perillas y repites hasta reducir el error."*
* **Nota sobre la fórmula:** $w_{\text{nuevo}} = w - \alpha \frac{\partial E}{\partial w}$ simplemente significa *"ajustar cada peso en la dirección en que baja el error"*. No hay que resolverla para usar la IA con criterio.

### 4. Neurona y red neuronal · Diapositivas 6 y 7 (10 min)
* **Qué decir (diap. 6):** *"Inspirados en las dendritas y el axón, una neurona virtual recibe datos numéricos, los multiplica por su peso de importancia, suma un umbral y decide si activa una salida ($y = f(\sum x_i w_i + b)$). Sola es una cuenta sencilla; conectada en millones de capas permite reconocer rostros, voz o texto."*
* **Qué decir (diap. 7):** *"Las primeras capas captan detalles sueltos; las del medio los combinan en ideas más complejas; la última entrega una probabilidad. No hay reglas escritas a mano: todo está en millones de pesos ajustados con ejemplos."*

### 5. LLMs: Transformer, ventana y complacencia · Diapositivas 8 y 9 (12 min)
* **Qué decir (diap. 8):** *"Un modelo de lenguaje parte el texto en tokens, usa autoatención para que cada token mire a los demás y calcula el siguiente más probable. Eso explica que distinga 'banco del río' de 'ir al banco', pero también que invente una fecha verosímil cuando no tiene el contrato real."*
* **Precisión conceptual:** la IA **no comprende como una persona**; calcula probabilidades token por token. Evita decir "no siente ni entiende" sin matiz: el punto es que no tiene intención ni comprensión humana.
* **Qué decir (diap. 9):** tres límites que explican muchos de los errores: la ventana de contexto se llena y pierde detalles enterrados; los pesos no cambian con tu conversación (la memoria es de la app, no del modelo); y el ajuste final la premia por ser amable, así que tiende a darte la razón.
* **Ejemplo en pantalla:** ante *"El contrato vence en…"*, el modelo asigna porcentajes (30 días, diciembre, 2029) y elige entre las continuaciones más probables, no la verdadera. Sin el contrato, las tres son inventadas, incluida la más probable.

### 6. Desarmar cualquier IA en 4 preguntas · Diapositiva 10 (8 min)
* **Ejercicio de cierre teórico (antifraude bancario):** que el grupo responda antes de mostrar las respuestas.
  1. **¿Con qué datos aprendió?** Millones de pagos legítimos y robos reportados: horarios, montos, comercios y ciudades habituales.
  2. **¿Qué estructura o patrón usa?** Compara la compra de este segundo contra tu rutina histórica para detectar saltos bruscos.
  3. **¿Qué entrega exactamente?** No sabe si eres tú: calcula un puntaje de riesgo, por ejemplo 87% de probabilidad de clonación.
  4. **¿Dónde falla y cuánto cuesta el error?** Falla cuando viajas o compras algo atípico; bloquea la tarjeta y exige validación humana.
* **Cierre:** *"Cada pregunta que no puedas responder es una razón para verificar más."* No digas "no confíes": de ChatGPT o Gemini casi nadie sabe con qué datos aprendieron, y aun así los usamos en el bloque 2 verificando.
* **Pausa de 5 minutos** antes de la diapositiva 11.

---

## BLOQUE 2: APLICACIONES EN LA VIDA REAL (60 min)

Organiza al grupo en parejas o tríos. Recuerda el **protocolo de privacidad** antes de arrancar.

### 7. Método de 4 partes y cuidado de datos · Diapositiva 11 (7 min)
* **Qué decir:** *"Para pedir bien: fuente o situación, tarea puntual, reglas y límites, formato de salida. Y para revisar rápido: separa lo textual de lo supuesto, pide cita exacta y verifica números antes de decidir."*
* **Privacidad:** anonimiza nombres, cédulas, direcciones, cuentas e historias clínicas antes de pegar cualquier documento. Si alguien no quiere usar archivos propios, que trabaje con los casos de prueba del taller.
* **Frase de cierre:** *"La IA te ayuda a pensar; la responsabilidad sigue siendo tuya."*

### 8. Herramientas por modalidad · Diapositiva 12 (2 min)
* **Qué decir:** *"Esta diapositiva es de consulta, no de memorización. Las herramientas cambian; el criterio para elegir no: qué formato tengo, qué formato necesito, qué tan sensible es el dato y cómo voy a verificar el resultado."*

### Estación 1 · Matriz de compromisos y riesgos · Diapositiva 13 (12 min)
* **Qué hacer (9 min):** pegar una minuta larga, acta de copropiedad o cadena de correos de proyecto (o usar el Caso 1 del Kit).
* **Prompt:** *"Lee este texto y arma una tabla con 4 columnas: 1) Tarea o acuerdo, 2) Responsable, 3) Fecha límite, 4) Riesgo si se atrasa (cita la frase del texto que lo respalda). Si un dato no aparece explícito, escribe 'Por definir' sin inventar nada."*
* **Puesta en común (3 min):** validar qué acuerdos implícitos detectó y qué dato quedó "Por definir". El cuello de botella del caso está entre la incapacidad de Pedro y el vencimiento del viernes.

### Estación 2 · Auditoría de contratos o pólizas · Diapositiva 14 (12 min)
* **Qué hacer (9 min):** subir un contrato de servicios, arrendamiento, seguro o pliego (tapando datos personales) o usar el Caso 2 del Kit.
* **Prompt:** *"Basándote únicamente en este texto y citando la cláusula exacta, dime: 1) Cómo se renueva, 2) Con cuántos días debo avisar para salir, 3) Qué multa aplica si me voy antes. Si algo no está escrito, responde 'No consta en el fragmento'."*
* **Puesta en común (3 min):** compartir una cláusula riesgosa detectada. *Lección:* exigir cita exacta y permitir "No consta" frena las invenciones. Agrega la pregunta trampa de la tubería (diapositiva 14): no está en el fragmento, así que la respuesta correcta es "No consta".

### Estación 3 · Desglose y verificación de facturas · Diapositiva 15 (12 min)
* **Qué hacer (9 min):** subir foto de una factura con IVA y retenciones, cuenta de cobro o gráfica (sin datos bancarios reales) o usar el Caso 3 del Kit.
* **Prompt:** *"Desglosa cada concepto en una tabla, haz la suma y la resta paso a paso, y dime si el neto a pagar reportado cuadra y cuánto es la diferencia. No repitas el total impreso."*
* **Puesta en común (3 min):** cálculo correcto del caso: $2.500.000 + $475.000 − $100.000 = **$2.875.000**. El neto a pagar reportado es $2.975.000, así que hay **$100.000 de más**. *Lección:* la IA puede repetir el total impreso sin calcular; tu verificación decide.

### Estación 4 · Simulador de reclamo o negociación · Diapositiva 16 (12 min)
* **Qué hacer (9 min):** redactar en 4 líneas una propuesta comercial, solicitud de aumento o derecho de petición ante un cobro injustificado (o usar el Caso 4 del Kit).
* **Prompt:** *"No me des la razón. Actúa como el área jurídica del operador: dime 3 razones para negar mi reclamo, qué pruebas debo adjuntar y cómo reformularlo sin perder firmeza."*
* **Puesta en común (3 min):** cada pareja comparte una objeción que no había previsto. *Lección:* usa la IA como espejo crítico, no como porrista.

---

## Cierre del Taller · Diapositiva 17 (3 min)
* **Qué decir:** *"Detrás de cada IA hay datos, estructura y números. Entenderlo te quita el miedo y la dependencia: la máquina procesa volumen y patrones, pero el criterio, la verificación y la responsabilidad siguen siendo tuyos."*
* **Pregunta de salida:** *"En una frase: ¿qué es lo primero que vas a probar mañana con lo que aprendiste hoy?"* Pide una acción concreta y pequeña, no una intención vaga.

---

## Anexos para el Instructor (Respuestas Rápidas y Kit de Datos)

### A. Respuestas a 4 preguntas difíciles del público
1. **"¿La IA aprende cada vez que yo le hablo?"** → *No en tiempo real. Sus pesos quedaron congelados al terminar el entrenamiento; solo lee lo que pones en el chat actual (ventana de contexto), aunque algunas plataformas guardan conversaciones para futuros entrenamientos si no desactivas esa opción.*
2. **"Si un banco o empresa usa IA y se equivoca conmigo, ¿quién responde?"** → *La empresa o persona que toma la decisión. El modelo entrega una probabilidad, pero la responsabilidad legal y ética nunca se delega al algoritmo.*
3. **"¿Cuándo puedo confiar y cuándo debo revisar todo?"** → *Regla del costo de error: si falla resumiendo ideas, el costo es bajo; si falla en impuestos, salud, contratos o leyes colombianas, el costo es alto y exige revisión humana al 100%.*
4. **"¿Esto nos va a quitar el trabajo?"** → *Quita tareas repetitivas de copiar, resumir y cruzar formatos; multiplica el valor de quien sabe hacer buenas preguntas, auditar resultados y tomar decisiones con contexto.*

### B. Kit de Emergencia (textos listos para copiar y pegar en sala)
Los textos coinciden palabra por palabra con los de las diapositivas 13 a 16, para que lo proyectado y lo pegado en el chat sea idéntico.

* **Caso 1 (Minuta caótica):** *"Carlos dice que el proveedor de cámaras manda la cotización el martes, pero falta aprobar el presupuesto. Laura avisa que si no firmamos antes del viernes se pierde el descuento del 12%. Pedro quedó de revisar el contrato viejo, pero está incapacitado hasta el jueves."*
* **Caso 2 (Cláusula contrato):** *"Cláusula 8ª: El presente contrato tendrá vigencia de 12 meses prorrogables automáticamente por igual término salvo aviso escrito con 90 días de antelación. En caso de entrega anticipada por el arrendatario, pagará una multa equivalente a 3 cánones vigentes."* Para la pregunta trampa, agrega al final del prompt: *"4) ¿Quién paga el arreglo de una tubería?"*. La respuesta correcta es "No consta en el fragmento".
* **Caso 3 (Datos factura):** *"Subtotal servicios: $2.500.000 | IVA 19%: $475.000 | Retefuente 4%: -$100.000 | Neto a pagar reportado en la tirilla: $2.975.000."* **Solo para el instructor (no lo pegues):** la tirilla tiene un error intencional. Neto a pagar correcto: **$2.875.000**; diferencia: **$100.000**.
* **Caso 4 (Reclamo):** *"Señores operador de internet: llevo 5 días sin servicio en mi local, puse 3 reportes y llegó la factura completa. Exijo el descuento de esos días y la cancelación sin multa porque ustedes incumplieron primero."*
