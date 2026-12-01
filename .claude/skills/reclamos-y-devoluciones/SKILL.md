---
name: reclamos-y-devoluciones
description: Lista todo lo que puede terminar en plata devuelta (reclamos en la pasarela de pago, correos o mensajes que piden la devolución, clientes que esperaban otra cosa), propone qué hacer con cada uno con su código, y ejecuta solo con orden explícita, de a uno, por el camino correcto. Usala cuando digan «¿hay reclamos?», «R3 devolvé», «quiere la plata», «esperaba otra cosa», «¿cuántas devoluciones hubo este mes?», y cuando la casilla o un DM derivan un reclamo.
---

# Reclamos y devoluciones

**Que ningún reclamo quede abierto sin verse, que cada devolución se haga una sola vez, por el camino correcto, sin quitarle al cliente lo que ya tiene, y que el mensaje que le llega lo deje tranquilo.** Un reclamo es lo caro: cuesta plata, tiempo y reputación.

## Lo que no se negocia

- **Devolver va con orden explícita del dueño, para cada caso, nunca en bloque ni por inferencia.** «Devolvé a los tres» no vale: se confirma uno por uno con su código.
- **Nunca se cancela el pedido** si eso le quita el acceso al producto o al servicio: se devuelve la plata y el cliente conserva lo que tenía. (En casi todas las pasarelas y tiendas, «cancelar» y «reembolsar» son botones distintos.)
- **Un reclamo abierto en la pasarela se resuelve en la pasarela** (Mercado Pago, Stripe, PayPal, la tienda): si hay una mediación o disputa abierta, el reembolso desde otro lado la pasarela lo rechaza o lo cuenta dos veces.
- **Un contracargo del banco no se pelea ni se devuelve de nuevo:** ya es plata devuelta. Se anota y se sigue.
- El asistente lee las pasarelas; **el botón de devolver lo toca el dueño**, salvo que haya un script propio probado y el dueño dé la orden con el código.

## Paso 1 · Listar

1. Fuentes: la bandeja de reclamos o disputas de cada pasarela y tienda que uses (mirarlas desde su panel o con un conector de solo lectura), más lo que llega por correo (`casilla-de-soporte`), DM o comentario (`comentarios-y-dms`) pidiendo la plata o esperando otra cosa.
2. Cada caso con su **R#** (correlativo del mes), pedido o pago, monto y moneda, producto, qué pide el cliente y **desde cuándo espera**. El registro vive en `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Para ver uno: su fila, sin datos de tarjeta.

## Paso 2 · Qué se propone en cada caso

| Caso | Qué se propone | Por dónde |
|---|---|---|
| **Reclamo o mediación abierta en la pasarela** | «R1: devuelvo, ¿dale?», como lo que se va a hacer, no como duda abierta. Pelear una mediación por un monto chico casi siempre sale más caro | Desde la pasarela |
| **Contracargo del banco** | Una línea, ⏸️. No se devuelve, no se pelea, no se le escribe | Nada |
| **Esperaba otra cosa** (un objeto físico, otro servicio) | Devolución + mensaje de disculpa corto, **doble OK:** uno antes de devolver, otro antes de mandar el mensaje | Desde donde cobraste |
| **Pide la plata sin reclamo abierto** («me arrepentí», «no me sirve») | Dentro de tu plazo de garantía: devolución a pedido, con su R#. Fuera del plazo: lo decide el dueño caso por caso; el asistente trae el dato (cuándo compró, si usó el producto) | Desde donde cobraste |
| **Queja sin pedir la plata** | Respuesta humana, el mismo día, con una solución concreta (`casilla-de-soporte`, estructura del borrador). Si no se resuelve en 2 mensajes, se ofrece la devolución | Correo o WhatsApp |
| **Disputa de tarjeta en Stripe o similar** | Se lista. Si tenés evidencia clara (entrega confirmada, uso), se presenta; si no, se acepta. Lo decide el dueño | Desde la pasarela |

- **No se repregunta** qué esperaba recibir. Si está claro, se resuelve; si no, lo mira el dueño.
- Si claramente esperaba otra cosa, la devolución va sin hacerlo esperar.

## Paso 3 · Antes de ejecutar

1. **¿Ya está devuelta?** Mirar la pasarela en vivo y `reclamos.csv`. Una devolución hecha dos veces es plata regalada.
2. **La huella:** al dueño le mostrás pedido, monto, moneda, fecha, producto y si hay reclamo abierto o «SIN RECLAMO». Y la pregunta: «R3: devuelvo el total de [monto], ¿dale?».
3. Con «R3 devolvé», se ejecuta esa y solo esa, por el total (una devolución parcial se pide aparte, con monto explícito) y en la moneda en que pagó.

## Paso 4 · Después de devolver

- Verificar en vivo que figure devuelta y contestar con el resultado.
- **El mensaje al cliente, con su propia orden** (la segunda del doble OK): disculpa primero, la confirmación de la devolución con el plazo en que la ve en su tarjeta (lo dice la pasarela: 5 a 10 días hábiles es lo común), y una puerta abierta. Si el cliente conserva el producto, decírselo como lo normal («la guía queda a tu disposición»). Registro de la ficha, firma del negocio. Borrador siempre.
- Si tu facturación lo pide, la nota de crédito: una fila en `clientes-privado/pendientes.md` para el contador.
- Actualizar `reclamos.csv` y, si existe, la fila del cliente en `seguimiento.csv`.

## Paso 5 · La tasa del mes

«¿Cuántas devoluciones hubo este mes?» → devoluciones del mes sobre ventas del mes, por pasarela, con los motivos agrupados. Es el número que dice si hay un problema de expectativas (lo que promete la página o el anuncio no es lo que llega) o de producto. Más de un 3 a 5 % en digital merece mirar la página de venta antes que nada.

## Reglas

- [ ] Reclamos primero, en toda pasada y en el aviso de la mañana.
- [ ] Reclamo abierto en la pasarela: devolución propuesta como hecho, sin presentarla como duda.
- [ ] Contracargo: ⏸️, nada más.
- [ ] Orden explícita para cada devolución, de a una, con su R#. Nunca en bloque.
- [ ] Nunca cancelar un pedido que le quite el acceso. Nunca una devolución a medias sin monto explícito.
- [ ] Antes de ejecutar, mirar si ya está devuelta.
- [ ] Esperaba otra cosa: doble OK; mensaje de disculpa sin la frase «no hacemos…».
- [ ] Nunca datos de tarjeta en el chat, en el informe ni en un archivo.
- [ ] Vocabulario calmo: el dato tal cual, el tono sin dramatizar.
