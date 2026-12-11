# Il tuo Secondo Cervello IA

Una cartella con tutto già pronto perché Claude Code (o Codex) lavori come **assistente della tua attività fin dal primo giorno**: sa chi sei, cosa vendi, quanto fai pagare e come parli; conosce la tua professione; ogni mattina ti dice cosa devi fare; fa rispondere il tuo WhatsApp con i tuoi prezzi; e ti prepara la pagina di vendita in un pomeriggio.

Non serve saper programmare. Sono 4 passi e circa 40 minuti la prima volta.

---

## Passo 0 · Cosa ti serve (5 minuti)

- **Un account di Claude a pagamento** (piano Pro o superiore). Claude Code non funziona con quello gratuito.
- **L'app di Claude sul tuo computer** (Windows o Mac), che ha la scheda **Code**. Se preferisci Codex (ChatGPT), va bene lo stesso: vedi «Con Codex» più sotto.
- **Python:** per ora non ti serve. Quando una Skill ne ha bisogno (l'avviso del mattino, il controllo prima di caricare), Claude te lo dice e ti guida a installarlo da python.org in 3 minuti.
- **GitHub:** facoltativo. Il repository è pubblico e puoi scaricarlo senza account; un account serve solo se vuoi un backup del tuo cervello (in fondo a questa pagina).

Quanto dura ogni passo: Passo 1, da 5 a 10 minuti · Passo 2, 1 minuto · Passo 3, da 15 a 20 minuti · Passo 4, 5 minuti.


---

## Installazione in 4 passi

### 1 · Scarica la cartella e aprila (da 5 a 10 minuti)

Claude Code lavora **dentro una cartella**: prima scegli la cartella e solo dopo si chatta. Per questo il passo ha tre parti.

**1a · Apri Claude Code nella cartella Documenti.** Nell'app di Claude, scheda **Code**, tocca «apri cartella» (oppure «scegli progetto») e scegli **Documenti**.

**1b · Incolla questo messaggio:**

```
Scarica il branch «it» del repository https://github.com/udamia/ai-os (la versione italiana) in una nuova cartella chiamata mi-cerebro, qui dentro Documenti. Se non ho git installato, scarica lo zip del branch «it» (https://github.com/udamia/ai-os/archive/refs/heads/it.zip) e decomprimilo con quel nome. Quando hai finito, dimmi «fatto: ora chiudi e riapri Claude Code dentro mi-cerebro» e non fare altro.
```

**1c · Chiudi e riapri dentro `mi-cerebro`.** Questa è la parte importante: le Skill (`/empezar` e le altre 52) esistono solo quando Claude Code è aperto **dentro** quella cartella. Torna alla scheda Code, «apri cartella», e scegli `Documenti > mi-cerebro`. Scrivi:

```
/empezar
```

Se `/empezar` non compare, sei nella cartella sopra: chiudi e riapri dentro `mi-cerebro`.

**Senza git e senza incollare niente:** apri il repository nel browser, in alto a sinistra passa da «main» al branch **it**, poi pulsante verde **Code > Download ZIP**, decomprimilo in `Documenti` e rinomina la cartella in `mi-cerebro`. Poi, 1c.

📹 **Video 1 · «Scarica la cartella e aprila» (60 s).** Copione: *«Apri Claude, scheda Code, scegli Documenti. Incolli il messaggio. Claude scarica la cartella e ti dice “fatto”. Ora la parte importante: chiudi, riapri e scegli mi-cerebro. Scrivi /empezar. Se non compare, sei nella cartella sopra: chiudi e rientra in mi-cerebro.»*

### 2 · Scegli la tua professione (1 minuto)

Claude ti mostra un elenco numerato (commercialista, avvocato, medico, architetto, negoziante, artigiani e mestieri, imprenditore… 18 in tutto) e ti chiede quale si avvicina di più alla tua. Tu dici il numero. Con quello attiva la Skill della tua professione: cosa fai ogni giorno, i messaggi tipici, i documenti e cosa non si fa per legge.

📹 **Video 2 · «La tua professione» (30 s).** Copione: *«Ti mostra l'elenco. Dici “il numero 8, negoziante”. Claude legge la Skill del negoziante e da lì in poi ragiona come l'assistente di un negozio: prezzi, magazzino, spedizioni, promozioni.»*

### 3 · Raccontagli la tua attività, una volta sola (da 15 a 20 minuti)

Circa 15 domande brevi, **una alla volta**: il tuo nome, cosa vendi, i prezzi, gli orari, come ti pagano, le domande che ti fanno sempre, come scrivi. Ogni risposta viene salvata subito in `contexto/`. Se ti stanchi, fermati e continua più tardi con «continuiamo con empezar».

📹 **Video 3 · «La tua attività» (60 s).** Copione: *«Una domanda alla volta. Rispondi come se parlassi con una persona nuova che inizia a lavorare con te. Alla fine ti mostra la scheda completa: prezzi, orari, regole, domande frequenti. Tutto in un unico file, che poi usa per tutto.»*

### 4 · Fatto: funziona (5 minuti)

Quando finisce, Claude ti mostra l'**avviso del mattino** (da chi devi incassare, a chi devi scrivere, cosa scade; per questo installa Python se non ce l'hai, guidandoti), ti lascia le **risposte di WhatsApp** pronte con i tuoi prezzi da incollare in WhatsApp Business e ti dice come chiedere la tua **pagina di vendita** quando vuoi. Chiudi, riapri dentro `mi-cerebro` e scrivi: **Come siamo messi?**

📹 **Video 4 · «Funziona» (60 s).** Copione: *«Chiudi e riapri. “Come siamo messi?” e ti dice cosa fare oggi. “Fai un preventivo per la signora Rossi per la manutenzione della caldaia” e lo prepara con i tuoi prezzi. “Prepara le mie risposte di WhatsApp” e te le lascia pronte. Niente parte senza il tuo OK: lo guardi sempre prima tu.»*

**Con Codex (ChatGPT):** apri l'app di ChatGPT sul tuo computer, scegli **Codex** nel menu e apri la cartella `mi-cerebro`. Le Skill sono in `.agents/skills/`: chiedi «usa la skill empezar» (oppure `$empezar` nel terminale).

---

## Cosa c'è dentro

| Cartella o file | Cos'è | La tocchi… |
|---|---|---|
| `AGENTS.md` | **Il manuale del tuo assistente.** Chi sei, come ti parla, cosa non fa mai, dove sta ogni cosa. Lo leggono Codex e Claude Code | Lo compila `empezar`; poi, quando cambia una regola |
| `CLAUDE.md` | Dice a Claude Code «leggi AGENTS.md», più quello che riguarda solo Claude | Quasi mai |
| `contexto/` | Le tue informazioni: la **scheda dell'attività** (prezzi, orari, regole, domande frequenti), chi sei, la tua voce, le tue priorità | La compila `empezar`; tu, quando cambia un prezzo |
| `profesiones/` | L'indice delle **18 Skill per professione** | Ne scegli una in `empezar` |
| `.claude/skills/` | **52 Skill** (metodi passo dopo passo): la configurazione, l'avviso del mattino, WhatsApp, la pagina di vendita, 30 per l'attività e 18 per professione | Scrivi `/` e il nome, oppure chiedi con parole tue |
| `.agents/skills/` | Le stesse Skill, per Codex | Uguale: vanno insieme |
| `.claude/agents/` | **7 subagenti**: revisore di bozze, ricercatore, ordinatore di fatture, revisore delle regole, revisore della landing, revisore dei contenuti, traduttore madrelingua | «Usa il revisor-de-landing con…» |
| `asistentes/` | **20 assistenti pronti** (e-mail, clienti, preventivi, pratiche, menù, viaggi…) da usare qui o da copiare in un Progetto di ChatGPT, Claude o Gemini | Ne scegli uno e lo usi |
| `agentes/` | **16 agenti** con il loro profilo e la loro istruzione, da programmare (preventivi senza risposta, appuntamenti di domani, recensioni, scadenze, l'avviso di ogni mattina…) | Ne scegli uno e lo programmi |
| `tareas-programadas/` | Modelli programmati per Claude, ChatGPT, Gemini o Grok, e l'avviso del mattino | Quando vuoi che qualcosa vada da solo |
| `plantillas/` | **Fogli perché l'attività vada da sola:** preventivo, follow-up dei clienti, pagamenti e scadenze, attività, cassa, reclami, cose in sospeso, fatture per il commercialista, recensioni, contenuti della settimana, verbale di riunione, piano della settimana | Si copiano in `clientes-privado/` o `trabajos/` |
| `whatsapp/` | **Il WhatsApp che risponde** con i tuoi prezzi e il tuo modo di parlare, in 3 livelli: risposte pronte (oggi), automazione con Make/Zapier/n8n e l'API ufficiale (un pomeriggio) e il bot che scrive con Claude | `whatsapp/LEEME.md` |
| `landing/` | **La tua pagina di vendita in un pomeriggio:** il modello, come compilarlo, come rivederlo e come pubblicarlo gratis | `landing/LEEME.md` |
| `telegram/` | Parlare con il tuo cervello dal telefono e ricevere avvisi | Quando vuoi l'avviso sul telefono |
| `apis/` | Provare una chiave API (solo se un tuo programma ne ha bisogno) | Quasi mai |
| `herramientas/` | `revisar_repo.py` (controllo prima di caricare: niente chiavi, niente dati personali fuori posto), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py` e le guide per creare un PDF e consegnare un file | Li esegue il tuo assistente |
| `referencias/` | I tuoi elenchi e documenti di riferimento, e `conectores.md`: cosa collegare (Gmail, Calendar, Drive, Notion) e come usare tutto dal telefono | Quando aggiungi qualcosa |
| `decisiones/registro.md` | Cosa si è deciso e perché. Si aggiunge solo in fondo | Ogni decisione importante |
| `memoria/lecciones.md` | Le regole nate dalle tue correzioni | Lo compila il tuo assistente, con il tuo OK |
| `trabajos/` · `archivo/` | Quello che produce il tuo assistente · Le cose vecchie (non si cancella niente: si sposta) | Lo leggi tu |
| `clientes-privado/` | **I dati dei tuoi clienti** (follow-up, pagamenti, cassa, reclami, cose in sospeso, attività). Lo crea `empezar`. **Non si carica su GitHub** | Il tuo assistente, con il tuo OK |
| `.gitignore` · `.claude/settings.json` | Cosa non si carica mai · Cosa Claude Code non può leggere né mostrare (le tue chiavi) | Non cancellarli mai |

---

## Le Skill, per quello che fanno

**Iniziare e mantenere:** `empezar` · `manana` (l'avviso di ogni mattina) · `aprender` (le lezioni; `lecciones-del-dia` è la sua scorciatoia) · `ordenar` (salvare e fare il backup) · `entrevistame` · `mejorar-una-tarea` (l'attività della settimana) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Clienti e soldi:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Vendere:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Contenuti e social:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Prodotti digitali:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Per professione:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

In Claude Code: `/` e il nome. In Codex: «usa la skill X» oppure `$X`. Oppure chiedi con parole tue: se la Skill fa al caso, la usa da solo.

---

## Le regole che non si discutono (sono già in AGENTS.md)

1. Quello che invia, cancella, pubblica o paga, lo approvi tu. Un OK vale solo per quella cosa e per quella volta.
2. E-mail e messaggi ai clienti restano come bozze.
3. **Mai** chiavi, password o token in questa cartella. Vanno in un file `.env` che non si carica (vedi `.env.ejemplo`).
4. I dati reali dei clienti vanno in `clientes-privado/`, che non si carica neanche lui.
5. I prezzi vengono dalla scheda dell'attività. Quello che non c'è: [chiedere]. Mai inventato.
6. Le cose vecchie non si cancellano: si spostano in `archivo/`.
7. Consigli medici, legali, fiscali o finanziari: bozze e materiale; la decisione e la firma sono tue.

---

## Dal telefono

Tre modi (dettagli in `referencias/conectores.md`):

- **L'app di Claude** (iOS e Android), scheda **Code**: vedi e gestisci le tue sessioni. Con **Remote Control** (`/remote-control` sul tuo computer) controlli dal telefono la sessione che gira sul tuo computer, con i tuoi file.
- **Telegram:** un bot che ti risponde con il tuo cervello mentre il computer è acceso (`telegram/LEEME.md`), e l'avviso del mattino che ti arriva anche se non gli parli.
- **WhatsApp:** non parla con il tuo cervello; è il tuo WhatsApp che risponde ai tuoi clienti (`whatsapp/`).

---

## Backup su GitHub (facoltativo)

Se vuoi il tuo cervello al sicuro: crea un account GitHub, installa **GitHub Desktop** e lì usa **File > Add local repository** con la cartella `mi-cerebro`; poi **Publish repository** con **Private** spuntato. Da quel momento, ogni volta che vuoi salvare, lo fa la Skill `ordenar` (che prima esegue il controllo):

```
python herramientas/revisar_repo.py
```

(Su Mac, `python3`.) Deve dire **TUTTO OK**. Se avvisa di qualcosa, quasi sempre è una chiave incollata dove non va, dati di clienti fuori da `clientes-privado/` o una [parentesi quadra] non compilata.

---

## Quando vuoi andare oltre

Il tuo Secondo Cervello lavora già con i 4 passi. E ha altro a portata di mano, per quando lo vuoi. Scrivi:

```
/ver-opciones
```

Vedrai ogni possibilità con a cosa ti serve, un esempio e cosa scrivere. Le trovi anche nel file **`opciones.html`** della tua cartella: si apre con doppio clic.

| Per avere… | Scrivi |
|---|---|
| La tua pagina di vendita, pubblicata | `/configurar-pagina` |
| Il tuo WhatsApp che risponde con i tuoi prezzi | `/configurar-whatsapp` |
| Il tuo assistente su Telegram, dal telefono | `/configurar-telegram` |
| Il tuo Instagram: vedi il post, dici di sì ed esce | `/configurar-instagram` |
| Promemoria di pagamenti, telefonate e scadenze | `/configurar-recordatorios` |
| La tua e-mail e il tuo calendario nell'avviso del mattino | `/configurar-correo` |
| Agenti che ti lasciano il lavoro pronto | `/configurar-agentes` |
| Un assistente per ogni tema | `/configurar-asistentes` |
| L'app di Claude del telefono, collegata | `/configurar-celular` |
| Una copia privata della tua cartella | `/configurar-copia` |
| Il tuo libro o la tua guida in vendita | `/configurar-producto` |
| La tua applicazione di Meta, per WhatsApp e Instagram | `/configurar-meta` |
| Più attività insieme, in VS Code | `/configurar-experto` |

Il tuo assistente va avanti con te, un passo alla volta. In Codex, con `$`: `$configurar-telegram`.

**Per portare qui l'ultima versione della tua cartella**, digli: «aggiorna il mio cervello». Le tue informazioni restano come sono. Se il tuo assistente non lo conosce, incollagli questo:

```
Scarica https://raw.githubusercontent.com/udamia/ai-os/it/herramientas/actualizar.py nella cartella herramientas del mio cervello, esegui python herramientas/actualizar.py, raccontami cosa porta e, con il mio OK, eseguilo di nuovo con --hacer.
```

---

## Se qualcosa non funziona

| Se succede questo… | Prova così |
|---|---|
| `/empezar` non compare | Sei nella cartella sopra. Chiudi e apri Claude Code **dentro** `mi-cerebro` (Passo 1c). Se ancora non compare, scrivi «usa la skill empezar» |
| Claude non legge le mie regole | Stessa cosa: aprilo dentro `mi-cerebro`, non in Documenti |
| `/` non mostra le mie Skill | Ognuna deve stare in `.claude/skills/<nome>/SKILL.md` con `name` uguale alla cartella. Te lo dice `python herramientas/revisar_repo.py` |
| Codex non vede le Skill | `python herramientas/sincronizar_skills.py` le copia in `.agents/skills/` |
| Dice che non trova `python` | Chiedi a Claude: «installami Python e spiegami cos'è». Oppure da python.org (su Windows, spunta «Add python.exe to PATH»; su Mac, scrivi `python3`) |
| L'avviso del mattino dice «Manca: cobros.csv» | Copia i modelli in `clientes-privado/` con i nomi che ti mostra (lo fa `empezar`, Passo 3) |
| GitHub Desktop vuole caricare un `.env` o `clientes-privado/` | Non caricarlo. Controlla che `.gitignore` sia ancora nella cartella |
| Non so cosa ha fatto il mio assistente | «Dimmi cosa hai fatto questa settimana, in una tabella breve» |

Le app cambiano spesso: se un pulsante ha un altro nome, cerca quello più simile. La parte importante di questa cartella (il manuale, il tuo contesto, i tuoi metodi) continua a funzionare.

---

© UDAMIA · Licenza d'uso in `LICENCIA.md`.
