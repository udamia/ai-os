---
name: landing-de-venta
description: Prepara, sistema o traduce la pagina di vendita dell'attività in un pomeriggio, partendo dalla scheda e dal modello di landing/. Usala quando dicono «fammi la pagina di vendita», «fammi la landing», «voglio una pagina per vendere X», «cambia [qualcosa] nella landing», «traduci la landing in [lingua]», «rifai la pagina». Scrive trabajos/landing/index.html, la controlla con herramientas/revisar_landing.py e con il revisor-de-landing, e spiega come pubblicarla (landing/publicar.md). Non pubblica da sola.
---

# La pagina di vendita

Leggi `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` e `contexto/negocio.md`. Se la scheda ha [parentesi quadre] in prezzi o orari, chiedi quel dato prima di scrivere.

## Le 3 regole che non si discutono

1. **Niente di inventato:** né testimonianze, né numeri («500+ clienti»), né loghi, né urgenza. Se non c'è un dato vero, la sezione si adatta o si nasconde (`clase_testimonios` = `oculto`).
2. **Prezzi solo dalla scheda.** I prezzi «indicativi» vanno come «a partire da» o «preventivo gratuito».
3. **Una sola chiamata all'azione,** ripetuta: il pulsante di WhatsApp (`https://wa.me/<numero>?text=<messaggio precompilato>`), in alto, a metà, nell'offerta, alla chiusura e fluttuante. Il testo del pulsante dice cosa succede quando lo tocchi: «Chiedi un preventivo su WhatsApp», non «Invia».

## Passo 1 · Le 5 domande (una alla volta)

1. A chi ti rivolgi? (una persona concreta: «titolari di piccoli negozi che restano indietro con le pratiche»)
2. Quale problema gli risolvi, con le parole che usa quella persona quando ti chiama?
3. Qual è il servizio principale che vuoi vendere con questa pagina? (uno; gli altri vanno nelle domande frequenti)
4. Che prove hai? (anni, numero vero di clienti o lavori, testimonianze con permesso, foto di lavori)
5. Che garanzia o impegno dai? (dalla scheda: rimborso, revisione gratuita, «se non sei contento…»)

Il resto esce dalla scheda: nome, città, orari, prezzi, metodi di pagamento, domande frequenti, WhatsApp, e-mail, tono.

## Passo 2 · Scrivere la pagina

Copia `landing/plantilla.html` in `trabajos/landing/index.html` e sostituisci **tutti** i `{{campos}}`. Guida per blocco:

| Blocco | Cosa va | Regola |
|---|---|---|
| B1 Promessa | `titulo_promesa`: risultato concreto + per chi + come o in quanto tempo («La tua contabilità in ordine, senza doverci pensare»). `subtitulo`: una frase che chiarisce. `etiqueta_arriba`: professione e zona | Niente aggettivi vuoti («i migliori»). Deve capirsi in 3 secondi |
| B2 Problema | 2 paragrafi brevi con le parole della domanda 2. Raccontato in generale, mai affermando qualcosa su chi legge | Senza spaventare: descrivere, non minacciare |
| B3 Soluzione | 3 passi: cosa fa il cliente, cosa fai tu, cosa ottiene | Verbi semplici |
| B4 Prove | 3 numeri **veri** (anni, lavori, zona) e fino a 3 testimonianze con nome e settore, **con permesso**. Se non ce ne sono, `clase_testimonios` = `oculto` e `nota_prueba` = «Le nostre prime testimonianze, a breve» | Mai inventate |
| B5 Offerta | Il servizio principale con 4 cose che include; `precio_texto` dalla scheda («A partire da X €», «Preventivo gratuito»); `condiciones_precio` (acconto, validità, IVA inclusa o esclusa) | Quello che non include va nelle domande frequenti |
| B6 Garanzia | Quella della domanda 5, in 2 righe | Solo se si rispetta davvero |
| B7 Chi sono | Chi sei, anni, perché fai questo, in prima persona, 4 righe | Nessun titolo inventato |
| B8 Domande | Le 5 della scheda | Esattamente come le rispondi tu |
| B9 Chiusura | Ripete la promessa con altre parole + pulsante + orari e zona | |
| Colori | `color_marca` e `color_marca_oscuro`: se non c'è un marchio, un blu o un verde sobrio (`#1f5fbf` / `#174a94`) | Mai un rosso acceso per un servizio professionale |
| `link_whatsapp` | `https://wa.me/39XXXXXXXXXX?text=Ciao%2C%20ho%20visto%20la%20tua%20pagina%20e%20vorrei%20chiedere%20di%20[servizio]` (il numero della scheda, solo cifre con il prefisso 39; il testo codificato) | Il testo precompilato ti dice che arrivano dalla pagina |
| `pie_legal` | Nome, città e, se ce l'hai, la partita IVA (in Italia va indicata sul sito di chi ce l'ha) | Se aggiungi strumenti di misurazione o cookie non tecnici, servono banner e informativa privacy |

Registro: quello della scheda, **uno solo in tutta la pagina.** In italiano, scegli tu o Lei e tienilo fino al pulsante e al testo di WhatsApp.

## Passo 3 · Guardare e correggere

1. Esegui `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Sistema finché non dice OK.
2. Mostra al titolare il testo di ogni blocco, numerato da B1 a B9 (non l'HTML). Se puoi fotografare la pagina alla larghezza di un telefono (390 px), meglio: un'immagine per blocco.
3. I ritocchi arrivano per numero («B2 più corto»). Applicali, ripassa il revisore e mostra solo quello che è cambiato.

## Passo 4 · Il revisore che non l'ha scritta

Prima di pubblicare, lancia il subagente `revisor-de-landing` con l'HTML, la scheda e l'elenco dei criteri di `evaluar-landing`. Si pubblica solo con **OK**. Se dice NON VA, si sistema e si ripassa tutta la revisione.

## Passo 5 · Pubblicare

Spiega l'opzione 1 di `landing/publicar.md` (Netlify Drop) in 4 righe, o l'opzione 2 se usa già GitHub. **Pubblicare spetta al titolare** (trascina la cartella), salvo che ti chieda di fare il commit nel suo repository di GitHub Pages, con il suo OK esplicito.

## Modifiche e traduzioni

- «Cambia X» → modifica solo quello, ripassa il revisore e digli di trascinare di nuovo la cartella. Salva la versione precedente in `archivo/landing-AAAA-MM-GG.html`.
- «Traducila in [lingua]» → copia in `trabajos/landing/<idioma>/index.html`, traduci **tutto** (anche `<title>`, il testo precompilato di WhatsApp e le domande), adatta valuta ed espressioni e passa il risultato dal `traductor-nativo`. Nessuna parola della lingua originale in vista.
- «Perché non mi scrive nessuno?» → prima di rifare la pagina, guarda se il collo di bottiglia è altrove: arriva gente (visite)? L'offerta è chiara? Il prezzo è in linea con il mercato? Cambiare la pagina senza dati è tempo perso. Proponi una sola cosa da provare alla volta.

## Cosa non fa

- Non inventa prove sociali né urgenza. Non usa prezzi fuori dalla scheda. Non pubblica da sola. Non aggiunge pixel o statistiche se non lo chiedono.
