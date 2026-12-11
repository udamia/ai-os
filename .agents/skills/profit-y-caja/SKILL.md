---
name: profit-y-caja
description: Mennyi pénzt hozott valójában a nap, a hét vagy a hónap: a ténylegesen beérkezett bevételek mínusz a ténylegesen kifizetett kiadások, termékenként vagy szolgáltatásonként és csatornánként, naprakész kasszával. Akkor használd, amikor ilyeneket mondanak: „Hogy megy?”, „Mennyit kerestünk ebben a hónapban?”, „Mennyi volt a tegnapi profit?”, „Vezesd fel a kasszába”, „Ez a szám nem stimmel”, „Mennyit hozott az egyes szolgáltatás?”, „Mennyi pénz van?”. Soha nem becsül: ha hiányzik egy adat, megmondja.
---

# Profit és kassza

**Profit = ami valóban bejött, mínusz ami valóban kiment.** Soha nem átlagból, soha nem rögzített árfolyammal, soha nem „nagyjából”. Ha egy forrás nem válaszol, a szám úgy jelenik meg, hogy az a forrás függőben lévőként van megjelölve, nem nullával és nem kitalált adattal.

## Hol vannak a számok

- **A kassza:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). A `tipo` értéke `ingreso` (bevétel) vagy `egreso` (kiadás). Ha Google-táblázatot használsz, ugyanez a felépítés, és az asszisztens az összekapcsoláson (Connector) keresztül olvassa.
- **A források:** a fizetési szolgáltató (SimplePay, Stripe, PayPal, a webshop), a bank, a készpénz, a házipénztár. Amit a fizetési szolgáltató „nettóként” mutat (a jutaléka levonása után), az jött be. A visszatérítések azon a napon vonódnak le, amikor megtörténnek.
- **A kiadások:** hirdetés (a hirdetési felület kimutatása, napról napra), alapanyagok, beszállítók, jutalékok, szállítás. A **havi fix költségek** (bérleti díj, bérek, előfizetések) nem a napi eredményből vonódnak le: a havi eredménybe kerülnek.

## Mielőtt számot mondasz

1. **Melyik nap és meddig.** A „Hogy megy?” a mai nap az eddigi állapotig; a „tegnapi” a lezárt nap. Ha nem mondják, akkor a mai.
2. **Soha nem korábbi számot.** Minden kérdésnél újra megnézed a forrást. Se a beszélgetésben szereplőt, se a kasszában lévőt nem veszed át.
3. **Ha van külföldi pénznem,** annak a forrásnak a napi tényleges árfolyamát használd, amelyet mindig használsz (mindig ugyanazt, és a sorba beírva). Ha nincs árfolyam, a szám az eredeti pénznemben jelenik meg, és ezt meg is mondod.

## P1 · A napi profit

```
💰 [nap] [dátum] · zárás [óra]

Beérkezett bevételek: [összeg] ([N] eladás · csatornánként: …)
Visszatérítések: −[összeg]
A nap kiadásai: −[összeg] (hirdetés [x] · alapanyag [y] · jutalék [z])
NAPI PROFIT: [összeg] 🟢/🔴

Termékenként vagy szolgáltatásonként: [mindegyik az eladásokkal, bevétellel, közvetlen kiadással és profittal, akkor is, ha 0]
Függőben: [a forrás, amely nem válaszolt, ha volt ilyen]
```

- **Minden termék vagy szolgáltatás szerepel, akkor is, ha 0.** Ha egy hiányzik, az rögzítési hiba, nem nulla.
- Ha két körben értékesítesz (belföld és külföld, két webshop, két pénznem), **mindegyiket külön, soha nem összekeverve**; alul az összesen, egyetlen pénznemben, a megadott árfolyammal.
- Egy hirdetésből jövő eladásokat aszerint számolod el, amit a fizetési szolgáltató vagy a webshop mutat (a rendelés forrása), nem aszerint, ami „úgy tűnik”.

## P2 · Felvezetés a kasszába

- Minden valós pénzmozgás egy sor. Az asszisztens a forrásokból javasolja őket; te jóváhagyod, ő beírja. Soha nem rögzít „saccra”.
- A bizonylat nélküli kiadás is bekerül, `comprobante` = „sin” (nincs) értékkel, és rákerül a könyvelőnek szóló listára.
- Egy lezárt napot nem írsz át: ha később érkezik egy visszatérítés vagy kiadás, **mai dátumú sorként kerül be, „a [nap] napra vonatkozik” megjegyzéssel**. Így megmarad a nyoma.

## P3 · A hét és a hónap

```
📊 [hónap]
Beérkezett bevételek · Visszatérítések · Közvetlen kiadások · MŰKÖDÉSI PROFIT
A hónap fix költségei (kategóriánként) · A HÓNAP EREDMÉNYE
Termékenként vagy szolgáltatásonként: táblázat
Csatornánként: táblázat
Ami a legtöbbet hozta · Ami a legkevesebbet · Mi változott az előző hónaphoz képest
```

- Mielőtt lezársz egy hónapot: legyen benne minden kiadás (előfizetések, banki díjak, befizetett adók). Az előfizetések listája a `contexto/ficha-del-negocio.md` vagy a `clientes-privado/suscripciones.md` fájlban van.
- Ha a saját zsebedből tettél be pénzt, az külön, „tulajdonosi befizetésként” szerepel, nem bevételként.

## P4 · „Mennyi pénz van?” (rögzített formátum)

```
ÖSSZESEN: [minden összege]
Szabad pénz (ma elérhető): bank [x] · fizetési szolgáltatónál már jóváírva [y] · készpénz [z]
Befolyó: fizetési szolgáltatónál még jóváírásra vár [a] · ügyfelek tartozása [b] (a clientes-privado/cobros.csv alapján)
Ezen a héten fizetendő: [c]
```

## P5 · Egy szám, ami nem stimmel

1. Honnan jön az egyes változat (melyik forrás, melyik zárási időpont).
2. Újra megnézed az élő forrást.
3. A szokásos okok: bruttó kontra nettó (a fizetési szolgáltató levonja a jutalékát), a hirdetési fiók napja kontra a te napod (időzónák), kétszer számolt eladás (a webshop és a fizetési szolgáltató ugyanaz a befizetés), egy már levont visszatérítés.
4. Három sorban válaszolsz: a szám, honnan jön, és miért tér el.

## P6 · Ellenőrzés (havonta egyszer, 20 perc)

Minden forrást összevetsz a kasszával: fizetési szolgáltató, bank, készpénz, hirdetési felület. Táblázat forrásonként, eltéréssel és okkal. Amire nincs magyarázat, azt így is mondod.

## Szabályok

- Profit = valós bevételek mínusz valós kiadások. Semmi becslés.
- Ugyanazt a befizetést soha nem számolod kétszer (webshop és fizetési szolgáltató).
- Körök és pénznemek külön; az összesen a megadott árfolyammal.
- Minden termék szerepel, akkor is, ha 0.
- Ha nincs forrás: „nincs adat”, soha nem nulla.
- Ez a Skill olvassa és vezeti a kasszát. Fizetési szolgáltatókhoz nem nyúl, pénzt nem mozgat, nem fizet.
- Ügyféladatok csak a `clientes-privado/` mappában. A vállalkozás számait nem küldöd el Telegramon vagy e-mailben, hacsak nem kéred.
