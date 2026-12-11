---
name: lanzar-producto
description: Az anya-Skill egy új termék vagy szolgáltatás elindításához, az első ötlettől az első megismételhető eladásig: összeállítja a 14 elemből álló ellenőrzőlistát egy estado.md fájlban, és sorban meghívja mindegyik leány-Skillt, három saját megállóval (indulás, kilépés az értékesítésbe, az első eladás, ami megismétlődik). Akkor használd, ha ilyesmit mondanak: „indítsd el X-et”, „kezdjük, új termék jön”, „mi hiányzik még X-nek az induláshoz?”, „X ellenőrzőlistája”, „hogy áll az indulás?”.
---

# Termék vagy szolgáltatás indítása

Ez egy anya-Skill: **nem ő készíti el az elemeket, hanem sorba rendezi őket.** Minden elemet a saját leány-Skillje készít el, a saját megállóival. Ennél van az ellenőrzőlista, ez tudja, mi jön, és mi kire vár. Három saját megállója van: LP0 (indulás), GO (kilépés az értékesítésbe) és W (az első eladás, ami megismétlődik).

## 0. lépés · Nézd át, ami már megvan

`trabajos/<producto>/` (lehet, hogy egy már elkezdett indítás), `contexto/`, `decisiones/registro.md`, és a hasonló termékek, amiket már eladtál. Egy sorban: mi van meg, és melyik elemnél indulsz.

## 1. lépés · 🛑 LP0 · Indulás (legfeljebb 3 kérdés, választható lehetőségekkel)

- **Mi ez:** szolgáltatás, kézzelfogható termék, digitális termék (útmutató, tanfolyam) vagy előfizetés.
- **Márka:** a megszokott vagy egy új.
- **Piac az induláshoz:** csak egy (a városod, az országod vagy egy másik nyelvű közönség). Soha nem „mindenki”.
- **Mód:** kipróbálós, minimális változat (olcsó, gyors) vagy a teljes változat. Ajánlott: először olcsón kipróbálni.
- **Belépési költség** napokban és forintban, rögtön az elején kimondva.

## 2. lépés · Az ellenőrzőlista az `estado.md` fájlban

| # | Elem | Leány-Skill | Kész, amikor |
|---|---|---|---|
| LP1 | Brief, lehetőségek és forma | `brief-angulo-oferta` (P0 és a 10 kérdéses ellenőrzés) | a brief jóváhagyva; az ítélet: MEHET TOVÁBB |
| LP2 | Kutatás és minta | `investigacion-y-contenido` 1. lépés, `viralidad`, ha videó is lesz | 3–5 példa arra, ami elkel, milyen formában és milyen megközelítéssel |
| LP3 | Név és megközelítés | `brief-angulo-oferta` P1 | a döntés feljegyezve |
| LP4 | Ajánlat és ár | `brief-angulo-oferta` P2 és 💲 | az ajánlat a végösszeggel; az ár bekerült az adatlapba |
| LP5 | Márka és közösségi oldalak (ha új) | `contenido-organico` (bemutatkozás, legalább 3 bejegyzés) | a profil ne legyen üres, amikor megérkeznek az emberek |
| LP6 | Tartalom vagy a szolgáltatás köre | `investigacion-y-contenido` (megaprompt) vagy a leírt szolgáltatási kör | írásban, mi van benne és mi nincs |
| LP7 | Megjelenés és borító vagy fő kép | `tapas-y-mockups` | jóváhagyott stílus és fő kép |
| LP8 | Maga a termék | `ebook-de-cero`, ha digitális; szolgáltatásnál a folyamat leírása és az anyagok | kész az átadásra vagy a szolgáltatásra |
| LP9 | Bónuszok, mockupok, „minden, ami benne van” | `tapas-y-mockups` | a csomag képei |
| LP10 | Társadalmi bizonyíték és értékesítési forma | alapból egy egyszerű oldal; `quiz-funnel` vagy `video-de-venta-y-testimonios`, ha a szakma megkívánja | valódi vásárlói vélemények, vagy őszinte rész nélkülük |
| LP11 | Értékesítési oldal | `landing-de-venta` + `evaluar-landing` (RENDBEN) | közzétéve és telefonon is ellenőrizve |
| LP12 | Fizetés és átadás | a fizetési szolgáltatód vagy webáruházad (például SimplePay vagy bankkártyás fizetés), a fizetés kipróbálva egy valódi vásárlással | elejétől a végéig: fizetés, megérkezés, a visszaigazoló e-mail |
| LP13 | Csatorna, amin az emberek jönnek | WhatsApp (`whatsapp`), közösségi oldalak (`contenido-organico`), hirdetések (`guiones-y-copys` az anyagokhoz; a feltöltést a felületre a tulajdonos végzi) | legalább egy csatorna működik a GO napján |
| LP14 | Számok olvasása és az első megismételhető eladás | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | W megálló vagy „nem igazolódott” |

**Sorrend és párhuzamos munka:** LP1-től LP4-ig sorban, egymás után (megközelítés és ajánlat nélkül nincs mit elkészíteni). LP13 akkor indul, amikor már megvan a megközelítés és a fő kép: a csatornák anyagai készülnek, miközben a termék és az oldal is készül. LP5 az LP11 előtt. LP11 és LP12 együtt, és mindkettő a GO előtt.

Minden elem: 🟢 kész és ellenőrizve · 🟡 a tulajdonosra vár · 🔴 elakadt · ⚪ még nem kezdődött el · ⏸️ szándékosan leállítva.

## 3. lépés · 🛑 GO · Kilépés az értékesítésbe (sorrendben)

Mindennek 🟢 állapotban kell lennie, mielőtt egyetlen forintot is költesz arra, hogy embereket hozz:

- [ ] LP11: az oldal ellenőrizve (RENDBEN) és közzétéve.
- [ ] LP12: egy valódi próbavásárlás vagy próbarendelés elejétől a végéig lefutott; a visszaigazoló e-mail vagy üzenet rendben megérkezik.
- [ ] LP13: a csatorna kész (WhatsApp-válaszok, 3 bejegyzés, vagy a hirdetések megírva és átnézve).
- [ ] Amit az oldal, a hirdetés és a fizetési oldal ígér, az benne is van a termékben.
- [ ] `clientes-privado/` mappában az utánkövetés és a beérkező fizetések fájljai készen állnak.

A GO után bekapcsol a csatorna. Egy sor a `decisiones/registro.md` fájlba.

## 4. lépés · A számok olvasása

Minden nap 10 perc (`manana` Skill + `profit-y-caja`): hányan jöttek, hányan kérdeztek, hányan vásároltak, mennyibe került idehozni őket. Csatornánként, és ha vannak hirdetések, hirdetésenként is (költés, eladások, egy eladás költsége). **A számok mindig a forrásból jönnek, sosem emlékezetből.**

- Ha jönnek emberek, de nem kérdeznek: az oldallal van baj.
- Ha kérdeznek, de nem vásárolnak: az ajánlattal vagy az árral.
- Ha vásárolnak, de panaszkodnak: a termékkel, vagy azzal az elvárással, amit az oldal keltett.
- Ha senki nem jön: a csatornával.

Egyszerre csak egy dolgot változtass.

## 5. lépés · 🛑 W · Az első eladás, ami megismétlődik

A mérce: **legalább 4 eladás ugyanabból a csatornából vagy hirdetésből, és egy eladás költsége kisebb, mint az eladásonkénti haszon** (`brief-angulo-oferta`, valódi számok). Ekkor van valami, ami működik.

Ha megvan a W:
1. Elmented a mintát: melyik hirdetés vagy üzenet, melyik megközelítés, melyik közönség, melyik oldal. Ez a nyerő változatod, ezt csiszolod tovább.
2. Lassan növeled: több keret arra, ami működik (2–3 naponta 20 %-kal, amíg nyerő marad), és soha nem változtatsz három dolgot egyszerre.
3. Csak ezután jöhet a második piac vagy a második csatorna.

## 6. lépés · Ha még nem igazolódott

Zárásként a csatornánkénti táblázat és a tanulságok. **A következő lépés a három közül egy, és a tulajdonos dönt:** másik megközelítés (`brief-angulo-oferta` 3. lépés, szabad megközelítések) · másik értékesítési forma · szüneteltetés. Ami szünetel, az szünetel. Mikor mondod ki, hogy „nem igazolódott”: ha az összes költés eléri egy eladás hasznának kétszeresét, és egyetlen eladás sincs, vagy ha 7 nap alatt semmi jel nem jön.

## A kártya („hogy áll X?”)

```
📦 [termék] · indítás ([dátum])
🟢 LP1–LP4 · brief, minta, megközelítés és ajánlat
🟡 LP7 borító · a jóváhagyásodra vár a B változathoz
⚪ LP8 termék · a borító után indul
🟡 LP13 csatorna · WhatsApp-válaszok készen, 3-ból 2 bejegyzés
Következő: hagyd jóvá a borítót
```
