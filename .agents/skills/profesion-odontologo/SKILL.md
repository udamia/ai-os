---
name: profesion-odontologo
description: El día a día de un odontólogo o clínica dental con su asistente, en lo administrativo y de comunicación: presupuestos de tratamientos por etapas, recordatorios de turno y de controles, indicaciones post-tratamiento, coberturas y autorizaciones, cobros en cuotas, reactivación de pacientes, reseñas. Se activa con empezar cuando la profesión es odontólogo. Nunca diagnóstico por mensaje.
---

# Odontología: el consultorio que no pierde turnos ni presupuestos

Lo que más se pierde en una clínica dental: presupuestos que no se aceptan porque no se entendieron, turnos que no se confirman y controles que nadie recuerda. Las tres cosas son administrativas, y el asistente las resuelve.

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Tratamientos principales con precio de la ficha (limpieza, arreglos, conductos, prótesis, implantes, ortodoncia, blanqueamiento) y cuáles van por etapas.
- Formas de pago y cuotas, seña, qué coberturas aceptás y qué autorizaciones tardan.
- Los controles periódicos que indicás (cada 6 meses, cada cambio de ortodoncia).
- Las indicaciones post-tratamiento que repetís (extracción, blanqueamiento, cirugía).
- Cuántos turnos se pierden por semana sin aviso.

## Lo de todos los días

| Tarea | Cómo lo hace el asistente |
|---|---|
| Presupuesto de un tratamiento | Pedido 1: por etapas, qué incluye cada una, alternativas, plan de pagos, en lenguaje claro |
| Turnos | Recordatorio el día anterior con confirmación; reprogramación; lista de espera para huecos |
| Post-tratamiento | Pedido 2: indicaciones por WhatsApp apenas sale del consultorio |
| Controles | Pedido 3: la reactivación a los 6 meses, amable |
| Coberturas | El mensaje de qué autorización necesita y cuánto tarda; la nota a la cobertura en borrador |
| Cobros en cuotas | `cobros.csv` con cada cuota y su vencimiento; recordatorio amable |
| Presupuesto no aceptado | Seguimiento a los 7 días: «¿te quedó alguna duda?» |
| Reseñas | `plantillas/resenas.md` al terminar un tratamiento largo |

## Pedidos listos

**1 · Presupuesto que se entiende**
> Armá el presupuesto de [tratamiento, por ejemplo: rehabilitación con dos implantes] para un paciente adulto, con los precios de mi ficha. Por etapas: qué se hace en cada una, cuántas sesiones, qué incluye y qué no (materiales, estudios, controles). Alternativas si las hay (más económica, más duradera). Plan de pagos con [formas y cuotas de la ficha]. Lenguaje claro, sin tecnicismos, una página. Cerrá con el próximo paso.

**2 · Indicaciones post-tratamiento**
> Escribí las indicaciones para después de [extracción / blanqueamiento / colocación de brackets / cirugía] para mandar por WhatsApp apenas el paciente sale: qué hacer las primeras 24 horas, qué comer y qué no, qué es normal sentir, señales para llamar de inmediato y el teléfono. Tono tranquilizador, máximo 10 renglones, con emojis solo como viñetas.

**3 · Reactivar pacientes**
> Escribí tres versiones de un mensaje para pacientes que no vienen hace más de [6/12] meses: una para control de rutina, una para quien dejó un tratamiento a la mitad, una para quien tuvo un presupuesto y no lo aceptó. Cortos, amables, sin presión, con una propuesta concreta de turno.

**4 · Explicar un tratamiento al paciente**
> Explicale a un paciente sin conocimientos de odontología qué es [tratamiento] y por qué se lo indico: qué pasa si no se hace, qué se siente durante y después, cuántas sesiones, cuánto dura el resultado. Con una analogía cotidiana. Sin asustar, sin minimizar. 8 renglones.

**5 · Nota a la cobertura**
> Redactá un borrador de nota a [cobertura] solicitando autorización de [práctica], con los datos formales [entre corchetes] y sin datos del paciente. Tono formal. Marcame qué documentación suelen pedir.

## Mensajes típicos

- **Recordatorio:** «Hola [nombre], te esperamos mañana [día] a las [hora] para [tratamiento]. [Indicación previa si la hay]. Si no podés venir, avisanos con [24 h] para darle el lugar a otro paciente. ¿Confirmás?»
- **Presupuesto enviado:** «Te mando el presupuesto de [tratamiento] por etapas. Cualquier duda sobre los pasos o las cuotas, la vemos. Queda vigente hasta el [fecha].»
- **Dolor por WhatsApp:** «Entiendo. Por mensaje no puedo evaluarte: necesito verte. Tengo turno [opciones]. Si el dolor es muy fuerte o hay hinchazón que crece, vení hoy a [horario de urgencias] o andá a [guardia].»
- **Cuota vencida:** «Te recuerdo la cuota [n] de [tratamiento] por [monto], que vencía el [fecha]. Podés pagar por [formas]. Gracias.»

## Lo que no se hace

- **Nunca datos identificatorios de pacientes** en el asistente ni en esta carpeta (fuera de `clientes-privado/`): nombre, documento, historia clínica, radiografías con nombre.
- **Nunca diagnóstico ni indicación por WhatsApp ni por el asistente.** El dolor y la urgencia van a una persona hoy.
- El presupuesto lo arma el asistente con tu indicación de tratamiento; el plan de tratamiento es tuyo.
- Publicidad: sin «antes y después» de pacientes sin consentimiento escrito, sin promesas («sonrisa perfecta garantizada»), sin precios promocionales que no se cumplan.
- Las indicaciones post-tratamiento las validás vos una vez; después se usan como plantilla.

## Esta semana

Mandá el recordatorio con confirmación a todos los turnos de la semana. Contá cuántos se pierden contra la semana pasada.
