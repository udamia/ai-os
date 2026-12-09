# La tua pagina di vendita, fatta con l'IA in un pomeriggio

Una sola pagina che spiega cosa fai, per chi, perché fidarsi di te e come contattarti. Senza programmare: il tuo assistente la compila partendo dalla scheda dell'attività, tu la guardi sul telefono e la pubblichi gratis trascinando una cartella.

## Cosa c'è qui

| File | Cos'è |
|---|---|
| `plantilla.html` | La pagina vuota, con la struttura di vendita che funziona: promessa, problema, soluzione, prove, offerta, garanzia, pulsante. L'assistente sostituisce i `{{campi}}` |
| `publicar.md` | Come caricarla gratis, passo dopo passo, con tre opzioni |
| `../herramientas/revisar_landing.py` | Il controllo prima di pubblicare: che non resti nessun campo vuoto, che i pulsanti portino da qualche parte, che il link di WhatsApp sia scritto bene |

## I 4 passi

### 1 · Chiedila (10 minuti)

Al tuo assistente: **«Fammi la pagina di vendita»** (Skill `landing-de-venta`). Ti farà 5 domande (a chi ti rivolgi, quale problema gli risolvi, il servizio principale che vuoi vendere, che prove hai, che garanzia dai) e scriverà la pagina in `trabajos/landing/index.html` con i tuoi dati della scheda dell'attività.

### 2 · Guardala sul telefono (10 minuti)

L'assistente ti lascia le schermate di ogni sezione. Se vuoi vederla «dal vero»: apri `trabajos/landing/index.html` con un doppio clic sul computer, oppure pubblicala come bozza (il passo 4 con Netlify Drop richiede 1 minuto) e aprila dal telefono. Quasi tutti i tuoi clienti la vedranno da un telefono: giudicala lì.

Digli cosa cambiare con il numero del blocco: «B2 più corto», «B5 togli la seconda testimonianza». Ripeti finché non ti piace.

### 3 · Falla rivedere da chi non l'ha scritta (5 minuti)

«Passa il revisore alla landing» → il subagente `revisor-de-landing` esegue `herramientas/revisar_landing.py` e la guarda con giudizio: una promessa chiara, niente di inventato, un solo pulsante d'azione, prezzi solo dalla scheda dell'attività. Restituisce OK o NON VA con l'elenco. Si pubblica solo con OK.

### 4 · Pubblicala gratis (10 minuti)

`publicar.md`. La più facile: **Netlify Drop**, trascini la cartella e in un minuto hai un indirizzo pubblico con il lucchetto (https). Poi, se vuoi, il tuo dominio.

## Cosa ha la pagina e cosa no

**Ha:** un titolo che promette qualcosa di concreto, il problema che risolvi con le parole dei tuoi clienti, come lo risolvi in 3 passi, le prove (testimonianze vere con permesso, lavori fatti, anni di esperienza, numero di clienti se è vero), l'offerta (cosa include, prezzo di partenza o «preventivo gratuito»), la garanzia o l'impegno, le domande frequenti della tua scheda e **un pulsante verso il tuo WhatsApp** ripetuto in alto, a metà e in fondo. A piè di pagina, il nome dell'attività e, se ce l'hai, la partita IVA (in Italia va indicata sul sito di chi ha partita IVA).

**Non ha:** contatori finti, «solo 3 posti rimasti», testimonianze inventate, loghi di giornali dove non sei mai uscito, prezzi che non sono nella scheda, promesse di risultati che non puoi mantenere. Se ancora non hai testimonianze, la sezione dice «Cosa dice chi ha già lavorato con me» con lo spazio per le prime tre e intanto resta nascosta.

## I video di ogni passo (si registrano dopo)

- 📹 **«Chiedi la tua pagina»** (45 s): la conversazione con l'assistente, le 5 domande, il file che compare. *[segnaposto]*
- 📹 **«Guardala e sistemala a blocchi»** (45 s): aprire l'HTML, la vista sul telefono, «B3 più corto». *[segnaposto]*
- 📹 **«Pubblicala in un minuto»** (60 s): Netlify Drop, trascinare la cartella, il link, provarla sul telefono. *[segnaposto]*
- 📹 **«Il tuo dominio»** (60 s): comprare il dominio, i due record DNS, l'attesa. *[segnaposto]*

## Quando è già online

- Ogni modifica: «cambia il prezzo di X nella landing» → l'assistente modifica l'HTML, passa il revisore e ti dice di trascinare di nuovo la cartella (oppure lo fa da solo se usi GitHub Pages con il repository).
- Per sapere se funziona: quante persone ti hanno scritto su WhatsApp dicendo «ho visto la tua pagina». Annotalo in `clientes-privado/seguimiento.csv` con la nota «landing». Dopo un mese, chiedi «quanti sono arrivati dalla pagina?».
- Pubblicità: una pagina così è quello che serve prima di pagare annunci. Prima di fare pubblicità, chiedi all'assistente «rivedi la landing per gli annunci» (Skill `evaluar-landing`): controlla quello che le piattaforme di annunci rifiutano.
