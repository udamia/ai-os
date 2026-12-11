---
name: configurar-meta
description: Crea con la persona la sua applicazione di Meta, quella che unisce WhatsApp e Instagram con questo Secondo Cervello, con permessi, chiavi e prova. Si usa soltanto quando scrivono il comando /configurar-meta (in Codex, $configurar-meta). Nominare Meta in una conversazione non la attiva.
disable-model-invocation: true
---

# La tua applicazione di Meta

È un pass tutto suo, a nome della sua attività, perché i suoi strumenti parlino con WhatsApp e con Instagram. Si crea una volta e serve per tutti e due. Crearla è gratis.

**Come lavori:** un passo per messaggio. Le dici a quale indirizzo entrare, il nome del pulsante e cosa deve vedere quando è andato bene. Le spieghi in parole semplici ogni pulsante, uno per uno. Se lo schermo mostra qualcosa di diverso, che ti racconti cosa dice o ti mandi una schermata senza chiavi in vista.

Chiedi una cosa sola: «La vuoi per WhatsApp, per Instagram o per tutti e due?» e fai solo quello che serve. I progressi, in `contexto/mi-app-de-meta.md`: nome dell'applicazione, App ID, identificativi e passi fatti. Le chiavi non vanno lì.

## Passo 1 · Il suo account sviluppatore
1. https://developers.facebook.com > **Get Started** (o **My Apps**, se ce l'ha già), con il suo Facebook di sempre.
2. Accetta i termini, conferma il suo telefono e sceglie un ruolo qualsiasi.

## Passo 2 · La sua attività su Meta
https://business.facebook.com > **Crea account**: nome dell'attività, il suo nome e la sua e-mail. Se fa già inserzioni o gestisce una pagina, probabilmente esiste già: si usa quella.

## Passo 3 · L'applicazione
1. https://developers.facebook.com/apps > **Create app**. Nome («Assistente di [attività]») ed e-mail.
2. A cosa serve (**Use cases**): **Connect with customers through WhatsApp** e, se vuole Instagram, quello di Instagram (pubblicare contenuti e messaggi). Se il secondo appare in grigio, si aggiunge dopo da **Use cases > Add use case**; e se non c'è, si fa una seconda applicazione con **Other > Business** e lì si aggiunge il prodotto **Instagram**.
3. Sceglie la sua attività (Passo 2) > **Create app**.
4. Annota l'**App ID** in `contexto/mi-app-de-meta.md`.

## Passo 4 · Pubblicarla
Per ricevere i messaggi dei suoi clienti, l'applicazione deve essere pubblicata. Meta chiede una pagina con la sua informativa sulla privacy, i suoi termini e un'icona.
1. Prepara `trabajos/landing/privacidad.html` con `landing/privacidad.html` e i dati della scheda. Mostragliela e pubblicala come la sua pagina di vendita (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** e **User data deletion** con quell'indirizzo; **Terms of Service URL**, lo stesso con `#terminos` alla fine; **App icon**, un quadrato di 1024 × 1024 con il suo logo; **Category**, quella del suo settore. **Save changes**.
3. Menù **Publish > Go live**. Se Meta chiede di verificare l'attività, lo stesso pannello dice quali documenti aggiungere; mentre la controlla, si può provare tutto con il numero di prova.

## Passo 5 · WhatsApp
1. Nell'applicazione: **WhatsApp > API Setup**. Meta crea un numero di prova. Aggiungere il suo telefono in **To**, toccare **Send message**: le arriva un messaggio.
2. Il suo numero: **Add phone number**, con uno che riceva SMS o chiamate e che non sia in un'app di WhatsApp. Nome dell'attività e codice che le arriva.
3. Annota in `contexto/mi-app-de-meta.md` il **Phone number ID** e il **WhatsApp Business Account ID** (può comparire come **Messaging account ID**).
4. La carta: https://business.facebook.com/latest/billing_hub > l'account di WhatsApp > aggiungere un metodo di pagamento. Prezzi aggiornati: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. La chiave permanente: https://business.facebook.com/settings > **Utenti di sistema > Aggiungi** (ruolo amministratore) > **Assegna risorse**: la sua applicazione, il suo account di WhatsApp e, se compare a parte, il suo account di messaggistica, con controllo completo > **Genera token** con i permessi `business_management`, `whatsapp_business_messaging` e `whatsapp_business_management`, e scadenza **Mai**. La copia e la incolla direttamente in n8n (`/configurar-whatsapp`, passo 3d).
6. Esegui `python whatsapp/revisar_conexion.py --abrir`: in una finestra a parte attiva il suo numero (le chiede di scegliere un PIN di 6 cifre), controlla che tutto sia unito e completa quello che manca.

## Passo 6 · Instagram
1. Nell'applicazione: **Instagram > API setup with Instagram login**. Nella parte 1 devono esserci i permessi per pubblicare contenuti (`instagram_business_content_publish`).
2. **Add account**: entra con il suo Instagram professionale e accetta. L'account deve essere pubblico.
3. **Generate token**: con quella chiave prosegue `/configurar-instagram`, passo 3.

## Passo 7 · Messaggi di Instagram e Messenger
Si configurano in **Meta Business Suite > Posta > Automazioni**: risposta al primo messaggio e domande frequenti, con i testi di `whatsapp/mis-respuestas.md`. Guida ufficiale: https://www.facebook.com/business/help/318238182723007

## Alla fine
Mostra cosa è rimasto unito, in tre righe. Aggiungi `- [x] /configurar-meta` in `contexto/mis-opciones.md` e annota in `decisiones/registro.md`: «[data] · Applicazione di Meta creata».

Guide ufficiali: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
