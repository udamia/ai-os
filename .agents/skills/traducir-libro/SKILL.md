---
name: traducir-libro
description: Egy már jóváhagyott útmutatót, e-könyvet vagy hosszabb dokumentumot fordít le egy másik nyelvre, az adott országhoz igazítva (törvények, nevek, ott nem elérhető appok, árak nélkül). Részletekben dolgozik, szójegyzékkel, gépi ellenőrzéssel, anyanyelvi szerkesztő átnézésével, az adott nyelvű borítóval és PDF-fel. Akkor használd, ha ilyesmit mondanak: „fordítsd le a [útmutatót] [nyelv]re”, „fordítsd le a dokumentumot [nyelv]re”, „készítsd el a [ország] változatot”, „borítók [nyelv]en”. Két út van: szöveges PDF borítóval (gyors, egy piac kipróbálására) vagy oldalról oldalra illusztrált kiadás.
---

# Könyv vagy dokumentum fordítása

A fordítás nem szavak átírása. A cél az, hogy az adott ország olvasója úgy olvassa, mintha ott írták volna. Ezért van szójegyzék, országra szabás, gépi ellenőrzés és egy anyanyelvi szerkesztő, aki átnézi.

## 0. lépés · 🛑 TL0 · Rövid összefoglaló (egy képernyő)

1. **Mit fordítunk, milyen nyelvre, melyik országnak.** Ugyanaz a nyelv országonként eltérhet: szavakban, írásmódban, megszólításban.
2. **Az út:** A, szöveges PDF borítóval (annak kipróbálására, hogy a piac reagál-e: gyors és olcsó), vagy B, oldalról oldalra illusztrált kiadás (ha a piacon már volt eladás). Alapból az A.
3. **A forrás:** a legjobban átnézett változat, ami megvan. Ha több nyelvre fordítasz, érdemes először egy tiszta, széles körben érthető közvetítő változatot készíteni, és abból fordítani („pivot”). Így az elavult részt egyszer kell javítani, nem minden nyelven külön.
4. **Az olvasó megszólítása** (tegező vagy magázó, egyes nyelvekben két forma is van) és minden fejezet címe.
5. **Mi van már meg**, hogy ne készüljön el kétszer.

## 1. lépés · A nyelv szójegyzéke (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- **Hangnem** az olvasó felé (és a mesterséges intelligencia felé, ha a könyvben vannak promptok: ez lehet más), az adott nyelv idézőjelei és számformátuma.
- **Állandó címkék** a könyvben (1. NAP, „Eredmény:”, „Próbáld ki:”), az egész könyvben mindig ugyanúgy.
- **Tulajdonnevek és szereplők:** egy táblázat eredeti → helyi, ugyanaz a név az egész könyvben, az ország városaival.
- **Ami az országtól függ:** adatvédelmi törvény és a helyi hatóság, segélyhívó szám, „a bankod appja” egy ott nem létező szolgáltatás helyett, helyi igazolvány. **Ne találj ki törvényt, paragrafust vagy számot:** ha nincs biztos megfelelő, maradjon általános.
- **Appok és eszközök, amelyek azon a nyelven vagy abban az országban nincsenek meg, vagy másképp működnek** (idegen nyelvű menük, nem elérhető funkciók). Amit nem sikerült ellenőrizni, azt jelöld „ellenőrizendő” megjegyzéssel, a könyv pedig ezt írja: „vagy hasonló nevű”.
- **Se árak, se pénzösszegek pénznemmel**, a példákban sem.

Mutasd meg a szójegyzéket és a címeket. Jóváhagyja: a tulajdonos (vagy egy megbízható anyanyelvi).

## 2. lépés · Fordítás részletekben

- Legfeljebb 30 000 karakteres részletek; részletenként egy alügynök (vagy az asszisztens egyenként), ezzel a feladattal: a kezdés előtt olvassa el a szójegyzéket és a szabályokat; **semmit nem tesz hozzá, nem foglal össze és nem hagy ki** (ugyanazok a címek, listák, keretes részek, promptok és táblázatok, mint a forrásban); természetesen szóljon, ne fordításszagúan; a szójegyzék hangnemében.
- Amihez nem nyúlunk: a dokumentum szerkezete (címsorok, formázási jelek), a számozás, a fájlnevek.

## 3. lépés · Gépi ellenőrzés

- Ugyanannyi cím, lista, keretes rész és prompt, mint a forrásban, fájlonként (egy kis program megszámolja). Ha eltér = azt a részletet újra kell csinálni.
- Bennmaradt szavak az eredeti nyelvből (keresd a 50 leggyakoribbat).
- Helyettesítő karakterek (�) és az eredeti ország maradványai (pénznemek, szolgáltatások nevei).

## 4. lépés · Átnézés anyanyelvi szerkesztőként

- Könyvenként egy átnéző (két rövid könyv együtt; egy hosszú két félben): a `traductor-nativo` alügynök, megadott országgal. A fájlban javít, nem írja újra.
- Amit gyakran javít: pénzösszegek pénznemmel a példákban, márkák és nevek ragozása, eredeti néven maradt szereplők, keveredő nem az első személyben (egy formára egységesíti), eltérő címek ugyanannak a könyvnek a két felében (ezeket a koordinátor a végén egységesíti).
- Kiadási dátum, chatmodell-verziószám és a csapat nevei nélkül.
- Minden átnéző 6 sorban válaszol: mit változtatott, darabszámokkal, és **mely gombok vagy nevek maradtak ellenőrizetlenül, appról appra.** Ez kerül a naplóba.

## 5. lépés · Borító (🛑 TL2)

`tapas-y-mockups` 4. lépés: a teljes borító a képkészítő eszközbe, az adott nyelv pontos szövegeivel; valódi hiba miatt készül újra, nem egy ékezet miatt. Betűről betűre átnézés, a díszítő apró szövegeké is (pecsétek, gerinc).

## 6. lépés · PDF és lezárás (🛑 TL3)

- PDF tartalomjegyzékkel, oldalszámokkal és könyvjelzőkkel (`ebook-de-cero`, „A PDF”). A PDF állandó szövegei (tartalomjegyzék, „oldal”) az adott nyelven.
- Ellenőrizd: hiánytalan könyvjelzők, megvan az utolsó fejezet, nincs �, nincs maradvány az eredeti országból.
- Egy lap 6 oldal kicsinyített képével, hogy lásd a betűket és a tördelést.
- Átadás: a nyelv végleges mappája, a bejelentkezés nélkül kipróbált link, és az „átnézendő” lista (ellenőrizetlen gombok, kétes helyi nevek).

**Azzal indulunk, ami van:** az országra szabott finomhangolás akkor jön, ha a piac reagál; ha nem fogy, nem igazítunk semmin.

## B út · Illusztrált kiadás

Ha a piacon már volt eladás: minden oldal újra elkészül a képkészítő eszközben, **egyetlen mintaként a forrás végleges oldalával** (pontosan ugyanolyan lesz, csak a nyelv változik). Előbb egy próba-borító és 2 oldal jóváhagyással, csak utána a többi. Két átnézési kör (az eszköz az oldalak 10–15%-át hibásan készíti el). Az oldalszám a PDF összeállításakor kerül rá, soha nem égetjük bele a képbe.

## Szabályok

- [ ] Jóváhagyott forrás. Semmit nem teszünk hozzá, nem foglalunk össze, nem hagyunk ki.
- [ ] Se árak, se pénzösszegek pénznemmel.
- [ ] Semmi az eredeti országból: szereplők, törvények, iratok, szolgáltatások.
- [ ] Semmi kitalált: ha nincs biztos adat az országról, maradjon általános.
- [ ] Teljes borító, foltozás nélkül.
- [ ] Az ellenőrizetlen gombok feljegyezve.
- [ ] Ha a célnyelvnek több változata vagy megszólítási formája van: csak egyet használj, végig ugyanazt.
