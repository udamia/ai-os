---
name: profesion-consultor
description: Každodenní práce nezávislého konzultanta, poradce nebo mentora s asistentem. Úvodní diagnóza, nabídka, která uzavře obchod (jeho problém jeho slovy), cena za projekt nebo paušál, zápisy a sledování každého klienta, zprávy, které dávají smysl, příprava schůzek, přehled zájemců, platby podle milníků a obsah, který ukazuje úsudek. Zapíná ho empezar, když je profesí konzultant nebo poradce.
---

# Konzultace a poradenství: prodávejte úsudek, ne hodiny

Konzultant žije ze tří dokumentů: z nabídky, která uzavře obchod, ze zprávy, která dává smysl, a ze zápisu, který drží věci v pořádku. A z jednoho zvyku: sledování. Asistent udělá ty tři dokumenty a na sledování nezapomene.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- V čem radíte, jakému typu klienta (velikost, obor) a jaký typický výsledek přinášíte.
- Jak účtujete (projekt, měsíčně, hodinově, podle výsledku) a co každá forma zahrnuje.
- Vaše metoda ve 3 až 5 krocích (ta, kterou opakujete u každého klienta): je to váš „mechanismus s vlastním jménem“.
- Vaše šablony: nabídka, zpráva, zápis.
- Kolik nabídek měsíčně pošlete a kolik se uzavře.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| První schůzka | Prompt 1: průvodce otázkami k diagnóze |
| Nabídka | Prompt 2: týž den jako schůzka, s jeho problémem jeho slovy |
| Zápis z každé schůzky | `resumen-de-reunion` → `plantillas/acta-de-reunion.md`, s tím, kdo co udělá |
| Měsíční nebo závěrečná zpráva | Prompt 3: shrnutí ve 3 větách, co se udělalo, čeho se dosáhlo, co přijde dál |
| Přehled zájemců | `clientes-privado/seguimiento.csv`: zájemce, odeslaná nabídka, připomínka po 3 a 7 dnech |
| Příprava schůzky | Prompt 4: poslední e-maily a předchozí zápis → co přinést, o co požádat |
| Platby podle milníků | `cobros.csv` |
| Obsah | Prompt 5: jedna myšlenka týdně, která ukazuje úsudek, aniž by prozradila celou metodu |

## Hotové prompty

**1 · Úvodní diagnóza**
> Sestav průvodce otázkami na první schůzku s možným klientem z oboru [obor], který přichází kvůli [zdánlivý problém]: 12 otázek v pořadí (současná situace v číslech, co už zkoušeli, co je pro ně těžké, co se stane, když se nic nezmění, kdo rozhoduje, termín a rozpočet), s tím, čemu u každé odpovědi naslouchat. A 3 znaky, že to není klient pro mě.

**2 · Nabídka, která uzavře obchod**
> S těmito poznámkami ze schůzky [vložte] sestav nabídku: 1) diagnóza jeho situace jeho vlastními slovy, 2) čeho dosáhneme (konkrétní, měřitelný výsledek), 3) jak: moje metoda v [N] krocích s tím, co se v každém děje, 4) výstupy a termíny, 5) co od nich potřebuji, 6) investice [z karty nebo v hranatých závorkách] a platební podmínky, 7) další krok s datem. Jedna nebo dvě stránky, profesionálně, bez vaty.

„Diagnóza jeho vlastními slovy“ je to, co obchod uzavírá: klient cítí, že jste ho poslouchali.

**3 · Zpráva, která dává smysl**
> Údaje za období [vložte: co se udělalo, metriky, srovnání]. Sestav zprávu pro klienta: 1) shrnutí ve 3 větách bez žargonu, 2) co se udělalo, 3) jaké byly výsledky a proč, 4) co jsme upravili, 5) plán na další období, 6) co od nich potřebuji. Jedna stránka. Klient není technik: každá metrika vysvětlená, nebo vynechaná.

**4 · Příprava schůzky**
> Zítra mám schůzku s [klient]. S předchozím zápisem [vložte] a těmito e-maily [vložte] mi v 10 řádcích řekni: co zůstává otevřené na každé straně, co mám přinést, o co je mám požádat, které téma může být obtížné a jak na něj, a 3 otázky, kterými schůzku otevřít.

**5 · Obsah, který ukazuje úsudek**
> K [moje téma] mi dej 4 příspěvky na tento týden: chyba, kterou často vidím u [typ klienta], a jak se jí vyhýbám, malý případ (anonymizovaný) s před a po, otázka, kterou kladu při každé diagnóze, a proč, a podložený názor na [trend]. Každý 5 až 8 řádků, háček na začátku, ve 3 ze 4 žádné prodávání.

**6 · Ďáblův advokát**
> Tohle je moje doporučení pro [klient]: [vložte]. Hraj ďáblova advokáta: 5 důvodů, proč by mohlo selhat, jaké informace mi chybějí, abych si byl jistý, a co by jim řekl můj konkurent. Bez změkčování.

## Typické zprávy

- **Po první schůzce:** „Děkuji za váš čas. Jak jsme se domluvili, nabídku vám pošlu [datum]. Kdyby mezitím cokoli vyvstalo, napište mi.“
- **Připomínka nabídky (3. den):** „Dobrý den, [jméno], měl jste čas podívat se na nabídku? Pokud je potřeba něco upravit nebo máte dotaz, můžeme to probrat za 15 minut, kdy se vám to hodí.“
- **Připomínka (7. den, poslední):** „Píšu kvůli tomu naposledy, ať vás neotravuji: pokud teď není vhodná chvíle, rozumím a jsem tu, až mě budete potřebovat. Pokud ano, můžeme začít, kdy řeknete.“
- **Platba za milník:** „Dokončili jsme [milník]. Posílám fakturu na [X %] ve výši [částka], splatnou [datum].“

## Co se nikdy nedělá

- **Údaje klientů a jejich čísla jen v `clientes-privado/`.** V obsahu jsou případy anonymizované, a pokud jsou rozpoznatelné, se svolením.
- **Nikdy v nabídce neslibovat výsledek, který nemáte v rukou;** slibte práci a výsledek odhadněte s předpoklady.
- Doporučení, která se dotýkají peněz, daní nebo právních věcí klienta, se ověřují u příslušného odborníka.
- Mlčenlivost: co vám řekne jeden klient, neslouží k obsahu ani nabídce pro jiného.
- Asistent připravuje; konečné doporučení a podpis jsou vaše.

## Tento týden

Pošlete nabídku týž den jako schůzku, promptem 2. Rychlost odpovědi uzavře víc obchodů než cena.
