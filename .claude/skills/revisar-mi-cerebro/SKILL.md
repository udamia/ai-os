---
name: revisar-mi-cerebro
description: Controlla che il secondo cervello sia montato bene e aggiornato. Contesto completo e attuale, regole senza contraddizioni, Skill e subagenti ben fatti e copiati per Codex, percorsi che esistono, nessuna password né dati dei clienti fuori posto, e cosa si usa e cosa no. Lascia un resoconto con data in trabajos/revisiones/ con un voto per area e i 3 miglioramenti che rendono di più. Usala quando dicono «controlla il mio cervello», «fai una revisione della cartella», «è tutto montato bene?», una volta al mese e prima di un trasloco.
---

# Controlla il mio cervello

Una revisione della struttura: è montato bene? (Quale parte dell'attività migliorare è compito di `mejorar-una-tarea`.) Legge e basta. Lascia un resoconto e propone; cambia qualcosa solo con l'OK.

## Passo 1 · La parte meccanica

```
python herramientas/revisar_repo.py
```

(Su Mac, `python3`.) File obbligatori, Skill con intestazione e nome uguale alla cartella, copia identica per Codex, subagenti ben formati, `.gitignore` con quello che non si carica, niente password, niente dati personali fuori da `contexto/` e `clientes-privado/`. Quello che segnala va per primo nel resoconto.

## Passo 2 · Le quattro aree (voto da 0 a 5 ciascuna)

### A · Contesto (mi conosce?)
- `contexto/` senza [parentesi quadre] in ficha, sobre-mi, voz e prioridades.
- La scheda ha prezzi, orari, regole e almeno 5 domande frequenti.
- `prioridades.md` rivisto meno di 60 giorni fa (guarda la data del file o l'ultima riga).
- `voz.md` con almeno un messaggio vero incollato.

### B · Regole (sa come lavorare?)
- `AGENTS.md` e `CLAUDE.md` coerenti (CLAUDE importa AGENTS; niente che dica il contrario nei due).
- Le regole fisse ci sono (niente si invia senza OK; password nel `.env`; clienti in `clientes-privado/`; il vecchio in `archivo/`).
- `memoria/lecciones.md` con lezioni vive e nessuna contraddizione tra due di loro.
- Nessun percorso citato in `AGENTS.md` o in una Skill punta a un file che non esiste (Grep di `` `ruta/` `` e verifica).

### C · Capacità (ha quello che gli serve?)
- Skill: ognuna con `name` uguale alla cartella e una `description` che dice quando usarla; nessuna coppia che si attiva con la stessa frase (confronta le description).
- Subagenti con `name`, `description` e strumenti minimi.
- Script in `herramientas/`: ognuno gira con `--help` o senza argomenti senza rompersi (almeno `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Connettori: quelli che la persona ha detto di usare in `sobre-mi.md` sono davvero collegati (chiedi se non si può verificare).

### D · Uso (si usa?)
- `trabajos/` con file degli ultimi 14 giorni.
- `decisiones/registro.md` con voci dell'ultimo mese.
- Le attività programmate che `tareas-programadas/` dà come attive girano davvero? (l'ultima uscita in `trabajos/`).
- Skill mai usate in 60 giorni: candidate ad archiviare, non a cancellare.

## Passo 3 · Il resoconto

`trabajos/revisiones/AAAA-MM-GG.md`:

```
# Revisione · <data>
Meccanica: TUTTO OK / <n> avvisi
A Contesto: n/5 · B Regole: n/5 · C Capacità: n/5 · D Uso: n/5 · Totale: n/20

## Cosa non va, con la prova
- <area> · <cosa> · <dove> · <come si è verificato>

## I 3 miglioramenti che rendono di più (in ordine)
1. <cosa> → <chi> → <come si verifica che è fatto>
2. ...
3. ...

## Rispetto alla revisione precedente (se c'è)
<cosa è salito, cosa è sceso, cosa si è sistemato>
```

Ogni problema con la sua prova: percorso, riga o comando. Senza prova non è un problema, è un sospetto, e si chiama così.

## Passo 4 · Cosa si fa con ogni cosa

- Le cose meccaniche (una Skill senza copia per Codex, un nome diverso dalla cartella): si sistemano subito con l'OK, sono innocue.
- Una contraddizione tra regole: si mostra, e decide il titolare. Non si sceglie da soli.
- Un percorso rotto: si corregge con il nome giusto o si toglie il riferimento.
- Contesto vecchio: proporre `entrevistame` con il tema concreto.
- Una capacità che manca: proporre `mejorar-una-tarea`.
- Non promettere un voto più alto fino alla revisione dopo: l'uso cresce usandolo.

## Regole

- Solo lettura. L'unica cosa che scrive è il resoconto (e le sistemazioni meccaniche con OK).
- Non apre mai `.env` né `clientes-privado/` per mostrarne il contenuto: conferma solo che esistono e che sono fuori da git.
- Una volta al mese basta. Prima di portare il cervello su un altro computer, è obbligatoria.
