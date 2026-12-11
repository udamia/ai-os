---
name: actualizar-mi-cerebro
description: Trae la última versión de esta carpeta sin tocar la información de la persona. Usala cuando digan «actualizá mi cerebro», «traé la última versión de la carpeta» o escriban /actualizar-mi-cerebro.
---

# Actualizar mi cerebro

1. Corré `python herramientas/actualizar.py` (en Mac, `python3`). Solo mira y muestra qué traería.
2. Contáselo en tres líneas: qué se suma, qué se renueva y que su información queda intacta (contexto, clientes, decisiones, memoria, trabajos, respuestas de WhatsApp y claves).
3. Con su OK, `python herramientas/actualizar.py --hacer`. Guarda copia de todo lo que reemplaza.
4. Corré `python herramientas/revisar_repo.py`: tiene que decir **TODO BIEN**.
5. Pedile que cierre y vuelva a abrir Claude en esta carpeta.

Si hay archivos que ella adaptó, quedan los suyos. La versión de la carpeta está en `archivo/copias-de-la-carpeta/<fecha>/para-mirar/`: mirá las dos y, si hay algo que le sirva, proponé sumarlo a la suya, con su OK. `AGENTS.md` siempre es de este grupo.

Para dejar todo como estaba antes: `python herramientas/actualizar.py --volver`.
