---
name: memoria-y-skills
description: Ez tanítja meg, hogyan kell megírni minden mást. Mi kerül a memóriába és mi nem (és mi kerül az AGENTS.md-be, a contexto/ mappába, egy Skillbe, egy estado.md-be vagy a decisiones/ mappába), hogyan írunk és frissítünk egy tanulságot, hogyan gyomlálunk (ismétlődő, lejárt, egymásnak ellentmondó tanulságok), az estado.md egy hosszú munka folytatásához, és hogyan írunk új Skillt (fejléc, kiváltó mondatok, lépések, megállók, verzió). Használd, amikor ilyesmit mondanak: „jegyezd meg ezt”, „ne felejtsd el, hogy”, „ez egy szabály”, „tisztítsd ki a memóriát”, „csináld meg a Skillt X-hez”, „legyen ebből Skill”, „hogyan folytatom X-et”, és mielőtt bármilyen SKILL.md-t létrehozol vagy szerkesztesz.
---

# Memória és Skillek

Amit megtanultunk, az ne vesszen el, egyetlen helyen legyen, és minden munkamenet ugyanúgy megtalálja és alkalmazza.

## 1 · Mi hova kerül (mielőtt írsz, válaszd ki a helyét)

| Mi ez | Hova kerül |
|---|---|
| A tulajdonos javítása vagy kérése, ami sok feladatra érvényes | `memoria/lecciones.md` (`aprender` Skill) |
| Egy tény a vállalkozásról (ár, nyitvatartás, szabály, eszköz) | `contexto/ficha-del-negocio.md` vagy a `contexto/` megfelelő oldala |
| Ki a tulajdonos, hogyan dolgozik, milyen válaszokat szeretne | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Olyan utasítás, aminek minden munkamenetben mindig betöltve kell lennie | `AGENTS.md` (a `CLAUDE.md` beolvassa). A tulajdonos jóváhagyásával |
| Valaminek a hosszú részletei (árlista, eljárás, kézikönyv) | `referencias/` |
| Egy elejétől a végéig tartó feladat elvégzésének tudása | **Egy Skill** (4. rész) |
| Egy hosszú munka állása | `trabajos/<trabajo>/estado.md` (3. rész) |
| Egy fontos döntés | `decisiones/registro.md`, a végére, soha nem töröljük |
| A nyitott teendők | `clientes-privado/tareas.md` |

**Soha nem kerül a memóriába és a `contexto/` mappába:** az ügyfelek adatai (ezek a `clientes-privado/` mappába mennek, ami nem kerül fel sehova), jelszavak és kulcsok (ezek a `.env` fájlba mennek), ami a fájlokból kiolvasható, és a napi számok.

**Mikor mentünk:** amikor a tulajdonos kijavít valamit, megerősít egy szabályt, vagy azt mondja, „ne felejtsd el”, és amikor felbukkan egy tartós tény, amire a következő munkamenetnek szüksége lesz, de magától nem jönne rá. Nem minden apróság miatt.

## 2 · A három módszer (hogy a második agy ne romoljon el)

| Módszer | Mi ez | Hogyan csináljuk itt |
|---|---|---|
| **Rendrakás** | Minden munkamenet végén az új dolgok dátummal és forrással a helyükre kerülnek | `ordenar` Skill |
| **Tanulás** | Minden hibából tanulság lesz, figyelmeztetéssel együtt: „mielőtt ezt csinálod, olvasd el ezt” | `aprender` Skill; ha egy folyamathoz tartozik, akkor a folyamat Skilljébe is |
| **Gyomlálás** | Rendszeres átnézés, ami kiveszi a régit, összevonja az ismétlődőt, és megjelöli az ellentmondásokat | Ez a Skill, 5. rész, havonta egyszer |

## 3 · Az estado.md egy hosszú munka folytatásához

Az újrainduló asszisztens nem látja a korábbi beszélgetést. Minden munka, ami egynél több munkamenetig tart, kap egy `trabajos/<trabajo>/estado.md` fájlt, három résszel:

1. **Szakaszok táblázata** jelzőlámpával és dátummal (🟢 hecho (kész) · 🟡 a tulajdonosra vár · 🔴 elakadt · ⚪ még nem kezdődött el · ⏸️ szándékosan szünetel).
2. **Érvényes döntések, legfeljebb 15 sor:** név, terjedelem, mi van jóváhagyva. Az új felülírja a régit. Csak ezt kell elolvasni a folytatáshoz.
3. **Napló:** minden eseményhez egy sor, dátummal, időponttal és forrással („03. 15. 10:40 (a tulajdonos, chaten): borító jóváhagyva, B változat”).

Akkor írjuk, amikor egy megálló megnyílik vagy lezárul, amikor választunk valamit, és amikor egy szakasz befejeződik. Ami el lett vetve, az a `descartados/` mappába kerül. „Folytassuk X-et” = olvasd el az `estado.md`-t, és küldd el a kártyát: mi van kész, melyik megálló nyitott, és mire van szükség.

**A különbség:** a memória azt őrzi, hogyan dolgozunk; az `estado.md` azt, hol tart ez a munka.

## 4 · Hogyan írunk Skillt

### Előtte
1. Van már hasonló? (`ls .claude/skills/`). Ha van, azt fejlesztjük tovább.
2. Gyűjtsd össze a forrásokat: a témához tartozó tanulságokat, a szomszédos Skilleket, a meglévő scripteket, és amit a valódi munkák `estado.md` fájljai mondanak.
3. Húzd meg a határt a szomszédokkal: mit csinál ez a Skill, és mit hagy a többire. Ha egy lépést már lefed egy másik, azt meghívjuk, nem másoljuk.

### A mappa és a fejléc
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. A saját scriptek a mappán belül a `scripts/` mappába kerülnek; ha többen is használják, a `herramientas/` mappába.

```
---
name: <igual a la carpeta>
description: <mit csinál, egy-két mondatban>. Használd, amikor ilyesmit mondanak: „<szó szerinti mondat>”, „<másik>”, <helyzet mondat nélkül>.
---
```

**A `description` dönti el, hogy a Skill elindul-e:** benne vannak a mondatok úgy, ahogy a tulajdonos mondja, idézőjelben, és a helyzetek is. Legfeljebb 1024 karakter.

### A törzs
1. **Mikor használjuk és mikor nem** (és melyik Skill jön ilyenkor helyette).
2. **Mi az eredmény, és mikor van kész.**
3. **Lépések** számozva: mit olvasunk el, mit futtatunk (pontos parancs), mi lesz az eredmény. **A 🛑 megállók kóddal:** mit mutatunk, mit válaszol a tulajdonos, ki dönt.
4. **Szabályok és ellenőrzőlista**, amit pontról pontra kipipálunk. Az `AGENTS.md` szigorú szabályait egy Skill sem lazíthatja.
5. **Fejlesztés:** verziók és javítások, mindegyik egy sorban.

Ha telefonról, chaten használják: rövid formátum, soronként egy adat, számozott lehetőségek.

### Ha kész
1. Ha van script: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (a másolat a Codexnek).
3. `python herramientas/revisar_repo.py`.
4. Egy sor az `AGENTS.md`-be, ha a tulajdonosnak tudnia kell, hogy létezik (az ő jóváhagyásával).

### Verziók
- **0.1 piszkozat:** a források alapján megírva, a tulajdonos javítása nélkül.
- **0.x kipróbált:** a tulajdonos kért egy próbát („mondd el, hogyan csinálnád, de ne csinálj semmit”), és javított rajta.
- **1.0:** egy valódi kérésnél lefutott, és jól sikerült.

## 5 · A gyomlálás (havonta egyszer, 20 perc)

Nézd át a `memoria/lecciones.md` fájlt, az `AGENTS.md`-t, a `contexto/` mappát és a Skilleket, és keresd ezeket:

| Amit találsz | Amit javasolsz |
|---|---|
| Két tanulság ugyanazt mondja | Összevonás a teljesebbe; a másikat megjelöljük: „összevonva: L<n>” |
| Egy tanulság lejárt (volt záró dátuma) | „LEJÁRT: <dátum>”, és átkerül az Archívum részbe |
| Kettő ellentmond egymásnak | Mindkettőbe beírjuk („ütközik ezzel: L<n>, érvényes: …”); a tulajdonos újabb kérése dönt; ha nem egyértelmű, megkérdezzük |
| Egy tanulságot már egy script vagy Skill betartat | Átkerül a „Már automatikus” részbe, azzal együtt, ami betartatja |
| Egy Skillt 60 napja nem használtak | Jelölt az `archivo/` mappába (nem töröljük) |
| Egy hivatkozott útvonal nem létezik | Kijavítjuk vagy kivesszük |
| Egy háttéranyaghoz 60 napnál régebben nem nyúltak | Javasoljuk az `entrevistame` Skillt erről a témáról |

Minden találat egy külön javaslat, saját számmal, egyenként, a tulajdonos jóváhagyásával. Semmit sem egyszerre. Az archiválás nem törlés: átkerül az `archivo/memoria/<fecha>/` mappába.

**Azt számold, amit mérni lehet, ne a megérzést:** előtte és utána hány élő tanulság van, hány ismétlődő, hány hibás útvonal. Ez a `trabajos/revisiones/poda-<fecha>.md` fájlba kerül.

## 6 · Próbák (így tanítunk be egy Skillt)

1. A tulajdonos kér valami konkrétat: „próba: készíts árajánlatot egy konyhafelújításra”.
2. Az asszisztens lépésről lépésre elmondja, hogyan csinálná, **de nem csinál semmit:** mit olvasna el, mit kérdezne (csak azt, amire magától nem jön rá), melyik megálló jön először, mennyi ideig tart.
3. A tulajdonos javít. Minden javítás bekerül a Skillbe (a „Fejlesztés” részbe), és ha más feladatokra is érvényes, egy tanulságba is.
4. Valódi kérés: használjuk, és feljegyezzük, mit kellett javítani.
5. Ütemezett feladat csak akkor legyen belőle, ha kérik, és ha a Skill már ki van próbálva.
