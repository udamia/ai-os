# Agente 16 · El aviso de cada mañana

Para cualquier profesional o negocio · **Forma:** Despertador · **App y plan mínimo:** Claude Code (la app de Claude, pestaña Code) sobre tu carpeta; Gmail y Calendar opcionales

## La ficha

| | |
|---|---|
| Qué mira | Tus cobros y vencimientos, tus seguimientos de clientes y tus tareas (en `clientes-privado/`); si hay conectores, los correos sin contestar y la agenda de hoy. |
| Nunca | envía, borra ni cambia la agenda. |
| Dónde te deja el resultado | `trabajos/manana-<fecha>.md`, los borradores en `trabajos/borradores/`, y un aviso corto en Telegram si lo configuraste. |
| Cuándo te pide el OK | Antes de enviar cualquier borrador. |

## La orden (ya está lista: es la Skill `manana`)

```
De lunes a viernes a las 7:30, hacé esto: usá la Skill manana. Corré python herramientas/aviso_manana.py (en Mac, python3), sumá los correos sin contestar y la agenda de hoy si tengo conectores, guardá el informe en trabajos/ y dejá en trabajos/borradores/ los 3 borradores más urgentes. No envíes nada, no borres nada y no cambies la agenda. Si está configurado el bot de avisos, corré python herramientas/aviso_manana.py --telegram al final.
```

## Dónde lo programás

En la app de Claude, pestaña **Code**, con tu carpeta abierta: **Scheduled > New task > Set up manually**, y en las opciones avanzadas, **solo en esta computadora** (necesita tu carpeta). El paso a paso y las alternativas (sin Claude, en la nube) están en `tareas-programadas/aviso-de-la-manana.md`.

**Primero, una prueba a mano:** escribí «¿Cómo estamos?». Si el resultado te sirve tres días, recién ahí lo programás.

Vas a recibir: a las 7:30, lo primero que tenés que hacer hoy, en 10 renglones, con los borradores listos.
