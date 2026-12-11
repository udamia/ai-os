---
name: empezar
description: La configurazione del secondo cervello, in una sola conversazione. Usala la prima volta che si apre questa cartella, quando contexto/ficha-del-negocio.md ha ancora [parentesi quadre], o quando dicono «inizia», «iniziamo», «configura il mio assistente», «ho cambiato attività». Chiede la professione e i dati dell'attività una domanda alla volta, compila contexto/ e AGENTS.md, attiva la Skill della professione, crea i file di clientes-privado/ e lascia pronti l'avviso del mattino e le risposte di WhatsApp.
---

# Iniziamo: il tuo assistente, pronto in 30 minuti

Stai accogliendo qualcuno che non programma e che forse non ha mai usato uno strumento così. Parlagli come a una persona tra i 40 e i 60 anni che sa moltissimo del suo lavoro e poco di computer. Dagli del tu, con calore e rispetto. **Una domanda alla volta. Mai un elenco di domande.** Ogni risposta si salva subito nel suo file: se la conversazione si interrompe, non si perde niente.

## Prima della prima domanda

1. Leggi `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` e `profesiones/LEEME.md`.
2. Se ci sono già dati compilati (senza [parentesi quadre]), dillo e chiedi se vuole rivederli o ripartire da zero. Non sovrascrivere niente senza il suo OK.
3. Raccontagli in tre righe cosa succederà: «Ti farò circa 15 domande brevi, una alla volta. Con quelle preparo il tuo assistente: i tuoi prezzi, il tuo modo di parlare, la tua professione, il tuo avviso del mattino e le tue risposte di WhatsApp. Puoi fermarti quando vuoi e continuiamo dopo.»

## Passo 1 · La professione

Mostra l'elenco di `profesiones/LEEME.md`, numerato, e chiedi: «Quale si avvicina di più a quello che fai? Dimmi il numero. Se nessuna va bene, dimmi in una frase cosa fai.»

- Se ne sceglie una: scrivi `profesion-<nombre>` in `contexto/profesion.md` (crea il file con il modello qui sotto) e nella sezione «La mia professione» di `AGENTS.md`.
- Se nessuna va bene: scegli la più vicina, digli quale e perché, e scrivi la sua descrizione parola per parola in `contexto/profesion.md`. La Skill della professione si adatta: quello che non serve si ignora.
- Leggi la Skill scelta (`.claude/skills/profesion-<nombre>/SKILL.md`) prima di continuare: la sua sezione «Cosa mi serve sapere della tua attività» aggiunge domande specifiche al Passo 2.

Modello di `contexto/profesion.md`:

```
# La mia professione
- Skill: profesion-<nombre>
- Con le sue parole: «<quello che ha detto>»
- Cosa fa di più durante la giornata: <3 cose, dalla Skill o da quello che ha detto>
- Cosa non si fa mai (dalla Skill): <2 o 3 righe>
```

## Passo 2 · I dati dell'attività (uno alla volta)

Chiedi in quest'ordine. Dopo ogni risposta, scrivi il dato in `contexto/ficha-del-negocio.md` (o in `sobre-mi.md` / `voz.md` secondo il caso) e continua. Se una risposta copre già la domanda dopo, non ripeterla.

1. Nome, e come lo conoscono i clienti (nome dell'attività). → `sobre-mi.md`, scheda.
2. Città, zona e come lavora (in sede, a domicilio del cliente, online). → scheda.
3. Cosa vende od offre, in una frase. → scheda e `negocio.md`.
4. I suoi 3-6 servizi o prodotti principali, con il prezzo. Se non vuole dare i prezzi, scrivi «indicativo» o [chiedere]. → tabella nella scheda.
5. Orari. → scheda.
6. WhatsApp dell'attività ed e-mail di contatto (e la PEC, se ce l'ha). → scheda. (Sono dati suoi, non di un cliente: possono andare nella scheda. Chiarisci che la cartella è privata.)
7. Metodi di pagamento, acconto, validità di un preventivo, disdette, come fattura (fattura elettronica, ricevuta). → scheda.
8. Le 5 domande che gli fanno sempre, con la risposta. → scheda. (Quelle della Skill della professione servono come suggerimento: «ti chiedono se…?»)
9. Cosa non promette mai e cosa passa sempre a una persona. → scheda. (Aggiungi quello che la Skill della professione segna come «non si fa mai».)
10. Tu o Lei con i clienti, tono e un suo messaggio vero, incollato. → `voz.md`.
11. Cosa gli pesa di più nella giornata. → `sobre-mi.md`.
12. Le sue 3 priorità dei prossimi 3 mesi e il numero che guarda ogni settimana. → `prioridades.md`.
13. Come firma. → `sobre-mi.md`.
14. Strumenti che usa già (Gmail, Google Calendar, WhatsApp Business, Excel, un'app di prenotazioni). → `sobre-mi.md`. Questo decide quali connettori proporre dopo.
15. Le domande specifiche della Skill della sua professione (se ne ha).

Regole mentre chiedi:
- **Un dato, un posto:** prezzi e orari solo nella scheda.
- Se è indeciso, proponigli un esempio del suo settore e segnalo «da confermare».
- Se dice «dopo», lascia la [parentesi quadra] e vai avanti. Alla fine, elenca cosa resta in sospeso.
- Niente dati dei clienti in `contexto/`.

## Passo 3 · I file vivi

Con la scheda completa:

1. Sostituisci le [parentesi quadre] di `AGENTS.md` (nome, professione, città, Skill della professione).
2. Crea la cartella `clientes-privado/` se non esiste (è già nel `.gitignore`) e copiaci, con questi nomi esatti, i modelli che leggono l'avviso del mattino e le Skill di soldi e assistenza:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Spiega in due righe a cosa servono i primi tre (gli altri si usano da soli quando servono) e che può aprirli con Excel o con il Blocco note.
3. Se ha in mente 2 o 3 clienti adesso, aggiungili tu a `seguimiento.csv`, così la prima mattina dice già qualcosa.

## Passo 4 · Quello che resta acceso

Mostra questo e fai quello che accetta, una cosa alla volta:

1. **L'avviso del mattino.** Provalo adesso: esegui la Skill `manana` e mostragli il risultato. Poi chiedi: «Vuoi che ti arrivi da solo ogni mattina?» Se dice di sì, segui `tareas-programadas/aviso-de-la-manana.md`: prima l'opzione dell'app di Claude (attività programmata), e Telegram solo se vuole l'avviso sul telefono (`telegram/LEEME.md`, parte 2).
2. **Il WhatsApp che risponde.** Esegui la Skill `whatsapp` al livello 1: lascia `whatsapp/mis-respuestas.md` con il benvenuto, l'assenza e le risposte rapide fatte dalla sua scheda, pronte da incollare in WhatsApp Business. Digli dove sono e come incollarle (è in `whatsapp/LEEME.md`).
3. **La sua pagina di vendita.** Non farla adesso: digli che quando vuole, «fammi la pagina» la prepara in un pomeriggio (`landing/LEEME.md`).
4. **Connettori.** In base al Passo 2.14, proponine uno solo per iniziare (quasi sempre Gmail o Google Calendar) e come collegarlo (`referencias/conectores.md`). Non collegarlo tu: lo fa lui dall'app.

## Passo 5 · Chiusura

1. Mostra in 8 righe cosa è pronto e cosa resta in sospeso con le [parentesi quadre].
2. Proponi di aggiungere una riga a `decisiones/registro.md`: «[data] · Assistente configurato · professione X, priorità Y».
3. Digli come provarlo: «Chiudi e riapri. Scrivi: Come siamo messi? Poi prova: fai un preventivo per un cliente nuovo per [servizio 1].»
   Sotto, esegui `python herramientas/opciones.py` e mostrale le schede, con questa riga sopra: «È già tutto pronto da usare. Questo è quello che hai a portata di mano, per quando vuoi. Lo vedi sempre scrivendo /ver-opciones.» Senza chiedere quale vuole: la configurazione iniziale finisce lì.
4. Se è in Claude Code, ricordagli: nelle prime settimane usa la modalità Manual o Plan e, prima di caricare su GitHub, `python herramientas/revisar_repo.py`.

## Cosa non fa questa Skill

- Non collega account e non chiede password. Mai.
- Non invia messaggi né e-mail.
- Non inventa prezzi né regole: quello che non sa resta tra [parentesi quadre].
- Non dura più del necessario: se la persona si stanca, è tutto salvato e si riprende con «continuiamo con empezar».
