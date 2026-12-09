---
name: ordenar
description: La chiusura di una sessione. Salva al suo posto solo quello che è nuovo di questa conversazione (lezioni, decisioni, contesto, lo stato di un lavoro lungo), cercando prima per aggiornare invece di duplicare, esegue il controllo del repository e fa il backup su GitHub con un solo commit. Usala quando dicono «riordina», «salva il lavoro di oggi», «chiudi la sessione», «che non si perda niente», «fai un backup», e quando si chiude un lavoro lungo. Se non c'è niente di nuovo, lo dice e non tocca niente.
---

# Riordinare: quello che è nuovo non resta nella chat

Alla chiusura, quello che si è deciso, imparato o portato avanti va nel suo file e finisce nel backup. È il primo dei tre meccanismi del cervello (riordinare, imparare, potare).

## O1 · Cosa c'è stato di nuovo

Ripassa la conversazione ed elenca solo quello che ha lasciato un dato nuovo:

| Cos'era | Dove va |
|---|---|
| Una correzione, regola o preferenza del titolare | `memoria/lecciones.md` (con la Skill `aprender`) o una riga in `AGENTS.md` se è permanente (con il suo OK) |
| Un dato dell'attività (prezzo, orario, regola, strumento nuovo) | `contexto/ficha-del-negocio.md` o la pagina di `contexto/` che corrisponde |
| Una decisione | `decisiones/registro.md`, una riga in fondo: data · cosa · perché |
| Un lavoro lungo a metà | il suo `trabajos/<trabajo>/estado.md` (tabella delle fasi, decisioni in vigore, registro) |
| Qualcosa di aperto che continua dopo | `clientes-privado/tareas.md` |
| Un errore che ha richiesto vari tentativi | la lezione (`aprender`) |

**Cosa non va:** quello che è già nei file, o quello che conta solo per questa conversazione.

**Se l'elenco esce vuoto e `git status` non mostra modifiche:** «niente di nuovo da salvare», e finisce. Nessun commit vuoto.

## O2 · Cercare prima di scrivere

Per ogni punto, Grep sul file di destinazione con due o tre parole del tema. Una di quattro:

- **AGGIUNGERE:** non esiste. Si aggiunge.
- **AGGIORNARE:** esiste già. Si modifica quel punto senza perdere il motivo («Aggiornato il 15/03: …»). Mai una voce nuova per ogni correzione sullo stesso tema.
- **SOSTITUIRE:** il nuovo annulla il vecchio. Quello vecchio si segna «SOSTITUITO il <data>: ora …». **Non si cancella niente.**
- **NIENTE:** è già detto allo stesso modo.

Tutto quello che sposta, unisce o archivia più del materiale di questa sessione si propone e aspetta l'OK.

## O3 · Scrivere

- Date assolute (15/03/2026), mai «oggi» o «ieri».
- Chi l'ha detto, se conta (il titolare, il commercialista, un cliente senza nome).
- Niente dati dei clienti fuori da `clientes-privado/`. Mai password.
- Prima di modificare un file, rileggilo: un'altra sessione potrebbe averlo toccato.

## O4 · Controllare e fare il backup

1. `python herramientas/revisar_repo.py` (su Mac, `python3`). **Se segnala una password o dati personali fuori posto, niente commit:** prima si sistema.
2. Se hai cambiato una Skill: `python herramientas/sincronizar_skills.py`, perché la copia di Codex sia uguale.
3. `git add` **per percorso** di quello che è stato toccato (mai `git add -A`: così non si infila nessun file che non deve entrare).
4. **Un solo commit** con il messaggio «Riordino <data> <ora>: <cosa si è salvato>».
5. `git push`. Se dice che i rami si sono separati («diverged», «non-fast-forward»): fermati e avvisa. Mai un merge automatico né un push forzato. Senza internet: il commit locale è già il salvataggio; di' «salvato in locale, manca il caricamento».

Se il titolare non usa GitHub, O4 finisce al passo 1: i file sono già nella sua cartella (e nel backup che ha configurato).

## O5 · Risposta

```
🗂️ Riordinato <data> <ora>
Lezioni: <n> nuove · <n> aggiornate
Decisioni: <n> (oppure «nessuna»)
Contesto: <quale file è cambiato, oppure «senza modifiche»>
Lavori: <estado.md toccato, oppure «nessuno»>
Backup: 🟢 caricato su GitHub · 🟡 solo in locale: <motivo> · ⚪ senza GitHub
Per la potatura: <cosa ha visto da unire o archiviare, oppure «niente»>
```

## Regole

- Il commit si fa su richiesta: «riordina» vale come richiesta. Fuori da questo, nessuno fa commit da solo.
- Mai `git add -A`, mai un merge automatico, mai un push forzato.
- Non si cancella niente: quello che è vecchio si segna o si sposta in `archivo/`.
- `ordenar` non pota: se vede qualcosa da unire o archiviare, lo annota per la potatura (`memoria-y-skills`).
- Se vanno insieme, prima `aprender`, poi `ordenar`.
