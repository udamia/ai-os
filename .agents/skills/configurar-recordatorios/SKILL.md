---
name: configurar-recordatorios
description: Въвежда напомнянията за плащания, обаждания и срокове, за да излизат в сутрешното известие или в календара на телефона. Ползва се само когато напишат командата /configurar-recordatorios (в Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# Вашите напомняния

1. Питай едно по едно: „Какви плащания имате всеки месец и на коя дата?“, „На кого трябва да се обадите тези дни?“, „Какво ви изтича тази година? (застраховка, преглед на колата, договор, данъци)“. Ако вече ги имаш в папката, покажи ги, вместо да питаш.
2. Въведи всяко (на Mac `python3`):
   ```
   python herramientas/recordatorios.py agregar "Плащане на наема" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Обаждане на Мария" 2026-03-12 --hora 15:00
   ```
   Пазят се в `clientes-privado/recordatorios.csv`, който е само негов и се отваря с Excel.
3. Покажи му списъка (`python herramientas/recordatorios.py todos`) и изпълни `python herramientas/aviso_manana.py`: там ги вижда така, както ще ги вижда всяка сутрин.
4. Как му стигат:
   - **Всяка сутрин, с известието:** `tareas-programadas/aviso-de-la-manana.md` го прави автоматично. С `/configurar-telegram` стига до телефона.
   - **В точен час:** ако има свързан Google Calendar (`/configurar-correo`), с неговото ОК създай събитието с напомняне. Телефонът го известява и при изключен компютър.

От този ден нататък стига да го каже: „напомни ми на 10-ти да платя наема“, „вече го платих“.
