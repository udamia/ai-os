# Agent 07 · Nezaplacené faktury

Pro řemeslníky, konzultanty a malé firmy · **Typ:** Budík · **Aplikace a minimální tarif:** placený Claude, s Diskem a Gmailem

## Profil

| | |
|---|---|
| Na co se dívá | Na tabulku vydaných faktur. |
| Nikdy | neodesílá a nesahá na banku ani na fakturační program. |
| Kde nechá výsledek | Faktury po splatnosti, celkovou částku a upomínky. |
| Kdy chce vaše OK | Než cokoli odešle, zveřejní, vytvoří nebo změní |

## Pokyn (změňte [hranaté závorky])

```
Každý čtvrtek v 9 otevři na Google Disku tabulku [Vydané faktury] (sloupce: zákazník, e-mail, číslo, částka, splatnost, stav). Najdi faktury označené „nezaplaceno“, které jsou aspoň [7] dní po splatnosti. Ke každé připrav upomínku jako koncept: pozdrav s jeho jménem, číslo, částka a datum splatnosti, vlídná věta a můj kontakt pro dotazy. Nejvýš 5 řádků, nikdy ostrým tónem. Nepiš bankovní spojení: doplním ho sám. Neměň tabulku a nic neodesílej. Na konci mi řekni celkovou částku.
```

## Kde ho naplánujete

S časem spuštění. V Claude: naplánovaný úkol z chatu (Scheduled > New task) nebo v Claude Code (Scheduled > New task). V ChatGPT: nový chat s časem napsaným v pokynu. V Gemini: naplánované akce nebo Task. Viz `tareas-programadas/LEEME.md`.

**Nejdřív zkouška ručně:** vložte pokyn do chatu a čas změňte na „teď“ (nebo „vezmi poslední e-mail“). Pokud je výsledek týden užitečný, teprve potom ho naplánujte.

Dostanete: faktury po splatnosti, celkovou částku k vybrání a vlídnou upomínku ke každé. Zákazník jich má víc? Přidejte: „Připrav jednu upomínku se seznamem všech.“
