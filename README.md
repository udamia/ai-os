# Ihr KI-Zweitgehirn

Ein Ordner, in dem alles so eingerichtet ist, dass Claude Code (oder Codex) **vom ersten Tag an als Assistent für Ihr Geschäft** arbeitet: Er weiß, wer Sie sind, was Sie verkaufen, was Sie berechnen und wie Sie sprechen; er kennt Ihren Beruf; er sagt Ihnen jeden Morgen, was zu tun ist; er bringt Ihr WhatsApp dazu, mit Ihren Preisen zu antworten; und er baut Ihre Verkaufsseite an einem Nachmittag.

Sie müssen nicht programmieren können. Es sind 4 Schritte und beim ersten Mal etwa 40 Minuten.

---

## Schritt 0 · Was Sie brauchen (5 Minuten)

- **Ein bezahltes Claude-Konto** (Pro-Abo oder höher). Claude Code funktioniert nicht mit dem kostenlosen.
- **Die Claude-App auf Ihrem Computer** (Windows oder Mac), mit dem Reiter **Code**. Wenn Sie lieber Codex (ChatGPT) nutzen, geht das auch: siehe «Mit Codex» weiter unten.
- **Python:** brauchen Sie jetzt noch nicht. Wenn ein Skill es braucht (der Morgenhinweis, die Prüfung vor dem Hochladen), sagt Claude es Ihnen und führt Sie in 3 Minuten durch die Installation von python.org.
- **GitHub:** freiwillig. Das Repository ist öffentlich, und Sie können es ohne Konto herunterladen; ein Konto lohnt sich nur, wenn Sie eine Sicherung Ihres Gehirns möchten (am Ende dieser Seite).

Wie lange jeder Schritt dauert: Schritt 1, 5 bis 10 Minuten · Schritt 2, 1 Minute · Schritt 3, 15 bis 20 Minuten · Schritt 4, 5 Minuten.


---

## Installation in 4 Schritten

### 1 · Den Ordner herunterladen und öffnen (5 bis 10 Minuten)

Claude Code arbeitet **in einem Ordner**: Zuerst wählen Sie den Ordner, erst dann wird geschrieben. Deshalb hat dieser Schritt drei Teile.

**1a · Claude Code in Ihrem Ordner Dokumente öffnen.** In der Claude-App, Reiter **Code**, tippen Sie auf «Ordner öffnen» (oder «Projekt wählen») und wählen **Dokumente**.

**1b · Fügen Sie diese Nachricht ein:**

```
Lade den Branch «de» des Repositorys https://github.com/udamia/ai-os (die deutsche Version) in einen neuen Ordner namens mein-gehirn herunter, hier in Dokumente. Wenn ich git nicht installiert habe, lade die ZIP-Datei des Branches «de» herunter (https://github.com/udamia/ai-os/archive/refs/heads/de.zip) und entpacke sie unter diesem Namen. Wenn du fertig bist, sag mir «fertig: jetzt Claude Code schließen und in mein-gehirn wieder öffnen» und tu sonst nichts.
```

**1c · Schließen und in `mein-gehirn` wieder öffnen.** Das ist der wichtige Teil: Die Skills (`/anfangen` und die anderen 52) gibt es nur, wenn Claude Code **in** diesem Ordner geöffnet ist. Gehen Sie zurück zum Reiter Code, «Ordner öffnen», und wählen Sie `Dokumente > mein-gehirn`. Tippen Sie:

```
/anfangen
```

Wenn `/anfangen` nicht erscheint, sind Sie im Ordner darüber: Schließen und in `mein-gehirn` wieder öffnen.

**Ohne git und ohne etwas einzufügen:** Öffnen Sie das Repository im Browser, wechseln Sie oben links von «main» zum Branch **de**, dann grüner Knopf **Code > Download ZIP**, entpacken Sie es in `Dokumente` und benennen Sie den Ordner in `mein-gehirn` um. Dann 1c.

📹 **Video 1 · «Den Ordner herunterladen und öffnen» (60 s).** Drehbuch: *«Sie öffnen Claude, Reiter Code, wählen Dokumente. Sie fügen die Nachricht ein. Claude lädt den Ordner herunter und sagt Ihnen „fertig“. Jetzt das Wichtige: Sie schließen, öffnen wieder und wählen mein-gehirn. Sie tippen /anfangen. Wenn es nicht erscheint, sind Sie im Ordner darüber: Schließen und wieder in mein-gehirn hinein.»*

### 2 · Ihren Beruf wählen (1 Minute)

Claude zeigt Ihnen eine nummerierte Liste (Steuerberater, Anwalt, Arzt, Architekt, Händler, Handwerk, Unternehmer … 18 insgesamt) und fragt, welcher Ihrem am nächsten kommt. Sie sagen die Nummer. Damit schaltet er Ihren Berufs-Skill ein: was Sie jeden Tag tun, die typischen Nachrichten, die Dokumente und was gesetzlich nicht erlaubt ist.

📹 **Video 2 · «Ihr Beruf» (30 s).** Drehbuch: *«Er zeigt Ihnen die Liste. Sie sagen „Nummer 8, Händler“. Claude liest den Händler-Skill und denkt ab dann wie der Assistent eines Ladens: Preise, Lager, Versand, Aktionen.»*

### 3 · Erzählen Sie ihm einmal von Ihrem Geschäft (15 bis 20 Minuten)

Etwa 15 kurze Fragen, **eine nach der anderen**: Ihr Name, was Sie verkaufen, Ihre Preise, Ihre Öffnungszeiten, wie Sie bezahlt werden, die Fragen, die Ihnen immer gestellt werden, wie Sie schreiben. Jede Antwort wird sofort in `kontext/` gespeichert. Wenn Sie müde werden, hören Sie auf und machen später weiter mit «machen wir mit anfangen weiter».

📹 **Video 3 · «Ihr Geschäft» (60 s).** Drehbuch: *«Eine Frage nach der anderen. Sie antworten, als würden Sie mit jemand Neuem sprechen, der bei Ihnen anfängt. Am Ende zeigt er Ihnen das komplette Datenblatt: Preise, Öffnungszeiten, Regeln, häufige Fragen. Alles in einer einzigen Datei, die er danach für alles nutzt.»*

### 4 · Fertig: Es läuft (5 Minuten)

Zum Schluss zeigt Ihnen Claude den **Morgenhinweis** (was Sie kassieren müssen, wem Sie schreiben müssen, was fällig wird; dafür installiert er Python, falls Sie es nicht haben, und führt Sie dabei), legt Ihnen die **WhatsApp-Antworten** mit Ihren Preisen fertig zum Einfügen in WhatsApp Business bereit und sagt Ihnen, wie Sie Ihre **Verkaufsseite** bestellen, wann immer Sie möchten. Schließen, in `mein-gehirn` wieder öffnen und tippen: **Wie stehen wir?**

📹 **Video 4 · «Es läuft» (60 s).** Drehbuch: *«Sie schließen und öffnen. „Wie stehen wir?“, und er sagt Ihnen, was heute zu tun ist. „Mach ein Angebot für Frau Müller für eine Heizungswartung“, und er baut es mit Ihren Preisen. „Richte meine WhatsApp-Antworten ein“, und er legt sie fertig hin. Nichts wird ohne Ihr OK gesendet: Sie schauen es sich immer zuerst an.»*

**Mit Codex (ChatGPT):** Öffnen Sie die ChatGPT-App auf Ihrem Computer, wählen Sie im Menü **Codex** und öffnen Sie den Ordner `mein-gehirn`. Die Skills liegen in `.agents/skills/`: Bitten Sie «nutze den Skill anfangen» (oder `$anfangen` im Terminal).

---

## Was drin ist

| Ordner oder Datei | Was es ist | Sie fassen es an … |
|---|---|---|
| `AGENTS.md` | **Das Handbuch Ihres Assistenten.** Wer Sie sind, wie er mit Ihnen spricht, was er nie tut, wo alles liegt. Codex und Claude Code lesen es | `anfangen` füllt es aus; später, wenn sich eine Regel ändert |
| `CLAUDE.md` | Sagt Claude Code «lies AGENTS.md», plus das, was nur Claude betrifft | Fast nie |
| `kontext/` | Ihre Informationen: das **Geschäftsdatenblatt** (Preise, Öffnungszeiten, Regeln, häufige Fragen), wer Sie sind, Ihre Stimme, Ihre Prioritäten | `anfangen` füllt es aus; Sie, wenn sich ein Preis ändert |
| `berufe/` | Das Verzeichnis der **18 Berufs-Skills** | Sie wählen einen in `anfangen` |
| `.claude/skills/` | **52 Skills** (Methoden Schritt für Schritt): die Einrichtung, der Morgenhinweis, WhatsApp, die Verkaufsseite, 30 fürs Geschäft und 18 nach Beruf | Tippen Sie `/` und den Namen, oder bitten Sie in eigenen Worten |
| `.agents/skills/` | Dieselben Skills, für Codex | Genauso: Sie gehören zusammen |
| `.claude/agents/` | **7 Subagenten**: Entwurfsprüfer, Rechercheur, Rechnungsordner, Regelprüfer, Landingpage-Prüfer, Inhaltsprüfer, muttersprachlicher Übersetzer | «Nutze den landingpage-pruefer mit …» |
| `assistenten/` | **20 fertige Assistenten** (E-Mails, Kunden, Angebote, Behördenkram, Speiseplan, Reisen …) zum Nutzen hier oder zum Kopieren in ein Projekt von ChatGPT, Claude oder Gemini | Einen wählen und nutzen |
| `agenten/` | **16 Agenten** mit Profil und Anweisung zum Planen (unbeantwortete Angebote, die Termine von morgen, Bewertungen, Fristen, der Hinweis jeden Morgen …) | Einen wählen und planen |
| `geplante-aufgaben/` | Geplante Vorlagen für Claude, ChatGPT, Gemini oder Grok und der Morgenhinweis | Wenn etwas von selbst laufen soll |
| `vorlagen/` | **Tabellen, damit das Geschäft wie von selbst läuft:** Angebot, Kundennachverfolgung, Zahlungen und Fristen, Aufgaben, Kasse, Reklamationen, Offenes, Rechnungen für den Steuerberater, Bewertungen, Wocheninhalte, Besprechungsnotizen, Wochenplan | Sie werden nach `kunden-privat/` oder `arbeiten/` kopiert |
| `whatsapp/` | **Das WhatsApp, das antwortet**, mit Ihren Preisen und Ihrer Art zu sprechen, in 3 Stufen: fertige Antworten (heute), Automatisierung mit Make/Zapier/n8n und der offiziellen API (ein Nachmittag) und der Bot, der mit Claude schreibt | `whatsapp/LIESMICH.md` |
| `landing/` | **Ihre Verkaufsseite an einem Nachmittag:** die Vorlage, wie man sie ausfüllt, prüft und kostenlos veröffentlicht | `landing/LIESMICH.md` |
| `telegram/` | Mit Ihrem Gehirn vom Handy aus sprechen und Hinweise bekommen | Wenn Sie den Hinweis aufs Handy möchten |
| `apis/` | Einen API-Schlüssel testen (nur wenn ein Programm von Ihnen ihn braucht) | Fast nie |
| `werkzeuge/` | `repo_pruefen.py` (Prüfung vor dem Hochladen: keine Schlüssel, keine persönlichen Daten am falschen Ort), `morgenhinweis.py`, `landing_pruefen.py`, `skills_abgleichen.py` und die Anleitungen, um ein PDF zu bauen und eine Datei zu übergeben | Ihr Assistent führt sie aus |
| `referenzen/` | Ihre Nachschlagelisten und -dokumente und `konnektoren.md`: was Sie verbinden (Gmail, Kalender, Drive, Notion) und wie Sie alles vom Handy aus nutzen | Wenn Sie etwas hinzufügen |
| `entscheidungen/protokoll.md` | Was entschieden wurde und warum. Es wird nur am Ende ergänzt | Bei jeder wichtigen Entscheidung |
| `gedaechtnis/lektionen.md` | Die Regeln, die aus Ihren Korrekturen entstanden sind | Ihr Assistent füllt es aus, mit Ihrem OK |
| `arbeiten/` · `archiv/` | Was Ihr Assistent erstellt · Altes (nichts wird gelöscht: es wird verschoben) | Sie lesen es |
| `kunden-privat/` | **Ihre Kundendaten** (Nachverfolgung, Zahlungen, Kasse, Reklamationen, Offenes, Aufgaben). `anfangen` legt es an. **Es wird nicht zu GitHub hochgeladen** | Ihr Assistent, mit Ihrem OK |
| `.gitignore` · `.claude/settings.json` | Was nie hochgeladen wird · Was Claude Code nicht lesen oder zeigen darf (Ihre Schlüssel) | Nie löschen |

---

## Die Skills, nach dem, was sie tun

**Starten und pflegen:** `anfangen` · `morgen` (der Hinweis jeden Morgen) · `dazulernen` (die Lehren; `lektionen-des-tages` ist die Abkürzung dazu) · `aufraeumen` (speichern und sichern) · `interviewe-mich` · `aufgabe-verbessern` (die Aufgabe der Woche) · `mein-gehirn-pruefen` · `gedaechtnis-und-skills` · `wochenrueckblick` · `monatsabschluss`.

**Kunden und Geld:** `whatsapp` · `support-postfach` · `reklamationen-und-erstattungen` · `kommentare-und-dms` · `gewinn-und-kasse` · `schnelles-angebot` · `in-meinem-ton-antworten` · `besprechung-zusammenfassen`.

**Verkaufen:** `brief-blickwinkel-angebot` · `verkaufsseite` · `landingpage-bewerten` · `skripte-und-texte` · `quiz-funnel` · `verkaufsvideo-und-kundenstimmen` · `produkt-starten`.

**Inhalte und soziale Netzwerke:** `organische-inhalte` · `viralitaet` · `videoformate` · `video-transkribieren`.

**Digitale Produkte:** `ebook-von-null` · `recherche-und-inhalt` · `cover-und-mockups` · `buch-uebersetzen`.

**Nach Beruf:** `beruf-steuerberater`, `-rechtsanwalt`, `-arzt`, `-psychologe`, `-zahnarzt`, `-ernaehrungsberater`, `-architekt`, `-haendler`, `-immobilien`, `-gastronomie`, `-lehrkraft`, `-designer`, `-berater`, `-marketing`, `-personalwesen`, `-handwerk`, `-unternehmer`, `-tierarzt`.

In Claude Code: `/` und der Name. In Codex: «nutze den Skill X» oder `$X`. Oder bitten Sie in eigenen Worten: Er nutzt den Skill von selbst, wenn er passt.

---

## Die Regeln, über die nicht verhandelt wird (stehen schon in AGENTS.md)

1. Was er sendet, löscht, veröffentlicht oder bezahlt, genehmigen Sie. Ein OK gilt nur für diese Sache und dieses eine Mal.
2. E-Mails und Nachrichten an Kunden bleiben Entwürfe.
3. **Nie** Schlüssel, Passwörter oder Tokens in diesem Ordner. Sie gehören in eine Datei `.env`, die nicht hochgeladen wird (siehe `.env.beispiel`).
4. Echte Kundendaten gehören in `kunden-privat/`, das auch nicht hochgeladen wird.
5. Preise kommen aus dem Geschäftsdatenblatt. Was dort nicht steht: [nachfragen]. Nie erfunden.
6. Altes wird nicht gelöscht: Es wird nach `archiv/` verschoben.
7. Medizinischer, rechtlicher, steuerlicher oder finanzieller Rat: Entwürfe und Material; die Entscheidung und die Unterschrift sind Ihre.

---

## Vom Handy aus

Drei Wege (Details in `referenzen/konnektoren.md`):

- **Die Claude-App** (iOS und Android), Reiter **Code**: Sie sehen und verwalten Ihre Sitzungen. Mit **Remote Control** (`/remote-control` auf Ihrem Computer) steuern Sie vom Handy aus die Sitzung, die auf Ihrem Computer läuft, mit Ihren Dateien.
- **Telegram:** ein Bot, der Ihnen mit Ihrem Gehirn antwortet, solange der Computer an ist (`telegram/LIESMICH.md`), und der Morgenhinweis, der Sie erreicht, auch wenn Sie nicht mit ihm sprechen.
- **WhatsApp:** spricht nicht mit Ihrem Gehirn; es ist Ihr WhatsApp, das Ihren Kunden antwortet (`whatsapp/`).

---

## Sicherung auf GitHub (freiwillig)

Wenn Sie Ihr Gehirn sichern möchten: Legen Sie ein GitHub-Konto an, installieren Sie **GitHub Desktop** und nutzen Sie dort **File > Add local repository** mit dem Ordner `mein-gehirn`; dann **Publish repository** mit Haken bei **Private**. Ab dann erledigt das Speichern, wann immer Sie möchten, der Skill `aufraeumen` (und er führt vorher die Prüfung aus):

```
python werkzeuge/repo_pruefen.py
```

(Auf dem Mac `python3`.) Es muss **ALLES IN ORDNUNG** sagen. Wenn es vor etwas warnt, ist es fast immer ein Schlüssel, der am falschen Ort eingefügt wurde, Kundendaten außerhalb von `kunden-privat/` oder eine nicht ausgefüllte [Klammer].

---

## Wenn Sie weitergehen möchten

Ihr Zweitgehirn arbeitet schon mit den 4 Schritten. Und es hat noch mehr zur Hand, wann immer Sie möchten. Schreiben Sie:

```
/optionen-ansehen
```

Sie sehen jede Möglichkeit mit ihrem Nutzen, einem Beispiel und dem, was Sie schreiben. Sie stehen auch in der Datei **`optionen.html`** in Ihrem Ordner: Sie öffnet sich per Doppelklick.

| Für… | Schreiben Sie |
|---|---|
| Ihre Verkaufsseite, veröffentlicht | `/einrichten-seite` |
| Ihr WhatsApp, das mit Ihren Preisen antwortet | `/einrichten-whatsapp` |
| Ihren Assistenten in Telegram, vom Handy aus | `/einrichten-telegram` |
| Ihr Instagram: Sie sehen den Beitrag, sagen Ja, und er erscheint | `/einrichten-instagram` |
| Erinnerungen an Zahlungen, Anrufe und Fristen | `/einrichten-erinnerungen` |
| Ihre E-Mail und Ihren Kalender im Morgenhinweis | `/einrichten-email` |
| Agenten, die Ihnen fertige Arbeit hinlegen | `/einrichten-agenten` |
| Einen Assistenten für jedes Thema | `/einrichten-assistenten` |
| Die Claude-App auf dem Handy, verbunden | `/einrichten-handy` |
| Eine private Kopie Ihres Ordners | `/einrichten-sicherung` |
| Ihr Buch oder Ihren Ratgeber im Verkauf | `/einrichten-produkt` |
| Ihre Meta-App, für WhatsApp und Instagram | `/einrichten-meta` |
| Mehrere Aufgaben gleichzeitig, in VS Code | `/einrichten-experte` |

Ihr Assistent geht mit Ihnen, einen Schritt nach dem anderen. In Codex mit `$`: `$einrichten-telegram`.

**Um die neueste Version Ihres Ordners zu holen**, sagen Sie ihm: «aktualisiere mein Gehirn». Ihre Informationen bleiben, wie sie sind. Kennt Ihr Assistent das nicht, fügen Sie ihm das hier ein:

```
Lade https://raw.githubusercontent.com/udamia/ai-os/de/werkzeuge/aktualisieren.py in den Ordner werkzeuge meines Gehirns, führe python werkzeuge/aktualisieren.py aus, erzähl mir, was geholt wird, und führe es mit meinem OK noch einmal mit --hacer aus.
```

---

## Wenn etwas nicht funktioniert

| Wenn das passiert … | Versuchen Sie das |
|---|---|
| `/anfangen` erscheint nicht | Sie sind im Ordner darüber. Schließen und Claude Code **in** `mein-gehirn` öffnen (Schritt 1c). Wenn es immer noch nicht erscheint, tippen Sie «nutze den Skill anfangen» |
| Claude liest meine Regeln nicht | Dasselbe: in `mein-gehirn` öffnen, nicht in Dokumente |
| `/` zeigt meine Skills nicht | Jeder muss in `.claude/skills/<name>/SKILL.md` liegen, mit `name` gleich dem Ordner. `python werkzeuge/repo_pruefen.py` sagt es Ihnen |
| Codex sieht die Skills nicht | `python werkzeuge/skills_abgleichen.py` kopiert sie nach `.agents/skills/` |
| Es heißt, `python` wird nicht gefunden | Bitten Sie Claude: «installiere mir Python und erkläre mir, was das ist». Oder von python.org (unter Windows Haken bei «Add python.exe to PATH»; auf dem Mac `python3` tippen) |
| Der Morgenhinweis sagt «Fehlt: zahlungen.csv» | Kopieren Sie die Vorlagen nach `kunden-privat/` mit den Namen, die er anzeigt (`anfangen` macht das, Schritt 3) |
| GitHub Desktop will eine `.env` oder `kunden-privat/` hochladen | Nicht hochladen. Prüfen Sie, ob `.gitignore` noch im Ordner liegt |
| Ich weiß nicht, was mein Assistent getan hat | «Sag mir, was du diese Woche gemacht hast, in einer kurzen Tabelle» |

Apps ändern sich oft: Wenn ein Knopf anders heißt, suchen Sie den ähnlichsten. Das Wichtige an diesem Ordner (das Handbuch, Ihr Kontext, Ihre Methoden) funktioniert weiter.

---

© UDAMIA · Nutzungslizenz in `LIZENZ.md`.
