# Ügynök 12 · A pénteki levelek

Mindenkinek, aki tele postafiókkal zárja a hetet · **Forma:** Ébresztő · **Alkalmazás és legalább ez az előfizetés:** fizetős Claude vagy ChatGPT, Gmaillel

## A kártya

| | |
|---|---|
| Mit néz át | A heti leveleket. |
| Soha | nem válaszol, nem archivál és nem töröl. |
| Hol találod az eredményt | Három rövid listában. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküld, közzétesz, létrehoz vagy megváltoztat |

## Az utasítás (írd át a [szögletes zárójeles] részeket)

```
Minden pénteken 16 órakor olvasd el az ezen a héten érkezett leveleket, hagyd ki a hírleveleket és a reklámokat, a többit pedig oszd három listába. TEENDŐK: mit kell megcsinálnom, kinek és mikorra, a legsürgősebbel kezdve. VÁRAKOZIK: hol várok válaszra, kitől és hány napja. ARCHIVÁLHATÓ: azok, amelyek nem kérnek semmit, mindegyik egy sorban. Ne válaszolj, ne archiválj és ne törölj semmit.
```

## Hol ütemezed be

Időponthoz kötve. A Claude-ban: ütemezett feladat a csevegőből (Ütemezett > Új feladat) vagy a Claude Code-ban (**Scheduled** > **New task**). A ChatGPT-ben: új csevegés, az időpontot írd bele az utasításba. A Geminiben: ütemezések vagy Feladat. Nézd meg a `tareas-programadas/LEEME.md` fájlt.

**Előbb próbáld ki kézzel:** másold be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „vedd a legutóbbi levelet”). Ha egy héten át hasznos az eredmény, csak akkor ütemezd be.

Ezt kapod: három rövid listát. A Claude-dal még ezt is kérheted: „Tedd fel a Gmailben a Teendők, Várakozik és Archiválható címkéket.” A címkék egyetlen levelet sem helyeznek át. Ez az első lépés a `tareas-programadas/` mappában.
