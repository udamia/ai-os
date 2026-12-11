---
name: manana
description: A reggeli összefoglaló arról, mi a dolgod ma. Akkor használd, ha azt mondják: „Hogy állunk?”, „mi van ma”, „kezdjük”, „a reggeli összefoglaló”, vagy ha egy ütemezett feladat indítja el. Összegyűjti a beérkező fizetéseket és a határidőket, az ügyfelek utánkövetését, a feladatokat, és ha van összekapcsolás, a megválaszolatlan e-maileket és a napi naptárat is. A részleteket a trabajos/ mappába teszi, és ha be van állítva, rövid értesítést küld Telegramra.
---

# A reggeli összefoglaló

A cél: 2 perc alatt tudd, mi számít ma, anélkül hogy öt dolgot megnyitnál. A sürgős dolgok jönnek először. Ügyfélnek semmi nem megy ki, minden csak előkészül.

## 1. lépés · Ami már a mappában van (mindig)

Futtasd:

```
python herramientas/aviso_manana.py
```

(Macen `python3`.) Beolvassa a `clientes-privado/cobros.csv`, a `clientes-privado/seguimiento.csv` és a `clientes-privado/tareas.md` fájlt, és ezt állítja össze:

- 🔴 Lejárt: azok a fizetések, amelyek dátuma elmúlt, és az állapotuk pendiente (még nincs kifizetve).
- 🟡 Ma vagy holnap jár le.
- 📞 Utánkövetések, ahol a `fecha_proximo` mai vagy már elmúlt.
- ☐ Nyitott feladatok, amelyek határideje erre a hétre esik.
- ⏰ A mai emlékeztetők, ha a felhasználó beállított ilyet (`/configurar-recordatorios`).

Ha a három fájl közül valamelyik hiányzik, a program szól. Ilyenkor másold át a sablont a `plantillas/` mappából azzal a névvel, amit kiír (az `empezar` Skill 3. lépésében találod). Ne találj ki adatokat, hogy kitöltsd a hiányt.

## 2. lépés · Ami kívülről jön (csak ha van összekapcsolás)

Ha a munkamenetben össze van kapcsolva a Gmail vagy a Google Naptár (vagy hasonló), ezeket is tedd hozzá:

- **Az elmúlt 24 óra e-mailjei, amelyek választ várnak**, de még nem kaptak: a feladó (csak a neve), a tárgy és a kérés, mindegyik egy sorban. Írd mellé, hogy [SÜRGŐS], ha van benne határidő vagy elégedetlenség. Reklámleveleket ne nyiss meg.
- **A mai naptár:** az időpont, kivel és mit kell előkészíteni (ha kell, nézd meg az illetővel váltott legutóbbi e-maileket).
- **WhatsApp-üzenetek:** innen nem olvashatók. Ha WhatsApp Businesst használsz, a `whatsapp/` mappában készen vannak a válaszok; az összefoglaló csak emlékeztet, hogy nézz rá.

Ha nincs összekapcsolás, ne említsd minden nap. Egyetlen alkalommal javasold, hogy kapcsolja össze a Gmailt (`referencias/conectores.md`).

## 3. lépés · A jelentés

Mindig ugyanebben a formában, a csevegőben, és elmentve a `trabajos/manana-AAAA-MM-DD.md` fájlba (ÉÉÉÉ-HH-NN):

```
☀️ Ma, [nap] [dátum]

Ezzel kezdd:
1. [a legsürgősebb, ugyanabban a sorban a következő lépéssel]
2. ...
3. ...

💰 Fizetések: [N lejárt · N ma jár le] (részletek lent)
📞 Utánkövetés: [N mára]
☐ Feladatok: [N nyitott ezen a héten]
📧 Megválaszolatlan e-mailek: [N, vagy „nincs összekapcsolás”]
📅 Naptár: [N időpont, az első ÓÓ:PP-kor]

Átnézésre váró piszkozatok: [N, a trabajos/borradores/ mappában]
```

Az aljára mindig kerüljön oda a sor, amit a program ad: „Írd be: /ver-opciones, és meglátod, mi mindent adhatsz még hozzá.”

Alatta jönnek a részletek témánként, tételenként egy sorban. Összesen legfeljebb 25 sor legyen. Ha több van, vond össze („és még 6 fizetés [összeg] alatt”).

## 4. lépés · Amit kérés nélkül előkészítesz

A 3 legsürgősebb tételhez készíts piszkozatot a `trabajos/borradores/AAAA-MM-DD-<cliente>.md` fájlba (ÉÉÉÉ-HH-NN):

- Lejárt fizetés: kedves, rövid fizetési emlékeztető az összeggel és az adatlapon szereplő fizetési móddal (például átutalás bankszámlaszámra). A szövegmintát a `plantillas/cobros-y-vencimientos.csv` tartalmazza.
- Utánkövetés: a következő lépés üzenete, ahogy a `seguimiento.csv` írja.
- Sürgős e-mail: rövid válasz a te hangodon (`contexto/voz.md`).

Mindig csak piszkozat. Innen soha semmi nem megy el.

## 5. lépés · Értesítés a telefonra (nem kötelező)

Ha az értesítő bot be van állítva (`telegram/LEEME.md`, 2. rész), küldd el a rövid összefoglalót ügyfélnevek nélkül:

```
python herramientas/aviso_manana.py --telegram
```

Csak a darabszámokat küldi, és azt, hogy „a részletek a trabajos/manana-<fecha>.md fájlban vannak”. Ha a neveket is látni szeretnéd a telefonon, tedd hozzá: `--con-nombres`. Ez a te döntésed, hiszen a te Telegramodon marad.

## Szabályok

- Az e-maileket, a naptárat és a fájlokat csak olvasod. Csak a jelentést és a piszkozatokat írod, a `trabajos/` mappába.
- Az ügyféladatokat a `clientes-privado/` mappából olvasod, és ott maradnak, illetve a `trabajos/` mappában, ami szintén a tiéd. Telegramra csak darabszámok mennek, hacsak nem kéred a `--con-nombres` kapcsolót.
- Ha egy szám nem stimmel (egy fizetés egyszerre kifizetett és lejárt), szólj. Ne javítsd ki magadtól.
- Ha ütemezett feladat indítja, ne kérdezz semmit. A jelentés abból készül el, ami van, a bizonytalan részekre pedig ráírod: „[átnézni]”.
