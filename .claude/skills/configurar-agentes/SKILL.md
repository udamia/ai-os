---
name: configurar-agentes
description: Pustí do práce agenta ze složky agentes/ (nabídky bez odpovědi, zítřejší schůzky, recenze, neuhrazené faktury, termíny), s jeho dnem a hodinou. Použije se jen tehdy, když někdo napíše příkaz /configurar-agentes (v Codexu $configurar-agentes). Zmínka o agentech v rozhovoru ho nespustí.
disable-model-invocation: true
---

# Vaši agenti

Agent udělá úkol sám, v den, který si uživatel vybere, a nechá mu práci připravenou ke schválení.

1. Přečti `agentes/LEEME.md`, jeho profesi a `contexto/sobre-mi.md` (co mu přes den dává zabrat). Ukaž mu tři, kteří mu poslouží nejvíc, každého na jednom řádku: co dělá a co mu připraví. Níž na jednom řádku ostatní jménem.
2. U toho, kterého řekne, otevři jeho soubor a doplň [hranaté závorky] podle karty.
3. Pokud používá e-mail nebo kalendář, nejdřív je připojte (`/configurar-correo`).
4. Udělej úkol jednou hned teď, s jeho údaji, a ukaž mu výsledek. Uprav, co chce.
5. Naplánuj ho, jak říká soubor, na den a hodinu, které si vybere (kde, vysvětluje `tareas-programadas/LEEME.md`). V aplikaci Claude: **Code > Scheduled > New task**.
6. Řekni mu, kdy dostane první výsledek a kde ho najde.

Přidej `- [x] /configurar-agentes` do `contexto/mis-opciones.md`.
