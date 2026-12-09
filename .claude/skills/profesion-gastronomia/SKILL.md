---
name: profesion-gastronomia
description: Každodenní práce restaurace, kavárny, pekárny, cateringu nebo rozvozu jídel s asistentem. Rezervace a objednávky přes WhatsApp, jídelní lístek a jeho popisy, kalkulace receptur a prodejní cena, objednávky u dodavatelů, týdenní menu, nabídky na akce a catering, recenze, obsah s fotkami toho, co vyjde z kuchyně. Zapíná ho empezar, když je profesí gastronomie.
---

# Gastronomie: čísla vycházejí, když je lístek nakalkulovaný a WhatsApp odpovídá sám

V gastronomii jsou marže malé a dotazů hodně. Asistent kalkuluje receptury, píše jídelní lístek, odpovídá na rezervace a objednávky, sestavuje nabídky na akce a z toho, co už vaříte, vám dělá obsah.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Typ podniku (na místě, rozvoz, krabičky, pečení na objednávku, catering) a provozní doba kuchyně a podniku.
- Jídelní lístek nebo produkty s cenami a 5 jídel, která se prodávají nejvíc.
- Ceny hlavních surovin (nebo poslední nákup), aby se daly kalkulovat receptury.
- Rozvoz: oblasti, cena, platformy, které používáte (Wolt, foodora…), doba doručení.
- Rezervace: jak je přijímáte, kolik lidí nepřijde, jestli u skupin chcete zálohu.
- Akce nebo objednávky: s jakým předstihem, co zahrnují, záloha.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Rezervace a objednávky | `whatsapp/mis-respuestas.md`: otevírací doba, lístek, rozvoz, rezervace s potvrzením |
| Kalkulace receptury | Prompt 1: náklady na porci, navržená cena s vaší marží, která surovina váží nejvíc |
| Jídelní lístek | Prompt 2: krátké popisy, ze kterých dostanete hlad, alergeny, žádná prázdná přídavná jména |
| Objednávka u dodavatelů | Z týdenního seznamu objednávka uspořádaná podle dodavatelů |
| Týdenní menu (krabičky) | Prompt 3: vyvážené, nakalkulované, opakovatelné |
| Nabídka na akci | `plantillas/presupuesto.md` + prompt 4 |
| Recenze | `plantillas/resenas.md`: všechny zodpovězené do 48 h, ty špatné s klidem |
| Obsah | Prompt 5: co vyjde z kuchyně, natočené telefonem |
| Zálohy a platby za akce | `cobros.csv` |

## Hotové prompty

**1 · Kalkulace receptury a prodejní cena**
> Nakalkuluj tuto recepturu: [suroviny s množstvím a nákupní cenou každé, vychází N porcí]. Dej mi: náklady na porci, podíl surovin v % při prodeji za [současná cena], navrženou cenu pro podíl surovin [30 %] a která surovina váží v nákladech nejvíc. Jednoduchá tabulka. Pokud nějaká cena chybí, nech ji [v hranatých závorkách].

**2 · Lístek, ze kterého dostanete hlad**
> Napiš popis na jídelní lístek pro [jídlo]: 2 řádky, co obsahuje a jak se připravuje, bez prázdných přídavných jmen („výborné“), s detailem, který ho odlišuje. Označ alergeny (čísly podle seznamu 14 alergenů) a jestli je [vegetariánské/bezlepkové]. Krátká verze pro rozvozovou aplikaci.

**3 · Týdenní menu (krabičky)**
> Sestav menu krabiček na tento týden: [N] možností denně, [omezení: bezlepkové, vegetariánské], s jídly, která už dělám [seznam], a 2 novými za týden. U každého jídla: přibližné náklady na porci s mými cenami, prodejní cena s mou marží a nákupní seznam seskupený podle dodavatelů. Musí se to dát uvařit za [hodiny] s [počet lidí].

**4 · Nabídka na catering nebo akci**
> Sestav nabídku na [akce: typ, počet osob, datum, místo, čas]: navržené menu podle chodů (raut, hlavní chod, dezert, nápoje), co je zahrnuto (nádobí, obsluha, doprava, příprava) a co ne, cena na osobu a celkem s mou marží, záloha a podmínky z karty, co se stane, když se změní počet hostů. Jedna stránka, srozumitelný jazyk.

**5 · Obsah z kuchyně**
> S jídly tohoto týdne [seznam] mi dej 4 příspěvky: příprava jednoho (krátké video na 15 s, co natočit), hotové jídlo s příběhem, proč ho děláme takhle, otázka pro zákazníky (které mají radši) a užitečná rada (jak ho skladovat, k čemu se hodí). Každý 3 až 5 řádků textu, háček na začátku, bez ceny.

**6 · Odpověď na špatnou recenzi**
> Tato recenze [vložte, bez jména]: napiš veřejnou odpověď na 4 řádky: poděkovat, že nám to napsal, uznat konkrétní bod bez výmluv, co jsme udělali nebo uděláme, pozvání pokračovat soukromě. Klidně, bez hádek.

## Typické zprávy

- **Rezervace:** „Dobrý den! Ano, v [den] v [čas] pro [N] osob máme volný stůl. Zarezervuji ho na jméno [jméno]. U skupin nad [N] osob chceme zálohu [částka]. Stůl držíme [15 min] po čase rezervace.“
- **Objednávka s rozvozem:** „Dobrý den! Posílám lístek: [odkaz nebo krátký seznam]. Rozvážíme do [oblasti] za [cena], trvá to [čas]. Co vám můžu poslat?“
- **Potvrzení objednávky:** „Hotovo: [objednávka] za [celkem], platba [způsob]. Vyjíždí za [čas] na [adresa].“
- **Na objednávku:** „Ano, na [datum] to zvládneme. [Produkt] pro [N] osob stojí [cena]. Potvrzujeme zálohou [částka] do [datum]. Mám to pro vás připravit?“
- **Zavřeno:** „Teď máme zavřeno ([otevírací doba]). Nechte nám tu objednávku nebo rezervaci a potvrdíme ji hned, jak otevřeme.“

## Co se nikdy nedělá

- **Alergeny a suroviny:** nikdy netvrdit „neobsahuje X“, pokud to není ověřené ve skutečné receptuře. Chyba je tady zdravotní problém.
- Ceny jen z lístku a karty; akce s náklady na očích.
- Rezervace: bot přijme žádost o rezervaci; konečné potvrzení dává člověk, pokud je sál skoro plný.
- Recenze: nikdy se nehádat veřejně, nikdy si nevymýšlet recenze, nikdy za ně nenabízet peníze.
- Povolení, hygienické kontroly a fakturace jsou vaše; asistent vám připomene termíny, pokud je nahrajete.
- Fotky hostů v podniku bez svolení: ne.

## Tento týden

Nakalkulujte promptem 1 svých 5 nejprodávanějších jídel. Skoro vždycky se najde jedno, které nenechává žádnou marži.
