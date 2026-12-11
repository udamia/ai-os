# 15. ügynök · Rend a családban

**Forma:** Ébresztő · **Alkalmazás és minimum csomag:** fizetős Claude vagy Gemini, Gmaillel és Naptárral

## A kártya

| | |
|---|---|
| Mit néz | Csak az általad kiválasztott feladók leveleit. |
| Soha | nem válaszol, és más leveleket nem olvas el. |
| Hol kapod meg az eredményt | Egy összefoglalóban, és miután rábólintottál, az események bekerülnek a naptárba. |
| Mikor kéri az engedélyedet | Mielőtt bármit elküld, közzétesz, létrehoz vagy módosít |

## Az utasítás (írd át a [szögletes zárójeleket])

```
Minden vasárnap 18 órakor olvasd el a heti leveleket, de csak ezektől a feladóktól: [az iskola], [a közös képviselő], [a sportegyesület]. Más leveleket ne nyiss meg. Írj nekem összefoglalót a kezdődő hétről: mi történik, mit kell elintéznünk vagy aláírnunk, és milyen határidők vannak, dátum szerint sorban. Ha valami csak egy csatolmányban szerepel, szólj. Utána javasold az eseményeket a naptárba, és várd meg, hogy igent mondjak, mielőtt létrehozod őket. Senkinek ne válaszolj.
```

## Hol ütemezed be

Időponthoz kötve. A Claude-ban: ütemezett feladat a csevegőből (Ütemezett > Új feladat) vagy a Claude Code-ban (**Scheduled** > **New task**). A ChatGPT-ben: egy új csevegés, az időpontot beleírod az utasításba. A Geminiben: ütemezések vagy Feladat. Nézd meg ezt: `tareas-programadas/LEEME.md`.

**Előbb egy próba kézzel:** másold be az utasítást egy csevegésbe, és az időpont helyére írd azt, hogy „most” (vagy „nézd meg a legutóbbi levelet”). Ha egy hétig hasznos az eredmény, csak akkor ütemezd be.
