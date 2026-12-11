---
name: configurar-telegram
description: Összekapcsolja a Telegramot ezzel a Második Aggyal, hogy a telefonról is lehessen írni neki, és értesítések érkezzenek. A telepítést lépésről lépésre, a felhasználóval együtt végzi. Csak akkor indul el, ha valaki beírja a /configurar-telegram parancsot (Codexben: $configurar-telegram). Ha beszélgetés közben szóba kerül a Telegram, attól még nem indul el.
disable-model-invocation: true
---

# Az asszisztensed a Telegramon

A végén a felhasználó bárhonnan írhat a botjának („ki tartozik nekem?”, „készíts árajánlatot Mártának”), és ugyanez a második agy válaszol neki, a saját fájljaival és szabályaival.

**Hogyan működik (így magyarázd el neki):** a számítógépen nyitva marad egy ablak, ami a Telegramot figyeli. Hagyd bekapcsolva a gépedet: onnan dolgozik az asszisztensed. Ez a Claude Code „csatornák” nevű funkciója, és benne van az előfizetésében. Az Anthropic előnézetként kínálja, és folyamatosan fejleszti. Hivatalos útmutató: https://code.claude.com/docs/en/channels

**Hogyan dolgozol:** üzenetenként egy lépés. A számítógépes részt te csinálod, a telefonos részt a felhasználó. Mielőtt bármit telepítesz, mondd el egy mondatban, mi az, és várd meg, hogy rábólintson. Mindig ezzel kezdd: `python telegram/conectar.py --revisar` (Macen `python3`). Ez megmutatja, mi van már kész, és mi a következő lépés. Ha néhány lépés már megvan, onnan folytasd.

## 1. lépés · A bot (a telefonon)

1. Nyisd meg a Telegramot, és keresd meg a **@BotFather** nevű fiókot (amelyiken kék pipa van).
2. Írd be neki: `/newbot`. Kér egy nevet („Márta asszisztense”) és egy felhasználónevet, aminek `bot`-ra kell végződnie (`asistente_marta_bot`; ha foglalt, válassz másikat).
3. A BotFather válaszul küld egy **kulcsot**: számok, kettőspont, aztán betűk. Ez csak a felhasználóé. Maradjon ott a kulcs: a 3. lépésben kell majd.

## 2. lépés · A programok (ezt te csinálod)

Aszerint, hogy a `--revisar` szerint mi hiányzik:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code a terminálban | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (ez köti össze a Telegramot a Claude-dal) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Utána jön a hivatalos Telegram-bővítmény (eltarthat pár percig):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Ha egy frissen megnyitott ablak azt írja, hogy nem találja a `claude` programot, add meg a teljes elérési utat: `~/.local/bin/claude`.

## 3. lépés · A kulcs elmentése

Futtasd ezt: `python telegram/conectar.py --abrir-llave`. Megnyílik egy ablak: a felhasználó ide illeszti be a kulcsot, és megnyomja az Entert. Beillesztés közben a kulcs nem látszik. A program ellenőrzi, hogy jó-e, és elmenti a felhasználó gépére.

Ha a csetbe illeszti be, segíts neki újat kérni (a BotFatherben: `/revoke`): így az érvényes kulcs csak nála lesz meg.

## 4. lépés · Párosítás

1. Futtasd ezt: `python telegram/conectar.py --abrir`. Megnyílik az asszisztens ablaka. Első alkalommal kérheti, hogy a felhasználó jelentkezzen be a Claude-fiókjával, és erősítse meg, hogy megbízik a mappában: mondjon igent.
2. A telefonjáról írja be a botjának: „szia”. A bot egy kóddal válaszol.
3. **Abban az ablakban** írja be: `/telegram:access pair`, utána pedig a kódot.
4. Végül ezt: `/telegram:access policy allowlist`. Ettől kezdve a bot csak neki válaszol.

## 5. lépés · Az értesítések és a parancsikon

1. `python telegram/conectar.py --vincular`: az értesítések (a reggeli összefoglaló és a befejezett feladatokról szólók) ugyanezen a boton keresztül érkeznek.
2. `python telegram/avisar.py "Szia, én vagyok a második agyad"`: ennek meg kell érkeznie hozzá.
3. `python telegram/conectar.py --acceso`: létrehozza az asztalon a „Asszisztensem a Telegramon” parancsikont. Dupla kattintás, és már figyel is.
4. Hogy egész nap figyeljen: a gép ne menjen alvó módba, amíg konnektorban van (Windows: **Gépház > Rendszer > Főkapcsoló és alvó állapot**; Mac: **Rendszerbeállítások > Akkumulátor** vagy **Energiatakarékosság**).

## 6. lépés · Az első beszélgetés

Próbálja ki a telefonjáról, ebben a sorrendben: „Hogy állunk?” · „Mit kérhetek tőled innen?” · aztán egy valódi árajánlat. Ha az asszisztensnek engedély kell valamihez, a Telegramon megjelennek a gombok, amikkel igent vagy nemet mondhat.

Egyetlen dolgot kérdezz meg tőle: „Szeretnéd, hogy a Telegramon név szerint említsem az ügyfeleidet, vagy elég, ha csak számokat mondok?” A választ mentsd el ide: `contexto/telegram.md` (`Ügyfélnevek: igen` vagy `nem`). Ha igent mond, az ő beleegyezésével írd be ezt a sort az `AGENTS.md` szabályainak végére: „A Telegramon, a bottal folytatott privát csetemben név szerint említheted az ügyfeleimet; a telefonszámukat, az irataikat és az egészségügyi adataikat viszont nem.”

Hogy hogyan válaszolsz a telefonról érkező üzenetekre: lásd az `atender-telegram` Skillt.

Zárásként futtasd: `python telegram/conectar.py --revisar`: mindennek ✅ jelűnek kell lennie. Írd be a `decisiones/registro.md` fájlba: „[dátum] · Telegram összekapcsolva”.

## Ha valami nem válaszol

- A bot nem válaszol: az ablaknak nyitva kell lennie. Dupla kattintás a parancsikonra.
- Azt írja, hogy egy másik program olvassa a botot (409): nyitva maradt egy másik ablak. Zárj be mindet, és nyiss meg egyet.
- Új kulcsot kapott: futtasd újra a `--abrir-llave` parancsot.
- Minden ✅, de mégis hallgat: zárd be az ablakot, nyisd meg újra, és nézd meg, mi az első sor, amit kiír.
