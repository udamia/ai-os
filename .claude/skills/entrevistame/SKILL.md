---
name: entrevistame
description: Egy vezetett beszélgetés, amivel kihozod a fejedből azt, ami még nincs leírva (egy ötletet, egy tervet, azt, ahogyan valamit csak te tudsz csinálni, egy nehéz döntést), és rendezetten egy fájlba kerül. Akkor használd, ha ilyesmit mondanak: „kérdezz ki”, „tegyél fel kérdéseket erről: X”, „segíts végiggondolni X-et”, „le akarom írni ezt az ötletet”, „egészítsük ki, ami még hiányzik a vállalkozásomról”. Ami megerősítést kapott, az a contexto/ vagy a decisiones/ mappába kerül; a többi a beszélgetés fájljában marad.
---

# Kérdezz ki: beszélgetés jegyzeteléssel

Arra való, ami a fejedben van, de még nincs fájlban. Az asszisztens egyszerre kérdez és jegyzetel: röviden kérdez, időnként visszamondja, amit megértett, a végén pedig ott egy rendezett lap. Rajta van, ami már világos, amiről még dönteni kell, és aminek utána kell járni.

## Háromféle beszélgetés

| Típus | Mire jó | Mi lesz a vége |
|---|---|---|
| **Egy ötlet leírása** | Új szolgáltatás, egy akció, változás abban, ahogy dolgozol | Egy lap a letisztázott ötlettel és a következő lépésekkel |
| **Terv összeállítása** | Valami, aminek dátumai és részei vannak (az üzlet költözése, egy szezon, egy bevezetés) | Hetekre bontott terv: ki mit csinál |
| **A háttér kiegészítése** | Amit az asszisztens még nem tud a vállalkozásodról vagy rólad | Frissített oldalak a `contexto/` mappában |

Ha nem egyértelmű, melyikről van szó, az első kérdés épp ez legyen.

## Az első kérdés előtt

1. Olvasd el az `AGENTS.md` fájlt, és a `contexto/` mappából azt, ami a témához tartozik. Amit már leírtak, azt ne kérdezd meg újra. Ha kell, egy sorban erősítsd meg („Úgy tudom, 9-től 18-ig vagy nyitva. Ez még így van?”).
2. Nyisd meg a beszélgetés lapját itt: `trabajos/charlas/ÉÉÉÉ-HH-NN-<téma>.md`. Ha ugyanerről a témáról már van lap, kérdezd meg, hogy azt folytassátok-e. Felülre kerül a téma, a beszélgetés típusa, a dátum és a lenti üres részek.
3. Egy sor a tulajdonosnak: hol lesz a lap, és hogyan zajlik majd a beszélgetés („Rövid kérdések jönnek, háromtól háromig összefoglalom, amit megértettem, és bármikor abbahagyhatod.”).

## Hogyan beszélgess

- **Egy kérdés, röviden.** Ha a válaszhoz példa kell, hozz egyet a szakmájából, és mondd is, hogy ez csak példa.
- **A nagytól a kicsi felé:** először mire és kinek, aztán hogyan, a végén mennyiért és mikor.
- **Minden harmadik válasz után visszajelzés:** az asszisztens két-három sorban visszamondja, amit megértett („Akkor tehát: X, Y, Z pedig még nyitott.”), és beírja a lapra. Ha a visszajelzés téves, a tulajdonos ott helyben kijavítja, és a lap is javul. Így nem gyűlnek a félreértések.
- **Témaváltás előtt és megállás előtt mindig írd meg a lapot.** Ha az írás nem sikerül, mondd ki, és javítsd meg, mielőtt továbbmentek.
- **Amit nem tudsz, azt ne találd ki:** kerüljön a „Utánajárni” részhez, azzal együtt, hogy ki tudhatja (a könyvelő, egy beszállító, egy táblázat).
- **Amit az asszisztens javasol, azt jelöld javaslatként.** Amit a tulajdonos mond, azt az ő szavaival írd le, ha a pontos forma számít (egy ár, egy mondat, amit használ, egy név).
- **A döntéseket válaszd külön az ötletektől:** az „így fogjuk csinálni” döntés, a „lehetne így is” ötlet.
- Ha a téma kimerült, vagy a tulajdonos azt mondja: „álljunk meg”, akkor megálltok. Egy utolsó kérdés jöhet, de csak ha még nem került szóba: „Mi az, ami aggaszt ezzel kapcsolatban, és nem kérdeztem rá?”

## A lap

```
# <Téma> · beszélgetés: <dátum> · típus: <egy ötlet leírása / terv összeállítása / a háttér kiegészítése>
Állapot: folyamatban | szünetel | befejezve

## Ami világos lett
- <tény vagy döntés, a tulajdonos szavaival, ha ez számít>

## Amiről még dönteni kell
- <A lehetőség / B lehetőség, milyen adat kell a döntéshez>

## Utánajárni
- <mit> → <ki vagy hol>

## Az asszisztens javaslatai (nincs megerősítve)
- <ötlet>

## A beszélgetés sorrendben
- <időpont> · <a kérdés témája> · <amit mondott, egy sorban>
```

Ha egy későbbi válasz megváltoztat egy korábbit, a korábbit ne töröld. Írd mellé: „(változott: lásd <időpont>)”.

## Lezáráskor vagy szüneteltetéskor

1. Olvasd át újra a lapot, és keress ellentmondásokat (két dolog, ami nem lehet egyszerre igaz). Ezek a „Amiről még dönteni kell” részbe kerülnek. Az asszisztens nem dönt a tulajdonos helyett.
2. **Háttér-kiegészítő beszélgetésnél:** az „Ami világos lett” tartalmát vidd át a `contexto/` mappa megfelelő oldalára, dátummal. Ne írd felül azt, amiről nem volt szó. A döntések a `decisiones/registro.md` fájlba kerülnek. A többi a lapon marad.
3. **Ötletnél vagy tervnél:** a lap maga az eredmény. Ha kiderült egy ismétlődő feladat, amit át lehet adni, javasold a `mejorar-una-tarea` Skillt. Ha új termék vagy szolgáltatás született, akkor a `lanzar-producto` Skillt. Egyiket se indítsd el magadtól.
4. Zárás 5 sorban: hol van a lap, mi került a `contexto/` vagy a `decisiones/` mappába, mi maradt eldöntetlen, minek kell utánajárni, és honnan lehet folytatni.

## Amit nem csinál

- Nem küld el semmit, és nem módosítja az `AGENTS.md` szabályait engedély nélkül. Nem kér és nem ment el kulcsokat vagy ügyféladatokat.
- A saját javaslatát nem teszi meg a vállalkozásról szóló ténynek: csak az kerül a `contexto/` mappába, amit a tulajdonos megerősített.
