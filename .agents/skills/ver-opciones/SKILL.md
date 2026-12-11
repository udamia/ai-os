---
name: ver-opciones
description: Mostra tutto quello che si può aggiungere a questo Secondo Cervello, in schede semplici con il loro comando, e segna con ✅ quello che la persona usa già. Usala quando scrivono «/ver-opciones», «mostra le opzioni», «il menù» o «cos'altro posso fare con questo». Anche quando chiedono una configurazione senza la barra («configura WhatsApp», «configurar-instagram»), per dire il comando esatto.
---

# Vedere le opzioni

1. Esegui `python herramientas/opciones.py` (su Mac, `python3`).
2. Mostra le schede complete e in quell'ordine, con le loro emoji e con il ✅ dove compare. I comandi, con la barra davanti.
3. Chiudi con una sola riga: «Le trovi anche nel file `opciones.html` della tua cartella: si apre con doppio clic.»

Le schede restano in vista e la persona decide quando usarne una. Non chiedere quale vuole e non proporre di iniziare. Se nessuna ha il ✅, mostrale e basta, senza commentarlo.

Se non c'è Python, leggi l'elenco `FICHAS` di `herramientas/opciones.py` e mostralo lo stesso.

Quando una configurazione finisce senza lasciare una traccia che il programma possa vedere (e-mail, agenti, assistenti, telefono, copia, prodotto, meta, esperto), la Skill che l'ha fatta aggiunge una riga in `contexto/mis-opciones.md`: `- [x] /configurar-correo`.

In Codex, i comandi si scrivono con `$`: `$configurar-whatsapp`.

Se qualcuno chiede una configurazione senza la barra, non avviarla di tua iniziativa: digli in una frase cosa scrivere, per esempio: «Scrivi `/configurar-whatsapp` e lo facciamo insieme, passo dopo passo». Quei comandi esistono tutti, anche se non li vedi tra le tue Skill.
