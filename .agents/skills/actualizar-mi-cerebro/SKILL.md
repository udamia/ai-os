---
name: actualizar-mi-cerebro
description: Porta l'ultima versione di questa cartella senza toccare le informazioni della persona. Usala quando dicono «aggiorna il mio cervello», «scarica l'ultima versione della cartella» o scrivono /actualizar-mi-cerebro.
---

# Aggiornare il mio cervello

1. Esegui `python herramientas/actualizar.py` (su Mac, `python3`). Guarda soltanto e mostra cosa porterebbe.
2. Raccontaglielo in tre righe: cosa si aggiunge, cosa si rinnova e che le sue informazioni restano intatte (contesto, clienti, decisioni, memoria, lavori, risposte di WhatsApp e chiavi).
3. Con il suo OK, `python herramientas/actualizar.py --hacer`. Conserva una copia di tutto quello che sostituisce.
4. Esegui `python herramientas/revisar_repo.py`: deve dire **TUTTO OK**.
5. Chiedile di chiudere e riaprire Claude in questa cartella.

Se ci sono file che lei ha adattato, restano i suoi. La versione della cartella è in `archivo/copias-de-la-carpeta/<data>/para-mirar/`: guarda tutte e due e, se c'è qualcosa che le serve, proponi di aggiungerlo alla sua, con il suo OK. `AGENTS.md` fa sempre parte di questo gruppo.

Per rimettere tutto com'era prima: `python herramientas/actualizar.py --volver`.
