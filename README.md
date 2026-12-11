# AI Második Agyad

Egy mappa, amiben minden elő van készítve ahhoz, hogy a Claude Code (vagy a Codex) **az első naptól az üzleti asszisztensed legyen**. Tudja, ki vagy, mit árulsz, mennyit kérsz és hogyan beszélsz. Ismeri a szakmádat. Minden reggel elmondja, mi a dolgod. A WhatsAppod a te áraiddal válaszol. Az értékesítési oldaladat pedig egy délután alatt elkészíti.

Nem kell hozzá programozni. 4 lépés, és először nagyjából 40 perc.

---

## 0. lépés · Mi kell hozzá (5 perc)

- **Egy fizetős Claude-előfizetés** (Pro vagy magasabb csomag). Az ingyenessel nem működik a Claude Code.
- **A Claude alkalmazás a számítógépeden** (Windows vagy Mac), benne a **Code** fül. Ha inkább a Codexet (ChatGPT) használnád, az is jó: nézd meg lent a „Codexszel” részt.
- **Python:** most még nem kell. Amikor egy Skillnek szüksége lesz rá (a reggeli összefoglalóhoz, a feltöltés előtti ellenőrzéshez), a Claude szól, és végigvezet a telepítésen a python.org oldalról, 3 perc alatt.
- **GitHub:** nem kötelező. A tároló nyilvános, fiók nélkül is letöltheted. Fiók csak akkor kell, ha biztonsági mentést szeretnél a második agyadról (erről az oldal alján olvashatsz).

Melyik lépés mennyi idő: 1. lépés 5–10 perc · 2. lépés 1 perc · 3. lépés 15–20 perc · 4. lépés 5 perc.

---

## Telepítés 4 lépésben

### 1 · Töltsd le a mappát, és nyisd meg (5–10 perc)

A Claude Code **egy mappán belül** dolgozik: előbb kiválasztod a mappát, és csak utána beszélgetsz vele. Ezért ennek a lépésnek három része van.

**1a · Nyisd meg a Claude Code-ot a Dokumentumok mappádban.** A Claude alkalmazásban, a **Code** fülön kattints a „mappa megnyitása” (vagy „projekt kiválasztása”) gombra, és válaszd a **Dokumentumok** mappát.

**1b · Másold be neki ezt az üzenetet:**

```
Töltsd le a https://github.com/udamia/ai-os tároló hu ágát egy új, mi-cerebro nevű mappába, itt a Dokumentumok mappán belül. Ha nincs telepítve git, töltsd le a https://github.com/udamia/ai-os/archive/refs/heads/hu.zip fájlt, csomagold ki, és az ai-os-hu mappát nevezd át mi-cerebro névre. Ha végeztél, írd ki: „kész: most zárd be, és nyisd meg a Claude Code-ot a mi-cerebro mappán belül”, és mást ne csinálj.
```

**1c · Zárd be, és nyisd meg újra a `mi-cerebro` mappán belül.** Ez a lényeg: a Skillek (a `/empezar` és a többi 52) csak akkor léteznek, ha a Claude Code **ezen a mappán belül** van megnyitva. Menj vissza a Code fülre, „mappa megnyitása”, és válaszd ezt: `Dokumentumok > mi-cerebro`. Írd be:

```
/empezar
```

Ha a `/empezar` nem jelenik meg, akkor eggyel feljebb lévő mappában vagy: zárd be, és nyisd meg újra a `mi-cerebro` mappán belül.

**Git nélkül, másolás nélkül:** nyisd meg a tárolót a böngészőben, válts át a **hu** ágra, kattints a zöld **Code > Download ZIP** gombra, csomagold ki a `Dokumentumok` mappába, és az `ai-os-hu` mappát nevezd át `mi-cerebro` névre. Utána jöhet az 1c.

📹 **1. videó · „Töltsd le a mappát, és nyisd meg” (60 mp).** Forgatókönyv: *„Megnyitod a Claude-ot, Code fül, kiválasztod a Dokumentumokat. Bemásolod az üzenetet. A Claude letölti a mappát, és szól, hogy »kész«. Most jön a lényeg: bezárod, újra megnyitod, és a mi-cerebro mappát választod. Beírod: /empezar. Ha nem jelenik meg, eggyel feljebb lévő mappában vagy: zárd be, és lépj be újra a mi-cerebro mappába.”*

### 2 · Válaszd ki a szakmádat (1 perc)

A Claude mutat egy számozott listát (könyvelő, ügyvéd, orvos, építész, kereskedő, szakiparos, vállalkozó… összesen 18), és megkérdezi, melyik hasonlít leginkább a tiédre. Megmondod a számát. Ezzel bekapcsolja a szakmád Skilljét: mit csinálsz nap mint nap, milyen üzeneteket szoktál írni, milyen iratokkal dolgozol, és mit tilt a törvény.

📹 **2. videó · „A szakmád” (30 mp).** Forgatókönyv: *„Megmutatja a listát. Azt mondod: »a 8-as, kereskedő«. A Claude elolvassa a kereskedő Skillt, és onnantól úgy gondolkodik, mint egy bolt asszisztense: árak, készlet, szállítás, akciók.”*

### 3 · Meséld el a vállalkozásodat, egyszer és kész (15–20 perc)

Nagyjából 15 rövid kérdés, **egyenként**: hogy hívnak, mit árulsz, mik az áraid, mikor vagy elérhető, hogyan fizetnek neked, mit kérdeznek tőled mindig, hogyan írsz. Minden válasz azonnal mentődik a `contexto/` mappába. Ha elfáradsz, abbahagyhatod, és később folytathatod ezzel: „folytassuk az empezart”.

📹 **3. videó · „A vállalkozásod” (60 mp).** Forgatókönyv: *„Egyenként kérdez. Úgy válaszolsz, mintha egy új munkatársnak mesélnél, aki most kezd nálad. A végén megmutatja a teljes adatlapot: árak, nyitvatartás, szabályok, gyakori kérdések. Minden egyetlen fájlban, amit aztán mindenhez használ.”*

### 4 · Kész: már dolgozik (5 perc)

A végén a Claude megmutatja a **reggeli összefoglalót** (kitől kell pénzt kapnod, kinek kell írnod, minek jár le a határideje; ehhez telepíti a Pythont, ha még nincs meg, és végigvezet rajta). Elkészíti a **WhatsApp-válaszokat** a te áraiddal, hogy bemásold őket a WhatsApp Businessbe. És elmondja, hogyan kérheted tőle az **értékesítési oldaladat**, amikor csak szeretnéd. Zárd be, nyisd meg újra a `mi-cerebro` mappán belül, és írd be: **Hogy állunk?**

📹 **4. videó · „Már dolgozik” (60 mp).** Forgatókönyv: *„Bezárod, megnyitod. »Hogy állunk?«, és elmondja, mi a mai teendőd. »Készíts árajánlatot Kovács Mártának egy víztartály-tisztításra«, és elkészíti a te áraiddal. »Készítsd el a WhatsApp-válaszaimat«, és kész is vannak. A jóváhagyásod nélkül semmi nem megy ki: mindig te nézed át először.”*

**Codexszel (ChatGPT):** nyisd meg a ChatGPT alkalmazást a számítógépen, a menüben válaszd a **Codex** lehetőséget, és nyisd meg a `mi-cerebro` mappát. A Skillek a `.agents/skills/` mappában vannak: kérd így, hogy „használd az empezar skillt” (vagy írd be a terminálban: `$empezar`).

---

## Mi van benne

| Mappa vagy fájl | Mi ez | Mikor nyúlsz hozzá… |
|---|---|---|
| `AGENTS.md` | **Az asszisztensed kézikönyve.** Ki vagy, hogyan beszél veled, mit nem csinál soha, mi hol található. A Codex és a Claude Code is ezt olvassa | Az `empezar` tölti ki; később akkor, ha egy szabály változik |
| `CLAUDE.md` | Azt mondja a Claude Code-nak: „olvasd el az AGENTS.md-t”, plusz a Claude saját beállításai | Szinte soha |
| `contexto/` | Az adataid: a **vállalkozásod adatlapja** (árak, nyitvatartás, szabályok, gyakori kérdések), ki vagy, a hangod, a prioritásaid | Az `empezar` tölti ki; te akkor, ha változik egy ár |
| `profesiones/` | A **18 szakmai Skill** listája | Az `empezar` során választasz egyet |
| `.claude/skills/` | **52 Skill** (lépésről lépésre leírt módszerek): az indulás, a reggeli összefoglaló, a WhatsApp, az értékesítési oldal, 30 üzleti és 18 szakmai | Beírod: `/` és a nevét, vagy elmondod a saját szavaiddal |
| `.agents/skills/` | Ugyanezek a Skillek, a Codexnek | Ugyanígy: együtt járnak |
| `.claude/agents/` | **7 alügynök**: piszkozat-ellenőrző, kutató, számlarendező, szabály-ellenőrző, értékesítési oldal ellenőrzője, tartalomellenőrző, anyanyelvi fordító | „Használd a revisor-de-landing alügynököt erre…” |
| `asistentes/` | **20 kész asszisztens** (levelek, ügyfelek, árajánlatok, ügyintézés, étlap, utazás…), amiket itt használhatsz, vagy bemásolhatsz egy ChatGPT-, Claude- vagy Gemini-projektbe | Kiválasztasz egyet, és használod |
| `agentes/` | **16 ügynök** a saját kártyájával és utasításával, ütemezéshez (megválaszolatlan árajánlatok, holnapi időpontok, vélemények, határidők, a reggeli összefoglaló…) | Kiválasztasz egyet, és beütemezed |
| `tareas-programadas/` | Időzített sablonok a Claude-hoz, a ChatGPT-hez, a Geminihez vagy a Grokhoz, és a reggeli összefoglaló | Ha azt szeretnéd, hogy valami magától fusson |
| `plantillas/` | **Táblázatok, hogy a vállalkozás magától menjen:** árajánlat, ügyfelek utánkövetése, beérkező fizetések és határidők, feladatok, kassza, panaszok, teendők, számlák a könyvelőnek, vélemények, heti tartalom, jegyzőkönyv, heti terv | A `clientes-privado/` vagy a `trabajos/` mappába másolódnak |
| `whatsapp/` | **A WhatsApp, ami válaszol** a te áraiddal és a te stílusodban, 3 szinten: kész válaszok (már ma), automatizálás Make/Zapier/n8n segítségével és a hivatalos API-val (egy délután), és a bot, ami a Claude-dal ír | `whatsapp/LEEME.md` |
| `landing/` | **Az értékesítési oldalad egy délután alatt:** a sablon, hogyan töltsd ki, hogyan ellenőrizd, és hogyan tedd közzé ingyen | `landing/LEEME.md` |
| `telegram/` | Beszélgess a második agyaddal a telefonodról, és kapj értesítéseket | Ha a telefonodra szeretnéd az értesítést |
| `apis/` | API-kulcs kipróbálása (csak ha egy programodnak szüksége van rá) | Szinte soha |
| `herramientas/` | `revisar_repo.py` (ellenőrzés feltöltés előtt: nincs benne kulcs, nincs rossz helyen személyes adat), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py`, és útmutatók PDF készítéséhez és fájl átadásához | Az asszisztensed futtatja őket |
| `referencias/` | A listáid és a dokumentumaid, amikre szükséged lehet, és a `conectores.md`: mit érdemes összekapcsolni (Gmail, Calendar, Drive, Notion), és hogyan használhatsz mindent a telefonodról | Ha valami újat adsz hozzá |
| `decisiones/registro.md` | Mit döntöttetek és miért. Csak a végére lehet írni | Minden fontos döntésnél |
| `memoria/lecciones.md` | A szabályok, amik a javításaidból születtek | Az asszisztensed tölti ki, a jóváhagyásoddal |
| `trabajos/` · `archivo/` | Amit az asszisztensed készít · A régi dolgok (semmi nem törlődik: csak átkerül ide) | Te olvasod |
| `clientes-privado/` | **Az ügyfeleid adatai** (utánkövetés, beérkező fizetések, kassza, panaszok, teendők, feladatok). Az `empezar` hozza létre. **Nem kerül fel a GitHubra** | Az asszisztensed, a jóváhagyásoddal |
| `.gitignore` · `.claude/settings.json` | Ami soha nem kerül fel · Amit a Claude Code nem olvashat és nem mutathat meg (a kulcsaid) | Soha ne töröld őket |

---

## A Skillek aszerint, hogy mit csinálnak

**Indulás és karbantartás:** `empezar` · `manana` (a reggeli összefoglaló) · `aprender` (a tanulságok; a `lecciones-del-dia` a gyors változata) · `ordenar` (mentés és biztonsági mentés) · `entrevistame` · `mejorar-una-tarea` (a hét feladata) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Ügyfelek és pénz:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Értékesítés:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Tartalom és közösségi média:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Digitális termékek:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Szakmák szerint:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

A Claude Code-ban: `/` és a neve. A Codexben: „használd az X skillt” vagy `$X`. Vagy egyszerűen elmondod a saját szavaiddal: ha illik, magától használja.

---

## A szabályok, amikből nem engedünk (már benne vannak az AGENTS.md-ben)

1. Amit elküld, töröl, közzétesz vagy kifizet, azt te hagyod jóvá. Egy jóváhagyás csak arra az egy dologra és arra az egy alkalomra szól.
2. Az ügyfeleknek szóló levelek és üzenetek piszkozatban maradnak.
3. **Soha** ne legyen kulcs, jelszó vagy token ebben a mappában. Ezek egy `.env` fájlba kerülnek, ami nem töltődik fel (nézd meg a `.env.ejemplo` fájlt).
4. Az ügyfelek valódi adatai a `clientes-privado/` mappába kerülnek, ez sem töltődik fel.
5. Az árak az adatlapról jönnek. Ami nincs ott, arra ezt írja: [egyeztetés szerint]. Kitalált ár soha.
6. A régi dolgokat nem töröljük: átkerülnek az `archivo/` mappába.
7. Orvosi, jogi, könyvelési vagy pénzügyi tanács: piszkozatok és anyagok; a döntés és az aláírás a tiéd.

---

## A telefonodról

Háromféleképpen (részletek a `referencias/conectores.md` fájlban):

- **A Claude alkalmazás** (iOS és Android), **Code** fül: látod és kezeled a munkameneteidet. A **Remote Control** funkcióval (`/remote-control` a számítógépen) a telefonodról irányíthatod a számítógépeden futó munkamenetet, a fájljaiddal együtt.
- **Telegram:** egy bot, ami a második agyaddal válaszol neked, amíg a számítógép be van kapcsolva (`telegram/LEEME.md`), és a reggeli összefoglaló, ami akkor is megérkezik, ha nem írsz neki.
- **WhatsApp:** ez nem a második agyaddal beszél; ez a te WhatsAppod, ami az ügyfeleidnek válaszol (`whatsapp/`).

---

## Biztonsági mentés a GitHubon (nem kötelező)

Ha szeretnéd, hogy legyen mentés a második agyadról: regisztrálj a GitHubon, telepítsd a **GitHub Desktop** programot, és benne válaszd a **File > Add local repository** menüt a `mi-cerebro` mappával; utána **Publish repository**, és pipáld be a **Private** lehetőséget. Innentől, ha menteni szeretnél, az `ordenar` Skill elintézi (és előtte lefuttatja az ellenőrzést):

```
python herramientas/revisar_repo.py
```

(Macen: `python3`.) Azt kell kiírnia: **MINDEN RENDBEN**. Ha valamire figyelmeztet, az szinte mindig egy rossz helyre bemásolt kulcs, egy ügyféladat a `clientes-privado/` mappán kívül, vagy egy kitöltetlen [szögletes zárójel].

---

## Ha tovább lépnél

Az AI Második Agyad a 4 lépés után már dolgozik. És van még a tarsolyában sok minden, amikor csak szeretnéd. Írd be:

```
/ver-opciones
```

Minden lehetőséget látni fogsz: mire jó, egy példa, és mit kell beírnod. Megtalálod őket a mappádban lévő **`opciones.html`** fájlban is: dupla kattintással nyílik.

| Ha ezt szeretnéd… | Írd be |
|---|---|
| Az értékesítési oldalad, közzétéve | `/configurar-pagina` |
| A WhatsAppod válaszol a te áraiddal | `/configurar-whatsapp` |
| Az asszisztensed a Telegramon, a telefonodról | `/configurar-telegram` |
| Az Instagramod: látod a bejegyzést, rábólintasz, és megjelenik | `/configurar-instagram` |
| Emlékeztetők fizetésekről, hívásokról és határidőkről | `/configurar-recordatorios` |
| A leveleid és a naptárad a reggeli összefoglalóban | `/configurar-correo` |
| Ügynökök, amik előkészítik neked a munkát | `/configurar-agentes` |
| Minden témához egy asszisztens | `/configurar-asistentes` |
| A Claude alkalmazás a telefonodon, összekapcsolva | `/configurar-celular` |
| Egy privát másolat a mappádról | `/configurar-copia` |
| A könyved vagy útmutatód eladásra | `/configurar-producto` |
| A Meta-alkalmazásod, a WhatsApphoz és az Instagramhoz | `/configurar-meta` |
| Több feladat egyszerre, VS Code-ban | `/configurar-experto` |

Az asszisztensed végig veled van, lépésről lépésre. A Codexben `$` jellel: `$configurar-telegram`.

**Ha a mappád legújabb változatát szeretnéd**, mondd neki: „frissítsd az agyamat”. Az adataid úgy maradnak, ahogy vannak. Ha az asszisztensed nem ismeri ezt, másold be neki ezt:

```
Töltsd le a https://raw.githubusercontent.com/udamia/ai-os/hu/herramientas/actualizar.py fájlt a második agyam herramientas mappájába, futtasd a python herramientas/actualizar.py parancsot, mondd el, mit hozna, és a jóváhagyásommal futtasd újra a --hacer kapcsolóval.
```

---

## Ha valami nem működik

| Ha ez történik… | Próbáld így |
|---|---|
| A `/empezar` nem jelenik meg | Eggyel feljebb lévő mappában vagy. Zárd be, és nyisd meg a Claude Code-ot a `mi-cerebro` mappán **belül** (1c lépés). Ha még mindig nem jelenik meg, írd be: „használd az empezar skillt” |
| A Claude nem olvassa a szabályaimat | Ugyanez: a `mi-cerebro` mappán belül nyisd meg, ne a Dokumentumokban |
| A `/` nem mutatja a Skilljeimet | Mindegyiknek a `.claude/skills/<nombre>/SKILL.md` helyen kell lennie, és a `name` értéke egyezzen a mappa nevével. A `python herramientas/revisar_repo.py` megmondja, mi a gond |
| A Codex nem látja a Skilleket | A `python herramientas/sincronizar_skills.py` átmásolja őket a `.agents/skills/` mappába |
| Azt írja, nem találja a `python` programot | Kérd meg a Claude-ot: „telepítsd a Pythont, és magyarázd el, mi ez”. Vagy telepítsd a python.org oldalról (Windowson pipáld be az „Add python.exe to PATH” lehetőséget; Macen írd azt, hogy `python3`) |
| A reggeli összefoglaló azt írja: „Hiányzik: cobros.csv” | Másold a sablonokat a `clientes-privado/` mappába a megadott nevekkel (ezt az `empezar` intézi, a 3. lépésben) |
| A GitHub Desktop fel akar tölteni egy `.env` fájlt vagy a `clientes-privado/` mappát | Ne töltsd fel. Nézd meg, hogy a `.gitignore` még ott van-e a mappában |
| Nem tudom, mit csinált az asszisztensem | „Mondd el, mit csináltál ezen a héten, egy rövid táblázatban” |

Az alkalmazások gyakran változnak: ha egy gombnak más a neve, keresd a hozzá hasonlót. A mappa lényege (a kézikönyv, az adataid, a módszereid) ugyanúgy működik.

---

© UDAMIA · Felhasználási licenc: `LICENCIA.md`.
