---
name: profesion-veterinario
description: El día a día de una veterinaria, peluquería canina o pet shop con consultorio con su asistente, en lo administrativo y de comunicación: turnos y recordatorios de vacunas y desparasitación, indicaciones post-consulta para el dueño, presupuestos de cirugías y tratamientos por etapas, cobros, respuestas de WhatsApp (urgencias, horarios, precios), material educativo para dueños, reseñas y contenido. Se activa con empezar cuando la profesión es veterinario. Nunca diagnóstico por mensaje.
---

# Veterinaria: recordatorios que traen pacientes y un WhatsApp que no te interrumpe la consulta

En una veterinaria el calendario es el negocio: vacunas, desparasitaciones, controles. El asistente lleva ese calendario, contesta lo repetido y arma los presupuestos que los dueños entienden. **Lo clínico es tuyo: nunca diagnóstico por WhatsApp.**

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Servicios y precios: consulta, vacunas, desparasitación, castración, cirugías comunes, peluquería, internación, visitas a domicilio.
- Horarios, guardia o urgencias (si las atendés y cuánto cuestan; si no, adónde derivás).
- El plan sanitario que indicás (calendario de vacunas por especie y edad) para los recordatorios.
- Formas de pago, cuotas para cirugías, seña.
- Las indicaciones post-consulta que más repetís (post-cirugía, antiparasitarios, dieta).

## Lo de todos los días

| Tarea | Cómo lo hace el asistente |
|---|---|
| Recordatorios de vacunas y desparasitación | `clientes-privado/seguimiento.csv` por paciente (nombre del animal y dueño): `proximo_paso` = «vacuna X», `fecha_proximo`; el aviso de la mañana los trae y el mensaje sale en borrador |
| Turnos | Confirmación el día anterior; peluquería con horario de retiro |
| Post-consulta | Pedido 1: indicaciones claras para el dueño, apenas sale |
| Presupuesto de cirugía o tratamiento | Pedido 2: por etapas, qué incluye, plan de pagos |
| Urgencias por WhatsApp | La plantilla: qué hacer ahora y adónde ir; nunca diagnosticar |
| Material educativo | Pedido 3: una hoja por tema (cachorro nuevo, adulto mayor, calor, pirotecnia) |
| Cobros | `cobros.csv` |
| Reseñas y redes | `plantillas/resenas.md`; `contenido-organico` con pacientes (con permiso del dueño) |

## Pedidos listos

**1 · Indicaciones post-consulta**
> Escribí las indicaciones para el dueño después de [castración / vacunación / tratamiento X] de [especie, edad]: qué hacer las primeras 24 a 48 horas, medicación con horarios [entre corchetes, los completo yo], qué comer, qué es normal, señales para llamar de inmediato y el teléfono. Tono tranquilizador, máximo 10 renglones, para WhatsApp.

**2 · Presupuesto que el dueño entiende**
> Armá el presupuesto de [procedimiento] para [especie, tamaño, edad] con mis precios: qué incluye (prequirúrgico, anestesia, internación, medicación, controles), qué no, cuántas visitas, plan de pagos [de la ficha], y qué pasa si surge algo durante el procedimiento. Lenguaje claro, sin asustar, sin minimizar. Una página.

**3 · Material para dueños**
> Explicá [tema, por ejemplo: cómo preparar la casa para un cachorro / cuidados del perro mayor / golpe de calor / miedo a la pirotecnia] para un dueño sin conocimientos: 5 consejos prácticos, 3 errores comunes, señales de alarma y cuándo consultar. Una hoja, tono cercano. Sin indicar medicación.

**4 · Plan de recordatorios**
> Con el calendario sanitario que te paso [vacunas y desparasitaciones por especie y edad], armá la tabla de recordatorios: qué, cuándo (semanas o meses desde la anterior), y el mensaje corto de cada uno para el dueño. Lo cargo en seguimiento.csv por paciente.

**5 · Reactivar pacientes**
> Escribí dos mensajes para dueños que no vienen hace más de 12 meses: uno para control anual con vacuna, otro para quien dejó un tratamiento. Cortos, con cariño por el animal (nombralo), sin presión, con una propuesta de turno.

## Mensajes típicos

- **Turno:** «¡Hola! Tenemos turno para [nombre del animal] el [día] a las [hora]. Traelo [en ayunas / con correa / en transportadora]. ¿Confirmás?»
- **Recordatorio de vacuna:** «Hola [nombre], a [animal] le toca la vacuna [X] esta semana. ¿Coordinamos un turno? Sale [precio].»
- **Urgencia por WhatsApp:** «Si [animal] está [síntoma grave], no esperes: traelo ahora a [dirección] o andá a [guardia 24 h]. Por mensaje no puedo evaluarlo. Mientras venís: [una indicación segura y general, como mantenerlo quieto y abrigado].»
- **Peluquería:** «Listo [animal], lo podés pasar a buscar a partir de las [hora]. Sale [precio], pago por [formas].»
- **Post-consulta:** «Te paso las indicaciones de [animal]: [Pedido 1]. Cualquier cosa rara, escribime.»

## Lo que no se hace

- **Nunca diagnóstico ni medicación por WhatsApp ni por el asistente.** Dosis, fármacos y tratamientos son tuyos y en consulta.
- **Datos de dueños solo en `clientes-privado/`.** El nombre del animal se puede usar en mensajes; los del dueño y su dirección, no en redes.
- Urgencias: el bot deriva de inmediato (la lista roja de `whatsapp/flujos/` lleva «sangre», «no respira», «convulsión», «veneno», «atropell»); una persona responde.
- Publicidad: sin fotos de pacientes sin permiso del dueño, sin promesas de curación.
- Recetas y certificados (vacunación, viaje) los firmás vos; el asistente prepara el formato.

## Esta semana

Cargá en `seguimiento.csv` las próximas vacunas de los pacientes del mes. El aviso de la mañana te dice a quién recordarle cada día.
