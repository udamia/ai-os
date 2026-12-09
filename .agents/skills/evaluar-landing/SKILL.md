---
name: evaluar-landing
description: Rivede una pagina di vendita come la vedrebbe chi non l'ha scritta, con una lista di controllo fissa, e restituisce OK o NON VA con le correzioni. Usala quando dicono «valuta la landing», «controlla la mia pagina», «è pronta da pubblicare?», «rivedi la landing per gli annunci», «passale il revisore», prima di pubblicare qualsiasi pagina nuova o modificata e prima di pagare annunci che portano traffico lì. La esegue il subagente revisor-de-landing o una chat nuova; mai chi l'ha scritta.
---

# Il valutatore della pagina di vendita

**Chi scrive non può giudicare quello che ha scritto.** Questa Skill la esegue un altro: il subagente `revisor-de-landing`, oppure un'altra conversazione. Riceve solo tre cose: l'HTML (o l'indirizzo pubblicato), la scheda dell'attività e questa lista di controllo. Non riceve la conversazione in cui la pagina è nata.

Il valutatore **non sistema:** misura, guarda e restituisce il resoconto. Le correzioni le fa chi l'ha scritta, e si valuta di nuovo tutta la versione nuova.

## Passo 1 · I controlli della macchina

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

Se dice NON VA, il verdetto è già NON VA: elenca i suoi punti e continua comunque con il Passo 2, così si restituisce tutto insieme.

## Passo 2 · I controlli bloccanti (se uno non passa, NON VA)

| Codice | Cosa controlla |
|---|---|
| E1 | **Una promessa concreta nel titolo:** dice cosa ottiene il cliente, per chi è e (se si può) in quanto tempo. «Soluzioni integrate» non passa |
| E2 | **Niente di inventato che si possa verificare:** testimonianze, numero di clienti, anni, loghi, premi, «come visto su». Se non c'è una fonte vera, si toglie |
| E3 | **Solo i prezzi della scheda,** e quello che la pagina promette come incluso è quello che il servizio include |
| E4 | **Un solo registro** (tu o Lei) dall'inizio alla fine, anche nel `<title>` e nel testo precompilato di WhatsApp |
| E5 | **Niente urgenza o scarsità inventate:** conti alla rovescia, «ne restano solo 3», «solo oggi» |
| E6 | **Una sola chiamata all'azione,** ripetuta, che porta a WhatsApp (o al calendario delle prenotazioni) e funziona |
| E7 | **La garanzia si rispetta davvero** ed è scritta uguale a quella della scheda |
| E8 | **Nessuna promessa che la legge o le piattaforme di annunci rifiutano:** risultati garantiti su salute, soldi, corpo; affermazioni sulla situazione personale di chi legge («il tuo debito», «il tuo dolore»); confronti con concorrenti nominati |
| E9 | **Nessun dato di terzi:** nomi completi di clienti senza permesso, foto di persone senza permesso |
| E10 | **Si legge bene sul telefono:** titoli che non vanno a capo in modo strano, pulsanti che ci stanno, testo di 16 px o più (controlla a 390 px di larghezza se puoi fare una schermata) |

## Passo 3 · I criteri non bloccanti (si segnalano, non fermano)

- B1 La prima schermata si capisce in 3 secondi senza scorrere.
- B2 Il problema è raccontato con le parole del cliente, non del professionista.
- B3 I 3 passi sono azioni, non aggettivi.
- B4 C'è una prova sociale o un impegno che la sostituisce con onestà.
- B5 Le domande frequenti rispondono alle obiezioni vere (prezzo, tempi, e se non funziona, dove).
- B6 C'è una sola idea per blocco e nessun blocco supera le 120 parole.
- B7 Il piè di pagina ha nome, città, contatto e, se c'è, la partita IVA.

## Passo 4 · Il verdetto

```
Landing · [nome] · [data]
VERDETTO: OK / NON VA
Macchina: OK / NON VA (N punti)
Bloccanti: 10/10 (oppure quali non passano, con il loro codice e una riga)
Non bloccanti: B1-B7 in verde (oppure quale e perché)
Da sistemare prima di pubblicare:
1. E3: il «da 180 €» del B5 non è nella scheda
2. ...
Suggerimenti (non fermano):
1. B2: ...
```

Si pubblica (o si fa pubblicità) solo con OK. Se quello che non passa è una decisione dichiarata del titolare («voglio il prezzo lo stesso»), si annota come sua decisione in `decisiones/registro.md` e si pubblica.

## Per gli annunci (quando chiedono «rivedila per gli annunci»)

Aggiungi: E8 si guarda con la lente (le piattaforme rifiutano promesse su salute, soldi e caratteristiche personali); la pagina si carica veloce (niente immagini oltre i 300 KB); quello che dice l'annuncio lo dice anche la pagina nella prima schermata; e il pulsante di WhatsApp ha un testo precompilato per sapere che arrivano dall'annuncio.
