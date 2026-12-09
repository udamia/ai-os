# Agent 06 · Termíny zákazníků

Pro účetní, konzultanty a agentury se stálými zákazníky · **Typ:** Budík · **Aplikace a minimální tarif:** placený Claude, s Diskem a Gmailem

## Profil

| | |
|---|---|
| Na co se dívá | Na tabulku s termíny. |
| Nikdy | nemění tabulku a neodesílá. |
| Kde nechá výsledek | Seznam na týden a připomínky. |
| Kdy chce vaše OK | Než cokoli odešle, zveřejní, vytvoří nebo změní |

## Pokyn (změňte [hranaté závorky])

```
Každý pátek v 10 otevři na Google Disku tabulku [Termíny zákazníků] (sloupce: zákazník, e-mail, co se odevzdává, datum). Udělej mi seznam termínů na příští týden, seřazený podle data. Pro každého zákazníka připrav připomínku jako koncept: pozdrav s jeho jménem, co a kdy se odevzdává, co potřebuji a [do kdy] a poděkování. Nejvýš 5 řádků. Pokud datum není jasné, řekni mi to a tu připomínku vynech. Neměň tabulku a nic neodesílej.
```

## Kde ho naplánujete

S časem spuštění. V Claude: naplánovaný úkol z chatu (Scheduled > New task) nebo v Claude Code (Scheduled > New task). V ChatGPT: nový chat s časem napsaným v pokynu. V Gemini: naplánované akce nebo Task. Viz `tareas-programadas/LEEME.md`.

**Nejdřív zkouška ručně:** vložte pokyn do chatu a čas změňte na „teď“ (nebo „vezmi poslední e-mail“). Pokud je výsledek týden užitečný, teprve potom ho naplánujte.

Dostanete: v pátek přehled příštího týdne a hotové připomínky. Nenahrazuje váš kalendář termínů (DPH, kontrolní hlášení, přiznání): jde s ním ruku v ruce.
