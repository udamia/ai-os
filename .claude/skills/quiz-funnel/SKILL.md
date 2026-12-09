---
name: quiz-funnel
description: Prepara un quiz di vendita (da 15 a 25 schermate che fanno una diagnosi e finiscono nella tua offerta) o un quiz che qualifica (da 8 a 12 domande e poi la pagina), con il copione delle schermate, le immagini, l'offerta allineata e la misurazione per tappe. Usala quando dicono «fammi un quiz», «un test per la mia pagina», «trasformalo in un quiz», «dove si perde la gente nel quiz», «misura il quiz». Prima si valida con una pagina semplice; un quiz moltiplica, non salva.
---

# Quiz funnel

Un quiz converte meglio di una pagina quando il problema del cliente «si può diagnosticare» (che tipo di pelle hai?, cosa ti blocca con il computer?, quale piano fa per te?), il prodotto si spiega dentro il quiz e il prezzo è basso. Se queste tre cose non ci sono, è una pagina con domande, e conviene `landing-de-venta`.

## Le due architetture

| Metodo | Quando | Schermate |
|---|---|---|
| **1 · Il quiz vende** | Si spiega dentro il quiz e il prezzo è basso | Da 15 a 25, dritte all'offerta e al pulsante di pagamento o di WhatsApp |
| **2 · Il quiz qualifica** | Servizio su misura, prezzo alto, serve una conversazione | Da 8 a 12 domande e poi una pagina o WhatsApp con il risultato |

Di base: 1 se vendi qualcosa di digitale o standard; 2 se vendi un servizio professionale.

## Fermate

| 🛑 | Cosa si approva | Cosa si manda |
|---|---|---|
| Q0 💲 | Brief dell'offerta: cosa, a chi, prezzo, cosa NON si promette, la voce | Il brief nel messaggio (`brief-angulo-oferta`) |
| Q1 | L'angolo, con la voce del cliente e lo smontaggio di un quiz che funziona già nel tuo settore | 5 righe e il file |
| Q2 | Il copione delle schermate, come testo | `trabajos/<quiz>/guion.md` |
| Q3 | Le schermate viste alla larghezza di un telefono, per movimento | Schermate o PDF |
| Q4 | Le immagini delle opzioni: una come campione, poi tutte | Immagine e foglio |
| Q5 💲 | L'offerta allineata con il pagamento: nomi, bonus, garanzia e prezzo uguali nel quiz e nel pagamento | Tabella breve |
| Q6 | La prova dall'inizio alla fine | Resoconto con 🟢 e 🔴 |
| Q7 | Pubblicare | Con un ordine esplicito |

## I sette movimenti del copione (comanda l'ordine, non il numero di schermate)

1. **Entrata:** la promessa dell'annuncio ripetuta nella schermata 1 («Scopri in 2 minuti quale…»). Un pulsante «Inizia».
2. **Segmentazione:** da 1 a 3 domande su chi è (età, situazione, professione). Una domanda mentale per schermata, massimo 6 opzioni, ogni opzione con un'immagine a sé.
3. **Dolori:** da 3 a 5 domande su cosa gli succede. Ogni 3, una schermata breve di sollievo («Tranquillo: il 70 % di chi risponde così è nella stessa situazione, e c'è una soluzione»). Mai affermare niente di medico o personale come una diagnosi vera.
4. **Desiderio:** 1 o 2 domande su dove vuole arrivare.
5. **Autorità e prove:** solo con credenziali verificabili e testimonianze vere con permesso. Senza, si salta.
6. **Caricamento e diagnosi:** una schermata «sto mettendo insieme le tue risposte» (mai «sto analizzando»: non è un'analisi clinica), e il risultato con un nome suo («Il tuo profilo: la persona ordinata che si blocca con la tecnologia»), spiegato come frutto delle sue risposte.
7. **Offerta:** cosa include, per quale profilo, il prezzo letto dal tuo sistema di pagamento (non scritto a mano), garanzia, un solo pulsante.

Testi: un solo dato di prova sociale, e vero; niente emoji in autorità, diagnosi e prezzo; un solo registro; il genere secondo la risposta quando la lingua lo chiede (in italiano, «pronto/pronta»).

## Parte tecnica (quello che lo fa funzionare)

- Ogni schermata con un solo pulsante per andare avanti. Due modi di andare avanti fanno saltare schermate.
- Le risposte si salvano nella sessione del browser e il risultato si calcola da quelle, non a caso.
- **Il prezzo si legge dalla pagina di pagamento**, non si scrive nel quiz: così cambia in un solo posto.
- I parametri dell'annuncio (da dove arriva) passano al pulsante finale: senza, non sai quale annuncio ha venduto.
- Immagini delle opzioni: foto a sé senza testo né interfaccia, caricate dove è ospitato il quiz, mai collegate da un altro sito.
- Se lo costruisci con uno strumento di quiz (ce ne sono diversi senza codice), segui il suo costruttore; se lo fa l'assistente in HTML, un file per schermata e una prova automatica che percorre ogni strada.

## Q6 · La prova prima di pubblicare

- Percorri tutto il quiz per 3 strade diverse sul telefono: niente errori, niente pulsanti morti, il risultato cambia con le risposte.
- Schermata del prezzo: il numero giusto e nella valuta del Paese; con un nome con accenti e virgolette nei campi; tornare indietro e ricaricare non rompe niente.
- Un acquisto o un invio di prova vero dall'inizio alla fine (con la tua carta o un coupon al 100 %).

## Misurare e migliorare (quello che non fa quasi nessuno)

| Tappa | Obiettivo indicativo |
|---|---|
| Arriva → inizia | ≥ 60 % |
| Completa il quiz | ≥ 50 % |
| Lascia l'e-mail (se si chiede) | ≥ 40 % di chi finisce |
| Risultato → pulsante di pagamento | ≥ 25 % |
| Pagamento → acquisto | ≥ 10 % |

Regole per decidere, in ordine: si ottimizza vendita per visita, non completamento · cade nella schermata 1 → si riscrive la schermata 1 · cade a metà → quella domanda non serve · completamento alto e poche vendite → diagnosi e offerta · dall'e-mail all'acquisto sotto il 3 % → l'offerta, non il traffico. **Una variabile per prova**, annotata in `trabajos/<quiz>/pruebas.csv` (data, cosa A, cosa B, metrica, risultato, decisione). Aspetta 2 o 3 giorni di traffico prima di toccare niente. Se il quiz raccoglie e-mail, servono l'informativa privacy e il consenso per mandare promozioni (GDPR).
