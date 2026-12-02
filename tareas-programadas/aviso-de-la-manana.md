# Aufgabe · Der Morgenhinweis

- **Wann:** Montag bis Freitag um 7:30 Uhr (oder eine halbe Stunde, bevor Sie anfangen).
- **Wo sie am besten läuft:** die Claude-App auf Ihrem Computer, als geplante Aufgabe auf diesem Ordner (sie braucht den Ordner, deshalb ist es keine Cloud-Aufgabe). Wenn sie bei ausgeschaltetem Computer laufen soll, siehe Möglichkeit 3.
- **Was sie nie tut:** senden, löschen oder bezahlen. Sie legt den Bericht in `trabajos/` ab und, wenn Sie es eingerichtet haben, einen kurzen Hinweis per Telegram.

## Möglichkeit 1 · Von Hand testen (das zuerst)

Bei Ihrem Assistenten, im Ordner:

```
Wie stehen wir?
```

Er nutzt den Skill `manana`. Wenn das Ergebnis drei Tage hintereinander nützlich ist, planen Sie es.

## Möglichkeit 2 · Von selbst auf Ihrem Computer laufen lassen (empfohlen)

In der Claude-App: Reiter **Code**, diesen Ordner öffnen, und im Menü **Scheduled** auf **New task** > **Set up manually** tippen. In den erweiterten Optionen wählen Sie, dass sie **nur auf diesem Computer** läuft (so sieht sie Ihren Ordner). Fügen Sie diese Anweisung ein:

```
Montag bis Freitag um 7:30 Uhr mach Folgendes: Nutze den Skill manana. Führe python herramientas/aviso_manana.py aus (auf dem Mac python3), ergänze die unbeantworteten E-Mails und den Kalender von heute, wenn ich Konnektoren habe, speichere den Bericht in trabajos/ und leg die 3 dringendsten Entwürfe in trabajos/borradores/ ab. Sende nichts, lösche nichts und ändere den Kalender nicht. Wenn der Hinweis-Bot eingerichtet ist, führe am Ende python herramientas/aviso_manana.py --telegram aus.
```

Der Computer muss zu dieser Zeit an (oder wach) sein. Tippen Sie beim ersten Mal auf **Run now** und lesen Sie das Ergebnis.

## Möglichkeit 3 · Bei ausgeschaltetem Computer (wenn Ihr Abo es erlaubt)

Die geplanten Cloud-Aufgaben von Claude Code (`/schedule` im Terminal oder claude.ai/code/routines) laufen ohne Ihren Computer, arbeiten aber auf einer Kopie Ihres Repositorys auf GitHub und sehen `clientes-privado/` nicht (es wird nicht hochgeladen). Sie taugen für den Teil mit E-Mail und Kalender über Konnektoren, nicht für Ihre Zahlungen und Ihr Nachfassen. Wenn Sie beides bei ausgeschaltetem Computer möchten, ist die Alternative, einen kleinen Computer anzulassen oder Möglichkeit 2 auf einem zu nutzen, der immer an ist.

## Möglichkeit 4 · Nur der Hinweis, ohne Claude

Wenn Sie nur die Zahlen zu Zahlungen, Nachfassen und Aufgaben möchten, brauchen Sie keine KI: Die Aufgabenplanung Ihres Betriebssystems kann jeden Morgen `python herramientas/aviso_manana.py --telegram` ausführen. Bitten Sie Ihren Assistenten, Sie beim Anlegen dieser Aufgabe auf Ihrem Computer zu führen (Windows: Aufgabenplanung; Mac: ein «launchd»-Auftrag oder eine Erinnerung mit Kurzbefehle). Es liest nur und kostet nichts.

## Bevor Sie sie allein lassen

1. Lassen Sie sie einmal von Hand laufen und prüfen Sie das Ergebnis.
2. Wenn etwas fehlt, ergänzen Sie es in `clientes-privado/` (Zahlungen, Nachfassen, Aufgaben): Der Hinweis zeigt nur, was dort steht.
3. In der ersten Woche jedes Ergebnis lesen.
