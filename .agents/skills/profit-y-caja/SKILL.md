---
name: profit-y-caja
description: Cuánta plata dejó el día, la semana o el mes, de verdad: ingresos reales cobrados menos egresos reales pagados, por producto o servicio y por canal, con la Caja del negocio al día. Usala cuando digan «¿cómo venimos?», «¿cuánto ganamos este mes?», «el profit de ayer», «cargá la Caja», «este número no me cierra», «¿cuánto me dejó cada servicio?», «¿cuánta plata hay?». Nunca estima: si falta un dato, lo dice.
---

# Profit y Caja

**Profit = lo que entró de verdad menos lo que salió de verdad.** Nunca por promedio, nunca con un dólar fijo, nunca «más o menos». Si una fuente no responde, el número sale con esa fuente marcada como pendiente, no con un cero ni con un invento.

## Dónde viven los números

- **La Caja:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` es `ingreso` o `egreso`. Si usás una planilla de Google, la misma estructura, y el asistente la lee por el conector.
- **Las fuentes:** la pasarela de pago (Mercado Pago, Stripe, PayPal, la tienda), el banco, el efectivo, la caja chica. Lo que la pasarela te muestra como «neto» (después de su comisión) es lo que entró. Las devoluciones restan el día que se hacen.
- **Los egresos:** publicidad (el panel de la plataforma de anuncios, día por día), insumos, proveedores, comisiones, envíos. Los **gastos fijos del mes** (alquiler, sueldos, suscripciones) no se restan del día: van al resultado del mes.

## Antes de dar un número

1. **Qué día y qué corte.** «¿Cómo venimos?» es hoy hasta ahora; «el de ayer» es el día cerrado. Si no lo dicen, hoy.
2. **Nunca un número de antes.** Cada vez que preguntan, se vuelve a mirar la fuente. Ni el de la conversación ni el que está en la Caja.
3. **Si hay moneda extranjera,** la cotización real del día de la fuente que uses siempre (la misma, anotada en la fila). Sin cotización, el número sale en moneda original y se dice.

## P1 · El profit del día

```
💰 [día] [fecha] · corte [hora]

Ingresos cobrados: [monto] ([N] ventas · por canal: …)
Devoluciones: −[monto]
Egresos del día: −[monto] (publicidad [x] · insumos [y] · comisiones [z])
PROFIT DEL DÍA: [monto] 🟢/🔴

Por producto o servicio: [cada uno con ventas, ingreso, egreso directo y profit, aunque esté en 0]
Pendiente: [fuente que no respondió, si hubo]
```

- **Todos los productos o servicios, aunque estén en 0.** Uno que falta es un error de carga, no un cero.
- Si vendés en dos circuitos (país local y exterior, dos tiendas, dos monedas), **cada uno por separado y nunca mezclados**; el total abajo, en una sola moneda con la cotización dicha.
- Las ventas de un anuncio se atribuyen por lo que diga la pasarela o la tienda (el origen del pedido), no por lo que «parece».

## P2 · Cargar la Caja

- Una fila por movimiento real. El asistente las propone desde las fuentes; las confirmás y las escribe. Nunca carga «a ojo».
- Un gasto sin comprobante se carga igual, con `comprobante` = «sin», y pasa a la lista para el contador.
- Un día cerrado no se reescribe: si llega una devolución o un gasto tarde, **entra como fila fechada hoy con nota «corresponde al [día]»**. Así queda el rastro.

## P3 · La semana y el mes

```
📊 [mes]
Ingresos cobrados · Devoluciones · Egresos directos · PROFIT DE OPERACIÓN
Gastos fijos del mes (por categoría) · RESULTADO DEL MES
Por producto o servicio: tabla
Por canal: tabla
Lo que más dejó · Lo que menos · Qué cambió contra el mes anterior
```

- Antes de cerrar un mes: que estén todos los gastos (suscripciones, comisiones bancarias, impuestos pagados). La lista de suscripciones vive en `contexto/ficha-del-negocio.md` o en `clientes-privado/suscripciones.md`.
- Si pusiste plata de tu bolsillo, va aparte como «aporte», no como ingreso.

## P4 · «¿Cuánta plata hay?» (formato fijo)

```
TOTAL: [suma de todo]
Líquido (disponible hoy): banco [x] · pasarela ya liberado [y] · efectivo [z]
Por cobrar: pasarela pendiente de liberar [a] · clientes que deben [b] (de clientes-privado/cobros.csv)
Por pagar esta semana: [c]
```

## P5 · Un número que no cierra

1. De dónde sale cada versión (qué fuente, qué hora de corte).
2. Volver a mirar la fuente viva.
3. Las causas típicas: bruto contra neto (la pasarela descuenta su comisión), el día de la cuenta de anuncios contra el día tuyo (zonas horarias), una venta contada dos veces (la tienda y la pasarela son el mismo cobro), una devolución que ya se restó.
4. Respuesta en tres renglones: el número, de dónde sale y por qué difiere.

## P6 · Auditar (una vez por mes, 20 minutos)

Cada fuente contra la Caja: pasarela, banco, efectivo, panel de anuncios. Tabla fuente por fuente, diferencia y causa. Lo que no se explica se dice así.

## Reglas

- Profit = ingresos reales menos egresos reales. Nada estimado.
- Nunca contar dos veces el mismo cobro (tienda y pasarela).
- Circuitos y monedas, separados; el total con la cotización dicha.
- Todos los productos, aunque estén en 0.
- Sin fuente, «sin dato», nunca cero.
- Esta Skill lee y carga la Caja. No toca pasarelas, no mueve plata, no paga.
- Datos de clientes solo en `clientes-privado/`. Los números del negocio no se mandan por Telegram ni por correo salvo que lo pidas.
