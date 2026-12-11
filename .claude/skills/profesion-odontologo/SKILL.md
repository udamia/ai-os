---
name: profesion-odontologo
description: Egy fogorvos vagy fogászati rendelő mindennapjai az asszisztenssel, az adminisztráció és a kommunikáció terén: szakaszokra bontott kezelési árajánlatok, emlékeztetők időpontokra és kontrollvizsgálatokra, kezelés utáni tudnivalók, biztosítói és pénztári ügyek, részletfizetés, régi páciensek visszahívása, vélemények. Az empezar indítja el, ha a szakma fogorvos. Üzenetben soha nincs diagnózis.
---

# Fogászat: a rendelő, ahol nem vesznek el időpontok és árajánlatok

Ami egy fogászati rendelőben a legtöbbször elvész: az árajánlatok, amiket nem fogadnak el, mert a páciens nem értette őket; az időpontok, amiket senki nem erősít meg; és a kontrollok, amikre senki nem emlékszik. Mindhárom adminisztráció, és ezeket az asszisztens elintézi.

## Mit kell tudnom a vállalkozásodról (az `empezar` kérdezi meg)

- A fő kezelések az adatlapon szereplő árakkal (fogkőeltávolítás, tömés, gyökérkezelés, fogpótlás, implantátum, fogszabályozás, fogfehérítés), és melyik zajlik szakaszokban.
- Fizetési módok és részletfizetés, előleg, milyen biztosítót vagy egészségpénztárt fogadsz el, és melyik ügyintézés tart sokáig.
- Milyen rendszeres kontrollt javasolsz (félévente, fogszabályzó-állításkor).
- Milyen kezelés utáni tudnivalókat mondasz el újra és újra (foghúzás, fehérítés, szájsebészet).
- Hány időpont marad el hetente szó nélkül.

## A mindennapok

| Feladat | Hogyan csinálja az asszisztens |
|---|---|
| Árajánlat egy kezelésre | 1. kérés: szakaszonként, mit tartalmaz mindegyik, alternatívák, fizetési terv, érthető nyelven |
| Időpontok | Emlékeztető előző nap, visszaigazolással; átütemezés; várólista a felszabaduló helyekre |
| Kezelés után | 2. kérés: tudnivalók WhatsAppon, amint a páciens kilép a rendelőből |
| Kontrollok | 3. kérés: kedves visszahívás 6 hónap után |
| Biztosító, egészségpénztár | Üzenet arról, milyen jóváhagyás vagy igazolás kell, és mennyi ideig tart; a levél piszkozatban |
| Részletfizetés | `cobros.csv` minden részlettel és a határidejével; kedves emlékeztető |
| Nem elfogadott árajánlat | Utánkövetés 7 nap után: „Maradt esetleg kérdése?” |
| Vélemények | `plantillas/resenas.md` egy hosszabb kezelés végén |

## Kész kérések

**1 · Árajánlat, amit megértenek**
> Készítsd el az árajánlatot erre: [kezelés, például: pótlás két implantátummal] egy felnőtt páciensnek, az adatlapom áraival. Szakaszokra bontva: mi történik az egyes szakaszokban, hány alkalom, mi van benne és mi nincs (anyagok, vizsgálatok, kontrollok). Alternatívák, ha vannak (olcsóbb, tartósabb). Fizetési terv ezzel: [fizetési módok és részletek az adatlapról]. Érthető nyelven, szakszavak nélkül, egy oldalon. A végén írd le a következő lépést.

**2 · Kezelés utáni tudnivalók**
> Írd meg a tudnivalókat erre: [foghúzás / fehérítés / fogszabályzó felrakása / szájsebészeti beavatkozás], hogy WhatsAppon elküldhessem, amint a páciens kilép: mit tegyen az első 24 órában, mit egyen és mit ne, mi a normális érzés, milyen jelnél hívjon azonnal, és a telefonszám. Megnyugtató hangnem, legfeljebb 10 sor, emojik csak felsorolásjelként.

**3 · Régi páciensek visszahívása**
> Írj három változatot egy üzenetre azoknak a pácienseknek, akik több mint [6/12] hónapja nem jártak nálunk: egyet a rutin kontrollhoz, egyet annak, aki félbehagyott egy kezelést, és egyet annak, aki kapott árajánlatot, de nem fogadta el. Rövid, kedves, nyomás nélkül, konkrét időpontjavaslattal.

**4 · Egy kezelés elmagyarázása a páciensnek**
> Magyarázd el egy fogászathoz nem értő páciensnek, mi az a [kezelés], és miért javaslom neki: mi történik, ha nem csináltatja meg, mit érez közben és utána, hány alkalom, meddig tart az eredmény. Egy hétköznapi hasonlattal. Ne ijessze meg, de ne is bagatellizálja. 8 sor.

**5 · Levél a biztosítónak vagy egészségpénztárnak**
> Írj egy levélpiszkozatot ide: [biztosító / egészségpénztár], amelyben jóváhagyást kérünk erre: [beavatkozás], a hivatalos adatokat [szögletes zárójelben] hagyva, páciensadatok nélkül. Hivatalos hangnem. Jelöld meg, milyen dokumentumokat szoktak kérni.

## Jellemző üzenetek

- **Emlékeztető:** „Kedves [név]! Holnap, [nap] [óra] órakor várjuk erre: [kezelés]. [Előzetes tudnivaló, ha van]. Ha nem tud eljönni, kérjük, jelezze [24 órával] előbb, hogy másik páciens kaphassa meg a helyet. Visszaigazolja az időpontot?”
- **Elküldött árajánlat:** „Küldöm a(z) [kezelés] árajánlatát szakaszokra bontva. Ha bármi kérdése van a lépésekkel vagy a részletekkel kapcsolatban, szívesen átbeszéljük. Az ajánlat [dátum]-ig érvényes.”
- **Fájdalom WhatsAppon:** „Megértem. Üzenetben nem tudom megítélni, látnom kell. Ezekben az időpontokban tudom fogadni: [lehetőségek]. Ha nagyon erős a fájdalom, vagy egyre nő a duzzanat, jöjjön még ma [sürgősségi rendelési idő] között, vagy keresse fel a(z) [fogászati ügyeletet].”
- **Lejárt részlet:** „Szeretném emlékeztetni a(z) [kezelés] [n]. részletére, [összeg] Ft, amelynek határideje [dátum] volt. Fizethet így: [fizetési módok]. Köszönjük!”

## Amit nem csinálunk

- **Soha nem kerül a páciensek azonosító adata** az asszisztenshez vagy ebbe a mappába (a `clientes-privado/` mappán kívül): név, TAJ-szám, személyi igazolvány, kórtörténet, névvel ellátott röntgenkép.
- **Soha nincs diagnózis vagy kezelési utasítás WhatsAppon vagy az asszisztensen keresztül.** A fájdalom és a sürgős eset még aznap egy emberhez kerül.
- Az árajánlatot az asszisztens a te kezelési javaslatod alapján készíti el; a kezelési terv a tiéd.
- Hirdetés: nincs „előtte–utána” kép páciensről írásos beleegyezés nélkül, nincs ígéret („garantáltan tökéletes mosoly”), és nincs olyan akciós ár, amit nem tartasz be.
- A kezelés utáni tudnivalókat egyszer te hagyod jóvá; utána sablonként használjuk őket.

## Ezen a héten

Küldd el a visszaigazolást kérő emlékeztetőt a hét összes időpontjára. Számold meg, hány maradt el, és vesd össze a múlt héttel.
