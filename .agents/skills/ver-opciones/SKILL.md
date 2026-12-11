---
name: ver-opciones
description: Megmutatja, mi mindent lehet még hozzáadni ehhez a Második Agyhoz, egyszerű kártyákon, a parancsukkal együtt, és ✅ jellel megjelöli, amit a felhasználó már használ. Akkor használd, ha ezt írják: „/ver-opciones”, „ver opciones”, „a menü” vagy „mi mást tudok még ezzel csinálni?”. Akkor is, ha perjel nélkül kérnek egy beállítást („állítsd be a WhatsAppot”, „configurar-instagram”): mondd meg a pontos parancsot.
---

# Lehetőségek megtekintése

1. Futtasd ezt: `python herramientas/opciones.py` (Macen `python3`).
2. Mutasd meg a kártyákat teljes egészükben, ebben a sorrendben, az emojikkal együtt, és a ✅ jellel ott, ahol megjelenik. A parancsokat perjellel az elején írd.
3. Egyetlen sorral zárd: „Megtalálod őket a mappádban lévő `opciones.html` fájlban is: dupla kattintással nyílik.”

A kártyák szem előtt maradnak, és a felhasználó dönti el, mikor használ egyet. Ne kérdezd meg, melyiket szeretné, és ne ajánld fel, hogy elkezditek. Ha egyiken sincs ✅, csak mutasd meg őket, és kész, megjegyzés nélkül.

Ha nincs Python, olvasd el a `FICHAS` listát a `herramientas/opciones.py` fájlból, és úgy mutasd meg.

Ha egy beállítás úgy fejeződik be, hogy nem hagy olyan nyomot, amit a program látna (e-mail, ügynökök, asszisztensek, telefon, biztonsági mentés, termék, Meta, szakértő), akkor az a Skill, amelyik elvégezte, hozzáír egy sort a `contexto/mis-opciones.md` fájlhoz: `- [x] /configurar-correo`.

Codexben a parancsokat `$` jellel kell írni: `$configurar-whatsapp`.

Ha valaki perjel nélkül kér egy beállítást, ne indítsd el magadtól: egy mondatban mondd meg, mit írjon be, például: „Írd be ezt: `/configurar-whatsapp`, és lépésről lépésre végigmegyünk rajta.” Ezek a parancsok mind léteznek, csak te nem látod őket a Skilljeid között.
