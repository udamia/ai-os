---
name: configurar-asistentes
description: Kiválaszt és használatra kész állapotba hoz egy asszisztenst az asistentes/ mappából (e-mailek, értékesítés, ügyintézés, heti menü, utazás, otthoni pénzügyek, gyanús üzenetek ellenőrzése). Csak akkor használd, ha a felhasználó beírja a /configurar-asistentes parancsot (Codexben: $configurar-asistentes).
disable-model-invocation: true
---

# Az asszisztenseid

1. Olvasd el az `asistentes/LEEME.md` fájlt, és mutasd meg a listát három csoportban, mindegyiket egy sorban: **A munkádhoz**, **Az otthonodhoz**, **A biztonságodért** (gyanús üzenetek, ügyintézés).
2. Amelyiket a felhasználó kiválasztja, nyisd meg a fájlját, töltsd ki a [szögletes zárójeleket] az adatlapja és a `contexto/voz.md` alapján, majd mentsd el a saját változatát a `trabajos/asistentes/` mappába.
3. Próbáld ki rögtön egy valódi esettel a felhasználó életéből.
4. Mondd el neki, hogyan használhatja: itt, ha név szerint kéri; vagy a telefonján, ha bemásolja az utasításokat egy Claude-, ChatGPT- vagy Gemini-projektbe.

Írd hozzá a `- [x] /configurar-asistentes` sort a `contexto/mis-opciones.md` fájlhoz.
