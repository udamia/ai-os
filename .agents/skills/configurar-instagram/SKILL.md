---
name: configurar-instagram
description: Összekapcsolja a szakmai Instagram-fiókot a Meta hivatalos API-ján keresztül, és fotókat, körhintás bejegyzéseket (carousel) meg reeleket tesz közzé, miután megmutatta, hogyan fognak kinézni, a heti tervvel együtt. Azt az utat is megmutatja, amelyhez semmit nem kell összekapcsolni: a Meta Business Suite-ot. Csak akkor indul el, ha valaki beírja a /configurar-instagram parancsot (Codexben: $configurar-instagram). Ha egy beszélgetésben csak szóba kerül az Instagram, attól nem indul el.
disable-model-invocation: true
---

# Az Instagramod, az asszisztenseddel

A végén a felhasználó annyit mond: „tedd fel a mai munka fotóját”, megnézi, hogyan fog kinézni, és ha rábólint, már kint is van a fiókján.

**Így dolgozol:** üzenetenként egy lépés, és mindig megvárod, hogy azt írja: „kész”. Először futtasd ezt: `python instagram/publicar.py --revisar` (Macen `python3`). Ha már össze van kapcsolva, ugorj egyből a „Közzététel” részhez.

Mondd el neki egy-egy mondatban mindkét utat, aztán azzal folytasd, amelyiket választja:
- **A Meta Business Suite-tal:** te elkészíted a bejegyzést, ő pedig feltölti, vagy beállítja napra és órára. Pár perc az egész.
- **Összekapcsolva:** te elkészíted, megmutatod neki, és ha rábólint, te teszed fel. Egyszer kell rászánni egy kis időt.

## A Meta Business Suite-tal

1. A számítógépén lépjen be a https://business.facebook.com oldalra a vállalkozása Facebook- vagy Instagram-fiókjával.
2. Te a `trabajos/instagram/` mappába teszed a fotókat és a szöveget, másolásra készen (`contenido-organico` Skill).
3. **Tervező > Bejegyzés létrehozása** (**Planner > Create post**): kiválasztja az Instagramot, feltölti a fotókat, beilleszti a szöveget, és a **Közzététel** (Publish) vagy az **Ütemezés** (Schedule) gombot választja, napot és órát megadva.

## Összekapcsolva

### 1. lépés · A fiókja
Az Instagramban: **Beállítások > Fióktípus és eszközök > Váltás szakmai fiókra** (Vállalkozás vagy Alkotó, ingyenes). A fiók legyen **nyilvános**.

### 2. lépés · A Meta-alkalmazása
Ha még nincs neki, menjetek végig a `/configurar-meta` lépésein az Instagramos résszel együtt, aztán gyertek vissza ide. Ahhoz, hogy a saját fiókjára posztoljon, ez az alkalmazás elég, a Meta jóváhagyására nincs szükség.

### 3. lépés · A kulcs
1. A https://developers.facebook.com/apps oldalon: az alkalmazása > **Instagram > API setup with Instagram login** > **Generate token** a fiókja mellett > bejelentkezik > elfogadja az engedélyeket > kimásolja a kulcsot.
2. Futtasd ezt: `python instagram/publicar.py --abrir-llave`. Megnyílik egy ablak, ő beilleszti a kulcsot, és megnyomja az Entert. A kulcs a saját gépén marad, csak az övé. Innentől minden közzétételnél magától megújul. Ha két hónapig nem tesz fel semmit, ugyanezzel a lépéssel kér egy újat.
3. A `python instagram/publicar.py --revisar` kiírja a fiókja nevét.

Ha a kulcs megjelenik a csevegésben, kérjen egy újat. Így az érvényes kulcs csak nála lesz meg.

## Közzététel (mindig ebben a sorrendben)

1. Írd meg a szöveget a `contenido-organico` Skill-lel, az adatlapon szereplő hangnemben, és mentsd el ide: `trabajos/instagram/texto.txt`.
2. A fotók: elsősorban a sajátjai. Álló, 1080 × 1350-es vagy négyzetes, 1080 × 1080-as méretben. Ha egy képet vagy videót mesterséges intelligenciával készítettetek, add hozzá a `--ia` kapcsolót: az Instagram ezt jelzi a bejegyzésen.
3. `python instagram/publicar.py preparar <fotó vagy fotók vagy videó> --texto trabajos/instagram/texto.txt`. Megnyílik az előnézet.
4. Kérdezd meg: „Így tegyem fel?” Ha változtatna valamin, javítsd, és készítsd elő újra.
5. **Csak akkor, ha erre az előnézetre igent mondott:** `python instagram/publicar.py publicar "<mappa>" --ok <kód>`. Egy igen csak arra az egy bejegyzésre érvényes. Ha utána bármi változott, a program kéri, hogy nézze meg újra.
6. Küldd el neki a linket. Az első alkalommal nézze meg egy másik telefonról a profilját, és győződjön meg róla, hogy a bejegyzés kint van.

Az első alkalomra ott az `ensayar "<mappa>"`: mindent elküld az Instagramnak, és pont a közzététel előtt megáll.

## A heti terv

„Készítsd el a heti tartalmat”: a `contenido-organico` Skill kitölti a `plantillas/contenido-semanal.md` sablont a `trabajos/contenido/` mappában. A reggeli összefoglaló minden nap hozhatja a napi bejegyzést: megmutatod neki, és ha rábólint, mehet. A közzétett bejegyzések a `trabajos/instagram/registro.csv` fájlba kerülnek.

## Üzenetek és hozzászólások

A válaszokat a `comentarios-y-dms` Skill írja meg. Ha azt szeretné, hogy az Instagram és a Messenger magától válaszoljon az első üzenetre: **Meta Business Suite > Beérkezett üzenetek > Automatizálások** (hivatalos útmutató: https://www.facebook.com/business/help/318238182723007).

A közzététel hivatalos útmutatója: https://developers.facebook.com/documentation/instagram-platform/content-publishing
