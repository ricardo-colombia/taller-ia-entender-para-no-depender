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
| D8 | El tiempo de las estaciones (12 min) es ajustado; la primera suele pasarse. | Se pierde el cierre. | 🟡 El guion permite que la estación 4 sea una demo en pantalla. |

## 3. Gaps (lo que falta)

| # | Gap | Propuesta | Estado |
| :-: | :-- | :-- | :-: |
| G1 | No hay demo en vivo de alucinación, solo porcentajes ilustrativos. | Hacer una demo de 1 minuto en la diap. 8 o 9 (pregunta sobre un dato inexistente). | 🟡 Sugerida en el guion. |
| G2 | No hay material para llevar (resumen de una hoja con el método de 4 partes y las 4 preguntas). | Crear un handout A5. | 🔴 |
| G3 | No hay instrumento de evaluación (¿aprendieron?, ¿qué faltó?). | Una pregunta de salida y un formulario de 3 ítems. | 🟡 La pregunta de salida está en el guion; falta el formulario. |
| G4 | No se aborda el costo ni los planes gratuitos frente a pagos. | Una frase en la diap. 12. | 🔴 |
| G5 | No se muestra cómo desactivar el uso de chats para entrenamiento (cambia por herramienta). | Capturas por herramienta, verificadas el día del taller. | 🔴 |
| G6 | No se cubren riesgos de documentos con instrucciones ocultas (inyección de instrucciones) al auditar archivos de terceros. | Una advertencia breve en la diap. 11. | 🔴 |
| G7 | No se revisó accesibilidad (contraste, tamaño de letra, daltonismo) ni hay versión impresa. | Revisar en sala con proyector real. | 🔴 |
| G8 | No se ha visto la presentación renderizada. | Abrir el .pptx y revisar diapositivas 5, 8, 9, 10 y 13. | 🔴 |

## 4. Cambios aplicados a la presentación

- Diap. 8: rótulo «(EJEMPLO)» en los porcentajes y texto de autoatención más preciso.
- Diap. 9: «puede perder detalles».
- Diap. 10: antifraude «te pide confirmar con una persona».
- Diap. 13: columna de riesgo con cita textual.
- Notas del presentador de las 17 diapositivas reemplazadas por el guion completo (qué decir, qué hacer, ojo, puente).

No se agregaron ni quitaron diapositivas. Las ediciones de texto no son más largas que lo que cabe en cada recuadro según una estimación por tamaño de fuente, pero **no se pudo renderizar la presentación** en este entorno; conviene abrirla y revisarla.
