# API: váš asistent používá Claude, ChatGPT nebo Gemini z programu

Tato složka je pro chvíle, kdy **nějaký váš program** potřebuje AI, aniž byste seděli v chatu (kapitola 17 knihy). Na psaní s asistentem, Claude Code nebo plánování úkolů **ji nepotřebujete**: stačí vám váš tarif.

## Co je uvnitř

| Soubor | Co dělá |
|---|---|
| `probar_api.py` | Uloží váš klíč do `.env`, aniž by ho ukázal, a vyzkouší ho malinkým dotazem. Funguje pro Claude, OpenAI i Gemini |
| `resumir_y_avisar.py` | Cvičení od začátku do konce: shrne soubor z `trabajos/` pomocí Clauda přes API a pošle vám ho na Telegram |

Oba používají jen to, co je součástí Pythonu: nemusíte nic instalovat. Na Macu pište `python3` místo `python`.

## Stručný postup

1. **Vyberte jen jednu firmu,** tu, kterou už používáte.
2. **Vytvořte klíč** s názvem, který říká, k čemu je, a s datem vypršení:
   - Claude: **platform.claude.com > API keys > Create key** a vyberte pro klíč **Workspace**: ten pro váš program, nebo **Default**. Klíč bez workspace sám nefunguje (pokud už takový máte, vyplňte v `.env` `ANTHROPIC_WORKSPACE_ID`).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (oprávnění **Restricted**, pokud víte, co bude používat).
   - Gemini: **aistudio.google.com > API keys > Create API key** a potom **Add restrictions > Restrict to Gemini API only**.
   Ukáže se **jen jednou**: zkopírujte si ho hned.
3. **Než ho začnete používat, nastavte limit útraty:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (lepší: samostatný **Workspace** s vlastním limitem a klíč vytvořený v něm).
   - OpenAI: **Limits > Spend > Edit spend limit** a zapněte **Enforce a hard limit**. Při prvním nákupu vypněte **Use auto-reload**.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Nabijte minimální kredit a automatické dobíjení nechte ze začátku vypnuté.
4. **Uložte ho** z hlavní složky:
   ```
   python apis/probar_api.py --configurar claude
   ```
   (nebo `openai`, nebo `gemini`). Zeptá se na něj, aniž by ho ukázal, a uloží ho do `.env`.
5. **Vyzkoušejte ho:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Vysvětli mi jednou větou, co je API"
   ```
6. **Zkontrolujte útratu** na stránce **Usage** v konzoli dané firmy.
7. **Cvičení od začátku do konce** (potřebuje i bota na upozornění: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Před každým push:** `python herramientas/revisar_repo.py` musí napsat VŠE V POŘÁDKU.

## Pravidla pro klíč

- **Nikdy** do chatu (ani do toho v Claude Code), na GitHub, do AGENTS.md, CLAUDE.md ani do zprávy.
- **Jen do `.env`** v této složce, který se nenahrává. Ne jako proměnnou pro celý počítač: tak Claude Code dál používá váš tarif.
- **Jeden klíč na jedno použití,** s limitem útraty a datem vypršení.
- **Měňte ho** každé 3 měsíce: vytvořte nový, změňte ho v `.env`, vyzkoušejte ho a teprve potom smažte starý.

## Když klíč unikl

1. Hned ho vypněte nebo smažte v konzoli (Claude: **Disable** nebo **Delete**; OpenAI: koš; Google: deaktivujte ho v konzoli Google Cloud).
2. Vytvořte jiný a uložte ho přes `--configurar`.
3. Zkontrolujte útratu za posledních pár dní.
4. Zjistěte, kam se dostal. Pokud byl na GitHubu, smazat soubor nestačí: zůstane v historii. Klíč je na prvním místě.
5. Zapište to do `decisiones/registro.md`.

## Připojení nového API

Požádejte asistenta takhle:

```
Chci propojit svůj mozek s API aplikace [název aplikace], aby [co chcete, aby dělala]. Nejdřív si přečti oficiální dokumentaci a jednoduchými slovy mi vysvětli, jaká oprávnění potřebuje, kolik to stojí, jaké má limity a jak se to vypíná. Potom navrhni plán a počkej na moje OK. Pravidla: program patří do apis/, klíč čte z .env pod názvem, který mi řekneš (neptej se mě na něj a .env nečti), jen pro čtení, pokud to stačí, s volbou --ver, která ukáže, co by udělal, aniž by to udělal, a bez mého OK se nic neodesílá, nemaže ani neplatí. Před commitem spusť herramientas/revisar_repo.py.
```

**Google (Gmail, Kalendář, Disk):** skoro vždycky je lepší **konektor** vaší AI. Pokud vlastní program potřebuje Google API, soubory `credentials.json` a `token.json` jsou klíče: `.gitignore` je už drží mimo GitHub.
