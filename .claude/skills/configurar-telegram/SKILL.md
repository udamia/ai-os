---
name: configurar-telegram
description: Připojí Telegram k tomuto druhému mozku, aby s ním šlo mluvit z telefonu a dostávat upozornění. Instalaci dělá společně s uživatelem, po jednom kroku. Použije se jen tehdy, když někdo napíše příkaz /configurar-telegram (v Codexu $configurar-telegram). Zmínka o Telegramu v rozhovoru ho nespustí.
disable-model-invocation: true
---

# Váš asistent na Telegramu

Na konci uživatel píše svému botovi, ať je kdekoli („kdo mi dluží peníze?“, „připrav nabídku pro Martu“), a odpovídá mu tentýž mozek, s jeho soubory a pravidly.

**Jak to funguje, abys mu to řekl:** v počítači zůstane otevřené okno, které odpovídá na Telegramu. Nechte počítač zapnutý: odtud váš asistent pracuje. Je to funkce Claude Code, která se jmenuje „kanály“ a je součástí jeho tarifu; Anthropic ji nabízí jako náhled a průběžně ji vylepšuje. Oficiální průvodce: https://code.claude.com/docs/en/channels

**Jak pracuješ:** jeden krok na zprávu. Ty děláš, co je v počítači; on, co je v telefonu. Než něco nainstaluješ, řekni mu na jednom řádku, co to je, a počkej na jeho OK. Začni vždycky příkazem `python telegram/conectar.py --revisar` (na Macu `python3`): řekne, co je hotové a jaký je další krok. Pokud už jsou některé kroky hotové, pokračuj odtamtud.

## Krok 1 · Bot (v telefonu)

1. Otevřít Telegram a najít **@BotFather** (ten s modrou fajfkou).
2. Napsat mu `/newbot`. Chce název („Asistent Marty“) a uživatelské jméno, které končí na `bot` (`asistent_marty_bot`; když je obsazené, jiné).
3. BotFather odpoví **klíčem**: čísla, dvojtečka a písmena. Patří jen jemu. Ať ho tam nechá: použije ho v Kroku 3.

## Krok 2 · Programy (to děláš ty)

Podle toho, co chybí ve výpisu `--revisar`:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code v terminálu | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (propojuje Telegram s Claudem) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Potom oficiální doplněk pro Telegram (může to trvat pár minut):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Když právě otevřené okno říká, že nenachází `claude`, použij celou cestu: `~/.local/bin/claude`.

## Krok 3 · Uložit klíč

Spusť `python telegram/conectar.py --abrir-llave`. Otevře se okno: tam vloží klíč a stiskne Enter. Při vkládání není vidět. Program ověří, že klíč platí, a uloží ho do jeho počítače.

Když ho vloží do chatu, pomoz mu požádat o nový (u BotFathera `/revoke`): ten platný tak má jen on.

## Krok 4 · Spárovat

1. Spusť `python telegram/conectar.py --abrir`. Otevře se okno jeho asistenta. Poprvé může chtít, aby se přihlásil účtem Claude a potvrdil, že složce důvěřuje: ať řekne ano.
2. Z telefonu ať napíše svému botovi „ahoj“. Bot odpoví kódem.
3. V **tom okně** ať napíše `/telegram:access pair` a kód.
4. A potom: `/telegram:access policy allowlist`. Díky tomu bot odpovídá jen jemu.

## Krok 5 · Upozornění a zástupce na ploše

1. `python telegram/conectar.py --vincular`: upozornění (ranní i ta z dokončených úkolů) chodí přes stejného bota.
2. `python telegram/avisar.py "Dobrý den, tady váš mozek"`: má mu to přijít.
3. `python telegram/conectar.py --acceso`: dá na plochu „Můj asistent na Telegramu“. Dvojklik a odpovídá.
4. Aby odpovídal celý den: ať počítač nepřechází do režimu spánku, dokud je v zásuvce (Windows: **Nastavení > Systém > Napájení**; Mac: **Nastavení systému > Baterie** nebo **Energie**).

## Krok 6 · První rozhovor

Ať to vyzkouší z telefonu v tomto pořadí: „Jak na tom jsme?“ · „O co tě odtud můžu požádat?“ · skutečná cenová nabídka. Když asistent k něčemu potřebuje svolení, přijdou mu na Telegram tlačítka, aby řekl ano nebo ne.

Zeptej se ho jen na jednu věc: „Chcete, abych na Telegramu zákazníky jmenoval, nebo mám říkat jen počty?“. Odpověď ulož do `contexto/telegram.md` (`Jména zákazníků: ano` nebo `ne`). Když řekne ano, přidej s jeho OK na konec pravidel v `AGENTS.md` tento řádek: „Na Telegramu, v mém soukromém chatu s botem, smíš moje zákazníky jmenovat; telefony, doklady a údaje o zdraví ne“.

Jak odpovídá z telefonu: Skill `atender-telegram`.

Skonči příkazem `python telegram/conectar.py --revisar`: všechno s ✅. Zapiš do `decisiones/registro.md`: „[datum] · Telegram připojený“.

## Když něco neodpovídá

- Bot neodpovídá: okno musí být otevřené. Dvojklik na zástupce.
- Říká, že bota čte jiný program (409): zůstalo otevřené další okno. Zavřít všechna a otevřít jedno.
- Změnil se klíč: znovu `--abrir-llave`.
- Všechno s ✅ a pořád ticho: zavřít okno, otevřít ho a podívat se na první řádek, který vypíše.
