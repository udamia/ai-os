---
name: configurar-copia
description: Salva una copia privata di questa cartella su GitHub e insegna a portarla su un altro computer. Si usa soltanto quando scrivono il comando /configurar-copia (in Codex, $configurar-copia).
disable-model-invocation: true
---

# La tua copia di sicurezza

1. Che crei il suo account gratis su **github.com**, installi **GitHub Desktop** (desktop.github.com) ed entri con quell'account.
2. Esegui `python herramientas/revisar_repo.py` (su Mac, `python3`): deve dire **TUTTO OK**. Quello che segnala, sistemalo insieme a lei.
3. In GitHub Desktop: **File > Add local repository** > questa cartella. Se dice che non è ancora un repository, che tocchi **create a repository** e confermi. Se la cartella era già unita a un altro repository (scaricata con git), in **Repository > Repository settings > Remote** che tolga quello che compare.
4. **Publish repository**, con la casella **Keep this code private** selezionata.
5. Che entri in github.com e veda la sua cartella con l'etichetta **Private**.

Le chiavi e `clientes-privado/` restano soltanto sul suo computer, per scelta. Per avere una copia anche dei suoi clienti: una volta alla settimana, copiare la cartella `clientes-privado` su una chiavetta USB o sul suo cloud personale.

Da lì in poi, `/ordenar` salva il lavoro del giorno. Su un altro computer: GitHub Desktop > **File > Clone repository**.

Aggiungi `- [x] /configurar-copia` in `contexto/mis-opciones.md`.
