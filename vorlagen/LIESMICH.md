# Vorlagen: damit das Geschäft wie von selbst läuft

Es sind leere Tabellen in dem Format, das Ihr Assistent lesen kann. Sie kopieren sie, füllen sie einmal aus, und danach hält er sie mit Ihrem OK aktuell.

| Vorlage | Wofür | Wohin die lebende Kopie kommt |
|---|---|---|
| `angebot.md` | Ein Angebot, das leicht zu verstehen und anzunehmen ist | `arbeiten/angebote/` |
| `kunden-nachfassen.csv` | Wer auf was wartet und wann Sie ihm schreiben müssen | `kunden-privat/nachfassen.csv` |
| `zahlungen-und-fristen.csv` | Was man Ihnen schuldet, wann es fällig ist, was bezahlt wurde | `kunden-privat/zahlungen.csv` |
| `aufgaben.md` | Ihre Aufgaben mit Datum | `kunden-privat/aufgaben.md` |
| `kasse.csv` | Jede echte Einnahme und Ausgabe, um zu wissen, was der Tag und der Monat gebracht haben (`gewinn-und-kasse`) | `kunden-privat/kasse.csv` |
| `reklamationen.csv` | Jede Reklamation oder Erstattung mit ihrem Code, damit keine offen bleibt, ohne gesehen zu werden (`reklamationen-und-erstattungen`) | `kunden-privat/reklamationen.csv` |
| `offenes.md` | Angeforderte Rechnungen, Gutschriften und Ausgaben ohne Beleg, um sie einmal pro Woche zu erledigen | `kunden-privat/offenes.md` |
| `rechnungen-fuer-den-steuerberater.csv` | Was Sie jeden Monat an Ihren Steuerberater schicken | `kunden-privat/rechnungen-<monat>.csv` |
| `bewertungen.md` | Um eine Bewertung bitten und die beantworten, die reinkommen | wird so genutzt, wie es ist |
| `wocheninhalte.md` | Was Sie jede Woche veröffentlichen, an einem einzigen Ort | `arbeiten/inhalt/` |
| `besprechungsprotokoll.md` | Worüber gesprochen wurde und wer was macht | `arbeiten/protokolle/` |
| `wochenplan.md` | Der Montag in 10 Minuten | `arbeiten/woche-<datum>.md` |

**Die mit Kundendaten** (Nachfassen, Zahlungen, Rechnungen, Aufgaben, wenn sie Kunden nennen) liegen in `kunden-privat/`, das nicht zu GitHub hochgeladen wird. Die anderen können nach `arbeiten/`.

**Wie der Assistent sie ausfüllt:** «Trag [Kunde] beim Nachfassen ein: Ich habe ihm heute das Angebot geschickt, ich schreibe ihm am Donnerstag». «Markiere die Zahlung von [Kunde] als bezahlt». «Mach den Wochenplan». Er bearbeitet die Datei und zeigt Ihnen die geänderte Zeile.

**Die CSV-Dateien** öffnen sich mit Excel, Google Sheets oder Numbers. Speichern Sie sie immer als CSV (durch Komma getrennt), mit der ersten Zeile genau so, wie sie ist. Achtung: Ein deutsches Excel speichert «CSV» oft mit Semikolon; wählen Sie beim Speichern «CSV UTF-8 (durch Trennzeichen getrennt)» oder bitten Sie Ihren Assistenten, die Datei zu prüfen.

**Wörter, die die Programme lesen:** Die Spaltennamen in der ersten Zeile und ein paar Statuswörter bleiben, wie sie sind, weil die Programme nach ihnen suchen. In `zahlungen.csv` ist status `offen` (offen), `bezahlt` (bezahlt) oder `storniert` (storniert). In `nachfassen.csv` ist status `offen` (offen) oder `erledigt` (erledigt). In `aufgaben.md` wird das Fälligkeitsdatum «· faellig JJJJ-MM-TT» geschrieben (faellig = fällig am).
