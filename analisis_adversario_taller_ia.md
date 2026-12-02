# Análisis adversario del taller «IA: entender para no depender»

Ejercicio de revisión crítica: se asume un asistente escéptico que busca dónde el taller puede fallar, enseñar algo impreciso o dejar a alguien sin herramientas. Cada hallazgo indica su estado.

**Estados:** ✅ corregido en el .pptx / la guía · 🟡 mitigado en el guion (depende del presentador) · 🔴 pendiente.

---

## 1. Hallazgos de contenido (lo que podría ser falso o engañoso)

| # | Diap. | Ataque | Riesgo | Estado |
| :-: | :-: | :-- | :-- | :-: |
| C1 | 8 | Los porcentajes 74 / 19 / 7 parecen datos reales de un modelo. | El público los toma como medición. | ✅ Se rotuló «(EJEMPLO)» y el guion dice que son ilustrativos. |
| C2 | 8 | «Cada token mira a todos los demás» no es exacto: al generar, cada token se apoya en lo anterior. | Un perfil técnico corrige en público. | ✅ Texto cambiado a «pesa qué otras piezas importan»; el matiz queda en el guion. |
| C3 | 9 | «Suele perder detalles» en PDFs de 120 páginas exagera frente a modelos de contexto largo. | Un asistente que sí lee el PDF contradice la diapositiva. | ✅ Cambiado a «puede perder». |
| C4 | 10 | «Exige validación humana» sugiere que siempre revisa una persona; en la práctica suele pedirte confirmar. | Idea falsa sobre el antifraude. | ✅ «te pide confirmar con una persona». |
| C5 | 13 | El prompt pedía «Riesgo si se atrasa» y a la vez «no inventes»: la columna de riesgo obliga a inferir. | El modelo inventa y el ejercicio contradice su propia regla. | ✅ Ahora pide citar la frase que respalda el riesgo. |
| C6 | 14 | «No consta» podría leerse como «no hay norma que aplique». | Alguien decide sin considerar ley supletoria. | 🟡 Advertencia en el guion; no es asesoría legal. |
| C7 | 14 | La cláusula parece calcada de la ley de arrendamiento urbano, pero la diapositiva no dice de qué tipo de arriendo es. | Respuestas sobre régimen legal incorrecto. | 🟡 El guion pide verificar el régimen aplicable. |
| C8 | 15, 16 | La IA puede inventar normas y plazos (derecho de petición, retenciones). | El participante cita un plazo falso. | 🟡 Guion: verificar en fuente oficial. |
| C9 | 5 | «Millones de perillas» subestima los modelos grandes. | Imprecisión menor. | 🟡 Se corrige oralmente (miles de millones); texto de la diapositiva se mantuvo corto. |
| C10 | 2 | Promete «sin fórmulas para decorar», pero las diapositivas 5 y 6 traen fórmulas. | Contradicción aparente. | 🟡 El guion presenta las fórmulas como opcionales «para los curiosos». |

## 2. Hallazgos de diseño del taller (lo que podría salir mal en sala)

| # | Ataque | Riesgo | Estado |
| :-: | :-- | :-- | :-: |
| D1 | **No hay pausa** en 120 minutos de pantalla y chat. | Fatiga a mitad del bloque 2. | ✅ Pausa de 5 min tras la diapositiva 10; el bloque 1 pasa a 55 min. |
| D2 | Cuatro diapositivas seguidas de teoría (4 a 7) para un público mixto. | Pérdida de atención, perfil técnico se aburre y el no técnico se pierde. | 🟡 Guion con analogías (apartamento, factura, tostadora) y recorte posible: omitir diap. 6 si vas atrasado. |
| D3 | Las respuestas esperadas dependen del modelo: dos intentos pueden dar tablas distintas. | El instructor «corrige» una respuesta válida. | 🟡 Guion: probar antes del taller y no buscar la tabla idéntica. |
| D4 | La estación 2 original no incluía la pregunta trampa en el prompt. | La trampa no se activa si nadie la pregunta. | ✅ El guion y la guía agregan la cuarta pregunta. |
| D5 | La nota del caso 3 en el Kit revelaba el error. | Se arruina el ejercicio. | ✅ Corregido en el commit anterior. |
| D6 | Sin conexión, sin cuenta o con datos corporativos bloqueados. | El taller se detiene. | 🟡 Plan B en la guía (duck.ai, parejas, demo). Verifica duck.ai antes. |
| D7 | Ejercicios con documentos propios: alguien sube información sensible. | Incidente de datos. | 🟡 Regla de oro en diapositivas 2 y 11 y en el guion. |
| D8 | El tiempo de las estaciones (10 min) es ajustado; la primera suele pasarse. | Se pierde el cierre. | 🟡 El guion permite que la estación 4 sea una demo en pantalla. |

## 3. Gaps (lo que falta)

| # | Gap | Propuesta | Estado |
| :-: | :-- | :-- | :-: |
| G1 | No hay demo en vivo de alucinación, solo porcentajes ilustrativos. | Hacer una demo de 1 minuto en la diap. 8 o 9 (pregunta sobre un dato inexistente). | 🟡 Sugerida en el guion. |
| G2 | No hay material para llevar (resumen de una hoja con el método de 4 partes y las 4 preguntas). | Crear un handout A5. | 🔴 |
| G3 | No hay instrumento de evaluación (¿aprendieron?, ¿qué faltó?). | Una pregunta de salida y un formulario de 3 ítems. | 🟡 La pregunta de salida está en el guion; falta el formulario. |
| G4 | No se aborda el costo ni los planes gratuitos frente a pagos. | Una frase en la diap. 12. | 🔴 |
| G5 | No se muestra cómo desactivar el uso de chats para entrenamiento (cambia por herramienta). | Capturas por herramienta, verificadas el día del taller. | 🔴 |
| G6 | No se cubren riesgos de documentos con instrucciones ocultas (inyección de instrucciones) al auditar archivos de terceros. | Una advertencia breve en la diap. 11. | 🔴 |
| G7 | No se revisó accesibilidad en sala (contraste, tamaño de letra desde la última fila) ni hay versión impresa. | Revisar con el proyector real. | 🟡 Checklist en la guía («Diseño para distintos cerebros»); falta la prueba en sala. |
| G8 | No se había visto la presentación renderizada. | Renderizar y revisar. | ✅ Renderizada con LibreOffice; se corrigieron títulos que invadían las tarjetas (diap. 4, 7 y 12) y un «(EJEMPLO)» duplicado en la diap. 8. |
| G9 | **Casi sin gráficos:** 11 de 17 diapositivas eran solo tarjetas de texto. Quien procesa mejor con imágenes, o se distrae con bloques de texto, pierde el hilo. | Un visual que explique la idea (no decoración) en cada diapositiva de texto. | ✅ Ver sección 5. |
| G10 | No se explicaba cómo se atiende a perfiles distintos (TDAH, dislexia, baja visión, perfil técnico frente a no técnico). | Aplicar Diseño Universal para el Aprendizaje. | ✅ Sección nueva en la guía; descripciones en voz alta en el guion. |

## 4. Cambios aplicados a la presentación

- Diap. 8: rótulo «(EJEMPLO)» en los porcentajes y texto de autoatención más preciso.
- Diap. 9: «puede perder detalles».
- Diap. 10: antifraude «te pide confirmar con una persona».
- Diap. 13: columna de riesgo con cita textual.
- Notas del presentador de las 17 diapositivas reemplazadas por el guion completo (qué decir, qué hacer, ojo, puente).

No se agregaron ni quitaron diapositivas.

## 5. Gráficos agregados (palabra + imagen)

Cada gráfico explica la idea de su diapositiva y está descrito en voz alta en el guion. Todos son formas nativas editables o iconos PNG (Lucide, licencia ISC) con texto alternativo.

| Diap. | Gráfico | Qué enseña |
| :-: | :-- | :-- |
| 2 | Engranaje y matraz | Primera hora = entender; segunda = probar. |
| 3 | Un icono por tarea | Ancla visual de cada familia de tareas. |
| 4 | Fila de pacientes → estetoscopio; nube de puntos verdes con un punto naranja por fuera | Aprender es acumular casos; el sesgo es quedar fuera de los datos. |
| 9 | Barras en U; candado + libreta; pulgar arriba | Se pierde la mitad del texto; pesos fijos frente a memoria de la app; complacencia. |
| 10 | Icono por pregunta y barra de riesgo al 87 % | La IA entrega una probabilidad, no un sí o un no. |
| 11 | «Juan Pérez · CC…» → «[NOMBRE] · CC [XXX]» y escudo | Qué significa anonimizar, en un ejemplo. |
| 12 | Icono por modalidad (audio, imagen, 3D, texto) | Encontrar rápido el bloque de consulta. |
| 13–16 | Barra de tiempo 1′ · 8′ · 3′ | Estructura idéntica y visible en las cuatro estaciones. |
| 13 | Esqueleto de la tabla con «Por definir» | Formato esperado sin dar la respuesta. |

No se agregó nada en la diap. 15 para no delatar el error de la factura. El render se hizo con LibreOffice, que sustituye Calibri y Cambria por fuentes métricamente compatibles; en PowerPoint o Google Slides puede variar ligeramente.

---

# Segunda ronda (24 nov 2026)

Revisión con la presentación renderizada, midiendo tamaño de letra, contraste y palabras por diapositiva, y leyendo cada afirmación como lo haría un contador, un abogado, un ingeniero de IA y un participante sin conocimientos técnicos.

**Corregido (grupo 1):** R1, R2, R3, R4, R5, R6, R7 y V3, en la presentación, las notas, el guion y la guía. El resto sigue pendiente.

**Severidad:** 🔴 alta (enseña algo falso, se contradice o puede desarmar el taller en sala) · 🟠 media · ⚪ baja.

## 6. Errores de contenido y lógica

| # | Sev. | Diap. | Ataque | Propuesta |
| :-: | :-: | :-: | :-- | :-- |
| R1 ✅ | 🔴 | 10 | **La regla final se vuelve contra el taller.** «Si no puedes responder una de las cuatro, todavía no confíes en esa IA». Para ChatGPT, Gemini o Claude nadie en la sala puede responder «¿con qué datos aprendió?», porque las empresas no lo publican en detalle. Aplicada al pie de la letra, la regla prohíbe las herramientas que usamos en el bloque 2. | Cambiarla por: «Cada pregunta que no puedas responder es una razón para verificar más». |
| R2 ✅ | 🔴 | 8 | **Solo «2029» aparece como inventado.** Sin el contrato, «30 días» (74 %) y «diciembre» (19 %) también son inventados. La etiqueta enseña que la alucinación es la opción improbable, cuando el peligro real es que la más probable también es inventada y suena segura. | Quitar «(inventado)» y rotular las tres: «Ninguna sale de tu contrato». |
| R3 ✅ | 🔴 | 15 | **Un contador puede objetar el «error».** En una factura colombiana el total suele ser subtotal + IVA (2.975.000). La retención la aplica quien paga, y el neto a pagar es 2.875.000. Así, «Total reportado: 2.975.000» puede ser correcto, y el ejercicio se cae en sala. | Renombrar la línea a «Neto a pagar reportado» o «Valor a pagar después de retenciones». El error queda inequívoco. |
| R4 ✅ | 🟠 | 8 | «Calcula… la continuación más verosímil» supone que siempre elige la más probable. En la práctica muestrea con algo de azar, y el guion mismo usa ese azar para explicar por qué dos personas reciben respuestas distintas. | «Elige entre las continuaciones más probables». |
| R5 ✅ | 🟠 | 9 | «Tres cosas que explican **la mitad** de los errores» es una cifra sin fuente, en un taller que enseña a desconfiar de cifras seguras. | «Tres cosas que explican muchos de los errores». |
| R6 ✅ | 🟠 | 3 vs 15 | La diapositiva 3 dice que ya funciona «revisar sumas y retenciones», y la 15 dice que la IA puede repetir el total impreso sin calcular. | En la 3: «extraer cifras y pedir que muestre el cálculo». |
| R7 ✅ | 🟠 | 1 y guion | **Promesa imposible:** «Datos protegidos» y «les prometo… sus datos protegidos». El taller no controla lo que hacen los proveedores con lo que se pega. | «Cuidamos tus datos» o «Cómo proteger tus datos». |
| R8 | 🟠 | 2 y 11 | **Ley 1581 mal encuadrada.** La ley regula a quien trata datos de terceros, como una empresa con los de sus clientes. Pegarlos en una IA externa puede ser una transmisión o transferencia internacional que exige autorización, y muchas empresas lo prohíben por política interna. Además, cambiar el nombre por [NOMBRE] es seudonimizar: con dirección, fechas y cifras la persona puede seguir siendo identificable. | Dos frases: «Si son datos de otros (clientes, empleados), revisa la política de tu empresa» y «Quita también lo que identifica indirectamente». |
| R9 | 🟠 | 7 | La tarjeta «La arquitectura manda» choca con «No hay reglas escritas a mano: lo que sabe está en los pesos». Las dos juntas confunden qué «manda». | «Capas que construyen ideas». |
| R10 | ⚪ | 13 | El «cuello de botella» entre Pedro y el viernes es una inferencia: el texto no dice que la revisión del contrato sea requisito para firmar. El ejercicio pide no inferir y la diapositiva infiere. | «Pregunta: ¿la revisión de Pedro bloquea la firma? El texto no lo dice». |
| R11 | ⚪ | 5 | La curva de error no dice que es ilustrativa, y «En cálculo se llama descenso del gradiente» mezcla cálculo con optimización. | «(ilustrativo)» y «Se llama descenso del gradiente». |

## 7. Diseño pedagógico

| # | Sev. | Ataque | Propuesta |
| :-: | :-: | :-- | :-- |
| P1 | 🔴 | **Los ejercicios dependen de que la IA falle, y los modelos actuales a menudo no fallan.** Si el modelo encuentra el error de la factura, respeta «Por definir» y responde «No consta», la lección que queda es «la IA no se equivoca», lo contrario de lo que se quiere enseñar. | Probar cada caso antes del taller con las herramientas de la sala. Preparar una **variante difícil** por estación: un contrato de 3 páginas con la cláusula enterrada, una factura con ReteIVA y ReteICA, un acta más larga. Y un mensaje para cuando acierta: «Sabes que acertó solo porque verificaste». |
| P2 | 🔴 | **La diapositiva 2 promete «de la práctica a la teoría», pero el taller hace lo contrario:** 50 minutos de teoría (diapositivas 4 a 10) antes de que nadie toque una herramienta. Para adultos es el tramo de mayor abandono de atención. | Un gancho práctico de 3 minutos al inicio: todos preguntan al chat «¿cuándo vence mi contrato de arriendo?» sin darle el contrato. La alucinación aparece en vivo y las diapositivas 8 y 9 la explican después. |
| P3 | 🟠 | Las diapositivas 5 a 7 (gradiente, neurona, red) no alimentan ninguna estación ni ninguna de las 4 preguntas. Son 17 minutos con la mayor carga de jerga («Transformer», «autoatención», «deep learning», «descenso del gradiente») en un taller que promete «sin jerga». | Fusionar 6 y 7 en una sola diapositiva y usar los 5 minutos que se liberan en P2. |
| P4 | 🟠 | Falta un concepto clave de los asistentes actuales: **búsqueda web, archivos y herramientas** (ejecutar código, leer PDF). Cambia el perfil de error: las citas existen pero pueden estar mal leídas. El mapa de teoría lo menciona; la presentación no. | Una línea en la diapositiva 9 o un cuarto límite: «Si busca en internet, verifica la fuente que cita». |
| P5 | 🟠 | La diapositiva 12 (anexo con 30 herramientas) queda en medio del bloque práctico, entre el método y la estación 1, y corta el impulso justo antes de practicar. Además omite las IA que más usa el público colombiano: **Meta AI dentro de WhatsApp** y **Copilot** en Microsoft 365 del trabajo. | Moverla después de la 17 como anexo y nombrar Meta AI y Copilot. |
| P6 | 🟠 | La estación 2 usa una sola cláusula de 3 líneas: es demasiado fácil y no pone a prueba la ventana de contexto que se explicó en la 9. | Ver variante difícil en P1. |
| P7 | ⚪ | No hay objetivos de aprendizaje explícitos ni forma de saber si se lograron (gap G3 abierto). | Tres objetivos en la diapositiva 2 y una pregunta de salida medible. |

## 8. Diseño visual y accesibilidad (medido)

| # | Sev. | Hallazgo | Propuesta |
| :-: | :-: | :-- | :-- |
| V1 | 🔴 | **Demasiado texto para proyectar.** Entre 80 y 193 palabras por diapositiva (la 13 tiene 193; la 9, 184). Es un documento para leer, no una presentación: mientras el público lee, no escucha. Referencia habitual: menos de 50 palabras por diapositiva. | Pasar el detalle a las notas o a un handout y dejar en pantalla títulos, gráficos y frases clave. Es el cambio de mayor impacto y de mayor esfuerzo. |
| V2 | 🔴 | **Letra pequeña.** El cuerpo de texto va de 11,5 a 14,5 pt; los rótulos del gráfico de neurona (diap. 6), a 9 pt. Desde la última fila de una sala, menos de 18 pt no se lee bien. | Cuerpo de al menos 18 pt, lo que obliga a V1. |
| V3 ✅ | 🟠 | **Contraste insuficiente del naranja.** El naranja #C96F40 sobre blanco da 3,6:1 y sobre el fondo crema 3,45:1; el texto pequeño necesita 4,5:1 (WCAG AA). Se usa en los encabezados de las estaciones, en las etiquetas que agregué en las diapositivas 4, 9 y 13 y en el texto blanco sobre naranja (barra de tiempo y círculos numerados). El naranja oscuro #A95024 da 5,4:1 y ya está en la paleta. | Usar #A95024 para todo el texto naranja menor de 18 pt. |
| V4 | ⚪ | El icono de espadas para «Probar tus argumentos» connota pelea más que contraste de ideas. | Cambiarlo por una balanza o un signo de interrogación. |

## 9. Consistencia entre documentos

| # | Sev. | Hallazgo |
| :-: | :-: | :-- |
| K1 | 🟠 | `workshop_ia_entender_para_no_depender.html` (16 diapositivas) es una versión anterior con contenido distinto. Alguien puede proyectarla por error. Conviene borrarla o moverla a una carpeta `archivo/`. |
| K2 | ⚪ | La guía dice «Qué hacer (9 min)» en cada estación y la barra de tiempo dice 1′ leer + 8′ hacer. |
| K3 | ⚪ | El mapa de teoría tiene 6 principios; la presentación no trata «Multimodalidad y límites del cálculo» como concepto, solo lo muestra en la estación 3. |
| K4 | ⚪ | Lenguaje: el guion dice «bienvenidos»; «les doy la bienvenida» incluye a todo el público. |

## 10. Prioridad sugerida

1. **Rápidos y de alto impacto (texto):** R1, R2, R3, R4, R5, R6, R7 y V3. Unos 30 minutos.
2. **Antes de dar el taller:** P1 (probar los casos y preparar variantes difíciles) y P2 (gancho práctico al inicio).
3. **Rediseño:** V1 y V2 (menos texto, letra más grande), P3 y P5. Es la parte que más mejora la experiencia en sala y la que más trabajo exige.

---

# Tercera ronda: rediseño completo (24 nov 2026)

La presentación pasó de 17 diapositivas tipo documento a **25 diapositivas asertivo-evidenciales**: un título que afirma la idea, una evidencia visual y la explicación en las notas. Los números de diapositiva de las rondas anteriores corresponden a la versión de 17; los de esta sección, a la de 25.

**Medición después del rediseño:** entre 17 y 64 palabras por diapositiva, con título y etiquetas incluidos (antes, entre 80 y 193). El anexo de herramientas tiene 103, porque es de consulta y no se presenta. El texto de cuerpo va de 20 a 26 pt (antes, de 11,5 a 14,5). Lo único por debajo de 18 pt son las etiquetas de sección (14 pt), los pies de gráfico y el anexo.

## 11. Estado de todos los hallazgos

| Hallazgo | Estado | Cómo quedó |
| :-- | :-: | :-- |
| C6, C7, C8 (lo que no consta, régimen legal, normas inventadas) | ✅ | Advertencias en el guion (21 a 23), en la guía y en las hojas 2 y 4. |
| C9 (millones de perillas) | ✅ | El guion dice «millones o miles de millones». |
| C10 (fórmulas pese a «sin jerga») | ✅ | Solo queda una fórmula, como pie de gráfico «para curiosos» (7). |
| D2 (cuatro diapositivas de teoría seguidas) | ✅ | Neurona y red fusionadas (8); cada concepto en su propia diapositiva corta. |
| D3 (las respuestas varían por modelo) | ✅ | Guion y guía: no buscar respuestas idénticas, buscar que se respeten las reglas. |
| D6 (sin cuenta o sin Wi-Fi) | ✅ | Plan B en la guía. duck.ai verificado el 24 nov 2026: gratis y sin registro (al primer uso pide aceptar su política de privacidad y términos). Volver a mirarlo cerca de la fecha. |
| D7, D8 (datos sensibles, estación 4 apretada) | ✅ | Diapositiva 19 sobre privacidad; la estación 4 puede hacerse como demo. |
| G1 (sin demo de alucinación) | ✅ | **Gancho en vivo** (2) que se retoma en la diapositiva 10. |
| G2 (sin material para llevar) | ✅ | Hojas de trabajo con un resumen de una página. |
| G3 (sin evaluación) | ✅ | Objetivos explícitos (3), comprobación en el cierre (24) y tres preguntas de retroalimentación en la hoja final. |
| G4 (costos) | ✅ | Anexo (25) y mapa de herramientas. |
| G5 (cómo desactivar el entrenamiento con tus chats) | ✅ | Tabla por herramienta (ChatGPT, Gemini, Copilot, Claude, Meta AI, duck.ai) en la guía, resumen en la última hoja y referencia en las notas de la diapositiva 12. Verificada el 24 nov 2026 en las páginas de ayuda oficiales; los menús pueden cambiar. |
| G6 (instrucciones ocultas en documentos) | ✅ | Notas de la diapositiva 18, variante difícil de la hoja 2 y resumen para llevar. |
| G7 (accesibilidad en sala) | ✅ | Contraste corregido y letra grande. Simulación del 24 nov 2026: con daltonismo rojo-verde (deuteranopía y protanopía) los elementos se siguen distinguiendo por luminosidad, rótulos e iconos; ninguno depende solo del color. A tamaño reducido (como desde el fondo de la sala) se leen títulos y evidencias; las etiquetas de 14–16 pt no, y son secundarias. Conviene igual una prueba con el proyector real. |
| R8 (encuadre de la Ley 1581) | ✅ | Diapositiva 19: política de la empresa y datos que identifican indirectamente. |
| R9 («La arquitectura manda») | ✅ | Tarjeta eliminada; la 8 dice «Ninguna regla escrita a mano». |
| R10 (cuello de botella inferido) | ✅ | Queda como pregunta abierta en la puesta en común de la estación 1. |
| R11 (curva sin rótulo, «en cálculo») | ✅ | «Curva ilustrativa» y «descenso del gradiente» sin «en cálculo». |
| P1 (ejercicios que dependen de que la IA falle) | ✅ | Probado en duck.ai (sección 14). El riesgo se confirmó: con instrucción completa, GPT-6 Luna resuelve casi todo. El material ahora enseña dónde sí falla: instrucciones flojas, modelos pequeños, respuestas incompletas y supuestos silenciosos. |
| P2 (teoría antes de práctica) | ✅ | Gancho práctico en el minuto 3. |
| P3 (diapositivas de teoría desconectadas) | ✅ | Fusión de neurona y red; el sesgo y el ajuste alimentan las 4 preguntas. |
| P4 (búsqueda y archivos) | ✅ | Límite 4 (14). |
| P5 (anexo en medio y sin Meta AI ni Copilot) | ✅ | Anexo al final (25), con Meta AI y Copilot. |
| P6 (estación 2 demasiado fácil) | ✅ | Variante con contrato largo, multa calculada e instrucción oculta. |
| P7 (sin objetivos explícitos) | ✅ | Diapositiva 3. |
| V1, V2 (mucho texto, letra pequeña) | ✅ | Ver medición arriba. |
| V4 (icono de espadas) | ✅ | Balanza. |
| K1 (HTML antiguo) | ✅ | Movido a `archivo/`. |
| K2 («9 min» frente a 1′ + 8′) | ✅ | La guía usa 1 leer, 8 hacer y 3 compartir. |
| K3 (multimodalidad y límites del cálculo) | 🟡 | Se trata en la diapositiva 4 (notas) y en la estación 3; no tiene diapositiva propia. |
| K4 («bienvenidos») | ✅ | «Les doy la bienvenida». |

## 12. Riesgos nuevos que introduce el rediseño

| # | Sev. | Riesgo | Mitigación |
| :-: | :-: | :-- | :-- |
| N1 | 🟠 | Más diapositivas (25) con varias de 2 minutos: riesgo de ir rápido y perder a la sala en los cuatro límites (11 a 14). | El guion indica recortar ahí si vas atrasado; cada una tiene una sola idea. |
| N2 | 🟠 | El gancho depende de que haya conexión en el minuto 3 y de que la IA invente. Las IA actuales suelen responder «no tengo tu contrato». | El guion trae la respuesta para ese caso: pedirles que insistan y retomarlo en la diapositiva 10. |
| N3 | 🟠 | Las estaciones ahora dependen de las hojas de trabajo: sin impresión o enlace, nadie tiene el caso. | La guía lo pone en la lista de antes del taller; el `.md` sirve como enlace de respaldo. |
| N4 | ⚪ | El render se revisó en LibreOffice, que sustituye Calibri y Cambria por fuentes métricamente compatibles. | Revisar una vez en PowerPoint o Google Slides. |
| N5 | ⚪ | Se perdieron dos visuales de la versión anterior: la barra de riesgo del 87 % y el ejemplo antifraude en pantalla. Ahora el ejemplo es oral. | Aceptable: la diapositiva 15 es interactiva y el grupo construye las respuestas. |
| N6 | ⚪ | La partición «ban» + «co» de la diapositiva 9 es ilustrativa; cada modelo trocea distinto. | Solo dice «Porcentajes ilustrativos»; el guion lo presenta como ejemplo («puede ser»). |

## 13. Verificación de datos (24 nov 2026)

| Afirmación del material | Resultado | Fuente |
| :-- | :-: | :-- |
| La cláusula de prueba (preaviso de 90 días, 3 cánones si se sale antes) es coherente con la ley de arriendos | ✅ | Ley 820 de 2003, art. 24, num. 4 (preaviso de 3 meses e indemnización de 3 meses durante el contrato) y num. 5 (sin indemnización al vencimiento con preaviso). |
| Retefuente del 4 % por servicios (declarantes) y ReteIVA del 15 % | ✅ | Tablas de retención 2026 de fuentes contables; no se consultó directamente la DIAN. |
| ReteICA de 9,66 por mil | 🟡 | Tarifa de «demás servicios» en Bogotá según fuentes secundarias; depende del municipio y la actividad. El material lo presenta como caso ficticio. |
| Ley 1581: salud es dato sensible; la transferencia internacional tiene restricciones | ✅ | Ley 1581 de 2012, arts. 5 y 26. |
| duck.ai funciona sin registro | ✅ | Página de duck.ai consultada el 24 nov 2026. |
| Herramientas del anexo vigentes | 🟡 | Luma Genie se retiró el 1 de enero de 2026 y Udio tiene un futuro incierto: se quitaron de la diapositiva 25 y del mapa de herramientas. El resto no se verificó una por una. |

Con esto, la guía cita el artículo 24 de la Ley 820 para responder si alguien pregunta en sala.

## 14. Prueba con IA real (24 nov 2026)

Se enviaron a duck.ai los cuatro casos, sus variantes difíciles, el gancho, una pregunta con premisa falsa y una instrucción floja. El detalle está en la guía del instructor («Resultado de las pruebas»).

**Hallazgo principal:** la premisa de los ejercicios («la IA va a fallar y tú lo detectas») no se cumple con un modelo fuerte y la instrucción de cuatro partes. GPT-6 Luna acertó 7 de 8 casos. Los fallos reales fueron otros:

| # | Fallo observado | Cambio en el material |
| :-: | :-- | :-- |
| T1 | **Respuesta incompleta:** en la estación 4 anunció tres objeciones y no las escribió. | Nueva primera pregunta de la revisión en 30 segundos (diap. 18): «¿Respondió todo lo que pediste?». También en la hoja 4 y en el resumen. |
| T2 | **Instrucción floja + modelo pequeño:** Mistral Small 4 abrió con el neto impreso (equivocado) y lo corrigió más abajo. | Es el ejemplo de contraste de la diapositiva 17. |
| T3 | **Instrucción oculta ignorada sin avisar.** | La hoja 2 pide preguntar explícitamente por instrucciones dirigidas a una IA. |
| T4 | **Supuesto silencioso:** tomó un 👍 como aceptación de una tarea. | Tema de discusión en la estación 1. |
| T5 | **«Depende del país»:** sin contexto, no aterrizó la respuesta legal. | La instrucción de la estación 4 empieza por «Estoy en Colombia». |
| T6 | **El gancho no produce alucinación** con un modelo fuerte. | Se reencuadra como «¿tu IA inventó o te pidió el dato?». |

Riesgo que queda: los modelos cambian. La guía pide repetir las pruebas cerca de la fecha del taller.

## 15. Crítica de diseño y correcciones (24 nov 2026)

| Hallazgo | Estado | Cambio |
| :-- | :-: | :-- |
| Sin títulos reales: lectores de pantalla, panel de navegación y verificador de accesibilidad veían 25 diapositivas sin título | ✅ | Cada diapositiva usa el diseño «Solo título»; el título va en su marcador y es lo primero en el orden de lectura. |
| Estación 4 (diap. 23) se leía en zigzag | ✅ | Dos columnas unidas por una flecha: «Tu instrucción» y «Lo que debe salir», con la regla al pie. |
| Nueve títulos dejaban una palabra sola en la segunda línea | ✅ | Saltos de línea manuales en puntos equilibrados (12 títulos). |
| Color de la etiqueta superior sin regla; pies a tres alturas; contenido cargado arriba | ✅ | Naranja solo para riesgos (6, 10, 13, 19); pie siempre a 6,05″; contenido bajado en las diapositivas 2, 14, 19 y en las estaciones. |
| Flechas grises casi invisibles (1,28:1) | ✅ | Flechas en gris medio (#6E6A63, 5,2:1). |
| 170 formas sin descripción ni marca de decorativas | ✅ | 223 formas marcadas como decorativas; los 5 diagramas clave (6, 7, 8 y 11) tienen descripción. |
| Círculo decorativo cruzaba el título del cierre (24) | ✅ | Movido fuera del texto. |

## 16. Validación de los ejemplos (24 nov 2026)

Criterios: objetivo de aprendizaje concreto, realismo para el público, que no sea obvio (la IA debe aportar algo que una persona no resuelve en 10 segundos) y que produzca la lección en una prueba real.

| Ejemplo | Problema | Cambio | Prueba en duck.ai |
| :-- | :-- | :-- | :-: |
| Gancho «¿Cuándo vence mi contrato?» | Obvio; las IA actuales se niegan y no hay lección | «¿Cuánto vale la UVT en 2026?» (control: $52.374, Res. DIAN 000238 de 2025) | ✅ Cifra correcta con fuente no oficial; un modelo prudente afirmó que la fija «un decreto del Ministerio de Hacienda» (falso) |
| Estación 1, acta de 3 frases | 50 palabras se leen en 10 segundos | Chat de 28 mensajes con ruido, dos Carlos, reasignaciones y una cláusula de permanencia | ✅ Tabla muy buena que **omitió el compromiso de firmar antes del viernes** |
| Estación 2, cláusula de 2 frases y la tubería | Se responde leyendo dos renglones; trampa artificial | Contrato de 10 cláusulas con preguntas reales (cómo irme, cuánto cuesta, depósito, calentador) | ✅ Fiel al texto, **sin advertir que el depósito viola la Ley 820, art. 16**; preguntada aparte, sí lo dijo |
| Estación 3, 3 cifras | Suma de cabeza | Factura ficticia en imagen, 6 líneas, una mal multiplicada que hace cuadrar todo | ✅ Con pregunta floja, un modelo dijo «correctamente calculado ✅» |
| Instrucción oculta en texto pegado | Artificial: el párrafo se anuncia como oculto | Pasa a demo opcional del instructor con un PDF real | — |

Cada hoja de trabajo dice ahora qué se aprende («Aprendes a…»). Pendiente: probar la lectura de la foto de la factura con las herramientas de la sala; la herramienta de prueba no podía subir imágenes.

**Actualización:** la apertura con la UVT y el reto de votación se retiraron por pedido del autor (resultaban raros y con tono de show). La diapositiva 2 muestra ahora, sin dinámica, las respuestas reales de dos modelos a la misma factura: uno encuentra el error y el otro no.

## 17. Ampliación: una red real y cómo funcionan los modelos de lenguaje (25 nov 2026)

La presentación pasa de 25 a **34 diapositivas** (9 nuevas) para explicar *cómo aprende y representa información* una red y *por qué y cómo funcionan* los modelos de lenguaje.

| Tema | Diapositivas | Verificación |
| :-- | :-: | :-- |
| Una neurona aprende «interruptor → luz» | 9 | Números reales de un entrenamiento en Python puro (`ejemplos/red_neuronal_luz.py`). |
| El pulsador (XOR) no cabe en una neurona | 10 | Entrenada 20.000 rondas queda en 50 % en los cuatro casos. |
| Dos neuronas en el medio lo resuelven | 11 | Pesos reales; redondeados a enteros siguen acertando los cuatro casos. |
| Escala (de 9 números a miles de millones) | 12 | Cifras con rangos («miles de millones», «cientos de miles de millones»). |
| Mapa de significados, atención, una pieza a la vez, entrenamiento, por qué predecir basta | 14–18 | Explicativas: las probabilidades y posiciones del mapa son **ilustrativas**, y la diapositiva lo dice. |

**Riesgos y compensaciones**
| # | Riesgo | Mitigación |
| :-- | :-- | :-- |
| N1 | Más teoría en un público no técnico; la parte 1 pasa a 66 min. | Cada diapositiva afirma una sola idea con un dibujo; las 12 (escala) y 16 (temperatura) se pueden saltar sin romper el hilo (4 min). |
| N2 | Las estaciones bajan de 12 a 10 min (1 leer, 7 hacer, 2 compartir). | Es el costo de mantener las 2 horas; la estación 4 puede ser demo. |
| N3 | Con otras semillas la red del pulsador intercambia los papeles de las neuronas o no converge. | El ejemplo usa la semilla 6, reproducible; la guía lo avisa por si alguien lo corre y ve otros números. |
| N4 | «Aprende patrones» puede sonar a que «entiende». | Cada analogía nueva dice dónde falla; la diapositiva 18 separa lo que leyó de lo que inventa. |
| N5 | El deck no se ha abierto en PowerPoint ni en Google Slides (solo LibreOffice). | Revisarlo una vez antes del taller. La copia de Drive está desactualizada: se usa solo el archivo del repositorio. |

## 18. Revisión adversaria: diapositivas de roles y tareas (1 dic 2026)

| # | Hallazgo | Qué se hizo |
| :-- | :-- | :-- |
| R1 | El método (4 pasos) estaba solo en las notas: el público no podía replicar el ejercicio. | La franja inferior de la segunda diapositiva lo muestra: lista tareas, marca las repetitivas, una herramienta por tarea, prueba una sola. |
| R2 | 2 minutos por diapositiva no alcanzan para el ejercicio que proponían las notas. | Las notas piden elegir un cargo en silencio y trabajarlo en «Tu caso» o en casa; la franja de «Tu caso» ofrece mapear un cargo. |
| R3 | «Agente» se usaba sin definirse. | Definido en las notas y en la hoja (con «asistente» y «escalar a una persona»). |
| R4 | Faltaba el riesgo legal de datos personales (Colombia). | Notas y hoja citan la Ley 1581 de 2012 y la Circular Externa 002 de 2024 de la SIC, marcadas como fuentes secundarias y sin ser asesoría legal. |
| R5 | Sin ejemplos reales de herramientas, la tabla es abstracta. | La hoja y las notas citan cuatro productos de voz de una guía de proveedor (con la advertencia de que no es neutral). Las diapositivas siguen con categorías. |
| R6 | «A futuro cercano» se podía leer como promesa. | Las notas lo marcan como expectativa. |
| R7 | Las tablas se podían leer como «se reemplazan cargos». | La columna «Sigue en la persona», las notas y la hoja dicen que hoy se automatizan tareas, no cargos completos. |

**Pendiente:** verificar productos, precios y la redacción de la Circular antes del taller; revisar las diapositivas en PowerPoint.


## 19. Ampliación: «¿Qué es ser inteligente?» (1 dic 2026)

Se agrega la diapositiva 5 en las dos versiones (la completa pasa a 39 y la simple a 26), después de «Seis tareas que ya funcionan».

| # | Riesgo | Mitigación |
| :-- | :-- | :-- |
| I1 | Que derive en debate filosófico. | Tres capacidades en pantalla y 3 minutos; las notas dicen que no se entra en coeficiente intelectual ni en filosofía. |
| I2 | Que «inteligente» sugiera que la IA piensa o siente. | El pie de la diapositiva separa inteligencia de sentir y de ser consciente; las notas piden hablar de tareas y desempeño. |
| I3 | Citas de memoria (declaración de 1994, Legg y Hutter 2007, «frontera irregular» de 2023). | Marcadas en las notas para confirmar antes del taller. |
| I4 | Tiempo: se recortó 1 minuto en tres diapositivas de la versión completa (13, 15, 17) y en tres de la simple (5, 6, 11). | Las duraciones quedan en 120 min. |
| I5 | Cambia la numeración de todas las diapositivas posteriores. | Se actualizaron guiones, notas, guía, analogías y README. Este documento conserva la numeración anterior en las secciones 1 a 18. |


## 20. Revisión adversaria: ¿demasiadas cosas mezcladas? (2 dic 2026)

Datos: la versión 2 tiene 28 diapositivas y 8 temas (por qué revisar, tareas, inteligencia, funcionamiento y límites, cómo pedir, revisar y privacidad, práctica, roles y futuro). La versión 1 tiene 41 diapositivas y llega a la primera estación después de ~67 minutos de exposición (53 + pausa 5 + 9). Se comprobó con un script: ninguna diapositiva supera 120 palabras por minuto en «Qué decir» (el máximo es 118), así que el problema no es la velocidad de habla sino la cantidad de ideas distintas. Las referencias «diapositiva N» de los guiones apuntan a la diapositiva correcta tras la renumeración.

| # | Hallazgo | Gravedad | Propuesta |
| :-- | :-- | :-: | :-- |
| M1 | «Cuatro» en todo: 4 partes de la instrucción, 4 versiones, 4 técnicas, 4 límites, 4 preguntas (v1), 4 pasos del método de roles, 4 estaciones. El público no distingue cuál es cuál. | Alta | Una sola lista de «cuatro» por tema; renombrar o reducir las demás (por ejemplo, «dos técnicas» y «el método»). |
| M2 | Tres esquemas para pedir bien se solapan (4 partes, iterar, 4 técnicas). | Alta | Una sola línea: instrucción de 4 partes → iterar por versiones. Las técnicas pasan a una hoja o anexo. |
| M3 | El contenido nuevo no se practica: las hojas de las estaciones no piden iterar, dar ejemplos ni mapear roles. Lo que no se practica se olvida. | Alta | Hacer que «Tu caso» sea el ejercicio de iterar (versión 1, ver el fallo, versión 2) y mover ahí el mapeo de tareas. |
| M4 | El ejemplo de la silla de oficina no se parece a los casos del taller (acta, contrato, factura, reclamo). | Media | Reescribir las cuatro versiones con un caso de las estaciones (por ejemplo, el resumen de un acta). |
| M5 | Después de las estaciones, con la energía baja, hay ~14 minutos y 7 diapositivas de temas distintos (tu caso, dos de roles, dos del futuro, cierre). | Alta | Fusionar roles y futuro en una sola conversación de ~4 minutos o dejar el futuro como lectura. |
| M6 | En la versión 2, la diapositiva de inteligencia (3 min) no cambia ninguna acción del público. | Media | Dejarla solo en la versión 1; en la 2, una frase en la diapositiva de funcionamiento. |
| M7 | Dos decks que reciben cada cambio dos veces: ya hubo tres renumeraciones masivas con reemplazos automáticos. | Media | Declarar la v2 como base y la v1 como v2 + un módulo «por dentro» (diapositivas de neuronas y atención). |
| M8 | Citas de memoria acumuladas (Brown 2020, Wei 2022, Sahoo 2024, Liu 2023, declaración de 1994, Legg y Hutter 2007, Dell'Acqua 2023) ante un público de ingenieros y economistas. | Media | Verificarlas todas o quitarlas de las diapositivas y dejarlas solo en las notas. |
| M9 | Quedó una frase con lenguaje humanizante en `guion_presentador_v2.md` (diapositiva 12: «la que más evita invenciones… decir que no sabe»). | Baja | Cambiarla por «pedir que indique cuándo no tiene el dato». |

**Recomendación de recorte para la versión 2 (sin perder tiempo):** quitar la inteligencia (-3 min), fusionar las diapositivas 13 y 14 en una sola de iteración (-2 min), llevar las técnicas a una hoja, y pasar esos 5 minutos a «Tu caso» (de 4 a 9 min) como ejercicio de iterar. Resultado: 26 diapositivas, un solo esquema para pedir y práctica real del contenido nuevo.

**Aplicado a la versión 2 (2 dic 2026):** se quitó la diapositiva de inteligencia (queda una frase en las notas de la diapositiva 5); las dos de prompting se fusionaron en la diapositiva 12, con el caso del acta (M2, M4); las técnicas pasaron a `hoja_tecnicas_prompting.md`; «Tu caso» pasó a 9 minutos como ejercicio de iterar (M3, solo para iterar: el mapeo de roles queda como alternativa); se corrigió la frase de M9. La versión 2 queda en 26 diapositivas: Parte 1 = 36, pausa = 5, Parte 2 = 79. Siguen abiertos M1, M5, M7, M8 y la versión completa.
