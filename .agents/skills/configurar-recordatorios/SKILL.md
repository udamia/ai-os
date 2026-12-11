---
name: configurar-recordatorios
description: Καταχωρίζει τις υπενθυμίσεις για πληρωμές, τηλεφωνήματα και προθεσμίες, ώστε να βγαίνουν στην πρωινή ειδοποίηση ή στο ημερολόγιο του κινητού. Χρησιμοποιείται μόνο όταν γράφουν την εντολή /configurar-recordatorios (στο Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# Οι υπενθυμίσεις σας

1. Ρώτα, μία μία: «Ποιες πληρωμές έχετε κάθε μήνα και ποια μέρα;», «Ποιον πρέπει να πάρετε τηλέφωνο αυτές τις μέρες;», «Τι λήγει φέτος; (ασφάλεια, δίπλωμα, συμβόλαιο, φόροι)». Αν τα έχεις ήδη στον φάκελο, δείξ' τα αντί να ρωτήσεις.
2. Καταχώρισε την καθεμία (σε Mac, `python3`):
   ```
   python herramientas/recordatorios.py agregar "Πληρωμή ενοικίου" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Τηλέφωνο στη Μάρθα" 2026-03-12 --hora 15:00
   ```
   Μένουν στο `clientes-privado/recordatorios.csv`, που είναι μόνο δικό τους και ανοίγει με το Excel.
3. Δείξε τους τη λίστα (`python herramientas/recordatorios.py todos`) και τρέξε `python herramientas/aviso_manana.py`: εκεί τις βλέπουν όπως θα τις βλέπουν κάθε πρωί.
4. Πώς τους φτάνουν:
   - **Κάθε πρωί, με την ειδοποίηση:** το `tareas-programadas/aviso-de-la-manana.md` το κάνει αυτόματο. Με το `/configurar-telegram`, φτάνει στο κινητό.
   - **Σε ακριβή ώρα:** αν έχουν συνδεδεμένο το Google Calendar (`/configurar-correo`), με το ΟΚ τους δημιούργησε το συμβάν με ειδοποίηση. Το κινητό τους ειδοποιεί και με τον υπολογιστή σβηστό.

Από εκείνη τη μέρα αρκεί να το πουν: «θύμισέ μου στις 10 να πληρώσω το ενοίκιο», «το πλήρωσα».
