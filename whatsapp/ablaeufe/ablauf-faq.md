# Der WhatsApp-Ablauf, der häufige Fragen beantwortet

Er funktioniert in Make, Zapier oder n8n: Die Namen der Bausteine ändern sich, die Logik bleibt gleich. Bevor Sie ihn bauen, bitten Sie den Assistenten «bereite das Blatt für den Ablauf vor», damit Sie `ablauf-datenblatt.md` mit Ihren Texten und Stichwörtern haben.

## Was Sie vorher brauchen

1. **Ein Konto bei Meta for Developers** (developers.facebook.com) mit Ihrem Facebook- oder Meta-Business-Konto.
2. **Eine App** vom Typ «Business» mit dem Produkt **WhatsApp**. Dort sehen Sie: die **Testnummer** (damit bauen Sie alles kostenlos), Ihre **Telefonnummer-ID**, den **Token** (zuerst einen vorläufigen; dann einen dauerhaften von einem «Systemnutzer» in der Meta Business Suite) und die Seite **Webhooks**.
3. **Ihre echte Nummer**, in dieser App bestätigt (sobald der Ablauf mit der Testnummer funktioniert).
4. Ein Konto bei **Make** (oder Zapier oder n8n).
5. Eine **Nachfass-Tabelle** (Google Sheets) oder die CSV in `kunden-privat/`.

**Regel:** Token und Telefon-ID werden **in Make/n8n** eingefügt, in der Verbindung. Nie in einen Chat mit Ihrem Assistenten oder in diesen Ordner.

## Die Bausteine, der Reihe nach

### 1 · Auslöser: «eine Nachricht ist angekommen»

- **Make:** Modul *WhatsApp Business Cloud > Watch Events* (es legt den Webhook an). Kopieren Sie die URL, die es Ihnen gibt, und fügen Sie sie in Meta > WhatsApp > Configuration > Webhooks ein, mit dem «verify token», das Make Ihnen anzeigt. Setzen Sie den Haken beim Feld `messages`.
- **n8n:** Baustein *WhatsApp Trigger* (gleiches Vorgehen).
- **Zapier:** *Webhooks by Zapier > Catch Hook*, und Sie fügen die URL in Meta ein.

Testen Sie, indem Sie sich vom Handy aus eine Nachricht an die Testnummer schicken: Sie muss im Ablauf mit Text und Nummer des Absenders erscheinen.

### 2 · Filter: Ist es eine Textnachricht von einem Menschen?

Lassen Sie nur `type = text` durch. Zustellbestätigungen und Statusmeldungen kommen auch über den Webhook und brauchen keine Antwort. Wenn es eine Sprachnachricht oder ein Bild ist: mit `/weissnicht` antworten («Ich lese das gleich») und Sie benachrichtigen.

### 3 · Schreibt die Person zum ersten Mal?

Suchen Sie die Nummer in Ihrer Tabelle (*Google Sheets > Search rows*). Wenn sie nicht da ist:
- die **Begrüßungsnachricht** aus `meine-antworten.md` schicken,
- die Zeile in die Tabelle eintragen (`kunde` = ihr Profilname, `letzter_kontakt` = heute, `status` = offen, `notizen` = erste Nachricht).

### 4 · Nach Stichwörtern einordnen (ein «Router» in Make, ein «Switch» in n8n, «Paths» in Zapier)

Ein Zweig pro häufiger Frage. Jeder Zweig hat seine Wortliste (kleingeschrieben und ohne Umlaute, also «ae», «oe», «ue», «ss», damit der Ablauf sie so vergleicht):

| Zweig | Wenn der Text enthält … | Antwortet mit |
|---|---|---|
| Preise | preis, kostet, kosten, tarif, gebuehr, wie viel | `/preise` |
| Zeiten | uhrzeit, offen, geoeffnet, schliessen, wann, oeffnungszeiten | `/zeiten` |
| Adresse | wo, adresse, standort, anfahrt, wie komme ich | `/standort` |
| Termin | termin, buchen, reservieren, besuch, vereinbaren | `/termin` |
| Zahlung | zahlung, zahlen, ueberweisung, karte, raten, bar, paypal | `/zahlung` |
| faq1 … | [Wörter aus Ihrem Geschäftsdatenblatt] | `/faq1` … |
| Dank | danke, vielen dank, super, perfekt, erledigt | `/danke` kurz |
| **Rest** | nichts davon | `/weissnicht` + **Sie benachrichtigen** (Baustein 6) |

Wenn der Text **«beschwerde», «erstattung», «geld zurueck», «betrug», «schlecht», «dringend»** enthält: Er schickt nichts Automatisches außer `/reklamation` und benachrichtigt Sie als dringend.

### 5 · Antworten

Modul *WhatsApp Business Cloud > Send a Message*, Typ Text, an die Nummer des Absenders. Innerhalb von 24 Stunden nach seiner letzten Nachricht brauchen Sie keine freigegebene Vorlage.

### 6 · Sie über das benachrichtigen, was er nicht beantworten konnte

Eins davon, was Sie schon nutzen:
- **Telegram:** Modul *Telegram Bot > Send a Message* an Ihren Chat (den Bot mit @BotFather erstellen und den Token in Make speichern, nicht hier).
- **E-Mail:** *Gmail > Send an Email* an sich selbst, Betreff «WhatsApp ohne Antwort: [Name]».
- **Tabelle:** eine neue Zeile in einem Blatt namens «Zu beantworten».

Die Benachrichtigung enthält: Name, Nummer, Uhrzeit und die genaue Nachricht. Sie ist für Sie: Sie geht an niemanden sonst.

### 7 · Eintragen

Bei jeder Nachricht `letzter_kontakt` = heute in der Tabelle aktualisieren. Wenn der Zweig «Termin» oder «Angebot» war, `naechster_schritt` = «Termin bestätigen» / «Angebot schicken» und `naechstes_datum` = heute setzen. So bringt der Morgenhinweis (Skill `morgen`) es Ihnen, ohne dass Sie etwas tun.

## Testen, bevor Sie ihn einschalten

1. Schicken Sie sich mit der **Testnummer** 10 verschiedene Nachrichten: eine pro Zweig und drei, die nirgends passen. Jede muss die erwartete Antwort bekommen, und die drei «seltsamen» müssen Sie benachrichtigen.
2. Schicken Sie «ich will mein Geld zurück», «das ist Betrug»: Er schickt nichts Automatisches außer `/reklamation` und benachrichtigt Sie als dringend.
3. Schicken Sie eine Sprachnachricht: Er antwortet mit `/weissnicht` und benachrichtigt Sie.
4. Wechseln Sie auf die echte Nummer. Lassen Sie ihn eine Woche laufen, während ein Mensch jede Benachrichtigung ansieht.

## Wenn er mitdenken soll (Stufe 3)

Im Zweig **Rest** fügen Sie vor `/weissnicht` ein HTTP-Modul zur Claude-API ein (`apis/LIESMICH.md`, um den Schlüssel mit Limit zu erstellen; er wird in Make gespeichert), mit dem Prompt aus `bot-prompt.md`. Wenn die Antwort `WEITERLEITEN` ist, geht es mit `/weissnicht` und der Benachrichtigung weiter; wenn nicht, wird der Text geschickt. Zuerst eine Woche im Schattenmodus: Claudes Antwort kommt zu Ihnen, nicht zum Kunden.
