# De la Práctica a la Teoría: Qué Saber para Usar Mejor la IA Hoy

Este documento invierte el orden tradicional de enseñanza: **primero miramos qué puede hacer una persona hoy con IA en el mundo real**, y a partir de esas capacidades definimos **qué conceptos *high-level* necesita entender** para sacarle el máximo provecho, evitar errores costosos y no depender a ciegas. Los 6 principios actúan como lentes transversales que aplican a cualquier tarea.

---

## Parte 1: ¿Qué pueden hacer las personas hoy con IA? (Capacidades Reales)

Hoy cualquier persona —sin saber programar— puede usar herramientas de IA para resolver 6 grandes familias de tareas cotidianas y laborales:

1. **Sintetizar y estructurar caos:** Pasar actas de reunión, correos largos, notas de voz o hilos de mensajes a tablas de compromisos, resúmenes ejecutivos o listas de acción.
2. **Consultar y auditar documentos propios:** Revisar contratos, pólizas, manuales técnicos, estados financieros o normas para ubicar cláusulas, riesgos o datos específicos.
3. **Analizar imágenes, facturas y datos visuales:** Tomar foto a una factura, un tablero, una gráfica o un apunte para extraer cifras, pasarlas a tabla o detectar inconsistencias.
4. **Redactar, traducir y adaptar tonos:** Escribir desde un derecho de petición o una propuesta comercial hasta un correo delicado, ajustando formalidad, claridad y enfoque según el destinatario.
5. **Simular contrapartes y pensar mejor (Sparring):** Pedirle a la IA que actúe como un cliente difícil, un abogado exigente o un revisor crítico para encontrar huecos en un argumento antes de exponerlo.
6. **Automatizar flujos y crear pequeñas herramientas:** Generar fórmulas de hojas de cálculo, scripts sencillos, plantillas repetitivas o asistentes con instrucciones fijas para tareas recurrentes.

---

## Parte 2: ¿Qué necesitan saber *High-Level* para dominar esas aplicaciones?

Para pasar de "pedir cosas al azar" a **usar la IA con criterio y control**, conviene dominar **6 principios fundamentales**:

### 1. Ventana de Contexto y "Lost in the Middle" (La mesa de trabajo)
* **Qué es *high-level*:** La IA procesa el texto en unidades llamadas *tokens* y tiene un límite de cuánto puede sostener activo en su ventana de contexto. En textos muy largos, puede pasar por alto detalles enterrados en la mitad o perder fuerza respecto a instrucciones muy lejanas.
* **Para qué sirve en la práctica:** Explica por qué **pegar el texto o fragmento clave** mejora drásticamente las respuestas y por qué conviene dividir documentos enormes, pedir citas literales o resumir por secciones en vez de pegar cientos de páginas de golpe.

### 2. Predicción Probabilística vs. Verdad (Por qué alucina)
* **Qué es *high-level*:** Un modelo de lenguaje no consulta una enciclopedia de verdades ni comprende como una persona: calcula qué fragmento de texto es más probable a continuación según los patrones estadísticos aprendidos.
* **Para qué sirve en la práctica:** Explica por qué puede inventar normas, fechas o cifras con tono seguro si le falta información, y establece la regla de **anclar la respuesta a tu fuente (*grounding*)** exigiendo que distinga lo explícito en el texto de lo que infiere o no aparece.

### 3. Pesos Congelados vs. Memoria y Contexto de la App
* **Qué es *high-level*:** Durante el uso cotidiano, los parámetros internos (pesos) del modelo base están congelados: el modelo no se reentrena contigo en cada chat. Sin embargo, las aplicaciones pueden añadir **memoria guardada**, **archivos de proyecto** o **búsqueda externa**, y algunas plataformas pueden usar conversaciones para futuros entrenamientos según tu configuración de privacidad.
* **Para qué sirve en la práctica:** Aclara por qué una herramienta puede conservar preferencias o documentos de un proyecto (la app los guarda como archivos y los agrega al texto) sin que cambien los pesos del modelo, y recuerda la regla de privacidad: **no subas cédulas, claves, cuentas ni datos sensibles sin anonimizar**.

### 4. Multimodalidad y Límites del Cálculo
* **Qué es *high-level*:** Internamente, distintos tipos de información (texto, imagen, audio, código) se representan mediante números para que la red los procese, pero en la práctica los sistemas combinan módulos especializados (visión, transcripción, ejecución de código o herramientas). Ver una imagen no equivale a hacer aritmética exacta de memoria.
* **Para qué sirve en la práctica:** Permite combinar formatos (subir una foto o PDF con una instrucción clara), pero advierte que en **sumas, impuestos, porcentajes o tablas grandes** conviene pedir cálculo paso a paso o ejecución de código/hoja de cálculo y verificar siempre los totales.

### 5. Sesgo en los Datos, "Promedio" y Complacencia (RLHF)
* **Qué es *high-level*:** El modelo refleja los patrones y desequilibrios de sus datos de entrenamiento (por ejemplo, mayor abundancia de ciertos idiomas o contextos que de normativa local o procesos internos), además de un ajuste de comportamiento que suele hacerlo **servicial, fluido y tendiente a complacer** o dar la razón.
* **Para qué sirve en la práctica:** Explica por qué un pedido vago da una respuesta genérica y por qué, en *sparring* o crítica, si no le ordenas lo contrario, puede suavizar sus objeciones. Obliga a **definir rol, contexto local, criterio de crítica y formato**.

### 6. Costo del Error y Juicio Humano (Dónde está la línea)
* **Qué es *high-level*:** La IA optimiza fluidez, velocidad y patrones probables; **no responde legal, ética ni financieramente** por el resultado.
* **Para qué sirve en la práctica:** Ordena cada tarea según qué pasa si falla:
  * **Bajo costo de error** (borradores, lluvias de ideas, primeras estructuras, fórmulas base) -> Mayor autonomía para iterar rápido.
  * **Alto costo de error** (impuestos, contratos, salud, decisiones legales o financieras) -> La IA arma el borrador o el checklist, **la persona audita y decide**.

---

## Parte 3: Método Rápido para Pedir Bien y Auditar

### Fórmula de 4 partes para una buena instrucción
1. **Contexto / Fuente:** Qué situación es o qué texto/archivo adjuntas.
2. **Tarea concreta:** Qué quieres que haga exactamente.
3. **Reglas y límites:** Qué debe evitar, qué tono usar o qué hacer si no encuentra el dato (ej. *"si no está en el texto, di 'No consta'"*).
4. **Formato de salida:** Tabla, viñetas, pasos o borrador breve.

### Rutina de auditoría en 30 segundos
* **Revisa que esté completa:** ¿Respondió todo lo que pediste? A veces anuncia una parte y no la escribe.
* **Separa dato vs. suposición:** Pide qué viene textual del documento y qué es inferencia.
* **Exige trazabilidad:** Pide citar cláusula, sección, fila o párrafo. Si la IA buscó en internet, abre la fuente y comprueba que dice exactamente eso.
* **Revisa lo crítico:** Verifica números, fechas, montos y normas vigentes antes de enviar o decidir.

---

## Resumen: Puente entre Aplicación, Principio y Acción

| Si quieres hacer esto hoy... | Principio *High-Level* clave | Acción práctica que mejora el resultado |
| :--- | :--- | :--- |
| **Sintetizar actas o hilos largos** | Ventana de contexto (`lost in the middle`) | Dividir textos muy extensos y pedir tabla con columnas fijas. |
| **Auditar contratos o documentos** | Predicción probabilística vs. verdad | Anclar al archivo y exigir cita exacta + indicar qué no consta. |
| **Leer facturas, fotos o cifras** | Multimodalidad y límites del cálculo | Extraer a tabla, pedir cálculo por código/pasos y revisar sumas. |
| **Simular contraparte (*sparring*)** | Sesgo al promedio y complacencia | Pedir objeciones duras, vacíos lógicos y contraargumentos reales. |
| **Crear plantillas o automatizaciones** | Pesos congelados, contexto y costo del error | Dar ejemplos de estilo, probar en casos límite y validar salida. |
| **Trabajar con archivos delicados** | Pesos congelados vs. memoria/privacidad | Quitar datos sensibles (cédulas, cuentas, nombres) y revisar ajustes. |
