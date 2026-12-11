# 07-es ügynök · Kintlévő számlák

Szakiknak, tanácsadóknak és kisvállalkozásoknak · **Forma:** Ébresztő · **Alkalmazás és minimális csomag:** fizetős Claude, Drive-val és Gmaillel

## A kártya

| | |
|---|---|
| Mit figyel | A kiállított számlák táblázatát. |
| Soha | nem küld semmit, és nem nyúl a bankhoz vagy a számlázóprogramhoz. |
| Hol hagyja neked az eredményt | A lejárt számlák, a végösszeg és az emlékeztetők. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküldene, közzétenne, létrehozna vagy megváltoztatna |

## Az utasítás (írd át a [zárójeleket])

```
Minden csütörtökön 9-kor nyisd meg a [Kiállított számlák] táblázatot a Google Drive-on (oszlopok: ügyfél, e-mail, számlaszám, összeg, határidő, állapot). Keresd meg azokat a „kifizetetlen” számlákat, amelyeknek a határideje legalább [7] napja lejárt. Mindegyikhez készíts egy fizetési emlékeztetőt piszkozatként: köszöntés az ügyfél nevével, a számlaszám, az összeg és a határidő, egy kedves mondat, és az elérhetőségem, ha kérdése van. Legfeljebb 5 sor, és soha ne legyen nyers a hangneme. Bankszámlaszámot ne írj bele, azt én teszem hozzá. A táblázatot ne módosítsd, és ne küldj el semmit. A végén mondd meg a végösszeget.
```

## Hol ütemezed be

Időponthoz kötve. A Claude-ban: ütemezett feladat a csevegőből (Ütemezett > Új feladat) vagy a Claude Code-ban (**Scheduled** > **New task**). A ChatGPT-ben: egy új csevegés, az időpontot beleírod az utasításba. A Geminiben: ütemezések vagy Feladat. Nézd meg a `tareas-programadas/LEEME.md` fájlt.

**Először próbáld ki kézzel:** másold be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „vedd az utolsó e-mailt”). Ha egy héten át hasznos az eredmény, csak akkor ütemezd be.

Ezt kapod: a lejárt számlákat, a kintlévő végösszeget és mindegyikhez egy udvarias emlékeztetőt. Egy ügyfélnek több számlája is van? Írd hozzá: „Készíts egyetlen emlékeztetőt, benne az összes számla listájával.”
