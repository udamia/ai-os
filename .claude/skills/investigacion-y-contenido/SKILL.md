---
name: investigacion-y-contenido
description: Průzkum a obsah pro návod, kurz nebo materiál. Skutečné knihy a zdroje ke studiu, průzkum se zdroji označenými [O] nebo [D], „megaprompt“, který definuje produkt (co prodává a co ne, co je zakázané, co povinné, struktura, jak se píše), a 5 textů reklam. Použij ho, když někdo řekne „prozkoumej X“, „sestav megaprompt“, „najdi skutečné knihy o X“, „napiš zkušební verzi“, „5 textů na start“.
---

# Průzkum a obsah

Stojí mezi názvem a úhlem (P1 v `ebook-de-cero`) a napsaným textem. Tady vzniká to, co produkt slibuje: nekrátí se to.

## Krok 0 · Přečti, co už existuje

`trabajos/<producto>/00-brief.md`, průzkum z P1, banku hlasu zákazníka, pokud existuje (`brief-angulo-oferta`). Co už existuje, se zkontroluje, nepředělává se.

## Krok 1 · Skutečné knihy a zdroje

- 3 a víc knih, kurzů nebo zdrojů, které by k tématu četl odborník: název, autor, odkaz a **proč se hodí**. Do `contenido/fuentes.md`.
- Co čtenáři chválí a kritizují: **recenze se 3 hvězdičkami jsou ty upřímné**; otázky kupujících („obsahuje to X?“) prozradí, co kupujícímu chybělo. O co žádají a kniha to nemá, je obsah pro tu naši.
- **Co je zdarma a proč to nestačí:** nejsledovanější bezplatný návod k tématu a jeho nejoblíbenější komentáře. Co lidé ani po zhlédnutí pořád nedokážou vyřešit („nejde mi to“), to musí produkt vyřešit krok za krokem.
- Pokud se objeví **kotva kategorie** (kniha, kterou zná celé publikum), přečti si ji, než začneš psát.
- Koupit si produkt konkurence a studovat ho, ano. **Převzít jeho obsah, nikdy.**

## Krok 2 · Průzkum obsahu se zdroji

`contenido/investigacion.md`:

- Jeden blok na každé téma produktu, s konkrétními fakty.
- **Každý fakt označený [O]** (ověřeno, s URL stránky, kde se četl) **nebo [D]** (dovozeno). **Shrnutí od vyhledávače není zdroj:** pomůže najít URL; fakt se čte na stránce a opíše přesně, s číslem a jednotkou.
- Když se fakt nedá najít: „Chybí údaj“ a co hledat. Nikdy se nevymýšlí.
- Na konci: zdroje, **„Otevřené otázky“** (všechna „chybí údaj“ pohromadě) a **„Vyvrácené“** (co se bralo jako pravda a zdroje to vyvracejí: do produktu se to nepíše).
- Zdroj přečtený jen napůl (placená zeď, video bez přepisu) se označí „částečně“, nikdy se nebere jako přečtený.
- Hledej v jazyce trhu a slovy, jaká používají lidé; našeptávač vyhledávače a „lidé se také ptají“ prozradí, na co se publikum ptá: každá opakovaná otázka je kandidát na kapitolu.
- **Cizí nástroje, aplikace, tarify a ceny se ověřují na jejich oficiálním webu, s datem.** Co za pár měsíců zastará, se neučí.
- Odborný obsah, který se nedá vymyslet (recepty, dávkování, vzory, předpisy): o tom, jak se dělá, rozhoduje majitel, písemně (povinný zdroj, nebo AI s přísnou kontrolou, případ od případu).

## Krok 3 · Megaprompt

`contenido/megaprompt.md`. Produkt se nepíše v chatu: píše se s tímto dokumentem vedle. Sekce v pořadí:

1. **Hlavička:** název, značka, verze a datum. Trh a styl oslovení. Publikum.
2. **ROLE:** kdo píše, pro koho, jakým tónem. Bez nadsázky, nikdy povýšeně, krátké věty, bez žargonu. Pokud jde o impulzivní nákup (nízká cena): nic z logiky drahého kurzu (dlouhý příběh autora, hluboké námitky); zmíněné nezdařené pokusy jsou všední („třikrát jsem to zkoušel a nevyšlo to“).
3. **CO PRODÁVÁ (a co NE):** slib a mechanismus **s vlastním názvem** („bez vlastního názvu to není mechanismus, je to zaměnitelný slib“). A proč nestačí to, co je zdarma.
4. **ZAKÁZANÉ:** slova a sliby, které tam nepatří. U zdraví, peněz nebo těla: léčba, čísla o hubnutí, zaručené lhůty, léky, značky.
5. **POVINNÉ:** upozornění a poznámky, se stránkou, kam každé patří.
6. **STRUKTURA:** bloky s počtem stran a tím, co každý zahrnuje. Jedna myšlenka na část; každá část funguje sama o sobě. Výsledek je ve slibu už vysoko: struktura posouvá **čas a námahu** (plán po dnech, krátké kroky, hotové šablony).
7. **BONUSY** (nejvýš 5): zdarma, praktické, každý navázaný na námitku („bonus 2 odpovídá na ‚nemám čas‘“).
8. **PLACENÉ DOPLŇKY:** nikdy bonusy; každý pokrývá jiný rozměr stejné práce (víc obsahu, postup krok za krokem, to, co ukáže výsledek). Ceny na kartě, ne tady.
9. **JAK PSÁT:** styl oslovení, jednotky, délka, žádné „jak jsme viděli na straně 14“.
10. **CO ZKONTROLOVAT, než se to prohlásí za hotové:** všechno, co slibuje stránka a reklamy, je uvnitř; nula zakázaných slov; inzerovaná celková hodnota odpovídá tomu, co obsahuje; nula faktů [D] nebo vyvrácených podaných jako fakta; **že neutekl ze svého oboru** („digitální produkt“ je formát, ne obor: když se objeví „podnikatel“, „škálovat“, „guru“ a obor to není, přepíše se).

Nápad majitele se **uspořádá, doplní a posílí**, nenahrazuje se.

## Krok 4 · 5 textů reklam

- Základ: texty těch, kdo ve vašem oboru inzerují nejdéle: který je vítězný a od kdy, jaké vedlejší úhly drží, co tento týden testuje, na jakou třenici odpovídá („jak to přijde“, „funguje to, i když…“). Ty, které uvádějí cenu, se studují jen kvůli struktuře: ty vaše jsou bez ceny.
- 5 variant, **každá s jiným úhlem**, s hlavním textem, titulkem a popisem, připravené ke vložení. Háček v prvním řádku, konkrétní přínosy, jasná výzva. Aspoň jedna odstraňuje hlavní třenici.
- Pravidla z `guiones-y-copys` G2: žádná cena, problém obecně (nikdy tvrzení o člověku), doručení popsané jako samozřejmost, naléhavost jen skutečná, jeden styl oslovení.

## 🛑 P2 · Obsah a texty

Co se ukáže: obsah v 10 až 15 řádcích, každý bonus a doplněk na jeden řádek, režim (zkušební verze, nebo plná), předběžný prodejní formát, 5 textů jako dokument. Majitel opraví obsah, bonusy a texty. Na ceny se tady neptá.

## Krok 5 · Zkušební verze (jen pokud je režim „levně vyzkoušet“)

- Rozsah zúžený majitelem: hlavní produkt a 1 nebo 2 bonusy; zbytek po prvním vítězi.
- Text: jeden `.md` na každý blok megapromptu v `contenido/texto/`.
- Kontrola proti megapromptu, zapsaná: nula zakázaných slov, nula slibů ze seznamu, upozornění tam, kde mají být, nula sklouznutí do druhého stylu oslovení (Grep omezený na `contenido/`).
- Jednoduché PDF: `ebook-de-cero`, „PDF“.

## 🛑 P2B · Napsaný text

Jeden řádek s počty („14 500 slov, 0 zakázaných slov, 0 změn stylu oslovení“) a PDF.

## Kontrolní seznam

- [ ] P0 a P1 uzavřené, než se začne psát.
- [ ] Každý fakt se zdrojem a označený [O] nebo [D]; co chybí, říká „Chybí údaj“; co je částečné, „částečně“.
- [ ] Žádný fakt nepochází jen ze shrnutí vyhledávače.
- [ ] Megaprompt s 10 sekcemi, jeden styl oslovení, seznam zakázaného, pokud je obor citlivý.
- [ ] Bonusy zdarma a placené doplňky odděleně; každý bonus se svou námitkou.
- [ ] Žádný žargon mimo obor.
- [ ] 5 textů, každý s jiným úhlem, bez ceny.
- [ ] Všechno, co se bude slibovat, je uvnitř.
