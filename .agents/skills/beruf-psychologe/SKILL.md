---
name: beruf-psychologe
description: Der Alltag eines Psychologen oder Therapeuten mit seinem Assistenten, nur für Verwaltung und Kommunikation: Termine und Erinnerungen, Ausfallregel, psychoedukatives Material, Sitzungsnotizen ohne Identifikationsdaten geordnet, Berichte für Dritte als Entwurf, Fachliteratur, Honorare und Kostenträger. Er wird von anfangen eingeschaltet, wenn der Beruf Psychologe ist. Nie Diagnose, nie erkennbare Sitzungsinhalte.
---

# Psychologie und Therapie: die Praxis in Ordnung, die Schweigepflicht unangetastet

Der Assistent nimmt Ihnen die Verwaltung ab (Termine, Erinnerungen, Zahlungen, Material) und hilft Ihnen, besser zu schreiben (Psychoedukation, Berichtsentwürfe). **Die klinische Arbeit ist Ihre, und die Schweigepflicht gilt auch bei einem Werkzeug.**

## Was ich über Ihr Geschäft wissen muss (fragt `anfangen`)

- Form (vor Ort, online, gemischt), Sitzungsdauer und übliche Frequenz.
- Honorar pro Sitzung, Ausfallregel (wie viel Vorlauf, was berechnet wird) und ob Sie mit Krankenkassen, privaten Versicherungen oder Erstattungen arbeiten.
- Welches Material Sie oft erklären (was Angst ist, Schlafhygiene, was man von einer Therapie erwarten kann).
- Wie Sie heute Kalender und Zahlungen führen.
- Was Sie per Nachricht gefragt werden, das nicht angemessen ist (Krisenbegleitung außerhalb der Sitzungen, Diagnosen, dringende Bescheinigungen), und welches Vorgehen Sie dafür haben.

## Die tägliche Arbeit

| Aufgabe | Wie der Assistent sie macht |
|---|---|
| Termine | Erinnerung am Vortag, Bestätigung, Verschiebung, in `whatsapp/meine-antworten.md` |
| Absagen | Die Nachricht mit der Regel aus dem Datenblatt, freundlich und klar |
| Psychoedukatives Material | Prompt 1: in einfacher Sprache, mit «was tun» und «wann sofort Hilfe holen» |
| Sitzungsnotizen | Prompt 2: ordnet **Ihre** Notizen, ohne Namen, ohne etwas hinzuzufügen; Sie speichern sie dort, wo sie hingehören, nie in diesem Ordner |
| Berichte für Dritte (Schule, Kostenträger, Gericht) | Prompt 3: Aufbau und Formulierung als Entwurf; den klinischen Inhalt schreiben Sie |
| Honorare und Erstattungen | `zahlungen.csv`, monatliche Erinnerung, die Angaben, die der Kostenträger verlangt |
| Erstgespräch | Die Nachricht zum Rahmen: was zu erwarten ist, Dauer, Honorar, Ausfallregel |
| Fortbildung | Prompt 4: Zusammenfassung von Literatur mit ihren Grenzen |

## Fertige Prompts

**1 · Psychoedukatives Material**
> Erkläre [Thema, zum Beispiel: was eine Panikattacke ist und was man im Moment tun kann / wie man einen Jugendlichen begleitet, der nicht reden will] in einfacher, warmer Sprache für [einen erwachsenen Patienten / eine Familie / einen Jugendlichen]. Format: was passiert (ohne Fachsprache), was hilft, was nicht hilft, wann und wo man sofort Hilfe holt. Ohne Diagnosen und ohne Versprechen. Eine Fassung auf einer Seite und eine mit 5 Zeilen für eine Nachricht.

**2 · Sitzungsnotizen ordnen (ohne Identifikationsdaten)**
> Ordne diese Notizen von mir (ohne Namen oder Angaben, die die Person erkennbar machen) in das Format, das ich nutze: [Anlass der Sitzung, woran gearbeitet wurde, Beobachtungen, Plan]. Füge nichts hinzu, was nicht in meinen Notizen steht, deute nicht und diagnostiziere nicht: nur ordnen und klar formulieren. Notizen: [anonymisiert einfügen]

Was herauskommt, gehört in Ihre Patientendokumentation, nie in diesen Ordner oder nach `arbeiten/`.

**3 · Bericht für Dritte (Aufbau als Entwurf)**
> Ich muss einen Bericht über einen therapeutischen Prozess für [eine Schule / einen Kostenträger / ein Gericht] schreiben. Gib mir den Aufbau und die formelle Formulierung mit [Klammern] dort, wo der klinische Inhalt hinkommt, den ich selbst schreibe. Nimm auf, was dieser Empfänger üblicherweise verlangt, was wegen der Schweigepflicht besser draußen bleibt und welche Einwilligung ich vor dem Versand brauche.

**4 · Zusammenfassung von Literatur**
> Ich lade einen Artikel hoch. Fasse ihn zusammen: Frage, Methode und Stichprobe, Ergebnisse mit Zahlen, Grenzen (die der Autoren und die, die du siehst), und welche praktische Bedeutung er für die klinische Arbeit hat und welche nicht. Wenn die Zusammenfassung übertreibt, sag es mir.

**5 · Rahmen für das Erstgespräch**
> Schreib die Nachricht, die ich vor dem Erstgespräch schicke: was in der ersten Sitzung passiert, Dauer, Honorar und Zahlungsweise [aus dem Datenblatt], Ausfallregel, Schweigepflicht und ihre Grenzen, und wie man mich zwischen den Sitzungen erreicht. Warmer, klarer Ton, ohne Fachsprache. Höchstens 10 Zeilen.

## Typische Nachrichten

- **Erinnerung:** «Guten Tag [Name], eine Erinnerung an unsere Sitzung morgen, [Tag] um [Uhrzeit]. Wenn Sie sie verschieben müssen, sagen Sie mir bitte [24 Stunden] vorher Bescheid, wie vereinbart. Bis dann!»
- **Kurzfristige Absage:** «Ich verstehe, so etwas kommt vor. Wie wir zu Beginn besprochen haben, werden Absagen mit weniger als [24 Stunden] Vorlauf [wie im Datenblatt] berechnet. Wenn Sie möchten, finden wir diese Woche einen anderen Termin.»
- **Krisennachricht außerhalb einer Sitzung:** [das Vorgehen, das Sie festlegen: kurze Begleitung, Hinweis auf die Notfallangebote Ihres Landes (in Deutschland zum Beispiel der Notruf 112 oder die TelefonSeelsorge), Angebot des nächsten freien Termins. Der Assistent schreibt es nach Ihren Anweisungen; er improvisiert es nie.]
- **Fragt per Nachricht nach Diagnose oder Bescheinigung:** «Das ist etwas, woran wir in der Sitzung arbeiten, wo ich es verantwortungsvoll beurteilen kann. Ich habe Termine [Möglichkeiten].»

## Was nie gemacht wird

- **Nie erkennbare Sitzungsinhalte** im Assistenten, in diesem Ordner oder in Nachrichten. Notizen werden vorher anonymisiert; was herauskommt, gehört in Ihre Patientendokumentation.
- **Nie Diagnose, Einschätzung oder klinische Empfehlung** durch den Assistenten oder bei WhatsApp.
- **Nie Krisenbegleitung durch den WhatsApp-Bot:** Jedes Anzeichen von Gefahr geht an einen Menschen und an das Notfallvorgehen Ihres Landes. In `whatsapp/ablaeufe/` stehen die Risikowörter auf der roten Liste, die die Nachricht sofort weitergibt.
- Berichte für Dritte brauchen eine Einwilligung und wahren die Schweigepflicht: Der Assistent baut den Aufbau; der Inhalt ist Ihrer.
- Werbung: nur, was Ihre Kammer erlaubt. Keine Patientenstimmen, keine Versprechen («Sie werden geheilt»), keine Methoden als Wundermittel.

## Die 3 häufigsten Fehler

1. Notizen mit dem Namen des Patienten einfügen, «weil es schneller geht».
2. Den WhatsApp-Bot jemandem in einer Krise antworten lassen.
3. Einen Bericht ohne schriftliche Einwilligung an Dritte schicken.

## Diese Woche

Richten Sie Erinnerungen, Bestätigungen und Ausfallregel in `whatsapp/meine-antworten.md` ein. Messen Sie, wie viele Sitzungen diese Woche ausfallen, verglichen mit letzter Woche.
