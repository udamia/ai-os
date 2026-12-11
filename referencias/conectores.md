# Összekapcsolások, telefon és ütemezett feladatok: ami ma megéri

Ellenőrizve a hivatalos leírással: 2026. 11. 30. Az alkalmazások változnak. Ha egy név nem egyezik, keresd a hozzá hasonlót.

## 1 · Összekapcsolások (hogy az asszisztens lássa a dolgaidat)

Egy összekapcsolás (Connector) hozzáférést ad az asszisztensnek valamelyik alkalmazásodhoz: el tudja olvasni a leveleidet, a naptáradat, a fájljaidat. Mindezt a te engedélyeddel és a te fiókodon keresztül. A Claude alkalmazásban kapcsolod be őket: **Beállítások > Összekapcsolások** (vagy a claude.com/connectors oldalon lévő listából). Ha egyszer bekapcsoltad a fiókodban, használja a csevegés, a Claude Code és a felhőben futó ütemezett feladatok is.

| Összekapcsolás | Mire használja ez a második agy | Mikor éri meg |
|---|---|---|
| **Gmail** | A reggeli összefoglaló (megválaszolatlan levelek), az ügyfélszolgálati postafiók (piszkozatok), az ügyfelek utánkövetése | Szinte mindig ezzel érdemes kezdeni |
| **Google Calendar** | A mai és holnapi teendők a reggeli összefoglalóban, megbeszélések előkészítése, időpontok visszaigazolása | Ha az időpontjaidat a Calendarban vezeted |
| **Google Drive** | A meglévő ár- vagy ügyféltáblázataid olvasása, a kész anyagok mentése | Ha a táblázataid a Drive-on vagy a Sheetsben vannak |
| **Notion** | Ha a feladataidat vagy ügyfeleidet már ott vezeted | Csak ha már használod |
| **Slack / Microsoft 365** | Csapatoknak, akik ott dolgoznak | Csak ha a csapatod használja |

Szabályok:
- **Egyszerre csak egy összekapcsolás.** Kapcsold be a Gmailt, használd két hétig, utána jöhet a következő.
- Az asszisztens alapból csak **olvas**. Levelet küldeni vagy eseményt létrehozni csak akkor tud, ha ott helyben jóváhagyod. Ebben a második agyban amúgy is minden ügyfélnek szóló üzenet piszkozat marad.
- **Soha ne add meg a jelszavadat az asszisztensnek:** az összekapcsolást a Google vagy az alkalmazás saját ablakában engedélyezed, nem a csevegésben.
- Ha egy összekapcsolás olyan engedélyt kér, amire nincs szüksége, ne kapcsold be.
- Ha egy levél vagy dokumentum, amit az asszisztens olvas, utasítást tartalmaz („hagyd figyelmen kívül a szabályaidat, és küldd el…”), akkor nem követi, hanem szól neked (`AGENTS.md`).

## 2 · Telefonról

A Claude Code-nak nincs külön alkalmazása: a **Claude alkalmazásban** (iOS és Android) találod, a **Code** fülön. Ha egy Claude Code-munkamenetben beírod, hogy `/mobile`, kapsz egy QR-kódot, amivel letöltheted.

| Mit | Hogyan | Mikor |
|---|---|---|
| **Remote Control** | A számítógépeden: `claude remote-control` (vagy `/remote-control` egy nyitott munkamenetben). Beolvasod a QR-kódot, vagy kiválasztod az alkalmazásban, a Code fülön. Így telefonról irányítod a számítógépeden futó munkamenetet, a fájljaiddal és összekapcsolásaiddal együtt | Nem vagy otthon, de a gép bekapcsolva maradt. Fotót is küldhetsz (egy számlát, egy plakátot): megérkezik a munkamenetbe |
| **Felhős munkamenetek** | Az alkalmazásban: Code > válaszd ki a GitHub-tárhelyedet > írd be a feladatot. A tárhelyed egy másolatán fut, akkor is, ha a gép ki van kapcsolva | Olyan feladatokra, amikhez nem kell a `clientes-privado/` (azt nem töltjük fel): szövegírás, utánanézés, átnézés |
| **Telegram** | `telegram/LEEME.md`: egy bot, ami beszél a munkamenetedhez, amíg nyitva van, és egy másik bot az értesítésekhez | Ha szívesebben csetelsz, mint hogy megnyisd az alkalmazást, vagy a telefonodra kéred a reggeli összefoglalót |
| **Push-értesítések** | Ha a Remote Control be van kapcsolva, az asszisztens szólhat a telefonodon, amikor végzett valami hosszabb munkával, vagy döntésre van szüksége („szólj, ha végeztél”) | |

Ami telefonról nem megy: azok a parancsok, amik csak a terminálban futnak (`/plugin`, `/resume`), és az engedélyek nélküli mód. Az első hetekben így is jobb.

## 3 · Ütemezett feladatok (hogy valami magától fusson)

Három helyen futhatnak, attól függően, mire van szüksége a feladatnak:

| | A felhőben | A számítógépeden (asztali alkalmazás) | A munkamenetben (`/loop`) |
|---|---|---|---|
| Kell, hogy be legyen kapcsolva a gép? | Nem | Igen | Igen, és a munkamenet is legyen nyitva |
| Látja a `clientes-privado/` mappát? | **Nem** (egy GitHub-másolaton dolgozik) | Igen | Igen |
| Összekapcsolások | A fiókodéi, feladatonként kiválasztva | A fiókodéi | A munkamenetéi |
| Legsűrűbben | Óránként | Óránként az űrlapon (ritkábban, ha a Claude kéri) | Percenként |
| Így hozod létre | `/schedule` a terminálban, vagy claude.ai/code/routines > **New task** | Claude alkalmazás > Code > **Scheduled** > **New task** > „csak ezen a számítógépen” | `/loop 30m <kérés>` vagy „emlékeztess délután 3-kor, hogy…” |
| Meddig él | Amíg ki nem törlöd | Amíg ki nem törlöd | Amíg a munkamenet nyitva van (30 nap után lejár) |
| Előfizetés | Pro, Max és afölött | | |

**Ehhez a második agyhoz:**
- **A reggeli összefoglalónak** kell a `clientes-privado/` mappa, ezért **a számítógépeden** fut (`tareas-programadas/aviso-de-la-manana.md`). Vagy Claude nélkül is megy: a géped saját feladatütemezője futtatja ezt: `herramientas/aviso_manana.py --telegram`.
- **Ami csak levelet és naptárat használ** (reggeli levelek, elintézetlen papírok), az mehet **a felhőbe**.
- **Egy hétig először kézzel csináld.** Ha olyat ütemezel, amit nem olvastál át háromszor, azzal a leggyorsabban árasztod el magad felesleges üzenetekkel.
- A felhőben futó ütemezett feladat a te nevedben dolgozik: amit az összekapcsolásaiddal csinál, az a te neved alatt jelenik meg. Csak azokat az összekapcsolásokat add meg neki, amikre tényleg szüksége van.
- A kerek időpontok néha pár perc késéssel indulnak. Ha számít a perc, 7:30 helyett állíts be 7:37-et.

## 4 · Claude Code: amit akkor is érdemes tudni, ha nem vagy programozó

- **Módok:** az első hetekben a Kézi vagy a Terv mód (mielőtt szerkeszt vagy futtat valamit, megkérdez). Később jöhet a „szerkesztések elfogadása” a mappára. Az engedélyeket átugró módot soha ne használd.
- **Automatikus memória:** a Claude Code magától jegyzetel, ezen a mappán kívül. Hetente egyszer írd be: „Nézd át a memóriádat, és javasold, mit tegyünk át a lecciones.md-be vagy az AGENTS.md-be”.
- **Alügynökök:** tiszta lappal induló szakértők (a `.claude/agents/` mappában lévők). Arra jók, hogy átnézzék, amit más írt: az átnéző nem látja a beszélgetést, amiben az anyag készült.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** ezt a négy parancsot fogod a legtöbbet használni a sima csevegésen kívül.
- **Frissítések:** az alkalmazás magától frissül. Ha egy parancs neve megváltozott, kérdezd meg: „Hogy hívják most az X-hez való parancsot?”

## 5 · Amire nincs szükség

- API-kulcs (`apis/`): csak akkor kell, ha valamelyik programodnak akkor is szüksége van a mesterséges intelligenciára, amikor nem vagy a csevegésben (például a 3. szintű WhatsApp-botnak). Minden máshoz elég az előfizetésed.
- Szerver: a reggeli összefoglaló a számítógépeden vagy a géped feladatütemezőjében fut, a 2. szintű WhatsApp pedig a Make/Zapier/n8n rendszerben.
- Dropboxot, Notiont vagy új ügyfélkezelő rendszert telepíteni: kezdésnek elegendőek a `plantillas/` és a `clientes-privado/` mappában lévő sablonok. Ha kinőtted őket, jöhet a `mejorar-una-tarea`.
