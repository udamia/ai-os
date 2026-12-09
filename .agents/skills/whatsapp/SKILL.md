---
name: whatsapp
description: Fa rispondere WhatsApp con i prezzi, gli orari e il modo di parlare della scheda dell'attività. Usala quando dicono «prepara le mie risposte di WhatsApp», «WhatsApp che risponde da solo», «messaggio di benvenuto», «risposte rapide», «voglio un bot di WhatsApp», «prepara la scheda per il flusso», «prepara il prompt del bot». Il livello 1 scrive whatsapp/mis-respuestas.md; il livello 2 la scheda del flusso per Make, Zapier o n8n; il livello 3 il prompt del bot con Claude. Non collega account e non tocca token.
---

# Il WhatsApp che risponde

Prima leggi `whatsapp/LEEME.md` (i tre livelli) e `contexto/ficha-del-negocio.md`. Se la scheda ha [parentesi quadre] in prezzi, orari o domande frequenti, fermati e chiedi prima quel dato: un bot con dei buchi inventa.

## Livello 1 · «Prepara le mie risposte di WhatsApp»

1. Leggi `contexto/voz.md` (tu o Lei, tono, saluto, parole che non si usano) e il messaggio vero incollato lì.
2. Compila tutto `whatsapp/mis-respuestas.md`: profilo, benvenuto, assenza e la tabella delle risposte rapide. Regole:
   - Ogni risposta, da 2 a 5 righe. Si legge sul telefono. Al massimo un'emoji, e solo se la voce le usa.
   - **Prezzi:** solo quelli della scheda. Quelli «indicativi» vanno come «a partire da». Se non ci sono prezzi, `/precios` dice come si fanno i preventivi e quanto ci vuole.
   - **Scorciatoie:** una parola, senza accenti né spazi. Le domande frequenti della scheda sostituiscono `/faq1`… con una scorciatoia che le nomina (`/parcheggio`, `/garanzia`).
   - Quello che la scheda passa a una persona non ha risposta automatica, tranne `/reclamo` o `/nose`.
   - Niente «gentile cliente», niente promesse, niente diagnosi.
3. Mostra il benvenuto, l'assenza e 3 risposte, e chiedi: «Ti somiglia? Dimmi cosa cambieresti.» Sistema e salva.
4. Spiegagli come incollarle (`whatsapp/LEEME.md`, livello 1, passi da 1 a 7) in 5 righe, e che il video 1 lo mostra.
5. Annota in `decisiones/registro.md`: «[data] · Risposte di WhatsApp v1 preparate dalla scheda».

## Livello 2 · «Prepara la scheda per il flusso»

Scrivi `whatsapp/flujos/ficha-del-flujo.md` con:

1. **La tabella dei rami:** per ogni risposta rapida, le parole chiave in minuscolo e senza accenti (almeno 5 per ramo, con le varianti che usa la gente: «quanto costa», «prezzo?», «quanto chiedi»).
2. **Il testo esatto** di ogni risposta (copiato da `mis-respuestas.md`).
3. **La lista rossa:** parole a cui non si risponde in automatico (reclamo, rimborso, truffa, urgente, dolore, denuncia…) e cosa fa il flusso (avviso urgente).
4. **I campi del foglio:** i nomi delle colonne di `plantillas/seguimiento-clientes.csv`, perché il flusso scriva come l'avviso del mattino.
5. **Quale avviso riceve il titolare** e dove (Telegram, e-mail o foglio), secondo quello che usa già (`contexto/sobre-mi.md`).

Poi, se lo chiede, accompagnalo in `whatsapp/flujos/flujo-faq.md` blocco per blocco. **Token, ID e chiavi si incollano in Make, Zapier o n8n; se ne incolla uno nella chat, digli di cancellarlo da lì e di cambiarlo in Meta** (un token in una chat si considera finito in giro).

## Livello 3 · «Prepara il prompt del bot»

1. Compila `whatsapp/flujos/prompt-del-bot.md` con la scheda. Il blocco «LE UNICHE COSE CHE SAI» contiene solo quello che c'è nella scheda, parola per parola.
2. Provalo tu: prendi 15 messaggi di clienti (inventati ma realistici, senza nomi), rispondi come risponderebbe il prompt e mostra la tabella messaggio → risposta o DERIVAR (passa a una persona). Quelli che non sono nella scheda e le trappole devono dare DERIVAR.
3. Spiega la settimana in ombra e il limite di spesa della chiave (`apis/LEEME.md`). Questo assistente non chiede la chiave e qui non si salva.

## Manutenzione

- «Ho cambiato i prezzi» → prima si aggiorna la scheda, poi si rigenerano `mis-respuestas.md` e, se esistono, `ficha-del-flujo.md` e `prompt-del-bot.md`. Di' quali risposte sono cambiate.
- Una volta al mese: «che domande nuove sono arrivate?» → si aggiungono alla scheda e alle risposte.

## Cosa non fa questa Skill

- Non legge WhatsApp né manda messaggi: non c'è un connettore. Quello che arriva lo vedi tu (o ti avvisa il flusso del livello 2).
- Non crea account su Meta o Make. Guida, non opera.
- Non inventa prezzi né regole.
