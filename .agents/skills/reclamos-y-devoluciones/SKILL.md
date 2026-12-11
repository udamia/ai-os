---
name: reclamos-y-devoluciones
description: Összegyűjt mindent, ami visszafizetéssel végződhet (panaszok a fizetési szolgáltatónál, e-mailek vagy üzenetek, amelyekben visszatérítést kérnek, vevők, akik mást vártak), mindegyikhez javaslatot tesz a saját kódjával, és csak kifejezett utasításra lép, egyesével, a megfelelő úton. Használd, amikor ilyeneket mondanak: „Van panasz?”, „R3 mehet a visszatérítés”, „Vissza akarja kapni a pénzét”, „Mást várt”, „Hány visszatérítés volt ebben a hónapban?”, és amikor a postafiók vagy egy privát üzenet panaszt továbbít.
---

# Panaszok és visszatérítések

**Egyetlen panasz se maradjon nyitva úgy, hogy senki nem nézte meg. Minden visszatérítés csak egyszer történjen meg, a megfelelő úton, anélkül hogy elvennénk a vevőtől, ami már az övé. Az üzenet pedig, amit kap, nyugtassa meg.** A panasz drága dolog: pénzbe, időbe és hírnévbe kerül.

## Amiről nincs alku

- **Visszatéríteni csak a tulajdonos kifejezett utasítására lehet, minden esetnél külön, soha nem egyszerre többet, és soha nem csak sejtésből.** A „Mind a hármat fizesd vissza” nem elég: egyenként kell megerősíteni, a saját kódjával.
- **Soha ne töröld a rendelést**, ha ezzel a vevő elveszíti a hozzáférést a termékhez vagy a szolgáltatáshoz: a pénzt visszaadod, a vevőnél pedig megmarad, amit kapott. (Szinte minden fizetési szolgáltatónál és webáruháznál a „törlés” és a „visszatérítés” két külön gomb.)
- **A fizetési szolgáltatónál nyitott panaszt a fizetési szolgáltatónál kell lezárni** (SimplePay, Stripe, PayPal, a webáruház): ha ott vita vagy egyeztetés van folyamatban, a máshonnan indított visszatérítést elutasítja, vagy kétszer számolja el.
- **A bank által indított visszaterhelést (chargeback) nem vitatjuk, és nem fizetjük vissza még egyszer:** az már visszaadott pénz. Feljegyzed, és mész tovább.
- Te, az asszisztens, megnézed a fizetési szolgáltatók adatait. **A visszatérítés gombját a tulajdonos nyomja meg**, kivéve ha van saját, kipróbált szkript, és a tulajdonos a kóddal együtt adja ki az utasítást.

## 1. lépés · Összegyűjtés

1. Honnan nézd: minden használt fizetési szolgáltató és webáruház panasz- vagy vitarészlege (a saját felületükön, vagy egy csak olvasható összekapcsolással). Ehhez jön minden, ami e-mailben (`casilla-de-soporte`), privát üzenetben vagy kommentben (`comentarios-y-dms`) érkezik, és visszakéri a pénzt, vagy mást várt.
2. Minden eset kap egy **R#** kódot (havonta folyamatos sorszám). Mellé: rendelés vagy fizetés, összeg és pénznem, termék, mit kér a vevő, és **mióta vár**. A nyilvántartás itt van: `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Ha egy esetet meg akarsz nézni: a sorát mutatod, kártyaadatok nélkül.

## 2. lépés · Mit javasolsz az egyes esetekben

| Eset | Mit javasolsz | Hol intézed |
|---|---|---|
| **Nyitott panasz vagy egyeztetés a fizetési szolgáltatónál** | „R1: visszautalom, mehet?”, mint amit meg fogsz csinálni, nem nyitott kérdésként. Kis összegért vitatkozni szinte mindig többe kerül | A fizetési szolgáltatónál |
| **Visszaterhelés a banktól** | Egy sor, ⏸️. Nem fizeted vissza, nem vitatod, nem írsz neki | Sehol |
| **Mást várt** (tárgyat, másik szolgáltatást) | Visszatérítés + rövid bocsánatkérő üzenet, **dupla jóváhagyással:** egy a visszatérítés előtt, egy az üzenet elküldése előtt | Ahol a fizetés beérkezett |
| **Visszakéri a pénzt nyitott panasz nélkül** („meggondoltam magam”, „nem jó nekem”) | A garanciális időn belül: kérésre visszatérítés, saját R# kóddal. Azon túl: a tulajdonos dönt esetről esetre; te hozod hozzá az adatokat (mikor vette, használta-e a terméket) | Ahol a fizetés beérkezett |
| **Panasz, de nem kéri vissza a pénzt** | Emberi válasz, még aznap, kézzelfogható megoldással (`casilla-de-soporte`, a piszkozat felépítése szerint). Ha 2 üzenetből nem oldódik meg, felajánlod a visszatérítést | E-mail vagy WhatsApp |
| **Kártyás vita a Stripe-on vagy hasonlón** | Felveszed a listára. Ha van egyértelmű bizonyíték (igazolt kézbesítés, használat), benyújtod; ha nincs, elfogadod. A tulajdonos dönt | A fizetési szolgáltatónál |

- **Ne kérdezz vissza**, hogy mit várt. Ha egyértelmű, megoldod; ha nem, a tulajdonos nézi meg.
- Ha nyilvánvalóan mást várt, a visszatérítés várakoztatás nélkül megy.

## 3. lépés · Mielőtt bármit csinálsz

1. **Visszafizették már?** Nézd meg élőben a fizetési szolgáltatónál és a `reclamos.csv` fájlban is. A kétszer elindított visszatérítés elajándékozott pénz.
2. **Az ellenőrző adatok:** megmutatod a tulajdonosnak a rendelést, az összeget, a pénznemet, a dátumot, a terméket, és azt, hogy van-e nyitott panasz, vagy „NINCS PANASZ”. Utána megkérdezed: „R3: visszautalom a teljes [összeg] összeget, mehet?”.
3. Az „R3 mehet a visszatérítés” utasításra csak azt az egyet hajtod végre, a teljes összegre (részleges visszatérítést külön kell kérni, pontos összeggel), és abban a pénznemben, amelyben fizetett.

## 4. lépés · A visszatérítés után

- Ellenőrizd élőben, hogy visszatérítettként látszik-e, és jelezd az eredményt.
- **A vevőnek szóló üzenet, külön utasításra** (a dupla jóváhagyás második fele): először bocsánatkérés, aztán a visszatérítés megerősítése azzal, hogy mennyi idő alatt jelenik meg a kártyáján (ezt a fizetési szolgáltató mondja meg, általában 5–10 munkanap), végül egy nyitva hagyott ajtó. Ha a termék a vevőnél marad, ezt természetes dologként mondd („Az útmutató továbbra is az Ön rendelkezésére áll.”). Az adatlapon beállított hangnemben, a vállalkozás aláírásával. Mindig piszkozatként.
- Ha a számlázás megkívánja, helyesbítő számla kell: írj be egy sort a `clientes-privado/pendientes.md` fájlba a könyvelőnek.
- Frissítsd a `reclamos.csv` fájlt, és ha van, a vevő sorát a `seguimiento.csv` fájlban.

## 5. lépés · A havi arány

„Hány visszatérítés volt ebben a hónapban?” → a havi visszatérítések a havi eladásokhoz képest, fizetési szolgáltatónként, a okokat csoportosítva. Ebből a számból látszik, hogy elvárásokkal van-e gond (amit az oldal vagy a hirdetés ígér, nem az érkezik meg), vagy a termékkel. Digitális terméknél 3–5% felett először az értékesítési oldalt érdemes megnézni.

## Szabályok

- [ ] A panaszok mindig elsők, minden átnézésnél és a reggeli összefoglalóban is.
- [ ] Nyitott panasz a fizetési szolgáltatónál: a visszatérítést tényként javasolod, nem kérdésként.
- [ ] Visszaterhelés: ⏸️, semmi más.
- [ ] Minden visszatérítéshez kifejezett utasítás kell, egyesével, a saját R# kódjával. Soha nem egyszerre többet.
- [ ] Soha ne törölj olyan rendelést, amellyel a vevő elveszíti a hozzáférést. Soha ne legyen részleges visszatérítés pontos összeg nélkül.
- [ ] Mielőtt bármit csinálsz, nézd meg, nem fizették-e már vissza.
- [ ] Mást várt: dupla jóváhagyás; a bocsánatkérő üzenetben nincs „ilyet nem csinálunk…” típusú mondat.
- [ ] Soha ne kerüljenek kártyaadatok a chatbe, a jelentésbe vagy fájlba.
- [ ] Nyugodt szóhasználat: az adatot úgy, ahogy van, a hangnemet dráma nélkül.
