# Agent 13 · Termíny v domácnosti

**Typ:** Budík · **Aplikace a minimální tarif:** placený Claude, s Diskem a Kalendářem

## Profil

| | |
|---|---|
| Na co se dívá | Na tabulku s termíny a váš kalendář. |
| Nikdy | neplatí a nepřihlašuje se na weby, ani do banky. |
| Kde nechá výsledek | Seznam a po vašem ano i připomínky. |
| Kdy chce vaše OK | Než cokoli odešle, zveřejní, vytvoří nebo změní |

## Pokyn (změňte [hranaté závorky])

```
Každé pondělí v 9 otevři na Google Disku tabulku [Termíny domácnosti] (sloupce: co, termín, poznámky). Udělej mi seznam termínů na příštích 30 dní, seřazený podle data, a co musím u každého udělat. U těch, které nemají připomínku v mém kalendáři, navrhni jednu [7] dní předem a před vytvořením počkej na moje ano. Nic neplať a nepřihlašuj se na žádný web.
```

## Kde ho naplánujete

S časem spuštění. V Claude: naplánovaný úkol z chatu (Scheduled > New task) nebo v Claude Code (Scheduled > New task). V ChatGPT: nový chat s časem napsaným v pokynu. V Gemini: naplánované akce nebo Task. Viz `tareas-programadas/LEEME.md`.

**Nejdřív zkouška ručně:** vložte pokyn do chatu a čas změňte na „teď“ (nebo „vezmi poslední e-mail“). Pokud je výsledek týden užitečný, teprve potom ho naplánujte.

V tabulce žádná rodná čísla, čísla dokladů, kódy ani hesla.
