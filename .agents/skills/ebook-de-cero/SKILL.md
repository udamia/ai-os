---
name: ebook-de-cero
description: Vytvoří návod, e-knihu nebo materiál ke stažení od začátku do konce, se zastávkami ke schválení (brief, průzkum, nabídka, obsah, celý text napsaný asistentem, vzhled a obálka, PDF, bonusy, prodejní stránka a doručení). Použij ho, když někdo řekne „udělej návod o X“, „chci prodávat e-knihu“, „udělej PDF k X“, „pokračujme s [návod]“. Funguje na prodej (digitální produkt) i na rozdávání (lákadlo na vaší stránce).
---

# E-kniha od nuly, se zastávkami

Celý text píše asistent; obálku a ilustrace kreslí nástroj na obrázky; PDF sestaví skript. Na každé zastávce schvalujete. **Nejdřív jedno po druhém:** vzorek, OK, a teprve potom zbytek.

## O čem se nevyjednává

- **Žádná zastávka se nepřeskakuje**, ani s „pokračuj bez zastavování“. Pokud nějakou chcete přeskočit, řeknete to s jejím kódem („přeskoč P4“).
- **Jen jedna otevřená zastávka na knihu.** Každá zpráva opakuje knihu, kód a co se schvaluje.
- **Celý postup se drží v `trabajos/<libro>/estado.md`**: tabulka fází se semafory, platná rozhodnutí (nejvýš 15 řádků) a záznam. Právě díky tomu se dá navázat.
- **Nic vymyšleného:** fakta se zdroji, žádná čísla kupujících, žádné falešné reference. Co obálka slibuje (počet stran, promptů, receptů), se v konečném PDF spočítá.
- **Jeden rod a jeden styl oslovení** na knihu.
- Co se zamítne, se nemaže: jde do `trabajos/<libro>/descartados/`.

## Cesta

| Krok | 🛑 | Co se posílá | S čím |
|---|---|---|---|
| Brief | P0 | 8 až 10 řádků: téma, pro koho, slib, rozsah, jazyk, značka, na prodej, nebo zdarma; nejvýš 3 otázky | `brief-angulo-oferta` krok 1 |
| Průzkum | P1 | Co k tématu existuje (3 konkurenti, 3 skutečné knihy, co čtenáři chválí a kritizují), 2 nebo 3 názvy, doporučený úhel | `investigacion-y-contenido` krok 1 a `brief-angulo-oferta` |
| Nabídka a obsah | P2 | Obsah v 10 až 15 řádcích, každý bonus na jeden řádek, režim (krátká zkušební verze, nebo celá kniha), cena, pokud se prodává | `brief-angulo-oferta` kroky 4 a 5 |
| Obsahový rámec | P2B | „Megaprompt“: co kniha prodává a co ne, co je zakázané, co je povinné, struktura, jak se píše | `investigacion-y-contenido` krok 3 |
| Text | PILOT | Jedna celá ukázková kapitola v jednoduchém PDF. S OK zbytek bez zastavování | Píše asistent; u dlouhé knihy subagenti po kapitolách |
| Kontrola | bez zastávky | „Zkontroloval jsem 12 kapitol: 0 zakázaných slov, 0 změn stylu oslovení, 3 fakta ověřená se zdroji“ | Grep přes soubory `.md` + `traductor-nativo`, pokud jde o jiný jazyk |
| Paleta a obálka | P3 | Jeden obrázek se 3 možnostmi A, B, C a jedním řádkem ke každé; potom vybraná obálka s malou miniaturou (jak vypadá v telefonu) | Nástroj na obrázky; `tapas-y-mockups` |
| PDF | PDF | PDF (pokud má pod 50 MB) a list se všemi stránkami jako miniaturami | `herramientas/armar_pdf.md` (Markdown → HTML → PDF přes prohlížeč) |
| Bonusy | BONUS | Bonus 1 jako vzorek; s OK zbytek | Stejný postup, kratší |
| Prodejní stránka | L | Pokud se prodává: `landing-de-venta` | |
| Doručení | FINAL | Kde je finální soubor, jak ho zákazník dostane, odkaz vyzkoušený bez přihlášení | `herramientas/entrega.md` |

## Jak se píše text

- **Jeden `.md` na kapitolu** v `trabajos/<libro>/texto/`, s megapromptem vedle. Každá stránka nebo část funguje sama o sobě; jedna myšlenka na část.
- **Styl oslovení:** ten z karty, nebo ten pro daný trh (v češtině pro čtenáře 40 až 60 let vykání; v promptech, které čtenář píše AI, tykání). Nikdy smíchané.
- **Co je ověřené, se zdrojem a datem.** Cizí nástroje, aplikace, tarify a ceny se mění: ověřte je na oficiálním webu v den psaní a zapište datum. Co za pár měsíců zastará, se neučí.
- **Žádné ceny ani částky s měnou** uvnitř knihy (zastarávají), pokud kniha není právě o tom.
- **Zakázané:** cokoli, co zakazuje megaprompt (u zdraví, peněz nebo těla: léčba, čísla o hubnutí, zaručené lhůty). **Povinné:** upozornění všude, kde ho megaprompt žádá.
- **Každá kapitola se před PDF zkontroluje proti megapromptu:** Grep na zakázaná slova, na druhý styl oslovení, na slíbená čísla.

## PDF (bez grafika)

1. Markdown → HTML s CSS pro knihu (čitelné písmo, 11 až 12 bodů, široké okraje, nadpisy v barvách palety, rámečky na prompty nebo tipy).
2. HTML → PDF přes prohlížeč bez okna (`chrome --headless --print-to-pdf`), s obálkou jako první stránkou přes celou plochu.
3. Obsah s čísly stránek a záložkami. Čísla stránek se přidávají při sestavení, nikdy se „nevpalují“ do obrázku.
4. Kontrola: že se PDF otevře, že jsou tam všechny kapitoly, že celkový počet stran a promptů odpovídá tomu, co říká obálka.

`herramientas/armar_pdf.md` má postup krok za krokem a základní CSS, aby asistent mohl napsat skript do vaší složky (asi 60 řádků Pythonu s tím, co už váš počítač má, plus prohlížeč).

## Pokud je to dárek zdarma (lákadlo)

Stejná cesta, kratší: 10 až 20 stran, jedno téma, jeden výsledek („seznam 7 věcí, které zkontrolovat, než…“). P0, P2, PILOT, P3, PDF, FINAL. Doručení: odkaz na PDF za formulářem, který chce e-mail (to udělá váš nástroj na e-maily), nebo přímo přes WhatsApp. Pozor na GDPR: kdo nechá e-mail kvůli dárku, musí vědět, k čemu se použije.

## Lhůty, které je dobré říct hned

- Návod o zhruba 60 stranách textu, s obálkou a PDF: jeden den práce asistenta, pokud odpovědi přicházejí rychle.
- S ilustrací na každé stránce: 2 nebo 3 dny a stovky obrázků (každý zkontrolovaný v plné velikosti).
- Úzkým hrdlem je čekání na zastávkách, ne výroba: krátké karty, jedno rozhodnutí na zprávu.

## Návrat k práci

„pokračujme s [kniha]“ → přečti `estado.md`, aktualizuj tabulku a pošli kartu: co je hotové, která zastávka je otevřená, co je potřeba.
