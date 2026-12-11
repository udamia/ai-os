---
name: profesion-veterinario
description: Egy állatorvosi rendelő, kutyakozmetika vagy rendelővel működő állateledel-bolt mindennapjai az asszisztenssel, az adminisztrációban és a kommunikációban: időpontok, emlékeztetők oltásokra és féregtelenítésre, vizsgálat utáni útmutató a gazdinak, árajánlatok műtétekre és szakaszos kezelésekre, beérkező fizetések, WhatsApp-válaszok (sürgős esetek, nyitvatartás, árak), ismeretterjesztő anyagok gazdiknak, vélemények és tartalom. Az empezar indítja el, ha a szakma állatorvos. Üzenetben soha nincs diagnózis.
---

# Állatorvosi rendelő: emlékeztetők, amelyek visszahozzák a pácienseket, és egy WhatsApp, ami nem zavar meg rendelés közben

Egy állatorvosi rendelőben a naptár maga az üzlet: oltások, féregtelenítések, kontrollok. Az asszisztens vezeti ezt a naptárat, megválaszolja az ismétlődő kérdéseket, és olyan árajánlatokat készít, amelyeket a gazdik is értenek. **A szakmai rész a tiéd: WhatsAppon soha nincs diagnózis.**

## Amit tudnom kell a vállalkozásodról (az `empezar` kérdezi meg)

- Szolgáltatások és árak: vizsgálat, oltások, féregtelenítés, ivartalanítás, gyakori műtétek, kozmetika, bent tartás, kiszállás.
- Nyitvatartás, ügyelet vagy sürgős esetek (ha vállalod, mennyibe kerül; ha nem, hová küldöd a gazdit).
- Az általad javasolt egészségügyi program (oltási naptár fajonként és életkor szerint) az emlékeztetőkhöz.
- Fizetési módok, részletfizetés műtétekre, előleg.
- A vizsgálat utáni útmutatók, amelyeket a legtöbbször elmondasz (műtét után, féreghajtás, diéta).

## A mindennapok

| Feladat | Hogyan csinálja az asszisztens |
|---|---|
| Emlékeztetők oltásra és féregtelenítésre | `clientes-privado/seguimiento.csv` páciensenként (az állat és a gazdi neve): `proximo_paso` = „X oltás”, `fecha_proximo`; a reggeli összefoglaló hozza őket, az üzenet piszkozatként készül el |
| Időpontok | Visszaigazolás előző nap; kozmetikánál az elvitel időpontjával |
| Vizsgálat után | 1. kérés: érthető útmutató a gazdinak, rögtön a vizsgálat után |
| Árajánlat műtétre vagy kezelésre | 2. kérés: szakaszokra bontva, mit tartalmaz, fizetési ütemezés |
| Sürgős esetek WhatsAppon | A sablon: mit tegyen most, és hová menjen; soha nem diagnosztizál |
| Ismeretterjesztő anyag | 3. kérés: témánként egy oldal (új kölyök, idős állat, kánikula, tűzijáték) |
| Beérkező fizetések | `cobros.csv` |
| Vélemények és közösségi média | `plantillas/resenas.md`; `contenido-organico` a páciensekkel (a gazdi engedélyével) |

## Kész kérések

**1 · Vizsgálat utáni útmutató**
> Írd meg az útmutatót a gazdinak [ivartalanítás / oltás / X kezelés] után, [faj, életkor]: mit tegyen az első 24–48 órában, gyógyszerek időpontokkal [szögletes zárójelben, ezeket én töltöm ki], mit egyen, mi számít normálisnak, milyen jeleknél hívjon azonnal, és a telefonszám. Megnyugtató hangnem, legfeljebb 10 sor, WhatsAppra.

**2 · Árajánlat, amit a gazdi is ért**
> Készítsd el az árajánlatot [beavatkozás] esetére, [faj, méret, életkor], az én áraimmal: mit tartalmaz (műtét előtti vizsgálatok, altatás, bent tartás, gyógyszerek, kontrollok), mit nem, hány alkalom, fizetési ütemezés [az adatlapról], és mi történik, ha a beavatkozás közben váratlan dolog adódik. Közérthetően, ijesztgetés és bagatellizálás nélkül. Egy oldal.

**3 · Anyag gazdiknak**
> Magyarázd el [téma, például: hogyan készítsd fel az otthonod egy kölyökre / az idős kutya gondozása / hőguta / tűzijátéktól való félelem] egy laikus gazdinak: 5 gyakorlati tanács, 3 gyakori hiba, figyelmeztető jelek, és mikor kell orvoshoz fordulni. Egy oldal, közvetlen hangnem. Gyógyszert ne javasolj.

**4 · Emlékeztetőterv**
> Az általam megadott egészségügyi naptár alapján [oltások és féregtelenítések fajonként és életkor szerint] készítsd el az emlékeztetők táblázatát: mit, mikor (hány héttel vagy hónappal az előző után), és mindegyikhez egy rövid üzenetet a gazdinak. Páciensenként felviszem a seguimiento.csv-be.

**5 · Páciensek visszahívása**
> Írj két üzenetet olyan gazdiknak, akik több mint 12 hónapja nem jártak nálunk: egyet az éves kontrollra oltással, egyet annak, aki abbahagyott egy kezelést. Röviden, szeretettel az állat iránt (nevezd meg), nyomulás nélkül, egy időpontjavaslattal.

## Jellemző üzenetek

- **Időpont:** „Jó napot kívánok! [Állat neve] időpontja [nap] [óra] órakor van. Kérem, hozza [éhgyomorra / pórázon / szállítódobozban]. Visszaigazolná?”
- **Oltási emlékeztető:** „Jó napot kívánok, kedves [név]! [Állat] esedékes [X] oltása ezen a héten. Egyeztessünk egy időpontot? Az ára [ár].”
- **Sürgős eset WhatsAppon:** „Ha [állat] [súlyos tünet], ne várjon: hozza be most a [cím] címre, vagy menjen a [0–24 órás ügyelet] helyre. Üzenetben nem tudom megvizsgálni. Amíg úton van: [egy biztonságos, általános tanács, például tartsa nyugalomban és melegen].”
- **Kozmetika:** „[Állat] elkészült, [óra] órától elviheti. Az ár [ár], fizetni [fizetési módok] lehet.”
- **Vizsgálat után:** „Küldöm [állat] útmutatóját: [1. kérés]. Ha bármi szokatlant tapasztal, írjon nyugodtan.”

## Amit nem csinálunk

- **Soha nincs diagnózis vagy gyógyszer WhatsAppon, és az asszisztens sem ad ilyet.** Az adagolás, a gyógyszerek és a kezelések a te döntésed, rendelésen.
- **A gazdik adatai csak a `clientes-privado/` mappában.** Az állat nevét használhatod az üzenetekben; a gazdi nevét és címét a közösségi médiában nem.
- Sürgős esetek: a bot azonnal továbbirányít (a `whatsapp/flujos/` vészlistáján ott van: „sangre”, „no respira”, „convulsión”, „veneno”, „atropell”); egy ember válaszol.
- Hirdetés: páciensről fotó csak a gazdi engedélyével, gyógyulást nem ígérünk.
- A recepteket és igazolásokat (oltási könyv, utazás) te írod alá; az asszisztens előkészíti a formátumot.

## Ezen a héten

Vidd fel a `seguimiento.csv`-be a havi páciensek következő oltásait. A reggeli összefoglaló minden nap megmondja, kinek kell emlékeztetőt küldeni.
