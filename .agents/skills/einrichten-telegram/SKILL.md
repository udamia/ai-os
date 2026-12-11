---
name: einrichten-telegram
description: Verbindet Telegram mit diesem Zweitgehirn, um vom Handy aus mit ihm zu sprechen und Hinweise zu bekommen. Macht die Installation mit der Person, einen Schritt nach dem anderen. Wird nur genutzt, wenn der Befehl /einrichten-telegram geschrieben wird (in Codex $einrichten-telegram). Telegram im Gespräch zu erwähnen, startet ihn nicht.
disable-model-invocation: true
---

# Ihr Assistent, in Telegram

Am Ende schreibt die Person ihrem Bot, wo immer sie ist («Wer schuldet mir noch Geld?», «Mach Marta ein Angebot»), und es antwortet genau dieses Gehirn, mit seinen Dateien und seinen Regeln.

**Wie es funktioniert, zum Erzählen:** Auf dem Computer bleibt ein Fenster offen, das Telegram beantwortet. Lassen Sie Ihren Computer an: Von dort aus arbeitet Ihr Assistent. Es ist eine Funktion von Claude Code namens «Kanäle», in ihrem Abo enthalten; Anthropic bietet sie als Vorschau an und verbessert sie laufend. Offizielle Anleitung: https://code.claude.com/docs/en/channels

**So arbeiten Sie:** ein Schritt pro Nachricht. Sie erledigen, was am Computer zu tun ist; die Person, was am Handy zu tun ist. Bevor Sie etwas installieren, sagen Sie in einer Zeile, was es ist, und warten auf ihr OK. Beginnen Sie immer mit `python telegram/verbinden.py --revisar` (auf dem Mac `python3`): Das sagt, was fertig ist und welcher Schritt als Nächstes kommt. Sind schon Schritte erledigt, machen Sie dort weiter.

## Schritt 1 · Der Bot (am Handy)

1. Telegram öffnen und **@BotFather** suchen (den mit dem blauen Haken).
2. Ihm `/newbot` schreiben. Er fragt nach einem Namen («Martas Assistent») und einem Benutzernamen, der auf `bot` endet (`marta_assistent_bot`; ist er vergeben, einen anderen).
3. BotFather antwortet mit einem **Schlüssel**: Zahlen, Doppelpunkt und Buchstaben. Er gehört nur ihr. Sie lässt ihn dort: In Schritt 3 wird er gebraucht.

## Schritt 2 · Die Programme (das machen Sie)

Je nachdem, was bei `--revisar` fehlt:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code im Terminal | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (verbindet Telegram mit Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Danach das offizielle Telegram-Plugin (kann ein paar Minuten dauern):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Wenn ein gerade geöffnetes Fenster meldet, dass es `claude` nicht findet, nehmen Sie den vollständigen Pfad: `~/.local/bin/claude`.

## Schritt 3 · Den Schlüssel speichern

Führen Sie `python telegram/verbinden.py --abrir-llave` aus. Es öffnet sich ein Fenster: Dort fügt sie den Schlüssel ein und drückt Enter. Er ist beim Einfügen nicht sichtbar. Das Programm prüft, ob er gültig ist, und speichert ihn auf ihrem Computer.

Fügt sie ihn im Chat ein, begleiten Sie sie beim Anfordern eines neuen (bei BotFather `/revoke`): So hat den gültigen nur sie.

## Schritt 4 · Koppeln

1. Führen Sie `python telegram/verbinden.py --abrir` aus. Das Fenster ihres Assistenten öffnet sich. Beim ersten Mal kann es sein, dass sie sich mit ihrem Claude-Konto anmelden und bestätigen soll, dass sie dem Ordner vertraut: Sie sagt Ja.
2. Vom Handy aus schreibt sie ihrem Bot «Hallo». Der Bot antwortet mit einem Code.
3. In **diesem Fenster** schreibt sie `/telegram:access pair` und den Code.
4. Und danach: `/telegram:access policy allowlist`. Damit antwortet der Bot nur noch ihr.

## Schritt 5 · Die Hinweise und die Verknüpfung

1. `python telegram/verbinden.py --vincular`: Die Hinweise (der Morgenhinweis, die von fertigen Aufgaben) kommen über denselben Bot.
2. `python telegram/benachrichtigen.py "Hallo, hier ist Ihr Gehirn"`: Das muss bei ihr ankommen.
3. `python telegram/verbinden.py --acceso`: legt «Mein Assistent in Telegram» auf den Desktop. Ein Doppelklick, und er antwortet.
4. Damit er den ganzen Tag antwortet: Der Computer soll nicht in den Energiesparmodus gehen, solange er am Strom hängt (Windows: **Einstellungen > System > Netzbetrieb**; Mac: **Systemeinstellungen > Batterie** oder **Energie**).

## Schritt 6 · Das erste Gespräch

Sie probiert es vom Handy aus, in dieser Reihenfolge: «Wie stehen wir?» · «Worum kann ich dich von hier aus bitten?» · ein echtes Angebot. Braucht der Assistent für etwas eine Erlaubnis, bekommt sie in Telegram die Knöpfe für Ja oder Nein.

Fragen Sie nur eine Sache: «Soll ich in Telegram Ihre Kunden beim Namen nennen, oder möchten Sie lieber nur Zahlen?». Speichern Sie die Antwort in `kontext/telegram.md` (`Kundennamen: ja` oder `nein`). Sagt sie Ja, ergänzen Sie mit ihrem OK diese Zeile am Ende der Regeln in `AGENTS.md`: «In Telegram, in meinem privaten Chat mit dem Bot, darfst du meine Kunden nennen; Telefonnummern, Dokumente und Gesundheitsdaten nicht».

Wie er vom Handy aus antwortet: Skill `telegram-beantworten`.

Schließen Sie mit `python telegram/verbinden.py --revisar`: alles auf ✅. Notieren Sie in `entscheidungen/protokoll.md`: «[Datum] · Telegram verbunden».

## Wenn etwas nicht antwortet

- Der Bot antwortet nicht: Das Fenster muss offen sein. Doppelklick auf die Verknüpfung.
- Es heißt, ein anderes Programm lese den Bot (409): Es ist noch ein Fenster offen. Alle schließen und eines öffnen.
- Der Schlüssel wurde gewechselt: noch einmal `--abrir-llave`.
- Alles auf ✅ und trotzdem still: das Fenster schließen, neu öffnen und die erste Zeile lesen, die dort erscheint.
