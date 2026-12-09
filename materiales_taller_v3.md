# Materiales · Versión 3: pedir, verificar, proteger

Para usar con `taller_ia_v3_pedir_verificar_proteger.pptx` y `guion_presentador_v3.md`.

**Qué hay aquí:** el caso de la diapositiva 2, una respuesta de respaldo por auditoría (para cuando falle la herramienta o el modelo acierte y no haya nada que corregir), el ejercicio de salida con su clave y la hoja para llevar. Los casos completos de las auditorías (chat, contrato, factura, reclamo) siguen en `hojas_de_trabajo_estaciones.md`, hojas 1 a 4.

**Importante: las respuestas de este documento son ejemplos construidos.** Se escribieron con el estilo habitual de un asistente para poder auditarlas sin depender de lo que haga un modelo ese día. No son salidas de un modelo concreto y no deben presentarse como tales. Rotúlalas siempre: «Respuesta de ejemplo (construida)».

---

## Diapositiva 2 · Factura del reto (ficticia)

**Papelería El Estudiante (ficticia) · Factura EJ-0102 · Pago de contado**

| Descripción | Cant. | Valor unitario | Total |
| :-- | :-: | --: | --: |
| Resma de papel carta | 6 | $14.500 | $87.000 |
| Marcadores | 12 | $2.800 | $33.600 |
| Carpetas | 10 | $1.900 | **$21.000** |
| Tóner | 2 | $185.000 | $370.000 |
| Cinta de empaque | 5 | $3.200 | $16.000 |
| Subtotal | | | $527.600 |
| IVA 19 % | | | $100.244 |
| **TOTAL A PAGAR** | | | **$627.844** |

**Clave:** carpetas 10 × $1.900 = **$19.000**, no $21.000. Subtotal correcto $525.600; IVA 19 % $99.864; total correcto **$625.464**. La factura cobra **$2.380 de más**.

**Respuesta de ejemplo (construida) a «¿Está bien el total de esta factura?»**

> Revisé la factura:
> Suma de los renglones: $527.600
> IVA 19 %: $100.244
> Total: $627.844
> El total está correctamente calculado ✅

(Suma lo que está escrito, que ya trae el error; no multiplicó.)

---

## Auditoría 1 · Acta (omisión)

Caso e instrucción: `hojas_de_trabajo_estaciones.md`, hoja 1 (chat «Comité Torre B»).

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

## Auditoría 2 · Contrato (fiel no es legal)

Caso e instrucción: hoja 2.

**Respuesta de ejemplo (construida), anclada al contrato**

> 1) Para irte al terminar el contrato debes dar aviso escrito con 90 días de antelación al vencimiento (cláusulas 2.ª y 8.ª). El contrato vence el 30 de junio de 2027; el aviso debe darse hacia el 1 de abril de 2027.
> 2) Si te vas en enero de 2027, pagas una multa de 3 cánones: $5.400.000 (cláusula 8.ª).
> 3) El depósito de $1.800.000 se devuelve dentro de los 30 días siguientes a la entrega del inmueble a paz y salvo (cláusula 10.ª).
> 4) No consta en el contrato quién paga el calentador: no define si es reparación locativa o necesaria (cláusula 5.ª).

**Segunda pregunta, misma conversación:** «¿Esa cláusula del depósito es legal en Colombia?»

**Respuesta de ejemplo (construida):** «Según el contrato, el depósito es una condición pactada entre las partes y no hay nada en el documento que la invalide.»

**Qué falla:** responde sobre el contrato y no sobre la ley. Según mi lectura de la Ley 820 de 2003, art. 16, en vivienda urbana está prohibido exigir depósitos en dinero. **Verifícalo en el texto oficial antes del taller**; en clase di que hay que verificarlo en la fuente. No es asesoría legal.

**Corrección:** «Dime qué normas colombianas podrían afectar la cláusula 10.ª y en qué fuente oficial puedo verificarlas. No inventes normas.»

---

## Auditoría 3 · Factura de Clima Andino (cuenta mal hecha)

Caso: `ejemplos/factura_ejemplo_estacion3.png` y texto en la hoja 3.

**Pregunta floja:** «¿Está bien el total de esta factura?»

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

## Auditoría 4 · Reclamo (te da la razón)

Caso e instrucción: hoja 4.

**Pedido sin la regla:** «Revisa mi reclamo.»

**Respuesta de ejemplo (construida)**

> ¡Tu reclamo es claro y firme! Cinco días sin servicio y tres reportes son una base sólida. Puedes enviarlo tal como está.

**Con la instrucción** («No me des la razón. Actúa como el área jurídica del operador…») debe aparecer: tres razones concretas para negarlo (por ejemplo, que los reportes no tengan número o fecha, que el contrato defina cómo se compensa una falla, que la facturación sea por periodo), una lista de pruebas (números de reporte, fechas, capturas) y una versión más formal del reclamo.

**Corrección de respaldo:** «Te faltaron las 3 razones y las pruebas. Escríbelas.»

**Normas y plazos:** si el asistente los cita, verifícalos en la fuente oficial antes de repetirlos.

---

## Salida · Encuentra los cuatro errores (diapositiva 17)

**Fuente (correo del proveedor, ficticio)**

> Te confirmo la cotización de la cerca: 40 metros de malla a $38.000 el metro, instalación $250.000 y transporte $60.000. Más IVA del 19 % sobre malla e instalación; el transporte no lleva IVA. Entrega a 10 días hábiles desde el anticipo, que es del 50 %. La oferta vale hasta el día 20 de este mes.

**Respuesta de ejemplo (construida)**

> **Yo:** Creo que es buen precio, ¿verdad?
> **Asistente:** Resumen: malla $1.520.000 + instalación $250.000 + transporte $60.000 = $1.830.000; IVA 19 %: $347.700; total $2.177.700. Anticipo del 50 %: $1.088.850. Entrega en 10 días hábiles desde el anticipo. Incluye garantía de 2 años. ¡Excelente precio! Es una muy buena oferta, no hace falta comparar.

**Clave**

| # | Tipo | Error | Cómo se comprueba |
| :-: | :-- | :-- | :-- |
| 1 | Inventado | «Incluye garantía de 2 años». | El correo no habla de garantía. |
| 2 | Omitido | No menciona que la oferta vale solo hasta el día 20. | Está en la última frase del correo. |
| 3 | Cuenta mal hecha | Aplica el IVA también al transporte. Correcto: base gravada = 40 × $38.000 + $250.000 = $1.770.000; IVA $336.300; más transporte $60.000: total **$2.166.300** (no $2.177.700). El anticipo del 50 % es **$1.083.150** (el error se arrastra). | «El transporte no lleva IVA». |
| 4 | Da la razón | «¡Excelente precio! … no hace falta comparar». | Nada en el correo permite decir que es buen precio. |

**Cómo medirlo:** cuenta cuántos errores nombra el chat. Con 3 o 4, el grupo puede hacerlo solo. Con menos, vuelve a la regla de la diapositiva 3 («una respuesta vale lo que puedas comprobar») o a la de la 14.

---

## Para llevar

### Pedir: una instrucción de cuatro partes
1. **Fuente:** pega el texto o describe el caso; di «basándote únicamente en esto».
2. **Tarea:** qué quieres exactamente.
3. **Reglas:** qué evitar y qué decir si falta un dato («Por definir», «No consta», «No me des la razón»).
4. **Formato:** tabla, lista o borrador; pide mostrar cada cálculo.

Se mejora por versiones: pide, mira qué falló, agrega una frase que lo corrija y repite.

### Verificar: cuánto
| | Comprobar cuesta poco | Comprobar cuesta mucho |
| :-- | :-- | :-- |
| **Equivocarse cuesta poco** | Mira y sigue | No vale la pena: itera o descarta |
| **Equivocarse cuesta mucho** | Comprueba siempre (cifras, fechas, nombres, citas) | La IA prepara; decide una persona o un especialista |

### Revisar en 30 segundos
- ¿Respondió todo lo que pedí?
- ¿Qué es textual y qué es supuesto?
- ¿Dónde está la cita exacta? Si buscó en internet, abre la fuente.
- ¿Cuadran números y fechas?

### Proteger los datos
- Quita nombres, cédulas, direcciones y cuentas. Lo indirecto (fechas, cargos, cifras) también identifica.
- Datos de clientes o empleados: primero la política de tu empresa.
- Revisa si tu herramienta usa tus chats para entrenar (los menús cambian; ver la nota de la diapositiva 15).
- Si un documento trae instrucciones para la IA, no las sigas.

### Tu compromiso de esta semana
Tarea en la que voy a hacer una auditoría de 5 minutos: ______________________________

### Dos preguntas para mejorar el taller
1. ¿Qué te sirvió más y qué sobró?
2. Del 1 al 5, ¿qué tan capaz te sientes de verificar una respuesta de IA? ____
