---
name: profesion-recursos-humanos
description: Každodenní práce toho, kdo dělá nábor nebo personalistiku (personální agentura, HR tým, nezávislý náborář), s asistentem. Popis pozice a inzerát, první seřazení anonymizovaných životopisů, průvodce pohovorem podle kompetencí, nepříjemné oznámení, zaučení na 30-60-90 dní, firemní průzkumy převedené na témata, nabídky firmám, honoráře. Zapíná ho empezar, když je profesí personalistika. O lidech rozhoduje člověk.
---

# Personalistika a nábor: víc času s lidmi, méně s papíry

Asistent se postará o mechanickou část: inzeráty, první třídění, průvodce pohovorem, oznámení. **Nevyjednatelné pravidlo: osobní údaje uchazečů a zaměstnanců se anonymizují a o lidech rozhodujete vy.**

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Pro koho pracujete (klientské firmy, vlastní firma), jaké profily hledáte nejčastěji.
- Jak účtujete (za obsazení, % z platu, paušál, hodinově) a co obsazení pozice zahrnuje.
- Váš proces (zveřejnění, třídění, pohovory, užší výběr, reference) a jak dlouho trvá.
- Jaké nástroje používáte (pracovní portály, ATS, tabulky).
- Co od vás při náboru vyžaduje zákoník práce a ochrana osobních údajů (na co se nesmí ptát, souhlas se zpracováním údajů).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Otevřít výběrové řízení | Prompt 1: popis pozice a inzerát, který přitáhne správný profil |
| Přijde 80 životopisů | Prompt 2: první seřazení anonymizovaných životopisů, s váženými kritérii a upozorněním na zkreslení |
| Pohovor | Prompt 3: průvodce podle kompetencí, čemu naslouchat, varovné signály, na co se neptat |
| Sdělit něco nepříjemného | Prompt 4 |
| Nastupuje někdo nový | Prompt 5: zaučení na 30-60-90 dní |
| Firemní průzkum | Prompt 6: 200 otevřených odpovědí převedených na témata a kroky |
| Sledování uchazečů | `clientes-privado/seguimiento.csv` pro každé řízení: fáze, další krok, datum |
| Honoráře | `cobros.csv` podle milníků řízení |

## Hotové prompty

**1 · Popis pozice + inzerát**
> Napiš dva texty pro obsazení pozice [pozice] ve firmě [firma: obor, velikost, kultura ve 2 řádcích]: 1) popis pozice: poslání, odpovědnosti, povinné a výhodou požadavky (opravdu oddělené), 2) inzerát pro [pracovní portál / LinkedIn]: má prodat výzvu a kulturu, ne seznam nároků. Tón [formální / přátelský]. Žádné požadavky, které zákon zakazuje (věk, pohlaví, rodinný stav…).

Poctivě oddělit povinné od výhody zdvojnásobí kvalitu uchazečů.

**2 · První seřazení životopisů**
> Nahrávám [N] anonymizovaných životopisů (bez jména, věku, fotky a osobních údajů) a hledaný profil: [vážená kritéria]. Dej mi: 1) tabulku s uchazečem (podle kódu), hodnocením podle kritérií, celkovým hodnocením a tím, co ověřit na pohovoru, 2) krátkou zprávu o top 5. Důležité: hodnoť jen prokázané zkušenosti a dovednosti. Upozorni mě, pokud by některé z mých kritérií mohlo vnášet zkreslení.

Anonymizovat není jen právní věc: zlepšuje to hodnocení. Poslední slovo o lidech má vždycky člověk.

**3 · Průvodce pohovorem podle kompetencí**
> Dej mi průvodce pohovorem na pozici [pozice], který hodnotí: [kompetence]. U každé: 2 otázky na chování v minulosti (situace, úkol, akce, výsledek), čemu naslouchat v dobré odpovědi a co je varovný signál. Přidej 3 odborné otázky k pozici a seznam otázek, na které se podle zákona v Česku ptát NESMÍM.

**4 · Nepříjemné oznámení**
> Napiš interní oznámení o [situace, například: změně struktury týmu]. Skutečný kontext: [co se děje a proč]. Čeho se lidé pravděpodobně bojí: [obavy]. Upřímný, empatický tón bez prázdných firemních frází. Struktura: co se mění, proč, co se NEmění, další kroky a kanál pro dotazy. Bez eufemismů: pokud jde o špatnou zprávu, řekne se s respektem.

Část „co se NEmění“ snižuje úzkost nejvíc.

**5 · Zaučení na 30-60-90 dní**
> Dej mi plán zaučení na 30-60-90 dní pro pozici [pozice], která podléhá [nadřízená pozice]. Cíle pozice na první rok: [cíle]. U každé fáze: co se musí naučit, s kým se seznámit, jaký malý výstup to prokáže a jak jeho vedoucí pozná, že to jde dobře.

**6 · Firemní průzkum: z otevřených odpovědí témata**
> Tady je [N] otevřených odpovědí z firemního průzkumu (anonymizovaných): [vložte]. 1) Seskup je do témat s četností, 2) ocituj 2 reprezentativní komentáře ke každému tématu (doslovně), 3) odděl naléhavé od důležitého, 4) navrhni ke každému tématu jeden konkrétní krok.

**7 · Nabídka pro firmu**
> S těmito poznámkami ze schůzky s [firma] [vložte] sestav nabídku na obsazení pozice [pozice]: pochopení profilu a kontextu, proces krok za krokem s termíny, co garantuji (náhrada do [N] měsíců), co od nich potřebuji, honorář [z karty] a platební podmínky.

## Typické zprávy

- **Uchazeči, který postupuje:** „Dobrý den, [jméno], děkujeme za váš čas. Rádi bychom pokračovali dalším kolem: [co to je]. Hodí se vám [možnosti]?“
- **Uchazeči, který nepostupuje (odpovídá se vždycky):** „Dobrý den, [jméno], děkujeme za účast. V tomto řízení pokračujeme s profily bližšími [kritérium]. Pokud souhlasíte, váš životopis si ponecháme pro budoucí pozice.“
- **Firmě, týdenní přehled:** „Stav obsazování pozice [pozice]: [N] uchazečů, [N] na pohovoru, [N] v užším výběru. Tento týden: [co přijde dál]. Co potřebuji od vás: [termíny na pohovory].“
- **Honorář:** „Jelikož je nástup na pozici [pozice] potvrzený, posílám fakturu na [částka], splatnou [datum].“

## Co se nikdy nedělá

- **Nikdy životopisy ani údaje zaměstnanců se jménem, věkem, fotkou nebo rodným číslem** v asistentovi. Nejdřív anonymizovat, vždycky. Vyžaduje to GDPR a navíc to zlepšuje hodnocení.
- **Asistent třídí a navrhuje; o lidech rozhoduje člověk.** Přijetí, hodnocení a propuštění potřebují lidský úsudek a právní oporu.
- Žádné diskriminační otázky ani požadavky v inzerátech a na pohovorech.
- Citlivá oznámení: jako koncept, zkontrolovaná odpovědnou osobou (právník, vedení), než odejdou.
- Každý uchazeč dostane odpověď, i ten, kdo nepostupuje. Souhlas se zpracováním a uchováním životopisu se vyžádá.

## Tento týden

Vyberte jeden celý proces (výběrové řízení nebo oznámení) a celou písemnou část udělejte s asistentem. Váš čas patří rozhovorům, ne dokumentům.
