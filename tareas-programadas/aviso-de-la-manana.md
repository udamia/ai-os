# Feladat · A reggeli összefoglaló

- **Mikor:** Hétfőtől péntekig 7:30-kor (vagy fél órával azelőtt, hogy elkezded a napot).
- **Hol érdemes:** a gépeden lévő Claude alkalmazásban, ütemezett feladatként ezen a mappán. Szüksége van a mappára, ezért nem felhőben futó feladat. Ha azt szeretnéd, hogy kikapcsolt géppel is fusson, nézd meg a 3. lehetőséget.
- **Amit soha nem csinál:** nem küld, nem töröl és nem fizet. Az összefoglalót a `trabajos/` mappába teszi. Ha beállítottad, egy rövid értesítést is küld Telegramon.

## 1. lehetőség · Próbáld ki kézzel (ezzel kezdd)

Az asszisztensedben, ebben a mappában írd be:

```
Hogy állunk?
```

Ilyenkor a `manana` Skillt használja. Ha három napig egymás után hasznos az eredmény, ütemezd be.

## 2. lehetőség · Fusson magától a gépeden (ezt ajánljuk)

A Claude alkalmazásban: nyisd meg a **Code** fület, nyisd meg ezt a mappát, majd a **Scheduled** (Ütemezett) menüben kattints a **New task** > **Set up manually** gombra. A haladó beállításoknál válaszd, hogy **csak ezen a gépen** fusson (így látja a mappádat). Illeszd be ezt az utasítást:

```
Hétfőtől péntekig 7:30-kor csináld ezt: használd a manana Skillt. Futtasd a python herramientas/aviso_manana.py parancsot (Macen python3), tedd hozzá a megválaszolatlan e-maileket és a mai naptárat, ha vannak összekapcsolásaim, mentsd az összefoglalót a trabajos/ mappába, és tedd a trabajos/borradores/ mappába a 3 legsürgősebb piszkozatot. Ne küldj el semmit, ne törölj semmit, és ne módosítsd a naptárat. Ha be van állítva az értesítő bot, a végén futtasd a python herramientas/aviso_manana.py --telegram parancsot.
```

A gépnek ilyenkor bekapcsolva (vagy ébren) kell lennie. Először kattints a **Run now** gombra, és olvasd el az eredményt.

## 3. lehetőség · Kikapcsolt géppel (ha az előfizetésed engedi)

A Claude Code felhőben futó ütemezett feladatai (`/schedule` a terminálban vagy claude.ai/code/routines) a géped nélkül is lefutnak. Csakhogy a GitHubon lévő tárhelyed egy másolatán dolgoznak, és nem látják a `clientes-privado/` mappát, mert az nem kerül fel. Az e-mailekhez és a naptárhoz jók, ha vannak összekapcsolásaid. A beérkező fizetésekhez és az utánkövetésekhez viszont nem. Ha kikapcsolt géppel mindkettőt szeretnéd, két megoldás van: hagyj bekapcsolva egy kis gépet, vagy használd a 2. lehetőséget egy olyan gépen, amely mindig be van kapcsolva.

## 4. lehetőség · Csak az értesítés, Claude nélkül

Ha csak a beérkező fizetések, az utánkövetések és a feladatok számát szeretnéd látni, ahhoz nem kell mesterséges intelligencia. A géped feladatütemezője minden reggel lefuttathatja ezt: `python herramientas/aviso_manana.py --telegram`. Kérd meg az asszisztensedet, hogy vezessen végig a feladat létrehozásán (Windowson: Feladatütemező; Macen: egy „launchd” vagy egy emlékeztető a Parancsok alkalmazással). Csak olvas, semmit nem módosít, és nem kerül semmibe.

## Mielőtt magára hagyod

1. Futtasd le egyszer kézzel, és nézd át az eredményt.
2. Ha valami hiányzik, írd be a `clientes-privado/` mappába (beérkező fizetések, utánkövetés, feladatok). Az értesítés csak azt mutatja, ami le van írva.
3. Az első héten olvasd el minden eredményét.
