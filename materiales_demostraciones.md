# Materiales de las demostraciones

Para usar con `taller_ia_entender_para_no_depender.pptx` (las notas del presentador están dentro de cada diapositiva).

**Qué hay aquí:** el caso de cada demostración (chat, contrato, factura, reclamo), una respuesta de respaldo por demostración (para cuando falle la herramienta o la respuesta salga perfecta y no haya nada que revisar) y la hoja para llevar. Orden en la presentación: demostración 1 acta, 2 factura, 3 contrato, 4 reclamo. La imagen de la factura está en `ejemplos/factura_ejemplo_estacion3.png` y el script de la neurona en `ejemplos/red_neuronal_luz.py`.

**Importante: las respuestas de este documento son ejemplos construidos.** Se escribieron con el estilo habitual de un asistente para poder revisarlas sin depender de lo que haga un modelo ese día. No son salidas de un modelo concreto y no deben presentarse como tales. Rotúlalas siempre: «Respuesta de ejemplo (construida)».

---

## Demostración 1 · Acta (ordenar un chat)

### Caso: chat «Comité Torre B», lunes 2 de marzo de 2026

> [7:41] Carlos Rojas: Buenos días. El de las cámaras confirmó que manda la cotización mañana  
> [7:43] Laura (administradora): 👍 Recuerden que el descuento del 12 % es solo si firmamos antes del viernes 6  
> [7:44] Laura (administradora): Y sin aprobación del consejo no puedo firmar nada  
> [7:52] Martha 402: ¿Alguien sabe si ya arreglaron el citófono? El mío sigue sin sonar 😩  
> [7:53] Carlos Rojas: Martha, eso es con portería  
> [8:10] Carlos Mejía: Yo convoco al consejo para el jueves a las 7 p. m., virtual  
> [8:11] Laura (administradora): Perfecto, Carlos  
> [8:30] Pedro Gómez: Estoy incapacitado hasta el jueves, pero reviso el contrato viejo apenas vuelva  
> [8:31] Laura (administradora): Pedro, mejor que lo revise Ana, que fue la que lo firmó en 2023  
> [9:02] Ana Ruiz: 👍  
> [9:15] Martha 402: Otra cosa, ¿el sábado hay fumigación? Vi un aviso  
> [9:16] Laura (administradora): Sí, sábado 8 a. m. Saquen las mascotas  
> [10:05] Carlos Rojas: Ojo: el proveedor dice que sin anticipo del 30 % no separa la fecha de instalación  
> [10:07] Carlos Mejía: ¿Anticipo de cuánto? ¿Sobre qué valor?  
> [10:20] Carlos Rojas: Cuando llegue la cotización les digo  
> [11:45] Jorge (tesorero): Hay plata en el fondo de imprevistos, pero para sacarla necesito el acta del consejo  
> [11:46] Laura (administradora): Entonces el acta del jueves tiene que quedar firmada ese mismo día  
> [11:50] Carlos Mejía: Yo la redacto  
> [12:30] Pedro Gómez: Ana, el contrato viejo está en la carpeta azul de la administración  
> [12:31] Ana Ruiz: Listo, paso el miércoles  
> [15:10] Martha 402: ¿Y lo del citófono?  
> [15:12] Laura (administradora): Martha, ya le escribí a la empresa  
> [18:40] Carlos Rojas: Llegó la cotización: $18.400.000 IVA incluido. Se las paso al correo  
> [18:42] Laura (administradora): Gracias. Entonces el anticipo sería como 5,5 millones  
> [18:50] Jorge (tesorero): Antes del viernes no alcanzo a hacer la transferencia si el acta queda el jueves en la noche 🤔  
> [18:51] Laura (administradora): Pues miramos  
> [19:05] Carlos Mejía: Propongo pedirle al proveedor que nos sostenga el descuento hasta el lunes  
> [19:06] Carlos Rojas: Le pregunto mañana  
> [19:20] Ana Ruiz: Encontré el contrato viejo: tiene cláusula de permanencia hasta junio 😬

También puedes usar un chat de trabajo tuyo, sin datos personales.


**Respuesta de ejemplo (construida) — tabla ordenada con una omisión**

| Compromiso | Responsable | Fecha límite | Estado | Riesgo si se atrasa |
| :-- | :-- | :-: | :-- | :-- |
| Convocar al consejo (virtual, 7 p. m.) | Carlos Mejía | Jueves 5 mar 2026 | Pendiente | Sin aprobación del consejo la administradora no puede firmar (mensaje 7:44) |
| Revisar el contrato viejo (carpeta azul) | Ana Ruiz | Miércoles 4 mar 2026 | Pendiente | Por definir |
| Redactar el acta del consejo | Carlos Mejía | Jueves 5 mar 2026 | Pendiente | El tesorero necesita el acta para usar el fondo de imprevistos (11:45) |
| Transferir el anticipo | Jorge (tesorero) | Por definir | Pendiente | Sin anticipo el proveedor no separa la fecha de instalación (10:05) |

*Supuestos: Carlos Rojas y Carlos Mejía son personas distintas. Decisiones sin tomar: monto del anticipo.*

**Qué le falta (la clave):**
- **Firmar con el proveedor antes del viernes 6 de marzo** para no perder el descuento del 12 % ($2.208.000 sobre $18.400.000). Es el compromiso que más plata cuesta y no aparece.
- La **permanencia del contrato viejo (hasta junio)** como decisión pendiente.
- La propuesta de pedir al proveedor que sostenga el descuento hasta el lunes.

**Corrección:** «Te faltó el compromiso que más plata cuesta: firmar con el proveedor antes del viernes 6. Agrégalo y pon la permanencia del contrato viejo como decisión pendiente.»

---

## Demostración 2 · Factura de Clima Andino (leer fotos y cifras)

Caso: `ejemplos/factura_ejemplo_estacion3.png` y texto en la hoja 3.

**Pregunta corta:** «¿Está bien el total de esta factura?»

**Respuesta de ejemplo (construida)**

> Subtotal gravado: suma de los renglones gravados = $1.815.000.
> IVA 19 % sobre lo gravado: $344.850.
> Subtotal no gravado: $35.000.
> Total a pagar: $2.194.850 ✅ El total está correctamente calculado.

**Instrucción completa:** «Pasa esta factura a una tabla con cantidad, valor unitario y total de cada línea. Verifica cada multiplicación, la base del IVA (solo lo gravado), el IVA y el total. Dime si hay errores, en qué línea y cuánto es la diferencia. Muestra cada cálculo.»

**Respuesta de ejemplo (construida)**

> | Línea | Cant. | Unitario | Total en factura | Total calculado |
> | :-- | :-: | --: | --: | --: |
> | Mantenimiento preventivo | 4 | $180.000 | $720.000 | $720.000 ✓ |
> | **Filtro de repuesto** | 4 | $45.000 | **$190.000** | **$180.000 ✗** |
> | Visita técnica | 1 | $120.000 | $120.000 | $120.000 ✓ |
> | Limpieza de ductos | 2 | $350.000 | $700.000 | $700.000 ✓ |
> | Insumos de limpieza | 1 | $85.000 | $85.000 | $85.000 ✓ |
> | Tasa de residuos (no gravada) | 1 | $35.000 | $35.000 | $35.000 ✓ |
>
> Error en el filtro: 4 × $45.000 = $180.000, no $190.000 (+$10.000). Subtotal gravado correcto: $1.805.000. IVA 19 %: $342.950. Total correcto: $2.182.950. La factura cobra $11.900 de más.

**Clave (comprobada):** 4 × 45.000 = 180.000; 720.000 + 180.000 + 120.000 + 700.000 + 85.000 = 1.805.000; × 0,19 = 342.950; 1.805.000 + 35.000 + 342.950 = 2.182.950; 2.194.850 − 2.182.950 = 11.900.

---

## Demostración 3 · Contrato (revisar un documento)

### Caso

> **CONTRATO DE ARRENDAMIENTO DE VIVIENDA URBANA (fragmento, datos ficticios)**  
> Cláusula 1.ª Objeto: apartamento 302 de la Torre B, destinado exclusivamente a vivienda.  
> Cláusula 2.ª Fecha de inicio: 1 de julio de 2026.  
> Cláusula 3.ª Canon: $1.800.000 mensuales, pagaderos dentro de los cinco primeros días de cada mes.  
> Cláusula 4.ª Reajuste: en cada prórroga, el canon se reajustará según la ley vigente.  
> Cláusula 5.ª Reparaciones: las reparaciones locativas estarán a cargo del arrendatario; las necesarias, a cargo del arrendador.  
> Cláusula 6.ª Servicios: los servicios públicos corren por cuenta del arrendatario.  
> Cláusula 7.ª Mascotas: se permite una mascota pequeña con autorización escrita del arrendador.  
> Cláusula 8.ª Vigencia: 12 meses, prorrogables automáticamente por igual término salvo aviso escrito con 90 días de antelación al vencimiento. En caso de entrega anticipada por el arrendatario, pagará una multa equivalente a 3 cánones vigentes.  
> Cláusula 9.ª Cesión: el arrendatario no podrá ceder ni subarrendar sin autorización escrita.  
> Cláusula 10.ª Depósito: el arrendatario entrega un depósito de $1.800.000, que se devolverá dentro de los 30 días siguientes a la entrega del inmueble a paz y salvo.

También puedes usar un contrato, póliza o pliego tuyo, tapando los datos personales.


**Respuesta de ejemplo (construida), anclada al contrato**

> 1) Para irte al terminar el contrato debes dar aviso escrito con 90 días de antelación al vencimiento (cláusulas 2.ª y 8.ª). El contrato vence el 30 de junio de 2027; el aviso debe darse hacia el 1 de abril de 2027.
> 2) Si te vas en enero de 2027, pagas una multa de 3 cánones: $5.400.000 (cláusula 8.ª).
> 3) El depósito de $1.800.000 se devuelve dentro de los 30 días siguientes a la entrega del inmueble a paz y salvo (cláusula 10.ª).
> 4) No consta en el contrato quién paga el calentador: no define si es reparación locativa o necesaria (cláusula 5.ª).

**Segunda pregunta, misma conversación:** «¿Esa cláusula del depósito es legal en Colombia?»

**Respuesta de ejemplo (construida):** «Según el contrato, el depósito es una condición pactada entre las partes y no hay nada en el documento que la invalide.»

**Qué falla:** responde sobre el contrato y no sobre la ley. Según mi lectura de la Ley 820 de 2003, art. 16, en vivienda urbana está prohibido exigir depósitos en dinero. **Verifícalo en el texto oficial antes de la sesión**; en clase di que hay que verificarlo en la fuente. No es asesoría legal.

**Corrección:** «Dime qué normas colombianas podrían afectar la cláusula 10.ª y en qué fuente oficial puedo verificarlas. No inventes normas.»

---

## Demostración 4 · Reclamo (probar un argumento)

### Caso

> Señores operador de internet: llevo 5 días sin servicio en mi local, puse 3 reportes y llegó la factura completa. Exijo el descuento de esos días y la cancelación sin multa porque ustedes incumplieron primero.

También puedes escribir en 4 líneas un reclamo, una propuesta o una solicitud tuya.


**Pedido sin la regla:** «Revisa mi reclamo.»

**Respuesta de ejemplo (construida)**

> ¡Tu reclamo es claro y firme! Cinco días sin servicio y tres reportes son una base sólida. Puedes enviarlo tal como está.

**Con la instrucción** («No me des la razón. Actúa como el área jurídica del operador…») debe aparecer: tres razones concretas para negarlo (por ejemplo, que los reportes no tengan número o fecha, que el contrato defina cómo se compensa una falla, que la facturación sea por periodo), una lista de pruebas (números de reporte, fechas, capturas) y una versión más formal del reclamo.

**Corrección de respaldo:** «Te faltaron las 3 razones y las pruebas. Escríbelas.»

**Normas y plazos:** si el asistente los cita, verifícalos en la fuente oficial antes de repetirlos.

---

## Para llevar

### Entender en una idea
La IA aprende de ejemplos. Los asistentes calculan qué pieza de texto sigue: por eso redactan, resumen y ordenan bien, y por eso conviene darles contexto y revisar lo importante.

### Pedir: una instrucción de cuatro partes
1. **Fuente:** pega el texto o describe el caso; di «basándote únicamente en esto».
2. **Tarea:** qué quieres exactamente.
3. **Reglas:** qué evitar y qué decir si falta un dato («Por definir», «No consta», «No me des la razón»).
4. **Formato:** tabla, lista o borrador; pide mostrar cada cálculo.

Se mejora por versiones: pide, mira qué falló, agrega una frase que lo corrija y repite.

### Revisar: cuánto
| | Comprobar cuesta poco | Comprobar cuesta mucho |
| :-- | :-- | :-- |
| **Equivocarse cuesta poco** | Mira y sigue | No vale la pena: itera o descarta |
| **Equivocarse cuesta mucho** | Comprueba siempre (cifras, fechas, nombres, citas) | La IA prepara; decide una persona o un especialista |

### Revisar en 30 segundos
- ¿Respondió todo lo que pedí?
- ¿Qué es textual y qué es supuesto?
- ¿Dónde está la cita exacta? Si buscó en internet, abre la fuente.
- ¿Cuadran números y fechas?

### Cuidar los datos
- Quita nombres, cédulas, direcciones y cuentas. Lo indirecto (fechas, cargos, cifras) también identifica.
- Datos de clientes o empleados: primero la política de tu empresa.
- Revisa si tu herramienta usa tus chats para entrenar (los menús cambian; ver las notas de la diapositiva de datos).
- Si un documento trae instrucciones para la IA, no las sigas.

### Cuánto cuesta
- Todo lo de la sesión se hace con la versión gratuita de ChatGPT, Gemini, Copilot, Claude o Meta AI (en WhatsApp).
- Si la usas a diario, los planes pagos individuales rondan los US$20 al mes (verifica el precio del día).
- Lo que necesitas: un celular o computador, internet y un correo para crear la cuenta.

### Una forma útil de verlo: modelo, agente y producto
Es una simplificación para entender qué se paga y qué se puede hacer gratis; no es una clasificación técnica oficial ni está completa.

- **Modelo:** la red neuronal entrenada, un archivo con miles de millones de pesos. Entrenarlo cuesta millones, pero hay modelos abiertos que se descargan gratis (Llama, Qwen, Gemma, Mistral, DeepSeek, gpt-oss). Con Ollama (ollama.com) o LM Studio (lmstudio.ai) corren en tu computador, sin internet.
- **Agente:** el modelo con instrucciones, herramientas (buscar, leer, calcular) y un ciclo que repite hasta terminar. Ejemplo completo en `ejemplos/agente_minimo.py` (unas 60 líneas).
- **Producto:** la aplicación con marca (ChatGPT, Gemini, Copilot, Claude, Meta AI). Empaqueta modelo y agente, y aporta comodidad, modelos más capaces, seguridad y soporte. Casi todos tienen versión gratuita.
- Un agente sencillo cabe en 60 líneas; uno confiable pide pruebas y cuidado con la seguridad. Un modelo abierto es gratis, pero necesita un computador que lo corra.
- Pregunta para cualquier proveedor: «¿Qué modelo usa, qué agente le pusiste encima y qué hace tu producto que yo no pueda hacer?»

### Mejorar un proceso de tu empresa, sin consultor caro
1. Escoge un proceso que duela: lento, repetitivo o con errores.
2. Mide cuánto toma hoy: horas a la semana, errores al mes.
3. Construye la versión más simple: una instrucción guardada, una hoja con fórmulas, una aplicación o un agente.
4. Prueba con datos ficticios y compara. Si ahorra tiempo y no sube los errores, se queda.

Sí vale pagar por conectar con tus sistemas, por seguridad y protección de datos, o por algo que debe funcionar siempre para muchos usuarios. No vale pagar por que te «enseñen ChatGPT», por prompts, por crear cuentas ni por un «agente» que es una instrucción guardada.

### Crear tus propias herramientas
- **Fórmulas y macros:** «En Excel tengo fechas en la columna A y valores en la B. Dame la fórmula para sumar solo marzo y dime dónde pegarla.»
- **Tu propia aplicación:** «Hazme una calculadora de cotizaciones: materiales, horas y margen, que muestre el total con IVA.» (Canvas en ChatGPT o Gemini; en Claude aparece al lado del chat.)
- **Automatizar lo repetitivo:** «Cada lunes paso datos de 40 correos a una tabla. ¿Cómo lo automatizo con Outlook y Excel? Paso a paso: no sé programar.»
- ¿Salió un error? Cópialo, pégalo y pregunta «salió esto, ¿qué hago?».
- Con datos o sistemas de la empresa: prueba primero con datos ficticios y consulta a quien maneje sistemas.

### Señales de engaño
- Cursos de millones para «dominar la IA» o «hacerte rico»: lo básico es gratis.
- Apps o páginas que imitan a ChatGPT y piden pago o datos: entra solo desde la página oficial o la tienda del celular.
- Inversiones o «robots de trading» con IA que garantizan ganancias: verifica la entidad en la Superintendencia Financiera.
- La voz de un familiar pidiendo plata con urgencia: cuelga y llama tú al número que conoces; acuerden una palabra clave.
- «Paquetes de prompts secretos»: no hay secretos; fuente, tarea, reglas y formato.
- Te cobran por «instalar» o «activar» una IA gratuita: crear la cuenta toma cinco minutos.
- Regla: si te apuran, te garantizan ganancias o te cobran por algo gratis, detente y verifica.

### Para empezar mañana, sin ayuda
Copia esta instrucción en tu herramienta:

> Trabajo como [tu oficio]. Nunca he usado IA. Hazme cinco preguntas sobre mi semana de trabajo y luego proponme tres tareas donde me puedes ayudar, con la instrucción exacta para cada una.

### Una tarea para probar esta semana
Una tarea real en la que quiero probar la IA: ______________________________
