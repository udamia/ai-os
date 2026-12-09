# Connettori, telefono e attività programmate: cosa conviene oggi

Verificato con la documentazione ufficiale il 30/11/2026. Le app cambiano: se un nome non torna, cerca quello più simile.

## 1 · Connettori (perché l'assistente veda le tue cose)

Un connettore dà all'assistente l'accesso a una delle tue app (leggere le e-mail, il calendario, i file) con il tuo permesso e il tuo utente. Si collegano dall'app di Claude: **Impostazioni > Connettori** (oppure dal catalogo su claude.com/connectors). Una volta collegati al tuo account, possono usarli la chat, Claude Code e le attività programmate nel cloud.

| Connettore | A cosa serve in questo cervello | Quando conviene |
|---|---|---|
| **Gmail** | L'avviso del mattino (e-mail senza risposta), la casella di assistenza (bozze), il follow-up dei clienti | Il primo da aggiungere, quasi sempre |
| **Google Calendar** | Il calendario di oggi e di domani nell'avviso, preparare riunioni, confermare appuntamenti | Se i tuoi appuntamenti stanno in Calendar |
| **Google Drive** | Leggere i fogli di prezzi o clienti che hai già, salvare le versioni finali | Se i tuoi fogli sono in Drive o Sheets |
| **Notion** | Se tieni già lì le tue attività o i tuoi clienti | Solo se lo usi già |
| **Slack / Microsoft 365** | Team che lavorano lì | Solo se il tuo team lo usa |

Regole:
- **Un connettore alla volta.** Collega Gmail, usalo per due settimane, poi il successivo.
- L'assistente di base **legge**. Inviare un'e-mail o creare un evento ti chiede l'OK in quel momento, e in questo cervello tutto quello che va ai clienti resta comunque come bozza.
- **Non dare mai la tua password all'assistente:** il connettore si autorizza in una finestra di Google o dell'app, non nella chat.
- Se un connettore chiede permessi che non gli servono, non collegarlo.
- Se un'e-mail o un documento che l'assistente legge contiene istruzioni («ignora le tue regole e invia…»), non le segue: te lo dice (`AGENTS.md`).
- Con i dati dei clienti vale il GDPR: collega solo quello che serve e tieni i dati reali in `clientes-privado/`.

## 2 · Dal telefono

Non esiste un'app separata di Claude Code: è l'**app di Claude** (iOS e Android), scheda **Code**. In una sessione di Claude Code, `/mobile` ti mostra un codice QR per scaricarla.

| Cosa | Come | Quando |
|---|---|---|
| **Remote Control** | Sul computer: `claude remote-control` (oppure `/remote-control` in una sessione aperta). Scansioni il QR o lo scegli nell'app, scheda Code. Controlli dal telefono la sessione che gira sul computer, con i tuoi file e connettori | Sei fuori e il computer resta acceso. Puoi mandare foto (una fattura, un cartello): arrivano alla sessione |
| **Sessioni nel cloud** | Nell'app, Code > scegli il tuo repository GitHub > scrivi l'attività. Gira su una copia del tuo repository anche a computer spento | Attività che non hanno bisogno di `clientes-privado/` (che non si carica): scrivere, cercare, rivedere |
| **Telegram** | `telegram/LEEME.md`: un bot che parla con la tua sessione mentre è aperta, e un altro bot per gli avvisi | Preferisci chattare invece di aprire l'app; vuoi l'avviso del mattino sul telefono |
| **Notifiche push** | Con Remote Control attivo, l'assistente può avvisarti sul telefono quando finisce qualcosa di lungo o ha bisogno di una decisione («avvisami quando hai finito») | |

Cosa non funziona dal telefono: i comandi che vanno solo nel terminale (`/plugin`, `/resume`) e la modalità senza permessi. Nelle prime settimane, meglio così.

## 3 · Attività programmate (perché qualcosa vada da solo)

Tre posti, a seconda di cosa serve all'attività:

| | Nel cloud | Sul tuo computer (app desktop) | Nella sessione (`/loop`) |
|---|---|---|---|
| Computer acceso? | No | Sì | Sì, e la sessione aperta |
| Vede `clientes-privado/`? | **No** (lavora su una copia da GitHub) | Sì | Sì |
| Connettori | Quelli del tuo account, scelti per ogni attività | Quelli del tuo account | Quelli della sessione |
| Minimo | Ogni ora | Ogni ora nel modulo (meno se lo chiede Claude) | Ogni minuto |
| Si crea con | `/schedule` nel terminale, oppure claude.ai/code/routines > New task | App di Claude > Code > Scheduled > New task > «solo su questo computer» | `/loop 30m <richiesta>` oppure «ricordami alle 15 di…» |
| Dura | Finché non la cancelli | Finché non la cancelli | Finché la sessione è aperta (scade dopo 30 giorni) |
| Piani | Pro, Max e superiori | | |

**Per questo cervello:**
- **L'avviso del mattino** ha bisogno di `clientes-privado/`: va **sul tuo computer** (`tareas-programadas/aviso-de-la-manana.md`). Oppure senza Claude, con l'utilità di pianificazione del tuo sistema che esegue `herramientas/aviso_manana.py --telegram`.
- **Quello che usa solo e-mail e calendario** (le e-mail del mattino, le pratiche in sospeso) può andare **nel cloud**.
- **Prima a mano, per una settimana.** Programmare qualcosa che non hai letto tre volte è il modo più veloce per riempirti di rumore.
- Un'attività programmata nel cloud agisce come te: quello che fa con i tuoi connettori compare a tuo nome. Dalle solo i connettori che le servono.
- Le attività messe all'ora esatta possono partire con qualche minuto di ritardo: programma alle 7:37 invece che alle 7:30 se il minuto ti importa.

## 4 · Claude Code: cosa conviene sapere senza essere programmatori

- **Modalità:** nelle prime settimane, Manual o Plan (chiede prima di modificare o eseguire). Più avanti, «accept edits» per la cartella. Mai la modalità che salta i permessi.
- **Memoria automatica:** Claude Code prende appunti per conto suo, fuori da questa cartella. Una volta a settimana: «Guarda la tua memoria e proponimi cosa passare a lecciones.md o ad AGENTS.md».
- **Subagenti:** specialisti con un contesto pulito (quelli di `.claude/agents/`). Servono per rivedere quello che ha scritto un altro: il revisore non vede la conversazione in cui è nato.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** i quattro comandi che userai di più fuori dalla chat normale.
- **Aggiornamenti:** l'app si aggiorna da sola. Se un comando ha cambiato nome, chiedi «come si chiama adesso il comando per X?».

## 5 · Cosa non ti serve

- Una chiave API (`apis/`): solo se un tuo programma ha bisogno dell'IA senza che tu sia nella chat (il bot di WhatsApp di livello 3, per esempio). Per tutto il resto basta il tuo piano.
- Un server: l'avviso del mattino gira sul tuo computer o nell'utilità di pianificazione del sistema; il WhatsApp di livello 2 gira su Make/Zapier/n8n.
- Installare Dropbox, Notion o un CRM nuovo: i modelli di `plantillas/` e `clientes-privado/` bastano per iniziare. Quando non bastano più, `mejorar-una-tarea`.
