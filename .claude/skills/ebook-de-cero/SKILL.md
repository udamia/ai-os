---
name: ebook-de-cero
description: Az elejétől a végéig elkészít egy útmutatót, e-könyvet vagy letölthető anyagot, jóváhagyási megállókkal: brief, kutatás, ajánlat, tartalomjegyzék, a teljes szöveg (ezt az asszisztens írja), külső és borító, PDF, bónuszok, értékesítési oldal és átadás. Akkor használd, amikor ilyeneket mondanak: „készíts egy útmutatót erről: X”, „szeretnék eladni egy e-könyvet”, „csináld meg a PDF-et erről: X”, „folytassuk a [útmutató]-t”. Jó eladásra (digitális termékként) és ajándéknak is (ügyfélcsalogatónak az oldaladon).
---

# Egy e-könyv a nulláról, megállókkal

Az asszisztens megírja a teljes szöveget, egy képkészítő eszköz megrajzolja a borítót és az illusztrációkat, egy program pedig összerakja a PDF-et. Te minden megállónál jóváhagyod. **Előbb mindig egyet:** egy mintát, a jóváhagyást, és csak utána a többit.

## Amiből nem engedünk

- **Egyetlen megállót sem hagyunk ki**, akkor sem, ha azt mondják: „folytasd megállás nélkül”. Ha ki akarsz hagyni egyet, a kódjával mondd meg („a P4-et kihagyom”).
- **Könyvenként egyszerre csak egy nyitott megálló.** Minden üzenetben ott van a könyv, a kód és az, hogy mit kell jóváhagyni.
- **Minden előrelépés bekerül a `trabajos/<libro>/estado.md` fájlba**: fázistáblázat jelzőlámpával, az érvényes döntések (legfeljebb 15 sor) és egy napló. Ebből lehet később folytatni.
- **Semmi kitaláció:** adat csak forrással, vásárlói számok és hamis vélemények nélkül. Amit a borító ígér (oldalszám, promptok, receptek száma), azt a kész PDF-ben meg is számoljuk.
- **Könyvenként egy műfaj és egy hangnem.**
- Amit elvetsz, nem töröljük: a `trabajos/<libro>/descartados/` mappába kerül.

## Az út

| Lépés | 🛑 | Mit küldünk | Mivel |
|---|---|---|---|
| Brief | P0 | 8–10 sor: téma, kinek szól, ígéret, terjedelem, nyelv, márka, eladásra vagy ajándéknak; legfeljebb 3 kérdés | `brief-angulo-oferta` 1. lépés |
| Kutatás | P1 | Mi létezik már a témában (3 versenytárs, 3 valódi könyv, mit dicsérnek és mit kifogásolnak az olvasók), 2–3 címjavaslat, az ajánlott megközelítés | `investigacion-y-contenido` 1. lépés és `brief-angulo-oferta` |
| Ajánlat és tartalomjegyzék | P2 | Tartalomjegyzék 10–15 sorban, minden bónusz egy sorban, a mód (rövid próbaváltozat vagy teljes könyv), eladásnál az ár | `brief-angulo-oferta` 4. és 5. lépés |
| Tartalom | P2B | A „megaprompt”: mit ad el a könyv és mit nem, mi tilos, mi kötelező, felépítés, milyen stílusban íródik | `investigacion-y-contenido` 3. lépés |
| Szöveg | PILOTO | Egy teljes mintafejezet egyszerű PDF-ben. Jóváhagyás után a többi megállás nélkül | Az asszisztens írja; hosszú könyvnél fejezetenként alügynökök |
| Átnézés | nincs megálló | „Átnéztem 12 fejezetet: 0 tiltott szó, 0 hangnemváltás, 3 adat forrással ellenőrizve” | Grep a `.md` fájlokon + a `traductor-nativo`, ha más nyelvű a könyv |
| Színek és borító | P3 | Egyetlen kép 3 változattal (A, B, C), változatonként egy sor; utána a kiválasztott borító kis bélyegképpel (ahogy telefonon látszik) | Képkészítő eszköz; `tapas-y-mockups` |
| PDF | PDF | A PDF (ha 50 MB alatti) és egy lap az összes oldal bélyegképével | `herramientas/armar_pdf.md` (Markdown → HTML → PDF a böngészővel) |
| Bónuszok | BONO | Az 1. bónusz mintának; jóváhagyás után a többi | Ugyanígy, csak rövidebben |
| Értékesítési oldal | L | Ha eladásra készül: `landing-de-venta` | |
| Átadás | FINAL | Hol van a kész fájl, hogyan kapja meg a vásárló, a link kipróbálva bejelentkezés nélkül | `herramientas/entrega.md` |

## Hogyan készül a szöveg

- **Fejezetenként egy `.md` fájl** a `trabajos/<libro>/texto/` mappában, mellette a megaprompt. Minden oldal vagy rész önmagában is megáll; részenként egy gondolat.
- **Hangnem:** az adatlapé vagy a piacé (tegező, magázó vagy semleges). Soha nem keverve.
- **Ami ellenőrzött, az forrással és dátummal.** Mások eszközei, alkalmazásai, csomagjai és árai változnak: az írás napján megnézzük a hivatalos oldalon, és felírjuk a dátumot. Amit hónapokon belül elavul, azt nem tanítjuk.
- **Árak és pénzösszegek nélkül** a könyvben (gyorsan elavulnak), kivéve, ha éppen erről szól a könyv.
- **Tilos** mindaz, amit a megaprompt tilt (egészség, pénz vagy test témában: gyógyulás, kilók, garantált határidők). **Kötelező** a felelősségkizárás ott, ahol a megaprompt kéri.
- **Minden fejezetet a PDF előtt összevetünk a megaprompttal**: Grep a tiltott szavakra, a másik hangnemre (pl. tegezés egy magázó könyvben), az ígért számokra.

## A PDF (grafikus nélkül)

1. Markdown → HTML a könyv saját CSS-ével (jól olvasható betű, 11–12 pont, széles margók, címek a könyv színeivel, keretek a promptoknak vagy tippeknek).
2. HTML → PDF a böngészővel, ablak nélküli módban (`chrome --headless --print-to-pdf`), a borító az első oldal, kifutóval.
3. Tartalomjegyzék oldalszámokkal és könyvjelzőkkel. Az oldalszámot összerakáskor tesszük be, sosem „égetjük bele” egy képbe.
4. Ellenőrzés: megnyílik-e a PDF, megvan-e minden fejezet, egyezik-e az oldalak és a promptok száma azzal, amit a borító ír.

A `herramientas/armar_pdf.md` lépésről lépésre leírja, és benne van az alap CSS is, hogy az asszisztens megírhassa a programot a mappádba (kb. 60 sor Python, csak azzal, ami a gépeden már megvan, plusz a böngésző).

## Ha ajándéknak készül (ügyfélcsalogató)

Ugyanez az út, csak rövidebben: 10–20 oldal, egy téma, egy eredmény („7 dolog, amit ellenőrizz, mielőtt…”). P0, P2, PILOTO, P3, PDF, FINAL. Átadás: a PDF linkje egy e-mail-címet kérő űrlap mögött (ezt a levelezőprogramod elintézi), vagy közvetlenül WhatsAppon.

## Időtartamok, amiket érdemes előre jelezni

- Kb. 60 oldalnyi szöveg borítóval és PDF-fel: az asszisztensnek egy nap munka, ha gyorsan jönnek a válaszok.
- Ha minden oldalon van illusztráció: 2–3 nap és több száz kép (mindegyiket teljes méretben átnézzük).
- Nem a gyártás a szűk keresztmetszet, hanem a várakozás a megállóknál: rövid kártyák, üzenetenként egy döntés.

## Folytatás

„folytassuk a [könyv]-et” → elolvasod az `estado.md` fájlt, frissíted a táblázatot, és elküldöd a kártyát: mi van kész, melyik megálló nyitott, mire van szükség.
