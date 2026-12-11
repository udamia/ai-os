---
name: configurar-whatsapp
description: Beállítja, hogy a vállalkozás WhatsAppja az adatlapon szereplő árakkal, nyitvatartással és szavakkal válaszoljon. Először a kész válaszok, aztán a WhatsApp-ügynök az alkalmazáson belül, végül a teljes út a Meta hivatalos API-jával és az n8n-nel, importálásra kész folyamattal. Csak akkor indul, ha beírják a /configurar-whatsapp parancsot (Codexben: $configurar-whatsapp). Ha beszélgetés közben szóba kerül a WhatsApp, attól nem indul el; válaszok megírására vagy módosítására ott a whatsapp Skill.
disable-model-invocation: true
---

# Válaszol a WhatsAppod

Végig a felhasználó mellett vagy: üzenetenként egy lépés, egyszerű szavakkal, és mielőtt továbblépsz, megvárod, hogy azt írja: „kész”. A gombok neve kicsit eltérhet: mondd meg neki, hogy hívják, és hol találja.

**Honnan jön minden:** `contexto/ficha-del-negocio.md`. Ha hiányoznak árak, nyitvatartás vagy gyakori kérdések, először ezeket kérd el, egyenként, és mentsd el őket az adatlapra.

**Mire válaszol:** arra, ami az adatlapon van. A panaszok, a sürgős ügyek és minden más a felhasználóhoz kerül.

## 1. lépés · A kész válaszok

Ha a `whatsapp/mis-respuestas.md` fájlban még vannak [szögletes zárójelek], kövesd a `whatsapp` Skill 1. szintjét, amíg a válaszok be nem kerülnek a **WhatsApp Business** alkalmazásba: üdvözlő üzenet, távolléti üzenet és gyors válaszok. Ezzel a felhasználó már másodpercek alatt tud válaszolni.

Utána mondd el neki, soronként egy mondatban, a két módot, ahogy a WhatsApp magától válaszolhat, és folytasd azzal, amelyiket választja:

- **A WhatsApp-ügynök:** az alkalmazáson belül működik, ugyanazzal a telefonszámmal. Egy kis idő.
- **A teljes út:** a vállalkozás egyik számát a hivatalos API-hoz kötjük, egy folyamattal, ami válaszol, Telegramon szól neki, és felírja az összes ügyfelet. Egy délután.

## 2. lépés · A WhatsApp-ügynök

Ez a Meta hivatalos ügynöke („Meta Business Agent”). Az alkalmazáson belül válaszol, és a felhasználó bármikor beléphet a beszélgetésbe.

1. A telefonon: **WhatsApp Business > Eszközök > Meta Business Agent** (lehet, hogy MI-ügynök vagy MI vállalkozásoknak néven szerepel). A Meta fiókonként kapcsolja be: ha a gomb még nincs ott, frissítse az alkalmazást, és nézze meg újra; ha akkor sem jelenik meg, a teljes úton megy tovább.
2. Koppintson rá, jelentkezzen be, és ha kéri, kapcsolja össze a fiókját. Ezen a képernyőn a Meta megmutatja, mit tartalmaz a csomagja: ezt együtt elolvassátok, mielőtt a **Megerősítés** gombra koppint. Az aktuális csomagok és árak: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Közben írd meg a `whatsapp/para-el-agente-de-meta.md` fájlt négy, másolásra kész blokkal: **Tudás** (szolgáltatások, a „fix” jelölésű árak, nyitvatartás, terület, fizetési módok és a gyakori kérdések), **Személyiség** (megszólítás és hangnem a `contexto/voz.md` alapján), **Utasítások** („ha valami nincs ezekben az információkban, mondd, hogy [név] megerősíti”; „az időpontokat [név] erősíti meg”; „legfeljebb 4 sor”) és **Mikor adja át nekem a beszélgetést** (panaszok, visszatérítések, sürgős ügyek, ha valaki emberrel akar beszélni).
4. Illessze be minden blokkot a helyére, és tegyen fel öt kérdést az alkalmazás tesztjében: egy árat, egy nyitvatartást, valamit, ami nincs az adatlapon, egy panaszt és azt, hogy „emberrel szeretnék beszélni”. Javítsd a szövegeken, amíg mind az öt jól nem sikerül.
5. Kapcsolja be az új ügyfeleknek, és kapcsolja ki a távolléti üzenetet, így a nap bármely órájában az ügynök válaszol. Az első napokban olvassa el a beszélgetéseket: amit módosítani szeretne, azt te kijavítod a szövegben.

Hivatalos tájékoztató: https://faq.whatsapp.com/291930066973116

## 3. lépés · A teljes út

A vállalkozás WhatsAppja a Meta hivatalos API-jához kapcsolódik. Éjjel-nappal válaszol, akkor is, ha a számítógép ki van kapcsolva, mert a folyamat az **n8n**-ben fut, ami egy interneten működő eszköz. A többire a felhasználó Telegramról válaszol: elhúzza az üzenetet, megírja a választ, és az ügyfele WhatsAppon kapja meg.

**Mire lesz szüksége:**
- Egy telefonszámra a vállalkozásnak, ami nincs egyik WhatsApp-alkalmazásban sem: a legkényelmesebb egy külön SIM-kártya. A mostani száma ugyanúgy marad a telefonján.
- A Meta-alkalmazására. Ha még nincs neki, először `/configurar-meta`.
- Egy n8n-fiókra: van ingyenes próbaidő, utána havi előfizetés. Aktuális ár: https://n8n.io/pricing/
- Egy bankkártyára a Metában. Minden számnak havonta jár néhány ingyenes válasz; a további válaszokért országtól függően fizetni kell. Aktuális árak: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · A saját értesítő botja
Erre egy külön bot kell, nem ugyanaz, mint a `/configurar-telegram` botja. Telegramon: **@BotFather** > `/newbot` > név: „[vállalkozás] WhatsAppja” > `bot` végű felhasználónév. Nyissa meg a bottal a csevegést, és koppintson az **Indítás** gombra. A kulcsot, amit a BotFather ad, az n8n-be kell beilleszteni (3d lépés).

Az értesítések a csevegési azonosítójára mennek. Ha már megcsinálta a `/configurar-telegram` beállítást, ez el van mentve. Ha nem, írjon a **@userinfobot**-nak, és küldje el neked a számot, amit válaszul kap (ez egy felhasználói azonosító, nem jelszó): ez kerül a folyamat kártyájára `telegram_chat` néven.

### 3b · A folyamat kártyája
Írd meg a `whatsapp/flujos/mi-ficha.json` fájlt ugyanolyan felépítéssel, mint a `whatsapp/flujos/ficha-de-ejemplo.json`:
- Minden témához, amit kérdezni szoktak (árak, nyitvatartás, terület, időpontok, fizetés és minden gyakori kérdés), egy-egy téma, a `mis-respuestas.md` szövegével.
- A `palabras` részbe az, ahogy az emberek leírják: témánként több is, inkább rövid kifejezések („mennyibe kerül”, „milyen napokon”), mint magányos szavak, amik bármire illenek.
- Csak a „fix” jelölésű árak; a többi „-tól” formában.
- `modo`: `"mirando"` (figyel).

Futtasd a `python whatsapp/armar_flujo.py --revisar` parancsot, és pótold, amit kér. Mutass neki három választ: „Úgy hangzik, mintha te írtad volna?”

### 3c · Összeállítás
A `python whatsapp/armar_flujo.py` elkészíti a `whatsapp/flujos/mi-flujo-n8n.json` fájlt.

### 3d · n8n
1. Hozza létre a fiókját az **n8n.io** oldalon, és lépjen be a saját felületére.
2. **Create workflow** > a jobb felső **⋯** menü > **Import from File** > `mi-flujo-n8n.json` (a mappájában van, a `whatsapp/flujos` alatt).
3. Futtassa a **Próba példákkal** blokkot, és nézzétek meg együtt az **Ami kimegy** blokkban, mit válaszol az egyes üzenetekre. Ha valamit módosítani kell: kijavítod a `mi-ficha.json` fájlt, megismétled a 3c lépést, és a `mi-ficha-para-pegar.txt` tartalmát beilleszted az **Adatlapom** blokkba.
4. A kulcsokat az n8n-ben, minden blokkban a **Credential > Create new credential** résznél kell beilleszteni:
   - **WhatsApp érkezik** (WhatsApp OAuth): *Client ID* = App ID és *Client Secret* = App Secret. Ezeket a Meta-alkalmazásában találja: **App settings > Basic**.
   - **Válasz WhatsAppon** és **Válaszom elküldése** (WhatsApp API): *Access Token* = az állandó kulcs, valamint a *Business Account ID*. Mindkettő a `/configurar-meta` beállításból jön.
   - **A Telegram-blokkok**: *Access Token* = a 3a lépésben létrehozott bot kulcsa.
5. Koppintson a **Publish** (vagy **Activate**) gombra.

A kulcsok egyenesen a Metából vagy a BotFathertől kerülnek az n8n-be. Ha valamelyik megjelenik a csevegésben, segíts neki újat létrehozni: így az érvényes kulcs csak nála lesz meg.

### 3e · Az első beszélgetés
1. Írjon egy másik telefonról a vállalkozás számára: „Jó napot, mennyibe kerül…?” **Figyelő módban** az ügyfél nem kap semmit: a felhasználóhoz Telegramon megérkezik az üzenet és az, amit az asszisztens válaszolt volna.
2. Húzza el ezt az értesítést, és írjon rá választ: ennek meg kell érkeznie a másik telefonra.
3. Ha az üzenet nem jut el az n8n-ig, futtasd a `python whatsapp/revisar_conexion.py --abrir` parancsot: egy külön ablakban ellenőrzi a kapcsolatot a Metával, és befejezi a beállítást. Nézd meg azt is, hogy az alkalmazás közzé van-e téve (`/configurar-meta`, 4. lépés).

### 3f · Hogy magától válaszoljon
Ha néhány napig olvasta az értesítéseket, és azt mondja, tetszenek neki a válaszok: állítsd át a `modo` értékét `"solo"`-ra (önálló), ismételd meg a 3c lépést, és illeszd be a `mi-ficha-para-pegar.txt` tartalmát az **Adatlapom** blokkba > mentés és **Publish**.

Ha a felhasználó Telegramról válaszol valakinek, az asszisztens néhány órára átengedi neki azt a beszélgetést. Ha az értesítésre azt válaszolja: „folytasd te”, újra az asszisztens válaszol.

A WhatsApp az ügyfél utolsó üzenete után 24 órán át enged válaszolni. Ha később akar írni neki, azt a felhasználó a saját telefonjáról teszi: az értesítésben benne van a link.

### 3g · Az ügyfelei a mappájában
Az n8n-ben: **Data tables > WhatsApp-ügyfelek > ⋯ > Download CSV**, utána `python whatsapp/traer_clientes.py <archivo>`: minden embert hozzáad a `clientes-privado/seguimiento.csv` fájlhoz, és másnap reggel a `/manana` már megmondja, kinek kell írni.

### Ha Claude is gondolkodjon rajta
Azokhoz a kérdésekhez, amikre az adatlap válaszol, de más szavakkal érkeznek. A `mi-ficha.json` fájlban: `"usar_claude": true`; ismételd meg a 3c lépést, importáld a folyamatot, és a **Claude megkérdezése** blokkba tölts be egy költségkorláttal ellátott API-kulcsot (`apis/LEEME.md`). Amit Claude ír, azt kiküldés előtt ellenőrzi a rendszer: ha olyan számot említ, ami nincs az adatlapon, az üzenet a felhasználóhoz kerül.

## Ha változnak az árak
Először a vállalkozásod adatlapja, aztán a `mis-respuestas.md`, a `para-el-agente-de-meta.md` és a `mi-ficha.json` (amelyiket használja), és be kell illeszteni, ahova kell. Mondd el neki, melyik válaszok változtak.

## Mindig
- A szám a Meta hivatalos útjain kapcsolódik, az ebben az útmutatóban leírtakon: így mindig biztonságban marad.
- Írd be a `decisiones/registro.md` fájlba: „[dátum] · WhatsApp: [út] működik”.
