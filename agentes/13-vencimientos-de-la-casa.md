# 13. ügynök · Otthoni határidők

**Típus:** Ébresztő · **Alkalmazás és minimum előfizetés:** fizetős Claude, Drive-val és Naptárral

## A kártya

| | |
|---|---|
| Mit néz | A határidős táblázatot és a naptáradat. |
| Soha | nem fizet, és nem lép be semmilyen oldalra, a bankba sem. |
| Hol találod az eredményt | A listában, és miután igent mondtál, az emlékeztetőkben. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküld, közzétesz, létrehoz vagy megváltoztat |

## Az utasítás (írd át a [szögletes zárójeleket])

```
Minden hétfőn 9-kor nyisd meg a Google Drive-ban az [Otthoni határidők] táblázatot (oszlopok: mit, határidő, megjegyzés). Készíts nekem dátum szerinti listát a következő 30 nap határidőiről, és írd mellé, mit kell tennem mindegyiknél. Ha valamelyikhez nincs emlékeztető a naptáramban, javasolj egyet [7] nappal előtte, és várd meg az igenemet, mielőtt létrehozod. Ne fizess ki semmit, és ne lépj be semmilyen oldalra.
```

## Hol ütemezed be

Időponthoz kötve. A Claude-ban: ütemezett feladat a csevegőből (Ütemezett > Új feladat) vagy a Claude Code-ban (**Scheduled** > **New task**). A ChatGPT-ben: új csevegés, az időpontot beleírod az utasításba. A Geminiben: ütemezések vagy Feladat. Nézd meg a `tareas-programadas/LEEME.md` fájlt.

**Először próbáld ki kézzel:** másold be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „vedd az utolsó e-mailt”). Ha egy héten át jól használható az eredmény, csak akkor ütemezd be.

A táblázatba ne írj személyiigazolvány-számot, adóazonosítót, kódokat vagy jelszavakat.
