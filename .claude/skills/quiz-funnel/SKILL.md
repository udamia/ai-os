---
name: quiz-funnel
description: Elkészít egy értékesítő kvízt (15–25 képernyő, ami felméri a helyzetet, és az ajánlatodnál ér véget) vagy egy szűrő kvízt (8–12 kérdés, utána jön az oldal), a képernyők forgatókönyvével, a képekkel, az összehangolt ajánlattal és lépésenkénti méréssel. Akkor használd, ha ilyeneket mondanak: „készíts egy kvízt”, „egy tesztet az oldalamra”, „csináld meg kvíznek”, „hol morzsolódnak le az emberek a kvízben”, „mérd meg a kvízt”. Előbb egy egyszerű oldallal próbáld ki; a kvíz felerősít, de nem ment meg.
---

# Quiz funnel

Egy kvíz akkor hoz több vásárlót egy oldalnál, ha az ügyfél problémáját „fel lehet mérni” (milyen a bőrtípusod?, mi akaszt el a számítógépnél?, melyik adózási forma éri meg neked?), a terméket a kvízen belül el lehet magyarázni, és az ár alacsony. Ha nem teljesül mindhárom, akkor ez csak egy oldal kérdésekkel, és jobb a `landing-de-venta`.

## A két felépítés

| Módszer | Mikor | Képernyők |
|---|---|---|
| **1 · A kvíz elad** | A kvízen belül elmagyarázható, és alacsony az ár | 15–25, egyenesen az ajánlathoz és a fizetés vagy a WhatsApp gombjához |
| **2 · A kvíz szűr** | Egyedi szolgáltatás, magas ár, beszélni kell | 8–12 kérdés, utána egy oldal vagy a WhatsApp az eredménnyel |

Alapból: 1, ha valami digitálisat vagy szabványosat árulsz; 2, ha szakmai szolgáltatást.

## Megállók

| 🛑 | Mit kell jóváhagyni | Mit küldünk |
|---|---|---|
| Q0 💲 | Az ajánlat összefoglalója: mit, kinek, mennyiért, mit NEM ígérünk, milyen hangon | Az összefoglaló az üzenetben (`brief-angulo-oferta`) |
| Q1 | A megközelítés, az ügyfél saját szavaival, és egy a szakmádban már működő kvíz szétszedése | 5 sor és a fájl |
| Q2 | A képernyők forgatókönyve, szövegben | `trabajos/<quiz>/guion.md` |
| Q3 | A képernyők telefonszélességben, szakaszonként | Képernyőképek vagy PDF |
| Q4 | A válaszlehetőségek képei: előbb egy minta, aztán mind | Kép és lap |
| Q5 💲 | Az ajánlat összehangolva a fizetéssel: nevek, bónuszok, garancia és ár ugyanaz a kvízben és a fizetési oldalon | Rövid táblázat |
| Q6 | A teljes próba elejétől végéig | Jegyzőkönyv 🟢 és 🔴 jelekkel |
| Q7 | Közzététel | Csak kifejezett utasításra |

## A forgatókönyv hét szakasza (a sorrend számít, nem a képernyők száma)

1. **Belépés:** a hirdetés ígérete megismételve az 1. képernyőn („Tudd meg 2 perc alatt, hogy…”). Egy „Kezdés” gomb.
2. **Csoportosítás:** 1–3 kérdés arról, ki ő (életkor, helyzet, foglalkozás). Képernyőnként egyetlen gondolat, legfeljebb 6 lehetőség, mindegyikhez egy önálló kép.
3. **Gondok:** 3–5 kérdés arról, mi a baja. Minden 3. után egy rövid, megnyugtató képernyő („Nyugi: aki ezt válaszolja, annak 70%-a ugyanígy van vele, és van rá megoldás”). Soha ne állíts semmi egészségügyit vagy személyeset valódi diagnózisként.
4. **Vágy:** 1–2 kérdés arról, hová szeretne eljutni.
5. **Hitelesség és bizonyíték:** csak ellenőrizhető képesítéssel és valódi, engedéllyel használt véleményekkel. Ha ez nincs, kimarad.
6. **Töltés és eredmény:** egy „rendezzük a válaszaidat” képernyő (soha nem „elemezzük”: ez nem orvosi vizsgálat), és az eredmény saját névvel („A te típusod: a rendszerető, akit megakaszt a technika”), amiről elmondjuk, hogy a válaszaiból jött ki.
7. **Ajánlat:** mit tartalmaz, melyik típusnak szól, az ár a fizetési oldalról beolvasva (nem kézzel beírva), garancia, egyetlen gomb.

Szöveg: egyetlen, valódi szám a társadalmi bizonyítékhoz; nincs emoji a hitelességnél, az eredménynél és az árnál; végig egyféle megszólítás; ha a nyelv megkívánja, a nem a válasz szerint igazodjon.

## Technika (amitől működik)

- Minden képernyőn egyetlen továbblépő gomb. Két továbblépési mód képernyőket ugrat át.
- A válaszok a böngésző munkamenetében tárolódnak, és az eredmény ezekből számolódik, nem véletlenszerűen.
- **Az árat a fizetési oldalról olvassuk be**, nem írjuk be a kvízbe: így egyetlen helyen kell átírni.
- A hirdetés paramétereit (honnan jött) továbbadjuk az utolsó gombnak: enélkül nem tudod, melyik hirdetés hozta az eladást.
- A válaszlehetőségek képei: önálló fotók szöveg és felület nélkül, feltöltve oda, ahol a kvíz fut, soha nem más oldalról belinkelve.
- Ha kvízkészítő eszközzel csinálod (több kód nélküli is van), kövesd az eszköz szerkesztőjét; ha az asszisztens készíti HTML-ben, képernyőnként egy fájl, és egy automatikus próba, ami minden utat végigjár.

## Q6 · A próba közzététel előtt

- Járd végig a teljes kvízt 3 különböző úton telefonon: semmi hiba, semmi nem működő gomb, az eredmény változik a válaszok szerint.
- Árképernyő: helyes szám, forintban (Ft); ékezetes névvel és idézőjelekkel a mezőkben; a visszalépés és az újratöltés nem ront el semmit.
- Valódi próbavásárlás vagy -küldés elejétől végéig (a saját bankkártyáddal vagy egy 100%-os kuponnal).

## Mérés és javítás (amit szinte senki nem csinál)

| Lépés | Irányadó cél |
|---|---|
| Belép → elkezdi | ≥ 60% |
| Befejezi a kvízt | ≥ 50% |
| Megadja az e-mail-címét (ha kérjük) | A befejezők ≥ 40%-a |
| Eredmény → fizetés gomb | ≥ 25% |
| Fizetés → vásárlás | ≥ 10% |

Döntési szabályok, sorrendben: a látogatásonkénti eladásra optimalizálunk, nem a befejezésre · az 1. képernyőnél esnek ki → az 1.-t újraírjuk · félúton esnek ki → az a kérdés felesleges · sokan befejezik, de kevés az eladás → az eredmény és az ajánlat a gond · az e-mailtől a vásárlásig 3% alatt → az ajánlat a gond, nem a forgalom. **Próbánként egyetlen változó**, feljegyezve a `trabajos/<quiz>/pruebas.csv` fájlba (dátum, mi az A, mi a B, mérőszám, eredmény, döntés). Várj 2–3 napnyi forgalmat, mielőtt bármihez nyúlsz.
