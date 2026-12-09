---
name: mejorar-una-tarea
description: Vybere úkol týdne, který se vyplatí sundat z vašich ramen, a promění ho v něco, co dělá asistent (šablona, Skill, automatická připomínka), jeden po druhém, s týdnem zkoušení v praxi, než se nechá běžet sám. Použij ho, když někdo řekne „co zautomatizuju teď?“, „tohle dělám každý týden ručně“, „vylepši tenhle úkol“, „co asistenta naučím tento týden“, v pátek, nebo když aprender potřetí označil stejné poučení.
---

# Vylepšit úkol: úkol týdne

Jeden za týden, dotažený. Ne plán deseti věcí: jeden úkol, který v pátek už neděláte vy. Po měsíci takové práce je asistent opravdu užitečný a začnete sami vidět, které úkoly přijdou na řadu dál.

## Kdy

- V pátek odpoledne, 20 minut: vybere se úkol na příští týden.
- Když vás nějaký úkol uprostřed týdne „štve“.
- Když `aprender` potřetí označil stejné poučení: už to není poučení, je to něco, co je potřeba postavit.

## Co si přečte, než se začne ptát

`contexto/prioridades.md`, `contexto/sobre-mi.md` (co dělá největší potíže), `decisiones/registro.md` (co už se postavilo nebo zamítlo), `memoria/lecciones.md`, existující Skilly a `trabajos/` za posledních 14 dní (tam je vidět, o co se žádalo ručně několikrát).

## 1 · Najdi kandidáta: tři šuplíky

Místo povídání o tom, „co automatizovat“, se týden projde třemi otázkami, v tomto pořadí:

1. **Šuplík opakování:** „Co jste tento týden psal nebo vysvětloval víc než jednomu člověku skoro stejnými slovy?“ (zprávy, nabídky, popis cesty, stejné „posílám údaje“).
2. **Šuplík odkládání:** „Co se neudělalo, nebo se udělalo pozdě, protože jste se k tomu nedostal?“ (vybrat platbu, odpovědět, požádat o recenzi, aktualizovat tabulku).
3. **Šuplík leknutí:** „Co vám tento týden uteklo nebo se pokazilo?“ (nepotvrzený termín, propadlá lhůta, stará cena).

Co se objeví ve dvou šuplících, je kandidát. Když ve všech třech, není o čem mluvit.

Výstup: nejvýš 3 kandidáti, každý na jeden řádek, s šuplíkem, do kterého spadl. „Který tento týden?“

## 2 · List s pokyny

Než se cokoli postaví, majitel asistentovi úkol vysvětlí **tak, jak by ho vysvětlil někomu, kdo zítra nastupuje**, v krátkém listu, který asistent vyplní jeho odpověďmi:

- **Začíná, když:** co ho spouští (přijde zpráva, je pondělí, něco propadá, skončí zakázka).
- **Potřebuje:** odkud se berou údaje (karta, tabulka, e-mail, co pošle zákazník).
- **Dělá:** kroky tak, jak je děláte vy, i ty, které se zdají samozřejmé.
- **Odevzdá:** co vyjde a kam to jde (koncept, řádek v tabulce, upozornění).
- **O čem rozhodujete jen vy:** místo, kde nechcete, aby rozhodoval někdo jiný (schválit, podepsat, dát cenu mimo ceník).
- **Jak poznáte, že to dopadlo dobře:** údaj, na který se podíváte.

Pokud majitel nedokáže vyplnit „Dělá“ v méně než 8 jasných krocích, úkol ještě není připravený k předání: zapíše se jako „podívat se v klidu“ a vybere se jiný kandidát. Není to neúspěch, je to informace.

## 3 · Co bude s úkolem?

S vyplněným listem jedna ze tří možností, v tomto pořadí:

| Verdikt | Kdy | Co se stane |
|---|---|---|
| **Zrušit** | Nikdo si nevšimne, když se přestane dělat, nebo se dělá „protože se to tak vždycky dělalo“ | Přestane se dělat. Zapíše se do `decisiones/registro.md`. Je to nejlepší možný výsledek |
| **Zkrátit** | Je potřeba, ale polovina kroků je kopírování, hledání nebo přepisování načisto | Ty kroky převezme asistent; rozhodnutí zůstává majiteli. Je to nejčastější případ |
| **Nechat** | Je to čistě váš úsudek nebo to, čeho si na vás zákazník osobně cení | Nesahá se na něj. Zapíše se, aby se znovu nenavrhoval |

## 4 · Kolik dělá sám: tři stupně

U toho, co se „zkracuje“, začíná asistent na nejnižším stupni a výš jde, jen když týden proběhl bez chyb.

| Stupeň | Jak funguje | Na další přejde, když |
|---|---|---|
| **S vámi vedle** | Požádáte o to pokaždé a díváte se na každý výsledek | Pětkrát po sobě bez jediné opravy |
| **Nechá vám koncept** | Udělá to, aniž byste žádali (nebo naplánovaným úkolem), a nechá vám výsledek ke schválení | Dva týdny, kdy jste skoro všechno schválili beze změn |
| **Ukáže jen neobvyklé** | Udělá to a uloží; ukáže vám jen to, co se vymyká | Nikdy u toho, co odesílá, vybírá peníze, zveřejňuje nebo maže: to zůstává vždycky s vaším OK |

Co se týká peněz, zákazníků nebo něčeho veřejného, nejde nad druhý stupeň. Tečka.

## 5 · To nejmenší, co funguje

Postav minimum, které list vyřeší, v tomto pořadí, a zastav se u prvního, které stačí:

1. **Šablona** v `plantillas/`, kterou asistent vyplní, když o to požádáte.
2. **Skill** s kroky z listu (`memoria-y-skills`, sekce 4), aby to každá relace dělala stejně.
3. **Připomínka nebo naplánovaný úkol** (`tareas-programadas/`), až když Skill týden fungoval ručně.
4. **Malý skript** v `herramientas/`, pokud je část s kopírováním a úklidem pořád stejná.

Na začátek souboru, který vznikne, patří jeden řádek: „Zkušební týden: od [datum]. Spouštět ručně a číst každý výsledek do [datum + 7]“. Do toho data se neplánuje a nepřechází na vyšší stupeň.

## 6 · Další pátek

Než se vybere další úkol, změří se úkol z minulého týdne posledním řádkem listu („jak poznáte, že to dopadlo dobře“) a jednoduchým číslem: kolikrát proběhl, kolikrát se musel opravit, kolik času vám vrátil. Tři možné výsledky: přejde o stupeň výš, zůstane ještě týden na stejném, nebo se vrátí k listu, protože něco chybělo.

## Co pokaždé nechá

- Záznam v `decisiones/registro.md`: úkol, verdikt, stupeň a data zkušebního týdne.
- Co se postavilo (šablona, Skill, úkol nebo skript), s řádkem o zkušebním týdnu.
- Shrnutí v 6 řádcích: který úkol, který šuplík, co se postavilo, jak se měří, kdy se kontroluje.

## Pravidla

- Jeden úkol za týden. Druhý počká do dalšího pátku.
- Zrušit před zkrácením; zkrátit před stavěním něčeho nového.
- Nic, co odesílá, vybírá peníze, zveřejňuje nebo maže, nejde nad „nechá vám koncept“.
- Když se list s pokyny nedá napsat, úkol se zatím nepředává.
- Sahá se jen na `decisiones/registro.md` a na to, co se postaví.
