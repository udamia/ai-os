---
name: entrevistame
description: Vedený rozhovor, který vytáhne z hlavy něco, co ještě není napsané (nápad, plán, postup, který znáte jen vy, těžké rozhodnutí), a nechá to uspořádané v souboru. Použij ho, když někdo řekne „udělej se mnou rozhovor“, „ptej se mě na X“, „pomoz mi promyslet X“, „chci ten nápad dostat na papír“, „doplňme, co chybí o mém podnikání“. Co se potvrdí, jde do contexto/ nebo decisiones/; zbytek zůstane v souboru s rozhovorem.
---

# Udělej se mnou rozhovor: povídání se zapisovatelem

Na to, co máte v hlavě a ne v souboru. Asistent je zároveň tazatel i zapisovatel: klade krátké otázky, čas od času zopakuje, čemu rozuměl, a na konci vám nechá uspořádaný list s tím, co je jasné, co je ještě potřeba rozhodnout a co je potřeba zjistit.

## Tři druhy rozhovoru

| Druh | K čemu | Jak končí |
|---|---|---|
| **Dostat nápad na papír** | Nová služba, akce, změna ve způsobu práce | List s nápadem napsaným načisto a dalšími kroky |
| **Sestavit plán** | Něco s daty a částmi (stěhování obchodu, sezóna, spuštění) | Plán po týdnech, s tím, kdo co dělá |
| **Doplnit kontext** | Co asistent o vašem podnikání nebo o vás ještě neví | Aktualizované stránky v `contexto/` |

Když není jasné, o který jde, je to první otázka.

## Před první otázkou

1. Přečti si `AGENTS.md` a to z `contexto/`, co se tématu týká. Na to, co už je napsané, se znovu neptej; pokud je potřeba, potvrď to jedním řádkem („Mám poznamenáno, že máte otevřeno od 9 do 18: platí to pořád?“).
2. Otevři list rozhovoru v `trabajos/charlas/RRRR-MM-DD-<tema>.md` (pokud už k tématu nějaký existuje, zeptej se, jestli pokračovat v něm). Nahoře: téma, druh rozhovoru, datum a tři prázdné sekce níže.
3. Jeden řádek pro majitele: kde list je a jak bude rozhovor probíhat („krátké otázky, po každých třech shrnu, čemu jsem rozuměl, přestat můžete kdykoli“).

## Jak rozhovor probíhá

- **Jedna otázka, krátká.** Když odpověď potřebuje příklad, dej ho z jeho oboru a řekni, že je to příklad.
- **Od velkého k malému:** nejdřív k čemu a pro koho; potom jak; nakonec kolik a kdy.
- **Po každých třech odpovědích ozvěna:** asistent ve dvou nebo třech řádcích zopakuje, čemu rozuměl („takže: X, Y, a Z zůstává otevřené“), a zapíše to do listu. Když je ozvěna špatně, majitel ji hned opraví a opraví se i list. Tak se nedorozumění nehromadí.
- **Před změnou tématu a před koncem se list vždycky zapíše.** Když zápis selže, řekni to a oprav to, než budeš pokračovat.
- **Co se neví, se nevymýšlí:** jde do „Zjistit“, s tím, kdo to může vědět (účetní, dodavatel, pohled do tabulky).
- **Co navrhne asistent, se označí jako návrh.** Co říká majitel, jde jeho slovy, když na formulaci záleží (cena, věta, kterou používá, název).
- **Rozhodnutí se drží odděleně od nápadů:** „uděláme to takhle“ je rozhodnutí; „mohlo by to být“ je nápad.
- Když téma dojde nebo majitel řekne „skončeme“, skonči. Poslední otázka, jen pokud nezazněla: „Co vás na tom trápí, na co jsem se nezeptal?“.

## List

```
# <Téma> · rozhovor z <datum> · druh: <dostat nápad na papír / sestavit plán / doplnit kontext>
Stav: probíhá | pozastaveno | dokončeno

## Co je jasné
- <fakt nebo rozhodnutí, slovy majitele, pokud na tom záleží>

## Co je ještě potřeba rozhodnout
- <varianta A / varianta B, jaká informace k rozhodnutí chybí>

## Zjistit
- <co> → <kdo nebo kde>

## Návrhy asistenta (nepotvrzené)
- <nápad>

## Rozhovor, popořadě
- <čas> · <téma otázky> · <co řekl, jedním řádkem>
```

Když pozdější odpověď změní dřívější, ta dřívější se nemaže: připiš „(změněno: viz <čas>)“.

## Při ukončení nebo pozastavení

1. Projdi list znovu a hledej rozpory (dvě věci, které nemůžou platit zároveň). Označí se v „Co je ještě potřeba rozhodnout“; asistent nevybírá za majitele.
2. **Rozhovor o kontextu:** co je v „Co je jasné“, jde na příslušnou stránku v `contexto/`, bez přepsání toho, o čem se nemluvilo, s datem. Rozhodnutí jdou do `decisiones/registro.md`. Zbytek zůstává v listu.
3. **Nápad nebo plán:** výsledkem je list. Pokud z něj vyšel opakovaný úkol k předání, navrhni `mejorar-una-tarea`; pokud nový produkt nebo služba, `lanzar-producto`. Samy se nespouštějí.
4. Uzavři v 5 řádcích: kde je list, co šlo do `contexto/` nebo `decisiones/`, co je ještě potřeba rozhodnout, co zjistit a kde navázat.

## Co nedělá

- Nic neposílá, bez OK nemění pravidla v `AGENTS.md` a nechce ani neukládá hesla nebo údaje zákazníků.
- Vlastní návrh nemění v údaj o firmě: do `contexto/` se dostane jen to, co majitel potvrdil.
