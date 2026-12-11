---
name: aprender
description: A munkamenet tanulságai. Végignézi a beszélgetést, és keresi a hibákat, azokat a dolgokat, amelyek csak több próbálkozás után sikerültek, és a tulajdonos javításait. Ezekből tanulságot ír a jelzésével („épp X-et készülsz csinálni → állj meg”), megszámozza őket, és elmenti a memoria/lecciones.md fájlba: új tanulságként, egy meglévő megerősítéseként vagy egy régi helyett. Akkor használd, ha azt mondják: „tanuljunk”, „mit tanultunk?”, „szedd össze a tanulságokat”, „ez ne forduljon elő többet”, „jegyezd fel a hibát”, illetve ha valami félresikerült, és mindig az „ordenar” előtt. Ez a lecciones-del-dia teljes változata.
---

# Tanulás: minden hibát csak egyszer fizessünk meg

Minden hibából tanulság lesz, a hozzá tartozó figyelmeztetéssel: „mielőtt ezt csinálod, előbb ezt olvasd el”. Ez egyike annak a három dolognak, amitől a második agy élő marad (rendrakás, tanulás, metszés: `memoria-y-skills`).

## AP1 · Jelöltek keresése

Nézd végig a beszélgetést, és jegyezd fel:

- Az asszisztens hibáit: egy rossz adatot, egy szabályt, amit nem alkalmazott, vagy egy parancsot, ami elkerülhető okból nem futott le.
- A tulajdonos javításait („nem, ne így”, „mondtam már, hogy…”).
- Azt, ami csak több próbálkozás után sikerült.
- A tulajdonos hibáit, amelyeket az asszisztens megelőzhetett volna, ha szól vagy megállítja.

**Csak az számít tanulságnak, amitől egy későbbi asszisztens másképp csinálna valamit.** Ha egy leírt szabály már kimondja, csak nem olvasta el senki, az nem új tanulság. Az egy meglévő tanulság ismétlődése (AP3).

## AP2 · Megfogalmazás és megmutatás

Minden jelöltnek legyen száma és néhány rövid sora:

```
L<n> · <téma pár szóban>
Mi történt: <tény, dátummal>
Miért: <az ok, nem a tünet>
Hogyan kerülhető el: <a szabály>
Jelzés: <épp X-et készülsz csinálni → állj meg, és Y>
Hová kerül: <új tanulság | megerősíti: L<m> | lecseréli: L<m> | szabály az AGENTS.md-be | egy Skill>
```

**Mit mentesz el magadtól, és mit kérdezel meg:**
- Azokat, amelyektől gördülékenyebb lesz a rendszer (kevesebb lépés a tulajdonosnak, kevesebb visszakérdezés, kevesebb akadály), **kérdezés nélkül elmented**, és a végén megmutatod: „ha valamelyik nem kell, szólj, és kiveszem”.
- Azokat, amelyek plusz lépést jelentenek a tulajdonosnak, vagy az `AGENTS.md` egy szigorú szabályát érintik, **előbb megmutatod**, és csak akkor írod be, ha jóváhagyja: „Melyiket mentsem el? Az is rendben van, ha egyiket sem.” Amit nem hagy jóvá, azt nem írod be.

## AP3 · Keresés írás előtt

Keress rá (grep) a témára a `memoria/lecciones.md` fájlban.

- **Nincs hasonló → HOZZÁADÁS:** beírod a tanulságot az alábbi formában.
- **Van egy, ami ugyanezt mondja → MEGERŐSÍTÉS:** hozzáírod az esetet a dátumával, és növeled a számlálót.
- **Van egy, ami az ellenkezőjét mondja → CSERE:** a régit így jelölöd meg: „LECSERÉLVE: L<n>, <dátum>”. Semmit nem törlünk.
- Ha egy folyamat szabályáról van szó, akkor az adott folyamat Skilljébe is beírod, abba a lépésbe, ahol használni kell.

Forma a `memoria/lecciones.md` fájlban:

```
### L<n> · <téma> · <dátum> · veces: 1
Jelzés: Ha épp <X>-et készülsz csinálni, állj meg, és <Y>.
Miért: <mi történt és mikor>.
Hogyan: <a konkrét teendő>.
```

## AP4 · A lépcső

| Hányszor kellett elmondani | Mit teszel |
|---|---|
| 1 | Tanulság a `memoria/lecciones.md` fájlban |
| 2 | `veces: 2`, és **javasolsz egy sort az `AGENTS.md`-be** (a tulajdonos jóváhagyásával szerkeszted) |
| 3 | `veces: 3`, és **javasolsz egy védőkorlátot**: egy ellenőrzést egy scriptben, egy kötelező lépést a Skillben vagy egy automatikus emlékeztetőt. Ha egy szabályt háromszor kell elmondani, azon nem segít, ha szebben fogalmazod meg |

## AP5 · Felső határ

A `memoria/lecciones.md` fájlban legfeljebb kb. 60 élő tanulság legyen. Ha közelít ehhez, akkor új hozzáadása előtt rendet raksz. Amit már egy script betartat, az átkerül a „Már automatikus” részbe. A két azonos okú tanulságot összevonod. Ami 90 napig nem ismétlődött, az az „Archívum” részbe kerül. Ezt a metszés végzi (`memoria-y-skills`), a tulajdonos jóváhagyásával.

## AP6 · Lezárás

```
🧠 Tanulságok <dátum>
Elmentve: L<n> új · L<m> megerősíti: L<k> (2. alkalom)
Nincs elmentve: L<j>
Döntésre vár: <javasolt sor az AGENTS.md-be vagy védőkorlát, ha volt>
```

A biztonsági mentést (commit) nem ez a Skill végzi, hanem az `ordenar`. Ha együtt futnak, előbb az `aprender`, utána az `ordenar`.

## Szabályok

- Senkit nem hibáztatunk. A tanulság arra való, hogy a rendszer ne ismételje meg a hibát.
- Tanulságba nem kerül ügyféladat és kulcs.
- Mindig pontos dátumot írj (2026. 03. 15.), soha ne azt, hogy „tegnap”.
- Egy tanulság egy jelzés, nem egy bekezdés. Ha nem fér el néhány rövid sorban, akkor védőkorlát kell, nem több szöveg.
