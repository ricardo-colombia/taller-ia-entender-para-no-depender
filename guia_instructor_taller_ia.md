# Guía del Instructor (Versión Mejorada): IA — Entender para no depender

* **Duración total:** 2 horas (1 hora de fundamentos + 1 hora de práctica con casos reales).
* **Tono:** Cercano, conversacional y aterrizado al contexto colombiano, con rigor conceptual sin tecnicismos innecesarios.
* **Meta:** Que cada participante pueda desbaratar cualquier sistema de IA en sus partes y aplicarlo hoy mismo protegiendo sus datos y su criterio.

---

## Reglas de Oro Antes de Empezar (Logística y Privacidad)

1. **Protocolo de Privacidad en 30 segundos (Ley 1581 / Habeas Data):** Antes del Bloque 2, advierte que **nadie suba cédulas, números de cuenta, historias clínicas ni contratos confidenciales sin tapar nombres y datos sensibles**, o que usen el *Kit de Emergencia* incluido al final.
2. **Plan B sin cuenta o sin Wi-Fi:** Quien no tenga cuenta creada puede entrar a **duck.ai** (sin registro) o trabajar en parejas. Si falla internet, proyecta los ejercicios desde tu equipo como demo guiada.
3. **Control de niveles en sala:** Si un perfil técnico pregunta por fórmulas, invítalo a revisar las ecuaciones proyectadas en las diapositivas 6, 9 y 11 sin frenar el ritmo del grupo.

---

## BLOQUE 1: LA BASE FUNDAMENTAL (1 Hora)

### 1. Apertura y Mapa del Taller · Diapositivas 1 a 3 (10 min)
* **Qué decir:** *"Hoy abrimos el capó de la IA. No hace falta ser mecánico para saber qué necesita un carro para andar; hoy veremos las piezas básicas para que nadie les eche cuento y sepan usarla con criterio."*
* **Interacción:** *"Levanten la mano: ¿quién usó ChatGPT o Gemini esta semana para un correo, una duda o un trabajo?"* Conecta sus ejemplos con los dos bloques (1 h teoría + 1 h práctica).

### 2. El Cerebro Humano y los Datos · Diapositivas 4 y 5 (10 min)
* **Qué decir:** *"Aprender en nuestro cerebro es estructurar experiencias previas para decidir rápido. Un médico veterano cruza síntomas, exámenes y miles de historias clínicas para dar un diagnóstico. Sin datos no hay aprendizaje, y si los datos tienen sesgos, la decisión falla."*
* **Pregunta dinamizadora:** *"¿Qué pasa si un banco en Colombia entrena su sistema de crédito solo con empleados de nómina fija y evalúa a un trabajador independiente?"* (Cierre: lo rechaza injustamente porque su historial no está representado en los datos).

### 3. Datos, Matemática y Entrenamiento · Diapositivas 6 a 8 (15 min)
* **Qué decir:** *"La máquina convierte el mundo en números, aplica ecuaciones y entrena por ensayo y error. Como en una curva de tostión de café: mides temperatura y tiempo, pruebas el resultado, ajustas las perillas y repites hasta reducir el error al mínimo."*
* **Nota sobre la fórmula (Diap. 6):** Señala la curva de aprendizaje y comenta que $w_{\text{nuevo}} = w - \alpha \frac{\partial E}{\partial w}$ simplemente significa *"ajustar cada peso en la dirección en que baja el error"*.
* **Pausa activa — Scoring de crédito (5 min):** Pregunta al grupo qué variables pesan más para aprobar un crédito comercial (flujo de caja, mora previa, antigüedad, deudas). Cierre: *"Acaban de armar un modelo predictivo: ponderar variables históricas para estimar riesgo."*

### 4. Neurona Real vs. Neurona Virtual · Diapositiva 9 (8 min)
* **Qué decir:** *"Inspirados en las dendritas y el axón del cerebro, una neurona virtual recibe datos numéricos, los multiplica por su peso de importancia, suma un umbral y decide si activa una salida ($y = f(\sum x_i w_i + b)$). Sola es una cuenta sencilla; conectadas en millones de capas permiten reconocer rostros, voz o texto."*

### 5. LLMs y la Verdad Central · Diapositivas 10 y 11 (10 min)
* **Qué decir:** *"Un modelo de lenguaje combina estructura (arquitectura que mira palabras vecinas para distinguir 'banco del río' de 'ir a Davivienda') + valores aprendidos tras leer millones de textos. Pero grábense esto: **la IA no siente ni entiende; calcula probabilidades palabra por palabra**."*
* **Ejemplo en pantalla (Diap. 11):** Muestra cómo ante *"El contrato vence en..."*, el modelo asigna porcentajes y, si no tiene tu contrato real, inventa una fecha creíble (*alucinación por probabilidad*).

### 6. Desbaratar Cualquier IA en 4 Preguntas · Diapositiva 12 (7 min)
* **Ejercicio de cierre teórico (Antifraude bancario):**
  1. **¿Qué datos usa?** Historial de compras, montos, horarios y ubicación.
  2. **¿Qué estructura tiene?** Red que compara tu patrón habitual contra cada nuevo pago.
  3. **¿Qué predice?** Probabilidad de clonación o robo.
  4. **¿Dónde falla?** Te bloquea la tarjeta cuando viajas o compras algo fuera de rutina.

---

## BLOQUE 2: APLICACIONES EN LA VIDA REAL (1 Hora)

Organiza al grupo en parejas o tríos. Recuerda el **Protocolo de Privacidad** antes de arrancar.

### Estación 1 · Matriz de Compromisos y Riesgos · Diapositiva 14 (15 min)
* **Qué hacer (10 min):** Pegar una minuta larga, acta de copropiedad o cadena de correos de proyecto (o usar el Caso 1 del Kit).
* **Prompt:** *"Lee este texto desordenado y extrae una tabla con: 1) Compromiso o decisión, 2) Responsable, 3) Riesgo si se atrasa, 4) Fecha límite. Si falta un dato, pon 'Por definir'."*
* **Puesta en común (5 min):** Validar qué acuerdos implícitos detectó y qué prioridades humanas omitió.

### Estación 2 · Auditoría de Contratos o Pólizas · Diapositiva 15 (15 min)
* **Qué hacer (10 min):** Subir un contrato de servicios, arrendamiento, seguro o pliego (tapando datos personales) o usar el Caso 2 del Kit.
* **Prompt:** *"Basándote únicamente en este documento y citando el numeral exacto, dime: cláusulas de permanencia, multas, condiciones de renovación y exclusiones."*
* **Puesta en común (5 min):** Compartir una cláusula riesgosa detectada. *Lección:* exigir cita exacta frena las invenciones.

### Estación 3 · Desglose Visual de Facturas o Tableros · Diapositiva 16 (15 min)
* **Qué hacer (10 min):** Subir foto de una factura con IVA/retenciones, cuenta de cobro o gráfica (sin datos bancarios reales) o usar el Caso 3 del Kit.
* **Prompt:** *"Extrae todos los ítems de esta imagen en una tabla, desglosa subtotal, IVA y retenciones, y verifica si la suma final cuadra."*
* **Lección rápida:** La red neuronal lee píxeles y estructura números al instante, pero **tú siempre verificas las operaciones finales**.

### Estación 4 · Simulador de Negociación o Reclamo · Diapositiva 16 (15 min)
* **Qué hacer (10 min):** Redactar en 4 líneas una propuesta comercial, solicitud de aumento o derecho de petición ante un cobro injustificado (o usar el Caso 4 del Kit).
* **Prompt:** *"Actúa como un abogado exigente o contraparte difícil. Dime los 3 vacíos lógicos de mi argumento, qué me van a objetar y cómo blindarlo antes de enviarlo."*
* **Lección rápida:** Usar la IA como espejo crítico antes de decidir o enviar.

---

## Cierre del Taller · Diapositiva 17 (5 min)
* **Qué decir:** *"Detrás de cada IA hay datos, estructura y números. Entenderlo te quita el miedo y la dependencia: la máquina procesa volumen y patrones, pero el criterio, la verificación y la responsabilidad siguen siendo tuyos."*
* **Pregunta de salida:** *"En una frase: ¿qué es lo primero que vas a hacer mañana con lo que aprendiste hoy?"*

---

## Anexos para el Instructor (Respuestas Rápidas y Kit de Datos)

### A. Respuestas a 4 Preguntas Difíciles del Público
1. **"¿La IA aprende cada vez que yo le hablo?"** -> *No en tiempo real. Sus pesos quedaron congelados al terminar el entrenamiento; solo lee lo que pones en el chat actual (ventana de contexto), aunque algunas plataformas guardan conversaciones para futuros entrenamientos si no desactivas esa opción.*
2. **"Si un banco o empresa usa IA y se equivoca conmigo, ¿quién responde?"** -> *La empresa o persona que toma la decisión. El modelo entrega una probabilidad, pero la responsabilidad legal y ética nunca se delega al algoritmo.*
3. **"¿Cuándo puedo confiar y cuándo debo revisar todo?"** -> *Regla del costo de error: si falla resumiendo ideas, el costo es bajo; si falla en impuestos, salud, contratos o leyes colombianas, el costo es alto y exige revisión humana al 100%.*
4. **"¿Esto nos va a quitar el trabajo?"** -> *Quita tareas repetitivas de copiar, resumir y cruzar formatos; multiplica el valor de quien sabe hacer buenas preguntas, auditar resultados y tomar decisiones con contexto.*

### B. Kit de Emergencia (Textos listos para copiar y pegar en sala)
* **Caso 1 (Minuta caótica):** *"Reunión comité: Carlos dice que el proveedor de cámaras entrega cotización el martes pero falta aprobar presupuesto. Laura avisa que sin autorización de gerencia antes del viernes se pierde el descuento del 12%. Pedro quedó de revisar el contrato viejo pero está incapacitado hasta el jueves."*
* **Caso 2 (Cláusula contrato):** *"Cláusula 8ª: El presente contrato tendrá vigencia de 12 meses prorrogables automáticamente por igual término salvo aviso escrito con 60 días de antelación. En caso de terminación anticipada por el contratante, pagará el 40% del saldo pendiente como cláusula penal."*
* **Caso 3 (Datos factura):** *"Subtotal servicios: $2.500.000 | IVA 19%: $475.000 | Retefuente 4%: -$100.000 | Total reportado en tirilla: $2.975.000 (Nota: tiene error intencional en la resta para probar si el participante lo detecta)."*
* **Caso 4 (Reclamo):** *"Señores operador de internet, llevo 5 días sin servicio en mi oficina, ya puse 3 reportes y me llegó la factura completa. Exijo descuento de esos días y cancelación sin multa porque ustedes incumplieron primero."*
