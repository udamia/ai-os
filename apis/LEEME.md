# API-k: az asszisztensed egy programból használja a Claude-ot, a ChatGPT-t vagy a Geminit

Erre a mappára akkor van szükség, ha **egy saját programodnak** kell a mesterséges intelligencia úgy, hogy te nem ülsz a csevegő előtt (a könyv 17. fejezete). Csevegéshez, a Claude Code használatához vagy ütemezett feladatokhoz **nem kell**: ehhez elég az előfizetésed.

## Mi van benne

| Fájl | Mit csinál |
|---|---|
| `probar_api.py` | Elmenti a kulcsodat a `.env` fájlba úgy, hogy közben nem látszik, és egy kis kéréssel kipróbálja. Claude-hoz, OpenAI-hoz és Geminihez is jó |
| `resumir_y_avisar.py` | A teljes gyakorlat az elejétől a végéig: a Claude-dal API-n keresztül összefoglal egy fájlt a `trabajos/` mappából, és elküldi neked Telegramon |

Mindkettő csak azt használja, ami a Pythonban eleve benne van: semmit nem kell telepíteni. Macen a `python` helyett írd be, hogy `python3`.

## A rövid útmutató

1. **Válassz egyetlen céget,** azt, amelyiket már használod.
2. **Hozd létre a kulcsot** olyan névvel, amiből látszik, mire való, és állíts be lejárati időt:
   - Claude: **platform.claude.com > API keys > Create key**, és válassz a kulcsnak egy **munkaterületet** (Workspace): a programodét vagy a **Default**-ot. Munkaterület nélkül a kulcs magától nem működik (ha már ilyen kulcsod van, töltsd ki az `ANTHROPIC_WORKSPACE_ID` sort a `.env` fájlban).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (ha tudod, mire használja, válaszd a **Restricted** jogosultságot).
   - Gemini: **aistudio.google.com > API keys > Create API key**, utána **Add restrictions > Restrict to Gemini API only**.
   A kulcs **csak egyszer** jelenik meg: azonnal másold ki.
3. **Állíts be költési korlátot, mielőtt használod:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (még jobb, ha külön **Workspace**-t csinálsz saját korláttal, és a kulcsot abban hozod létre).
   - OpenAI: **Limits > Spend > Edit spend limit**, és kapcsold be az **Enforce a hard limit** opciót. Az első vásárlásnál kapcsold ki a **Use auto-reload** opciót.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Tölts fel minimális egyenleget, és az automatikus feltöltést eleinte hagyd kikapcsolva.
4. **Mentsd el** a fő mappából:
   ```
   python apis/probar_api.py --configurar claude
   ```
   (vagy `openai`, vagy `gemini`). Úgy kéri be, hogy nem jelenik meg, és elmenti a `.env` fájlba.
5. **Próbáld ki:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Decime en una frase qué es una API"
   ```
6. **Nézd meg a költést** az adott cég felületén, a **Usage** oldalon.
7. **A teljes gyakorlat** (ehhez az értesítő bot is kell: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Minden push előtt:** a `python herramientas/revisar_repo.py` parancsnak azt kell kiírnia, hogy MINDEN RENDBEN.

## A kulcs szabályai

- **Soha** ne kerüljön csevegőbe (a Claude Code-éba sem), GitHubra, az AGENTS.md vagy a CLAUDE.md fájlba, sem üzenetbe.
- **Csak ennek a mappának a `.env` fájljában** legyen, ami nem kerül fel sehova. Ne állítsd be az egész gépre érvényes változóként: így a Claude Code továbbra is az előfizetésedet használja.
- **Minden felhasználáshoz külön kulcs,** költési korláttal és lejárati idővel.
- **Cseréld le** háromhavonta: hozd létre az újat, írd át a `.env` fájlban, próbáld ki, és csak utána töröld a régit.

## Ha kiszivárgott egy kulcs

1. Azonnal kapcsold ki vagy töröld a felületen (Claude: **Disable** vagy **Delete**; OpenAI: a kis kuka ikon; Google: kapcsold ki a Google Cloud felületén).
2. Hozz létre egy újat, és mentsd el a `--configurar` kapcsolóval.
3. Nézd meg az elmúlt napok költését.
4. Keresd meg, hol maradt. Ha GitHubon volt, a fájl törlése nem elég: benne marad az előzményekben. Először a kulcsot intézd el.
5. Jegyezd fel a `decisiones/registro.md` fájlba.

## Új API összekapcsolása

Kérd meg az asszisztensedet így:

```
Szeretném összekapcsolni a második agyamat a(z) [az alkalmazás neve] API-jával, hogy [mit szeretnél, hogy csináljon]. Először olvasd el a hivatalos dokumentációt, és magyarázd el egyszerűen, milyen jogosultságok kellenek hozzá, mennyibe kerül, milyen korlátai vannak, és hogyan lehet kikapcsolni. Utána javasold a tervet, és várd meg, hogy jóváhagyjam. Szabályok: a program az apis/ mappába kerül, a kulcsot a .env fájlból olvassa azzal a névvel, amit megmondasz (ne kérd el tőlem, és ne olvasd el a .env fájlt), csak olvasási joggal, ha az elég, legyen egy --ver opciója, ami megmutatja, mit csinálna, anélkül hogy megcsinálná, és semmit ne küldjön el, ne töröljön és ne fizessen ki a jóváhagyásom nélkül. Commit előtt futtasd le a herramientas/revisar_repo.py programot.
```

**Google (Gmail, Calendar, Drive):** szinte mindig jobb a mesterséges intelligenciád **összekapcsolását (Connector)** használni. Ha egy saját programodnak kell a Google API-ja, a `credentials.json` és a `token.json` fájl kulcsnak számít: a `.gitignore` már kizárja őket a GitHubról.
