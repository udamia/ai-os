# A WhatsApp-folyamat, ami a gyakori kérdésekre válaszol

Make-re, Zapierre és n8n-re is érvényes: a blokkok neve más, a logika ugyanaz. Mielőtt összeraknád, kérd meg az asszisztenst: „készítsd elő az adatlapot a folyamathoz”, hogy meglegyen a `ficha-del-flujo.md` a szövegeiddel és a kulcsszavakkal.

## Ami előtte kell

1. **Meta for Developers fiók** (developers.facebook.com) a Facebook- vagy Meta Business-fiókoddal.
2. **Egy „Business” típusú alkalmazás**, hozzáadott **WhatsApp** termékkel. Itt látod majd: a **tesztszámot** (ezzel mindent ingyen összerakhatsz), a **telefonszám-azonosítódat**, a **kulcsot** (először egy ideigleneset; később egy állandót a Meta Business Suite „rendszerfelhasználójától”) és a **Webhooks** képernyőt.
3. **A valódi számod**, ellenőrizve ebben az alkalmazásban (amikor a folyamat a tesztszámmal már működik).
4. Egy **Make**-fiók (vagy Zapier, vagy n8n).
5. Egy utánkövető **táblázat** (Google Sheets) vagy a `clientes-privado/` mappában lévő CSV.

**Szabály:** a kulcs és a telefonszám-azonosító **a Make-be vagy az n8n-be** kerül, a kapcsolat beállításához. Soha nem egy csevegésbe az asszisztenseddel, és nem ebbe a mappába.

## A blokkok sorban

### 1 · Indító: „üzenet érkezett”

- **Make:** *WhatsApp Business Cloud > Watch Events* modul (létrehozza a webhookot). Másold ki a kapott URL-t, és illeszd be ide: Meta > WhatsApp > Configuration > Webhooks, a Make által megadott „verify token” értékkel. Jelöld be a `messages` mezőt.
- **n8n:** *WhatsApp Trigger* blokk (ugyanígy).
- **Zapier:** *Webhooks by Zapier > Catch Hook*, és az URL-t beilleszted a Metánál.

Próbáld ki: küldj egy üzenetet a telefonodról a tesztszámra. Meg kell jelennie a folyamatban a szöveggel és a küldő számával.

### 2 · Szűrő: embertől jövő szöveges üzenet?

Csak a `type = text` menjen tovább. A kézbesítési visszaigazolások és az állapotok is a webhookon érkeznek, és azokra nem kell válaszolni. Ha hang vagy kép: válaszolj a `/nose` szöveggel („hamarosan elolvasom”), és értesülj róla.

### 3 · Először ír?

Keresd meg a számot a táblázatodban (*Google Sheets > Search rows*). Ha nincs benne:
- válaszolj a `mis-respuestas.md` **üdvözlő üzenetével**,
- add hozzá a sort a táblázathoz (`cliente` = a profilneve, `ultimo_contacto` = ma, `estado` = abierto, `notas` = az első üzenet).

### 4 · Besorolás kulcsszavak szerint (Make-ben „Router”, n8n-ben „Switch”, Zapierben „Paths”)

Egy ág minden gyakori kérdéshez. Mindegyik ágnak megvan a szólistája (kisbetűvel, ékezet nélkül: a folyamat is így hasonlítsa össze):

| Ág | Ha a szövegben benne van… | Ezzel válaszol |
|---|---|---|
| precios | ar, arak, mennyibe, mennyi, kerul, dij | `/precios` |
| horarios | nyitva, nyitvatartas, hany ora, meddig, mikor, dolgoznak | `/horarios` |
| ubicacion | hol, cim, merre, helyszin, hogy jutok | `/ubicacion` |
| turno | idopont, foglalas, foglalni, bejelentkezes, latogatas | `/turno` |
| pago | fizetes, fizetni, atutalas, kartya, reszlet, keszpenz, bankszamla | `/pago` |
| faq1… | [az adatlapod szavai] | `/faq1`… |
| gracias | koszonom, koszi, szuper, rendben | rövid `/gracias` |
| **resto** | egyik sem a fentiekből | `/nose` + **értesítés neked** (6. blokk) |

Ha a szövegben ez szerepel: **„panasz”, „reklamacio”, „visszaterites”, „atveres”, „rossz”, „surgos”**, akkor a `/reclamo` kivételével semmi automatikus nem megy ki, és sürgősként megjelölve szól neked.

### 5 · Válasz

*WhatsApp Business Cloud > Send a Message* modul, szöveg típus, a küldő számára. Az utolsó üzenetétől számított 24 órán belül nem kell jóváhagyott sablon.

### 6 · Értesítés arról, amire nem tudott válaszolni

Ezek közül egy, amelyiket már használod:
- **Telegram:** *Telegram Bot > Send a Message* modul a csevegésedbe (hozd létre a botot a @BotFatherrel, és a kulcsot a Make-ben tárold, ne itt).
- **E-mail:** *Gmail > Send an Email* saját magadnak, tárgy: „WhatsApp válasz nélkül: [név]”.
- **Táblázat:** új sor egy „Válaszra vár” lapon.

Az értesítésben benne van: név, szám, időpont és az üzenet szó szerint. Ez neked szól: senki máshoz nem megy ki.

### 7 · Feljegyzés

Minden üzenetnél frissítsd a táblázatban: `ultimo_contacto` = ma. Ha az ág „turno” vagy „presupuesto” volt, akkor `proximo_paso` = „időpont visszaigazolása” / „árajánlat elküldése”, és `fecha_proximo` = ma. Így a reggeli összefoglaló (Skill `manana`) magától eléd hozza.

## Próba, mielőtt bekapcsolod

1. A **tesztszámmal** küldj magadnak 10 különböző üzenetet: egyet minden ághoz, és hármat, ami sehova sem illik. Mindegyikre a várt válasz jöjjön, és a három „furcsáról” kapj értesítést.
2. Írd be: „vissza szeretném kapni a pénzem”, „ez átverés”: a `/reclamo` kivételével semmi automatikus nem megy ki, és sürgősként szól neked.
3. Küldj egy hangüzenetet: `/nose` választ ad, és szól neked.
4. Válts a valódi számra. Egy hétig valaki nézze át az összes értesítést.

## Ha szeretnéd, hogy gondolkodjon (3. szint)

A **resto** ágban a `/nose` elé tegyél egy HTTP-modult a Claude API-hoz (az `apis/LEEME.md` segít költségkorlátos kulcsot készíteni; a Make-ben tárold) a `prompt-del-bot.md` promptjával. Ha a válasz `DERIVAR`, jöhet a `/nose` és az értesítés; ha nem, elküldöd a szöveget. Először egy hét árnyékban: Claude válasza hozzád érkezik, nem az ügyfélhez.
