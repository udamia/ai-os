# El flujo de WhatsApp que responde las preguntas frecuentes

Vale para Make, Zapier o n8n: los nombres de los bloques cambian, la lógica es la misma. Antes de armarlo, pedile al asistente «preparame la ficha para el flujo» para tener `ficha-del-flujo.md` con tus textos y palabras clave.

## Lo que necesitás tener antes

1. **Cuenta en Meta for Developers** (developers.facebook.com) con tu cuenta de Facebook o Meta Business.
2. **Una app** de tipo «Business» con el producto **WhatsApp** agregado. Ahí vas a ver: el **número de prueba** (sirve para armar todo gratis), tu **ID de número de teléfono**, el **token** (primero uno temporal; después uno permanente desde un «usuario del sistema» en Meta Business Suite) y la pantalla de **Webhooks**.
3. **Tu número real** verificado en esa app (cuando el flujo ya ande con el número de prueba).
4. Una cuenta en **Make** (o Zapier o n8n).
5. Una **planilla** de seguimiento (Google Sheets) o el CSV de `clientes-privado/`.

**Regla:** el token y el ID de teléfono se pegan **dentro de Make/n8n**, en la conexión. Nunca en un chat con tu asistente ni en esta carpeta.

## Los bloques, en orden

### 1 · Disparador: «llegó un mensaje»

- **Make:** módulo *WhatsApp Business Cloud > Watch Events* (crea el webhook). Copiá la URL que te da y pegala en Meta > WhatsApp > Configuración > Webhooks, con el «verify token» que Make te indica. Marcá el campo `messages`.
- **n8n:** nodo *WhatsApp Trigger* (mismo procedimiento).
- **Zapier:** *Webhooks by Zapier > Catch Hook* y pegás la URL en Meta.

Probalo mandándote un mensaje desde tu celular al número de prueba: tiene que aparecer en el flujo con el texto y el número del remitente.

### 2 · Filtro: ¿es un mensaje de texto de una persona?

Dejá pasar solo `type = text`. Las confirmaciones de entrega y los estados también llegan por el webhook y no hay que responderlos. Si es audio o imagen: responder `/nose` («te leo en un rato») y avisarte.

### 3 · ¿Es la primera vez que escribe?

Buscá el número en tu planilla (*Google Sheets > Search rows*). Si no está:
- respondé el **mensaje de bienvenida** de `mis-respuestas.md`,
- agregá la fila en la planilla (`cliente` = su nombre de perfil, `ultimo_contacto` = hoy, `estado` = abierto, `notas` = primer mensaje).

### 4 · Clasificar por palabras clave (un «Router» en Make, un «Switch» en n8n, «Paths» en Zapier)

Una rama por pregunta frecuente. Cada rama tiene su lista de palabras (en minúsculas y sin tildes, que el flujo las compare así):

| Rama | Si el texto contiene… | Responde con |
|---|---|---|
| precios | precio, cuanto, sale, vale, costo, tarifa | `/precios` |
| horarios | horario, hora, abren, cierran, atienden, cuando | `/horarios` |
| ubicacion | donde, direccion, ubicacion, queda, como llego | `/ubicacion` |
| turno | turno, cita, reserva, agenda, visita | `/turno` |
| pago | pago, transferencia, tarjeta, cuotas, efectivo, alias, cbu | `/pago` |
| faq1… | [palabras de tu ficha] | `/faq1`… |
| gracias | gracias, genial, perfecto, listo | `/gracias` corto |
| **resto** | nada de lo anterior | `/nose` + **avisarte** (bloque 6) |

Si el texto trae **«reclamo», «queja», «devolucion», «estafa», «mal», «urgente»**: no responde nada automático salvo `/reclamo`, y te avisa marcado como urgente.

### 5 · Responder

Módulo *WhatsApp Business Cloud > Send a Message*, tipo texto, al número del remitente. Dentro de las 24 horas desde su último mensaje no hace falta plantilla aprobada.

### 6 · Avisarte lo que no supo responder

Una de estas, la que ya uses:
- **Telegram:** módulo *Telegram Bot > Send a Message* a tu chat (creá el bot con @BotFather y guardá el token en Make, no acá).
- **Correo:** *Gmail > Send an Email* a vos mismo, asunto «WhatsApp sin respuesta: [nombre]».
- **Planilla:** fila nueva en una hoja «Para responder».

El aviso lleva: nombre, número, hora y el mensaje textual. Es para vos: no sale a nadie más.

### 7 · Anotar

En cada mensaje, actualizá en la planilla `ultimo_contacto` = hoy. Si la rama fue «turno» o «presupuesto», poné `proximo_paso` = «confirmar turno» / «mandar presupuesto» y `fecha_proximo` = hoy. Así el aviso de la mañana (Skill `manana`) te lo trae sin que hagas nada.

## Probar antes de prender

1. Con el **número de prueba**, mandate 10 mensajes distintos: uno por rama y tres que no encajen. Cada uno tiene que responder lo esperado y las tres «raras» tienen que avisarte.
2. Mandá «quiero devolver», «esto es una estafa»: no responde nada automático salvo `/reclamo` y te avisa urgente.
3. Mandá un audio: responde `/nose` y te avisa.
4. Cambiá al número real. Dejalo una semana con una persona mirando cada aviso.

## Cuando quieras que piense (nivel 3)

En la rama **resto**, antes de `/nose`, sumá un módulo HTTP a la API de Claude (`apis/LEEME.md` para crear la clave con tope; va guardada en Make) con el prompt de `prompt-del-bot.md`. Si la respuesta es `DERIVAR`, seguís con `/nose` y el aviso; si no, mandás el texto. Primero una semana en sombra: la respuesta de Claude te llega a vos, no al cliente.
