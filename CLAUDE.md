@AGENTS.md

## Μόνο για το Claude Code

- Οι Skills βρίσκονται στο `.claude/skills/` και οι υποπράκτορες στο `.claude/agents/`. Οι ίδιες Skills είναι αντιγραμμένες στο `.agents/skills/` για το Codex: αν αλλάξεις κάποια, τρέξε `python herramientas/sincronizar_skills.py` για να μείνουν ίδιες.
- Αν το `contexto/ficha-del-negocio.md` έχει ακόμη [αγκύλες], ξεκίνα με `/empezar`.
- Τις πρώτες εβδομάδες δούλευε σε λειτουργία Manual ή Plan: ρώτα με πριν αλλάξεις αρχεία ή τρέξεις εντολές.
- Πριν από ένα commit, τρέξε το `herramientas/revisar_repo.py` με Python (σε Mac, `python3`) και δείξε μου το αποτέλεσμα. Αν λείπει η Python, πες μου και καθοδήγησέ με να την εγκαταστήσω από το python.org.
- Ό,τι πρέπει να τρέχει σε σταθερή ώρα: πρώτα μια δοκιμή με το χέρι, μετά μια προγραμματισμένη εργασία (`tareas-programadas/LEEME.md`). Μην το αφήσεις ποτέ να τρέχει μόνο του πριν διαβάσω την πρώτη εκτέλεση.
