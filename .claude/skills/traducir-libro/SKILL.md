---
name: traducir-libro
description: Přeloží už schválený návod, e-knihu nebo dlouhý dokument do jiného jazyka, přizpůsobený zemi (zákony, jména, aplikace, které tam nejsou, žádné ceny), po úsecích a s glosářem, se strojovou kontrolou, kontrolou rodilým redaktorem, obálkou v tom jazyce a PDF. Použij ho, když někdo řekne „přelož [návod] do [jazyk]“, „dej dokument do angličtiny“, „udělej verzi pro [země]“, „obálky v [jazyk]“. Dvě cesty, textové PDF s obálkou (rychle, na vyzkoušení trhu) nebo ilustrované vydání stránku po stránce.
---

# Přeložit knihu nebo dokument

Překládat není vyměňovat slova: je to zařídit, aby to člověk z dané země četl, jako by to tam bylo napsané. Proto je tu glosář, přizpůsobení zemi, strojová kontrola a rodilý redaktor, který text projde.

## Krok 0 · 🛑 TL0 · Brief (jedna obrazovka)

1. **Co se překládá, do jakého jazyka a pro jakou zemi.** Stejný jazyk se mění podle země (brazilská, nebo evropská portugalština; mexická, nebo španělská španělština; americká, nebo britská angličtina; čeština a slovenština jsou dva různé jazyky).
2. **Cesta:** A, textové PDF s obálkou (na vyzkoušení, jestli trh reaguje: rychle a levně), nebo B, ilustrované vydání stránku po stránce (když už trh prodával). Ve výchozím stavu A.
3. **Zdroj:** nejlépe zkontrolovaná verze, kterou máte. Pokud překládáte do více jazyků, nejlepší je nejdřív udělat čistou anglickou verzi a překládat z ní („pivot“): co zastaralo, se opraví jednou, ne v každém jazyce.
4. **Jak oslovovat čtenáře** (vykání, nebo tykání; některé jazyky mají dvě formy) a název každé kapitoly.
5. **Co už existuje**, aby se nic nepředělávalo.

## Krok 1 · Glosář jazyka (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- **Styl oslovení** vůči čtenáři (a vůči AI, pokud kniha obsahuje prompty: může být jiný; v češtině čtenáři vykání, AI tykání), uvozovky daného jazyka („…“ v češtině) a formát čísel (1 000 · 20 %).
- **Pevné štítky** v knize (DEN 1, „Výsledek:“, „Zkuste:“) v celé knize vždycky stejné.
- **Vlastní jména a postavy:** tabulka originál → místní, stejné jméno v celé knize, města z dané země.
- **Údaje specifické pro zemi:** zákon o ochraně osobních údajů a místní úřad (v Česku GDPR a Úřad pro ochranu osobních údajů), čísla tísňového volání (v Česku 112 a policie 158), „aplikace vaší banky“ místo služby, která tam neexistuje, místní doklad totožnosti. **Žádné vymyšlené zákony, paragrafy ani čísla:** pokud bezpečný ekvivalent neexistuje, nechte to obecně.
- **Aplikace a nástroje, které v daném jazyce nebo zemi chybějí nebo se liší** (nabídky v angličtině, nedostupné funkce). Co se nepodařilo ověřit, se zapíše jako „ověřit“ a kniha použije obrat „nebo podobný název“.
- **Žádné ceny ani částky s měnou**, ani v příkladech.

Glosář a názvy se ukážou. Kdo schvaluje: majitel (nebo rodilý mluvčí, kterému věří).

## Krok 2 · Překlad po úsecích

- Úseky nejvýš po 30 000 znacích; jeden subagent na úsek (nebo asistent jeden po druhém), s pokynem: než začneš, přečti si glosář a pravidla; **nic se nepřidává, nezkracuje ani nepřeskakuje** (stejné nadpisy, seznamy, rámečky, prompty a tabulky jako ve zdroji); má to znít rodile, ne přeloženě; styl oslovení podle glosáře.
- Na co se nesahá: struktura dokumentu (nadpisy, formátovací značky), číslování, názvy souborů.

## Krok 3 · Strojová kontrola

- Stejný počet nadpisů, seznamů, rámečků a promptů jako ve zdroji, soubor po souboru (spočítá je malý skript). Rozdíly = úsek k předělání.
- Zatoulaná slova v původním jazyce (hledej 50 nejčastějších).
- Náhradní znaky (�), chybějící háčky a čárky a zbytky z původní země (měny, názvy služeb).

## Krok 4 · Kontrola rodilým redaktorem

- Jeden kontrolor na knihu (dvě krátké spolu; dlouhá ve dvou polovinách): subagent `traductor-nativo`, s uvedenou zemí. Opravuje v souboru, nepřepisuje.
- Co obvykle opravuje: částky s měnou v příkladech, skloňování značek a jmen (v češtině „v ChatGPT“, „s Claudem“), postavy, které zůstaly s původním jménem, smíšený rod v první osobě (sjednotit na jednu formu), názvy, které se liší mezi dvěma polovinami téže knihy (koordinátor je na konci sladí).
- Žádná data vydání, žádná čísla modelů chatu, žádná jména týmu.
- Každý kontrolor odpoví v 6 řádcích: co se změnilo, s počty, a **která tlačítka nebo názvy zůstaly neověřené, aplikace po aplikaci.** To jde do záznamu.

## Krok 5 · Obálka (🛑 TL2)

`tapas-y-mockups` krok 4: celá obálka do nástroje na obrázky, s přesnými texty v daném jazyce; předělává se kvůli skutečným chybám, ne kvůli jedné čárce. Kontrola písmeno po písmenu, i malých dekorativních textů (pečeti, hřbet).

## Krok 6 · PDF a závěr (🛑 TL3)

- PDF s obsahem, čísly stránek a záložkami (`ebook-de-cero`, „PDF“). Pevné texty PDF (obsah, „strana“) v daném jazyce.
- Kontrola: úplné záložky, poslední kapitola na místě, žádné �, žádné zbytky z původní země.
- List s 6 stránkami jako miniaturami, na kontrolu znaků a zalomení řádků.
- Doručení: finální složka pro daný jazyk, odkaz vyzkoušený bez přihlášení a seznam „ke kontrole“ (neověřená tlačítka, sporné místní názvy).

**Vyjít s tím, co je:** jemné úpravy pro zemi se dělají, když trh reaguje; když se neprodává, nic se neupravuje.

## Cesta B · Ilustrované vydání

Když už trh prodával: každá stránka se v nástroji na obrázky udělá znovu **s finální stránkou zdroje jako jediným vzorem** (vyjde stejně, mění se jen jazyk), pilot z obálky a 2 stránek s OK, než se udělá zbytek, dvě kola kontroly (nástroj u 10 až 15 % stránek udělá chybu), číslo stránky se přidá při sestavení PDF, nikdy se nevpaluje do obrázku.

## Pravidla

- [ ] Schválený zdroj. Nic se nepřidává, nezkracuje ani nepřeskakuje.
- [ ] Žádné ceny ani částky s měnou.
- [ ] Nic z původní země: postavy, zákony, doklady, služby.
- [ ] Nic vymyšleného: bez bezpečného údaje pro danou zemi nechat obecně.
- [ ] Celá obálka, žádné záplaty.
- [ ] Neověřená tlačítka zapsaná.
- [ ] Pokud je cílem čeština: vykání vůči čtenáři, tykání v promptech pro AI, a jen to. Pokud španělština: argentinské voseo, neutrální tuteo, nebo španělská varianta, jen jedna. Pokud angličtina: americký, nebo britský pravopis, jen jeden.
