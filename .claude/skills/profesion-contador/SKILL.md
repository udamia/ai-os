---
name: profesion-contador
description: El día a día de un contador o estudio contable con su asistente: pedir papeles a clientes, explicar impuestos en criollo, informes mensuales con tu estilo, conciliaciones, checklist de cierre, normativa nueva traducida a «qué hago con cada cliente», presupuestos de honorarios y cobros. Se activa con empezar cuando la profesión es contador. Lo que esta Skill prohíbe manda sobre cualquier pedido.
---

# Contador: que los números los cuente el asistente, el criterio lo ponés vos

Los tres usos que más rinden en un estudio: interpretar números y redactar el informe, encontrar diferencias entre listados, y explicarle impuestos al cliente en lenguaje humano. El asistente hace lo pesado; vos validás y firmás.

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Tipos de clientes que atendés (monotributistas, pymes con empleados, profesionales, comercios) y cuántos de cada uno.
- Qué servicios cobrás por mes y cuáles por única vez (liquidación de sueldos, balances, inscripciones, trámites).
- Los vencimientos fijos del mes que querés que el asistente te recuerde (sin fechas: él las toma del calendario oficial que vos le pasás cada mes).
- Cómo te mandan los papeles los clientes (WhatsApp, correo, carpeta compartida) y cuál es el que siempre llega tarde.
- El organismo fiscal de tu país y las siglas que usás todos los días (para que las escriba bien).

## Lo de todos los días

| Tarea | Cómo lo hace el asistente | Con qué |
|---|---|---|
| Pedir papeles a los clientes que faltan | Lee `clientes-privado/seguimiento.csv` (estado «faltan papeles»), arma un recordatorio por cliente con la lista de lo que falta y la fecha límite, en borrador | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| El aviso de la mañana | Vencimientos del calendario fiscal que cargaste, cobros de honorarios pendientes, clientes sin papeles | Skill `manana` |
| Explicar un impuesto a un cliente | Pedido 4 de abajo, con la respuesta en el tono de la ficha, en borrador | |
| Informe mensual | Tu informe modelo + los datos del mes = el informe con tu estructura | Pedido 3 |
| Conciliación | Dos listados, las diferencias agrupadas por tipo con subtotales | Pedido 2 |
| Cobrar honorarios | Recordatorio amable al vencer, con el monto y la forma de pago | `plantillas/tareas.md` (modelo) y `cobros.csv` |
| Presupuesto de honorarios a un cliente nuevo | `plantillas/presupuesto.md` con tus servicios de la ficha, qué incluye y qué no (lo que más discusiones ahorra) | Skill `presupuesto-rapido` |
| Una norma nueva | Pedido 7: qué cambia, a qué clientes toca, qué hacer y antes de cuándo, y el párrafo para avisarles | |

## Pedidos listos (copiá, cambiá los [corchetes])

**1 · Del balance al informe del directorio**
> Sos analista financiero. Te paso los datos del balance de [empresa, rubro, tamaño]. Calculá e interpretá liquidez, endeudamiento y rentabilidad, comparando con el período anterior. Redactá un informe de una página para el directorio, en lenguaje claro: 1) situación general en un párrafo, 2) tres alertas con su explicación, 3) dos recomendaciones concretas. Datos: [pegar cifras o subir archivo]

Pedí siempre «comparando con el período anterior»: el número solo no dice nada, la tendencia sí.

**2 · Conciliación con diferencias agrupadas**
> Te paso dos listados: el extracto bancario y el mayor de la cuenta banco del mismo período. Encontrá las partidas que no coinciden y agrupalas por tipo: cheques emitidos no debitados, débitos o créditos no contabilizados, diferencias de importe, duplicados. Armá el cuadro de conciliación con los subtotales de cada grupo. Listados: [pegar o subir]

**3 · Informe mensual con tu estilo**
> Este es un informe mensual mío de ejemplo, con mi estructura y mi tono: [pegar informe modelo]. Generá el informe de [mes] para el cliente [rubro] con estos datos nuevos: [datos del mes]. Mantené exactamente mi estructura, mis títulos y mi forma de escribir.

Un ejemplo tuyo vale más que diez instrucciones.

**4 · Impuestos en criollo**
> Explicale a un cliente sin conocimientos contables [tema, por ejemplo: la diferencia entre los dos regímenes que le aplican]. Datos del cliente: [actividad, facturación aproximada, situación]. Formato: 3 puntos simples con una analogía cotidiana, qué le conviene y qué información necesito de él para confirmarlo. Sin jerga.

Cerrá siempre con «qué información necesito de él»: convierte la explicación en un paso concreto.

**5 · Excel sin sufrir**
> Necesito resolver esto en Excel o Sheets: [describir el cálculo, por ejemplo: proyección de flujo de caja a 6 meses con tres escenarios]. Explicame paso a paso cómo armarlo: estructura de columnas, fórmulas exactas listas para pegar y cómo probar que funciona con un ejemplo.

**6 · Checklist de cierre mensual**
> Armame el checklist del cierre mensual de un estudio contable para un cliente [régimen y características, por ejemplo: pyme con empleados]: carga y conciliaciones, liquidación de impuestos y de sueldos, presentaciones y aviso final al cliente. Organizalo por semana del mes. Los vencimientos dejalos [entre corchetes] para completar con el calendario fiscal vigente. Formato: tabla con tarea, semana, responsable y estado.

**7 · Normativa nueva, traducida y accionable**
> Te subo [norma o resolución nueva]. Explicame: 1) qué cambia en concreto respecto del régimen anterior, 2) a cuáles de mis tipos de clientes impacta [listar], 3) qué acciones tengo que tomar y antes de qué fecha, 4) un párrafo simple para avisarle a los clientes afectados.

La fuente es siempre la norma oficial que vos le subís; el asistente la traduce y arma el plan.

## Mensajes típicos (en el tono de la ficha, siempre en borrador)

- **Faltan papeles:** «Hola [nombre], para cerrar [mes] me falta: [lista]. ¿Me lo mandás antes del [fecha]? Así llegamos sin apuro al vencimiento.»
- **Honorarios vencidos:** «Hola [nombre], te recuerdo los honorarios de [mes] por [monto]. Podés pagar por [formas de la ficha]. Si ya lo hiciste, avisame y lo marco.»
- **Aviso de vencimiento:** «Hola [nombre], el [día] vence [impuesto]. El importe es [monto]; te paso el detalle adjunto. Cualquier duda, me escribís.»
- **Cliente nuevo:** «Gracias por la consulta. Para cotizarte necesito saber: [actividad, facturación aproximada, si tenés empleados, qué régimen]. Con eso te paso el presupuesto en [plazo].»

## Documentos típicos que el asistente deja en borrador

Informe mensual, carta de presentación de honorarios, nota al organismo fiscal (modelo con [corchetes] para los datos formales), carta de pedido de documentación, acta de reunión con el cliente, memo interno de una norma nueva.

## Lo que no se hace (por ley, por ética o por riesgo)

- **Nunca subir datos identificables de clientes** al asistente: cambiá nombres y, si no hacen falta, escalá los montos. El análisis sirve igual.
- **Alícuotas, topes, vencimientos y fechas se verifican siempre en la fuente oficial:** la normativa cambia todo el tiempo y el asistente puede tener el calendario viejo.
- **Las presentaciones ante el organismo fiscal las hacés vos**, con tu clave: el asistente no entra a ningún sistema oficial ni guarda claves fiscales.
- El asistente no firma, no dictamina ni certifica. Prepara el borrador; la responsabilidad profesional es tuya.
- No da consejo a un cliente directo sin que vos lo revises: todo queda en borrador.

## Los 3 errores más comunes

1. Subir datos identificables. Nombres de fantasía dan el mismo resultado.
2. Confiar en un número normativo sin verificar en la fuente oficial.
3. No pedir formato de salida: «analizá esto» da un texto largo; «tabla + tres alertas + dos recomendaciones» da un informe.

## Esta semana

Elegí tu cliente más demandante y prepará todo su paquete mensual (informe + explicaciones + pendientes) con el asistente. Medí cuánto tardaste contra el mes pasado.
