---
name: transcribir-video
description: Szöveggé alakít egy videót vagy hangfelvételt (rögzített megbeszélést, hangüzenetet, mintavideót, vásárlói beszámolót), hogy össze lehessen foglalni, ki lehessen írni belőle a szöveget, vagy le lehessen fordítani. Akkor használd, ha valaki hang- vagy videofájlt ad, és azt kéri: „írd le ezt”, „mit mond?”, „írd ki a szövegét”, „foglald össze a megbeszélést”, „fordítsd le ezt a videót”. A Whispert használja a gépeden, ha telepítve van; ha nincs, végigvezet a telepítésen, vagy megmutatja, hogyan használd az alkalmazás saját leiratát.
---

# Videó vagy hangfelvétel leírása

Az asszisztens magától nem hallja a hangot: egy beszédfelismerő program alakítja szöveggé, és utána a szöveggel dolgozik.

## 1. lépés · A fájl

- Egy fájl a gépeden (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): add meg, hol van.
- Egy WhatsApp-hangüzenet: mentsd el a telefonra vagy a gépre (megosztás → mentés).
- Egy videó az internetről: ha a tiéd vagy nyilvános, a `yt-dlp` programmal lehet letölteni (kérd meg az asszisztenst, hogy telepítse: `pip install yt-dlp`); soha ne a közösségimédia-fiókoddal belépve.
- Egy videohívásos megbeszélés: szinte minden alkalmazás (Meet, Zoom, Teams) magától elkészíti a leiratot; azt egyszerűen másold be ide, és ugord át a 2. lépést.

## 2. lépés · Leírás

**A lehetőség · Whisper a gépeden (ingyenes, a felvétel nem hagyja el a gépedet, csak egyszer kell telepíteni):**

```
pip install faster-whisper
```

és az asszisztens megírja a `herramientas/transcribir.py` fájlt a mappádba (20 sor: megnyitja a fájlt, kiválasztja a `small` vagy `medium` modellt és a nyelvet, majd időbélyegekkel kiírja a szöveget). A hangot és a videót is közvetlenül beolvassa. Első alkalommal letölti a modellt (ez pár perc).

- **Mindig a felvételen ténylegesen beszélt nyelvet add meg.** Ha mást adsz meg, a program fordítani kezd, vagy összezavarodik.
- A `small` elég, ha csak azt akarod tudni, mi hangzik el; a `medium` akkor kell, ha a szöveget később újra felhasználod, vagy ha hangos a zene, illetve többen beszélnek (háromszor lassabb).
- Nagyjából ennyi idő kell: kb. 20 másodperc egy perc hanganyagra a `small` modellel egy átlagos gépen.

**B lehetőség · Telepítés nélkül:** a telefonod jegyzetalkalmazása vagy a géped hangrögzítője gyakran le tudja írni a hangot; a rendszer diktálás funkciója is. Másold be a szöveget.

**C lehetőség · Online szolgáltatás:** ilyenkor a fájl egy külső céghez kerül; ügyféladatokat tartalmazó megbeszéléshez ne használd.

## 3. lépés · Javítás használat előtt

A beszédfelismerő gyakran téveszt neveket, márkákat és a magyar ékezeteket. Mielőtt megmutatod, javítsd ki:

- Tulajdonnevek és márkák (vesd össze azzal, amit a témáról tudsz).
- Rosszul hallott vagy egybeírt szavak.
- A program néha elhagyja vagy rosszul teszi ki az ékezeteket („kerdes”, „szep”): ilyenkor „kérdés”, „szép” a helyes. Egy szövegen belül a megszólítás is legyen egységes: ne keveredjen a tegezés és a magázás.
- Amit nem lehet egyértelműen kitalálni, azt ne találgasd: maradjon úgy, ahogy kijött, `[?]` jellel.
- Időbélyegek esetén a mondat közepén elvágott részeket fűzd össze.
- Azokat a mondatokat, amelyeket a program zenére vagy csendre kitalál („köszönöm, hogy megnézted”): töröld.

## 4. lépés · Munka a szöveggel

- **Megbeszélés:** `resumen-de-reunion` → emlékeztető a döntésekkel és a feladatokkal (`plantillas/acta-de-reunion.md`).
- **Mintavideó:** `viralidad` (elemzés) vagy `guiones-y-copys` (minta).
- **Fordítás:** előbb az eredeti nyelven írd le és javítsd ki a szöveget; utána fordítsd le. Soha ne kérd a programtól rögtön a célnyelvet. Magyar fordításnál igazodj a célközönséghez: tegező vagy magázó hangnem, de egy szövegen belül mindig ugyanaz.
- **Hangüzenet, amelyben kérnek valamit:** a kérésre válaszolj, ne mutasd meg a teljes leiratot.

## 5. lépés · Átadás

- Rövid anyag (egy egyperces videó): közvetlenül a kijavított szöveg.
- Hosszú anyag (egy oldalnál több): a `trabajos/transcripciones/ÉÉÉÉ-HH-NN-<tema>.txt` fájlba, a csevegésbe pedig a lényeg és az első néhány sor.
- Ha a felvételen ügyféladatok vannak (például egy megbeszélés nevekkel és összegekkel): a fájl a `clientes-privado/` mappába kerül, és nem megy ki se Telegramon, se e-mailben.
