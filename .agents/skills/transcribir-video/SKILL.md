---
name: transcribir-video
description: Pasa a texto un video o un audio (una reunión grabada, una nota de voz, un video de referencia, un testimonio) para resumirlo, sacarle el guion o traducirlo. Usala cuando pasen un archivo de audio o video y pidan «transcribí esto», «¿qué dice?», «sacale el guion», «resumí la reunión», «traducí este video». Usa Whisper en tu computadora si está instalado; si no, te guía para instalarlo o para usar la transcripción de la app.
---

# Transcribir un video o un audio

El asistente no escucha audio por sí solo: lo pasa a texto un programa de reconocimiento de voz y después trabaja con el texto.

## Paso 1 · El archivo

- Un archivo en tu computadora (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): dale la ruta.
- Una nota de voz de WhatsApp: exportala al celular o a la computadora (compartir → guardar).
- Un video de internet: si es tuyo o público, se baja con `yt-dlp` (pedile al asistente que lo instale: `pip install yt-dlp`); nunca con tu sesión de una red social.
- Una reunión por videollamada: casi todas las apps (Meet, Zoom, Teams) ya transcriben solas; esa transcripción se pega acá y se saltea el Paso 2.

## Paso 2 · Transcribir

**Opción A · Whisper en tu computadora (gratis, privado, una sola vez de instalación):**

```
pip install faster-whisper
```

y el asistente escribe `herramientas/transcribir.py` en tu carpeta (20 líneas: abre el archivo, elige el modelo `small` o `medium`, idioma, y escribe el texto con marcas de tiempo). Lee audio y video directo. La primera vez baja el modelo (unos minutos).

- **El idioma real del audio, siempre.** Con otro idioma, el programa traduce o se confunde.
- `small` alcanza para saber qué dice; `medium` para un guion que se va a reusar o si hay música fuerte o varias voces (es 3 veces más lento).
- Tiempos orientativos: unos 20 segundos por minuto de audio con `small` en una computadora común.

**Opción B · Sin instalar nada:** la app de notas de tu teléfono o la grabadora de tu computadora suelen transcribir; también el dictado del sistema. Pegá el texto.

**Opción C · Un servicio online:** sube el archivo a un tercero; no lo uses con reuniones con datos de clientes.

## Paso 3 · Limpiar antes de usar

El reconocimiento se equivoca con nombres, marcas y voseo. Se corrige antes de mostrar:

- Nombres propios y marcas (compará con lo que sabés del tema).
- Palabras mal oídas o pegadas.
- El voseo sale sin tilde («toca», «haces»): si la persona vosea, va «tocá», «hacés». En el mismo texto no se mezclan voseo y tuteo.
- Lo que no es obvio no se adivina: queda como salió, con `[?]`.
- Con marcas de tiempo, juntá los tramos cortados a mitad de frase.
- Frases que el programa inventa sobre música o silencio («gracias por ver el video»): afuera.

## Paso 4 · Trabajar con el texto

- **Reunión:** `resumen-de-reunion` → acta con decisiones y tareas (`plantillas/acta-de-reunion.md`).
- **Video de referencia:** `viralidad` (desarme) o `guiones-y-copys` (molde).
- **Traducir:** primero se transcribe en el idioma original y se limpia; después se traduce el texto. Nunca se le pide al programa el idioma de destino. Al español, según el mercado: voseo, tuteo neutro o castellano de España.
- **Nota de voz con un pedido:** se contesta el pedido, no se muestra la transcripción entera.

## Paso 5 · Entregar

- Corto (un video de un minuto): el texto limpio, directo.
- Largo (más de una página): a `trabajos/transcripciones/AAAA-MM-DD-<tema>.txt`, y en el chat la conclusión y las primeras líneas.
- Si el audio trae datos de clientes (una reunión con nombres y montos): el archivo va a `clientes-privado/` y no sale por Telegram ni por correo.
