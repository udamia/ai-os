---
name: manana
description: El aviso de cada mañana, qué tenés que hacer hoy. Usala cuando digan «¿cómo estamos?», «qué hay hoy», «arrancamos», «el aviso de la mañana», o cuando la dispare una tarea programada. Junta cobros y vencimientos, seguimientos de clientes, tareas, y si hay conectores, correos sin contestar y agenda del día. Deja el detalle en trabajos/ y, si está configurado, manda un aviso corto a Telegram.
---

# El aviso de la mañana

Objetivo: que en 2 minutos sepas qué importa hoy, sin abrir cinco cosas. Lo urgente primero. Nada se envía a clientes: solo se prepara.

## Paso 1 · Lo que ya está en la carpeta (siempre)

Corré:

```
python herramientas/aviso_manana.py
```

(En Mac, `python3`.) Lee `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` y `clientes-privado/tareas.md`, y arma:

- 🔴 Vencido: cobros con fecha pasada y estado pendiente.
- 🟡 Vence hoy o mañana.
- 📞 Seguimientos con `fecha_proximo` hoy o pasada.
- ☐ Tareas abiertas con vencimiento esta semana.
- ⏰ Recordatorios que tocan hoy, si cargó alguno (`/configurar-recordatorios`).

Si falta alguno de los tres archivos, el script lo dice: copiá la plantilla de `plantillas/` con el nombre que indica (está en la Skill `empezar`, Paso 3). No inventes datos para llenar el hueco.

## Paso 2 · Lo de afuera (solo si hay conectores)

Si en la sesión están conectados Gmail o Google Calendar (o su equivalente), sumá:

- **Correos de las últimas 24 h que piden respuesta** y no la tienen: remitente (solo el nombre), asunto y qué pide, en una línea cada uno. Marcá [URGENTE] si hay una fecha o un enojo. No abras correos de promociones.
- **Agenda de hoy:** hora, con quién y qué hay que preparar (buscá los últimos correos con esa persona si hace falta).
- **Mensajes de WhatsApp:** no se leen desde acá. Si usás WhatsApp Business, la carpeta `whatsapp/` tiene las respuestas listas; el aviso solo te recuerda revisarlo.

Si no hay conectores, no lo menciones cada día: una sola vez, sugerí conectar Gmail (`referencias/conectores.md`).

## Paso 3 · El informe

Formato fijo, en el chat y guardado en `trabajos/manana-AAAA-MM-DD.md`:

```
☀️ Hoy, [día] [fecha]

Lo primero:
1. [lo más urgente, con el próximo paso en la misma línea]
2. ...
3. ...

💰 Cobros: [N vencidos · N vencen hoy] (detalle abajo)
📞 Seguimientos: [N para hoy]
☐ Tareas: [N abiertas esta semana]
📧 Correos sin contestar: [N, o «sin conector»]
📅 Agenda: [N citas, la primera a las HH:MM]

Borradores listos para que revises: [N, en trabajos/borradores/]
```

Al pie, siempre, el renglón que trae el script: «Escribí /ver-opciones para ver todo lo que podés sumar.»

Debajo, el detalle por bloque, una línea por ítem. Máximo 25 renglones en total: si hay más, agrupá («y 6 cobros más de menos de [monto]»).

## Paso 4 · Lo que preparás sin que te lo pidan

Para los 3 ítems más urgentes, dejá el borrador listo en `trabajos/borradores/AAAA-MM-DD-<cliente>.md`:

- Cobro vencido: recordatorio de pago amable y corto, con el monto y la forma de pago de la ficha (`plantillas/cobros-y-vencimientos.csv` tiene el modelo de texto).
- Seguimiento: el mensaje del próximo paso que dice `seguimiento.csv`.
- Correo urgente: respuesta corta con tu tono (`contexto/voz.md`).

Siempre borrador. Nunca se envía desde acá.

## Paso 5 · El aviso al celular (opcional)

Si el bot de avisos está configurado (`telegram/LEEME.md`, parte 2), mandá el resumen corto, sin nombres de clientes:

```
python herramientas/aviso_manana.py --telegram
```

Manda solo los conteos y «el detalle está en trabajos/manana-<fecha>.md». Si querés los nombres en el celular, agregá `--con-nombres` (es tu decisión: queda en tu Telegram).

## Reglas

- Solo lectura sobre correos, agenda y archivos. Lo único que se escribe es el informe y los borradores en `trabajos/`.
- Datos de clientes: se leen de `clientes-privado/` y se quedan ahí y en `trabajos/`, que también es tuyo. Por Telegram, solo conteos salvo que pidas `--con-nombres`.
- Si un número no cierra (un cobro que figura pagado y vencido), decilo; no lo arregles solo.
- Si lo dispara una tarea programada, no hagas preguntas: con lo que haya, el informe sale igual y lo dudoso queda marcado «[revisar]».
