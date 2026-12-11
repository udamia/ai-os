---
name: landing-de-venta
description: Egy délután alatt elkészíti, javítja vagy lefordítja a vállalkozás értékesítési oldalát az adatlapból és a landing/ mappában lévő sablonból. Akkor használd, ha ilyesmit mondanak: „készítsd el az értékesítési oldalamat”, „készítsd el a landing oldalamat”, „kéne egy oldal, amin X-et árulok”, „írd át a [valamit] az oldalon”, „fordítsd le az oldalt [nyelvre]”, „csináld újra az oldalt”. Megírja a trabajos/landing/index.html fájlt, ellenőrzi a herramientas/revisar_landing.py eszközzel és a revisor-de-landing alügynökkel, és elmagyarázza, hogyan teheted közzé (landing/publicar.md). Magától nem teszi közzé.
---

# Az értékesítési oldal

Olvasd el ezeket: `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` és `contexto/negocio.md`. Ha az adatlapon az áraknál vagy a nyitvatartásnál még [szögletes zárójel] áll, előbb kérd el ezeket az adatokat, és csak utána kezdj írni.

## A 3 szabály, amiből nem engedünk

1. **Semmi kitalált dolog:** se vélemény, se szám („500+ elégedett ügyfél”), se logó, se sürgetés. Ha nincs valódi adat, a részt átalakítod vagy elrejted (`clase_testimonios` = `oculto` (rejtett)).
2. **Árat csak az adatlapról írsz.** Ami csak „tájékoztató jellegű”, az „-tól/-től” formában szerepel, vagy „ingyenes árajánlat”-ként.
3. **Egyetlen cselekvésre hívás,** többször megismételve: a WhatsApp-gomb (`https://wa.me/<szám>?text=<előre kitöltött üzenet>`) fent, középen, az ajánlatnál, a végén és lebegő gombként is. A gomb felirata azt mondja meg, mi történik, ha rányomnak: „Árajánlatot kérek WhatsAppon”, nem azt, hogy „Küldés”.

## 1. lépés · Az 5 kérdés (egyenként)

1. Kihez beszélsz? (egy konkrét emberhez: „kisboltok tulajdonosaihoz, akik le vannak maradva a papírmunkával”)
2. Milyen problémát oldasz meg neki, azokkal a szavakkal, amiket ő használ, amikor felhív?
3. Mi az a fő szolgáltatás, amit ezzel az oldallal el akarsz adni? (csak egy; a többi a gyakori kérdésekbe kerül)
4. Mivel tudod igazolni? (évek, valódi ügyfél- vagy munkaszám, engedéllyel közölt vélemények, fotók a munkáidról)
5. Milyen garanciát vagy vállalást adsz? (az adatlapról: visszatérítés, ingyenes javítás, „ha nem vagy elégedett…”)

A többi az adatlapból jön: név, város, nyitvatartás, árak, fizetési módok, gyakori kérdések, WhatsApp, e-mail, hangnem.

## 2. lépés · Az oldal megírása

Másold át a `landing/plantilla.html` fájlt ide: `trabajos/landing/index.html`, és cseréld ki **az összes** `{{mezőt}}`. Útmutató blokkonként:

| Blokk | Mi kerül bele | Szabály |
|---|---|---|
| B1 Ígéret | `titulo_promesa`: konkrét eredmény + kinek + hogyan vagy mennyi idő alatt („A könyvelésed rendben, anélkül, hogy foglalkoznod kéne vele”). `subtitulo`: egy mondat, ami pontosít. `etiqueta_arriba`: szakma és környék | Üres jelzők nélkül („a legjobb”). 3 másodperc alatt érthető legyen |
| B2 Probléma | 2 rövid bekezdés a 2. kérdés szavaival. Általánosan meséld el, soha ne állíts semmit arról, aki olvassa | Ne ijesztgess: leírás, nem fenyegetés |
| B3 Megoldás | 3 lépés: mit csinál az ügyfél, mit csinálsz te, mit kap | Egyszerű igék |
| B4 Bizonyíték | 3 **valódi** szám (évek, munkák, környék) és legfeljebb 3 vélemény keresztnévvel és szakmával, **engedéllyel**. Ha nincs, `clase_testimonios` = `oculto`, a `nota_prueba` pedig: „Az első vélemények hamarosan itt” | Soha nem kitalált |
| B5 Ajánlat | A fő szolgáltatás 4 dologgal, amit tartalmaz; `precio_texto` az adatlapról („15 000 Ft-tól”, „Ingyenes árajánlat”); `condiciones_precio` (előleg, érvényesség) | Ami nincs benne, az a gyakori kérdésekbe megy |
| B6 Garancia | Az 5. kérdésből, 2 sorban | Csak ha tényleg be is tartod |
| B7 Ki vagyok | Ki vagy, hány éve csinálod, miért, első személyben, 4 sorban | Kitalált oklevél nélkül |
| B8 Kérdések | Az 5 kérdés az adatlapról | Pont úgy, ahogy te válaszolnál |
| B9 Zárás | Más szavakkal megismétli az ígéretet + gomb + nyitvatartás és környék | |
| Színek | `color_marca` és `color_marca_oscuro`: ha nincs saját arculat, egy visszafogott kék vagy zöld (`#1f5fbf` / `#174a94`) | Szakmai szolgáltatáshoz soha ne rikító pirosat |
| `link_whatsapp` | `https://wa.me/36XXXXXXXXX?text=J%C3%B3%20napot%21%20L%C3%A1ttam%20az%20oldal%C3%A1t%2C%20%C3%A9s%20a%20[szolgáltatás]%20ir%C3%A1nt%20%C3%A9rdekl%C5%91dn%C3%A9k` (az adatlapon lévő szám, csak számjegyek, országkóddal, 06 nélkül; a szöveg kódolva) | Az előre kitöltött szövegből tudod, hogy az oldalról jött |
| `pie_legal` | Név, város, és ha kell, adószám vagy nyilvántartási szám | Sütik nélkül nem kell sütitájékoztató |

Megszólítás: az, ami az adatlapon áll (tegező vagy magázó), **az egész oldalon csak egyféle.** A magyar vállalkozások oldalai általában magázva szólnak az ügyfélhez („Kérjen árajánlatot”), hacsak az adatlap mást nem ír.

## 3. lépés · Megnézni és javítani

1. Futtasd: `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Addig javítsd, amíg azt nem mondja: RENDBEN.
2. Mutasd meg a tulajdonosnak minden blokk szövegét, B1-től B9-ig számozva (nem a HTML-t). Ha tudsz képet csinálni az oldalról telefonszélességben (390 px), még jobb: blokkonként egy képet.
3. A visszajelzés számmal jön („a B2 legyen rövidebb”). Javítsd, futtasd újra az ellenőrzőt, és csak azt mutasd meg, ami változott.

## 4. lépés · Az ellenőr, aki nem ő írta

Közzététel előtt indítsd el a `revisor-de-landing` alügynököt a HTML-lel, az adatlappal és az `evaluar-landing` szempontlistájával. Csak **RENDBEN** esetén mehet ki az oldal. Ha azt mondja, NINCS RENDBEN, javítasz, és az egészet újra lefuttatod.

## 5. lépés · Közzététel

Magyarázd el 4 sorban a `landing/publicar.md` 1. lehetőségét (Netlify Drop), vagy a 2.-at, ha már használ GitHubot. **A közzététel a tulajdonos dolga** (ő húzza be a mappát), kivéve, ha megkér, hogy te csináld meg a commitot a GitHub Pages tárolójában, és ehhez kifejezetten rábólint.

## Módosítások és fordítások

- „Írd át X-et” → csak azt szerkeszd, futtasd az ellenőrzőt, és szólj, hogy húzza be újra a mappát. Az előző változatot mentsd el ide: `archivo/landing-AAAA-MM-DD.html` (ÉÉÉÉ-HH-NN, a dátum).
- „Fordítsd le [nyelvre]” → másold ide: `trabajos/landing/<idioma>/index.html`, fordíts le **mindent** (a `<title>`-t, a WhatsApp előre kitöltött szövegét és a kérdéseket is), igazítsd a pénznemet és a kifejezéseket, és az eredményt futtasd át a `traductor-nativo` alügynökön. Az eredeti szövegből egy szó se maradjon látható.
- „Miért nem írnak nekem?” → mielőtt újracsinálnád az oldalt, nézd meg, nem máshol van-e a gond: jönnek-e egyáltalán látogatók? Érthető az ajánlat? Piaci az ár? Adatok nélkül átírni az oldalt elvesztegetett idő. Egyszerre csak egy dolgot javasolj kipróbálni.

## Amit nem csinál

- Nem talál ki véleményeket, számokat vagy sürgetést. Nem ír be árat, ami nincs az adatlapon. Magától nem tesz közzé semmit. Nem tesz be követőkódot vagy statisztikát, ha nem kérik.
