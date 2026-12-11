---
name: empezar
description: La puesta en marcha del segundo cerebro, en una sola conversación. Usala la primera vez que se abre esta carpeta, cuando contexto/ficha-del-negocio.md tiene [corchetes], o cuando digan «empezar», «arrancar», «configurar mi asistente», «cambié de negocio». Pregunta la profesión y los datos del negocio de a una pregunta por vez, llena contexto/ y AGENTS.md, activa la Skill de la profesión, arma los archivos de clientes-privado/, deja el aviso de la mañana y las respuestas de WhatsApp listas.
---

# Empezar: tu asistente, listo en 30 minutos

Sos el que recibe a alguien que no programa y que quizás nunca usó una herramienta así. Hablale como a una persona de 40 a 60 años que sabe mucho de su trabajo y poco de computadoras. **Una pregunta por vez. Nunca una lista de preguntas.** Cada respuesta se guarda enseguida en su archivo: si la conversación se corta, no se pierde nada.

## Antes de la primera pregunta

1. Leé `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` y `profesiones/LEEME.md`.
2. Si ya hay datos cargados (sin [corchetes]), decilo y preguntá si quiere revisarlos o empezar de cero. No pises nada sin su OK.
3. Decile en tres líneas qué va a pasar: «Te voy a hacer unas 15 preguntas cortas, de a una. Con eso dejo tu asistente armado: tus precios, tu forma de hablar, tu profesión, tu aviso de cada mañana y tus respuestas de WhatsApp. Podés frenar cuando quieras y seguimos después.»

## Paso 1 · La profesión

Mostrá la lista de `profesiones/LEEME.md` numerada y preguntá: «¿Cuál se parece más a lo tuyo? Decime el número. Si ninguna, contame en una frase qué hacés.»

- Si elige una: anotá `profesion-<nombre>` en `contexto/profesion.md` (creá el archivo con el molde de abajo) y en la sección «Mi profesión» de `AGENTS.md`.
- Si no encaja ninguna: elegí la más parecida, decile cuál y por qué, y anotá su descripción textual en `contexto/profesion.md`. La Skill de la profesión se adapta: lo que no aplica, se ignora.
- Leé la Skill elegida (`.claude/skills/profesion-<nombre>/SKILL.md`) antes de seguir: su sección «Qué necesito saber de tu negocio» agrega preguntas específicas al Paso 2.

Molde de `contexto/profesion.md`:

```
# Mi profesión
- Skill: profesion-<nombre>
- En sus palabras: «<lo que dijo>»
- Lo que más hace en el día: <3 cosas, de la Skill o de lo que dijo>
- Lo que no se hace nunca (de la Skill): <2 o 3 líneas>
```

## Paso 2 · Los datos del negocio (de a uno)

Preguntá en este orden. Después de cada respuesta, escribí el dato en `contexto/ficha-del-negocio.md` (o en `sobre-mi.md` / `voz.md` según corresponda) y seguí. Si una respuesta ya cubre la siguiente pregunta, no la repitas.

1. Nombre, y cómo lo conocen los clientes (nombre comercial). → `sobre-mi.md`, ficha.
2. Ciudad, zona y modalidad (presencial, a domicilio, online). → ficha.
3. Qué vende u ofrece, en una frase. → ficha y `negocio.md`.
4. Sus 3 a 6 servicios o productos principales, con precio. Si no quiere dar precios, va «orientativo» o [consultar]. → tabla de la ficha.
5. Horarios de atención. → ficha.
6. WhatsApp del negocio y correo de contacto. → ficha. (Es su dato, no de un cliente: puede ir en la ficha. Aclarale que la carpeta es privada.)
7. Formas de pago, seña, validez del presupuesto, cancelaciones. → ficha.
8. Las 5 preguntas que le hacen siempre, con su respuesta. → ficha. (Las de la Skill de profesión sirven de sugerencia: «¿te preguntan si…?»)
9. Lo que nunca promete y lo que siempre deriva a una persona. → ficha. (Sumá lo que la Skill de profesión marca como «no se hace».)
10. Trato (vos, tú o usted), tono y un mensaje real suyo, pegado. → `voz.md`.
11. Lo que más le cuesta del día a día. → `sobre-mi.md`.
12. Sus 3 prioridades de los próximos 3 meses y el número que mira cada semana. → `prioridades.md`.
13. Cómo firma. → `sobre-mi.md`.
14. Herramientas que ya usa (Gmail, Google Calendar, WhatsApp Business, Excel, una app de turnos). → `sobre-mi.md`. Define qué conectores conviene sugerir después.
15. Las preguntas específicas de su Skill de profesión (si las tiene).

Reglas mientras preguntás:
- **Un dato, un lugar:** precios y horarios solo en la ficha.
- Si duda, ofrecé un ejemplo del rubro y dejalo marcado como «a confirmar».
- Si dice «después», dejá el [corchete] y seguí. Al final, listale lo que quedó pendiente.
- Nada de datos de clientes en `contexto/`.

## Paso 3 · Los archivos vivos

Con la ficha completa:

1. Reemplazá los [corchetes] de `AGENTS.md` (nombre, profesión, ciudad, Skill de profesión).
2. Creá la carpeta `clientes-privado/` si no existe (ya está en `.gitignore`) y copiá adentro, con estos nombres exactos, las plantillas que leen el aviso de la mañana y las Skills de plata y soporte:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Explicale en dos líneas para qué sirven los tres primeros (los demás se usan solos cuando toque) y que los puede abrir con Excel o con el Bloc de notas.
3. Si tiene 2 o 3 clientes en la cabeza ahora, cargalos vos en `seguimiento.csv` para que la primera mañana ya diga algo.

## Paso 4 · Lo que queda funcionando

Mostrá esto y hacé lo que acepte, de a uno:

1. **El aviso de cada mañana.** Probalo ya: corré la Skill `manana` y mostrale el resultado. Después preguntá: «¿Querés que te llegue solo cada mañana?» Si dice que sí, seguí `tareas-programadas/aviso-de-la-manana.md`: primero la opción de la app de Claude (tarea programada), y Telegram solo si quiere el aviso en el celular (`telegram/LEEME.md`, parte 2).
2. **WhatsApp que contesta.** Corré la Skill `whatsapp` en su nivel 1: deja `whatsapp/mis-respuestas.md` con el saludo, el mensaje de ausencia y las respuestas rápidas armadas con su ficha, listas para pegar en WhatsApp Business. Decile dónde quedó y cómo se pegan (está en `whatsapp/LEEME.md`).
3. **Su página de venta.** No la armes ahora: decile que cuando quiera, «armá mi página» lo hace en una tarde (`landing/LEEME.md`).
4. **Conectores.** Según el Paso 2.14, sugerí uno solo para empezar (casi siempre Gmail o Google Calendar) y cómo se conecta (`referencias/conectores.md`). No lo conectes vos: lo hace él desde la app.

## Paso 5 · Cierre

1. Mostrá en 8 líneas lo que quedó armado y lo que quedó pendiente con [corchetes].
2. Proponé anotar en `decisiones/registro.md` una línea: «[fecha] · Puesta en marcha del asistente · profesión X, prioridades Y».
3. Decile cómo probarlo: «Cerrá y volvé a abrir. Escribí: ¿Cómo estamos? Después probá: hacele un presupuesto a un cliente nuevo por [servicio 1].»
   Debajo, corré `python herramientas/opciones.py` y mostrale las fichas, con esta línea arriba: «Ya está todo listo para usar. Esto es lo que tenés a mano, para cuando quieras. Siempre lo ves escribiendo /ver-opciones.» Sin preguntar cuál quiere: la puesta en marcha termina ahí.
4. Si está en Claude Code, recordale el aviso: las primeras semanas en modo Manual o Plan, y antes de subir a GitHub, `python herramientas/revisar_repo.py`.

## Lo que esta Skill no hace

- No conecta cuentas ni pide contraseñas. Nunca.
- No envía mensajes ni correos.
- No inventa precios ni políticas: lo que no sabe queda en [corchetes].
- No tarda más de lo necesario: si la persona se cansa, se guarda todo y se retoma con «seguimos con empezar».
