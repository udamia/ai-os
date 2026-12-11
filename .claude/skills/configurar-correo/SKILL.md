---
name: configurar-correo
description: Összekapcsolja a felhasználó e-mailjét és naptárát, hogy az asszisztens megmondja, mire kell válaszolni, és kivel találkozik ma. Csak akkor indul, ha valaki beírja a /configurar-correo parancsot (Codexben: $configurar-correo). Ha valaki csak szóba hoz egy e-mailt beszélgetés közben, attól nem indul el.
disable-model-invocation: true
---

# Az e-mailed és a naptárad

1. Mondd el a felhasználónak, mit nyer vele: minden reggel tudni fogja, mely e-mailek várnak válaszra, és mi van a naptárában. Az asszisztens elolvassa a leveleket és piszkozatot készít, de elküldeni mindig a felhasználó küldi el.
2. A Claude alkalmazásban: **Beállítások > Összekapcsolások (Connectors) > Gmail > Csatlakozás**. Megnyílik egy Google-ablak: itt kiválasztja a fiókját, és elfogadja. A jelszavát csak ide írja be, sehová máshová.
3. Kérd meg, hogy zárja be, majd nyissa meg újra ezt a mappát. Próbáld ki: „Mely mai e-mailek várnak válaszra?” Mutass hármat, mindegyiket egy sorban.
4. Ugyanezt csináld meg a **Google Calendar**-ral is. Próbáld ki: „Mi a programom holnap?”
5. Ha Outlookot vagy más levelezőt használ, keresse meg ugyanabban az összekapcsolás-listában. Bővebben: `referencias/conectores.md`.
6. Futtasd le a `manana` Skillt: mostantól a reggeli összefoglaló az e-maileket és a naptárat is tartalmazza.

A végén írd be a `- [x] /configurar-correo` sort a `contexto/mis-opciones.md` fájlba (ha még nincs ilyen fájl, hozd létre).
