---
name: whatsapp
description: Beállítja, hogy a WhatsApp a vállalkozásod adatlapján szereplő árakkal, nyitvatartással és hangnemben válaszoljon. Akkor használd, ha ilyeneket mondanak: „készítsd el a WhatsApp-válaszaimat”, „a WhatsApp, ami magától válaszol”, „üdvözlő üzenet”, „gyors válaszok”, „WhatsApp-botot szeretnék”, „készítsd elő az adatlapot a folyamathoz”, „írd meg a bot promptját”. Az 1. szint a whatsapp/mis-respuestas.md fájlt írja meg; a 2. szint a folyamat adatlapját Make, Zapier vagy n8n számára; a 3. szint a bot promptját Claude-dal. Nem kapcsol össze fiókokat, és kulcsokat sem kezel.
---

# A WhatsApp, ami válaszol

Először olvasd el a `whatsapp/LEEME.md` fájlt (a három szintet) és a `contexto/ficha-del-negocio.md` fájlt. Ha az adatlapon az áraknál, a nyitvatartásnál vagy a gyakori kérdéseknél még [szögletes zárójelek] vannak, állj meg, és előbb kérd el ezeket az adatokat. Egy hiányos bot kitalál dolgokat.

## 1. szint · „Készítsd el a WhatsApp-válaszaimat”

1. Olvasd el a `contexto/voz.md` fájlt (megszólítás, hangnem, köszönés, kerülendő szavak) és az oda bemásolt valódi üzenetet.
2. Töltsd ki teljesen a `whatsapp/mis-respuestas.md` fájlt: profil, üdvözlő üzenet, távolléti üzenet és a gyors válaszok táblázata. Szabályok:
   - Minden válasz 2–5 sor. Telefonon olvassák. Legfeljebb egy emoji, és csak akkor, ha a hangnemhez illik.
   - **Árak:** csak az adatlapon szereplők. A „tájékoztató” árak „-tól” formában szerepelnek. Ha nincsenek árak, a `/precios` elmondja, hogyan készül az árajánlat, és mennyi idő alatt.
   - **Rövidítések:** egy szó, ékezet és szóköz nélkül. Az adatlap gyakori kérdései a `/faq1`… helyére kerülnek, egy olyan rövidítéssel, ami utal rájuk (`/estacionamiento`, `/obra-social`).
   - Amit az adatlap szerint egy embernek kell intéznie, arra nincs automatikus válasz, csak a `/reclamo` vagy a `/nose`.
   - Semmi „Tisztelt Ügyfelünk”, semmi ígéret, semmi diagnózis.
3. Mutasd meg az üdvözlő üzenetet, a távolléti üzenetet és 3 választ, és kérdezd meg: „Úgy hangzik, mintha te írtad volna? Mondd el, min változtatnál.” Igazítsd hozzá, és mentsd el.
4. Mondd el neki 5 sorban, hogyan kell beilleszteni őket (`whatsapp/LEEME.md`, 1. szint, 1–7. lépés), és hogy az 1. videó megmutatja.
5. Írd be a `decisiones/registro.md` fájlba: „[dátum] · WhatsApp-válaszok 1. változata elkészült az adatlap alapján”.

## 2. szint · „Készítsd elő az adatlapot a folyamathoz”

Írd meg a `whatsapp/flujos/ficha-del-flujo.md` fájlt, benne:

1. **Az ágak táblázata:** minden gyors válaszhoz a kulcsszavak kisbetűvel és ékezet nélkül (ágonként legalább 5, az emberek által használt változatokkal: „mennyibe kerul”, „mennyi az ara”, „mit kertek erte”).
2. **Minden válasz pontos szövege** (a `mis-respuestas.md` fájlból átmásolva).
3. **A piros lista:** azok a szavak, amelyekre nem megy automatikus válasz (panasz, reklamacio, visszaterites, atveres, surgos, fajdalom, feljelentes…), és hogy ilyenkor mit csinál a folyamat (sürgős értesítés).
4. **A táblázat adatai:** a `plantillas/seguimiento-clientes.csv` oszlopainak neve, hogy a folyamat ugyanúgy írjon, mint a reggeli összefoglaló.
5. **Milyen értesítést kap a tulajdonos**, és hol (Telegram, e-mail vagy táblázat), aszerint, amit már használ (`contexto/sobre-mi.md`).

Ezután, ha kéri, vezesd végig a `whatsapp/flujos/flujo-faq.md` fájlon, blokkról blokkra. **A kulcsokat, azonosítókat és jelszavakat a Make-be, a Zapierbe vagy az n8n-be kell beilleszteni. Ha valamelyiket a csevegésbe másolja, mondd neki, hogy törölje onnan, és cserélje le a Metánál** (a csevegésbe került kulcsot kiszivárgottnak kell tekinteni).

## 3. szint · „Írd meg a bot promptját”

1. Töltsd ki a `whatsapp/flujos/prompt-del-bot.md` fájlt az adatlap alapján. A „LO ÚNICO QUE SABÉS” blokkba csak az kerül, ami az adatlapon szerepel, szó szerint.
2. Próbáld ki te magad: vegyél 15 ügyfélüzenetet (kitaláltak, de életszerűek, nevek nélkül), válaszolj úgy, ahogy a prompt tenné, és mutasd meg a táblázatot: üzenet → válasz vagy DERIVAR (átadás embernek). Ami nincs az adatlapon, és a csapdaüzenetek, azokra DERIVAR legyen a válasz.
3. Magyarázd el neki az „árnyékhetet” (a bot egy hétig csak próbaképp fut, élesben még nem válaszol) és az API-kulcs költségkeretét (`apis/LEEME.md`). Ez az asszisztens nem kéri el a kulcsot, és itt nem is tárolja.

## Karbantartás

- „Változtak az áraim” → előbb az adatlapot frissítsd, utána készítsd el újra a `mis-respuestas.md` fájlt, és ha léteznek, a `ficha-del-flujo.md` és a `prompt-del-bot.md` fájlt is. Szólj, melyik válaszok változtak.
- Havonta egyszer: „Milyen új kérdések jöttek?” → ezek bekerülnek az adatlapba és a válaszokba.

## Amit ez a Skill nem csinál

- Nem olvassa a WhatsAppot, és nem küld üzenetet: nincs hozzá összekapcsolás. A beérkező üzeneteket te látod (vagy a 2. szint folyamata értesít róluk).
- Nem hoz létre fiókot a Metánál vagy a Make-ben. Vezet, de nem kezel.
- Nem talál ki árakat vagy szabályokat.
