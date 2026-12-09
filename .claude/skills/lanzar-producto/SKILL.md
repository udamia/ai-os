---
name: lanzar-producto
description: La Skill madre per lanciare un prodotto o servizio nuovo, dal brief alla prima vendita che si ripete. Prepara la lista di 14 pezzi in un estado.md e chiama in ordine ogni Skill figlia, con tre fermate sue (avvio, uscita a vendere, prima vendita che si ripete). Usala quando dicono «lancia X», «iniziamo con un prodotto nuovo», «cosa manca a X per uscire?», «la lista di X», «come va il lancio?».
---

# Lanciare un prodotto o servizio

È una Skill madre: **non fa i pezzi, li mette in ordine.** Ogni pezzo lo fa la sua Skill figlia con le sue fermate. Questa tiene la lista, sa cosa viene dopo e per chi, e ha tre fermate sue: LP0 (avvio), VIA (uscire a vendere) e W (la prima vendita che si ripete).

## Passo 0 · Leggere quello che c'è

`trabajos/<producto>/` (può essere un lancio già iniziato), `contexto/`, `decisiones/registro.md`, prodotti simili che hai già venduto. Una riga: cosa c'è e da quale pezzo si parte.

## Passo 1 · 🛑 LP0 · Avvio (fino a 3 domande con opzioni)

- **Cos'è:** un servizio, un prodotto fisico, uno digitale (guida, corso), un abbonamento.
- **Marchio:** quello di sempre o uno nuovo.
- **Mercato da cui partire:** uno solo (la tua città, l'Italia, un'altra lingua). Mai «tutti».
- **Modalità:** versione minima per provare (economica, veloce) o versione completa. Consigliata: prima provare con poco.
- **Costo d'ingresso** in giorni e in soldi, detto all'inizio.

## Passo 2 · La lista in `estado.md`

| # | Pezzo | Skill figlia | Fatto quando |
|---|---|---|---|
| LP1 | Brief, potenziale e formato | `brief-angulo-oferta` (P0 e il filtro delle 10 domande) | brief approvato; verdetto SÌ |
| LP2 | Ricerca e modello | `investigacion-y-contenido` Passo 1, `viralidad` se ci saranno video | da 3 a 5 riferimenti di quello che vende, con che formato e che angolo |
| LP3 | Nome e angolo | `brief-angulo-oferta` P1 | decisione annotata |
| LP4 | Offerta e prezzo | `brief-angulo-oferta` P2 e 💲 | offerta con il totale; prezzo nella scheda |
| LP5 | Marchio e social (se è nuovo) | `contenido-organico` (bio, almeno 3 post) | un profilo che non è vuoto quando arriva la gente |
| LP6 | Contenuto o portata del servizio | `investigacion-y-contenido` (megaprompt) o la portata per scritto | cosa include e cosa no, per scritto |
| LP7 | Stile e copertina o immagine principale | `tapas-y-mockups` | stile approvato e pezzo principale |
| LP8 | Il prodotto | `ebook-de-cero` se è digitale; per un servizio, la procedura e i materiali | pronto da consegnare o da prestare |
| LP9 | Bonus, mockup, «tutto quello che ricevi» | `tapas-y-mockups` | immagini del pacchetto |
| LP10 | Prova sociale e formato di vendita | una pagina semplice di base; `quiz-funnel` o `video-de-venta-y-testimonios` se il settore lo chiede | testimonianze vere o la sezione onesta senza |
| LP11 | Pagina di vendita | `landing-de-venta` + `evaluar-landing` (OK) | pubblicata e vista sul telefono |
| LP12 | Pagamento e consegna | il tuo sistema di pagamento o negozio online, il pagamento provato con un acquisto vero | dall'inizio alla fine: paga, riceve, l'e-mail che arriva |
| LP13 | Canale di traffico | WhatsApp (`whatsapp`), social (`contenido-organico`), annunci (`guiones-y-copys` per i pezzi; li carica il titolare sulla piattaforma) | almeno un canale acceso il giorno del VIA |
| LP14 | Lettura e prima vendita che si ripete | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | uscita W o «non validato» |

**Ordine e lavoro in parallelo:** da LP1 a LP4 di fila (senza angolo e offerta non c'è niente da produrre). LP13 parte quando ci sono angolo e immagine principale: i pezzi di traffico si producono mentre si fanno il prodotto e la pagina. LP5 prima di LP11. LP11 e LP12 insieme, tutti e due prima del VIA.

Ogni pezzo: 🟢 fatto e verificato · 🟡 aspetta il titolare · 🔴 bloccato · ⚪ non iniziato · ⏸️ fermo apposta.

## Passo 3 · 🛑 VIA · Uscire a vendere (con ordine)

Tutto questo in 🟢 prima di spendere un solo euro per portare gente:

- [ ] LP11: pagina valutata (OK) e pubblicata.
- [ ] LP12: un acquisto o ordine di prova vero fatto dall'inizio alla fine; l'e-mail o il messaggio di conferma arrivano bene.
- [ ] LP13: il canale pronto (risposte di WhatsApp, 3 post, oppure gli annunci scritti e rivisti).
- [ ] Quello che promettono la pagina, l'annuncio e il pagamento c'è nel prodotto.
- [ ] `clientes-privado/` con i file di follow-up e di pagamenti pronti.

Con il VIA si accende il canale. Una riga in `decisiones/registro.md`.

## Passo 4 · Lettura

Ogni giorno, 10 minuti (Skill `manana` + `profit-y-caja`): quanti sono arrivati, quanti hanno chiesto, quanti hanno comprato, quanto è costato portarli. Per canale e, se ci sono annunci, per annuncio (spesa, vendite, costo per vendita). **Numeri dalla fonte, mai a memoria.**

- Se arrivano e non chiedono: la pagina.
- Se chiedono e non comprano: l'offerta o il prezzo.
- Se comprano e si lamentano: il prodotto o l'aspettativa che ha creato la pagina.
- Se non arriva nessuno: il canale.

Si cambia una sola cosa alla volta.

## Passo 5 · 🛑 W · La prima vendita che si ripete

Criterio: **4 o più vendite dallo stesso canale o annuncio, con un costo per vendita più basso del margine che lascia ogni vendita** (`brief-angulo-oferta`, economia reale). Vuol dire che qualcosa funziona.

Con W:
1. Si salva il modello: quale annuncio o messaggio, quale angolo, quale pubblico, quale pagina. È il tuo vincente ed è quello che si itera.
2. Si cresce poco a poco: più budget a quello che funziona (il 20 % ogni 2 o 3 giorni finché continua a vincere), senza mai cambiare tre cose insieme.
3. Solo dopo, il secondo mercato o il secondo canale.

## Passo 6 · Se non ha ancora validato

Si chiude con la tabella per canale e quello che si è imparato. **Prossimo passo, uno di tre, decide il titolare:** un altro angolo (`brief-angulo-oferta` Passo 3, angoli liberi) · un altro formato di vendita · pausa. Quello che è in pausa resta in pausa. Quando dire «non validato»: quando la spesa totale supera 2 volte il margine di una vendita senza vendite, o dopo 7 giorni senza segnali.

## La scheda («come va X?»)

```
📦 [prodotto] · lancio ([data])
🟢 da LP1 a LP4 · brief, modello, angolo e offerta
🟡 LP7 copertina · aspetta il tuo OK sull'opzione B
⚪ LP8 prodotto · parte con la copertina
🟡 LP13 canale · risposte di WhatsApp pronte, 2 post su 3
Prossimo: il tuo OK sulla copertina
```
