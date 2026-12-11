---
name: manana
description: L'avviso del mattino, cosa devi fare oggi. Usala quando dicono «come siamo messi?», «cosa c'è oggi», «iniziamo», «l'avviso del mattino», o quando la fa partire un'attività programmata. Raccoglie pagamenti e scadenze, follow-up dei clienti, attività e, se ci sono connettori, e-mail senza risposta e il calendario di oggi. Lascia il dettaglio in trabajos/ e, se è configurato, manda un messaggio breve su Telegram.
---

# L'avviso del mattino

Obiettivo: in 2 minuti sai cosa conta oggi, senza aprire cinque cose. Prima l'urgente. Ai clienti non si manda niente: si prepara e basta.

## Passo 1 · Quello che c'è già nella cartella (sempre)

Esegui:

```
python herramientas/aviso_manana.py
```

(Su Mac, `python3`.) Legge `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` e `clientes-privado/tareas.md`, e prepara:

- 🔴 Scaduti: pagamenti con data passata e stato pendiente.
- 🟡 In scadenza oggi o domani.
- 📞 Follow-up con `fecha_proximo` oggi o prima.
- ☐ Attività aperte che scadono questa settimana.
- ⏰ Promemoria di oggi, se ne ha inserito qualcuno (`/configurar-recordatorios`).

Se manca uno dei tre file, lo script lo dice: copia il modello da `plantillas/` con il nome che mostra (è nella Skill `empezar`, Passo 3). Non inventare dati per riempire il vuoto.

## Passo 2 · Quello che arriva da fuori (solo se ci sono connettori)

Se nella sessione sono collegati Gmail o Google Calendar (o i loro equivalenti), aggiungi:

- **E-mail delle ultime 24 h che chiedono una risposta** e non ce l'hanno: mittente (solo il nome), oggetto e cosa chiede, in una riga ciascuna. Segna [URGENTE] se c'è una data o rabbia. Non aprire le e-mail promozionali.
- **Il calendario di oggi:** ora, con chi e cosa preparare (cerca le ultime e-mail con quella persona se serve).
- **Messaggi di WhatsApp:** da qui non si leggono. Se usi WhatsApp Business, la cartella `whatsapp/` ha le risposte pronte; l'avviso ti ricorda solo di guardare.

Se non ci sono connettori, non ripeterlo ogni giorno: una sola volta, proponi di collegare Gmail (`referencias/conectores.md`).

## Passo 3 · Il resoconto

Formato fisso, nella chat e salvato in `trabajos/manana-AAAA-MM-GG.md`:

```
☀️ Oggi, [giorno] [data]

Prima di tutto:
1. [la cosa più urgente, con il passo successivo sulla stessa riga]
2. ...
3. ...

💰 Pagamenti: [N scaduti · N in scadenza oggi] (dettaglio sotto)
📞 Follow-up: [N per oggi]
☐ Attività: [N aperte questa settimana]
📧 E-mail senza risposta: [N, oppure «nessun connettore»]
📅 Calendario: [N appuntamenti, il primo alle HH:MM]

Bozze pronte da rivedere: [N, in trabajos/borradores/]
```

In fondo, sempre, la riga che porta lo script: «Scrivi /ver-opciones per vedere tutto quello che puoi aggiungere.»

Sotto, il dettaglio per blocco, una riga per voce. Al massimo 25 righe in tutto: se sono di più, raggruppa («e altri 6 pagamenti sotto [importo]»).

## Passo 4 · Quello che prepari senza che te lo chiedano

Per le 3 voci più urgenti, lascia la bozza pronta in `trabajos/borradores/AAAA-MM-GG-<cliente>.md`:

- Pagamento scaduto: un sollecito breve e cordiale, con l'importo e il metodo di pagamento della scheda (`plantillas/tareas.md` ha il testo di esempio).
- Follow-up: il messaggio del passo successivo che dice `seguimiento.csv`.
- E-mail urgente: una risposta breve con il tuo tono (`contexto/voz.md`).

Sempre bozza. Da qui non si invia mai niente.

## Passo 5 · Il messaggio sul telefono (facoltativo)

Se il bot degli avvisi è configurato (`telegram/LEEME.md`, parte 2), manda il riassunto breve, senza nomi dei clienti:

```
python herramientas/aviso_manana.py --telegram
```

Manda solo i numeri e «il dettaglio è in trabajos/manana-<fecha>.md». Se vuoi i nomi sul telefono, aggiungi `--con-nombres` (decisione tua: resta nel tuo Telegram).

## Regole

- Solo lettura su e-mail, calendario e file. Si scrivono solo il resoconto e le bozze in `trabajos/`.
- Dati dei clienti: si leggono da `clientes-privado/` e restano lì e in `trabajos/`, che è anche tuo. Su Telegram, solo numeri salvo che tu chieda `--con-nombres`.
- Se un numero non torna (un pagamento che risulta pagato e scaduto insieme), dillo; non sistemarlo da solo.
- Se la fa partire un'attività programmata, non fare domande: con quello che c'è, il resoconto esce lo stesso e il dubbio si segna «[da controllare]».
