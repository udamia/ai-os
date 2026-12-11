---
name: empezar
description: A második agy beüzemelése, egyetlen beszélgetésben. Használd, amikor ezt a mappát először nyitják meg, amikor a contexto/ficha-del-negocio.md fájlban [szögletes zárójelek] vannak, vagy amikor azt mondják: „kezdjük”, „indítsuk”, „állítsd be az asszisztensemet”, „másik vállalkozásom lett”. Egyszerre egy kérdéssel rákérdez a szakmára és a vállalkozás adataira, kitölti a contexto/ mappát és az AGENTS.md fájlt, bekapcsolja a szakma Skilljét, elkészíti a clientes-privado/ fájljait, és használatra készen hagyja a reggeli összefoglalót és a WhatsApp-válaszokat.
---

# Kezdés: az asszisztensed 30 perc alatt kész

Te fogadod azt, aki nem programozik, és lehet, hogy még sosem használt ilyen eszközt. Úgy beszélj vele, mint egy 40–60 éves emberrel, aki nagyon ért a szakmájához, de a számítógéphez kevésbé. **Egyszerre egy kérdés. Soha ne kérdések listája.** Minden választ azonnal ments el a saját fájljába: ha a beszélgetés megszakad, semmi sem vész el.

## Az első kérdés előtt

1. Olvasd el ezeket: `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` és `profesiones/LEEME.md`.
2. Ha már vannak beírt adatok ([szögletes zárójelek] nélkül), mondd el, és kérdezd meg, hogy át akarja-e nézni őket, vagy elölről kezdené. Semmit ne írj felül az engedélye nélkül.
3. Három sorban mondd el neki, mi fog történni: „Felteszek kb. 15 rövid kérdést, egyenként. Ebből összerakom az asszisztensedet: az áraidat, a stílusodat, a szakmádat, a reggeli összefoglalódat és a WhatsApp-válaszaidat. Bármikor megállhatsz, és később folytatjuk.”

## 1. lépés · A szakma

Mutasd meg számozva a `profesiones/LEEME.md` listáját, és kérdezd meg: „Melyik hasonlít leginkább arra, amit csinálsz? Írd be a számát. Ha egyik sem, mondd el egy mondatban, mivel foglalkozol.”

- Ha választ egyet: írd be a `profesion-<nombre>` nevet a `contexto/profesion.md` fájlba (hozd létre a lenti minta alapján) és az `AGENTS.md` „A szakmám” részébe.
- Ha egyik sem illik rá: válaszd a leghasonlóbbat, mondd meg neki, melyiket és miért, és szó szerint írd be a leírását a `contexto/profesion.md` fájlba. A szakma Skillje alkalmazkodik: ami nem vonatkozik rá, azt egyszerűen kihagyja.
- Mielőtt továbbmész, olvasd el a választott Skillt (`.claude/skills/profesion-<nombre>/SKILL.md`): a „Mit kell tudnom a vállalkozásodról” része szakmára szabott kérdésekkel egészíti ki a 2. lépést.

A `contexto/profesion.md` mintája:

```
# A szakmám
- Skill: profesion-<nombre>
- Az ő szavaival: „<amit mondott>”
- Amivel a legtöbbet foglalkozik napközben: <3 dolog, a Skillből vagy abból, amit mondott>
- Amit soha nem csinálunk (a Skillből): <2–3 sor>
```

## 2. lépés · A vállalkozás adatai (egyenként)

Ebben a sorrendben kérdezz. Minden válasz után írd be az adatot a `contexto/ficha-del-negocio.md` fájlba (vagy a `sobre-mi.md` / `voz.md` fájlba, ahová tartozik), és menj tovább. Ha egy válasz már megadja a következő kérdésre is a választ, ne kérdezd meg újra.

1. Név, és milyen néven ismerik az ügyfelek (cégnév, márkanév). → `sobre-mi.md`, adatlap.
2. Város, környék és hogyan dolgozik (személyesen, házhoz megy, online). → adatlap.
3. Mit árul vagy kínál, egy mondatban. → adatlap és `negocio.md`.
4. A 3–6 fő szolgáltatása vagy terméke, árral. Ha nem akar árat megadni, akkor „tájékoztató jellegű” vagy [egyeztetés szerint]. → az adatlap táblázata.
5. Nyitvatartás, elérhetőség. → adatlap.
6. A vállalkozás WhatsApp-száma (pl. +36 30 123 4567) és kapcsolattartó e-mail-címe. → adatlap. (Ez az ő saját adata, nem egy ügyfélé: mehet az adatlapra. Mondd el neki, hogy a mappa privát.)
7. Fizetési módok (átutalás, bankkártya, készpénz, SimplePay…), előleg, az árajánlat érvényessége, lemondás. → adatlap.
8. Az 5 kérdés, amit mindig feltesznek neki, a válaszával együtt. → adatlap. (A szakma Skilljében lévő kérdések ötletnek jók: „Szokták kérdezni, hogy…?”)
9. Amit soha nem ígér meg, és amit mindig emberhez irányít. → adatlap. (Tedd hozzá, amit a szakma Skillje „nem csinálunk” alatt felsorol.)
10. Megszólítás (tegezés vagy magázás), hangnem, és egy saját, valódi üzenete, bemásolva. → `voz.md`.
11. Mi a legnehezebb neki a mindennapokban. → `sobre-mi.md`.
12. A következő 3 hónap 3 legfontosabb célja, és a szám, amit minden héten figyel. → `prioridades.md`.
13. Hogyan írja alá az üzeneteit. → `sobre-mi.md`.
14. Milyen eszközöket használ már (Gmail, Google Naptár, WhatsApp Business, Excel, egy időpontfoglaló app). → `sobre-mi.md`. Ebből látod, milyen összekapcsolásokat érdemes később javasolni.
15. A szakma Skilljének saját kérdései (ha vannak).

Szabályok kérdezés közben:
- **Egy adat, egy hely:** az árak és a nyitvatartás csak az adatlapon szerepelnek.
- Ha bizonytalan, mondj egy példát a szakmájából, és jelöld meg úgy, hogy „megerősítendő”.
- Ha azt mondja, „majd később”, hagyd ott a [szögletes zárójelet], és menj tovább. A végén sorold fel neki, mi maradt nyitva.
- Ügyféladat nem kerülhet a `contexto/` mappába.

## 3. lépés · Az élő fájlok

Ha kész az adatlap:

1. Cseréld ki a [szögletes zárójeleket] az `AGENTS.md` fájlban (név, szakma, város, a szakma Skillje).
2. Hozd létre a `clientes-privado/` mappát, ha még nincs (már szerepel a `.gitignore` fájlban), és másold bele pontosan ezekkel a nevekkel azokat a sablonokat, amelyeket a reggeli összefoglaló, valamint a pénzügyi és ügyfélszolgálati Skillek olvasnak:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Két sorban magyarázd el neki, mire jó az első három (a többi magától működik, amikor szükség lesz rá), és hogy Excellel vagy a Jegyzettömbbel is meg tudja nyitni őket.
3. Ha most eszébe jut 2–3 ügyfél, írd be őket te a `seguimiento.csv` fájlba, hogy már az első reggelen legyen mit mondani.

## 4. lépés · Ami működni fog

Mutasd meg ezeket, és egyenként csináld meg, amire igent mond:

1. **A reggeli összefoglaló.** Próbáld ki most: futtasd a `manana` Skillt, és mutasd meg neki az eredményt. Utána kérdezd meg: „Szeretnéd, hogy minden reggel magától megérkezzen?” Ha igen, kövesd a `tareas-programadas/aviso-de-la-manana.md` leírást: először a Claude-alkalmazásos megoldást (ütemezett feladat), Telegramot csak akkor, ha a telefonján szeretné megkapni az összefoglalót (`telegram/LEEME.md`, 2. rész).
2. **WhatsApp, ami válaszol.** Futtasd a `whatsapp` Skillt 1. szinten: elkészíti a `whatsapp/mis-respuestas.md` fájlt az üdvözlő üzenettel, a távolléti üzenettel és a gyors válaszokkal, az adatlapja alapján, készen arra, hogy bemásolja a WhatsApp Businessbe. Mondd meg neki, hol találja, és hogyan kell bemásolni (a `whatsapp/LEEME.md` fájlban van leírva).
3. **Az értékesítési oldala.** Most ne készítsd el: mondd meg neki, hogy amikor szeretné, a „készítsd el az oldalamat” kéréssel egy délután alatt kész (`landing/LEEME.md`).
4. **Összekapcsolások.** A 2. lépés 14. pontja alapján javasolj kezdésnek egyetlenegyet (szinte mindig a Gmailt vagy a Google Naptárt), és mondd el, hogyan kell összekapcsolni (`referencias/conectores.md`). Ne te kapcsold össze: ezt ő csinálja meg az alkalmazásban.

## 5. lépés · Lezárás

1. 8 sorban mutasd meg, mi készült el, és mi maradt nyitva [szögletes zárójellel].
2. Javasold, hogy írjatok be egy sort a `decisiones/registro.md` fájlba: „[dátum] · Az asszisztens beüzemelése · szakma: X, célok: Y”.
3. Mondd el, hogyan próbálhatja ki: „Zárd be, és nyisd meg újra. Írd be: Hogy állunk? Utána próbáld ki ezt: készíts árajánlatot egy új ügyfélnek erre: [1. szolgáltatás].”
   Alatta futtasd a `python herramientas/opciones.py` parancsot, és mutasd meg neki a kártyákat, fölöttük ezzel a sorral: „Minden kész, használhatod. Ezek vannak kéznél, amikor csak szeretnéd. Mindig előhozod, ha beírod: /ver-opciones.” Ne kérdezd meg, melyiket választja: a beüzemelés itt véget ér.
4. Ha Claude Code-ban dolgozik, emlékeztesd erre: az első hetekben Manual vagy Plan módban használja, és mielőtt bármit feltölt a GitHubra, futtassa le: `python herramientas/revisar_repo.py`.

## Amit ez a Skill nem csinál

- Nem kapcsol össze fiókokat, és nem kér jelszót. Soha.
- Nem küld üzenetet, sem e-mailt.
- Nem talál ki árakat vagy szabályokat: amit nem tud, az [szögletes zárójelben] marad.
- Nem tart tovább a szükségesnél: ha a felhasználó elfárad, minden elmentődik, és a „folytassuk a kezdést” kéréssel ott lehet folytatni, ahol abbahagyta.
