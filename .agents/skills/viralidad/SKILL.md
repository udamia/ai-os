---
name: viralidad
description: Megkeresi egy téma virális videóit, szétszedi őket (horog 0–2 másodperc, felépítés, ritmus, felirat, hang, zárás és hogy miért lett siker), majd elkészíti a másolatot snittről snittre a saját anyagodból, hogy fizetés nélkül posztolhass. Akkor használd, ha ilyesmit mondanak: „csináld virálissá”, „keress virális videókat erről: X”, „milyen formátum megy most”, „ezt miért nézték ennyien”, „szedd szét ezt a videót”, „csináld meg ezt a virálist”, és minden közösségimédia-videó előtt. Utána megméri a kirakott videót, és a tanulság visszakerül a minták listájába.
---

# Virális videók: radar, szétszedés és másolat

**Egy videó nem a témája miatt lesz virális, hanem mert rávesz embereket, hogy csináljanak valamit** (végignézzék, újranézzék, elmentsék, elküldjék valakinek, hozzászóljanak). Ez a Skill megkeresi azokat, amelyeknek ez sikerült a te témádban, szétszedi őket, hogy kiderüljön, miért, és ugyanarra a mintára elkészíti a tiédet, a saját anyagodból. A más videóját soha nem másoljuk le: csak a felépítését.

## 1 · A kérés

| Ezt kérik | Ezt csinálod |
|---|---|
| „keress virális videókat erről: X”, „milyen formátum megy most” | Radar (§2), kártyák (§3) és minták (§4) |
| egy link és „ezt miért nézték ennyien”, „szedd szét” | Annak a videónak a szétszedése (§3) |
| „csináld virálissá”, „csináld meg ezt” | Másolat snittről snittre (§5) |
| „hogy ment, amit kiraktunk?” | Mérés (§6) |
| bármilyen új videó a közösségi médiába | Előbb a minta: egy virális videó kártyával. Minta nélkül nem készül videó |

Mielőtt nekikezdesz, írd bele a `trabajos/virales/<fecha>-<tema>/00-pedido.md` fájlba: melyik fiókon jelenik meg, mi a téma és milyen nyelveken keresel (a sajátodon és angolul; a beszéd nélküli formátumok bárhol működnek), mire kell (organikus poszt, hirdetés), milyen időszak (az utolsó 12 hónap; ami régebbi, az „klasszikus”: minta, nem trend).

## 2 · Radar: a virális videók megtalálása

**Az aranyszabály: nem a megtekintések száma szerint rangsorolunk, hanem aszerint, hányszorosa a fiók szokásos (medián) nézettségének.** Egy 400 000 megtekintéses videó egy olyan fióknál, ahol általában 20 000 a nézettség (20-szoros), többet mond, mint egy 2 milliós videó egy olyan fióknál, amelyik mindig 2 milliót hoz. Így előkerülnek azoknak a virális videói is, akik kamerába beszélve tanítanak, és az általános toplistán elvesznének.

**Mi számít virálisnak:** a fiók mediánjának legalább 10-szerese, az utolsó 12 hónapban (5–10-szeres: „felfutóban”). Óriási témáknál a küszöb 1 millió megtekintés; kis témáknál a 10-szeres a mérce.

**Hogyan keress programozás nélkül:**
- **YouTube Shorts:** a keresőbe írd be a témát + „kezdőknek”, „hibák”, „miért”, „előtte-utána”, „pov”; szűrj az idei „legtöbbet megtekintett” videókra. Aztán nézd meg minden csatornát, amelyik kétszer is feltűnik, és nyisd meg a Shorts fülét: ott szemre látod a mediánt és azokat, amelyek messze fölötte vannak.
- **Instagram Reels:** azok a fiókok a témában, amelyek már a YouTube-on vagy a TikTokon is feltűntek (szinte mindenki mindhárom helyre feltölt). A profilon a legtöbbet nézett reelek ikonja alapján.
- **TikTok:** keress rá a témára, és szűrj az elmúlt hónap „legtöbb kedvelés” szerinti videóira; nézd meg a profilokat.
- **A technikai hashtagek** többet hoznak, mint az országosak (a „#metszés” többet, mint a „#kertészkedésmagyarország”). Próbáld más nyelveken is: a beszéd nélküli formátumok bárhol működnek.
- **Ha vannak eszközeid:** a `yt-dlp` letölti a nyilvános videókat és az adataikat (kérd meg az asszisztensedet, hogy telepítse és használja); soha ne a saját bejelentkezéseddel vagy fiókoddal.

A radar alatt soha nem kommentelünk, posztolunk vagy töltünk le saját fiókból. A letöltött anyag a `ref/` mappába kerül, és **csak elemzésre szolgál: soha nem töltjük fel újra**.

## 3 · Szétszedés: minden virális videó kártyája

1. Nézd meg háromszor: egyszer végig, egyszer hang nélkül, egyszer képkockáról képkockára az első 3 másodpercben.
2. Ha beszélnek benne, írasd le a szöveget (`transcribir-video`); ha nem, a feliratot a képkockákról olvasod le.
3. A kártya az `informe.md` fájlba kerül, formátumok szerint csoportosítva:

```
### <n> · <fiók> · „<cím>”
- Link · platform · dátum · nyelv · követők
- Megtekintések · hányszoros a medián · kedvelések · hozzászólások (mentések és megosztások, ha látszanak)
- Hossz · snittek száma (X másodpercenként egy)
- Formátum: <az alábbi listából>
- Horog 0–2 mp: mi látszik · felirat „…” · elhangzik „…”
- Felépítés: 1 … (0–2 mp) · 2 … · 3 … (másodpercekkel)
- Felirat: fix főcím, feliratok (hány szó egyszerre, szín, hely)
- Hang: beszéd (ki, milyen hangon), zene, valódi hangok
- Zárás: a jutalom és a felhívás (kérdés, „írd be, hogy X”, követés)
- Miért lett siker: egy sor
- Szempontok: milyen torzításra épít · milyen érzelemre · mit mond és hogyan · mit közvetít · milyen viselkedést vált ki (megtartás, újranézés, mentés, továbbküldés, hozzászólás)
- Ezt átvesszük: felépítés, ritmus, a horog típusa, hang
- Ezt nem vesszük át: az ő anyaga, a zenéje, a szövege, ami hazugság benne
```

**Formátumok a besoroláshoz:** kamerába tanító ember · mester történettel és tanulsággal · szelfi, amiben véleményt mond · válasz egy hozzászólásra · érdekességeket mesélő narrátor · nyomozás vagy mentés · előtte-utána · folyamat a végén leleplezéssel · lépésről lépésre feliratokkal · kezek beszéd nélkül (ASMR) · rövid, ismétlődő videó (loop) · POV · timelapse · körök („kezdő vs. profi”) · lista vagy top N · trükkök egymás után · egyetlen kép egy adattal · mini dráma · osztott képernyő · képernyős bemutató · furcsa hír.

**Kiesik (és megmondjuk, miért):** ami MI-vel készült és valami lehetetlent valóságosnak mutat, ami olyat tanít, amit a szakmád nem javasol, ami nem a témáról szól, és a mémek.

## 4 · Minták (élő lista)

Ezek szinte bármilyen téma virális videóiban visszatérnek. Mindegyik mellé az kerül, hogy „máshol látott”, amíg egy saját videód meg nem erősíti.

- **Az eredmény már a 0. képkockán:** előbb a kész dolgot látod, mint bármi magyarázatot; a videó arról szól, „hogyan jutott el oda”.
- **Az igazi ok valami mögött, amit mindenki lát:** „miért csinálják ezt a japán kertészek?”
- **A 90% rosszul csinálja:** a hibát megmutatva, de senkit nem kigúnyolva.
- **Körök:** kezdő vs. profi, 3 szint, előtte-utána 3 lépésben.
- **A piros nyíl az első másodpercben:** rámutat a részletre, amit nézni kell.
- **A jól végzett munka, akkor is, ha senki nem nézi:** kezek, szerszám, csend, elégedettség.
- **Nyomozás és javítás:** valami nem jó, kiderül az oka, és a kamera előtt megjavítják.
- **Kérdés, amire a videó korán válaszol** (nem a végén: addigra elmennek az emberek).
- **Egy mondat továbbküldésre:** olyasmivel zárul, amit valaki elküldene másnak („küldd el annak, aki túllocsolja a növényeit”).
- **Az érzelmes, igazi történettel vagy szakmával működik; a puszta ötlet nem.**
- **Ami MI-vel készült:** ha szereplő, akkor ezt jelezni kell (a platform MI-címkéjével); valósághű, apró tökéletlenségekkel; természetes hang, soha nem gépies.

Ami szinte soha nem működik: logóval vagy bemutatkozással kezdeni, a „ne görgess tovább”, 10 másodpercig beszélni, mielőtt bármit mutatnál, hangos zene hosszú szöveg alatt.

## 5 · Másolat snittről snittre

1. **Válaszd ki a mintát** a kártyák közül: ugyanaz a formátum, lehetőleg ugyanaz a téma. Mondd meg, melyik és miért.
2. **Táblázat snittről snittre:** másodperc · mi látszik a mintában · mi látszik a tiédben (a saját anyagodból) · felirat · mi hangzik el · hang. Minden snitt ugyanolyan hosszú, a vágások ritmusa ugyanaz.
3. **A saját anyagod:** saját fotók és videók a munkáidról, a helyedről; valódi képernyőképek, ha valamit a képernyőn mutatsz; generált képek csak akkor, ha egyértelműen illusztrációk, és ezt meg is mondod. Semmi általános stockfotó: meglátszik.
4. **A szöveg a `guiones-y-copys` segítségével** készül (egységes hangnem, ár nélkül, semmi kitalált dolog).
5. **Felirat** mindig legyen (a legtöbben hang nélkül nézik), az alsó harmad fölött, egyszerre 3–5 szó.
6. **Közzététel előtt:** az `auditor-de-contenido` pontozza a `contenido-organico` mércéje szerint. Csak akkor mehet ki, ha eléri.
7. A tulajdonos teszi közzé (vagy az ütemező eszköz, amit használ), soha nem ez a Skill.

## 6 · Mérés

- 24 és 72 óra után: megtekintések, hányszoros a **te** fiókod mediánja, hány százalék nézte végig, mentések, megosztások, hozzászólások. A 72 órás eredmény dönt.
- **A mérce a saját mediánod** az előző hónapból, nem a minta számai.
- Ami elérte a medián 3-szorosát, abból saját minta lesz; ami 0,5 alatt maradt, ahhoz felírjuk a valószínű okot, és nem ismételjük meg ugyanígy.
- Minden mérés visszakerül a §4-be: a megerősített minta ✅ jelet kap az adattal együtt.

## Szabályok

- Más videóját soha nem töltjük fel újra és nem vágjuk meg. A formátumot vesszük át, soha az anyagot, a jogvédett zenét vagy a szöveget.
- Semmi olyan, amit a szakmád nem javasol, és semmi ígéret egészségről vagy pénzről.
- Ügyfelek neve vagy arca nem szerepelhet engedély nélkül.
- Amit MI-vel készítettünk, azt megmondjuk.
