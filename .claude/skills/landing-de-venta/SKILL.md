---
name: landing-de-venta
description: Baut, korrigiert oder übersetzt die Verkaufsseite des Geschäfts an einem Nachmittag, aus dem Datenblatt und der Vorlage in landing/. Nutzen Sie ihn, wenn jemand sagt «bau meine Verkaufsseite», «bau meine Landingpage», «ich möchte eine Seite, um X zu verkaufen», «ändere [etwas] auf der Landingpage», «übersetze die Landingpage ins [Sprache]», «mach die Seite neu». Er schreibt trabajos/landing/index.html, prüft sie mit herramientas/revisar_landing.py und dem revisor-de-landing und erklärt, wie man sie veröffentlicht (landing/publicar.md). Er veröffentlicht nicht selbst.
---

# Die Verkaufsseite

Lesen Sie `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` und `contexto/negocio.md`. Wenn das Datenblatt bei Preisen oder Öffnungszeiten [Klammern] hat, fragen Sie diese Angaben ab, bevor Sie schreiben.

## Die 3 nicht verhandelbaren Regeln

1. **Nichts Erfundenes:** keine Kundenstimmen, keine Zahlen («500+ Kunden»), keine Logos, keine Dringlichkeit. Wenn es keine echte Angabe gibt, wird der Abschnitt angepasst oder ausgeblendet (`clase_testimonios` = `oculto`).
2. **Preise nur aus dem Datenblatt.** «Ungefähre» Preise stehen als «ab» oder «kostenloses Angebot».
3. **Ein einziger Handlungsaufruf,** wiederholt: der WhatsApp-Knopf (`https://wa.me/<nummer>?text=<vorausgefüllte Nachricht>`), oben, in der Mitte, beim Angebot, am Schluss und schwebend. Der Knopftext nennt, was beim Tippen passiert: «Angebot per WhatsApp anfragen», nicht «Senden».

## Schritt 1 · Die 5 Fragen (eine nach der anderen)

1. An wen wenden Sie sich? (eine konkrete Person: «Inhaber kleiner Läden, die mit dem Papierkram in Rückstand geraten»)
2. Welches Problem lösen Sie, in den Worten, die diese Person benutzt, wenn sie Sie anruft?
3. Welche Hauptleistung möchten Sie mit dieser Seite verkaufen? (eine; die anderen kommen in die häufigen Fragen)
4. Welche Beweise haben Sie? (Jahre, echte Zahl an Kunden oder Aufträgen, Kundenstimmen mit Erlaubnis, Fotos von Arbeiten)
5. Welche Garantie oder Zusage geben Sie? (aus dem Datenblatt: Erstattung, kostenlose Nachbesserung, «wenn Sie nicht zufrieden sind …»)

Der Rest kommt aus dem Datenblatt: Name, Stadt, Öffnungszeiten, Preise, Zahlungsarten, häufige Fragen, WhatsApp, E-Mail, Ton.

## Schritt 2 · Die Seite schreiben

Kopieren Sie `landing/plantilla.html` nach `trabajos/landing/index.html` und ersetzen Sie **alle** `{{campos}}`. Setzen Sie `{{idioma}}` auf `de`. Leitfaden pro Block:

| Block | Was hineinkommt | Regel |
|---|---|---|
| B1 Versprechen | `titulo_promesa`: konkretes Ergebnis + für wen + wie oder wie schnell («Ihre Buchhaltung aktuell, ohne dass Sie daran denken müssen»). `subtitulo`: ein erklärender Satz. `etiqueta_arriba`: Beruf und Gegend | Keine leeren Adjektive («der Beste»). Es muss in 3 Sekunden Sinn ergeben |
| B2 Problem | 2 kurze Absätze mit den Worten aus Frage 2. Allgemein erzählt, nie eine Behauptung über den Leser | Keine Angst machen: beschreiben, nicht drohen |
| B3 Lösung | 3 Schritte: was der Kunde tut, was Sie tun, was er bekommt | Einfache Verben |
| B4 Beweis | 3 **echte** Zahlen (Jahre, Aufträge, Gegend) und bis zu 3 Kundenstimmen mit Vornamen und Branche, **mit Erlaubnis**. Wenn es keine gibt, `clase_testimonios` = `oculto` und `nota_prueba` = «Unsere ersten Kundenstimmen folgen bald» | Nie erfunden |
| B5 Angebot | Die Hauptleistung mit 4 Dingen, die enthalten sind; `precio_texto` aus dem Datenblatt («Ab X €», «Kostenloses Angebot»); `condiciones_precio` (Anzahlung, Gültigkeit, MwSt.-Hinweis) | Was nicht enthalten ist, kommt in die häufigen Fragen |
| B6 Garantie | Die aus Frage 5, in 2 Zeilen | Nur, wenn sie wirklich eingehalten wird |
| B7 Über mich | Wer Sie sind, Jahre, warum Sie das machen, in der ersten Person, 4 Zeilen | Kein erfundenes Diplom |
| B8 Fragen | Die 5 aus dem Datenblatt | Genau so, wie Sie sie beantworten |
| B9 Abschluss | Wiederholt das Versprechen mit anderen Worten + Knopf + Öffnungszeiten und Gegend | |
| Farben | `color_marca` und `color_marca_oscuro`: Wenn es keine Marke gibt, ein schlichtes Blau oder Grün (`#1f5fbf` / `#174a94`) | Nie ein grelles Rot für eine professionelle Leistung |
| `link_whatsapp` | `https://wa.me/XXXXXXXXXXXX?text=Hallo%2C%20ich%20habe%20Ihre%20Seite%20gesehen%20und%20m%C3%B6chte%20nach%20[Leistung]%20fragen` (die Nummer aus dem Datenblatt, nur Ziffern mit Ländervorwahl; der Text kodiert) | Der vorausgefüllte Text zeigt Ihnen, dass die Person über die Seite kam |
| `pie_legal` | Name, Stadt und die Links zu Impressum und Datenschutzerklärung (in Deutschland, Österreich und der Schweiz für eine geschäftliche Seite in der Regel Pflicht) | Ohne Cookies braucht es kein Cookie-Banner |

Anrede: die aus dem Datenblatt, **nur eine auf der ganzen Seite** (Sie oder du, durchgehend).

## Schritt 3 · Ansehen und korrigieren

1. Führen Sie `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md` aus. Korrigieren, bis es BESTANDEN sagt.
2. Zeigen Sie dem Inhaber den Text jedes Blocks, nummeriert B1 bis B9 (nicht das HTML). Wenn Sie die Seite in Handybreite (390 px) aufnehmen können, besser: ein Bild pro Block.
3. Rückmeldungen kommen mit Nummer («B2 kürzer»). Umsetzen, den Prüfer erneut laufen lassen und nur zeigen, was sich geändert hat.

## Schritt 4 · Der Prüfer, der sie nicht geschrieben hat

Vor dem Veröffentlichen den Subagenten `revisor-de-landing` mit dem HTML, dem Datenblatt und der Kriterienliste aus `evaluar-landing` starten. Veröffentlicht wird nur mit **BESTANDEN**. Wenn er DURCHGEFALLEN sagt, korrigieren und die ganze Prüfung erneut laufen lassen.

## Schritt 5 · Veröffentlichen

Erklären Sie in 4 Zeilen `landing/publicar.md` Möglichkeit 1 (Netlify Drop) oder Möglichkeit 2, wenn schon GitHub genutzt wird. **Veröffentlichen ist Sache des Inhabers** (er zieht den Ordner hinein), außer er bittet Sie, mit seinem ausdrücklichen OK den Commit in seinem Repository für GitHub Pages zu machen.

## Änderungen und Übersetzungen

- «Ändere X» → nur das bearbeiten, den Prüfer laufen lassen und sagen, dass der Ordner erneut hineingezogen werden muss. Die vorherige Fassung in `archivo/landing-JJJJ-MM-TT.html` speichern.
- «Übersetze sie ins [Sprache]» → nach `trabajos/landing/<idioma>/index.html` kopieren, **alles** übersetzen (auch `<title>`, den vorausgefüllten WhatsApp-Text und die Fragen), Währung und Ausdrücke anpassen und das Ergebnis durch den `traductor-nativo` laufen lassen. Kein Wort der Ausgangssprache bleibt sichtbar.
- «Warum schreibt mir niemand?» → Bevor die Seite neu gemacht wird, prüfen, ob der Engpass woanders liegt: Kommen Leute an (Besuche)? Ist das Angebot klar? Passt der Preis zum Markt? Die Seite ohne Daten zu ändern ist verlorene Zeit. Nur eine Sache auf einmal zum Testen vorschlagen.

## Was er nicht tut

- Er erfindet keine Beweise von anderen oder Dringlichkeit. Er nutzt keine Preise außerhalb des Datenblatts. Er veröffentlicht nicht selbst. Er fügt keine Pixel oder Auswertungen hinzu, außer jemand bittet darum.
