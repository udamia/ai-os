---
name: memoria-y-skills
description: Quella che insegna a scrivere tutto il resto. Cosa va in memoria e cosa no (e cosa va in AGENTS.md, in contexto/, in una Skill, in un estado.md o in decisiones/), come si scrive e si aggiorna una lezione, come funziona la potatura (duplicati, scaduti, contraddizioni), l'estado.md per riprendere un lavoro lungo e come si scrive una Skill nuova (intestazione, frasi che la attivano, passi, fermate, versione). Usala quando dicono «salva questo», «ricordati che», «questa è una regola», «pulisci la memoria», «fai la Skill per X», «trasformalo in una Skill», «come riprendo X», e prima di creare o modificare qualsiasi SKILL.md.
---

# Memoria e Skill

Perché quello che si è imparato non si perda, stia in un solo posto e qualsiasi sessione lo trovi e lo applichi allo stesso modo.

## 1 · Dove va ogni cosa (prima di scrivere, scegli il posto)

| Cos'è | Dove va |
|---|---|
| Una correzione o preferenza del titolare che vale per molte attività | `memoria/lecciones.md` (Skill `aprender`) |
| Un dato dell'attività (prezzo, orario, regola, strumento) | `contexto/ficha-del-negocio.md` o la pagina di `contexto/` che corrisponde |
| Chi è il titolare, come lavora, come vuole le risposte | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Un'istruzione che ogni sessione deve avere sempre caricata | `AGENTS.md` (e `CLAUDE.md` la importa). Con l'OK del titolare |
| Il dettaglio lungo di qualcosa (un listino, una procedura, un manuale) | `referencias/` |
| Il saper fare di un'attività con un inizio e una fine | **Una Skill** (sezione 4) |
| L'avanzamento di un lavoro lungo | `trabajos/<trabajo>/estado.md` (sezione 3) |
| Una decisione che conta | `decisiones/registro.md`, in fondo, mai cancellata |
| Quello che resta aperto da fare | `clientes-privado/tareas.md` |

**Mai in memoria né in `contexto/`:** dati dei clienti (vanno in `clientes-privado/`, che non si carica), password o token (vanno nel `.env`), quello che si ricava leggendo i file, i numeri del giorno.

**Quando salvare:** quando il titolare corregge qualcosa, conferma una regola o dice «ricordati», e quando compare un dato stabile che la prossima sessione deve sapere e non può ricavare. Non per ogni dettaglio.

## 2 · I tre meccanismi (perché il cervello non si deteriori)

| Meccanismo | Cos'è | Come si fa qui |
|---|---|---|
| **Riordinare** | Alla chiusura di ogni sessione, quello che è nuovo va nel suo file con data e fonte | Skill `ordenar` |
| **Imparare** | Ogni errore diventa una lezione con il suo avviso: «quando stai per fare questo, leggi questo» | Skill `aprender`; se è di un processo, anche dentro quella Skill |
| **Potare** | Una passata periodica che toglie il vecchio, unisce il ripetuto e segnala il contraddittorio | Questa Skill, sezione 5, una volta al mese |

## 3 · L'estado.md per riprendere un lavoro lungo

Un assistente che riparte non vede la chat. Ogni lavoro più lungo di una sessione ha `trabajos/<trabajo>/estado.md` con tre blocchi:

1. **Tabella delle fasi** con semaforo e data (🟢 fatto · 🟡 aspetta il titolare · 🔴 bloccato · ⚪ non iniziato · ⏸️ fermo apposta).
2. **Decisioni in vigore, massimo 15 righe:** nome, portata, cosa è approvato. Il nuovo pesta il vecchio. È l'unica cosa che serve leggere per riprendere.
3. **Registro:** una riga per evento, con data, ora e origine («15/03 10:40 (il titolare, in chat): copertina approvata, opzione B»).

Si scrive all'apertura e alla chiusura di ogni fermata, quando si sceglie qualcosa e quando si chiude una fase. Lo scartato va in `descartados/`. «Continuiamo con X» = leggere l'`estado.md` e mandare la scheda con cosa c'è, quale fermata è aperta e cosa serve.

**La differenza:** la memoria conserva come si lavora; l'`estado.md` conserva dove è rimasto questo lavoro.

## 4 · Come si scrive una Skill

### Prima
1. Ne esiste già una simile? (`ls .claude/skills/`). Se sì, si migliora quella.
2. Raccogli le fonti: lezioni sul tema, Skill vicine, script che esistono già, quello che dicono gli `estado.md` di lavori veri.
3. Segna il confine con le vicine: cosa fa questa e cosa lascia a ciascuna delle altre. Se un'altra copre già un passo, si chiama, non si copia.

### La cartella e l'intestazione
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. I suoi script vanno in `scripts/` dentro quella cartella; se li usano più Skill, in `herramientas/`.

```
---
name: <uguale alla cartella>
description: <cosa fa, in una o due frasi>. Usala quando dicono «<frase esatta>», «<un'altra>», <situazione senza frase>.
---
```

**La `description` è quella che decide se la Skill si attiva:** ha le frasi come le dice il titolare, tra virgolette, e le situazioni. Fino a 1.024 caratteri.

### Il corpo
1. **Quando si usa e quando no** (e quale Skill usare in quel caso).
2. **Cosa esce e quando è finita.**
3. **Passi** numerati: cosa si legge, cosa si esegue (comando esatto), cosa esce. **Le fermate 🛑 con un codice:** cosa si mostra, cosa risponde il titolare, chi decide.
4. **Regole e lista di controllo** che si spuntano punto per punto. Le regole fisse di `AGENTS.md` non si allentano in una Skill.
5. **Miglioramenti:** versioni e correzioni, una riga ciascuna.

Se si usa via chat dal telefono: formato breve, un dato per riga, opzioni numerate.

### Alla fine
1. Se c'è uno script: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (la copia per Codex).
3. `python herramientas/revisar_repo.py`.
4. La riga in `AGENTS.md` se il titolare deve sapere che esiste (con il suo OK).

### Versioni
- **0.1 bozza:** scritta dalle fonti, senza la correzione del titolare.
- **0.x provata:** il titolare ha chiesto una prova a secco («dimmi come lo faresti, senza fare niente») e l'ha corretta.
- **1.0:** è girata su una richiesta vera ed è andata bene.

## 5 · La potatura (una volta al mese, 20 minuti)

Rivedi `memoria/lecciones.md`, `AGENTS.md`, `contexto/` e le Skill cercando:

| Cosa trovi | Cosa si propone |
|---|---|
| Due lezioni che dicono la stessa cosa | Unire nella più completa; l'altra si segna «unita in L<n>» |
| Una lezione scaduta (aveva una data di fine) | «SCADUTA il <data>» e passa alla sezione Storico |
| Due che si contraddicono | Si scrive in tutte e due («in conflitto con L<n>: vale …»); vince la più recente del titolare; se non è chiaro, si chiede |
| Una lezione che uno script o una Skill fa già rispettare | In «Già automatiche», con cosa la fa rispettare |
| Una Skill che non si usa da 60 giorni | Candidata ad `archivo/` (non si cancella) |
| Un percorso citato che non esiste | Si sistema o si toglie |
| Contesto non toccato da più di 60 giorni | Proporre `entrevistame` su quel tema |

Ogni cosa trovata è una proposta numerata, una alla volta, con l'OK del titolare. Niente in blocco. Archiviare non è cancellare: si sposta in `archivo/memoria/<fecha>/`.

**Conta quello che si misura, non la sensazione:** prima e dopo, quante lezioni vive, quanti duplicati, quanti percorsi rotti. Va in `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Le prove a secco (come si allena una Skill)

1. Il titolare chiede una cosa concreta: «prova a secco: prepara il preventivo per rifare una cucina».
2. L'assistente spiega passo per passo come lo farebbe **senza fare niente:** cosa leggerebbe, cosa chiederebbe (solo quello che non può ricavare), qual è la prima fermata, quanto ci mette.
3. Il titolare corregge. Ogni correzione va nella Skill (sezione «Miglioramenti») e, se vale per altre attività, in una lezione.
4. Richiesta vera: si usa e si annota quello che è stato corretto.
5. Si programma solo quando lo chiedono, con la Skill provata.
