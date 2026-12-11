# A WhatsApp-válaszaim

A `whatsapp` Skill tölti ki a `contexto/ficha-del-negocio.md` alapján. Minden a te hangodon (`contexto/voz.md`). Minden válasz rövid: 2–5 sor, legfeljebb egy emoji. Ha valami változik az adatlapon, kérd ezt: „frissítsd a válaszaimat”.

## Vállalkozói profil

- **Név:** [cégnév]
- **Leírás (legfeljebb 139 karakter):** [mivel foglalkozol és kinek, egy mondatban]
- **Kategória:** [a WhatsApp listájából a legközelebbi]
- **Cím:** [vagy „online ügyintézés”]
- **Nyitvatartás:** [az adatlapról]
- **Weboldal vagy közösségi oldal:** [az adatlapról]

## Üdvözlő üzenet

> [Szokásos köszönés]! [Név] vagyok, a(z) [cégnév] képviseletében. Írja meg, miben segíthetek, és hamarosan válaszolok. Ha gyorsabban szeretné: 1️⃣ árak · 2️⃣ nyitvatartás és cím · 3️⃣ időpont vagy árajánlat kérése.

## Távolléti üzenet

> Jó napot! Köszönjük, hogy írt a(z) [cégnév] számára. Most nyitvatartási időn kívül vagyunk ([nyitvatartás az adatlapról]). Hagyja itt a kérdését, és [a következő munkanapon reggel] válaszolok. Ha sürgős: [mit tegyen, vagy „írjon nyugodtan, és amint tudjuk, megnézzük”].

## Gyorsválaszok (gyorsparancs → szöveg)

| Gyorsparancs | Mikor | Szöveg |
|---|---|---|
| `/precios` | Megkérdezik, mennyibe kerül | [Rövid lista az adatlapon „fix” árú szolgáltatásokból. A tájékoztató árak: „-tól”. A végén: „Készítsek Önnek személyre szabott árajánlatot?”] |
| `/horarios` | Nyitvatartás | [nyitvatartás az adatlapról] |
| `/ubicacion` | Hol találhatók | [cím + „küldöm a helyadatot” vagy „online dolgozunk / házhoz megyünk X környékén”] |
| `/turno` | Időpontot vagy látogatást szeretnének | [Kérj 2–3 nap- és időpontjavaslatot, vagy küldd a foglalási linkedet, ha van. „Amint beírtam, visszaigazolom.”] |
| `/presupuesto` | Árajánlatot kérnek | [A 3 kérdés, ami az árazáshoz kell. „Ezek alapján [határidő] belül küldöm az árajánlatot.”] |
| `/pago` | Hogyan lehet fizetni | [fizetési módok és előleg az adatlapról] |
| `/datos` | Adatok az átutaláshoz | [bankszámlaszám, számlatulajdonos neve; csak ha WhatsAppon is meg szoktad adni] |
| `/faq1` | [1. gyakori kérdés] | [válasz] |
| `/faq2` | [2. gyakori kérdés] | [válasz] |
| `/faq3` | [3. gyakori kérdés] | [válasz] |
| `/faq4` | [4. gyakori kérdés] | [válasz] |
| `/faq5` | [5. gyakori kérdés] | [válasz] |
| `/confirmo` | Időpontot vagy munkát erősítesz meg | [„Rendben, akkor [nap], [óra], [hely]. Ha bármi változik, kérem, [24 órával] előbb szóljon.”] |
| `/recordatorio` | Előző nap | [„Emlékeztetőül: holnap, [nap] [óra]-kor [időpont/látogatás]. Megerősíti?”] |
| `/cobro` | Lejár egy fizetés | [a `plantillas/tareas.md` mintája, a helyzethez igazítva] |
| `/seguimiento` | Árajánlatot küldtél, és nem válaszolt | [„Jó napot, [név]! Meg tudta nézni az árajánlatot? Ha kérdése van, szívesen segítek. [dátum]-ig érvényes.”] |
| `/gracias` | Elkészültél egy munkával | [köszönet + véleménykérés a `plantillas/resenas.md` alapján] |
| `/nose` | Nem tudod a választ | [„Jó kérdés! Utánanézek, és hamarosan írok Önnek. Rendben?”] |
| `/reclamo` | Valaki panaszkodik | [„Sajnálom, hogy így történt. Kérem, írja le, pontosan mi történt, és még ma megoldjuk.” Innentől te viszed, kézzel.] |

## Amit az asszisztens ide nem ír

- Olyan árat, ami nincs az adatlapon.
- Eredményre, rajtad kívül álló határidőre vagy diagnózisra vonatkozó ígéretet.
- Ügyféladatot.
