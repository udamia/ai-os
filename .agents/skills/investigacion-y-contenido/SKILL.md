---
name: investigacion-y-contenido
description: Egy útmutató, tanfolyam vagy anyag kutatása és tartalma: valódi könyvek és források a témához, kutatás [V] vagy [I] jelölésű forrásokkal, a „megaprompt”, amely meghatározza a terméket (mit árul és mit nem, mi tilos, mi kötelező, szerkezet, hogyan kell írni), és az 5 hirdetésszöveg. Akkor használd, ha ilyeneket mondanak: „kutasd ki X-et”, „készítsd el a megapromptot”, „keress valódi könyveket X-ről”, „írd meg a próbaverziót”, „az indulás 5 hirdetésszövege”.
---

# Kutatás és tartalom

A név és a szempont (az `ebook-de-cero` P1-es lépése) és a megírt szöveg között van a helye. Innen jön mindaz, amit a termék ígér: ebből nem húzunk le.

## 0. lépés · Elolvasni, ami már megvan

`trabajos/<producto>/00-brief.md`, a P1-es kutatás, és a vásárlók szavainak gyűjteménye, ha van ilyen (`brief-angulo-oferta`). Ami már megvan, azt átnézzük, nem csináljuk újra.

## 1. lépés · Valódi könyvek és források

- Az a legalább 3 könyv, tanfolyam vagy forrás, amit egy szakértő elolvasna a témáról: cím, szerző, link és **miért hasznos**. Ide kerül: `contenido/fuentes.md`.
- Mit dicsérnek és mit kritizálnak az olvasók: **a 3 csillagos vélemények az őszinték**. A vásárlók kérdései („benne van X is?”) megmutatják, mi hiányzott annak, aki megvette. Amit kérnek, de a könyvben nincs benne, az a mi tartalomjegyzékünk alapja.
- **Az ingyenes anyag, és miért nem elég:** a téma legnézettebb ingyenes oktatóvideója és a legtöbbet kedvelt hozzászólásai. Amit az emberek a megnézése után sem tudnak megoldani („nem sikerül”), azt a terméknek lépésről lépésre meg kell oldania.
- Ha van **alapmű a kategóriában** (az a könyv, amit a közönség mindenki ismer), azt írás előtt elolvassuk.
- Egy versenytárs termékét megvenni, hogy tanulmányozzuk: rendben. **A tartalmát átvenni: soha.**

## 2. lépés · Tartalomkutatás forrásokkal

`contenido/investigacion.md`:

- A termék minden témájához egy blokk, konkrét adatokkal.
- **Minden adatot jelölünk: [V]** (ellenőrzött, annak az oldalnak az URL-jével, ahol olvastuk) **vagy [I]** (következtetés). **A keresőben megjelenő összefoglaló nem forrás:** arra jó, hogy megtaláld az URL-t. Az adatot magán az oldalon olvassuk el, és szó szerint másoljuk ki, a számmal és a mértékegységgel együtt.
- Ha egy adat nem található: „Hiányzik az adat”, és mellé, hogy mit kell keresni. Soha nem találunk ki semmit.
- A végén: a források, **„Nyitott kérdések”** (az összes „hiányzik az adat” egy helyen) és **„Megcáfolva”** (amit biztosnak hittünk, de a források cáfolják: ez nem kerül bele a termékbe).
- A félig elolvasott forrást (fizetős tartalom, leirat nélküli videó) „részleges” jelöléssel látjuk el, soha nem vesszük úgy, mintha elolvastuk volna.
- A piac nyelvén keresünk, az emberek saját szavaival. A kereső automatikus kiegészítése és a „Kapcsolódó kérdések” megmutatják, mit kérdez a közönség: minden visszatérő kérdésből lehet egy fejezet.
- **Más cégek eszközeit, alkalmazásait, csomagjait és árait a hivatalos oldalukon ellenőrizzük, dátummal.** Amit pár hónap múlva már nem igaz, azt nem tanítjuk.
- Olyan szakmai tartalomnál, amit nem lehet kitalálni (receptek, adagolás, szabásminták, szabványok): azt, hogy hogyan készül, a tulajdonos dönti el, írásban (kötelező forrás vagy szigorúan ellenőrzött MI, esetről esetre).

## 3. lépés · A megaprompt

`contenido/megaprompt.md`. A terméket nem a csevegőben írjuk meg, hanem úgy, hogy ez a dokumentum ott van mellettünk. A részei, sorrendben:

1. **Fejléc:** név, márka, verzió és dátum. Piac és hangnem. Közönség.
2. **SZEREP:** ki ír, kinek, milyen hangon. Felhajtás nélkül, soha nem lekezelően, rövid mondatokkal, szakszavak nélkül. Ha hirtelen ötletből vásárolt termékről van szó (alacsony ár): semmi drága tanfolyamos logika (a szerző hosszú története, mélyre menő ellenvetések). A sikertelen próbálkozások, amiket említünk, hétköznapiak legyenek („háromszor is megpróbáltam, és nem sikerült”).
3. **MIT ÁRUL (és mit NEM):** az ígéret és a módszer **saját névvel** („saját név nélkül nem módszer, csak felcserélhető ígéret”). És hogy miért nem elég az ingyenes anyag.
4. **TILOS:** szavak és ígéretek, amik nem kerülhetnek bele. Egészség, pénz vagy test témában: gyógyulás, kilók, garantált határidők, gyógyszerek, márkák.
5. **KÖTELEZŐ:** jogi nyilatkozatok és figyelmeztetések, és hogy melyik melyik oldalra kerül.
6. **SZERKEZET:** blokkok, hogy hány oldalasak és mi van bennük. Egy fejezet, egy gondolat; minden fejezet önmagában is megállja a helyét. Az eredmény már az ígéretben magasra van téve: a szerkezet **az időn és az erőfeszítésen** változtat (napokra bontott terv, rövid lépések, kész sablonok).
7. **BÓNUSZOK** (legfeljebb 5): ingyenesek, gyakorlatiak, mindegyik egy ellenvetéshez kötve („a 2. bónusz arra válaszol, hogy »nincs időm«”).
8. **FIZETŐS KIEGÉSZÍTŐK:** soha nem bónuszok; mindegyik ugyanannak a munkának egy másik oldalát fedi le (több tartalom, a lépésről lépésre útmutató, ami megmutatja az eredményt). Az árak az adatlapon vannak, nem itt.
9. **HOGYAN ÍRJUNK:** hangnem, mértékegységek, hosszúság, semmi „ahogy a 14. oldalon láttuk”.
10. **MIT KELL ELLENŐRIZNI, mielőtt késznek mondjuk:** minden, amit az oldal és a hirdetések ígérnek, benne van; egyetlen tiltott szó sincs; a meghirdetett mennyiség egyezik azzal, ami benne van; egyetlen [I] jelölésű vagy megcáfolt adat sincs tényként leírva; **nem csúszott el a téma másfelé** (a „digitális termék” a formátum, nem a téma: ha megjelenik a „vállalkozó”, „skálázás”, „guru”, pedig nem ez a téma, újraírjuk).

A tulajdonos ötletét **rendezzük, kiegészítjük és erősebbé tesszük**, nem cseréljük le.

## 4. lépés · Az 5 hirdetésszöveg

- Alap: azoknak a hirdetései, akik a legrégebben hirdetnek a szakmádban: melyik a nyerő és mióta fut, milyen mellékszempontokat visz még, mit tesztel ezen a héten, milyen akadályokra válaszol („hogyan kapom meg”, „jó-e akkor is, ha…”). Az áras hirdetéseket csak a felépítésük miatt nézzük meg: a tieid ár nélkül mennek.
- 5 változat, **mindegyik más szempontból**, főszöveggel, címmel és leírással, beillesztésre készen. Horog az első sorban, konkrét előnyök, egyértelmű felhívás. Legalább egy oldja fel a fő akadályt.
- A `guiones-y-copys` G2 szabályai: ár nélkül, a problémát általánosan mondjuk (soha nem állítunk semmit a személyről), az átadást úgy írjuk le, mint ami természetes, sürgetés csak akkor, ha valódi, egyetlen hangnem.

## 🛑 P2 · Tartalom és hirdetésszövegek

Ezt mutatjuk meg: a tartalomjegyzéket 10–15 sorban, minden bónuszt és kiegészítőt egy-egy sorban, a módot (próbaverzió vagy teljes), az eladás tervezett formáját, és az 5 hirdetésszöveget dokumentumként. A tulajdonos javítja a tartalomjegyzéket, a bónuszokat és a szövegeket. Az árakat itt nem kérdezzük.

## 5. lépés · A próbaverzió (csak ha a mód „olcsó kipróbálás”)

- A tulajdonos által szűkített tartalom: a fő termék és 1–2 bónusz; a többi az első nyerő után jön.
- Szöveg: a megaprompt minden blokkjához egy `.md` a `contenido/texto/` mappában.
- Ellenőrzés a megaprompt alapján, feljegyezve: egyetlen tiltott szó sincs, egyetlen tiltott ígéret sincs, a nyilatkozatok a helyükön vannak, nincs kicsúszás a másik hangnembe (Grep csak a `contenido/` mappán belül).
- Egyszerű PDF: `ebook-de-cero`, „A PDF”.

## 🛑 P2B · A megírt szöveg

Egy sor a számokkal („14 500 szó, 0 tiltott szó, 0 hangnemváltás”) és a PDF.

## Ellenőrzőlista

- [ ] A P0 és a P1 lezárva, mielőtt írni kezdünk.
- [ ] Minden adat forrással és [V] vagy [I] jelöléssel; ahol hiányzik, ott „Hiányzik az adat”; a félig olvasottnál „részleges”.
- [ ] Egyetlen adat sem csak a kereső összefoglalójából származik.
- [ ] A megaprompt mind a 10 résszel, egyetlen hangnemmel, tiltólistával, ha a téma érzékeny.
- [ ] Az ingyenes bónuszok és a fizetős kiegészítők külön; minden bónusz mellett ott az ellenvetés.
- [ ] Nincs a témától idegen szakzsargon.
- [ ] 5 hirdetésszöveg, mindegyik más szempontból, ár nélkül.
- [ ] Minden, amit ígérni fogunk, benne van.
