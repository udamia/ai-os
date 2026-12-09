# Pubblica la tua pagina gratis

Tre modi. Tutti gratuiti per una pagina come la tua e tutti con il lucchetto (https). Verificato il 30/11/2026; se un pulsante ha cambiato nome, cerca quello più simile.

## Opzione 1 · Netlify Drop (la più facile, 1 minuto)

1. Sul computer, metti la tua pagina in una cartella da sola, con il file che si chiama **`index.html`** (il tuo assistente la lascia così in `trabajos/landing/`).
2. Vai su **app.netlify.com/drop**.
3. **Trascina tutta la cartella** sull'area tratteggiata. Fatto: ti dà un indirizzo tipo `nome-strano-123.netlify.app`. Provalo sul telefono.
4. Perché non si cancelli e tu possa cambiarle nome: **crea un account** (con la tua e-mail o con Google) quando te lo propone. In **Site configuration > Change site name** dagli un nome tuo: `latuaattivita.netlify.app`.
5. **Aggiornare la pagina:** nel pannello del sito, scheda **Deploys**, trascini di nuovo la cartella.

Se non tocchi il sito per molto tempo, Netlify può metterlo in pausa: vai nel pannello e lo riattivi. Con un'attività che lavora non succede.

## Opzione 2 · GitHub Pages (se usi già GitHub per il tuo cervello)

Il vantaggio: il tuo assistente può aggiornarla da solo, con un commit.

1. Su GitHub, crea un repository nuovo **pubblico** chiamato `mi-pagina` (la pagina è comunque pubblica; il tuo cervello resta privato in un altro repository).
2. Carica `index.html` (pulsante **Add file > Upload files**) oppure chiedi al tuo assistente di farlo dalla cartella `trabajos/landing/`.
3. Nel repository: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. In uno o due minuti la pagina è su `https://il-tuo-utente.github.io/mi-pagina/`.

Ogni modifica a `index.html` si pubblica da sola.

## Opzione 3 · Vercel o Cloudflare Pages (se ti aiuta qualcuno pratico)

Funzionano collegando il repository GitHub dell'opzione 2. Sono ottimi, ma richiedono un paio di passi in più, e Vercel considera qualsiasi pagina di un'attività «uso commerciale» (può chiederti un piano a pagamento). Per iniziare bastano le opzioni 1 o 2.

## Il tuo dominio (latuaattivita.it)

1. Compra il dominio dove preferisci (per i domini `.it` ci sono registrar italiani, spesso economici). Costa poco all'anno.
2. In Netlify: **Domain management > Add a domain**. Ti mostra quali due record DNS aggiungere dove hai comprato il dominio (quasi sempre un record `A` e un `CNAME` per `www`). In GitHub Pages: **Settings > Pages > Custom domain**, e i record che ti mostra.
3. Incolla quei record nel pannello del dominio (cerca «DNS» o «Gestione DNS»). Ci vogliono da pochi minuti a un giorno perché inizi a funzionare.
4. Attiva il lucchetto (**HTTPS**): in Netlify è automatico; in GitHub Pages, spunta **Enforce HTTPS** quando compare.

Chiedi al tuo assistente «guidami a collegare il mio dominio in [Netlify / GitHub Pages]»: ti dice quale record va in ogni campo, leggendo il tuo pannello dalla schermata che gli descrivi. Non dargli mai la password del registrar del tuo dominio.

## Prima di pubblicare, sempre

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(Su Mac, `python3`.) Deve dire **OK**. Se dice NON VA, l'elenco ti dice cosa sistemare (un campo vuoto, un pulsante senza destinazione, un link di WhatsApp scritto male). E il `revisor-de-landing` la guarda con occhi umani prima che tu la mandi a qualcuno per la prima volta.

## Misurare (facoltativo, gratis)

- **Clic verso WhatsApp:** il pulsante porta già un testo precompilato («Ciao, ho visto la tua pagina…»): ogni messaggio che inizia così è arrivato da lì.
- **Visite:** Netlify mostra un conteggio di base nel pannello. Se vuoi di più (da dove arrivano, cosa guardano), chiedi al tuo assistente «aggiungi Google Analytics o Clarity alla landing»: ti guida a creare l'account e incolla il codice. In Italia, con questi strumenti di misurazione servono il banner dei cookie e l'informativa privacy (GDPR e linee guida del Garante privacy): chiedi all'assistente di prepararli e falli verificare a chi ti segue.
