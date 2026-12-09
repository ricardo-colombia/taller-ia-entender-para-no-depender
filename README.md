# IA: Entender cómo funciona para usarla bien

Materiales completos para un taller práctico de 2 horas sobre fundamentos de Inteligencia Artificial, pensamiento crítico y aplicaciones reales.

## Dos versiones
- **Versión 1 (completa, 42 diapositivas):** explica cómo funciona la IA por dentro (neuronas, entrenamiento, modelos de lenguaje) antes de practicar.
- **Versión 2 (sencilla, 27 diapositivas):** para quien quiere usar la IA y sacarle provecho. Deja una sola idea de funcionamiento, cuatro límites prácticos, instrucción de 4 partes, cómo mejorar la instrucción por versiones, revisión en 30 segundos, cuidado de datos, un cargo visto como lista de tareas, 4 demostraciones en vivo de 10 minutos pensadas para clase virtual (el público predice y corrige por el chat), una tarea opcional con caso propio, roles comunes con el método de cuatro pasos y dos diapositivas finales: las tres escuelas sobre el futuro de la IA y qué hacer para prepararse.

## Versión 3 (recomendada para clase virtual de 2 horas)
- **`taller_ia_v3_pedir_verificar_proteger.pptx`** (19 diapositivas) y **`guion_presentador_v3.md`**: rediseño desde cero tras el análisis adversario (`analisis_adversario_v3_rediseno.md`). Ritmo: un reto de verificación al inicio, una sola idea sobre cómo funciona, cuatro auditorías de 10 minutos donde todos ejecutan a la vez y comprueban contra la fuente (omisión, fiel no es legal, cuenta mal hecha, te da la razón), instrucción de cuatro partes armada con lo corregido, cuánto verificar según el costo del error, datos, «Tu caso» de 22 minutos y una salida con evaluación.
- **`materiales_taller_v3.md`**: factura del reto, respuestas de respaldo (ejemplos construidos y rotulados) por auditoría, el ejercicio de salida con su clave y la hoja para llevar.
- Las versiones 1 y 2 se conservan; la v1 queda como material para un módulo opcional «por dentro».

## Contenido del repositorio
- **`taller_ia_v2_usar_y_aprovechar.pptx`** y **`guion_presentador_v2.md`**: presentación y guion de la versión 2 para clase virtual (46 min de lo básico, pausa de 5, 64 min de demostraciones, conversación y cierre, 5 de margen). Las hojas de trabajo quedan como práctica opcional para después.
- **`guia_demostraciones_v2.md`** (y **`.pdf`**): hoja de apoyo para el presentador durante las cuatro demostraciones de la versión 2: qué preparar antes, la instrucción lista para copiar, la pregunta para el chat, lo que debe aparecer, una corrección de respaldo y qué hacer si algo falla.
- **`taller_ia_entender_para_no_depender.pptx`**: Presentación principal de 42 diapositivas, editable en PowerPoint, Keynote o Google Slides. Diseño asertivo-evidencial: cada título afirma una idea y la diapositiva muestra la evidencia, con poco texto. El guion completo va en las notas del presentador.
- **`guion_presentador_taller_ia.md`**: Texto para decir en voz alta, diapositiva por diapositiva, con tiempos, acciones, advertencias y puentes (el mismo contenido de las notas).
- **`hojas_de_trabajo_estaciones.pdf`** y **`.md`**: Una hoja por estación (caso, instrucción para copiar, qué revisar y variante difícil) y un resumen para llevar. El PDF es para imprimir; el `.md`, para compartir por enlace.
- **`analogias_para_explicar_ia.md`**: Analogías de la naturaleza y la vida diaria para explicar cada concepto sin matemáticas (río, agua en la montaña, refranes, espejismo…), con qué se corresponde con qué y dónde falla cada una.
- **`guia_instructor_taller_ia.md`**: Logística, agenda, respuestas esperadas de las estaciones y sus variantes difíciles, diseño para distintos cerebros y preguntas difíciles del público.
- **`analisis_adversario_taller_ia.md`**: Revisión crítica de la presentación y el contenido: errores, riesgos en sala, gaps y su estado.
- **`mapa_practica_teoria_ia.md`**: Documento base con las 6 capacidades reales, los 6 principios *high-level* y el método de 4 pasos para pedir y auditar.
- **`mapeo_roles_a_ia.md`**: Hoja de trabajo para dividir un cargo en tareas, clasificarlas y asignar una categoría de herramienta de IA; incluye el ejemplo de secretaría y otros roles comunes.
- **`conversiones_ia_modalidades.md`**: Mapa de herramientas según formato de entrada y salida (Audio, Imagen, 3D y Texto).
- **`hoja_tecnicas_prompting.md`**: Hoja de una página con cuatro técnicas para pedir mejor (delimitar, pasos, ejemplos, razonamiento), para «Tu caso».
- **`ejemplos/`**: Material de los casos (la factura ficticia de la estación 3 en imagen, para fotografiarla o subirla al chat) y `red_neuronal_luz.py`, que reproduce los números reales de las diapositivas 10 a 12.
- **`archivo/`**: Versiones anteriores, que no deben proyectarse (la presentación web de 16 diapositivas).

## Cómo usar la presentación en Google Slides
1. Sube `taller_ia_entender_para_no_depender.pptx` a Google Drive.
2. Haz clic derecho sobre el archivo y elige **Abrir con → Google Slides**. Drive lo convierte automáticamente en una presentación editable.
3. Las notas del presentador se conservan en la conversión; para verlas usa **Ver → Mostrar notas del orador** dentro de Google Slides.

## Estructura del taller
- **Parte 1 (54 min, diapositivas 1–26):** apertura con un caso real, objetivos, qué es un computador y cómo se le dan instrucciones hoy, qué tareas ya resuelve la IA, qué significa ser inteligente, cómo se ajusta (datos, sesgo, ajuste, neuronas), una red de verdad con pesos reales (la luz y el interruptor), cómo procesa texto, genera y se entrena un modelo de lenguaje, por qué alucina, cuatro límites prácticos y las 4 preguntas para evaluar cualquier sistema.
- **Pausa (5 min, diapositiva 27).**
- **Parte 2 (61 min, diapositivas 28–41):** instrucción de 4 partes, dos diapositivas sobre cómo pedir mejor (iterar por versiones y cuatro técnicas, basadas en el tutorial de prompting de la Semana 7 de MAIA), revisión en 30 segundos, privacidad, un cargo visto como lista de tareas, 4 estaciones de 10 minutos con hojas de trabajo (actas, contratos, facturas y reclamos), roles comunes con el método para mapear un cargo a tareas y herramientas de IA (`mapeo_roles_a_ia.md`), las tres escuelas de predicción sobre el futuro de la IA y qué hacer para prepararse.
- **Anexo (diapositiva 42):** herramientas por formato, para consulta.
