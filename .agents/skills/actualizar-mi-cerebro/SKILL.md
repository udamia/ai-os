---
name: actualizar-mi-cerebro
description: Přinese nejnovější verzi této složky a nedotkne se informací uživatele. Použij ho, když někdo řekne „aktualizuj můj mozek“, „přines nejnovější verzi složky“ nebo napíše /actualizar-mi-cerebro.
---

# Aktualizovat můj mozek

1. Spusť `python herramientas/actualizar.py` (na Macu `python3`). Jen se podívá a ukáže, co by přinesl.
2. Řekni mu to ve třech řádcích: co se přidá, co se obnoví a že jeho informace zůstanou nedotčené (kontext, zákazníci, rozhodnutí, paměť, práce, odpovědi pro WhatsApp a klíče).
3. S jeho OK `python herramientas/actualizar.py --hacer`. Uloží kopii všeho, co nahrazuje.
4. Spusť `python herramientas/revisar_repo.py`: musí říct **VŠE V POŘÁDKU**.
5. Požádej ho, ať Claude zavře a v této složce znovu otevře.

Když jsou tam soubory, které si upravil, zůstávají jeho. Verze ze složky je v `archivo/copias-de-la-carpeta/<datum>/para-mirar/`: podívej se na obě, a když je tam něco, co se mu hodí, navrhni to s jeho OK přidat do té jeho. `AGENTS.md` do této skupiny patří vždycky.

Aby bylo všechno zase jako předtím: `python herramientas/actualizar.py --volver`.
