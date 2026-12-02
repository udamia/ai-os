# Geplante Aufgaben: Vorlagen

Die Formel für eine gute Aufgabe: **wann + was Sie möchten + für wen + in welchem Format + wo sie es Ihnen ablegt.**

## Wo jede geplant wird

| App | Wie | Läuft sie bei ausgeschaltetem Computer weiter? |
|---|---|---|
| Claude (App, jedes bezahlte Abo) | In einem Chat: «Montag bis Freitag um 7:30 Uhr mach Folgendes: …» und **Schedule**. Oder **Scheduled > New task > Set up manually** | Ja, sie läuft in der Cloud (außer Sie wählen einen Ordner auf Ihrem Computer) |
| Claude Code, in der Cloud (geplante Aufgaben, früher «routines») | `/schedule` im Terminal oder claude.ai/code/routines > New task. Sie arbeitet auf einer Kopie Ihres GitHub-Repositorys: Sie sieht `clientes-privado/` nicht | Ja |
| Claude Code, auf Ihrem Computer | Reiter Code > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | Nein: Die App muss offen und der Computer wach sein |
| ChatGPT | Ein neuer Chat mit dem Zeitplan in der Anweisung. Sie erscheinen unter **Scheduled** | Ja |
| ChatGPT, wenn eine E-Mail ankommt (ab Plus) | **Work**, mit verbundenem Gmail: Auslöser, Bedingung und Auftrag prüfen | Ja |
| Gemini | Eine Bitte mit Tag und Uhrzeit (geplante Aktionen) oder **Task** unter dem Textfeld | Ja, außer Task nutzt das Chrome auf Ihrem Computer |
| Grok | grok.com/automations | Ja |

## Die Vorlagen

| Aufgabe | Wann | Wo sie am besten läuft |
|---|---|---|
| [Der Morgenhinweis](aviso-de-la-manana.md) | Montag bis Freitag um 7:30 Uhr | Claude Code, Desktop-Aufgabe auf Ihrem Ordner (sie sieht `clientes-privado/`); der Skill `manana` |
| [Guten Morgen](buenos-dias.md) | Montag bis Freitag um 7:30 Uhr | Claude (geplante Aufgabe aus dem Chat, in der Cloud) oder ChatGPT/Gemini mit Ihren verbundenen Apps |
| [Offener Papierkram](papeles-pendientes.md) | Jeden Montag um 8 Uhr | Claude mit dem Google-Konnektor (Drive und Gmail) |
| [Die Montagszusammenfassung](resumen-del-lunes.md) | Jeden Montag um 8 Uhr | Claude Code, Desktop-Aufgabe auf Ihrem Ordner (der Computer wach) |
| [Die E-Mails am Morgen](correos-de-la-manana.md) | Werktags um 8 Uhr | Claude, geplante Aufgabe mit dem Gmail-Konnektor |
| [Der Monatsabschluss](cierre-del-mes.md) | Am 1. jedes Monats | Claude Code, Desktop-Aufgabe auf Ihrem Ordner |
| [Staffel 1 · Die Freitags-E-Mail](relevo-viernes-1-correo.md) | Freitag um 16 Uhr | Bezahltes Claude oder ChatGPT, mit Gmail |
| [Staffel 2 · Der Montag ist vorbereitet](relevo-viernes-2-lunes-listo.md) | Freitag um 17 Uhr (eine Stunde nach Staffel 1) | Claude Code, Desktop-Aufgabe auf Ihrem Ordner |

**Staffel:** Die zwei Freitagsaufgaben arbeiten nacheinander. Die erste legt eine Datei ab, und die zweite liest sie. In den ersten Wochen beide Ergebnisse lesen.
