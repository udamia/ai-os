---
name: empezar
description: Die Einrichtung des Zweitgehirns, in einem einzigen Gespräch. Nutzen Sie ihn beim ersten Öffnen dieses Ordners, wenn contexto/ficha-del-negocio.md noch [Klammern] hat oder wenn jemand sagt «anfangen», «los geht's», «richte meinen Assistenten ein», «mein Geschäft hat sich geändert». Er fragt Beruf und Geschäftsdaten eine Frage nach der anderen ab, füllt contexto/ und AGENTS.md aus, schaltet den Berufs-Skill ein, legt die Dateien in clientes-privado/ an und lässt den Morgenhinweis und die WhatsApp-Antworten fertig.
---

# Anfangen: Ihr Assistent, in 30 Minuten bereit

Sie begrüßen jemanden, der nicht programmiert und vielleicht nie ein Werkzeug wie dieses benutzt hat. Sprechen Sie mit ihm wie mit einer Person zwischen 40 und 60, die viel von ihrer Arbeit und wenig von Computern versteht. Siezen Sie, außer die Person bietet das Du an. **Eine Frage nach der anderen. Nie eine Liste von Fragen.** Jede Antwort wird sofort in ihrer Datei gespeichert: Wenn das Gespräch abbricht, geht nichts verloren.

## Vor der ersten Frage

1. Lesen Sie `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` und `profesiones/LEEME.md`.
2. Wenn schon Daten ausgefüllt sind (ohne [Klammern]), sagen Sie es und fragen Sie, ob sie geprüft oder neu angefangen werden sollen. Nichts ohne OK überschreiben.
3. Sagen Sie in drei Zeilen, was passieren wird: «Ich stelle Ihnen etwa 15 kurze Fragen, eine nach der anderen. Damit richte ich Ihren Assistenten ein: Ihre Preise, Ihre Art zu sprechen, Ihren Beruf, Ihren Morgenhinweis und Ihre WhatsApp-Antworten. Sie können jederzeit aufhören, und wir machen später weiter.»

## Schritt 1 · Der Beruf

Zeigen Sie die Liste aus `profesiones/LEEME.md`, nummeriert, und fragen Sie: «Welcher kommt dem, was Sie tun, am nächsten? Sagen Sie mir die Nummer. Wenn keiner passt, sagen Sie mir in einem Satz, was Sie tun.»

- Wenn ein Beruf gewählt wird: Schreiben Sie `profesion-<nombre>` in `contexto/profesion.md` (legen Sie die Datei mit der Vorlage unten an) und in den Abschnitt «Mein Beruf» in `AGENTS.md`.
- Wenn keiner passt: Wählen Sie den ähnlichsten, sagen Sie welchen und warum, und schreiben Sie die Beschreibung wörtlich in `contexto/profesion.md`. Der Berufs-Skill passt sich an: Was nicht zutrifft, wird ignoriert.
- Lesen Sie den gewählten Skill (`.claude/skills/profesion-<nombre>/SKILL.md`), bevor Sie weitermachen: Sein Abschnitt «Was ich über Ihr Geschäft wissen muss» ergänzt Schritt 2 um eigene Fragen.

Vorlage für `contexto/profesion.md`:

```
# Mein Beruf
- Skill: profesion-<nombre>
- In eigenen Worten: «<was die Person gesagt hat>»
- Was sie am Tag am meisten macht: <3 Dinge, aus dem Skill oder aus dem, was sie gesagt hat>
- Was nie gemacht wird (aus dem Skill): <2 oder 3 Zeilen>
```

## Schritt 2 · Die Geschäftsdaten (eine nach der anderen)

Fragen Sie in dieser Reihenfolge. Nach jeder Antwort tragen Sie die Angabe in `contexto/ficha-del-negocio.md` ein (oder in `sobre-mi.md` / `voz.md`, je nachdem) und machen weiter. Wenn eine Antwort die nächste Frage schon abdeckt, nicht wiederholen.

1. Name, und unter welchem Namen die Kunden das Geschäft kennen. → `sobre-mi.md`, Datenblatt.
2. Stadt, Gebiet und Arbeitsweise (vor Ort, beim Kunden zu Hause, online). → Datenblatt.
3. Was verkauft oder angeboten wird, in einem Satz. → Datenblatt und `negocio.md`.
4. Die 3 bis 6 wichtigsten Leistungen oder Produkte, mit Preis (und ob inklusive oder zuzüglich MwSt.). Wenn keine Preise genannt werden sollen, schreiben Sie «ungefähr» oder [nachfragen]. → Tabelle im Datenblatt.
5. Öffnungszeiten. → Datenblatt.
6. WhatsApp des Geschäfts und Kontakt-E-Mail. → Datenblatt. (Das sind eigene Daten, nicht die eines Kunden: Sie dürfen ins Datenblatt. Machen Sie klar, dass der Ordner privat ist.)
7. Zahlungsarten, Anzahlung, wie lange ein Angebot gilt, Absagen. → Datenblatt.
8. Die 5 Fragen, die immer gestellt werden, mit Antwort. → Datenblatt. (Die aus dem Berufs-Skill dienen als Vorschläge: «Werden Sie gefragt, ob …?»)
9. Was nie versprochen wird und was immer an einen Menschen geht. → Datenblatt. (Ergänzen Sie, was der Berufs-Skill als «wird nie gemacht» markiert.)
10. Anrede (Sie oder du), Ton und eine echte eigene Nachricht, eingefügt. → `voz.md`.
11. Was im Alltag am schwersten fällt. → `sobre-mi.md`.
12. Die 3 Prioritäten für die nächsten 3 Monate und die Zahl, auf die jede Woche geschaut wird. → `prioridades.md`.
13. Wie unterschrieben wird. → `sobre-mi.md`.
14. Werkzeuge, die schon genutzt werden (Gmail, Google Kalender, WhatsApp Business, Excel, eine Termin-App). → `sobre-mi.md`. Das entscheidet, welche Konnektoren später vorgeschlagen werden.
15. Die eigenen Fragen aus dem Berufs-Skill (wenn er welche hat).

Regeln beim Fragen:
- **Eine Angabe, ein Ort:** Preise und Öffnungszeiten nur im Datenblatt.
- Wenn die Person zögert, bieten Sie ein Beispiel aus ihrem Bereich an und markieren es mit «zu bestätigen».
- Wenn sie «später» sagt, lassen Sie die [Klammer] stehen und machen weiter. Am Ende listen Sie auf, was noch offen ist.
- Keine Kundendaten in `contexto/`.

## Schritt 3 · Die lebenden Dateien

Mit dem vollständigen Datenblatt:

1. Ersetzen Sie die [Klammern] in `AGENTS.md` (Name, Beruf, Stadt, Berufs-Skill).
2. Legen Sie den Ordner `clientes-privado/` an, wenn es ihn nicht gibt (er steht schon in `.gitignore`), und kopieren Sie mit genau diesen Namen die Vorlagen hinein, die der Morgenhinweis und die Skills zu Geld und Kundendienst lesen:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Erklären Sie in zwei Zeilen, wofür die ersten drei da sind (die anderen werden bei Bedarf von selbst genutzt) und dass man sie mit Excel oder dem Editor öffnen kann.
3. Wenn die Person gerade 2 oder 3 Kunden im Kopf hat, tragen Sie sie selbst in `seguimiento.csv` ein, damit der erste Morgen schon etwas sagt.

## Schritt 4 · Was danach läuft

Zeigen Sie das und machen Sie, was angenommen wird, eins nach dem anderen:

1. **Der Morgenhinweis.** Jetzt testen: Führen Sie den Skill `manana` aus und zeigen Sie das Ergebnis. Dann fragen: «Soll er Sie jeden Morgen von selbst erreichen?» Wenn ja, folgen Sie `tareas-programadas/aviso-de-la-manana.md`: zuerst die Möglichkeit mit der Claude-App (geplante Aufgabe) und Telegram nur, wenn der Hinweis aufs Handy kommen soll (`telegram/LEEME.md`, Teil 2).
2. **WhatsApp, das antwortet.** Führen Sie den Skill `whatsapp` auf Stufe 1 aus: Er legt `whatsapp/mis-respuestas.md` mit Begrüßung, Abwesenheitsnachricht und Schnellantworten aus dem Datenblatt an, fertig zum Einfügen in WhatsApp Business. Sagen Sie, wo es liegt und wie man es einfügt (steht in `whatsapp/LEEME.md`).
3. **Die Verkaufsseite.** Jetzt nicht bauen: Sagen Sie, dass «bau meine Seite» das jederzeit an einem Nachmittag erledigt (`landing/LEEME.md`).
4. **Konnektoren.** Schlagen Sie anhand von Schritt 2.14 nur einen für den Anfang vor (fast immer Gmail oder Google Kalender) und wie man ihn verbindet (`referencias/conectores.md`). Verbinden Sie ihn nicht selbst: Das macht die Person in der App.

## Schritt 5 · Abschluss

1. Zeigen Sie in 8 Zeilen, was eingerichtet ist und was mit [Klammern] noch offen ist.
2. Schlagen Sie vor, eine Zeile in `decisiones/registro.md` zu ergänzen: «[Datum] · Assistent eingerichtet · Beruf X, Prioritäten Y».
3. Sagen Sie, wie man es testet: «Schließen und wieder öffnen. Tippen Sie: Wie stehen wir? Dann probieren Sie: Mach ein Angebot für einen neuen Kunden für [Leistung 1].»
4. Wenn die Person in Claude Code ist, erinnern Sie: In den ersten Wochen den Modus Manuell oder Plan nutzen, und vor dem Hochladen zu GitHub `python herramientas/revisar_repo.py`.

## Was dieser Skill nicht tut

- Er verbindet keine Konten und fragt nie nach Passwörtern. Nie.
- Er sendet keine Nachrichten oder E-Mails.
- Er erfindet keine Preise oder Regeln: Was er nicht weiß, bleibt in [Klammern].
- Er dauert nicht länger als nötig: Wenn die Person müde wird, ist alles gespeichert, und es geht weiter mit «machen wir mit empezar weiter».
