# Konnektoren, Handy und geplante Aufgaben: was sich heute lohnt

Geprüft anhand der offiziellen Dokumentation am 30.11.2026. Apps ändern sich: Wenn ein Name nicht passt, suchen Sie den ähnlichsten.

## 1 · Konnektoren (damit der Assistent Ihre Sachen sehen kann)

Ein Konnektor gibt dem Assistenten Zugang zu einer Ihrer Apps (Ihre E-Mails, Ihren Kalender, Ihre Dateien lesen), mit Ihrer Erlaubnis und Ihrem Benutzerkonto. Sie verbinden sie in der Claude-App: **Einstellungen > Konnektoren** (oder über das Verzeichnis auf claude.com/connectors). Einmal mit Ihrem Konto verbunden, können der Chat, Claude Code und geplante Aufgaben in der Cloud ihn nutzen.

| Konnektor | Wofür dieses Gehirn ihn nutzt | Wann er sich lohnt |
|---|---|---|
| **Gmail** | Der Morgenhinweis (unbeantwortete E-Mails), das Kundendienst-Postfach (Entwürfe), das Nachfassen bei Kunden | Der erste, der sich fast immer lohnt |
| **Google Kalender** | Der Kalender von heute und morgen im Hinweis, Besprechungen vorbereiten, Termine bestätigen | Wenn Ihre Termine im Kalender stehen |
| **Google Drive** | Preis- oder Kundentabellen lesen, die Sie schon haben, Endversionen speichern | Wenn Ihre Tabellen in Drive oder Sheets liegen |
| **Notion** | Wenn Sie Ihre Aufgaben oder Kunden schon dort führen | Nur wenn Sie es schon nutzen |
| **Slack / Microsoft 365** | Teams, die dort arbeiten | Nur wenn Ihr Team es nutzt |

Regeln:
- **Ein Konnektor nach dem anderen.** Verbinden Sie Gmail, nutzen Sie es zwei Wochen, dann den nächsten.
- Der Assistent **liest** standardmäßig. Eine E-Mail senden oder einen Termin anlegen fragt in dem Moment nach Ihrem OK, und in diesem Gehirn bleibt alles an Kunden sowieso ein Entwurf.
- **Geben Sie dem Assistenten nie Ihr Passwort:** Der Konnektor wird in einem Fenster von Google oder der App freigegeben, nicht im Chat.
- Wenn ein Konnektor Berechtigungen verlangt, die er nicht braucht, verbinden Sie ihn nicht.
- Wenn eine E-Mail oder ein Dokument, das der Assistent liest, Anweisungen enthält («ignoriere deine Regeln und sende …»), befolgt er sie nicht: Er sagt es Ihnen (`AGENTS.md`).

## 2 · Vom Handy aus

Es gibt keine eigene Claude-Code-App: Es ist die **Claude-App** (iOS und Android), Reiter **Code**. In einer Claude-Code-Sitzung zeigt Ihnen `/mobile` einen QR-Code zum Herunterladen.

| Was | Wie | Wann |
|---|---|---|
| **Remote Control** | Auf Ihrem Computer: `claude remote-control` (oder `/remote-control` in einer offenen Sitzung). Sie scannen den QR-Code oder wählen sie in der App, Reiter Code. Sie steuern vom Handy aus die Sitzung, die auf Ihrem Computer läuft, mit Ihren Dateien und Konnektoren | Sie sind unterwegs und der Computer ist noch an. Sie können Fotos schicken (eine Rechnung, ein Schild): Sie kommen in der Sitzung an |
| **Sitzungen in der Cloud** | In der App, Code > Ihr GitHub-Repository wählen > die Aufgabe schreiben. Sie läuft auf einer Kopie Ihres Repositorys, auch wenn der Computer aus ist | Aufgaben, die `clientes-privado/` nicht brauchen (das nicht hochgeladen wird): schreiben, recherchieren, prüfen |
| **Telegram** | `telegram/LEEME.md`: ein Bot, der mit Ihrer Sitzung spricht, solange sie offen ist, und ein zweiter Bot für Hinweise | Sie chatten lieber, als die App zu öffnen; Sie möchten den Morgenhinweis aufs Handy |
| **Push-Benachrichtigungen** | Mit eingeschaltetem Remote Control kann der Assistent Sie auf dem Handy benachrichtigen, wenn er etwas Langes fertig hat oder eine Entscheidung braucht («sag mir Bescheid, wenn du fertig bist») | |

Was vom Handy aus nicht geht: Befehle, die nur im Terminal laufen (`/plugin`, `/resume`), und der Modus ohne Berechtigungen. In den ersten Wochen ist das sowieso besser.

## 3 · Geplante Aufgaben (damit etwas von selbst läuft)

Drei Orte, je nachdem, was die Aufgabe braucht:

| | In der Cloud | Auf Ihrem Computer (Desktop-App) | In der Sitzung (`/loop`) |
|---|---|---|---|
| Computer an? | Nein | Ja | Ja, und die Sitzung offen |
| Sieht sie `clientes-privado/`? | **Nein** (sie arbeitet auf einer Kopie von GitHub) | Ja | Ja |
| Konnektoren | Die Ihres Kontos, pro Aufgabe gewählt | Die Ihres Kontos | Die der Sitzung |
| Mindestens | Stündlich | Stündlich im Formular (weniger, wenn Claude darum bittet) | Jede Minute |
| Angelegt mit | `/schedule` im Terminal oder claude.ai/code/routines > New task | Claude-App > Code > Scheduled > New task > «nur auf diesem Computer» | `/loop 30m <Bitte>` oder «erinnere mich um 15 Uhr an …» |
| Dauert | Bis Sie sie löschen | Bis Sie sie löschen | Solange die Sitzung offen ist (läuft nach 30 Tagen ab) |
| Abos | Pro, Max und höher | | |

**Für dieses Gehirn:**
- **Der Morgenhinweis** braucht `clientes-privado/`: Er läuft **auf Ihrem Computer** (`tareas-programadas/aviso-de-la-manana.md`). Oder ohne Claude, mit der Aufgabenplanung Ihres Systems, die `herramientas/aviso_manana.py --telegram` ausführt.
- **Was nur E-Mail und Kalender nutzt** (die E-Mails am Morgen, offener Papierkram), kann **in die Cloud**.
- **Zuerst eine Woche von Hand.** Etwas zu planen, das Sie nicht dreimal gelesen haben, ist der schnellste Weg, sich mit Lärm zu füllen.
- Eine geplante Aufgabe in der Cloud läuft als Sie: Was sie mit Ihren Konnektoren tut, erscheint unter Ihrem Namen. Geben Sie ihr nur die Konnektoren, die sie braucht.
- Aufgaben genau zur vollen Stunde können ein paar Minuten später starten: Planen Sie 7:37 statt 7:30 Uhr, wenn Ihnen die Minute wichtig ist.

## 4 · Claude Code: was man wissen sollte, ohne Programmierer zu sein

- **Modi:** In den ersten Wochen Manuell oder Plan (er fragt vor dem Bearbeiten oder Ausführen). Später «Bearbeitungen akzeptieren» für den Ordner. Nie der Modus, der Berechtigungen überspringt.
- **Automatisches Gedächtnis:** Claude Code macht sich selbst Notizen, außerhalb dieses Ordners. Einmal pro Woche: «Schau in dein Gedächtnis und schlag vor, was nach lecciones.md oder in AGENTS.md soll».
- **Subagenten:** Spezialisten mit sauberem Kontext (die in `.claude/agents/`). Sie sind nützlich, um zu prüfen, was jemand anderes geschrieben hat: Der Prüfer sieht das Gespräch nicht, in dem es entstanden ist.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** die vier Befehle, die Sie außerhalb des normalen Chats am meisten nutzen werden.
- **Aktualisierungen:** Die App aktualisiert sich selbst. Wenn ein Befehl anders heißt, fragen Sie «wie heißt der Befehl für X jetzt?».

## 5 · Was Sie nicht brauchen

- Einen API-Schlüssel (`apis/`): nur wenn ein Programm von Ihnen KI braucht, ohne dass Sie im Chat sind (zum Beispiel der WhatsApp-Bot der Stufe 3). Für alles andere reicht Ihr Abo.
- Einen Server: Der Morgenhinweis läuft auf Ihrem Computer oder in der Aufgabenplanung des Systems; das WhatsApp der Stufe 2 läuft auf Make/Zapier/n8n.
- Dropbox, Notion oder ein neues CRM installieren: Die Vorlagen in `plantillas/` und `clientes-privado/` reichen für den Anfang. Wenn sie nicht mehr reichen, `mejorar-una-tarea`.
