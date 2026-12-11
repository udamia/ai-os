# Telegram: mluvte se svým mozkem z telefonu

Chcete-li to udělat s asistentem po boku, krok za krokem, napište `/configurar-telegram`.

Jsou dvě cesty. Začněte první.

| | K čemu | Co potřebuje |
|---|---|---|
| **1 · Kanál Claude Code** | Napíšete botovi a odpoví vám váš mozek, s vašimi soubory a vašimi pravidly | Placený tarif Claude, otevřený Claude Code s kanálem a zapnutý počítač |
| **2 · Upozornění** (`avisar.py`) | Naplánovaný úkol vám po skončení pošle zprávu: „Shrnutí je hotové“ | Python v počítači a **další bot**, jen na upozornění, s tokenem ve vašem `.env` |

---

## 1 · Kanál Claude Code (ve zkušebním provozu)

**Krok 1 · Vytvořte bota.** V Telegramu vyhledejte **@BotFather** (s modrou fajfkou), napište `/newbot`, zvolte jméno a uživatelské jméno, které končí na `bot`. Dá vám **token**: kdo ho má, ovládá vašeho bota. Nevkládejte ho do žádného chatu ani do tohoto repozitáře.

**Krok 2 · Nainstalujte kanál.** Potřebujete nainstalovaný Bun (požádejte Claude Code: „Nainstaluj mi do počítače Bun a vysvětli mi, co to je“). Potom v Claude Code:

```
/plugin install telegram@claude-plugins-official
```

Pokud napíše „Run /reload-plugins to apply“, napište `/reload-plugins`.

**Krok 3 · Dejte mu token.**

```
/telegram:configure <váš-token>
```

Token se uloží ve vašem počítači, mimo tuto složku.

**Krok 4 · Otevřete Claude Code s kanálem.** Ukončete ho příkazem `/exit` a v terminálu, uvnitř své složky:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Krok 5 · Spárujte svůj Telegram.** Napište svému botovi cokoli. Odpoví kódem. V Claude Code:

```
/telegram:access pair <kód>
```

**Krok 6 · Zavřete dveře.** Aby odpovídal jen vám:

```
/telegram:access policy allowlist
```

**Mějte na paměti:**

- Zprávy přicházejí jen **dokud je ta relace otevřená** a počítač zapnutý.
- Kdo je na allowlistu, může schvalovat nebo zamítat oprávnění: jen vy (nebo někdo, komu hodně věříte).
- Pokud bot neodpovídá, zapomněli jste ho otevřít s `--channels`.
- Pokud token unikl: v @BotFather vám `/token` dá nový a starý přestane fungovat.

---

## 2 · Upozornění do telefonu (`avisar.py`)

Díky němu vám úkol, který běží v počítači, dá vědět, až skončí.

1. **Vytvořte nového bota jen na upozornění** přes @BotFather (jako v kroku 1 výše). Pokud použijete stejného bota jako pro kanál, Telegram nedovolí, aby ho četli oba současně.
2. **Otevřete terminál sami** (nežádejte o to Claude Code: tak token nikdy neprojde žádným chatem), přejděte do své složky příkazem `cd` a napište:

```
python telegram/avisar.py --configurar
```

   (Na Macu `python3`.) Až se zeptá, vložte token (při vkládání je skrytý), z Telegramu napište novému botovi „ahoj“ a stiskněte Enter. Program uloží token a číslo vašeho chatu do souboru `.env`, který se nenahrává na GitHub.
3. Vyzkoušejte to, aniž byste cokoli poslali: `python telegram/avisar.py --ver "Ahoj, jsem tvůj mozek"`.
4. Pošlete to doopravdy: `python telegram/avisar.py "Ahoj, jsem tvůj mozek"`.

Pokud napíše, že nemůže najít Python, nainstalujte ho z python.org (ve Windows zaškrtněte „Add python.exe to PATH“).

**Ranní upozornění** ho už používá: `python herramientas/aviso_manana.py --telegram` pošle počty na daný den (bez jmen zákazníků), jakmile je tento bot nastavený.

V naplánovaném úkolu přidejte na konec pokynu: „Až skončíš, spusť `python telegram/avisar.py "<shrnutí na jeden řádek>"`“.

**Co přes Telegram nikdy nejde:** klíče, hesla, údaje zákazníků. Upozornění říká „hotovo, je to v trabajos/“, ne samotný obsah.
