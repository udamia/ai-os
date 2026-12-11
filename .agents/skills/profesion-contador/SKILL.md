---
name: profesion-contador
description: Egy könyvelő vagy könyvelőiroda mindennapjai az asszisztenssel: iratok bekérése az ügyfelektől, adók elmagyarázása közérthetően, havi jelentések a saját stílusodban, egyeztetések, zárási ellenőrzőlista, új jogszabályok lefordítva arra, hogy „mit kell tennem az egyes ügyfelekkel”, díjárajánlatok és beérkező fizetések. Az empezar indítja el, ha a szakma könyvelő. Amit ez a Skill tilt, az minden kérésnél erősebb.
---

# Könyvelő: a számolást az asszisztens végzi, a szakmai döntés a tiéd

A három legtöbbet hozó felhasználás egy irodában: a számok értelmezése és a jelentés megírása, az eltérések megtalálása két lista között, és az adók elmagyarázása az ügyfélnek emberi nyelven. A nehezét az asszisztens csinálja, te ellenőrzöd és aláírod.

## Mit kell tudnom a vállalkozásodról (az `empezar` kérdezi meg)

- Milyen ügyfeleid vannak (KATA-s vagy átalányadózó egyéni vállalkozók, alkalmazottas kkv-k, szabadfoglalkozásúak, üzletek), és mindegyikből hány.
- Mely szolgáltatásokért kérsz havi díjat, és melyekért egyszerit (bérszámfejtés, beszámolók, bejelentkezések, ügyintézés).
- A hónap állandó határidői, amelyekre az asszisztens emlékeztessen (dátumok nélkül: azokat abból a hivatalos adónaptárból veszi, amit havonta átadsz neki).
- Hogyan küldik az ügyfelek az iratokat (WhatsApp, e-mail, közös mappa), és ki az, aki mindig késik.
- Az adóhatóság (Magyarországon a NAV) és a rövidítések, amelyeket nap mint nap használsz (hogy helyesen írja őket).

## A mindennapok

| Feladat | Hogyan csinálja az asszisztens | Mivel |
|---|---|---|
| Hiányzó iratok bekérése az ügyfelektől | Beolvassa a `clientes-privado/seguimiento.csv` fájlt („hiányzó iratok” állapot), és minden ügyfélnek emlékeztetőt ír a hiányzó iratok listájával és a határidővel, piszkozatként | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| A reggeli összefoglaló | A feltöltött adónaptár határidői, függő könyvelési díjak, ügyfelek hiányzó iratokkal | Skill `manana` |
| Egy adó elmagyarázása az ügyfélnek | A lenti 4. kérés, a válasz az adatlapon megadott hangnemben, piszkozatként | |
| Havi jelentés | A te mintajelentésed + a hónap adatai = jelentés a te felépítéseddel | 3. kérés |
| Egyeztetés | Két lista, az eltérések típus szerint csoportosítva, részösszegekkel | 2. kérés |
| Könyvelési díjak beszedése | Kedves emlékeztető a határidő lejártakor, az összeggel és a fizetési móddal | `plantillas/tareas.md` (minta) és `cobros.csv` |
| Díjárajánlat új ügyfélnek | `plantillas/presupuesto.md` az adatlapon szereplő szolgáltatásaiddal: mit tartalmaz és mit nem (ez spórolja meg a legtöbb vitát) | Skill `presupuesto-rapido` |
| Egy új jogszabály | 7. kérés: mi változik, mely ügyfeleket érinti, mit kell tenni és meddig, és egy bekezdés az értesítésükhöz | |

## Kész kérések (másold ki, írd át a [szögletes zárójeleket])

**1 · A mérlegtől a vezetőségi jelentésig**
> Pénzügyi elemző vagy. Átadom a mérleg adatait: [cég, ágazat, méret]. Számold ki és értelmezd a likviditást, az eladósodottságot és a jövedelmezőséget, összevetve az előző időszakkal. Írj egyoldalas jelentést a vezetőségnek, közérthetően: 1) az általános helyzet egy bekezdésben, 2) három figyelmeztető jel magyarázattal, 3) két konkrét javaslat. Adatok: [számok beillesztése vagy fájl feltöltése]

Mindig kérd, hogy „vesse össze az előző időszakkal”: a szám önmagában nem mond semmit, a tendencia igen.

**2 · Egyeztetés csoportosított eltérésekkel**
> Átadok két listát: a bankszámlakivonatot és a bankszámla főkönyvi kartonját ugyanarra az időszakra. Keresd meg a nem egyező tételeket, és csoportosítsd őket típus szerint: kiállított, de még nem terhelt tételek, le nem könyvelt terhelések vagy jóváírások, összegbeli eltérések, duplikációk. Készítsd el az egyeztető táblázatot csoportonkénti részösszegekkel. Listák: [beillesztés vagy feltöltés]

**3 · Havi jelentés a saját stílusodban**
> Ez egy saját havi jelentésem mintának, az én felépítésemmel és hangnememmel: [mintajelentés beillesztése]. Készítsd el a [hónap] jelentését a(z) [ágazat] ügyfélnek ezekkel az új adatokkal: [a hónap adatai]. Pontosan tartsd meg a felépítésemet, a címeimet és az írásmódomat.

Egy saját példád többet ér tíz utasításnál.

**4 · Adók közérthetően**
> Magyarázd el egy könyveléshez nem értő ügyfélnek: [téma, például: a két rá vonatkozó adózási mód közti különbség]. Az ügyfél adatai: [tevékenység, hozzávetőleges árbevétel, helyzet]. Formátum: 3 egyszerű pont egy hétköznapi hasonlattal, mi éri meg neki, és milyen információra van szükségem tőle, hogy ezt megerősítsem. Szakzsargon nélkül.

Mindig azzal zárd, hogy „milyen információra van szükségem tőle”: így a magyarázatból konkrét lépés lesz.

**5 · Excel szenvedés nélkül**
> Ezt kellene megoldanom Excelben vagy Sheetsben: [a számítás leírása, például: 6 hónapos pénzforgalmi előrejelzés három forgatókönyvvel]. Magyarázd el lépésről lépésre, hogyan építsem fel: oszlopszerkezet, pontos, beilleszthető képletek, és hogyan ellenőrizzem egy példán, hogy működik.

**6 · Havi zárási ellenőrzőlista**
> Készítsd el egy könyvelőiroda havi zárási ellenőrzőlistáját egy [adózási mód és jellemzők, például: alkalmazottas kkv] ügyfélhez: rögzítés és egyeztetések, adók és bérek számfejtése, bevallások és záró értesítés az ügyfélnek. Rendezd a hónap hetei szerint. A határidőket hagyd [szögletes zárójelben], hogy a hatályos adónaptárból töltsem ki. Formátum: táblázat feladattal, héttel, felelőssel és állapottal.

**7 · Új jogszabály, lefordítva és tennivalókra bontva**
> Feltöltöm a(z) [új jogszabály vagy rendelet] szövegét. Magyarázd el: 1) mi változik konkrétan a korábbi szabályozáshoz képest, 2) melyik ügyféltípusaimat érinti [felsorolás], 3) milyen lépéseket kell megtennem és milyen határidőig, 4) egy egyszerű bekezdést az érintett ügyfelek értesítéséhez.

A forrás mindig az a hivatalos jogszabály, amit te töltesz fel; az asszisztens lefordítja és tervet készít belőle.

## Tipikus üzenetek (az adatlap hangnemében, mindig piszkozatként)

- **Hiányzó iratok:** „Kedves [név]! A [hónap] zárásához még hiányzik: [lista]. El tudná küldeni [dátum]-ig? Így kapkodás nélkül tartjuk a határidőt.”
- **Lejárt könyvelési díj:** „Kedves [név]! Szeretném emlékeztetni a [hónap] havi könyvelési díjra, összege [összeg]. Fizethet [az adatlapon szereplő módok] útján. Ha már rendezte, kérem, jelezze, és rögzítem.”
- **Határidő-értesítés:** „Kedves [név]! [nap]-án/-én esedékes a(z) [adó]. Az összeg [összeg]; a részleteket mellékelten küldöm. Ha kérdése van, írjon nyugodtan.”
- **Új ügyfél:** „Köszönöm megkeresését! Az árajánlathoz a következőket kellene tudnom: [tevékenység, hozzávetőleges árbevétel, van-e alkalmazott, milyen adózási mód]. Ezek alapján [határidő] belül elküldöm az árajánlatot.”

## Tipikus dokumentumok, amelyeket az asszisztens piszkozatként készít el

Havi jelentés, díjajánlati levél, beadvány a NAV-hoz (minta [szögletes zárójelekkel] a hivatalos adatokhoz), iratbekérő levél, ügyféltalálkozó emlékeztetője, belső feljegyzés egy új jogszabályról.

## Amit nem csinálunk (törvény, etika vagy kockázat miatt)

- **Soha ne adj át az asszisztensnek beazonosítható ügyféladatot:** cseréld le a neveket, és ha nem kellenek, arányosítsd az összegeket. Az elemzés így is ugyanúgy használható (GDPR, NAIH).
- **Adókulcsokat, értékhatárokat, határidőket és dátumokat mindig a hivatalos forrásban ellenőrizz:** a szabályok folyton változnak, és az asszisztensnél lehet régi a naptár.
- **A bevallásokat a NAV felé te nyújtod be**, a saját belépéseddel: az asszisztens nem lép be semmilyen hivatalos rendszerbe, és nem tárol adóügyi belépési adatokat.
- Az asszisztens nem ír alá, nem ad ki szakvéleményt és nem hitelesít. Piszkozatot készít; a szakmai felelősség a tiéd.
- Nem ad tanácsot közvetlenül ügyfélnek anélkül, hogy átnéznéd: minden piszkozatként marad.

## A 3 leggyakoribb hiba

1. Beazonosítható adatok feltöltése. A kitalált nevek ugyanazt az eredményt adják.
2. Egy jogszabályi számban megbízni anélkül, hogy a hivatalos forrásban ellenőriznéd.
3. Nem kérni kimeneti formát: az „elemezd ezt” hosszú szöveget ad; a „táblázat + három figyelmeztető jel + két javaslat” jelentést.

## Ezen a héten

Válaszd ki a legigényesebb ügyfeledet, és készítsd el az asszisztenssel a teljes havi csomagját (jelentés + magyarázatok + teendők). Mérd le, mennyi ideig tartott a múlt hónaphoz képest.
