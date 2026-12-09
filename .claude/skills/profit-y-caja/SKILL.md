---
name: profit-y-caja
description: Quanti soldi ha lasciato davvero il giorno, la settimana o il mese. Entrate reali incassate meno uscite reali pagate, per prodotto o servizio e per canale, con il libro cassa dell'attività aggiornato. Usala quando dicono «come siamo messi?», «quanto abbiamo guadagnato questo mese?», «il guadagno di ieri», «aggiorna la cassa», «questo numero non mi torna», «quanto mi ha lasciato ogni servizio?», «quanti soldi ci sono?». Non stima mai, se manca un dato lo dice.
---

# Guadagno e cassa

**Guadagno = quello che è entrato davvero meno quello che è uscito davvero.** Mai per media, mai con un cambio fisso, mai «più o meno». Se una fonte non risponde, il numero esce con quella fonte segnata come in sospeso, non con uno zero o un dato inventato.

## Dove stanno i numeri

- **La cassa:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` è `ingreso` (entrata) o `egreso` (uscita). Se usi un foglio di Google, stessa struttura, e l'assistente lo legge con il connettore.
- **Le fonti:** il sistema di pagamento (Stripe, PayPal, Satispay, il tuo negozio online), la banca, i contanti, la cassa piccola. Quello che il sistema di pagamento ti mostra come «netto» (dopo la sua commissione) è quello che è entrato. I rimborsi si sottraggono il giorno in cui si fanno.
- **Le uscite:** pubblicità (il pannello della piattaforma di annunci, giorno per giorno), materiali, fornitori, commissioni, spedizioni. I **costi fissi del mese** (affitto, stipendi, abbonamenti) non si sottraggono dal giorno: vanno al risultato del mese.

## Prima di dare un numero

1. **Quale giorno e quale taglio.** «Come siamo messi?» è oggi fino a quest'ora; «quello di ieri» è il giorno chiuso. Se non lo dicono, oggi.
2. **Mai un numero di prima.** Ogni volta che lo chiedono, si guarda di nuovo la fonte. Non quello della conversazione, non quello della cassa.
3. **Se c'è valuta estera,** il cambio reale del giorno dalla fonte che usi sempre (la stessa, annotata nella riga). Senza cambio, il numero esce nella valuta originale e si dice.

## P1 · Il guadagno del giorno

```
💰 [giorno] [data] · taglio alle [ora]

Entrate incassate: [importo] ([N] vendite · per canale: …)
Rimborsi: −[importo]
Uscite del giorno: −[importo] (pubblicità [x] · materiali [y] · commissioni [z])
GUADAGNO DEL GIORNO: [importo] 🟢/🔴

Per prodotto o servizio: [ognuno con vendite, entrate, spesa diretta e guadagno, anche se è a 0]
In sospeso: [fonte che non ha risposto, se c'è]
```

- **Tutti i prodotti o servizi, anche se sono a 0.** Uno che manca è un errore di registrazione, non uno zero.
- Se vendi in due circuiti (Italia ed estero, due negozi, due valute), **ognuno a parte e mai mescolati**; il totale in fondo, in una sola valuta con il cambio dichiarato.
- Le vendite di un annuncio si attribuiscono secondo quello che dicono il sistema di pagamento o il negozio (l'origine dell'ordine), non secondo quello che «sembra».

## P2 · Aggiornare la cassa

- Una riga per ogni movimento reale. L'assistente le propone dalle fonti; tu le confermi e lui le scrive. Non registra mai niente «a occhio».
- Una spesa senza ricevuta si registra lo stesso, con `comprobante` = «sin» (senza), e va nell'elenco per il commercialista.
- Un giorno chiuso non si riscrive: se un rimborso o una spesa arrivano tardi, **entrano come riga con la data di oggi e la nota «di competenza del [giorno]»**. Così resta la traccia.

## P3 · La settimana e il mese

```
📊 [mese]
Entrate incassate · Rimborsi · Spese dirette · GUADAGNO OPERATIVO
Costi fissi del mese (per categoria) · RISULTATO DEL MESE
Per prodotto o servizio: tabella
Per canale: tabella
Cosa ha lasciato di più · Cosa ha lasciato di meno · Cosa è cambiato rispetto al mese scorso
```

- Prima di chiudere un mese: controlla che ci siano tutte le spese (abbonamenti, commissioni bancarie, tasse pagate, F24). L'elenco degli abbonamenti sta in `contexto/ficha-del-negocio.md` o in `clientes-privado/suscripciones.md`.
- Se hai messo soldi di tasca tua, vanno a parte come «apporto», non come entrata.
- Il guadagno della cassa non è il reddito fiscale: imposte, contributi e IVA li calcola il commercialista.

## P4 · «Quanti soldi ci sono?» (formato fisso)

```
TOTALE: [somma di tutto]
Disponibile (oggi): banca [x] · sistema di pagamento già accreditato [y] · contanti [z]
Da incassare: sistema di pagamento in attesa di accredito [a] · clienti che devono [b] (da clientes-privado/cobros.csv)
Da pagare questa settimana: [c]
```

## P5 · Un numero che non torna

1. Da dove viene ogni versione (quale fonte, quale ora di taglio).
2. Guarda di nuovo la fonte dal vivo.
3. Le cause di sempre: lordo contro netto (il sistema di pagamento si tiene la commissione), il giorno dell'account pubblicitario contro il tuo (fusi orari), una vendita contata due volte (il negozio e il sistema di pagamento sono lo stesso pagamento), un rimborso già sottratto.
4. Rispondi in tre righe: il numero, da dove viene e perché è diverso.

## P6 · Controllo (una volta al mese, 20 minuti)

Ogni fonte contro la cassa: sistema di pagamento, banca, contanti, pannello degli annunci. Una tabella fonte per fonte, differenza e causa. Quello che non si spiega si dice così.

## Regole

- Guadagno = entrate reali meno uscite reali. Niente di stimato.
- Mai contare due volte lo stesso pagamento (negozio e sistema di pagamento).
- Circuiti e valute separati; il totale con il cambio dichiarato.
- Tutti i prodotti, anche se sono a 0.
- Senza fonte, «senza dato», mai zero.
- Questa Skill legge e aggiorna la cassa. Non tocca i sistemi di pagamento, non muove soldi e non paga.
- Dati dei clienti solo in `clientes-privado/`. I numeri dell'attività non si mandano via Telegram o e-mail salvo che tu lo chieda.
