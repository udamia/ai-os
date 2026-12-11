# Ihre Seite kostenlos veröffentlichen

Drei Wege. Alle kostenlos für eine Seite wie Ihre und alle mit Schloss (https). Geprüft am 30.11.2026; wenn ein Knopf anders heißt, suchen Sie den ähnlichsten.

## Möglichkeit 1 · Netlify Drop (am einfachsten, 1 Minute)

1. Legen Sie Ihre Seite auf Ihrem Computer allein in einen Ordner, die Datei mit dem Namen **`index.html`** (so legt Ihr Assistent sie in `arbeiten/landing/` ab).
2. Gehen Sie auf **app.netlify.com/drop**.
3. **Ziehen Sie den ganzen Ordner** auf die gestrichelte Fläche. Fertig: Sie bekommen eine Adresse wie `seltsamer-name-123.netlify.app`. Testen Sie sie auf dem Handy.
4. Damit sie nicht gelöscht wird und Sie sie umbenennen können: **Legen Sie ein Konto an** (mit Ihrer E-Mail oder Google), wenn es angeboten wird. Unter **Site configuration > Change site name** geben Sie ihr einen eigenen Namen: `ihrgeschaeft.netlify.app`.
5. **Die Seite aktualisieren:** im Dashboard der Seite, Reiter **Deploys**, den Ordner erneut hineinziehen.

Wenn Sie die Seite lange nicht anfassen, kann Netlify sie pausieren: Sie gehen ins Dashboard und schalten sie wieder ein. Bei einem aktiven Geschäft passiert das nicht.

## Möglichkeit 2 · GitHub Pages (wenn Sie GitHub schon für Ihr Gehirn nutzen)

Vorteil: Ihr Assistent kann sie selbst aktualisieren, mit einem Commit.

1. Legen Sie auf GitHub ein neues **öffentliches** Repository namens `meine-seite` an (die Seite ist sowieso öffentlich; Ihr Gehirn bleibt privat in einem anderen Repository).
2. Laden Sie `index.html` hoch (Knopf **Add file > Upload files**) oder bitten Sie Ihren Assistenten, es aus dem Ordner `arbeiten/landing/` zu tun.
3. Im Repository: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. Nach ein bis zwei Minuten ist die Seite unter `https://ihr-benutzername.github.io/meine-seite/`.

Jede Änderung an `index.html` wird von selbst veröffentlicht.

## Möglichkeit 3 · Vercel oder Cloudflare Pages (wenn Ihnen jemand Technisches hilft)

Sie funktionieren, indem man das GitHub-Repository aus Möglichkeit 2 verbindet. Sie sind ausgezeichnet, brauchen aber ein paar Schritte mehr, und Vercel wertet jede Geschäftsseite als «kommerzielle Nutzung» (es kann ein bezahltes Abo verlangen). Für den Anfang reichen Möglichkeit 1 oder 2.

## Ihre eigene Domain (ihrgeschaeft.de)

1. Kaufen Sie die Domain, wo Sie möchten (für `.de`, `.at` oder `.ch` gibt es oft günstige Anbieter im eigenen Land). Sie kostet wenig im Jahr.
2. In Netlify: **Domain management > Add a domain**. Es zeigt Ihnen, welche zwei DNS-Einträge Sie dort hinzufügen müssen, wo Sie die Domain gekauft haben (fast immer ein Eintrag `A` und ein `CNAME` für `www`). In GitHub Pages: **Settings > Pages > Custom domain** und die Einträge, die es anzeigt.
3. Fügen Sie diese Einträge im Dashboard der Domain ein (suchen Sie «DNS» oder «DNS-Zone»). Es dauert ein paar Minuten bis zu einem Tag, bis es funktioniert.
4. Schalten Sie das Schloss ein (**HTTPS**): In Netlify geht das automatisch; in GitHub Pages setzen Sie den Haken bei **Enforce HTTPS**, wenn er erscheint.

Bitten Sie Ihren Assistenten «führe mich, um meine Domain in [Netlify / GitHub Pages] zu verbinden»: Er sagt Ihnen, welcher Eintrag in welches Feld kommt, anhand dessen, was Sie ihm von Ihrem Bildschirm beschreiben. Geben Sie ihm nie das Passwort Ihres Domain-Anbieters.

## Vor dem Veröffentlichen, immer

```
python werkzeuge/landing_pruefen.py arbeiten/landing/index.html
```

(Auf dem Mac `python3`.) Es muss **BESTANDEN** sagen. Wenn es DURCHGEFALLEN sagt, steht in der Liste, was zu korrigieren ist (ein leeres Feld, ein Knopf ohne Ziel, ein falsch geschriebener WhatsApp-Link). Und der `landingpage-pruefer` schaut mit menschlichen Augen darauf, bevor Sie sie zum ersten Mal jemandem schicken.

**In Deutschland, Österreich und der Schweiz:** Eine geschäftliche Seite braucht in der Regel ein Impressum und eine Datenschutzerklärung, beide mit einem Link im Fußbereich. Ihr Assistent kann einen Entwurf aus Ihrem Geschäftsdatenblatt vorbereiten; ob er für Ihren Fall reicht, prüfen Sie selbst oder mit einer Fachperson.

## Messen (freiwillig, kostenlos)

- **Klicks zu WhatsApp:** Der Knopf trägt schon einen vorausgefüllten Text («Hallo, ich habe Ihre Seite gesehen …»): Jede Nachricht, die so anfängt, kam von dort.
- **Besuche:** Netlify zeigt im Dashboard eine einfache Zählung. Wenn Sie mehr möchten (woher sie kommen, was sie ansehen), bitten Sie Ihren Assistenten «füge Google Analytics oder Clarity zur Landingpage hinzu»: Er führt Sie durch das Anlegen des Kontos und fügt den Code-Schnipsel ein. Dafür brauchen Sie in der EU ein Cookie-Banner mit Einwilligung, bevor gezählt wird.
