---
name: tapas-y-mockups
description: Copertine di guide, bonus e prodotti digitali, il mockup quadrato del prodotto o del pacchetto, l'infografica «tutto quello che ricevi dentro» e la copertina in un'altra lingua, fatte con uno strumento di immagini con l'IA partendo da uno stile approvato, prima un campione e con un foglio numerato per approvare. Usala quando dicono «fai la copertina», «il mockup del pacchetto», «rifai i mockup con lo stesso stile», «l'immagine di tutto quello che c'è dentro», «traduci la copertina in [lingua]».
---

# Copertine e mockup

Una copertina vende prima che si legga una riga. Questa Skill parte da uno stile approvato e da lì costruisce tutta la famiglia (bonus, pacchetto, infografica, lingue), con un campione prima e un foglio numerato per approvare tutto insieme.

## Passo 0 · Leggere quello che c'è

- Lo stile approvato: `trabajos/<producto>/marca/estilo.txt` (palette, caratteri, mockup, logo, cosa è vietato). Se non esiste, si fa prima (qui sotto, «Il file dello stile»).
- La copertina principale, il logo vero e, se è un negozio che vende già, i mockup pubblicati come riferimento.
- **Misura prima di chiedere** se l'immagine va in un posto già costruito: a che dimensione si mostra, che palette ha intorno, dove cade scorrendo sul telefono. Senza questo, si chiede a caso.

## Il file dello stile (una volta per prodotto)

`marca/estilo.txt`: formato del mockup (quadrato 1:1 con il libro in piedi, intero e con aria intorno), palette (3 colori con i loro codici), caratteri (uno per i titoli, uno per il testo), trattamento del logo (l'immagine vera allegata e descritta a parole, perché l'IA inventa lettere se vede solo l'immagine), elemento visivo ricorrente, e cosa è vietato: schedine bianche con icone («sembra fatto con l'IA»), «più venduto», numeri, prezzi, loghi di altri marchi, facce riconoscibili, filigrane, banconote e simboli di denaro se il tema sono i soldi.

Si prepara alla fermata P3 di `ebook-de-cero`: un'immagine con 3 opzioni A, B, C e una riga per opzione. Se ne sceglie una. **Ogni immagine successiva parte da quel file**, anche se è in un'altra chat o in un altro giorno.

## Passo 1 · La richiesta di ogni pezzo

Ogni richiesta allo strumento di immagini porta, in quest'ordine:

1. **Formato:** «UNA sola immagine quadrata 1:1», con il libro rettangolare in piedi (A4), intero e con aria intorno. Mai un collage. «Non fare domande.»
2. **Famiglia:** immagine di riferimento = la copertina principale. «Fai UN ALTRO libro della STESSA collana»: stesso mockup, caratteri, gerarchia, logo e dorso; cambiano la parola grande, il sottotitolo, la palette e l'elemento visivo, **chiaramente diversi** dal principale.
3. **Testi esatti, lettera per lettera,** nella lingua e nel registro del mercato. Il tema o la destinazione è l'elemento più grande e si legge in una miniatura sul telefono.
4. **Il logo vero** come immagine e descritto a parole.
5. **Cosa è vietato** dal file dello stile.

**Ogni opzione basata su un riferimento vero** (una copertina che vende nel tuo settore): se ne prendono la struttura e la meccanica, mai il marchio, il logo o le immagini.

## Passo 2 · Prima un campione (🛑)

- Fai **una** copertina, guardala e mandala da sola. Con l'OK, il resto senza fermarsi.
- Se non piace, si rifà il disegno **dentro lo stile approvato**, non si cambia stile.
- Se ci sono dubbi di design, 3 opzioni in un solo foglio. Mai meno di 3 quando si chiede un confronto.

## Passo 3 · Mockup del pacchetto e infografica

- **Pacchetto:** le copertine vere come immagini di riferimento. Se lo strumento deforma o inventa copertine, la via sicura è chiedergli solo la scena vuota (studio, tavolo) e incollare le copertine vere con uno script di immagini (PIL/Pillow). Sfondo sobrio; niente neon.
- **«Tutto quello che ricevi dentro»:** quadrata, sfondo chiaro; in alto «ECCO TUTTO QUELLO CHE RICEVI DENTRO» (DENTRO enorme); il prodotto principale su un piedistallo; schede numerate dei bonus con una mini anteprima; una fascia di icone in basso. **Il numero in evidenza è il totale del pacchetto**, contando i bonus. Niente cifre inventate come «2.500+ clienti». Testimonianze solo se vere o etichettate.

## Passo 4 · Copertina in un'altra lingua

- Prima guarda se è già fatta.
- **Dai allo strumento la copertina intera, con i testi esatti in quella lingua, e chiedigli di farla nell'altra lingua.** Niente toppe di testo sopra l'immagine.
- Si rifà per errori veri (parola scritta male, lettere doppie, logo sbagliato), **non per un accento**. La correzione: la copertina generata come riferimento e una richiesta di correggere solo quella parola.
- I dettagli locali si adattano (uno strumento che lì non esiste si sostituisce con quello che c'è).

## Passo 5 · Revisione, lettera per lettera

- Ogni pezzo a grandezza piena: titolo, sottotitolo, dorso, logo, riflessi (lì compare il testo fantasma).
- **Prova della miniatura a 384 px di larghezza:** il tema si legge per primo; tutto il testo si giudica lì, non sullo schermo grande.
- **Risoluzione:** almeno il doppio della larghezza a cui si mostrerà (i telefoni sono retina). Una scheda prodotto mostrata a 300 px ha bisogno di 600 px o più.
- Palette dentro le famiglie di colore dello stile; nei settori seri, accenti poco saturi.
- Errori tipici: dita in più, testo deformato, lettere inventate nel logo, copertine inventate nel mockup, facce riconoscibili.
- **Le copertine non si rattoppano mai a mano:** se una non va, si richiede intera. L'unica eccezione: togliere la nota a piè di pagina che lo strumento a volte aggiunge, dipingendo quell'angolo con lo sfondo.
- Non si manda niente di incompleto.

## Passo 6 · Foglio e approvazione (🛑)

Un foglio numerato con tutti i pezzi (lo prepara uno script di immagini in un minuto), con il riferimento accanto se è la stessa famiglia. Il titolare risponde con il numero: «OK», «rifai 3 e 5».

## Passo 7 · Salvare e caricare

- Approvati: in `trabajos/<producto>/productos/` **con un nome descrittivo** («mockup pack.png», «bono 2 - plantillas.png»), mai il nome che dà lo strumento (dice con cosa è stato fatto). Gli scarti vanno in `descartados/`.
- Caricare in un negozio che vende già: con un ordine esplicito, uno alla volta, solo l'immagine (titolo, prezzo e file non si toccano), e verifica da fuori che si veda quella nuova.

## Lista di controllo

- [ ] Parte dallo stile approvato; stessa famiglia e diverso insieme.
- [ ] 1:1 con il libro in piedi, intero e con aria intorno.
- [ ] Testi esatti, nella lingua e nel registro del mercato.
- [ ] Tema o destinazione come elemento più grande, leggibile a 384 px.
- [ ] Risoluzione 2× la larghezza a cui si mostra.
- [ ] Ogni immagine aperta e guardata prima di dire che è fatta.
- [ ] Logo vero, senza lettere inventate.
- [ ] Niente prezzo, niente «più venduto», niente cifre inventate, niente schedine con icone, niente loghi di altri marchi né facce riconoscibili.
- [ ] Nessuna copertina rattoppata a mano.
- [ ] Infografica con il totale del pacchetto.
- [ ] Nome descrittivo al salvataggio.
