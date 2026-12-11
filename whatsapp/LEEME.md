# WhatsApp, ami a te áraiddal, a nyitvatartásoddal és a te hangodon válaszol

Ha lépésről lépésre, az asszisztenseddel együtt csinálnád, írd be: `/configurar-whatsapp`. A folyamat készen van benne, csak importálni kell.

Három szint. Kezdd az 1-essel: fél óra az egész, és megoldja az ismétlődő üzenetek 80%-át. A 2-es és a 3-as akkor jön, amikor a forgalom megkívánja.

| Szint | Mit csinál | Mi kell hozzá | Mennyi idő |
|---|---|---|---|
| **1 · Kész válaszok** | A WhatsApp Business magától köszön, szól, ha nem vagy elérhető, te pedig gyorsparancsokkal válaszolsz (`/precios`, `/turno`), amiket az asszisztensed írt meg az adatlapod alapján | A **WhatsApp Business** alkalmazás (ingyenes) és a kitöltött adatlapod | 30 perc |
| **2 · Valódi automatizálás** | Egy folyamat fogadja az üzeneteket, a gyakori kérdésekre magától válaszol, a többit átadja neked, és felírja az ügyfelet a táblázatodba | A **WhatsApp hivatalos API-ja** (Meta) és egy programozás nélküli eszköz (Make, Zapier vagy n8n) | Egy délután, plusz a Meta jóváhagyása |
| **3 · Ami gondolkodik** | A 2-es szint folyamata, de a válaszokat Claude írja az adatlapodból, az általad megadott kereteken belül | A 2-es szint minden kelléke és egy Claude API-kulcs (`apis/`) | Még egy délután |

**A te állandó szabályod mindhárom szinten:** a bot csak arra válaszol, ami benne van a `contexto/ficha-del-negocio.md` fájlban. Az egyedi árak, panaszok, sürgős ügyek és minden, ami nincs benne, emberhez kerül. Soha nem talál ki semmit, soha nem ígérget, és soha nem kér bankkártyaadatot.

---

## 1. szint · Kész válaszok (még ma)

### Mit készít el neked az asszisztens

Kérd ezt: **„Készítsd el a WhatsApp-válaszaimat”** (Skill `whatsapp`). Elkészíti a `whatsapp/mis-respuestas.md` fájlt, a te hangodon és a te adataiddal:

- az **üdvözlő üzenetet** (magától megy ki, amikor valaki először ír),
- a **távolléti üzenetet** (a nyitvatartásodon kívül),
- **10–20 gyorsválaszt** a gyorsparancsával: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, és a te gyakori kérdéseidre szólókat,
- a **választ arra, amit nem tud** („Utánanézek, és hamarosan írok”), és
- a **profil szövegét** (leírás, nyitvatartás, cím, weboldal).

### Hogyan másolod be a WhatsApp Businessbe

A menük kicsit eltérnek Androidon és iPhone-on. Ha egy név nem egyezik, keresd a hasonlót.

1. **Telepítsd a WhatsApp Businesst** (ez egy másik alkalmazás, használhatod a mostani vagy egy új számoddal). Amikor megnyitod, töltsd ki a profilt a `mis-respuestas.md` szövegével.
2. Koppints a **három pontra** (Android) vagy a **Beállításokra** (iPhone) > **Üzleti eszközök**.
3. **Üdvözlő üzenet:** kapcsold be, illeszd be a szöveget, és válaszd ki, kinek menjen: „Mindenki” vagy „Új ismerősök”.
4. **Távolléti üzenet:** kapcsold be, illeszd be a szöveget, és állítsd be az **egyéni időbeosztást** az adatlapodon lévő nyitvatartás szerint.
5. **Gyorsválaszok:** koppints a **+** jelre, illeszd be a szöveget, add meg a gyorsparancsot (perjel nélkül: `precios`), és mentsd el. Ismételd meg mindegyikkel. A csevegésben írj egy `/` jelet, és megjelennek.
6. **Címkék** (nem kötelező, de nagyon hasznos): hozd létre ezeket: „Új”, „Ajánlat elküldve”, „Fizetésre vár”, „Ügyfél”. Ezek a `clientes-privado/seguimiento.csv` tükörképei.
7. **Katalógus** (ha fix áras terméket vagy szolgáltatást árulsz): **Üzleti eszközök > Katalógus**. Csak azt töltsd fel, ami az adatlapon „fix”.

📹 **1. videó · „A WhatsApp-válaszaid 10 perc alatt”** (60 mp): a telefon képernyője látszik, ahogy bekerül az üdvözlés, a távolléti üzenet és három gyorsválasz. *[helyőrző]*

### Mit kezdj azzal, ami beérkezik

Minden reggel (Skill `manana`) nézd át a WhatsAppot. Amire gyorsparanccsal válaszoltál, az kész. Amelyik árajánlatot kér, az bekerül a `seguimiento.csv` fájlba („vidd fel [név]-t, árajánlatot kért erre: X”). A panaszra kézzel válaszolsz, nyugodtan, még aznap (a hangnemhez ott a `plantillas/resenas.md`).

---

## 2. szint · Valódi automatizálás, programozás nélkül

### Mielőtt belevágsz: mi az a hivatalos API, és mennyibe kerül

- A WhatsApp Business alkalmazás **semmi külsőhöz nem kapcsolódik.** Ahhoz, hogy egy folyamat olvassa és megválaszolja az üzeneteket, a **WhatsApp Business Platform** kell (a Meta API-ja, más néven Cloud API). Ingyen aktiválhatod a **developers.facebook.com** oldalon a Meta-fiókoddal és egy olyan telefonszámmal, ami **nincs** használatban a WhatsAppon (vagy átviheted a mostanit, de akkor azzal a számmal a telefonos alkalmazás már nem használható).
- **Költségek (a Meta hivatalos árlistája alapján):** az ügyféltől érkező üzenetek ingyenesek. Az utolsó üzenetétől számított 24 órán belül a válaszaid „szolgáltatási” üzenetek: minden számhoz **havi 1000 ingyenes szolgáltatási üzenet** jár, az efölöttiek fizetősek. Amit te kezdeményezel (emlékeztető, akció), az mindig fizetős, üzenetenként, országtól függően; ehhez a Meta által **jóváhagyott sablon** és egy megadott bankkártya kell. Egy kis vállalkozásnak, ami csak válaszol, szinte mindig elég az ingyenes keret. Mielőtt döntesz, nézd meg a saját országod díját az oldal „Rate cards” részében.
- **Ne használj** olyan „nem hivatalos”, QR-kódos kapcsolatot, ami azt ígéri, hogy megkerüli az API-t: a Meta ezért számokat tilt le.

### A három programozás nélküli eszköz

| Eszköz | Mellette szól | Ellene szól | Kinek való |
|---|---|---|---|
| **Make** | Készen van benne a WhatsApp Business Cloud modul; vizuális; ingyenes csomaggal kipróbálható | Műveletenként fizetsz, ha nő a forgalom | A legtöbbeknek: itt kezdd |
| **Zapier** | A leggyorsabban összerakható; több ezer alkalmazás | A legdrágább, ha nő a forgalom; a WhatsApp a „Webhooks” részen megy, fizetős csomagban | Ha már használod |
| **n8n** | Nagy forgalomnál a legolcsóbb; saját szerveren is futhat | Kicsit több ügyesség kell hozzá; a WhatsApp-modul hivatalos | Ha van, aki telepíti, vagy már fizeted az n8n felhőjét |

Van még egyszerűbb lehetőség is: egy **közös postafiókos platform** (több is van; keress rá: „WhatsApp ügyfélszolgálat kisvállalkozásoknak”). Havidíjért megkapod az összekapcsolt számot, az automatikus válaszokat és a címkéket, a Make érintése nélkül. Kevésbé rugalmas, és minden hónapban fizeted, viszont semmit sem kell összeraknod.

### A folyamat, amit összeraksz (mindháromban ugyanaz)

Lépésről lépésre itt van: `flujos/flujo-faq.md`. Röviden:

1. **Indító:** üzenet érkezik a számra (WhatsApp Cloud API webhook).
2. **Szűrő:** ha ismert ügyfél nyitott beszélgetéssel, megy tovább; ha először ír, kimegy az üdvözlés.
3. **Besorolás:** egyezik a kérdés valamelyik gyakorival? (kulcsszavak alapján: „ár”, „nyitva”, „hol”, „időpont”, „fizetés”). Ha igen, a `mis-respuestas.md` szövegével válaszol.
4. **Ha nem egyezik:** azt válaszolja, hogy „Utánanézek, és hamarosan írok”, és **értesít téged** (Telegramon, e-mailben vagy egy sorral a táblázatodban) az ügyfél üzenetével.
5. **Feljegyzés:** minden új beszélgetés egy sort ad az utánkövető táblázatodhoz (Google Sheets vagy a CSV).
6. **Soha:** nem szed be pénzt, nem ígér határidőt, nem ad olyan árat, ami nincs az adatlapon, és nem válaszol panaszra.

📹 **2. videó · „A folyamat a Make-ben, elejétől a végéig”** (60 mp, gyorsítva): a forgatókönyv létrehozása, a WhatsApp webhook, a kulcsszavas szűrő, a válasz és az értesítés. *[helyőrző]*

### Mit kérj az asszisztenstől

- „Készítsd elő az adatlapot a WhatsApp-folyamathoz” → `flujos/ficha-del-flujo.md`, benne minden gyakori kérdés kulcsszavai, a válaszok szövege és az átadás szabálya, az adatlapodból.
- „Vezess végig a WhatsApp API aktiválásán” → lépésről lépésre végigvisz a developers.facebook.com oldalon, **úgy, hogy a csevegésbe egyetlen kulcsot sem kell beillesztened**: a kulcsok a Make-be vagy az n8n-be kerülnek, soha nem ebbe a mappába.

---

## 3. szint · Ami gondolkodik (a válaszokat Claude írja)

Ugyanaz, mint a 2-es szint, de a 3. lépésben a kulcsszavak helyett az ügyfél üzenete API-n keresztül Claude-hoz kerül, a **bot promptjával** (`flujos/prompt-del-bot.md`), amiben benne van az adatlapod és a szigorú szabályok. Claude a választ vagy a `DERIVAR` szót adja vissza, és a folyamat aszerint lép.

- API-kulcs: hozd létre költségkorláttal, és **a Make-ben vagy az n8n-ben** tárold, ne ebben a mappában (az `apis/LEEME.md` elmagyarázza, hogyan készíts kulcsot és állíts be korlátot).
- Költség: egy rövid válasz néhány forint. Havi 300 üzenetnél alig több, mint egy kávé.
- **Először árnyékban:** egy hétig Claude megírja a választ, de a folyamat **neked küldi el**, nem az ügyfélnek. Elolvasol 20–30-at, javítod a promptot, és csak utána hagyod, hogy válaszoljon.
- Amit a bot soha nem tesz meg, akkor sem, ha az ügyfél erősködik: nem ad az adatlapon kívüli árat, nem erősít meg időpontot (azt te vagy a naptárad teszi), és egészségről, pénzről vagy jogi kérdésről csak ennyit mond: „ezt személyesen beszéljük meg”.

📹 **3. videó · „Egy hét árnyékban, aztán magától”** (45 mp): hogyan olvasd el, mit válaszolt volna a bot, és hogyan javítsd a promptot. *[helyőrző]*

---

## Amit mindig megkérdeznek

- **Elveszítem a személyes WhatsAppomat?** Nem. A WhatsApp Business futhat ugyanazon a telefonon másik számmal, vagy a mostani számoddal (és a személyes átkerül egy másikra). Az API-hoz (2. szint) jobb egy külön szám, csak a vállalkozásnak.
- **És ha az ügyfél valami furcsát ír?** A bot azt mondja: „Utánanézek, és hamarosan írok”, és szól neked. Jobb egy rövid, igaz válasz, mint egy kitalált.
- **Küldhetek akciókat?** Igen, a Meta által jóváhagyott sablonokkal, üzenetenként fizetve, és csak annak, aki hozzájárult. Csak mértékkel: a letiltások rontják a számod minősítését.
- **Mi lesz az ügyfelek adataival?** A WhatsAppon és a táblázatodban maradnak. Ebbe a mappába csak a `clientes-privado/` alá kerüljenek.
