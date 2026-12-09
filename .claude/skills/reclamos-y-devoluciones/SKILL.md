---
name: reclamos-y-devoluciones
description: Elenca tutto quello che può finire con soldi restituiti (contestazioni nel sistema di pagamento, e-mail o messaggi che chiedono un rimborso, clienti che si aspettavano altro), propone cosa fare con ognuno con il suo codice e agisce solo con un ordine esplicito, uno alla volta, dal canale giusto. Usala quando dicono «ci sono reclami?», «R3 rimborsa», «vogliono indietro i soldi», «si aspettava un'altra cosa», «quanti rimborsi ci sono stati questo mese?», e quando la casella o un DM passano un reclamo.
---

# Reclami e rimborsi

**Nessun reclamo resta aperto senza che lo si veda, ogni rimborso si fa una volta sola, dal canale giusto, senza togliere al cliente quello che ha già, e il messaggio che riceve lo tranquillizza.** Il reclamo è quello che costa: soldi, tempo e reputazione.

## Non si discute

- **Un rimborso ha bisogno di un ordine esplicito del titolare, per ogni caso, mai in blocco né per deduzione.** «Rimborsa tutti e tre» non vale: ognuno si conferma con il suo codice.
- **L'ordine non si annulla mai** se questo toglie l'accesso al prodotto o al servizio: si restituiscono i soldi e il cliente tiene quello che aveva. (In quasi tutti i sistemi di pagamento e negozi online, «annulla» e «rimborsa» sono pulsanti diversi.)
- **Una contestazione aperta nel sistema di pagamento si risolve lì** (Stripe, PayPal, il tuo negozio online): se c'è una mediazione o una disputa aperta, un rimborso fatto da un'altra parte viene rifiutato o si conta due volte.
- **Uno storno della banca (chargeback) non si contesta né si rimborsa di nuovo:** sono già soldi restituiti. Si annota e si va avanti.
- L'assistente legge i sistemi di pagamento; **il pulsante del rimborso lo preme il titolare**, salvo che esista uno script tuo provato e il titolare dia l'ordine con il codice.

## Passo 1 · Elencare

1. Fonti: la casella delle contestazioni o dispute di ogni sistema di pagamento e negozio che usi (guardale dal loro pannello o con un connettore in sola lettura), più quello che arriva per e-mail (`casilla-de-soporte`), DM o commento (`comentarios-y-dms`) chiedendo i soldi o aspettandosi altro.
2. Ogni caso con il suo **R#** (numerati in ordine nel mese), ordine o pagamento, importo e valuta, prodotto, cosa chiede il cliente e **da quanto aspetta**. Il registro sta in `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Per guardarne uno: la sua riga, senza dati delle carte.

## Passo 2 · Cosa si propone in ogni caso

| Caso | Cosa si propone | Da dove |
|---|---|---|
| **Contestazione o mediazione aperta nel sistema di pagamento** | «R1: lo rimborso, OK?», come quello che si farà, non come una domanda aperta. Combattere una mediazione per un importo piccolo quasi sempre finisce per costare di più | Dal sistema di pagamento |
| **Storno della banca** | Una riga, ⏸️. Niente rimborso, niente lotta, niente messaggio | Niente |
| **Si aspettava un'altra cosa** (un oggetto fisico, un altro servizio) | Rimborso + breve messaggio di scuse, **doppio OK:** uno prima di rimborsare, un altro prima di mandare il messaggio | Da dove hai incassato |
| **Chiede i soldi senza contestazione aperta** («mi sono pentito», «non mi serve») | Dentro il tuo periodo di garanzia (e il diritto di recesso, se si applica): rimborso su richiesta, con il suo R#. Fuori dal periodo: decide il titolare caso per caso; l'assistente porta i dati (quando ha comprato, se ha usato il prodotto) | Da dove hai incassato |
| **Lamentela senza chiedere i soldi** | Una risposta umana, lo stesso giorno, con una soluzione concreta (`casilla-de-soporte`, struttura della bozza). Se in 2 messaggi non si risolve, offrire il rimborso | E-mail o WhatsApp |
| **Disputa con carta su Stripe o simili** | Si elenca. Se hai prove chiare (consegna confermata, uso), si presentano; se no, si accetta. Decide il titolare | Dal sistema di pagamento |

- **Non richiedere** cosa si aspettava di ricevere. Se è chiaro, si risolve; se no, lo guarda il titolare.
- Se è chiaro che si aspettava un'altra cosa, il rimborso va avanti senza farlo aspettare.

## Passo 3 · Prima di agire

1. **È già stato rimborsato?** Guarda il sistema di pagamento dal vivo e `reclamos.csv`. Un rimborso fatto due volte sono soldi regalati.
2. **L'impronta:** mostra al titolare ordine, importo, valuta, data, prodotto e se c'è una contestazione aperta o «NESSUNA CONTESTAZIONE». E la domanda: «R3: rimborso tutto [importo], OK?».
3. Con «R3 rimborsa», si fa quello e solo quello, per l'importo intero (un rimborso parziale si chiede a parte, con un importo esplicito) e nella valuta in cui ha pagato.

## Passo 4 · Dopo il rimborso

- Verifica dal vivo che risulti rimborsato e rispondi con il risultato.
- **Il messaggio al cliente, con il suo ordine** (il secondo del doppio OK): prima le scuse, conferma del rimborso con il tempo che ci mette ad apparire sulla carta (lo dice il sistema di pagamento: da 5 a 10 giorni lavorativi è normale) e una porta aperta. Se il cliente tiene il prodotto, dillo come la cosa normale («la guida resta tua»). Registro della scheda, firma dell'attività. Sempre bozza.
- Per la fatturazione, la nota di credito: una riga in `clientes-privado/pendientes.md` per il commercialista.
- Aggiorna `reclamos.csv` e, se esiste, la riga del cliente in `seguimiento.csv`.

## Passo 5 · Il tasso del mese

«Quanti rimborsi ci sono stati questo mese?» → rimborsi del mese sulle vendite del mese, per sistema di pagamento, con i motivi raggruppati. È il numero che ti dice se c'è un problema di aspettative (quello che promettono la pagina o l'annuncio non è quello che arriva) o di prodotto. Oltre il 3-5 % nei prodotti digitali chiede di guardare prima la pagina di vendita.

## Regole

- [ ] Prima i reclami, in ogni giro e nell'avviso del mattino.
- [ ] Contestazione aperta nel sistema di pagamento: rimborso proposto come un fatto, non presentato come domanda.
- [ ] Storno della banca: ⏸️, niente di più.
- [ ] Ordine esplicito per ogni rimborso, uno alla volta, con il suo R#. Mai in blocco.
- [ ] Mai annullare un ordine in un modo che tolga l'accesso. Mai un rimborso parziale senza importo esplicito.
- [ ] Prima di agire, controlla se è già stato rimborsato.
- [ ] Si aspettava un'altra cosa: doppio OK; messaggio di scuse senza la frase «non facciamo…».
- [ ] Mai dati delle carte nella chat, nel resoconto o in un file.
- [ ] Vocabolario tranquillo: i dati come sono, il tono senza drammi.
