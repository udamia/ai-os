---
name: configurar-copia
description: Αποθηκεύει ένα ιδιωτικό αντίγραφο αυτού του φακέλου στο GitHub και δείχνει πώς να το φέρουν σε άλλον υπολογιστή. Χρησιμοποιείται μόνο όταν γράφουν την εντολή /configurar-copia (στο Codex, $configurar-copia).
disable-model-invocation: true
---

# Το αντίγραφο ασφαλείας σας

1. Ας δημιουργήσουν τον δωρεάν λογαριασμό τους στο **github.com**, ας εγκαταστήσουν το **GitHub Desktop** (desktop.github.com) και ας μπουν με αυτόν τον λογαριασμό.
2. Τρέξε `python herramientas/revisar_repo.py` (σε Mac, `python3`): πρέπει να πει **ΟΛΑ ΚΑΛΑ**. Ό,τι σημειώσει, φτιάξ' το μαζί τους.
3. Στο GitHub Desktop: **File > Add local repository** > αυτός ο φάκελος. Αν πει ότι δεν είναι ακόμη αποθετήριο, πατούν **create a repository** και επιβεβαιώνουν. Αν ο φάκελος ήταν ήδη ενωμένος με άλλο αποθετήριο (κατέβηκε με git), στο **Repository > Repository settings > Remote** αφαιρούν αυτό που υπάρχει.
4. **Publish repository**, με τσεκαρισμένο το κουτάκι **Keep this code private**.
5. Μπαίνουν στο github.com και βλέπουν τον φάκελό τους με την ετικέτα **Private**.

Τα κλειδιά και το `clientes-privado/` μένουν μόνο στον υπολογιστή τους, εκ κατασκευής. Για να έχουν αντίγραφο και των πελατών τους: μία φορά την εβδομάδα, αντιγράφουν τον φάκελο `clientes-privado` σε ένα USB ή στο προσωπικό τους cloud.

Από εκεί και πέρα, το `/ordenar` αποθηκεύει τη δουλειά της ημέρας. Σε άλλον υπολογιστή: GitHub Desktop > **File > Clone repository**.

Πρόσθεσε `- [x] /configurar-copia` στο `contexto/mis-opciones.md`.
