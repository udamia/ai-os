---
name: configurar-producto
description: Egy ötletből eladható digitális terméket készít (könyvet, útmutatót vagy tanfolyamot), tartalommal, borítóval, oldallal és indulással, egyszerre egy részt. Csak akkor használd, ha beírják a /configurar-producto parancsot (Codexben: $configurar-producto).
disable-model-invocation: true
---

# A digitális terméked

Olvasd el a `trabajos/producto/avance.md` fájlt, ha létezik, és folytasd onnan, ahol abbamaradt. Ha nincs ilyen, hozd létre az alábbi részekkel, és mindegyiket pipáld ki, amikor kész.

1. **Az ötlet:** egyszerre egy kérdéssel derítsd ki, mit kérdeznek tőle mindig, kinek segít, és mit ér el az illető. Skill: `brief-angulo-oferta`.
2. **A tartalom:** Skill: `investigacion-y-contenido`, utána `ebook-de-cero`. Egyszerre egy fejezet, a felhasználó saját hangján és a saját eseteivel.
3. **A borító:** Skill: `tapas-y-mockups`.
4. **Az oldal:** Skill: `landing-de-venta`, azzal a fizetési móddal, amit már most is használ.
5. **Az indulás:** Skill: `lanzar-producto`, a szövegekhez pedig `guiones-y-copys`.

Minden rész végén mutasd meg neki, mi készült el, és mentsd az előrehaladást. Bármikor abbahagyhatja, és a `/configurar-producto` paranccsal visszatérhet.

Ha az első rész elkészült, írd be a `- [x] /configurar-producto` sort a `contexto/mis-opciones.md` fájlba.
