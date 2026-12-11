---
name: configurar-instagram
description: Conecta la cuenta profesional de Instagram por la API oficial de Meta y publica fotos, carruseles y reels después de mostrar cómo quedan, con el calendario de la semana. También enseña el camino sin conectar nada, con Meta Business Suite. Se usa solamente cuando escriben el comando /configurar-instagram (en Codex, $configurar-instagram). Mencionar Instagram en una charla no la activa.
disable-model-invocation: true
---

# Tu Instagram, con tu asistente

Al terminar, la persona dice «publicá la foto del trabajo de hoy», ve cómo queda y, con su sí, sale en su cuenta.

**Cómo trabajás:** un paso por mensaje, esperando su «listo». Empezá por `python instagram/publicar.py --revisar` (en Mac, `python3`): si ya está conectada, andá directo a «Publicar».

Contale en una línea cada camino y seguí con el que diga:
- **Con Meta Business Suite:** vos armás la publicación y ella la sube o la deja con día y hora. Unos minutos.
- **Conectado:** vos la armás, se la mostrás y, con su sí, la subís. Un rato, una sola vez.

## Con Meta Business Suite

1. En la computadora, que entre a https://business.facebook.com con la cuenta de Facebook o Instagram de su negocio.
2. Vos dejás las fotos y el texto en `trabajos/instagram/`, listos para copiar (Skill `contenido-organico`).
3. **Planificador > Crear publicación**: elige Instagram, sube las fotos, pega el texto y elige **Publicar** o **Programar** con día y hora.

## Conectado

### Paso 1 · Su cuenta
En Instagram: **Configuración > Tipo de cuenta y herramientas > Cambiar a cuenta profesional** (Empresa o Creador, es gratis). Y que la cuenta sea **pública**.

### Paso 2 · Su aplicación de Meta
Si no la tiene, seguí `/configurar-meta` con la parte de Instagram y volvé. Para publicar en su propia cuenta alcanza con esa aplicación, sin pasar por la revisión de Meta.

### Paso 3 · La llave
1. En https://developers.facebook.com/apps, su aplicación > **Instagram > API setup with Instagram login** > **Generate token** al lado de su cuenta > inicia sesión > acepta los permisos > copia la llave.
2. Corré `python instagram/publicar.py --abrir-llave`: se abre una ventana, la pega y toca Enter. Queda guardada en su computadora, solo para ella. Desde ahí se renueva sola cada vez que publica; si pasa dos meses sin publicar, genera otra con este mismo paso.
3. `python instagram/publicar.py --revisar` muestra el nombre de su cuenta.

Si la llave aparece en el chat, que genere otra: así la que vale la tiene solamente ella.

## Publicar (siempre en este orden)

1. Armá el texto con la Skill `contenido-organico`, con la voz de la ficha, y guardalo en `trabajos/instagram/texto.txt`.
2. Las fotos: las suyas primero. Verticales de 1080 × 1350 o cuadradas de 1080 × 1080. Si una imagen o un video se hizo con IA, sumá `--ia`: Instagram lo muestra en la publicación.
3. `python instagram/publicar.py preparar <foto o fotos o video> --texto trabajos/instagram/texto.txt`. Se abre la vista previa.
4. Preguntá: «¿La publico así?». Si cambia algo, corregís y volvés a preparar.
5. **Solo con un sí a esa vista previa:** `python instagram/publicar.py publicar "<carpeta>" --ok <código>`. Un sí vale para esa publicación. Si algo cambió después, el programa pide mirarla otra vez.
6. Pasale el enlace. La primera vez, que abra su perfil desde otro celular y la vea publicada.

Para la primera vez, `ensayar "<carpeta>"` manda todo a Instagram y frena justo antes de publicar.

## El calendario de la semana

«Armá el contenido de la semana»: la Skill `contenido-organico` llena `plantillas/contenido-semanal.md` en `trabajos/contenido/`. Cada día, el aviso de la mañana puede traer la pieza del día: se la mostrás y, con su sí, sale. Lo publicado queda en `trabajos/instagram/registro.csv`.

## Mensajes y comentarios

Las respuestas las arma la Skill `comentarios-y-dms`. Para que Instagram y Messenger contesten solos un primer mensaje: **Meta Business Suite > Bandeja de entrada > Automatizaciones** (guía oficial: https://www.facebook.com/business/help/318238182723007).

Guía oficial de publicación: https://developers.facebook.com/documentation/instagram-platform/content-publishing
