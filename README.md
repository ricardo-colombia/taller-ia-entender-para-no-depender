# IA: entender para no depender

**Verla en línea:** https://ricardo-colombia.github.io/taller-ia-entender-para-no-depender/ · [Descargar PDF](docs/ia_entender_para_no_depender.pdf) · Licencia [CC BY 4.0](LICENSE.md)

Guía práctica, para leer sola o presentar en 90 minutos, dirigida a personas con experiencia laboral. Cubre qué es la IA, cómo funciona una red neuronal (la fórmula, la no linealidad y la retropropagación) y por qué puede aprender casi cualquier cosa sin conciencia. La tesis: hoy hay herramientas gratuitas que resuelven muchísimos problemas, y la IA permite que personas que no programan le den instrucciones a una máquina en su propio idioma. Para muchas tareas no hace falta contratar consultores. Como ayuda para entender qué se paga, propone una forma simplificada de ver lo que usamos: **modelo, agente y producto** (una simplificación del autor, no una clasificación técnica oficial).

## Qué hay aquí

| Archivo | Para qué sirve |
| :-- | :-- |
| `taller_ia_entender_para_no_depender.pptx` | La presentación (43 diapositivas). Se entiende leyéndola: cada diapositiva dice su conclusión en el título. Las **notas del presentador** traen qué decir, qué preguntar y cómo pasar a la siguiente. La diapositiva 3 resume todo en una página y la 40 tiene las fuentes. |
| `materiales_demostraciones.md` | Los casos de las cuatro demostraciones, una respuesta de respaldo para cada una y la hoja para llevar. |
| `docs/` | La página web publicada con GitHub Pages: las diapositivas en imágenes y el PDF. |
| `ejemplos/factura_ejemplo_estacion3.png` | Factura ficticia de la demostración 2. |
| `ejemplos/red_neuronal_luz.py` | Reproduce las dos neuronas de brillo y voltaje (diapositivas 10 y 13) y muestra por qué hacen falta capas y un filtro no lineal (diapositiva 12): `python3 ejemplos/red_neuronal_luz.py` |
| `ejemplos/agente_minimo.py` | Un agente completo en unas 60 líneas: un modelo abierto gratuito en tu computador (con Ollama) y una calculadora como herramienta revisan la factura de la demostración 2. Su ejecución real aparece en la diapositiva 19. |
| `ejemplos/cotizador.html` | Calculadora de cotizaciones construida con IA a partir de la instrucción de la diapositiva 26. Se abre con doble clic, sin internet ni instalación. |

## Estructura

1. **Qué es la IA** (5 min): definición e historia.
2. **Cómo funciona** (30 min): aprender de ejemplos, una neurona, una red en capas, la fórmula con su filtro no lineal y la retropropagación. Por qué el mismo modelo y el mismo entrenamiento aprenden casi cualquier cosa. Modelos de lenguaje y costo. **Las tres capas** (modelo, agente y producto), los modelos abiertos que corren gratis en un computador y qué es un agente.
3. **Qué hace bien y cómo pedirle** (20 min): seis tareas, ejemplos por oficio, demostración del acta, instrucción de cuatro partes, mejora por versiones, herramientas propias, **cómo mejorar un proceso de la empresa sin consultor caro** y casos reales de personas sin el título de experto que lo lograron con IA.
4. **Pausa** (5 min, solo en vivo).
5. **Qué tener en cuenta** (22 min): cuatro ideas y tres demostraciones (factura, contrato, reclamo), sesgos, cuánto revisar, datos, señales de estafa y **cómo prepararse para la transición**: oportunidades, riesgos y cuatro hábitos.
6. **Cierre** (5 min): tres pasos para empezar sin ayuda y las tres ideas.

En vivo, la demostración del reclamo (diapositiva 34) queda para quien lee. Si vas atrasado, salta el ejemplo con números de la retropropagación (diapositiva 13) y la demostración opcional de la diapositiva 18.

## Si la presentas en vivo

El presentador hace las demostraciones en pantalla y el público responde por el chat con una palabra, un número o una letra. Las notas de cada diapositiva dicen qué preguntar.

## Antes de presentar o compartir

- Verifica el precio de los planes pagos (diapositiva 16), los modelos abiertos y programas gratuitos que se nombran (diapositivas 17 y 18) y la ruta de consulta de la Superintendencia Financiera (diapositiva 38).
- Las respuestas de `materiales_demostraciones.md` son **ejemplos construidos**, no salidas de un modelo real. La ejecución del agente en la diapositiva 19 sí es real (9 de diciembre de 2026, modelo gpt-oss:20b en un portátil).
- Verifica en la fuente oficial lo que dicen las notas sobre la Ley 820 de 2003 y la regulación de la CRC. Las rutas de privacidad de cada herramienta cambian: revísalas el día anterior.
- Las barras de la diapositiva 14 son ilustrativas; el gráfico de la diapositiva 13 viene del script de `ejemplos/`.

## Licencia

[CC BY 4.0](LICENSE.md): puedes usarla, adaptarla y compartirla, incluso con fines comerciales, dando crédito al autor.
