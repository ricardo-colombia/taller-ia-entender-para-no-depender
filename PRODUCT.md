# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Personas con experiencia laboral, sin formación técnica, en Colombia (español). Principal: quienes asisten a la sesión de presentación, en vivo o virtual, donde el presentador explica y hace demostraciones en pantalla y el público responde por chat con una palabra, un número o una letra. No es un taller práctico: es explicación y demostración. Secundario: quien llega a la página publicada y lee solo, sin presentador.

## Product Purpose

Una presentación (PPTX de 43 diapositivas, unos 90 minutos) y su versión en línea que explican qué es la IA, cómo funciona una red neuronal (la fórmula, la no linealidad, la retropropagación) y por qué aprende casi cualquier cosa sin conciencia. Tesis: hoy hay herramientas gratuitas que resuelven muchísimos problemas, y la IA permite que quien no programa le dé instrucciones a una máquina en su propio idioma, así que para muchas tareas no hace falta contratar consultores. Éxito: el asistente entiende lo suficiente para dejar de depender, sabe pedir, sabe cuánto revisar y se lleva seis ideas.

## Positioning

Explicación honesta y sin tono de venta de cómo funciona la IA, con cuentas reales (la neurona, el agente de 60 líneas que corre en el computador) en vez de metáforas vacías. Marco propio y declarado como simplificación del autor: modelo, agente y producto, para entender qué se paga. Gratuita, con licencia CC BY 4.0.

## Operating Context

- La presentación se proyecta y se narra; las notas del presentador dicen qué decir, qué preguntar y cómo pasar a la siguiente. Cada diapositiva dice su conclusión en el título para poder leerse sola.
- Estructura: qué es la IA (5 min), cómo funciona (30), qué hace bien y cómo pedirle (20), pausa (5, solo en vivo), qué tener en cuenta (22), cierre (5).
- Cuatro demostraciones en pantalla más tres de verificación (factura, contrato, reclamo); los casos y respuestas de respaldo están en `materiales_demostraciones.md`.
- Archivo fuente: `taller_ia_entender_para_no_depender.pptx`. La página `docs/index.html` (estática, GitHub Pages) muestra las diapositivas como imágenes `docs/diapositivas/d-NN.jpg` con sus notas, más el PDF.

## Capabilities and Constraints

- Sitio estático en HTML/CSS plano, sin framework; el stack ya existe y no se cambia.
- Las diapositivas se exportan a JPG y PDF desde el PPTX; la página debe seguir sincronizada con él.
- Terminología: el repositorio y el README dicen «taller», pero el autor aclara que no lo es; usar «presentación» o «sesión», y «explicación y demostración».
- Hechos por verificar antes de presentar: precios de planes pagos, modelos y programas gratuitos nombrados, ruta de consulta de la Superintendencia Financiera, Ley 820 de 2003 y regulación de la CRC.
- Las respuestas de `materiales_demostraciones.md` son ejemplos construidos, no salidas reales; la ejecución del agente (diapositiva 19) sí es real. Las barras de la diapositiva 14 son ilustrativas.

## Brand Commitments

Título «IA: entender para no depender». Autor: ricardo-colombia. Idioma: español neutro de Colombia, voz directa y sin tono publicitario ni emocional; sin lenguaje que humanice a la IA. Paleta verde/naranja ya presente en la página y las diapositivas (tratada como incumbente, no como decisión vinculante). Licencia CC BY 4.0.

## Evidence on Hand

Presentación completa con notas, PDF, 43 imágenes de diapositivas, página publicada, `ejemplos/` (script de la neurona, agente mínimo, cotizador HTML, factura ficticia) y `materiales_demostraciones.md`. No hay testimonios, métricas de asistentes ni casos de clientes propios; no inventarlos.

## Product Principles

1. Entender antes que depender: cada diapositiva explica el porqué, no solo el qué.
2. Cada diapositiva se lee sola: la conclusión va en el título.
3. Mostrar con cuentas y demostraciones reales, y marcar lo ilustrativo como ilustrativo.
4. Honestidad sobre límites: cuánto revisar según lo que cuesta equivocarse, y qué hacer con los datos.
5. Sin tono de venta; gratuito y reutilizable.

## Accessibility & Inclusion

Público general sin formación técnica: lenguaje llano, sin jerga sin explicar. Proyectada a un grupo, el texto debe leerse a distancia y en pantallas compartidas por videollamada. Contraste suficiente en diapositivas y página.
