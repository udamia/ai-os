---
name: guiones-y-copys
description: Rövid videók forgatókönyvét írja meg (hirdetések, reelek) legfeljebb 10 másodperces szakaszokban, és a hirdetés szövegeit is (fő szöveg, cím, leírás). Egy már bevált szögből indul, és a vásárlók saját szavait használja. Akkor használd, ha ilyet kérnek: „írd meg a forgatókönyvet”, „írd meg a hirdetésszövegeket”, „a hirdetés szövege”, „5 szöveg ehhez: X”, „új horgok”, „írd át ezt a forgatókönyvet [megszólításra vagy változatra]”, „nézd át ezt a forgatókönyvet”. Mindent a trabajos/ mappába tesz, és az árat soha nem írja bele a videóba.
---

# Forgatókönyvek és hirdetésszövegek

Az a videó ad el, amelyik rövid, úgy beszél, ahogy az emberek, és megmutatja a változást. Ez a Skill megírja a forgatókönyvet szakaszokra bontva, a feliratokat és a hirdetés szövegét. A szöget nem itt találjuk ki: a `brief-angulo-oferta` adja meg (vagy az a hirdetés, amelyik már most is elad neked).

## Mit kérhetsz

| Kód | Kérés | Eredmény |
|---|---|---|
| G1 | Egy sorozat forgatókönyvei (3–5 videó) | `trabajos/<producto>/guiones.md`, videónként egy táblázat |
| G2 | Új anyagok hirdetésszövege | szöveg, cím és leírás, beillesztésre készen |
| G3 | Forgatókönyv vagy szöveg átírása más megszólításra vagy változatra | az új változat, amit a `traductor-nativo` átnézett |
| G4 | Valaki más forgatókönyvének átnézése | az ellenőrzőlista azzal, ami nem jó |

## Amiből nem engedünk

1. **Minden termék a saját nyertesét másolja.** Ha van már videód, amelyik eladott, annak a felépítése a minta, nem valami általános sablon. „Ne rám hallgass: arra hallgass, ami elad.”
2. **Bevált szög és formátum**, és egy sorozaton belül egyik videó sem ismétli a másikat. Ha csak a horgot cseréled ki, az még nem új videó.
3. **Ár nélkül**: se a hangban, se a feliratokon, se a hirdetés szövegében. Az ár az oldalon van.
4. **Pontos felhívás a végén, és utána semmi:** „Koppints a lenti gombra, és [ami történik]” (magázva: „Koppintson”). Ha marad idő, a videós MI saját mondatokkal tölti ki: a forgatókönyv ott véget ér.
5. **Egy anyagon belül egyféle megszólítás:** tegező, magázó vagy személytelen. Soha nem keverve.
6. **Semmi kitaláció:** nincsenek kitalált bevételi számok, visszaszámlálók, „ezrek” ha ez nem igaz. Amit a forgatókönyv megemlít (egy funkciót, egy oldalt, egy eredményt), annak léteznie kell a termékben.
7. **Ne állíts semmit a néző helyzetéről** („te, aki eladósodtál”): a platformok ezt elutasítják. A gondot általánosan mondd el, harmadik személyben, vagy a szereplő saját szájából.
8. **Pozitív hangulat:** „minden forintra odafigyelve”, soha sértés vagy megalázás.

## G1 · Forgatókönyv szakaszokra bontva

### 1. lépés · Olvasd el a mintát

- A termék nyertes videóját (leirat a `transcribir-video` segítségével, fontos képkockák), vagy ha nincs ilyen, a konkurencia 3 nyertesét, amelyik a legrégebben fut hirdetésként.
- A briefet és a vásárlók szavait (`brief-angulo-oferta`): a horog és az ellenvetés egy [V] jelű mondatból jön, szinte szó szerint.
- A terméket: mindent ellenőrzünk, amit megemlítünk.

### 2. lépés · A méretek

- **Legfeljebb 10 másodperces szakaszok** (ennyit készít a videós MI egy felvételben): **szakaszonként 28–31 szó** természetes beszédben; tömörebb beszédű változatnál legfeljebb 23. Ha kevesebb, a MI kitölti; ha több, darabosan beszél.
- Összesen: 90–120 szó, 25–35 másodperc alatt. Egy 10 másodperces videó is elad.
- **A kimondott szövegben betűvel írd a számokat** („hatvankét éves”), a feliratban számjeggyel.
- **Szakaszonként egész mondatok:** ott vágj, ahol valaki magától szünetet tartana, ne 5 szavanként.

### 3. lépés · A felépítés (ha nincs saját minta)

Az öt, ami a legtöbbször előfordul az eladó videókban; ezzel nevezd el a sort a sorozatban:

| Minta | Felépítés |
|---|---|
| **Vélemény foglalkozással** | „X vagyok, [foglalkozás]” → ajánlás → 2–3 konkrét feladat, amit megoldott → ellenvetés („olyanok, mint én, akik nem értenek a gépekhez”) → milyen könnyű → felhívás |
| **Igazságtalan különbség** | Két ember, ugyanaz a gond, az egyiknek egy délután, a másiknak 10 perc → mit használ a második → felhívás |
| **Visszatartó hiedelem** | „Azt hittem, ez nem nekem való” → a nap, amikor kipróbálta → eredmény → felhívás |
| **Drága hiba** | Mi történik, ha rosszul csinálják (általánosan) → nem a te hibád volt → hogyan kerülhető el → felhívás |
| **Előbb az érték** | Egy teljes, hasznos tanács 15 mp-ben → „ez egy a 40 dolog közül, amit tartalmaz…” → felhívás |

Az eladó videókban általában három dolog szerepel: a tudás miatti ellenvetés lebontása („úgy, hogy semmihez nem értesz, csak követed a lépéseket”), a változás és a módszer (nem a funkciók listája), és első személyű vagy közvetlen hang, soha nem céges („cégünk kínálatában…” nem jó).

### 4. lépés · Megírás

Minden videó táblázata:

```
## <PRODUCTO · ángulo · formato · registro>
Ángulo: <una línea> · Sale de: <ganador propio / competidor / voz del cliente> · Voz: <edad, sexo, tono, acento>

| Tramo | Dura | Dice (texto exacto) | Palabras | Cartel arriba | Se ve |
|---|---|---|---|---|---|
| T1 gancho | 10 s | ... | 29 | ... | persona selfie |
| T2 | 10 s | ... | 30 | ... | producto + persona chica |
| T3 cierre | 10 s | ... Koppints a lenti gombra, és töltsd le. | 28 | KOPPINTS A LENTI GOMBRA 👇 | persona |

Citado del producto: <qué> → <dónde está>
```

- **A horog (0–3 mp)** megállítja az ujjat: egy [V] mondat a vásárlók szavaiból, egy konkrét állítás, egy szemmel látható különbség. Az első 3 másodpercben se logó, se bemutatkozás.
- **A „Cartel arriba” oszlopba csak az a szöveg kerül, ami szó szerint megjelenik.** A méret vagy a kiemelés a „Se ve” oszlopba megy (ha azt írod, hogy „ÓRIÁSI” a méret jelzésére, a MI ki is rajzolja).
- **Elmentél a célközönség mellett**, ha előkerül a „vállalkozó”, a „skálázás” vagy a „pénzügyi szabadság” egy olyan terméknél, amelyiknek a közönsége nem így beszél.
- Ugyanannak a videónak minden szakaszában ugyanaz a hang és ugyanaz a szereplő leírása.

### 5. lépés · Ellenőrzés átadás előtt

A végén lévő ellenőrzőlista, videónként egyszer. Amit nem sikerült megírni, azt okkal együtt jelezd; ne vesszen el szó nélkül.

## G2 · A hirdetés szövege

- **Először nézd meg, melyik szöveg ad el most** ennél a terméknél. Ha van ilyen, abból indulsz ki (a mai ajánlattal összevetve). Ha nincs, ez a képlet:
  - Első sor: a termék neve felszólításként + egy előny, még a „Továbbiak” előtt. Semmi langyos, és semmi „Szeretnéd…?” típusú kérdés.
  - A gond általánosan elmondva (az elúszó délután, a pénz, amit más visz el), soha nem állítva semmit a nézőről.
  - A megoldás azzal, amit valóban tartalmaz: ✅ lista, az ajándékok, az összes.
  - A bizalmi sor: „💳 Egyszeri fizetés · ⚡ Azonnal megkapod · 🛡️ 7 napos garancia” (a valódi ajánlatodhoz igazítva).
  - Zárás: „👉 Koppints a lenti gombra, és…”.
- Cím: legfeljebb 40 karakter. Fő szöveg: a horog az első 125 karakteren belül.
- **Figyelj:** nincs ár; nincs `**` (a platformok nem formázzák); sürgetés csak ha valódi; társadalmi bizonyíték csak valódi számmal; nincsenek MI-s fordulatok („Ez nem X, hanem Y”, „Az eredmény?”, „a következő szintre”); egy sorozat változatai nem kezdődnek ugyanúgy.
- **A hirdetés linkje** az értékesítési oldal, nem a letöltés.

## G3 · Más megszólításra vagy változatra

- Tegezésből magázásba: koppints → koppintson, nézd meg → nézze meg, gyere → jöjjön, töltsd le → töltse le. „Minden forint” → „az utolsó forintig”.
- Ha már van kész változat ebben a megszólításban, azt szó szerint használd.
- A „hivatalos” változat udvarias magázás („kérjük”, „Önnek”); a „semleges” egyszerű, köznyelvi, divatszavak nélkül.
- Azt is igazítsd, ami nem szöveg: pénznem, nevek, városok, az ott használt eszközök.
- A `traductor-nativo` nézi át; a „kézikönyv”, „tanfolyam” szavak egységesen szerepeljenek az egész videóban.

| Változat | Megszólítás | Kimondott felhívás |
|---|---|---|
| Közvetlen | tegező, barátságos | Koppints a lenti gombra, és töltsd le. |
| Semleges | tegező, divatszavak nélkül | Kattints a lenti gombra, és töltsd le. |
| Udvarias | magázó (Ön) | Koppintson a lenti gombra, és töltse le. |
| Hivatalos | személytelen | A letöltéshez koppintson a lenti gombra. |
| Rövid | tegező, tömör | Töltsd le a lenti gombbal. |

## Ellenőrzőlista (videónként pipáld ki)

- [ ] Szög a forrásával; egyik sem ismétli a sorozat egy másikát.
- [ ] A termék nyertesének felépítése (vagy az 5 minta egyike, megnevezve, melyik).
- [ ] 10 mp-es szakaszonként 28–31 szó; számok betűvel.
- [ ] Horog 3 mp-en belül, egy valódi vásárlói mondatból; az elején nincs logó.
- [ ] A tudás miatti ellenvetés lebontva; változás és módszer; a hang soha nem céges.
- [ ] Minden ígéret létezik a termékben. Semmi kitaláció.
- [ ] Feliratok a szó szerinti szöveggel; pontos felhívás a végén, és utána semmi.
- [ ] Nincs ár, nincs „egyszeri fizetés” és „azonnal” a videóban (a hirdetés szövegében igen).
- [ ] Egyféle megszólítás. Semmi, ami a néző helyzetéről állít valamit.
- [ ] Szöveg: név + előny az első sorban, ár nélkül, `**` nélkül, link az oldalra.
