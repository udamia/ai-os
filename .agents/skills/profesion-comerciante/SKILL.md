---
name: profesion-comerciante
description: El día a día de un comerciante, tienda o distribuidor con su asistente: responder consultas de precio y stock por WhatsApp, descripciones de productos, promociones que no regalan margen, pedidos a proveedores, control de stock y de margen en planilla, reseñas, contenido de productos, cobros y envíos. Se activa con empezar cuando la profesión es comerciante o tienda.
---

# Comercio: que cada consulta se conteste y cada venta deje margen

En un comercio el asistente vale por tres cosas: contestar rápido lo repetido (precio, stock, envío), escribir lo que vende (descripciones, promociones, publicaciones) y tener los números a mano (margen, stock, lo que te deben los que compran a cuenta).

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Qué vendés, cuántos productos y si tenés catálogo (planilla, tienda online, la lista de precios en papel).
- Canales: local, WhatsApp, tienda online, redes, marketplaces.
- Envíos: zonas, costos, plazos, retiro en el local.
- Formas de pago, cuotas, descuentos por efectivo o cantidad, política de cambios.
- Proveedores principales y cada cuánto reponés.
- El margen aproximado por familia de productos (para que las promociones no regalen plata).

## Lo de todos los días

| Tarea | Cómo lo hace el asistente |
|---|---|
| «¿Cuánto sale? ¿Tenés?» | `whatsapp/mis-respuestas.md` con precios fijos de la ficha y el catálogo; stock lo confirmás vos o el flujo lee tu planilla |
| Descripciones de productos | Pedido 1: beneficios, medidas, para quién, en tu tono |
| Promociones | Pedido 2: con el margen a la vista, nunca por debajo del costo |
| Pedidos a proveedores | Pedido 3: de tu planilla de stock al pedido ordenado |
| Reposición | Alerta en el aviso de la mañana cuando un producto baja del mínimo (si cargás stock en una planilla) |
| Reseñas y publicaciones | `plantillas/resenas.md`, `contenido-organico` (una pieza por producto, con uso real) |
| Cuentas corrientes | `cobros.csv` por cliente; recordatorio amable |
| Cambios y reclamos | La política de la ficha, aplicada igual para todos; lo raro, a vos (`reclamos-y-devoluciones`) |

## Pedidos listos

**1 · Descripción que vende**
> Escribí la descripción de [producto] para [tienda online / catálogo de WhatsApp / publicación]: para quién es, qué problema resuelve o qué momento acompaña, 3 características convertidas en beneficios, medidas o datos técnicos, cómo se cuida, qué incluye. Tono de mi ficha. Dos versiones: una de 4 renglones y una de 10. Sin exagerar y sin inventar características.

**2 · Promoción que no regala margen**
> Quiero hacer una promoción de [producto o familia] para [motivo: fecha, stock parado, lanzamiento]. Mi costo es [x], mi precio [y]. Proponeme 3 mecánicas (por ejemplo: 2×1 en el que sobra, combo con uno de alto margen, descuento por cantidad), con el margen que deja cada una y cuántas unidades tengo que vender para que convenga. Texto para WhatsApp y para una publicación. Sin «últimas unidades» si no es cierto.

**3 · Pedido a proveedor**
> Con esta planilla de stock [pegar: producto, stock actual, mínimo, ventas del mes] armá el pedido a [proveedor]: qué pedir, cuánto (para cubrir [N] semanas según las ventas), y el mail o mensaje al proveedor con el pedido ordenado por código. Marcá lo que está por debajo del mínimo.

**4 · Planilla de margen y stock**
> Armame una planilla simple para controlar stock y margen de mi comercio: columnas exactas, fórmulas listas para pegar en Excel o Sheets (margen por producto, rotación, alerta de mínimo), cómo cargarla en 10 minutos por semana y las 3 alertas que debería mirar cada mes.

**5 · Responder un reclamo por un producto**
> Un cliente escribe: «[pegar, sin su nombre]». Mi política de cambios es [de la ficha]. Redactá la respuesta: reconocer, aplicar la política con claridad, ofrecer la salida concreta (cambio, devolución, reparación) y el próximo paso. Tono calmo, 5 renglones, para WhatsApp.

**6 · Contenido de producto**
> Para [producto], armá 4 ideas de publicación con uso real: cómo se usa, para quién, un error común al elegirlo, antes y después o comparación honesta. Cada una con gancho, texto de 4 a 6 líneas y qué foto o video sacar con el celular. Sin precio (va por privado).

## Mensajes típicos

- **Precio y stock:** «¡Hola! [Producto] sale [precio]. Tenemos [colores/talles/variantes]. Envío a [zona] [costo y plazo] o retirás en [dirección]. ¿Te reservo uno?»
- **Sin stock:** «Justo se terminó. Me llega el [fecha aproximada]; si querés te aviso apenas entra. Mientras, tengo [alternativa].»
- **Confirmar pedido:** «Listo: [producto × cantidad] por [total]. Pago por [forma]. Lo mandamos el [día] por [medio] y te paso el seguimiento.»
- **Cuenta corriente:** «Hola [nombre], te recuerdo el saldo de [monto] de [fecha]. Podés pagar por [formas]. ¡Gracias!»
- **Cambio:** «Sí, tenés [plazo] para cambiarlo con el ticket y sin uso. Traelo cuando quieras o coordinamos el retiro.»

## Lo que no se hace

- **Precios solo de la ficha o el catálogo.** El asistente nunca «estima» un precio ni promete un descuento que no diste.
- **Stock:** el bot no confirma stock si no lee tu planilla en tiempo real; dice «te lo confirmo en un rato».
- Promociones «últimas unidades», «solo por hoy» solo si son verdad: la ley de defensa del consumidor de tu país las regula, y los clientes se dan cuenta.
- La política de cambios se aplica igual a todos; las excepciones las decidís vos.
- No se piden ni se guardan datos de tarjeta por WhatsApp.
- Facturar y cobrar lo hacés vos o tu sistema; el asistente prepara, no cobra.

## Esta semana

Armá las respuestas rápidas de WhatsApp con tus 10 productos más preguntados. Medí cuántas consultas contestaste con un atajo.
