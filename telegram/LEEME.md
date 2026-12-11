# Telegram: parlare con il tuo cervello dal telefono

Per farlo con il tuo assistente accanto, un passo alla volta, scrivi `/configurar-telegram`.

Ci sono due modi. Inizia dal primo.

| | A cosa serve | Cosa serve |
|---|---|---|
| **1 · Il canale di Claude Code** | Scrivi al bot e il tuo cervello risponde, con i tuoi file e le tue regole | Un piano di Claude a pagamento, Claude Code aperto con il canale e il computer acceso |
| **2 · L'avviso** (`avisar.py`) | Un'attività programmata ti manda un messaggio quando finisce: «Riassunto pronto» | Python sul computer e **un altro bot**, solo per gli avvisi, con il suo token nel tuo `.env` |

---

## 1 · Il canale di Claude Code (in prova)

**Passo 1 · Crea il bot.** Su Telegram cerca **@BotFather** (con la spunta blu), scrivi `/newbot`, scegli un nome e un nome utente che finisca in `bot`. Ti dà un **token**: chi ce l'ha controlla il tuo bot. Non incollarlo in nessuna chat e in nessun punto di questo repository.

**Passo 2 · Installa il canale.** Ti serve Bun installato (chiedi a Claude Code: «Installa Bun sul mio computer e spiegami cos'è»). Poi, dentro Claude Code:

```
/plugin install telegram@claude-plugins-official
```

Se dice «Run /reload-plugins to apply», scrivi `/reload-plugins`.

**Passo 3 · Dagli il token.**

```
/telegram:configure <il-tuo-token>
```

Il token viene salvato sul tuo computer, fuori da questa cartella.

**Passo 4 · Apri Claude Code con il canale.** Esci con `/exit` e, nel terminale, dentro la tua cartella:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Passo 5 · Abbina il tuo Telegram.** Scrivi qualsiasi cosa al tuo bot. Ti risponde con un codice. In Claude Code:

```
/telegram:access pair <codice>
```

**Passo 6 · Chiudi la porta.** Così risponde solo a te:

```
/telegram:access policy allowlist
```

**Tieni presente:**

- I messaggi arrivano solo **mentre quella sessione è aperta** e il computer è acceso.
- Chi è nella allowlist può approvare o negare permessi: solo tu (o qualcuno di cui ti fidi molto).
- Se il bot non risponde, ti sei dimenticato di aprirlo con `--channels`.
- Se il token è finito in giro: in @BotFather, `/token` te ne dà uno nuovo e quello vecchio smette di funzionare.

---

## 2 · L'avviso sul telefono (`avisar.py`)

Permette a un'attività che gira sul tuo computer di avvisarti quando finisce.

1. **Crea un bot nuovo solo per gli avvisi** con @BotFather (come nel passo 1 qui sopra). Se usi lo stesso bot del canale, Telegram non lascia leggere a tutti e due nello stesso momento.
2. **Apri tu il terminale** (non chiederlo a Claude Code: così il token non passa mai da nessuna chat), entra nella tua cartella con `cd` e scrivi:

```
python telegram/avisar.py --configurar
```

   (Su Mac, `python3`.) Incolla il token quando te lo chiede (resta nascosto mentre lo incolli), scrivi «ciao» al bot nuovo da Telegram e premi Invio. Il programma salva il token e il numero della tua chat nel file `.env`, che non si carica su GitHub.
3. Provalo senza mandare niente: `python telegram/avisar.py --ver "Ciao, sono il tuo cervello"`.
4. Mandalo davvero: `python telegram/avisar.py "Ciao, sono il tuo cervello"`.

Se dice che non trova Python, installalo da python.org (su Windows, spunta «Add python.exe to PATH»).

**L'avviso del mattino** lo usa già: `python herramientas/aviso_manana.py --telegram` manda i numeri del giorno (senza nomi dei clienti) quando questo bot è configurato.

In un'attività programmata, aggiungi alla fine dell'istruzione: «Quando finisci, esegui `python telegram/avisar.py "<riassunto in una riga>"`».

**Cosa non passa mai da Telegram:** chiavi, password, dati dei clienti. L'avviso dice «fatto, è in trabajos/», non il contenuto.
