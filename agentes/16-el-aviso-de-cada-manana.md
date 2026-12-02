# Agent 16 · Der Hinweis jeden Morgen

Für jede Fachperson und jedes Geschäft · **Typ:** Wecker · **App und Mindestabo:** Claude Code (die Claude-App, Reiter Code) auf Ihrem Ordner; Gmail und Kalender freiwillig

## Das Profil

| | |
|---|---|
| Was er ansieht | Ihre Zahlungen und Fristen, Ihr Nachfassen bei Kunden und Ihre Aufgaben (in `clientes-privado/`); wenn es Konnektoren gibt, unbeantwortete E-Mails und den Kalender von heute. |
| Was er nicht tut | Sendet nichts, löscht nichts und ändert den Kalender nicht. |
| Wo er das Ergebnis ablegt | `trabajos/manana-<fecha>.md`, die Entwürfe in `trabajos/borradores/` und ein kurzer Hinweis per Telegram, wenn Sie das eingerichtet haben. |
| Wann er um Ihr OK fragt | Bevor ein Entwurf gesendet wird. |

## Die Anweisung (sie ist fertig: Es ist der Skill `manana`)

```
Montag bis Freitag um 7:30 Uhr mach Folgendes: Nutze den Skill manana. Führe python herramientas/aviso_manana.py aus (auf dem Mac python3), ergänze die unbeantworteten E-Mails und den Kalender von heute, wenn ich Konnektoren habe, speichere den Bericht in trabajos/ und leg die 3 dringendsten Entwürfe in trabajos/borradores/ ab. Sende nichts, lösche nichts und ändere den Kalender nicht. Wenn der Hinweis-Bot eingerichtet ist, führe am Ende python herramientas/aviso_manana.py --telegram aus.
```

## Wo Sie ihn planen

In der Claude-App, Reiter **Code**, mit Ihrem Ordner offen: **Scheduled > New task > Set up manually**, und in den erweiterten Optionen **nur auf diesem Computer** (er braucht Ihren Ordner). Die Anleitung Schritt für Schritt und die Alternativen (ohne Claude, in der Cloud) stehen in `tareas-programadas/aviso-de-la-manana.md`.

**Zuerst ein Test von Hand:** Tippen Sie «Wie stehen wir?». Wenn das Ergebnis drei Tage lang nützlich ist, planen Sie ihn erst dann.

Sie bekommen: um 7:30 Uhr das, was Sie heute zuerst tun müssen, in 10 Zeilen, mit den Entwürfen fertig.
