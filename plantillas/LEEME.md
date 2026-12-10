# Vorlagen: damit das Geschäft wie von selbst läuft

Es sind leere Tabellen in dem Format, das Ihr Assistent lesen kann. Sie kopieren sie, füllen sie einmal aus, und danach hält er sie mit Ihrem OK aktuell.

| Vorlage | Wofür | Wohin die lebende Kopie kommt |
|---|---|---|
| `presupuesto.md` | Ein Angebot, das leicht zu verstehen und anzunehmen ist | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Wer auf was wartet und wann Sie ihm schreiben müssen | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Was man Ihnen schuldet, wann es fällig ist, was bezahlt wurde | `clientes-privado/cobros.csv` |
| `tareas.md` | Ihre Aufgaben mit Datum | `clientes-privado/tareas.md` |
| `caja.csv` | Jede echte Einnahme und Ausgabe, um zu wissen, was der Tag und der Monat gebracht haben (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Jede Reklamation oder Erstattung mit ihrem Code, damit keine offen bleibt, ohne gesehen zu werden (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Angeforderte Rechnungen, Gutschriften und Ausgaben ohne Beleg, um sie einmal pro Woche zu erledigen | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Was Sie jeden Monat an Ihren Steuerberater schicken | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Um eine Bewertung bitten und die beantworten, die reinkommen | wird so genutzt, wie es ist |
| `contenido-semanal.md` | Was Sie jede Woche veröffentlichen, an einem einzigen Ort | `trabajos/contenido/` |
| `acta-de-reunion.md` | Worüber gesprochen wurde und wer was macht | `trabajos/actas/` |
| `plan-de-la-semana.md` | Der Montag in 10 Minuten | `trabajos/semana-<fecha>.md` |

**Die mit Kundendaten** (Nachfassen, Zahlungen, Rechnungen, Aufgaben, wenn sie Kunden nennen) liegen in `clientes-privado/`, das nicht zu GitHub hochgeladen wird. Die anderen können nach `trabajos/`.

**Wie der Assistent sie ausfüllt:** «Trag [Kunde] beim Nachfassen ein: Ich habe ihm heute das Angebot geschickt, ich schreibe ihm am Donnerstag». «Markiere die Zahlung von [Kunde] als bezahlt». «Mach den Wochenplan». Er bearbeitet die Datei und zeigt Ihnen die geänderte Zeile.

**Die CSV-Dateien** öffnen sich mit Excel, Google Sheets oder Numbers. Speichern Sie sie immer als CSV (durch Komma getrennt), mit der ersten Zeile genau so, wie sie ist. Achtung: Ein deutsches Excel speichert «CSV» oft mit Semikolon; wählen Sie beim Speichern «CSV UTF-8 (durch Trennzeichen getrennt)» oder bitten Sie Ihren Assistenten, die Datei zu prüfen.

**Wörter, die die Programme lesen:** Die Spaltennamen in der ersten Zeile und ein paar Statuswörter bleiben, wie sie sind, weil die Programme nach ihnen suchen. In `cobros.csv` ist estado `pendiente` (offen), `pagado` (bezahlt) oder `cancelado` (storniert). In `seguimiento.csv` ist estado `abierto` (offen) oder `cerrado` (erledigt). In `tareas.md` wird das Fälligkeitsdatum «· vence JJJJ-MM-TT» geschrieben (vence = fällig am).
