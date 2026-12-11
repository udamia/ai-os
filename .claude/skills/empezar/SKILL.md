---
name: empezar
description: Nastavení druhého mozku v jednom rozhovoru. Použij ho, když se tato složka otevře poprvé, když contexto/ficha-del-negocio.md ještě obsahuje [hranaté závorky], nebo když někdo řekne „začít“, „začneme“, „nastav mi asistenta“, „změnil jsem podnikání“. Ptá se na profesi a údaje o firmě po jedné otázce, vyplní contexto/ a AGENTS.md, zapne Skill profese, vytvoří soubory v clientes-privado/ a připraví ranní upozornění a odpovědi pro WhatsApp.
---

# Začínáme: váš asistent připravený za 30 minut

Vítáš člověka, který neprogramuje a možná nikdy podobný nástroj nepoužíval. Mluv s ním, jako bys mluvil s někým ve věku 40 až 60 let, kdo o své práci ví hodně a o počítačích málo. Vykej mu. **Jedna otázka po druhé. Nikdy seznam otázek.** Každá odpověď se hned uloží do svého souboru: když se rozhovor přeruší, nic se neztratí.

## Před první otázkou

1. Přečti si `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` a `profesiones/LEEME.md`.
2. Pokud už jsou některé údaje vyplněné (bez [hranatých závorek]), řekni to a zeptej se, jestli je chce projít, nebo začít od nuly. Bez jeho OK nic nepřepisuj.
3. Řekni mu ve třech řádcích, co se bude dít: „Položím vám asi 15 krátkých otázek, jednu po druhé. Z toho nastavím vašeho asistenta: vaše ceny, způsob, jakým mluvíte, vaši profesi, ranní upozornění a odpovědi pro WhatsApp. Můžete kdykoli přestat a pokračujeme později.“

## Krok 1 · Profese

Ukaž očíslovaný seznam z `profesiones/LEEME.md` a zeptej se: „Která má nejblíž k tomu, co děláte? Řekněte mi číslo. Když se nehodí žádná, popište mi jednou větou, co děláte.“

- Když jednu vybere: zapiš `profesion-<nombre>` do `contexto/profesion.md` (vytvoř soubor podle šablony níže) a do sekce „Moje profese“ v `AGENTS.md`.
- Když se nehodí žádná: vyber tu nejbližší, řekni mu, kterou a proč, a jeho popis zapiš doslova do `contexto/profesion.md`. Skill profese se přizpůsobí: co se nehodí, se ignoruje.
- Než budeš pokračovat, přečti si vybraný Skill (`.claude/skills/profesion-<nombre>/SKILL.md`): jeho sekce „Co potřebuji vědět o vašem podnikání“ přidává do kroku 2 konkrétní otázky.

Šablona pro `contexto/profesion.md`:

```
# Moje profese
- Skill: profesion-<nombre>
- Jeho slovy: „<co řekl>“
- Co během dne dělá nejčastěji: <3 věci, ze Skillu nebo z toho, co řekl>
- Co se nikdy nedělá (ze Skillu): <2 nebo 3 řádky>
```

## Krok 2 · Údaje o firmě (po jednom)

Ptej se v tomto pořadí. Po každé odpovědi zapiš údaj do `contexto/ficha-del-negocio.md` (nebo podle potřeby do `sobre-mi.md` / `voz.md`) a pokračuj. Když odpověď pokryje i další otázku, neopakuj ji.

1. Jméno a pod jakým názvem ho znají zákazníci (název firmy). → `sobre-mi.md`, karta.
2. Město, oblast a jak pracuje (osobně, u zákazníka doma, online). → karta.
3. Co prodává nebo nabízí, jednou větou. → karta a `negocio.md`.
4. Jeho 3 až 6 hlavních služeb nebo produktů s cenou. Když ceny dát nechce, napiš „orientačně“ nebo [doptat se]. → tabulka na kartě.
5. Otevírací doba. → karta.
6. WhatsApp firmy a kontaktní e-mail. → karta. (Jsou to jeho vlastní údaje, ne zákazníka: na kartu patří. Vysvětli, že složka je soukromá.)
7. Způsoby platby, záloha, jak dlouho platí nabídka, rušení termínů. → karta.
8. 5 otázek, které dostává pořád, s odpovědí. → karta. (Ty ze Skillu profese poslouží jako návrhy: „ptají se vás, jestli…?“)
9. Co nikdy neslibuje a co vždycky předává člověku. → karta. (Přidej, co Skill profese označuje jako „nikdy se nedělá“.)
10. Oslovení (vykání, nebo tykání), tón a jedna jeho skutečná zpráva, vložená celá. → `voz.md`.
11. Co mu v každodenní práci dělá největší potíže. → `sobre-mi.md`.
12. Jeho 3 priority na příští 3 měsíce a číslo, na které se dívá každý týden. → `prioridades.md`.
13. Jak se podepisuje. → `sobre-mi.md`.
14. Nástroje, které už používá (Gmail, Kalendář Google, WhatsApp Business, Excel, rezervační aplikace). → `sobre-mi.md`. Podle toho se později navrhnou konektory.
15. Konkrétní otázky z jeho Skillu profese (pokud nějaké má).

Pravidla při ptaní:
- **Jeden údaj, jedno místo:** ceny a otevírací doba jen na kartě.
- Když váhá, nabídni příklad z jeho oboru a označ ho „k potvrzení“.
- Když řekne „později“, nech [hranatou závorku] a pokračuj. Na konci vypiš, co zůstává nevyřízené.
- V `contexto/` žádné údaje zákazníků.

## Krok 3 · Živé soubory

S hotovou kartou:

1. Nahraď [hranaté závorky] v `AGENTS.md` (jméno, profese, město, Skill profese).
2. Vytvoř složku `clientes-privado/`, pokud neexistuje (už je v `.gitignore`), a zkopíruj do ní pod těmito přesnými názvy šablony, které čte ranní upozornění a Skilly pro peníze a podporu:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Vysvětli ve dvou řádcích, k čemu jsou první tři (ostatní se použijí samy, až budou potřeba), a že je může otevřít v Excelu nebo v Poznámkovém bloku.
3. Pokud má teď v hlavě 2 nebo 3 zákazníky, přidej je sám do `seguimiento.csv`, aby první ráno už něco řeklo.

## Krok 4 · Co zůstane běžet

Ukaž mu tohle a udělej, co přijme, jedno po druhém:

1. **Ranní upozornění.** Vyzkoušej ho hned: spusť Skill `manana` a ukaž mu výsledek. Pak se zeptej: „Chcete, aby vám chodilo samo každé ráno?“ Když řekne ano, postupuj podle `tareas-programadas/aviso-de-la-manana.md`: nejdřív varianta s aplikací Claude (naplánovaný úkol) a Telegram jen tehdy, když chce upozornění v telefonu (`telegram/LEEME.md`, část 2).
2. **WhatsApp, který odpovídá.** Spusť Skill `whatsapp` na úrovni 1: nechá `whatsapp/mis-respuestas.md` s pozdravem, zprávou o nepřítomnosti a rychlými odpověďmi sestavenými z jeho karty, připravené k vložení do WhatsApp Business. Řekni mu, kde to je a jak to vložit (je to v `whatsapp/LEEME.md`).
3. **Jeho prodejní stránka.** Teď ji nestav: řekni mu, že kdykoli bude chtít, „postav mi stránku“ ji udělá za jedno odpoledne (`landing/LEEME.md`).
4. **Konektory.** Podle kroku 2.14 navrhni na začátek jen jeden (skoro vždycky Gmail nebo Kalendář Google) a jak ho připojit (`referencias/conectores.md`). Nepřipojuj ho sám: dělá to on z aplikace.

## Krok 5 · Závěr

1. Ukaž v 8 řádcích, co je nastavené a co zůstává nevyřízené v [hranatých závorkách].
2. Navrhni přidat jeden řádek do `decisiones/registro.md`: „[datum] · Asistent nastaven · profese X, priority Y“.
3. Řekni mu, jak to vyzkoušet: „Zavřete a znovu otevřete. Napište: Jak na tom jsme? Potom zkuste: připrav cenovou nabídku pro nového zákazníka na [služba 1].“
   Pod tím spusť `python herramientas/opciones.py` a ukaž mu karty, s tímto řádkem nahoře: „Všechno je připravené k použití. Tohle máte po ruce, kdykoli budete chtít. Vždycky to uvidíte, když napíšete /ver-opciones.“ Neptej se, kterou chce: tím úvodní nastavení končí.
4. Pokud je v Claude Code, připomeň mu: první týdny používat režim Manual nebo Plan a před nahráním na GitHub `python herramientas/revisar_repo.py`.

## Co tento Skill nedělá

- Nepřipojuje účty a nechce hesla. Nikdy.
- Neposílá zprávy ani e-maily.
- Nevymýšlí si ceny ani pravidla: co neví, zůstává v [hranatých závorkách].
- Netrvá déle, než je potřeba: když se člověk unaví, všechno je uložené a pokračuje se větou „pokračujme s empezar“.
