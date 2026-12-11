# Ügynök 01 · Megválaszolatlan árajánlatok

Szakiknak, ügynökségeknek és tanácsadóknak · **Forma:** Ébresztő · **Alkalmazás és minimum előfizetés:** fizetős Claude vagy ChatGPT, Gmaillel

## A kártya

| | |
|---|---|
| Mit néz | Az elküldött leveleket és a válaszokat. |
| Soha | nem küld el semmit, és nem módosít árakat. |
| Hol találod az eredményt | A listában és a piszkozatokban. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküld, közzétesz, létrehoz vagy módosít |

## Az utasítás (írd át a [szögletes zárójeles] részeket)

```
Minden hétfőn 9-kor keresd meg az elküldött leveleim között azokat, amelyek tárgyában szerepel az [árajánlat] szó, és 7–14 napja küldtem el őket. Csak azokat tartsd meg, amelyekre az ügyfél nem válaszolt. Mindegyikhez készíts egy utánkövető piszkozatot: köszöntsd a nevén, hivatkozz az árajánlatra, és tegyél fel egy egyszerű kérdést, hogy van-e kérdése vagy szüksége további tájékoztatásra. Legfeljebb 5 sor, udvarias, tolakodás nélkül. Ne módosíts árakat vagy feltételeket, és ne küldj el semmit. A végén add meg az ügyfelek és a dátumok listáját.
```

## Hol ütemezed

Időponthoz kötve. Claude-ban: ütemezett feladat a csevegőből (Programadas > Nueva tarea) vagy a Claude Code-ban (Scheduled > New task). ChatGPT-ben: új csevegés, az időpontot írd bele az utasításba. Geminiben: ütemezések vagy Feladat. Nézd meg a `tareas-programadas/LEEME.md` fájlt.

**Először próbáld ki kézzel:** illeszd be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „vedd a legutóbbi levelet”). Ha egy héten át hasznos az eredmény, csak akkor ütemezd be.

Ezt kapod: hétfőnként a függőben lévő árajánlatokat, mindegyikhez egy piszkozattal.
