---
name: configurar-recordatorios
description: Deja cargados los recordatorios de pagos, llamadas y vencimientos, para que salgan en el aviso de la mañana o en el calendario del celular. Se usa solamente cuando escriben el comando /configurar-recordatorios (en Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# Tus recordatorios

1. Preguntá, de a una: «¿Qué pagos tenés todos los meses y qué día?», «¿A quién tenés que llamar en estos días?», «¿Qué se te vence este año? (seguro, licencia, contrato, impuestos)». Si ya los tenés en la carpeta, mostralos en vez de preguntar.
2. Cargá cada uno (en Mac, `python3`):
   ```
   python herramientas/recordatorios.py agregar "Pagar el alquiler" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Llamar a Marta" 2026-03-12 --hora 15:00
   ```
   Quedan en `clientes-privado/recordatorios.csv`, que es solo suyo y se abre con Excel.
3. Mostrale la lista (`python herramientas/recordatorios.py todos`) y corré `python herramientas/aviso_manana.py`: ahí los ve como los va a ver cada mañana.
4. Cómo le llegan:
   - **Cada mañana, con el aviso:** `tareas-programadas/aviso-de-la-manana.md` lo deja automático. Con `/configurar-telegram`, llega al celular.
   - **A una hora exacta:** si tiene Google Calendar conectado (`/configurar-correo`), con su OK creá el evento con alarma. El celular le avisa también con la computadora apagada.

Desde ese día alcanza con decirlo: «recordame el 10 pagar el alquiler», «ya lo pagué».
