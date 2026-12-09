# Agent 15 · Rodina v pořádku

**Typ:** Budík · **Aplikace a minimální tarif:** placený Claude nebo Gemini, s Gmailem a Kalendářem

## Profil

| | |
|---|---|
| Na co se dívá | Jen na e-maily od odesílatelů, které vyberete. |
| Nikdy | neodpovídá a nečte jiné e-maily. |
| Kde nechá výsledek | Shrnutí a po vašem ano i události v kalendáři. |
| Kdy chce vaše OK | Než cokoli odešle, zveřejní, vytvoří nebo změní |

## Pokyn (změňte [hranaté závorky])

```
Každou neděli v 18 h si přečti e-maily z tohoto týdne, které přišly jen od těchto odesílatelů: [škola], [správa domu nebo SVJ], [kroužek nebo klub]. Jiné e-maily neotvírej. Napiš mi shrnutí na příští týden: co se děje, co musíme udělat nebo podepsat a termíny, podle data. Pokud je něco jen v příloze, řekni mi to. Potom navrhni události do kalendáře a před vytvořením počkej na moje ano. Nikomu neodpovídej.
```

## Kde ho naplánujete

S časem spuštění. V Claude: naplánovaný úkol z chatu (Scheduled > New task) nebo v Claude Code (Scheduled > New task). V ChatGPT: nový chat s časem napsaným v pokynu. V Gemini: naplánované akce nebo Task. Viz `tareas-programadas/LEEME.md`.

**Nejdřív zkouška ručně:** vložte pokyn do chatu a čas změňte na „teď“ (nebo „vezmi poslední e-mail“). Pokud je výsledek týden užitečný, teprve potom ho naplánujte.
