---
name: aprender
description: Le lezioni della sessione. Ripassa la conversazione cercando errori, cose che hanno funzionato solo dopo vari tentativi e correzioni del titolare; scrive ognuna come lezione con il suo segnale («stai per fare X → fermati»), le numera e le salva in memoria/lecciones.md aggiungendo, rafforzando quella che c'è già o sostituendola. Usala quando dicono «impara», «cosa abbiamo imparato?», «tira fuori le lezioni», «che non succeda più», «annota l'errore», dopo qualcosa che è andato storto e prima di «riordina» (ordenar). È la versione completa di lecciones-del-dia.
---

# Imparare: ogni errore si paga una volta sola

Ogni errore diventa una lezione con il suo avviso: «quando stai per fare questo, leggi prima questo». È uno dei tre meccanismi che tengono vivo il cervello (riordinare, imparare, potare: `memoria-y-skills`).

## AP1 · Cercare i candidati

Ripassa la conversazione e annota:

- Un errore dell'assistente: un dato sbagliato, una regola non applicata, un comando fallito per un motivo evitabile.
- Una correzione del titolare («no, non così», «te l'avevo detto che…»).
- Qualcosa che ha funzionato solo dopo vari tentativi.
- Un errore del titolare che l'assistente avrebbe potuto evitare avvisando o fermandosi.

**Conta solo se un assistente futuro, leggendola, farebbe qualcosa di diverso.** Quello che una regola scritta dice già, e che semplicemente non è stato letto, non è una lezione nuova: è una ripetizione di quella che c'è (AP3).

## AP2 · Scrivere e mostrare

Ogni candidato con un numero e quattro righe:

```
L<n> · <tema in poche parole>
Cosa è successo: <fatto, con data>
Perché: <la causa, non il sintomo>
Come evitarlo: <la regola>
Segnale: <stai per fare X → fermati e Y>
Va a: <lezione nuova | rafforza L<m> | sostituisce L<m> | regola in AGENTS.md | una Skill>
```

**Cosa si salva da solo e cosa si chiede:**
- Le lezioni che rendono il sistema più rapido (meno passaggi per il titolare, meno domande ripetute, meno blocchi) **si salvano senza chiedere** e si mostrano alla fine: «se una è sbagliata, dimmi quale e la tolgo».
- Le lezioni che aggiungono un passaggio al titolare o toccano una regola fissa di `AGENTS.md` **si mostrano prima** e si scrivono solo se il titolare conferma: «Quali salvo? Va bene anche nessuna.» Quello che non si conferma non si scrive.

## AP3 · Cercare prima di scrivere

Grep su `memoria/lecciones.md` con il tema.

- **Non ce n'è una simile → AGGIUNGERE:** la lezione nel formato qui sotto.
- **Ce n'è una che dice lo stesso → RAFFORZARE:** aggiungi il caso con la sua data e alza il contatore delle volte.
- **Ce n'è una che dice il contrario → SOSTITUIRE:** quella vecchia si segna «SOSTITUITA da L<n> il <data>». Non si cancella niente.
- Se è la regola di un processo, va anche dentro la Skill di quel processo, nel passo in cui si usa.

Formato in `memoria/lecciones.md`:

```
### L<n> · <tema> · <data> · volte: 1
Segnale: Se stai per <X>, fermati e <Y>.
Perché: <cosa è successo e quando>.
Come: <l'azione concreta>.
```

## AP4 · La scala

| Volte che è servito dirlo | Cosa si fa |
|---|---|
| 1 | Lezione in `memoria/lecciones.md` |
| 2 | `volte: 2` e **si propone una riga per `AGENTS.md`** (si modifica con l'OK del titolare) |
| 3 | `volte: 3` e **si propone una guardia**: un controllo in uno script, un passo obbligatorio nella Skill o un promemoria automatico. Una regola che va ripetuta tre volte non si sistema scrivendola meglio |

## AP5 · Tetto

`memoria/lecciones.md` non supera circa 60 lezioni vive. Quando ci si avvicina, prima di aggiungere: le lezioni che uno script fa già rispettare passano alla sezione «Già automatiche»; due con la stessa causa si uniscono; quelle che non si sono ripetute in 90 giorni passano a «Storico». Lo fa la potatura (`memoria-y-skills`), con l'OK del titolare.

## AP6 · Chiusura

```
🧠 Lezioni <data>
Salvate: L<n> nuova · L<m> rafforza L<k> (2ª volta)
Non salvate: L<j>
Da decidere: <riga proposta per AGENTS.md o guardia, se c'è>
```

Questa Skill non fa il backup (commit): lo fa `ordenar`. Se vanno insieme, prima `aprender` e poi `ordenar`.

## Regole

- Non si dà la colpa a nessuno: la lezione serve perché il sistema non lo ripeta.
- Niente dati dei clienti né password in una lezione.
- Date assolute (15/03/2026), mai «ieri».
- Una lezione è un segnale, non un paragrafo: se non sta in 4 righe, chiede una guardia, non più testo.
