---
name: traducir-libro
description: Traduce in un'altra lingua una guida, un ebook o un documento lungo già approvato, adattato al Paese (leggi, nomi, app che lì non ci sono, niente prezzi), a segmenti con un glossario, con controllo meccanico, revisione di un redattore madrelingua, copertina in quella lingua e PDF. Usala quando dicono «traduci [guida] in [lingua]», «passa il documento in inglese», «fai la versione per [Paese]», «copertine in [lingua]». Due strade, un PDF di testo con copertina (veloce, per provare un mercato) o un'edizione illustrata pagina per pagina.
---

# Tradurre un libro o un documento

Tradurre non è cambiare parole: è fare in modo che una persona di quel Paese lo legga come se fosse stato scritto lì. Per questo ci sono un glossario, l'adattamento al Paese, un controllo meccanico e un redattore madrelingua che rivede.

## Passo 0 · 🛑 TL0 · Brief (una schermata)

1. **Cosa si traduce, in quale lingua, per quale Paese.** La stessa lingua cambia da Paese a Paese (portoghese del Brasile o europeo; spagnolo del Messico o della Spagna; inglese americano o britannico).
2. **La strada:** A, PDF di testo con copertina (per provare se il mercato risponde: veloce ed economico), o B, edizione illustrata pagina per pagina (quando il mercato ha già venduto). Di base, A.
3. **L'origine:** la versione più rivista che hai. Se traduci in più lingue, conviene prima fare una versione pulita in inglese e tradurre da quella («ponte»): quello che era superato si sistema una volta, non in ogni lingua.
4. **Come si tratta chi legge** (formale o informale; alcune lingue hanno due forme, come il tu e il Lei in italiano) e il titolo di ogni capitolo.
5. **Cosa esiste già**, per non rifare niente.

## Passo 1 · Il glossario della lingua (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- **Registro** verso chi legge (e verso l'IA se il libro ha prompt: può essere diverso), le virgolette della lingua e il formato dei numeri.
- **Etichette fisse** del libro (GIORNO 1, «Risultato:», «Prova questo:») sempre uguali in tutto il libro.
- **Nomi propri e personaggi:** una tabella originale → locale, lo stesso nome in tutto il libro, città di quel Paese.
- **Dati del Paese:** legge sulla protezione dei dati e autorità locale (in Italia, il GDPR e il Garante privacy), numeri di emergenza (in Italia, il 112), «l'app della tua banca» invece di un servizio che lì non esiste, documento d'identità locale. **Niente leggi, articoli o cifre inventati:** se non c'è un equivalente sicuro, si resta sul generico.
- **App e strumenti che mancano o cambiano** in quella lingua o in quel Paese (menù in inglese, funzioni non disponibili). Quello che non si è potuto verificare si annota «da verificare» e il libro usa la formula «o un nome simile».
- **Niente prezzi né importi con valuta**, neanche negli esempi.

Si mostrano il glossario e i titoli. Chi approva: il titolare (o un madrelingua di fiducia).

## Passo 2 · Traduzione a segmenti

- Segmenti di massimo 30.000 caratteri; un subagente per segmento (o l'assistente uno alla volta), con l'istruzione: leggi il glossario e le regole prima di iniziare; **non si aggiunge, non si riassume e non si salta niente** (stessi titoli, elenchi, riquadri, prompt e tabelle dell'origine); che suoni nativo, non tradotto; il registro del glossario.
- Quello che non si tocca: la struttura del documento (titoli, segni di formato), la numerazione, i nomi dei file.

## Passo 3 · Controllo meccanico

- Stesso numero di titoli, elenchi, riquadri e prompt dell'origine, file per file (un piccolo script li conta). Differenze = segmento da rifare.
- Parole sparse nella lingua originale (cerca le 50 più comuni).
- Caratteri di sostituzione (�) e resti del Paese d'origine (valute, nomi di servizi).

## Passo 4 · Revisione da redattore madrelingua

- Un revisore per libro (due brevi insieme; uno lungo in due metà): il subagente `traductor-nativo`, con il Paese indicato. Corregge nel file, non riscrive.
- Cosa corregge di solito: importi con valuta negli esempi, declinazione di marchi e nomi, personaggi rimasti con il nome originale, genere misto in prima persona (si unifica in una sola forma), titoli diversi tra due metà dello stesso libro (il coordinatore li fa coincidere alla fine).
- Niente date di edizione, niente numeri di modello della chat, niente nomi del team.
- Ogni revisore risponde in 6 righe: cosa ha cambiato, con i conteggi, e **quali pulsanti o nomi sono rimasti senza verifica, app per app.** Questo va nel registro.

## Passo 5 · Copertina (🛑 TL2)

`tapas-y-mockups` Passo 4: la copertina intera allo strumento di immagini, con i testi esatti nella lingua; si rifà per errori veri, non per un accento. Revisione lettera per lettera, anche dei piccoli testi decorativi (timbri, dorso).

## Passo 6 · PDF e chiusura (🛑 TL3)

- PDF con indice, numeri di pagina e segnalibri (`ebook-de-cero`, «Il PDF»). I testi fissi del PDF (indice, «pagina») nella lingua.
- Controllo: segnalibri completi, ultimo capitolo presente, niente �, niente resti del Paese d'origine.
- Un foglio con 6 pagine in miniatura per controllare caratteri e a capo.
- Consegna: la cartella finale della lingua, il link provato senza accesso e l'elenco «da rivedere» (pulsanti non verificati, nomi locali dubbi).

**Si esce con quello che c'è:** i ritocchi fini per Paese si fanno se il mercato risponde; se non vende, non si ritocca niente.

## Strada B · Edizione illustrata

Quando il mercato ha già venduto: ogni pagina si rifà nello strumento di immagini **con la pagina finale dell'origine come unico riferimento** (esce identica, cambia solo la lingua), un pilota con la copertina più 2 pagine con OK prima del resto, due passate di revisione (lo strumento sbaglia nel 10-15 % delle pagine), numero di pagina messo in fase di montaggio del PDF, mai stampato nell'immagine.

## Regole

- [ ] Origine approvata. Non si aggiunge, non si riassume e non si salta niente.
- [ ] Niente prezzi né importi con valuta.
- [ ] Niente del Paese d'origine: personaggi, leggi, documenti, servizi.
- [ ] Niente di inventato: senza un dato sicuro per il Paese, si resta sul generico.
- [ ] Copertina intera, senza toppe.
- [ ] Pulsanti non verificati, annotati.
- [ ] Se la destinazione è l'italiano: tu o Lei, uno solo, dall'inizio alla fine. Se è l'inglese: ortografia americana o britannica, una sola. Se è lo spagnolo: voseo argentino, tuteo neutro o spagnolo di Spagna, uno solo.
