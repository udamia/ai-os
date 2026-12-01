---
name: profesion-medico
description: El día a día de un médico, kinesiólogo u otro profesional de la salud con su asistente, solo en lo administrativo y de comunicación: notas a informe estructurado, material para pacientes, papers resumidos, documentos del consultorio, plantillas de mensajes (turnos, seguimiento, redirigir consultas por WhatsApp), ateneos. Se activa con empezar cuando la profesión es médico o salud. Nunca diagnóstico ni decisión de tratamiento.
---

# Salud: menos tiempo escribiendo, más tiempo con el paciente

Dos reglas absolutas: **nunca datos que identifiquen a un paciente, y nunca como herramienta de diagnóstico.** Con eso claro, el ahorro en informes, material para pacientes, papers y gestión del consultorio es enorme.

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Especialidad, dónde atendés (consultorio propio, clínica, domicilio, online) y con qué coberturas o particular.
- Qué explicás diez veces por día (preparaciones, cuidados, indicaciones): son tus primeros folletos.
- El formato de tus informes y notas (SOAP u otro) y un modelo anonimizado.
- Cómo se piden y confirman los turnos hoy, y cuántos se pierden por no confirmar.
- Lo que te piden por WhatsApp que no corresponde responder por ahí (diagnóstico, recetas, resultados).

## Lo de todos los días

| Tarea | Cómo lo hace el asistente |
|---|---|
| Las notas de la jornada | Pedido 1: de notas sueltas (sin identificadores) a informe con tu formato, sin agregar nada que no esté |
| Lo que explicás siempre | Pedido 2: folleto para imprimir y versión corta para WhatsApp |
| Turnos | Mensajes de recordatorio, confirmación y reprogramación en `whatsapp/mis-respuestas.md`; el aviso de la mañana trae los de hoy si tenés la agenda conectada |
| Pedidos de diagnóstico por WhatsApp | La plantilla 3 del Pedido 5: firme en el límite, amable en la forma |
| Bibliografía | Pedido 3: paper resumido con metodología, limitaciones y qué implicancia tiene (y cuál no) |
| Documentos del consultorio | Pedido 4: notas a coberturas, consentimientos modelo, certificados, con [corchetes] y qué revisar con tu colegio |
| Cobros particulares | `cobros.csv` y el recordatorio amable |
| Presentar un caso | Pedido 6 |

## Pedidos listos

**1 · De notas sueltas a informe estructurado**
> Ordená estas notas de consulta (sin datos identificatorios) en un informe estructurado con formato [SOAP u otro]: motivo de consulta, antecedentes relevantes, evaluación, plan. Mantené la terminología técnica exacta que uso; solo ordená y redactá profesionalmente. Lo que no esté en mis notas, no lo agregues. Notas: [pegar anonimizadas]

«Lo que no esté en mis notas, no lo agregues» evita que complete cuadros con información que no registraste.

**2 · Material para pacientes que se entiende**
> Explicá [indicación o tema, por ejemplo: la preparación para un estudio / los cuidados después de un tratamiento] en lenguaje simple y empático, para un paciente de [edad/contexto]. Formato folleto: qué hacer (paso a paso con horarios), qué evitar, señales para consultar de inmediato, y 3 preguntas frecuentes con su respuesta. Nivel de lectura: que lo entienda cualquier persona sin formación médica. Tono que calme, no que asuste. Dame una versión para imprimir y otra corta para WhatsApp.

**3 · Paper resumido en serio**
> Te subo un paper. Resumilo así: 1) pregunta de investigación, 2) metodología y tamaño de muestra, 3) resultados principales con sus números, 4) limitaciones que los autores reconocen y las que veas vos, 5) qué implicancia práctica tiene (y cuál NO tiene) para la clínica. Si algo es débil o el abstract exagera, decímelo sin vueltas.

**4 · Documentos administrativos del consultorio**
> Redactá un borrador de [documento, por ejemplo: nota a la cobertura solicitando autorización / modelo de consentimiento informado para X]. Contexto: [sin datos del paciente]. Tono formal administrativo. Dejá [entre corchetes] los datos a completar y marcame qué puntos debería revisar con asesoría legal o mi colegio profesional.

**5 · Mensajes del consultorio**
> Armame plantillas de mensajes para mi consultorio de [especialidad]: 1) recordatorio de turno con indicaciones previas, 2) seguimiento a los 7 días, 3) respuesta amable para pacientes que piden diagnóstico o resultados por WhatsApp, redirigiendo a la consulta, 4) reprogramación de turno. Tono profesional, cálido y breve. Que pueda personalizarlas en 30 segundos.

**6 · Ateneo o presentación de caso**
> Ayudame a estructurar la presentación de un caso clínico (anonimizado) para un ateneo de [especialidad]. Datos del caso: [resumen sin identificadores]. Armá: 1) la secuencia de diapositivas con el contenido de cada una, 2) qué preguntas probablemente me hagan los colegas, 3) qué bibliografía debería tener a mano.

## Mensajes típicos (en `whatsapp/mis-respuestas.md`)

- **Recordatorio:** «Hola, te recordamos el turno de mañana [día] a las [hora] con [profesional]. [Indicación previa si la hay]. Si no podés venir, avisanos con [24 h] así le damos el lugar a otra persona. ¿Confirmás?»
- **Pide diagnóstico por WhatsApp:** «Entiendo la preocupación. Por este medio no puedo evaluar ni indicar nada con responsabilidad: necesito verte. Tengo turno [opciones]. Si es una urgencia, [a dónde ir].»
- **Resultados:** «Los resultados los vemos juntos en la consulta, así te los explico bien. ¿Te sirve [día y hora]?»
- **Seguimiento:** «¿Cómo seguiste después de [consulta/tratamiento]? Cualquier molestia nueva, escribime.»

## Lo que no se hace

- **Nunca subir nada que identifique a un paciente:** nombre, documento, fecha de nacimiento, número de historia, foto. Siempre anonimizado, sin excepciones. Es secreto profesional y ley de datos.
- **Nunca para diagnosticar ni decidir tratamientos.** Es asistente administrativo y de comunicación. Si alguien le pregunta «¿qué tengo?», la respuesta es la plantilla 3.
- **La información médica generada se verifica contra fuentes confiables** antes de usarla con pacientes. Un folleto con un error es un problema serio.
- No se dan diagnósticos, recetas ni resultados por WhatsApp.
- Los consentimientos y notas a coberturas son borradores: la validación legal y del colegio va antes de usarlos.
- Publicidad: lo que tu colegio o la ley permiten anunciar. Nada de «curamos», testimonios de pacientes identificables ni promesas de resultado.

## Los 3 errores más comunes

1. Subir cualquier dato identificatorio.
2. Usarlo como herramienta clínica.
3. No verificar la información médica generada antes de usarla.

## Esta semana

Elegí una sola categoría (informes, folletos o mensajes) y resolvela toda la semana con el asistente. Una categoría dominada vale más que cinco probadas.
