---
name: mejorar-una-tarea
description: Kiválasztja a hét feladatát, amitől érdemes megszabadulni, és olyasmivé alakítja, amit az asszisztens elvégez (sablon, Skill, automatikus emlékeztető). Egyszerre csak egyet, és mielőtt magára hagyod, egy hétig kézzel próbáljátok. Akkor használd, ha azt mondják: „mit automatizáljak most?”, „ezt minden héten kézzel csinálom”, „javítsd fel ezt a feladatot”, „mit tanítsak meg az asszisztensnek a héten”, pénteken, vagy ha az aprender már harmadszor jelölte meg ugyanazt a tanulságot.
---

# Egy feladat feljavítása: a hét feladata

Hetente egy, és az legyen kész. Nem egy tízpontos terv, hanem egy feladat, amit pénteken már nem te csinálsz. Egy hónap után az asszisztens tényleg hasznos lesz, és magadtól is látni fogod, mi jöhet utána.

## Mikor

- Péntek délután, 20 perc: kiválasztod a jövő heti feladatot.
- Amikor a hét közepén egy feladat nagyon „szúrja a szemed”.
- Amikor az `aprender` harmadszor jelöli meg ugyanazt a tanulságot: az már nem tanulság, hanem valami, amit meg kell csinálni.

## Amit elolvas, mielőtt kérdez

`contexto/prioridades.md`, `contexto/sobre-mi.md` (ami a legnehezebben megy), `decisiones/registro.md` (mi készült már el, mit vetettetek el), `memoria/lecciones.md`, a meglévő Skillek és a `trabajos/` az elmúlt 14 napból (ott látszik, mit kértél többször kézzel).

## 1 · A jelölt megtalálása: három fiók

Ahelyett, hogy arról beszélnétek, „mit automatizáljunk”, három kérdéssel nézitek végig a hetet, ebben a sorrendben:

1. **Az ismétlődés fiókja:** „Mit írtál meg vagy magyaráztál el a héten több embernek is szinte ugyanazokkal a szavakkal?” (üzenetek, árajánlatok, útbaigazítás, az örök „küldöm az adatokat”).
2. **A halogatás fiókja:** „Mi maradt el vagy készült el későn, mert nem jutott rá időd?” (pénzt beszedni, válaszolni, véleményt kérni, kitölteni a táblázatot).
3. **Az ijedségek fiókja:** „Mi csúszott ki a kezedből vagy ment félre a héten?” (meg nem erősített időpont, egy határidő, egy régi ár).

Ami két fiókban is ott van, az a jelölt. Ha mind a háromban, azon nincs mit vitatkozni.

Eredmény: legfeljebb 3 jelölt, mindegyik egy sorban, mellette a fiók, amibe került. „Melyik legyen a héten?”

## 2 · Az utasítások lapja

Mielőtt bármi elkészülne, a tulajdonos elmagyarázza a feladatot az asszisztensnek, **úgy, ahogy egy holnap kezdő új kollégának mondaná el**. Az asszisztens a válaszokból egy rövid lapot ír:

- **Akkor indul, amikor:** mi indítja el (jön egy üzenet, hétfő van, lejár valami, befejeződik egy munka).
- **Szüksége van:** honnan jönnek az adatok (az adatlap, egy táblázat, egy e-mail, amit az ügyfél küld).
- **Mit csinál:** a lépések, ahogy te csinálod, azokkal együtt, amik neked magától értetődőek.
- **Mit ad le:** mi lesz az eredmény, és hova kerül (piszkozat, egy sor a táblázatban, egy értesítés).
- **Amiről csak te döntesz:** az a pont, ahol nem akarod, hogy más döntsön (jóváhagyás, aláírás, listán kívüli ár).
- **Honnan tudod, hogy jól sikerült:** az a részlet, amiből látod.

Ha a tulajdonos a „Mit csinál” részt nem tudja kitölteni 8-nál kevesebb világos lépésben, a feladat még nem adható át: felkerül a „majd nyugodtabban átnézni” listára, és másik jelöltet választotok. Ez nem kudarc, hanem hasznos információ.

## 3 · Mi legyen a feladattal?

A kitöltött lap után a három közül egy, ebben a sorrendben:

| Döntés | Mikor | Mi történik |
|---|---|---|
| **Elhagyjuk** | Senkinek sem tűnik fel, ha elmarad, vagy csak „mert mindig így csináltuk” | Nem csinálod többé. Bekerül a `decisiones/registro.md` fájlba. Ez a lehető legjobb eredmény |
| **Lerövidítjük** | Szükség van rá, de a lépések fele másolás, keresgélés vagy tisztázás | Ezeket a lépéseket az asszisztens viszi; a döntés a tulajdonosé marad. Ez a leggyakoribb eset |
| **Marad** | Tisztán a te ítélőképességeden múlik, vagy épp ezt értékeli benned személyesen az ügyfél | Nem nyúlunk hozzá. Feljegyezzük, hogy ne javasoljuk újra |

## 4 · Mennyit csinál egyedül: három fokozat

Amit „lerövidítünk”, azzal az asszisztens a legalacsonyabb fokozatban kezd, és csak akkor lép feljebb, ha egy hét hibátlanul ment.

| Fokozat | Hogyan működik | Akkor lép a következőre, amikor |
|---|---|---|
| **Melletted** | Minden alkalommal te kéred, és minden eredményt megnézel | Öt egymást követő futás, amiben semmit sem kellett javítani |
| **Piszkozatot hagy neked** | Kérés nélkül elvégzi (vagy egy ütemezett feladattal), és jóváhagyásra otthagyja az eredményt | Két hét, amikor szinte mindent módosítás nélkül jóváhagytál |
| **Csak a furcsát jelzi** | Elvégzi és elmenti; csak azt mutatja meg, ami kilóg a szokásosból | Soha olyasminél, ami küld, pénzt szed be, közzétesz vagy töröl: ahhoz mindig kell a te rábólintásod |

Ami pénzt, ügyfeleket vagy nyilvános dolgot érint, az nem megy a második fokozatnál feljebb. Pont.

## 5 · A legkisebb, ami már működik

A lapot megoldó legkisebb dolgot készítitek el, ebben a sorrendben, és megálltok az elsőnél, ami elég:

1. **Egy sablon** a `plantillas/` mappában, amit az asszisztens kitölt, amikor kéred.
2. **Egy Skill** a lap lépéseivel (`memoria-y-skills`, 4. rész), hogy minden munkamenetben ugyanúgy menjen.
3. **Egy emlékeztető vagy ütemezett feladat** (`tareas-programadas/`), de csak ha a Skill egy hétig kézzel jól működött.
4. **Egy kis szkript** a `herramientas/` mappában, ha a másolós, tisztázós rész mindig ugyanaz.

Az elkészült fájl tetejére egy sor kerül: „Próbahét: [dátum]-tól. Kézzel futtatjuk, és minden eredményt elolvasunk [dátum + 7]-ig”. Addig nem lesz ütemezve, és nem lép feljebb fokozatot.

## 6 · A következő péntek

Mielőtt kiválasztod a következő feladatot, a múlt hetit lemérjük a lap utolsó sorával („honnan tudod, hogy jól sikerült”) és egy egyszerű adattal: hányszor futott, hányszor kellett javítani, mennyi időt adott vissza neked. Három lehetséges eredmény: feljebb lép egy fokozatot, még egy hétig marad így, vagy visszamegyünk a laphoz, mert valami hiányzott.

## Amit minden alkalommal maga után hagy

- Egy bejegyzés a `decisiones/registro.md` fájlban: a feladat, a döntés, a fokozat és a próbahét dátuma.
- Ami elkészült (sablon, Skill, feladat vagy szkript), a próbahetes sorral.
- Egy 6 soros összegzés: melyik feladat, melyik fiók, mi készült, hogyan mérjük, mikor nézzük át.

## Szabályok

- Hetente egy feladat. A második megvárja a következő pénteket.
- Inkább elhagyjuk, mint lerövidítjük; inkább lerövidítjük, mint valami újat építünk.
- Semmi, ami küld, pénzt szed be, közzétesz vagy töröl, nem lép a „piszkozatot hagy neked” fokozatnál feljebb.
- Ha az utasítások lapját nem lehet megírni, a feladatot még nem adjuk át.
- Csak a `decisiones/registro.md` fájlhoz és ahhoz nyúlunk, ami elkészül.
