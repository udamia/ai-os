---
name: set-up-reminders
description: Records the reminders for payments, calls and due dates, so they come out in the morning alert or in the phone's calendar. Used only when they type the command /set-up-reminders (in Codex, $set-up-reminders).
disable-model-invocation: true
---

# Your reminders

1. Ask, one at a time: «What payments do you have every month, and on what day?», «Who do you need to call in the next few days?», «What is due or expires this year? (insurance, license, contract, taxes)». If they are already in the folder, show them instead of asking.
2. Record each one (on a Mac, `python3`):
   ```
   python tools/reminders.py agregar "Pay the rent" 2026-03-10 --repite mes --antes 2
   python tools/reminders.py agregar "Call Marta" 2026-03-12 --hora 15:00
   ```
   They are kept in `private-clients/reminders.csv`, which is theirs alone and opens with Excel.
3. Show them the list (`python tools/reminders.py todos`) and run `python tools/morning_alert.py`: there they see them as they will every morning.
4. How they arrive:
   - **Every morning, with the alert:** `scheduled-tasks/morning-alert.md` makes it automatic. With `/set-up-telegram`, it reaches the phone.
   - **At an exact time:** if they have Google Calendar connected (`/set-up-email`), with their OK create the event with an alarm. The phone lets them know even with the computer off.

From that day on, saying it is enough: «remind me to pay the rent on the 10th», «I already paid it».
