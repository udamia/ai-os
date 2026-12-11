---
name: configurar-experto
description: Megnyitja ugyanezt a mappát a VS Code-ban a Claude Code-dal, hogy egyszerre több munkát vihess külön lapokon. Csak akkor használd, ha beírják a /configurar-experto parancsot (Codexben: $configurar-experto).
disable-model-invocation: true
---

# Szakértő mód

Ugyanaz a mappa, csak egy olyan képernyőn, ahol bal oldalt látod a fájlokat, és egyszerre több beszélgetést is vihetsz. Minden, amit a felhasználó eddig elkészített, ugyanúgy megmarad.

1. Telepítse a **Visual Studio Code**-ot, ingyen, innen: https://code.visualstudio.com
2. **File > Open Folder** > `mi-cerebro`. Erősítse meg, hogy megbízik a mappában.
3. Bővítmények (a kis négyzetek ikonja) > keresse meg a **Claude Code**-ot, az Anthropic-ét > **Install**. Jelentkezzen be a Claude-fiókjával.
4. Nyissa meg a csevegést: `Ctrl+Shift+P` (Macen `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Írja be: „Hogy állunk?”, és a saját asszisztense válaszol.
5. **Több feladat egyszerre:** ugyanezzel a paranccsal nyisson egy újabb lapot. Próbálja ki: az egyikben egy árajánlat, a másikban a heti bejegyzések. Az a legjobb szokás, ha minden munka külön lapon, külön fájlban készül.
6. **Mi változott:** minden módosításnál látszik az előtte és az utána, és el lehet fogadni vagy el lehet vetni.
7. **Feladatok adott napon és órában:** a Claude alkalmazásban, a **Code > Scheduled** alatt, erre a mappára (`tareas-programadas/LEEME.md`).
8. **Saját dolgot megtanítani neki:** a `memoria-y-skills` Skill segítségével a felhasználó egy saját feladatát perjeles paranccsá alakíthatod.

Hivatalos útmutató: https://code.claude.com/docs/en/vs-code

Írd hozzá a `- [x] /configurar-experto` sort a `contexto/mis-opciones.md` fájlhoz.
