---
name: configurar-correo
description: Připojí e-mail a kalendář uživatele, aby mu asistent řekl, na co odpovědět a s kým se dnes vidí. Použije se jen tehdy, když někdo napíše příkaz /configurar-correo (v Codexu $configurar-correo). Zmínka o e-mailu v rozhovoru ho nespustí.
disable-model-invocation: true
---

# Váš e-mail a kalendář

1. Řekni mu, co tím získá: každé ráno ví, které e-maily čekají na odpověď a co má v kalendáři. Asistent čte a připravuje koncepty; odesílá je on.
2. V aplikaci Claude: **Nastavení > Konektory > Gmail > Připojit**. Otevře se okno Googlu: vybere svůj účet a přijme. Heslo píše jen tam.
3. Ať tuto složku zavře a znovu otevře. Vyzkoušej: „Které dnešní e-maily čekají na odpověď?“. Ukaž mu tři, každý na jednom řádku.
4. Totéž s **Kalendářem Google**. Vyzkoušej: „Co mám zítra?“.
5. Pokud používá Outlook nebo jiný e-mail, najdi ho ve stejném seznamu konektorů. Víc podrobností: `referencias/conectores.md`.
6. Spusť Skill `manana`: teď už zahrnuje e-maily i kalendář.

Na závěr přidej `- [x] /configurar-correo` do `contexto/mis-opciones.md` (když soubor není, vytvoř ho).
