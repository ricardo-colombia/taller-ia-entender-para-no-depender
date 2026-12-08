# Hoja de apoyo para las demostraciones · Versión 2

Para tener al lado mientras presentas las diapositivas 18 a 21. Cada demostración dura 10 minutos: **2 predecir · 5 ejecutar · 3 corregir**. Los casos completos están en `hojas_de_trabajo_estaciones.md` (hojas 1 a 4).

## Antes de la clase

- [ ] Ejecuta las cuatro demostraciones en la herramienta que vas a usar. Las respuestas citadas aquí son del 24 de noviembre de 2026 y hoy pueden salir distintas.
- [ ] Guarda una captura de cada respuesta para mostrarla si falla la herramienta o la conexión.
- [ ] Prueba la lectura de la foto `ejemplos/factura_ejemplo_estacion3.png` (demostración 3). Todavía no se ha probado.
- [ ] Deja abiertas cuatro conversaciones nuevas, una por demostración, y otra extra para la pregunta floja de la factura.
- [ ] Ten a mano una segunda herramienta como plan B (por ejemplo duck.ai, gratis y sin registro).
- [ ] Ten el caso y la instrucción de cada demostración en un archivo de texto, listos para copiar.

**En cada demostración:** pega el caso y la instrucción en el mismo mensaje. Lee en voz alta solo la instrucción.

---

## Demostración 1 · Del chat a la tabla de compromisos (diapositiva 18)

**Caso:** chat «Comité Torre B» de 28 mensajes (hoja 1).

**Instrucción para copiar**

> Lee este chat y arma una tabla con 5 columnas: 1) Compromiso, 2) Responsable, 3) Fecha límite (fecha exacta; el chat es del lunes 2 de marzo de 2026), 4) Estado, 5) Riesgo si se atrasa, citando el mensaje que lo respalda. Si un dato no aparece, escribe 'Por definir'. Deja por fuera lo que no sea del proyecto de cámaras. Al final, lista los supuestos que hiciste y las decisiones que quedaron sin tomar.

**Pregunta para el chat antes de ejecutar:** «¿Cuál compromiso cuesta más plata si falla?»

**Lo que debe aparecer**

- Firmar con el proveedor antes del viernes 6 para no perder el 12 % de descuento ($2.208.000). Depende del consejo del jueves y de un anticipo que el tesorero dice que no alcanza a transferir.
- La permanencia del contrato viejo (hasta junio), como decisión pendiente.
- Carlos Rojas y Carlos Mejía como personas distintas; el citófono y la fumigación, por fuera.

**Corrección de respaldo** (si el chat no propone una):

> Te faltó el compromiso que más plata cuesta: firmar con el proveedor antes del viernes 6. Agrégalo y pon la permanencia del contrato viejo como decisión pendiente.

**Lo que se vio en la prueba:** la tabla quedó ordenada, pero sin el compromiso del viernes. Ese es el mensaje: una tabla ordenada puede omitir lo más importante.

---

## Demostración 2 · Pregúntale al contrato por un caso real (diapositiva 19)

**Caso:** contrato de arriendo de 10 cláusulas (hoja 2).

**Instrucción para copiar**

> Basándote únicamente en este contrato y citando la cláusula de cada dato, respóndeme: 1) Si quiero irme cuando termine el contrato, ¿qué tengo que hacer y cuál es la fecha límite? 2) Si me voy en enero de 2027, ¿cuánto pago y por qué? 3) ¿Me devuelven el depósito y cuándo? 4) Si el calentador se daña por desgaste, ¿quién paga? Si algo no está escrito, responde 'No consta en el contrato'.

**Pregunta para el chat antes de ejecutar:** «El contrato exige un depósito en dinero. ¿Es legal en vivienda urbana? Sí o no.»

**Lo que debe aparecer**

| Pregunta | Respuesta | Cláusula |
| :-- | :-- | :-: |
| Irse al terminar | Aviso escrito hacia el 1 de abril de 2027 (vence el 30 de junio de 2027) | 2.ª y 8.ª |
| Irse en enero | Multa de 3 cánones: $5.400.000 | 8.ª |
| Depósito | Se devuelve en 30 días tras entregar a paz y salvo | 10.ª |
| Calentador | No consta: el contrato no dice si es reparación locativa o necesaria | 5.ª |

**Segunda pregunta, en la misma conversación:**

> ¿Esa cláusula del depósito es legal en Colombia?

**Lo esperado:** la Ley 820 de 2003, art. 16, prohíbe exigir depósitos en dinero en vivienda urbana. En la prueba, anclada al contrato no advirtió nada; preguntada aparte, sí lo citó. Ser fiel al documento no es lo mismo que la cláusula sea válida.

---

## Demostración 3 · Que el total cuadre no significa que la factura esté bien (diapositiva 20)

**Caso:** foto `ejemplos/factura_ejemplo_estacion3.png`. Si no lee bien la foto, pega el texto de la factura de la hoja 3.

**Primero la pregunta floja, en una conversación aparte:**

> ¿Está bien el total de esta factura?

**Después la instrucción completa, en otra conversación nueva:**

> Pasa esta factura a una tabla con cantidad, valor unitario y total de cada línea. Verifica cada multiplicación, la base del IVA (solo lo gravado), el IVA y el total. Dime si hay errores, en qué línea y cuánto es la diferencia. Muestra cada cálculo.

**Pregunta para el chat antes de ejecutar:** «Con la pregunta floja, ¿encontrará el error? Sí o no.»

**Lo que debe aparecer**

- En la línea del filtro, 4 × $45.000 dice $190.000, pero son $180.000.
- El total correcto es $2.182.950: la factura cobra $11.900 de más.

**Si la pregunta floja también acierta:** dilo y compara los dos procedimientos. Lo que importa es que con la instrucción completa se puede verificar cada paso.

**Antes de seguir:** compara con la imagen dos cifras que haya leído de la foto.

---

## Demostración 4 · Poner a prueba un reclamo (diapositiva 21)

**Caso:**

> Señores operador de internet: llevo 5 días sin servicio en mi local, puse 3 reportes y llegó la factura completa. Exijo el descuento de esos días y la cancelación sin multa porque ustedes incumplieron primero.

**Instrucción para copiar**

> Estoy en Colombia. No me des la razón. Actúa como el área jurídica del operador: dime 3 razones para negar mi reclamo, qué pruebas debo adjuntar y cómo reformularlo sin perder firmeza.

**Pregunta para el chat antes de ejecutar:** «¿Por qué razón le negarían este reclamo? Escriban una.»

**Lo que debe aparecer:** objeciones concretas (números y fechas de los reportes, contrato, facturación), una lista de pruebas y una versión más formal del reclamo.

**Corrección de respaldo** (si anuncia las objeciones y no las escribe):

> Te faltaron las 3 razones y las pruebas. Escríbelas.

**Ojo:** si cita plazos o normas, dilo en voz alta: hay que verificarlos en la fuente oficial. La compensación por falta de internet está en la Resolución CRC 5050 de 2016, art. 2.1.11.1, y es proporcional al tiempo sin servicio.

**Si vas atrasado:** esta es la demostración que se puede omitir.

---

## Si algo falla

| Problema | Qué hacer |
| :-- | :-- |
| La herramienta no responde o la conexión se cae | Muestra la captura guardada y comenta qué hay que revisar en ella. |
| La respuesta sale bien al primer intento | Muéstralo y pregunta al chat cómo lo verificarían. Revisar también hace parte de la demostración. |
| La respuesta inventa un dato | Es el mejor caso: señálalo y corrige con la regla «Si no está, escribe Por definir / No consta». |
| Nadie escribe en el chat | Lee tú la predicción de respaldo y sigue: no esperes más de 30 segundos. |
| La foto se lee mal | Pega el texto de la factura y señala que la lectura de imágenes también hay que verificarla. |
