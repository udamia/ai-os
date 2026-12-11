---
name: configurar-telegram
description: Collega Telegram con questo Secondo Cervello per parlargli dal telefono e ricevere avvisi. Fa l'installazione insieme alla persona, un passo alla volta. Si usa soltanto quando scrivono il comando /configurar-telegram (in Codex, $configurar-telegram). Nominare Telegram in una conversazione non la attiva.
disable-model-invocation: true
---

# Il tuo assistente, su Telegram

Alla fine, la persona scrive al suo bot da dove si trova («chi mi deve dei soldi?», «prepara un preventivo per Marta») e le risponde questo stesso cervello, con i suoi file e le sue regole.

**Come funziona, per raccontarglielo:** sul computer resta aperta una finestra che risponde su Telegram. Lascia il computer acceso: è da lì che lavora il tuo assistente. È una funzione di Claude Code che si chiama «canali», inclusa nel suo piano; Anthropic la offre in anteprima e la migliora di continuo. Guida ufficiale: https://code.claude.com/docs/en/channels

**Come lavori:** un passo per messaggio. Tu fai la parte del computer; lei, quella del telefono. Prima di installare qualcosa, dille cos'è in una riga e aspetta il suo OK. Inizia sempre da `python telegram/conectar.py --revisar` (su Mac, `python3`): dice cosa è pronto e qual è il passo successivo. Se ci sono già passi fatti, prosegui da lì.

## Passo 1 · Il bot (sul telefono)

1. Aprire Telegram e cercare **@BotFather** (quello con la spunta blu).
2. Scrivergli `/newbot`. Chiede un nome («Assistente di Marta») e un nome utente che finisce in `bot` (`assistente_marta_bot`; se è occupato, un altro).
3. BotFather risponde con una **chiave**: numeri, due punti e lettere. È soltanto sua. Che la lasci lì: la usa nel Passo 3.

## Passo 2 · I programmi (li installi tu)

Secondo quello che manca in `--revisar`:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code nel terminale | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (unisce Telegram e Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Poi, il plugin ufficiale di Telegram (può richiedere qualche minuto):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Se una finestra appena aperta dice che non trova `claude`, usa il percorso completo: `~/.local/bin/claude`.

## Passo 3 · Salvare la chiave

Esegui `python telegram/conectar.py --abrir-llave`. Si apre una finestra: lì incolla la chiave e preme Invio. Non si vede mentre la incolla. Il programma controlla che sia valida e la salva sul suo computer.

Se la incolla nella chat, accompagnala a chiederne un'altra (in BotFather, `/revoke`): così quella valida ce l'ha soltanto lei.

## Passo 4 · Abbinare

1. Esegui `python telegram/conectar.py --abrir`. Si apre la finestra del suo assistente. La prima volta può chiederle di accedere con il suo account di Claude e di confermare che si fida della cartella: che dica di sì.
2. Dal telefono, che scriva «ciao» al suo bot. Il bot risponde con un codice.
3. In **quella finestra**, che scriva `/telegram:access pair` e il codice.
4. E poi: `/telegram:access policy allowlist`. Così il bot risponde soltanto a lei.

## Passo 5 · Gli avvisi e il collegamento sul Desktop

1. `python telegram/conectar.py --vincular`: gli avvisi (quello del mattino, quelli delle attività che finiscono) escono dallo stesso bot.
2. `python telegram/avisar.py "Ciao, sono il tuo cervello"`: deve arrivarle.
3. `python telegram/conectar.py --acceso`: lascia sul Desktop «Il mio assistente su Telegram». Doppio clic ed è in ascolto.
4. Perché risponda tutto il giorno: che il computer non vada in sospensione mentre è collegato alla corrente (Windows: **Impostazioni > Sistema > Alimentazione**; Mac: **Impostazioni di Sistema > Batteria** o **Energia**).

## Passo 6 · La prima conversazione

Che provi dal telefono, in quest'ordine: «Come andiamo?» · «Cosa posso chiederti da qui?» · un preventivo vero. Quando l'assistente ha bisogno di un permesso per qualcosa, su Telegram le arrivano i pulsanti per dire sì o no.

Chiedile una cosa sola: «Vuoi che su Telegram ti nomini i tuoi clienti, o preferisci che ti dica solo le quantità?». Salva la risposta in `contexto/telegram.md` (`Nomi dei clienti: sì` o `no`). Se dice di sì, aggiungi con il suo OK questa riga alla fine delle regole di `AGENTS.md`: «Su Telegram, nella mia chat privata con il bot, puoi nominare i miei clienti; telefoni, documenti e dati sulla salute, no».

Come risponde dal telefono: Skill `atender-telegram`.

Chiudi con `python telegram/conectar.py --revisar`: tutto in ✅. Annota in `decisiones/registro.md`: «[data] · Telegram collegato».

## Se qualcosa non risponde

- Il bot non risponde: la finestra deve essere aperta. Doppio clic sul collegamento del Desktop.
- Dice che un altro programma legge il bot (409): è rimasta aperta un'altra finestra. Chiuderle tutte e aprirne una.
- Ha cambiato chiave: `--abrir-llave` di nuovo.
- Tutto in ✅ e resta in silenzio: chiudere la finestra, riaprirla e guardare la prima riga che scrive.
