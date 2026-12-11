# Az értékesítési oldalad, egy délután alatt elkészítve, AI-val

Egyetlen oldal, ami elmondja, mivel foglalkozol, kinek, miért bízhatnak benned, és hogyan érnek el. Programozás nélkül: az asszisztensed kitölti az adatlapod alapján, te megnézed a telefonodon, és ingyen közzéteszed egy mappa áthúzásával.

## Mi van itt

| Fájl | Mi ez |
|---|---|
| `plantilla.html` | Az üres oldal, a bevált értékesítési felépítéssel: ígéret, probléma, megoldás, bizonyíték, ajánlat, garancia, gomb. Az asszisztens kicseréli a `{{campos}}` mezőket |
| `publicar.md` | Hogyan teheted fel ingyen, lépésről lépésre, három lehetőséggel |
| `../herramientas/revisar_landing.py` | Az ellenőrzés közzététel előtt: ne maradjon kitöltetlen mező, a gombok vigyenek valahová, és a WhatsApp-szám jól legyen beírva |

## A 4 lépés

### 1 · Kérd meg rá (10 perc)

Az asszisztensednek: **„Készítsd el az értékesítési oldalamat”** (Skill `landing-de-venta`). Feltesz 5 kérdést (kihez szólsz, milyen problémát oldasz meg neki, melyik fő szolgáltatásodat szeretnéd eladni, milyen bizonyítékod van, milyen garanciát vállalsz), és megírja az oldalt a `trabajos/landing/index.html` fájlba, az adatlapod adataival.

### 2 · Nézd meg a telefonodon (10 perc)

Az asszisztens minden részről készít neked képernyőképet. Ha „élőben” is látni szeretnéd: nyisd meg a `trabajos/landing/index.html` fájlt dupla kattintással a számítógépen, vagy tedd fel piszkozatként (a 4. lépés a Netlify Drop-pal 1 perc), és nyisd meg a telefonodon. Szinte minden ügyfeled telefonon fogja nézni, ezért ott ítéld meg.

Mondd meg neki, mit változtasson, a blokk számával: „B2 legyen rövidebb”, „B5-ből vedd ki a második véleményt”. Ismételd, amíg tetszik.

### 3 · Nézze át valaki, aki nem ő írta (5 perc)

„Futtasd le az ellenőrzést az oldalon” → a `revisor-de-landing` alügynök lefuttatja a `herramientas/revisar_landing.py` programot, és józan ésszel is átnézi: világos-e az ígéret, nincs-e benne kitalált dolog, csak egy cselekvésre hívó gomb van-e, és csak az adatlapon szereplő árak vannak-e benne. RENDBEN vagy NINCS RENDBEN választ ad, a hibák listájával. Csak RENDBEN esetén megy ki az oldal.

### 4 · Tedd közzé ingyen (10 perc)

`publicar.md`. A legegyszerűbb: **Netlify Drop**, áthúzod a mappát, és egy perc alatt lesz egy nyilvános, lakattal védett (https) címed. Később, ha szeretnéd, saját domaint is kaphat.

## Mi van az oldalon és mi nincs

**Van rajta:** egy cím, ami valami konkrétat ígér; a probléma, amit megoldasz, az ügyfeleid saját szavaival; hogyan oldod meg 3 lépésben; bizonyíték (valódi vélemények engedéllyel, elkészült munkák, hány éve csinálod, hány ügyfeled volt, ha ez igaz); az ajánlat (mit tartalmaz, mennyitől indul, vagy „ingyenes árajánlat”); a garancia vagy a vállalásod; gyakori kérdések az adatlapodról és **egy gomb a WhatsAppodra**, fent, középen és a végén is.

**Nincs rajta:** hamis számlálók, „már csak 3 hely maradt”, kitalált vélemények, olyan médiák logói, ahol nem szerepeltél, az adatlapon nem szereplő árak, olyan eredmények ígérete, amiket nem tudsz teljesíteni. Ha még nincsenek véleményeid, a rész címe „Akik már dolgoztak velem, ezt mondják”, helyet hagy az első háromnak, és addig rejtve marad.

## A lépésekhez tartozó videók (később készülnek)

- 📹 **„Kérd meg az oldaladat”** (45 mp): a beszélgetés az asszisztenssel, az 5 kérdés, a fájl, ami megjelenik. *[helykitöltő]*
- 📹 **„Nézd meg és javítsd blokkonként”** (45 mp): a HTML megnyitása, a nézet telefonon, „B3 legyen rövidebb”. *[helykitöltő]*
- 📹 **„Tedd közzé egy perc alatt”** (60 mp): Netlify Drop, a mappa áthúzása, a link, kipróbálás telefonon. *[helykitöltő]*
- 📹 **„Saját domain”** (60 mp): a domain megvásárlása, a két DNS-bejegyzés, várakozás. *[helykitöltő]*

## Ha már működik

- Minden változtatásnál: „írd át X árát az oldalon” → az asszisztens átírja a HTML-t, lefuttatja az ellenőrzést, és szól, hogy húzd át újra a mappát (vagy magától megcsinálja, ha GitHub Pages-t használsz a tárolóval).
- Hogy lásd, megéri-e: hányan írtak WhatsAppon azzal, hogy „láttam az oldaladat”. Írd be őket a `clientes-privado/seguimiento.csv` fájlba „landing” megjegyzéssel. Egy hónap múlva kérdezd meg: „hányan jöttek az oldalról?”.
- Hirdetések: egy ilyen oldalra van szükséged, ha fizetett hirdetést szeretnél. Mielőtt hirdetnél, kérd meg az asszisztenst: „nézd át az oldalt hirdetésekhez” (Skill `evaluar-landing`). Megnézi, mit utasítanak el a hirdetési felületek.
