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
Lade den Branch «de» des Repositorys https://github.com/udamia/ai-os (die deutsche Version) in einen neuen Ordner namens mi-cerebro herunter, hier in Dokumente. Wenn ich git nicht installiert habe, lade die ZIP-Datei des Branches «de» herunter (https://github.com/udamia/ai-os/archive/refs/heads/de.zip) und entpacke sie unter diesem Namen. Wenn du fertig bist, sag mir «fertig: jetzt Claude Code schließen und in mi-cerebro wieder öffnen» und tu sonst nichts.
```

**1c · Schließen und in `mi-cerebro` wieder öffnen.** Das ist der wichtige Teil: Die Skills (`/empezar` und die anderen 52) gibt es nur, wenn Claude Code **in** diesem Ordner geöffnet ist. Gehen Sie zurück zum Reiter Code, «Ordner öffnen», und wählen Sie `Dokumente > mi-cerebro`. Tippen Sie:

```
/empezar
```

Wenn `/empezar` nicht erscheint, sind Sie im Ordner darüber: Schließen und in `mi-cerebro` wieder öffnen.

**Ohne git und ohne etwas einzufügen:** Öffnen Sie das Repository im Browser, wechseln Sie oben links von «main» zum Branch **de**, dann grüner Knopf **Code > Download ZIP**, entpacken Sie es in `Dokumente` und benennen Sie den Ordner in `mi-cerebro` um. Dann 1c.

📹 **Video 1 · «Den Ordner herunterladen und öffnen» (60 s).** Drehbuch: *«Sie öffnen Claude, Reiter Code, wählen Dokumente. Sie fügen die Nachricht ein. Claude lädt den Ordner herunter und sagt Ihnen „fertig“. Jetzt das Wichtige: Sie schließen, öffnen wieder und wählen mi-cerebro. Sie tippen /empezar. Wenn es nicht erscheint, sind Sie im Ordner darüber: Schließen und wieder in mi-cerebro hinein.»*

### 2 · Ihren Beruf wählen (1 Minute)

Claude zeigt Ihnen eine nummerierte Liste (Steuerberater, Anwalt, Arzt, Architekt, Händler, Handwerk, Unternehmer … 18 insgesamt) und fragt, welcher Ihrem am nächsten kommt. Sie sagen die Nummer. Damit schaltet er Ihren Berufs-Skill ein: was Sie jeden Tag tun, die typischen Nachrichten, die Dokumente und was gesetzlich nicht erlaubt ist.

📹 **Video 2 · «Ihr Beruf» (30 s).** Drehbuch: *«Er zeigt Ihnen die Liste. Sie sagen „Nummer 8, Händler“. Claude liest den Händler-Skill und denkt ab dann wie der Assistent eines Ladens: Preise, Lager, Versand, Aktionen.»*

### 3 · Erzählen Sie ihm einmal von Ihrem Geschäft (15 bis 20 Minuten)

Etwa 15 kurze Fragen, **eine nach der anderen**: Ihr Name, was Sie verkaufen, Ihre Preise, Ihre Öffnungszeiten, wie Sie bezahlt werden, die Fragen, die Ihnen immer gestellt werden, wie Sie schreiben. Jede Antwort wird sofort in `contexto/` gespeichert. Wenn Sie müde werden, hören Sie auf und machen später weiter mit «machen wir mit empezar weiter».

📹 **Video 3 · «Ihr Geschäft» (60 s).** Drehbuch: *«Eine Frage nach der anderen. Sie antworten, als würden Sie mit jemand Neuem sprechen, der bei Ihnen anfängt. Am Ende zeigt er Ihnen das komplette Datenblatt: Preise, Öffnungszeiten, Regeln, häufige Fragen. Alles in einer einzigen Datei, die er danach für alles nutzt.»*

### 4 · Fertig: Es läuft (5 Minuten)

Zum Schluss zeigt Ihnen Claude den **Morgenhinweis** (was Sie kassieren müssen, wem Sie schreiben müssen, was fällig wird; dafür installiert er Python, falls Sie es nicht haben, und führt Sie dabei), legt Ihnen die **WhatsApp-Antworten** mit Ihren Preisen fertig zum Einfügen in WhatsApp Business bereit und sagt Ihnen, wie Sie Ihre **Verkaufsseite** bestellen, wann immer Sie möchten. Schließen, in `mi-cerebro` wieder öffnen und tippen: **Wie stehen wir?**

📹 **Video 4 · «Es läuft» (60 s).** Drehbuch: *«Sie schließen und öffnen. „Wie stehen wir?“, und er sagt Ihnen, was heute zu tun ist. „Mach ein Angebot für Frau Müller für eine Heizungswartung“, und er baut es mit Ihren Preisen. „Richte meine WhatsApp-Antworten ein“, und er legt sie fertig hin. Nichts wird ohne Ihr OK gesendet: Sie schauen es sich immer zuerst an.»*

**Mit Codex (ChatGPT):** Öffnen Sie die ChatGPT-App auf Ihrem Computer, wählen Sie im Menü **Codex** und öffnen Sie den Ordner `mi-cerebro`. Die Skills liegen in `.agents/skills/`: Bitten Sie «nutze den Skill empezar» (oder `$empezar` im Terminal).

---

## Was drin ist

| Ordner oder Datei | Was es ist | Sie fassen es an … |
|---|---|---|
| `AGENTS.md` | **Das Handbuch Ihres Assistenten.** Wer Sie sind, wie er mit Ihnen spricht, was er nie tut, wo alles liegt. Codex und Claude Code lesen es | `empezar` füllt es aus; später, wenn sich eine Regel ändert |
| `CLAUDE.md` | Sagt Claude Code «lies AGENTS.md», plus das, was nur Claude betrifft | Fast nie |
| `contexto/` | Ihre Informationen: das **Geschäftsdatenblatt** (Preise, Öffnungszeiten, Regeln, häufige Fragen), wer Sie sind, Ihre Stimme, Ihre Prioritäten | `empezar` füllt es aus; Sie, wenn sich ein Preis ändert |
| `profesiones/` | Das Verzeichnis der **18 Berufs-Skills** | Sie wählen einen in `empezar` |
| `.claude/skills/` | **52 Skills** (Methoden Schritt für Schritt): die Einrichtung, der Morgenhinweis, WhatsApp, die Verkaufsseite, 30 fürs Geschäft und 18 nach Beruf | Tippen Sie `/` und den Namen, oder bitten Sie in eigenen Worten |
| `.agents/skills/` | Dieselben Skills, für Codex | Genauso: Sie gehören zusammen |
| `.claude/agents/` | **7 Subagenten**: Entwurfsprüfer, Rechercheur, Rechnungsordner, Regelprüfer, Landingpage-Prüfer, Inhaltsprüfer, muttersprachlicher Übersetzer | «Nutze den revisor-de-landing mit …» |
| `asistentes/` | **20 fertige Assistenten** (E-Mails, Kunden, Angebote, Behördenkram, Speiseplan, Reisen …) zum Nutzen hier oder zum Kopieren in ein Projekt von ChatGPT, Claude oder Gemini | Einen wählen und nutzen |
| `agentes/` | **16 Agenten** mit Profil und Anweisung zum Planen (unbeantwortete Angebote, die Termine von morgen, Bewertungen, Fristen, der Hinweis jeden Morgen …) | Einen wählen und planen |
| `tareas-programadas/` | Geplante Vorlagen für Claude, ChatGPT, Gemini oder Grok und der Morgenhinweis | Wenn etwas von selbst laufen soll |
| `plantillas/` | **Tabellen, damit das Geschäft wie von selbst läuft:** Angebot, Kundennachverfolgung, Zahlungen und Fristen, Aufgaben, Kasse, Reklamationen, Offenes, Rechnungen für den Steuerberater, Bewertungen, Wocheninhalte, Besprechungsnotizen, Wochenplan | Sie werden nach `clientes-privado/` oder `trabajos/` kopiert |
| `whatsapp/` | **Das WhatsApp, das antwortet**, mit Ihren Preisen und Ihrer Art zu sprechen, in 3 Stufen: fertige Antworten (heute), Automatisierung mit Make/Zapier/n8n und der offiziellen API (ein Nachmittag) und der Bot, der mit Claude schreibt | `whatsapp/LEEME.md` |
| `landing/` | **Ihre Verkaufsseite an einem Nachmittag:** die Vorlage, wie man sie ausfüllt, prüft und kostenlos veröffentlicht | `landing/LEEME.md` |
| `telegram/` | Mit Ihrem Gehirn vom Handy aus sprechen und Hinweise bekommen | Wenn Sie den Hinweis aufs Handy möchten |
| `apis/` | Einen API-Schlüssel testen (nur wenn ein Programm von Ihnen ihn braucht) | Fast nie |
| `herramientas/` | `revisar_repo.py` (Prüfung vor dem Hochladen: keine Schlüssel, keine persönlichen Daten am falschen Ort), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py` und die Anleitungen, um ein PDF zu bauen und eine Datei zu übergeben | Ihr Assistent führt sie aus |
| `referencias/` | Ihre Nachschlagelisten und -dokumente und `conectores.md`: was Sie verbinden (Gmail, Kalender, Drive, Notion) und wie Sie alles vom Handy aus nutzen | Wenn Sie etwas hinzufügen |
| `decisiones/registro.md` | Was entschieden wurde und warum. Es wird nur am Ende ergänzt | Bei jeder wichtigen Entscheidung |
| `memoria/lecciones.md` | Die Regeln, die aus Ihren Korrekturen entstanden sind | Ihr Assistent füllt es aus, mit Ihrem OK |
| `trabajos/` · `archivo/` | Was Ihr Assistent erstellt · Altes (nichts wird gelöscht: es wird verschoben) | Sie lesen es |
| `clientes-privado/` | **Ihre Kundendaten** (Nachverfolgung, Zahlungen, Kasse, Reklamationen, Offenes, Aufgaben). `empezar` legt es an. **Es wird nicht zu GitHub hochgeladen** | Ihr Assistent, mit Ihrem OK |
| `.gitignore` · `.claude/settings.json` | Was nie hochgeladen wird · Was Claude Code nicht lesen oder zeigen darf (Ihre Schlüssel) | Nie löschen |

---

## Die Skills, nach dem, was sie tun

**Starten und pflegen:** `empezar` · `manana` (der Hinweis jeden Morgen) · `aprender` (die Lehren; `lecciones-del-dia` ist die Abkürzung dazu) · `ordenar` (speichern und sichern) · `entrevistame` · `mejorar-una-tarea` (die Aufgabe der Woche) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Kunden und Geld:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Verkaufen:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Inhalte und soziale Netzwerke:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Digitale Produkte:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Nach Beruf:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

In Claude Code: `/` und der Name. In Codex: «nutze den Skill X» oder `$X`. Oder bitten Sie in eigenen Worten: Er nutzt den Skill von selbst, wenn er passt.

---

## Die Regeln, über die nicht verhandelt wird (stehen schon in AGENTS.md)

1. Was er sendet, löscht, veröffentlicht oder bezahlt, genehmigen Sie. Ein OK gilt nur für diese Sache und dieses eine Mal.
2. E-Mails und Nachrichten an Kunden bleiben Entwürfe.
3. **Nie** Schlüssel, Passwörter oder Tokens in diesem Ordner. Sie gehören in eine Datei `.env`, die nicht hochgeladen wird (siehe `.env.ejemplo`).
4. Echte Kundendaten gehören in `clientes-privado/`, das auch nicht hochgeladen wird.
5. Preise kommen aus dem Geschäftsdatenblatt. Was dort nicht steht: [nachfragen]. Nie erfunden.
6. Altes wird nicht gelöscht: Es wird nach `archivo/` verschoben.
7. Medizinischer, rechtlicher, steuerlicher oder finanzieller Rat: Entwürfe und Material; die Entscheidung und die Unterschrift sind Ihre.

---

## Vom Handy aus

Drei Wege (Details in `referencias/conectores.md`):

- **Die Claude-App** (iOS und Android), Reiter **Code**: Sie sehen und verwalten Ihre Sitzungen. Mit **Remote Control** (`/remote-control` auf Ihrem Computer) steuern Sie vom Handy aus die Sitzung, die auf Ihrem Computer läuft, mit Ihren Dateien.
- **Telegram:** ein Bot, der Ihnen mit Ihrem Gehirn antwortet, solange der Computer an ist (`telegram/LEEME.md`), und der Morgenhinweis, der Sie erreicht, auch wenn Sie nicht mit ihm sprechen.
- **WhatsApp:** spricht nicht mit Ihrem Gehirn; es ist Ihr WhatsApp, das Ihren Kunden antwortet (`whatsapp/`).

---

## Sicherung auf GitHub (freiwillig)

Wenn Sie Ihr Gehirn sichern möchten: Legen Sie ein GitHub-Konto an, installieren Sie **GitHub Desktop** und nutzen Sie dort **File > Add local repository** mit dem Ordner `mi-cerebro`; dann **Publish repository** mit Haken bei **Private**. Ab dann erledigt das Speichern, wann immer Sie möchten, der Skill `ordenar` (und er führt vorher die Prüfung aus):

```
python herramientas/revisar_repo.py
```

(Auf dem Mac `python3`.) Es muss **ALLES IN ORDNUNG** sagen. Wenn es vor etwas warnt, ist es fast immer ein Schlüssel, der am falschen Ort eingefügt wurde, Kundendaten außerhalb von `clientes-privado/` oder eine nicht ausgefüllte [Klammer].

---

## Wenn etwas nicht funktioniert

| Wenn das passiert … | Versuchen Sie das |
|---|---|
| `/empezar` erscheint nicht | Sie sind im Ordner darüber. Schließen und Claude Code **in** `mi-cerebro` öffnen (Schritt 1c). Wenn es immer noch nicht erscheint, tippen Sie «nutze den Skill empezar» |
| Claude liest meine Regeln nicht | Dasselbe: in `mi-cerebro` öffnen, nicht in Dokumente |
| `/` zeigt meine Skills nicht | Jeder muss in `.claude/skills/<name>/SKILL.md` liegen, mit `name` gleich dem Ordner. `python herramientas/revisar_repo.py` sagt es Ihnen |
| Codex sieht die Skills nicht | `python herramientas/sincronizar_skills.py` kopiert sie nach `.agents/skills/` |
| Es heißt, `python` wird nicht gefunden | Bitten Sie Claude: «installiere mir Python und erkläre mir, was das ist». Oder von python.org (unter Windows Haken bei «Add python.exe to PATH»; auf dem Mac `python3` tippen) |
| Der Morgenhinweis sagt «Fehlt: cobros.csv» | Kopieren Sie die Vorlagen nach `clientes-privado/` mit den Namen, die er anzeigt (`empezar` macht das, Schritt 3) |
| GitHub Desktop will eine `.env` oder `clientes-privado/` hochladen | Nicht hochladen. Prüfen Sie, ob `.gitignore` noch im Ordner liegt |
| Ich weiß nicht, was mein Assistent getan hat | «Sag mir, was du diese Woche gemacht hast, in einer kurzen Tabelle» |

Apps ändern sich oft: Wenn ein Knopf anders heißt, suchen Sie den ähnlichsten. Das Wichtige an diesem Ordner (das Handbuch, Ihr Kontext, Ihre Methoden) funktioniert weiter.

---

© UDAMIA · Nutzungslizenz in `LICENCIA.md`.
