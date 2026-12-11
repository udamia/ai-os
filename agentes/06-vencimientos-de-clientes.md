# 06. ügynök · Ügyfelek határidői

Könyvelőknek, tanácsadóknak és ügynökségeknek, akiknek állandó ügyfeleik vannak · **Forma:** Ébresztő · **Alkalmazás és legalább ez a csomag:** fizetős Claude, Drive-val és Gmaillel

## A kártya

| | |
|---|---|
| Mit néz | A határidős táblázatot. |
| Soha | nem módosítja a táblázatot, és nem küld el semmit. |
| Hol találod az eredményt | A heti listában és az emlékeztetőkben. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküld, közzétesz, létrehoz vagy módosít |

## Az utasítás (írd át a [szögletes zárójeleket])

```
Minden pénteken 10-kor nyisd meg a [Ügyfelek határidői] táblázatot a Google Drive-ban (oszlopok: ügyfél, e-mail, mi jár le, dátum). Készíts dátum szerinti listát a jövő heti határidőkről. Minden ügyfélnek írj egy emlékeztetőt piszkozatban: köszöntés a nevével, mi jár le és mikor, mire van szükségem és [meddig], végül egy köszönetnyilvánítás. Legfeljebb 5 sor. Ha egy dátum nem egyértelmű, szólj, és hagyd ki azt az emlékeztetőt. Ne módosítsd a táblázatot, és ne küldj el semmit.
```

## Hol ütemezed be

Időponthoz kötve. A Claude-ban: ütemezett feladat a csevegőből (Programadas > Nueva tarea) vagy a Claude Code-ban (**Scheduled** > **New task**). A ChatGPT-ben: egy új csevegés, az utasításba írt időponttal. A Geminiben: ütemezések vagy Feladat. Nézd meg ezt: `tareas-programadas/LEEME.md`.

**Előbb próbáld ki kézzel:** másold be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „vedd a legutóbbi e-mailt”). Ha egy héten át jól jön az eredmény, csak akkor ütemezd be.

Ezt kapod: pénteken egy pillantással átlátod a következő hetet, és az emlékeztetők is készen várnak. Nem helyettesíti a határidő-naptáradat, hanem kiegészíti.
