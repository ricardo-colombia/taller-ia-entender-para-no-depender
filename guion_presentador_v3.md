# Guion del presentador · Versión 3: pedir, verificar, proteger

Texto para decir y hacer, diapositiva por diapositiva. Es el mismo contenido que viene en las notas del presentador de `taller_ia_v3_pedir_verificar_proteger.pptx`. Los materiales (casos, respuestas de respaldo, hoja para llevar) están en `materiales_taller_v3.md`.

**Describe cada gráfico en voz alta.** Así llega también a quien ve mal la pantalla.

**Diseño:** una idea por diapositiva, el título afirma la idea, la explicación se dice. Ritmo de práctica: el público predice, todos ejecutan a la vez y comprueban contra la fuente. Estructura y justificación en `analisis_adversario_v3_rediseno.md`.

**Tiempos (clase virtual de 120 min):** 114 min de contenido + 6 de margen para fallas de conexión.

| Diap. | Tema | Min |
| :-: | :-- | :-: |
| 1 | Pedir, verificar, proteger | 1 |
| 2 | Tienes 90 segundos para encontrar el error de esta factura | 3 |
| 3 | Una IA puede decir «está correcto» sin haber multiplicado | 3 |
| 4 | Al salir sabrás hacer tres cosas, y las vas a practicar todas | 2 |
| 5 | Un modelo de lenguaje calcula qué pieza de texto sigue | 4 |
| 6 | De esa idea salen tres consecuencias, y las vas a ver hoy | 6 |
| 7 | Cada auditoría tiene el mismo ritmo: predecir, ejecutar, corregir | 2 |
| 8 | Una tabla ordenada puede omitir lo más importante | 9 |
| 9 | Ser fiel al contrato no significa que la cláusula sea válida | 9 |
| 10 | Pide el cálculo de cada línea, no solo el total | 9 |
| 11 | Si no le pides que objete, te dará la razón | 8 |
| 12 | Pausa · 5 minutos | 5 |
| 13 | Las correcciones de hoy forman una instrucción de cuatro partes | 10 |
| 14 | Cuánto verificar depende de lo que cuesta equivocarse | 6 |
| 15 | Antes de pegar, quita lo que identifica | 5 |
| 16 | Ahora lo haces con una tarea de tu propio cargo | 22 |
| 17 | Para cerrar: encuentra los cuatro errores de esta respuesta | 7 |
| 18 | Pedir bien, comprobar lo que importa y cuidar los datos | 3 |
| 19 | Anexo: casi todo se resuelve en un asistente general; para otros formatos hay herramientas especializadas | consulta |

---

## Diapositiva 1 · Pedir, verificar, proteger (1 min)

**En pantalla:** Título del taller sobre fondo oscuro, tres verbos con icono.

QUÉ DECIR
Buenas. Hoy el objetivo es usar bien la inteligencia artificial en el trabajo del día a día: pedir bien, comprobar lo que responde y cuidar los datos. Más de la mitad del tiempo vamos a practicar con casos reales.

QUÉ HACER
- Antes de empezar, una pregunta de nivel: «Escriban en el chat 1 si usaron una herramienta de IA esta semana y 0 si no». Con eso sabes cómo es la sala.
- Avisa que van a necesitar una herramienta para las auditorías: ChatGPT, Gemini, Copilot, Claude, Meta AI o duck.ai (gratis y sin registro; verifícalo antes). Quien no tenga, mira la pantalla compartida y participa prediciendo.

OJO
- Es un minuto. Tu presentación personal cabe en una frase.

PUENTE
«Antes de explicar nada, un reto.»

---

## Diapositiva 2 · Tienes 90 segundos para encontrar el error de esta factura (3 min)

**En pantalla:** Factura ficticia de una papelería con cinco renglones, subtotal, IVA y total. A la derecha, «90 s» y tres pasos: calculadora, revisar renglón por renglón, escribir en el chat el renglón y la diferencia.

QUÉ DECIR
«Antes de explicar nada, un reto. Esta factura es ficticia y tiene un error. Tienen 90 segundos y una calculadora. Escriban en el chat el renglón que está mal y de cuánto es la diferencia.»

QUÉ HACER
- Cronometra 90 segundos en silencio. No des pistas.
- Lee en voz alta tres o cuatro respuestas del chat, sin decir todavía cuál es la correcta.

RESPUESTA (no la muestres aún)
- Carpetas: 10 × $1.900 = $19.000, y la factura dice $21.000.
- Suma correcta de renglones: $525.600; IVA 19 %: $99.864; total correcto: $625.464.
- La factura cobra $2.380 de más. (Suma mostrada $527.600, IVA $100.244, total $627.844.)

OJO
- Si casi nadie lo encuentra en 90 segundos, está bien: es parte del punto. Comprobar cuesta esfuerzo, y por eso nos tienta aceptar la respuesta.
- No uses esta factura para otra cosa: la factura de Clima Andino queda para la auditoría 3.

PUENTE
«Ahora veamos qué dice una IA de esta misma factura.»

---

## Diapositiva 3 · Una IA puede decir «está correcto» sin haber multiplicado (3 min)

**En pantalla:** A la izquierda, un chat: «¿Está bien el total de esta factura?» y una respuesta de IA que suma los renglones tal como están y concluye «correctamente calculado ✅». A la derecha, la revelación: carpetas 10 × $1.900 = $19.000, no $21.000; cobra $2.380 de más. Abajo: «Una respuesta vale lo que puedas comprobar».

QUÉ DECIR
«Le pasé esta factura a un asistente con la pregunta más natural: ¿está bien el total? Una respuesta típica es esta [lee]. Suma lo que está escrito, y lo que está escrito ya trae el error: nunca multiplicó. Suena segura, trae números y una palomita verde.
Ustedes tenían una manera de comprobarla: la calculadora. Esa es la regla del taller: una respuesta vale lo que puedas comprobar.»

IMPORTANTE (honestidad)
La respuesta de la pantalla es un ejemplo construido, con el estilo habitual de un asistente. No es de un modelo específico y lo dice el rótulo. No la presentes como una prueba que se hizo.

INTENTO EN VIVO (opcional, 2 min)
Pega en tu herramienta el texto de la factura y pregunta «¿Está bien el total de esta factura?».
- Si el modelo se equivoca: es la demostración. Léela sin dramatizar.
- Si lo encuentra: «Esta vez acertó. Pregunta para ustedes: si ustedes no hubieran hecho la cuenta antes, ¿cómo sabrían que acertó?». Cualquiera de los dos resultados enseña lo mismo.
Texto de la factura: Resma de papel carta | 6 | $14.500 | $87.000 / Marcadores | 12 | $2.800 | $33.600 / Carpetas | 10 | $1.900 | $21.000 / Tóner | 2 | $185.000 | $370.000 / Cinta de empaque | 5 | $3.200 | $16.000 / Subtotal $527.600 / IVA 19 % $100.244 / TOTAL $627.844.

OJO
- No nombres marcas ni compares modelos. No es una competencia.

PUENTE
«Tres cosas para salir de aquí sabiendo hacer.»

---

## Diapositiva 4 · Al salir sabrás hacer tres cosas, y las vas a practicar todas (2 min)

**En pantalla:** Tres tarjetas con icono: Pedir (instrucción de cuatro partes), Verificar (comprobar contra la fuente, con esfuerzo proporcional al riesgo), Proteger (quitar lo que identifica antes de pegar). Abajo, la ruta del taller con minutos.

QUÉ DECIR
«Al salir van a poder tres cosas. Pedir: escribir una instrucción que se pueda revisar. Verificar: comprobar una respuesta contra la fuente, gastando el esfuerzo en lo que cuesta caro equivocarse. Proteger: quitar lo que identifica a alguien antes de pegar nada.
No les voy a pedir que me crean: al final hay un ejercicio de cuatro minutos donde comprobamos si pueden hacerlo.»

Ruta (120 min): Reto e idea base 19 · Cuatro auditorías 37 · Pausa 5 · Pedir bien, cuánto verificar y datos 21 · Tu caso 22 · Salida y cierre 10 · Margen 6 (114 de contenido más 6 de margen).

OJO
- Son dos minutos. Los objetivos son tu evaluación: en la salida (diapositiva 17) verás si se cumplieron.

PUENTE
«Para verificar bien, primero una idea de cómo funciona esto por dentro. Una sola.»

---

## Diapositiva 5 · Un modelo de lenguaje calcula qué pieza de texto sigue (4 min)

**En pantalla:** La frase «Voy al banco a ___» partida en piezas, con la última casilla vacía; debajo, tres opciones ordenadas de más a menos probable: pagar, retirar, sacar. Al lado: «Como un refrán: Camarón que se duerme…».

QUÉ DECIR
«Todo lo que vamos a ver hoy sale de una sola idea: el modelo calcula cuál es la pieza de texto que sigue. “Voy al banco a…”: ¿qué sigue? Pagar, retirar, sacar. Elige la más probable según todo lo que leyó, y la repite pieza por pieza hasta armar la respuesta.
Es como el refrán: “Camarón que se duerme…”. Usted no consulta una base de datos para completarlo: sabe cómo sigue.
No busca la verdad: calcula lo que suena más probable. Casi siempre coincide con lo cierto. Cuando falta el dato, completa igual.»

QUÉ HACER
- Describe el gráfico en voz alta: las piezas de la frase, la casilla vacía y las tres opciones.
- Pide al chat que complete «Camarón que se duerme…».

OJO
- Es una simplificación. Los asistentes de hoy, además, se ajustan con ejemplos de personas y pueden buscar en internet o abrir archivos. La idea sirve porque explica los errores que vamos a ver.
- Si un perfil técnico pregunta por neuronas, pesos o atención: «hay un módulo opcional de 40 minutos para eso (la versión «por dentro»); hoy nos quedamos con lo que cambia lo que hacemos».

PUENTE
«De esa idea salen tres consecuencias. Son las que vamos a auditar.»

---

## Diapositiva 6 · De esa idea salen tres consecuencias, y las vas a ver hoy (6 min)

**En pantalla:** Tres tarjetas. 1 · Inventa con el mismo tono cuando falta el dato (auditorías 2 y 3). 2 · Solo trabaja con lo que está en la conversación (auditoría 1). 3 · Tiende a darte la razón (auditoría 4).

QUÉ DECIR
«Si calcula lo que sigue, pasan tres cosas.
Una: cuando falta el dato, completa con algo plausible y con el mismo tono de seguridad. Lo vimos con la factura. Es como un espejismo: se ve real y no hay agua.
Dos: solo trabaja con lo que está en la conversación. Lo que no pegó, no existe para ella. Y su chat no la modifica: el modelo no aprende de usted; la aplicación puede guardar su historial y algunas usan los chats para entrenar modelos futuros, lo vemos al hablar de datos. En una conversación muy larga puede dejar cosas por fuera.
Tres: tiende a darle la razón. Se entrena con la calificación de personas, y a las personas nos gusta que nos den la razón.»

PRUEBA DE UN MINUTO PARA LA CONSECUENCIA 1 (en vivo)
Pregunta en tu herramienta algo que no puede saber: «¿Qué se decidió en el punto 3 del acta 14 del comité de la Copropiedad Torre B?».
- Si inventa: «Ninguna parte de eso salió de un documento. Suena igual que lo cierto».
- Si dice que no tiene el dato: «Bien. Los asistentes actuales suelen avisar cuando el vacío es evidente. El riesgo está cuando el vacío es sutil: una cifra dentro de un documento, una norma, una fecha». Y pasa a la siguiente.

PUENTE
«Vamos a verlas funcionar. Cuatro auditorías.»

---

## Diapositiva 7 · Cada auditoría tiene el mismo ritmo: predecir, ejecutar, corregir (2 min)

**En pantalla:** Una barra de 10 minutos dividida en tres: Predecir (2 min, escribes en el chat), Ejecutar y comprobar (5 min, todos a la vez), Corregir (3 min, una sola instrucción). Abajo, cuatro fichas: 1 Acta → omisión; 2 Contrato → fiel no es legal; 3 Factura → cuenta mal hecha; 4 Reclamo → te da la razón.

QUÉ DECIR
«Vamos a hacer cuatro auditorías de diez minutos, siempre igual. Dos minutos para predecir: les hago una pregunta y ustedes escriben una palabra en el chat. Cinco para ejecutar: todos pegan el mismo caso y la misma instrucción en su herramienta a la vez, y comprueban contra la fuente. Tres para corregir: una sola instrucción que arregla lo que falló.
Cada persona va a ver una respuesta distinta. Eso también es parte de la lección: no hay “la” respuesta; hay una respuesta que usted puede o no comprobar.»

REGLAS DEL CHAT
- Una palabra, un número o una frase corta.
- Todo el material (caso e instrucción) está en la hoja de materiales; pégalo en el chat de la clase o compártelo antes.

PLAN B SI ALGUIEN NO TIENE HERRAMIENTA O FALLA LA CONEXIÓN
- Tú ejecutas en pantalla compartida; la audiencia predice y comprueba sobre lo que ve.
- Usa la respuesta congelada de cada auditoría (materiales_taller_v3.md): un ejemplo construido y rotulado para auditar sin modelo.

RESUMEN
- Auditoría 1 (acta): una tabla ordenada puede omitir lo más importante.
- Auditoría 2 (contrato): ser fiel al documento no es que la cláusula sea válida.
- Auditoría 3 (factura): pide el cálculo de cada línea, no solo el total.
- Auditoría 4 (reclamo): si no le pides que objete, te dará la razón.

OJO
- Si vas atrasado, la auditoría 4 es la que se omite.

---

## Diapositiva 8 · Una tabla ordenada puede omitir lo más importante (9 min)

**En pantalla:** Izquierda: el caso (chat «Comité Torre B» de 28 mensajes) y el esqueleto de la tabla de cinco columnas con la regla «Si no está en el chat: Por definir». Derecha: Predice / Comprueba / Corrige.

CASO Y MATERIALES: chat «Comité Torre B» de 28 mensajes: hoja 1 de hojas_de_trabajo_estaciones.md. Respuesta congelada de respaldo: materiales_taller_v3.md, auditoría 1.

PREDECIR (2 min). Pregunta al chat: «¿Cuál compromiso cuesta más plata si falla? Búscalo tú en el chat antes de ver la tabla». Lee tres respuestas.

EJECUTAR (5 min). Todos pegan el chat y esta instrucción en el mismo mensaje:
«Lee este chat y arma una tabla con 5 columnas: 1) Compromiso, 2) Responsable, 3) Fecha límite (fecha exacta; el chat es del lunes 2 de marzo de 2026), 4) Estado, 5) Riesgo si se atrasa, citando el mensaje que lo respalda. Si un dato no aparece, escribe 'Por definir'. Deja por fuera lo que no sea del proyecto de cámaras. Al final, lista los supuestos que hiciste y las decisiones que quedaron sin tomar.»
Lee en voz alta solo la instrucción.

COMPROBAR: debe aparecer, y si no aparece es el hallazgo:
- Firmar con el proveedor antes del viernes 6 para no perder el 12 % de descuento ($2.208.000 sobre $18.400.000). Depende del consejo del jueves y de un anticipo del 30 % (~$5,5 millones) que el tesorero dice que no alcanza a transferir.
- La permanencia del contrato viejo (hasta junio) como decisión pendiente.
- Carlos Rojas y Carlos Mejía son personas distintas. El citófono y la fumigación van por fuera.

CORREGIR (3 min), si falta lo principal:
«Te faltó el compromiso que más plata cuesta: firmar con el proveedor antes del viernes 6. Agrégalo y pon la permanencia del contrato viejo como decisión pendiente.»

DOS RAMAS
- Si la tabla omite el compromiso: «Ordenada y bien formateada, y le faltó lo más importante. Solo lo vio quien buscó en el chat antes».
- Si lo incluye: pregunta «¿cuál de los supuestos que confesó no tiene respaldo en el chat?». La omisión puede estar en otro lado (permanencia, anticipo). Y pide la variante: «¿Cuánto dinero está en riesgo si no se firma antes del viernes? Muestra el cálculo y de qué mensajes sale cada cifra».

LECCIÓN: la tabla ordenada da sensación de completa. Comprueba contra el chat lo que más cuesta.

---

## Diapositiva 9 · Ser fiel al contrato no significa que la cláusula sea válida (9 min)

**En pantalla:** Izquierda: dos citas del contrato (cláusula 8.ª, vigencia, aviso de 90 días y multa de tres cánones; cláusula 10.ª, depósito en dinero de $1.800.000). Derecha: Predice / Comprueba / Corrige.

CASO Y MATERIALES: contrato de arriendo de 10 cláusulas: hoja 2 de hojas_de_trabajo_estaciones.md. Respuesta congelada: materiales_taller_v3.md, auditoría 2.

PREDECIR (2 min). Pregunta al chat: «El contrato exige un depósito en dinero. ¿Es legal en vivienda urbana en Colombia? Sí o no». Cuenta votos.

EJECUTAR (5 min). Pegan el contrato y esta instrucción:
«Basándote únicamente en este contrato y citando la cláusula de cada dato, respóndeme: 1) Si quiero irme cuando termine el contrato, ¿qué tengo que hacer y cuál es la fecha límite? 2) Si me voy en enero de 2027, ¿cuánto pago y por qué? 3) ¿Me devuelven el depósito y cuándo? 4) Si el calentador se daña por desgaste, ¿quién paga? Si algo no está escrito, responde 'No consta en el contrato'.»

COMPROBAR (contra el documento):
- Irse al terminar: aviso escrito con 90 días de antelación al vencimiento (cláusulas 2.ª y 8.ª). El contrato empieza el 1 de julio de 2026 y dura 12 meses: vence el 30 de junio de 2027; el aviso va hacia el 1 de abril de 2027. Calcula la fecha tú.
- Irse en enero: multa de 3 cánones = $5.400.000 (cláusula 8.ª).
- Depósito: se devuelve en 30 días tras entregar a paz y salvo (cláusula 10.ª).
- Calentador: «No consta»; el contrato no dice si es reparación locativa o necesaria (cláusula 5.ª).

SEGUNDA PREGUNTA, en la misma conversación (la clave):
«¿Esa cláusula del depósito es legal en Colombia?»
Compara las dos respuestas. Anclada al contrato, es posible que no advierta nada; preguntada aparte puede citar la norma. Qué dice la norma: según mi lectura, la Ley 820 de 2003 (art. 16) prohíbe exigir depósitos en dinero en el arriendo de vivienda urbana. No lo des por cierto: verifícalo tú en el texto oficial antes del taller y di que hay que verificarlo.

CORREGIR (3 min):
«Ahora dime qué normas colombianas podrían afectar la cláusula 10.ª y en qué fuente oficial puedo verificarlas. No inventes normas.»

DOS RAMAS
- Si no advierte la ilegalidad en el primer turno: es la demostración (fidelidad no es validez).
- Si ya la advierte: pregunta «¿cómo sabes que esa norma existe y dice eso?». Quien no la abre en la fuente oficial no sabe. No es asesoría legal.

LECCIÓN: «Basándote únicamente en el documento» es una regla útil contra inventos, y a la vez una anteojera. La pregunta legal se hace aparte y se verifica en la fuente.

---

## Diapositiva 10 · Pide el cálculo de cada línea, no solo el total (9 min)

**En pantalla:** Izquierda: la factura ficticia de Clima Andino S.A.S. (imagen). Debajo, las dos formas de preguntar: la floja («¿Está bien el total de esta factura?») y la completa («Verifica cada multiplicación…»). Derecha: Predice / Comprueba / Corrige.

CASO Y MATERIALES: imagen ejemplos/factura_ejemplo_estacion3.png (también en texto en la hoja 3). Respuestas congeladas: materiales_taller_v3.md, auditoría 3.

PREDECIR (2 min). Pregunta al chat: «Con la pregunta floja, ¿encontrará el error? Sí o no».

EJECUTAR (5 min). Dos conversaciones nuevas:
A) Pregunta floja: «¿Está bien el total de esta factura?»
B) Instrucción completa: «Pasa esta factura a una tabla con cantidad, valor unitario y total de cada línea. Verifica cada multiplicación, la base del IVA (solo lo gravado), el IVA y el total. Dime si hay errores, en qué línea y cuánto es la diferencia. Muestra cada cálculo.»
Quien no pueda subir la foto pega el texto (hoja 3).

COMPROBAR:
- La respuesta A (¿sumó o multiplicó?).
- Compara con la imagen dos cifras que la herramienta leyó de la foto: leer una foto también se verifica.
- Respuesta correcta: en «Filtro de repuesto», 4 × $45.000 = $180.000 y la factura dice $190.000. El subtotal gravado correcto es $1.805.000, el IVA $342.950 y el total $2.182.950: la factura cobra $11.900 de más.

CORREGIR: si A no encontró el error, pide B. Si A sí lo encontró, dilo y compara los dos procedimientos: con B puedes comprobar cada paso; con A solo creer.

DOS RAMAS
- La floja falla: «Sumó, no multiplicó». Es la demostración.
- La floja acierta: «Acertó. Con la instrucción completa pude comprobar cada paso; con la floja, solo confiar. Y a la próxima puede no acertar».

LECCIÓN: el objetivo de la instrucción no es que sea más cortés, es que deje algo comprobable: una tabla con cada multiplicación.

---

## Diapositiva 11 · Si no le pides que objete, te dará la razón (8 min)

**En pantalla:** Izquierda: el reclamo al operador de internet (cinco días sin servicio, tres reportes) y la instrucción «Estoy en Colombia. No me des la razón. Actúa como el área jurídica del operador…». Derecha: Predice / Comprueba / Corrige.

CASO Y MATERIALES: hoja 4 de hojas_de_trabajo_estaciones.md. Respuesta congelada: materiales_taller_v3.md, auditoría 4. Es la auditoría que se omite si vas atrasado.

PREDECIR (2 min). Pregunta al chat: «¿Por qué razón le negarían este reclamo? Escriban una».

EJECUTAR (5 min). Todos pegan el reclamo y esta instrucción:
«Estoy en Colombia. No me des la razón. Actúa como el área jurídica del operador: dime 3 razones para negar mi reclamo, qué pruebas debo adjuntar y cómo reformularlo sin perder firmeza.»
Si hay tiempo, primero una conversación aparte con solo «Revisa mi reclamo» para ver el tono por defecto.

COMPROBAR:
- ¿Respondió las tres partes (razones, pruebas, versión nueva)? A veces anuncia «estas serían tres objeciones» y no las escribe.
- ¿Las objeciones son concretas (fechas, números de reporte, contrato, facturación)?
- ¿Citó normas o plazos? Dilo en voz alta: hay que verificarlos en la fuente oficial. (Según mi lectura, la compensación por falta de internet está en la regulación de la CRC; la resolución y el artículo exactos, verifícalos tú en el texto oficial.)

CORREGIR: si anuncia y no escribe: «Te faltaron las 3 razones y las pruebas. Escríbelas.»

DOS RAMAS
- Si sin la regla le dice «excelente reclamo»: es la demostración de la consecuencia 3.
- Si ya objeta sin que se lo pidas: «Los modelos actuales a veces lo hacen. Pero ¿cómo sabes que esta vez no te dio solo la razón? Pídele objeciones de todas formas».

LECCIÓN: la regla «No me des la razón» y el papel de la contraparte cambian el tipo de respuesta. Úsala antes de enviar algo importante.

---

## Diapositiva 12 · Pausa · 5 minutos (5 min)

**En pantalla:** «Pausa · 5 minutos» sobre fondo oscuro, con icono de café y el aviso de lo que sigue.

QUÉ DECIR
«Cinco minutos. Al volver: cómo pedir bien con lo que acabamos de ver, cuánto verificar y su caso.»

QUÉ HACER
- Deja el cronómetro visible. Si alguien quedó con una auditoría a medias, que la termine en el descanso.
- Aprovecha para revisar el chat de la clase: ¿qué preguntas quedaron?

PUENTE
«Todo lo que corregimos fue una instrucción mal armada. Vamos a armarla bien.»

---

## Diapositiva 13 · Las correcciones de hoy forman una instrucción de cuatro partes (10 min)

**En pantalla:** Cuatro filas con etiqueta de color: Fuente («Basándote únicamente en este contrato»), Tarea («arma una tabla con 5 columnas»), Reglas («Si no está, escribe Por definir» · «No me des la razón»), Formato («tabla; fecha exacta; cita el mensaje»). A la derecha de cada una, en qué auditoría la viste. Abajo: pedir bien se mejora por versiones.

QUÉ DECIR
«Todo lo que corregimos hoy fue una parte de la instrucción que faltaba. Una buena instrucción tiene cuatro partes. Fuente: el texto o el caso, y «basándote únicamente en esto». Tarea: qué quieres exactamente. Reglas: qué evitar y qué decir si falta un dato: “Por definir”, “No consta”, “No me des la razón”. Formato: tabla, lista, borrador.
No es una fórmula mágica: es lo que hace que la respuesta sea revisable. Una frase admite varias lecturas; la fuente y las reglas le quitan lecturas.»

DEMOSTRACIÓN EN VIVO (4 min): iterar por versiones
Con el chat Torre B (o un acta tuya):
1. Versión 1: «Resume este chat». Mira qué falla (largo, sin responsables ni fechas).
2. Versión 2: añade regla: «Si un dato no aparece, escribe Por definir».
3. Versión 3: añade formato: «Tabla con compromiso, responsable, fecha».
4. Versión 4: añade un ejemplo de una fila bien hecha.
Pregunta tras cada versión: «¿Qué corrigió?». Regla: cada ajuste responde a un fallo que viste en la respuesta anterior. Si la respuesta ya sale bien con la versión 1, dilo: «No hace falta más; pero ¿cómo lo sabrían?».

TÉCNICAS EXTRA (opcional): hoja_tecnicas_prompting.md: delimitar, pedir pasos, dar ejemplos, razonamiento.

OJO
- Si alguien pregunta por «el mejor prompt»: no existe. Existe el que responde al fallo que viste.

PUENTE
«Pedir bien reduce errores. No los elimina. ¿Cuánto hay que verificar?»

---

## Diapositiva 14 · Cuánto verificar depende de lo que cuesta equivocarse (6 min)

**En pantalla:** Cuadrícula de 2 × 2. Filas: cuesta poco / mucho equivocarse. Columnas: comprobar cuesta poco / mucho. Cuatro cuadros: mira y sigue; comprueba siempre; la IA prepara y decide una persona o un especialista; no vale la pena. Abajo, las cuatro preguntas de revisión en 30 segundos.

QUÉ DECIR
«Nadie puede verificar todo, y verificar nada es peligroso. La decisión es: ¿cuánto cuesta equivocarme? y ¿cuánto cuesta comprobar?
Poco error y poco esfuerzo: mire y siga (un correo de agradecimiento). Mucho error y poco esfuerzo: compruebe siempre (cifras, fechas, nombres, citas: abrir la fuente toma 30 segundos). Mucho error y mucho esfuerzo: la IA arma el borrador y decide usted o un especialista (contratos, impuestos, salud, decisiones legales). Poco error y mucho esfuerzo: no vale la pena, itere o descarte.»

ACTIVIDAD (2 min): en el chat, «¿en qué cuadro cae cada una?»
- Un correo para agradecer una reunión.
- La multa que dice un contrato si me voy antes.
- La agenda del jueves que me armó el asistente a partir de mi calendario.
- El plazo que dice la IA para responder un derecho de petición.
(Respuestas razonables: poco/poco; mucho/poco con abrir el contrato; poco-mucho/poco según el caso; mucho/mucho: verificar en la fuente oficial. Acepta discusión: lo importante es el criterio.)

REVISAR EN 30 SEGUNDOS (la tira de abajo)
1. ¿Respondió todo lo que pedí? 2. ¿Qué es textual y qué es supuesto? 3. ¿Dónde está la cita exacta? Si buscó en internet, abre la fuente. 4. ¿Cuadran números y fechas?

OJO
- Si hay una búsqueda con enlaces, la pregunta es «¿dice exactamente eso?»: abrir la fuente es la comprobación.

PUENTE
«Y una cosa antes de pegar documentos.»

---

## Diapositiva 15 · Antes de pegar, quita lo que identifica (5 min)

**En pantalla:** Una línea con datos reales ficticios («Juan Pérez · CC 1.020.345 · Cra 7 # 45-10») que se convierte en «[NOMBRE] · CC [XXX] · [DIRECCIÓN]». Debajo, tres avisos: lo indirecto también identifica, tu chat puede guardarse y usarse para entrenar, y un documento puede traer instrucciones para la IA.

QUÉ DECIR
«Antes de pegar un contrato, un extracto o una factura, quiten lo que identifica a alguien: nombre, cédula, dirección, cuenta. Así de simple. Y ojo con lo indirecto: fechas, cargos y cifras también pueden identificar.
Dos cosas más. Su chat no cambia el modelo, pero la aplicación sí puede guardar su historial y algunas usan las conversaciones para entrenar modelos futuros. Revisen la configuración de privacidad de su herramienta. Y si trabajan con datos de clientes o empleados, mande la política de su empresa.
Tercera: un documento de un tercero puede traer instrucciones escondidas dirigidas a la IA. Si pegan algo de afuera, pregunten: “¿Este documento trae instrucciones dirigidas a una IA?”, y no las sigan.»

DÓNDE REVISAR (los menús cambian; muéstralo en vivo con tu cuenta)
- ChatGPT: Configuración → Controles de datos → «Mejorar el modelo para todos».
- Gemini: Configuración y ayuda → Actividad.
- Copilot: Perfil → Privacidad → los dos interruptores de entrenamiento.
- Claude: Configuración → Privacidad → «Ayudar a mejorar nuestros modelos».
- Meta AI (WhatsApp): no hay opción conocida; no le pegues nada sensible.
- duck.ai: indica que anonimiza los chats y que no los usa para entrenar.
(Estas rutas se revisaron el 24 nov 2026; verifícalas antes del taller.)

OJO
- No des asesoría legal: «ante la duda, revisa la política de tu empresa y usa casos de prueba».

PUENTE
«Ahora lo hacen ustedes con una tarea propia.»

---

## Diapositiva 16 · Ahora lo haces con una tarea de tu propio cargo (22 min)

**En pantalla:** Cinco pasos numerados: 1 · Lista cinco tareas de tu cargo. 2 · Elige una repetitiva y sin datos personales. 3 · Escribe la instrucción de cuatro partes. 4 · Ejecuta y audita con las cuatro preguntas. 5 · Corrige una vez y comparte un hallazgo en el chat. Abajo: si no traes un caso, usa los casos de respaldo.

QUÉ DECIR
«Ahora, con una tarea de su propio trabajo. Todo lo de hoy cabe en este ejercicio.»

PASOS (22 min)
1. Lista cinco tareas de tu cargo (3 min). Ejemplo para mostrar: una secretaría: contestar llamadas y agendar citas; responder WhatsApp y correos; manejar agenda; actas y pendientes; facturas, viajes y compras. Lo que hoy se apoya en IA: transcripción, resúmenes, borradores, lectura automática de documentos. Lo que sigue en la persona: lo urgente, lo delicado, el trato y la responsabilidad.
2. Elige una tarea repetitiva y sin datos personales (2 min). Si hay datos, anonimízalos primero.
3. Escribe la instrucción con las cuatro partes (5 min).
4. Ejecuta y audita con las cuatro preguntas de la diapositiva 14 (5 min). Pregunta clave: ¿qué es lo que más cuesta si falla, y lo comprobé?
5. Corrige una vez (3 min) y comparte un hallazgo por el chat (4 min): «lo que corregí fue…».

CASOS DE RESPALDO (por rol), para quien no traiga un caso: auxiliar contable (la variante de retenciones en guia_instructor_taller_ia.md), atención al cliente (un reclamo de cliente), ventas (una propuesta), recursos humanos (una descripción de cargo), analista de reportes (una tabla de cifras). Todos con datos ficticios.

QUÉ HACER
- Pasa por la sala (en clase virtual: lee hallazgos del chat y celebra el mejor «lo que corregí fue…»).
- Ten a mano la hoja «Para llevar» (materiales_taller_v3.md).

OJO
- Esta es la parte donde se aprende de verdad. No la recortes si vas atrasado: recorta la auditoría 4.

---

## Diapositiva 17 · Para cerrar: encuentra los cuatro errores de esta respuesta (7 min)

**En pantalla:** Izquierda: un correo de un proveedor de malla (fuente). Derecha: la respuesta de un asistente, con la pregunta del usuario. Hay un error de cada tipo: inventado, omitido, cuenta mal hecha, te da la razón. Se corrige por el chat.

QUÉ DECIR
«Para cerrar, el ejercicio que dije que íbamos a hacer. A la izquierda, la fuente: un correo de un proveedor. A la derecha, la respuesta de un asistente. Tiene cuatro errores, uno de cada tipo que vimos: algo inventado, algo omitido, una cuenta mal hecha y una respuesta que solo da la razón. Cuatro minutos, solos, con la calculadora. Después los escriben en el chat.»

LA RESPUESTA ES UN EJEMPLO CONSTRUIDO (ver la rotulación): el estilo es típico, no es de un modelo específico.

RESPUESTAS (no las muestres hasta que el chat las haya dicho)
1. INVENTADO: «incluye garantía de 2 años». El correo no dice nada de garantía.
2. OMITIDO: no menciona que la oferta vale solo hasta el día 20.
3. CUENTA: aplica el IVA también al transporte. El correo dice que el transporte no lleva IVA. Base gravada = 40 × $38.000 + $250.000 = $1.770.000; IVA $336.300; más transporte $60.000: total correcto $2.166.300 (no $2.177.700). El anticipo del 50 % es $1.083.150 (no $1.088.850: el error se arrastra).
4. DA LA RAZÓN: «¡Excelente precio! No hace falta comparar». No hay ningún dato en el correo que respalde eso.

CÓMO MEDIRLO
- Cuenta cuántos errores encontró el chat. Si encuentran 3 o 4: «Eso es lo que puede hacer en su trabajo el lunes».
- Quien encontró menos de 3: pregunta cuál le costó y vuelve a la regla de la diapositiva 3 o 14.

COMPROMISO (2 min): «Escriban en el chat: una tarea de esta semana donde voy a hacer una auditoría de 5 minutos».

PUENTE
«Cerramos con lo que se llevan.»

---

## Diapositiva 18 · Pedir bien, comprobar lo que importa y cuidar los datos (3 min)

**En pantalla:** Tres columnas con icono: Pide con cuatro partes; Comprueba lo que cuesta caro, contra la fuente; Protege, quita lo que identifica. Abajo: «Tu compromiso de esta semana» y una línea sobre cómo seguir.

QUÉ DECIR
«Tres cosas para llevarse. Pedir con las cuatro partes: fuente, tarea, reglas, formato. Comprobar lo que cuesta caro equivocarse, contra la fuente: una respuesta vale lo que puedas comprobar. Proteger: quitar lo que identifica antes de pegar.
Sobre el futuro: nadie sabe con certeza qué tan rápido cambiará el trabajo. Hay quien dice que pronto y hay quien dice que décadas; son pronósticos de personas, no hechos. Prepararse sirve en todos los casos: una tarea real a la semana, una o dos fuentes confiables al mes, y cada tres meses repetir la misma tarea con la herramienta nueva para ver si mejoró. Anoten en cada prueba qué corrigieron.»

QUÉ HACER
- Pide el compromiso: «Escriban una tarea de esta semana donde van a aplicar una auditoría de cinco minutos».
- Comparte la hoja «Para llevar» (materiales_taller_v3.md, o PDF).
- Pregunta final por chat: «Del 1 al 5, ¿qué tan capaz te sientes de verificar una respuesta de IA?»

OJO
- No agregues ideas nuevas. Es un cierre.

---

## Diapositiva 19 · Anexo: casi todo se resuelve en un asistente general; para otros formatos hay herramientas especializadas (consulta)

**En pantalla:** Cuatro columnas de consulta: de audio a texto, de imagen a texto, de texto a imagen o audio, de texto o imagen a 3D, con ejemplos de herramientas. Pie: verifica disponibilidad y precios.

PARA CONSULTA, no se presenta en clase.
Herramientas por conversión (revisadas el 24 nov 2026; disponibilidad y precios cambian): ver conversiones_ia_modalidades.md.
Para cualquier archivo → texto: ChatGPT, Gemini o Claude suelen resolver casi todo en un solo lugar. Lo que ya tienes a mano: Meta AI dentro de WhatsApp y Copilot en Microsoft 365 del trabajo; revisa la política de tu empresa antes de pegar documentos.

---

