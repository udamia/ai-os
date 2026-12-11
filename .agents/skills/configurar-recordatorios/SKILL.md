---
name: configurar-recordatorios
description: Enregistre les rappels de paiements, d'appels et d'échéances, pour qu'ils sortent dans le point du matin ou dans l'agenda du téléphone. S'utilise uniquement quand on tape la commande /configurar-recordatorios (dans Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# Vos rappels

1. Demande, une par une : « Quels paiements avez-vous tous les mois, et quel jour ? », « Qui devez-vous appeler ces jours-ci ? », « Qu'est-ce qui arrive à échéance cette année ? (assurance, contrôle technique, contrat, impôts) ». Si tu les as déjà dans le dossier, montre-les au lieu de demander.
2. Enregistre chacun (sur Mac, `python3`) :
   ```
   python herramientas/recordatorios.py agregar "Payer le loyer" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Appeler Marta" 2026-03-12 --hora 15:00
   ```
   Ils restent dans `clientes-privado/recordatorios.csv`, qui n'est qu'à elle et s'ouvre avec Excel.
3. Montre-lui la liste (`python herramientas/recordatorios.py todos`) et lance `python herramientas/aviso_manana.py` : elle les voit comme elle les verra chaque matin.
4. Comment ils lui arrivent :
   - **Chaque matin, avec le point :** `tareas-programadas/aviso-de-la-manana.md` le rend automatique. Avec `/configurar-telegram`, il arrive sur le téléphone.
   - **À une heure précise :** si elle a connecté Google Agenda (`/configurar-correo`), avec son OK crée l'événement avec une alarme. Le téléphone la prévient même ordinateur éteint.

À partir de ce jour, il suffit de le dire : « rappelle-moi le 10 de payer le loyer », « c'est payé ».
