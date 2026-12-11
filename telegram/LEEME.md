# Telegram: beszélj a második agyaddal a telefonodról

Ha szeretnéd, hogy az asszisztensed lépésről lépésre végigvezessen, írd be: `/configurar-telegram`.

Kétféleképpen működhet. Az elsővel kezdd.

| | Mire jó | Mi kell hozzá |
|---|---|---|
| **1 · A Claude Code csatornája** | Írsz a botnak, és a második agyad válaszol, a saját fájljaiddal és szabályaiddal | Fizetős Claude-előfizetés, a csatornával megnyitott Claude Code és bekapcsolt számítógép |
| **2 · Az értesítés** (`avisar.py`) | Egy ütemezett feladat üzenetet küld, amikor végzett: „Kész az összefoglaló” | Python a számítógépeden és **egy másik bot**, csak értesítésekre, a kulcsával a `.env` fájlodban |

---

## 1 · A Claude Code csatornája (próbaüzemben)

**1. lépés · Hozd létre a botot.** A Telegramban keresd meg a **@BotFather** fiókot (a kék pipással), írd be: `/newbot`, majd válassz egy nevet és egy felhasználónevet, ami `bot`-ra végződik. Kapsz egy **kulcsot** (tokent): akinél ez van, az irányítja a botodat. Ne másold be semmilyen csevegésbe, és ebbe a mappába se.

**2. lépés · Telepítsd a csatornát.** Ehhez Bun kell (kérd meg rá a Claude Code-ot: „Telepítsd a Bunt a gépemre, és magyarázd el, mi ez”). Utána a Claude Code-ban írd be:

```
/plugin install telegram@claude-plugins-official
```

Ha azt írja ki, hogy „Run /reload-plugins to apply”, írd be: `/reload-plugins`.

**3. lépés · Add meg a kulcsot.**

```
/telegram:configure <tu-token>
```

A kulcs a számítógépeden marad, ezen a mappán kívül.

**4. lépés · Nyisd meg a Claude Code-ot a csatornával.** Lépj ki a `/exit` paranccsal, majd a terminálban, a saját mappádban írd be:

```
claude --channels plugin:telegram@claude-plugins-official
```

**5. lépés · Párosítsd a Telegramodat.** Írj bármit a botodnak. Egy kóddal válaszol. A Claude Code-ban írd be:

```
/telegram:access pair <código>
```

**6. lépés · Zárd be az ajtót.** Így csak neked válaszol:

```
/telegram:access policy allowlist
```

**Amire figyelj:**

- Az üzenetek **csak addig érkeznek meg, amíg ez a munkamenet nyitva van** és a gép be van kapcsolva.
- Aki rajta van az engedélyezettek listáján, az jóváhagyhat vagy elutasíthat engedélyeket: ez csak te legyél (vagy valaki, akiben nagyon megbízol).
- Ha a bot nem válaszol, valószínűleg nem a `--channels` kapcsolóval nyitottad meg.
- Ha a kulcs kiszivárgott: a @BotFather-nél a `/token` paranccsal újat kapsz, a régi pedig megszűnik működni.

---

## 2 · Értesítés a telefonodra (`avisar.py`)

Arra jó, hogy a gépeden futó feladat szóljon neked, amikor végzett.

1. **Hozz létre egy új botot csak értesítésekre** a @BotFather-rel (ugyanúgy, mint fent az 1. lépésben). Ha ugyanazt a botot használod, mint a csatornához, a Telegram nem engedi, hogy egyszerre mindkettő olvassa.
2. **Nyisd meg te magad a terminált** (ne a Claude Code-ot kérd meg rá: így a kulcs nem megy át semmilyen csevegésen), lépj be a mappádba a `cd` paranccsal, és írd be:

```
python telegram/avisar.py --configurar
```

   (Macen `python3`.) Illeszd be a kulcsot, amikor kéri (beillesztés közben nem látszik), írj egy „szia” üzenetet az új botnak a Telegramból, majd nyomj Entert. A program elmenti a kulcsot és a csevegésed azonosítóját a `.env` fájlba, ami nem kerül fel a GitHubra.
3. Próbáld ki úgy, hogy nem küld semmit: `python telegram/avisar.py --ver "Szia, én vagyok a második agyad"`.
4. Küldd el élesben: `python telegram/avisar.py "Szia, én vagyok a második agyad"`.

Ha azt írja, hogy nem találja a Pythont, telepítsd a python.org oldalról (Windowson pipáld be az **Add python.exe to PATH** lehetőséget).

**A reggeli összefoglaló** már használja: a `python herramientas/aviso_manana.py --telegram` elküldi a nap számait (ügyfélnevek nélkül), amint beállítottad ezt a botot.

Egy ütemezett feladatnál add hozzá az utasítás végéhez: „Ha végeztél, futtasd ezt: `python telegram/avisar.py "<egysoros összefoglaló>"`”.

**Ami soha nem mehet Telegramon:** kulcsok, jelszavak, ügyféladatok. Az értesítés annyit mond: „kész, a trabajos/ mappában van”, a tartalmat nem.
