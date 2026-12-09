---
name: lanzar-producto
description: Mateřský Skill pro uvedení nového produktu nebo služby, od briefu po první prodej, který se opakuje. Sestaví seznam 14 kusů v estado.md a popořadě volá každý dceřiný Skill, se třemi vlastními zastávkami (start, vyjít prodávat, první prodej, který se opakuje). Použij ho, když někdo řekne „uveď X na trh“, „začínáme s novým produktem“, „co ještě X chybí, než vyjde?“, „seznam pro X“, „jak jde uvedení?“.
---

# Uvést produkt nebo službu

Je to mateřský Skill: **kusy nevyrábí, dává je do pořadí.** Každý kus dělá jeho dceřiný Skill s vlastními zastávkami. Tento drží seznam, ví, co přijde dál a pro koho, a má tři vlastní zastávky: LP0 (start), GO (vyjít prodávat) a W (první prodej, který se opakuje).

## Krok 0 · Přečti, co už existuje

`trabajos/<producto>/` (může jít o už rozjeté uvedení), `contexto/`, `decisiones/registro.md`, podobné produkty, které jste už prodávali. Jeden řádek: co je hotové a u kterého kusu se začíná.

## Krok 1 · 🛑 LP0 · Start (nejvýš 3 otázky s možnostmi)

- **Co to je:** služba, fyzický produkt, digitální produkt (návod, kurz), předplatné.
- **Značka:** obvyklá, nebo nová.
- **Trh, kde začít:** jen jeden (vaše město, vaše země, jiný jazyk). Nikdy „všechny“.
- **Režim:** minimální verze na vyzkoušení (levně, rychle), nebo plná verze. Doporučeno: nejdřív levně vyzkoušet.
- **Vstupní náklady** ve dnech a penězích, řečené hned na začátku.

## Krok 2 · Seznam v `estado.md`

| # | Kus | Dceřiný Skill | Hotovo, když |
|---|---|---|---|
| LP1 | Brief, potenciál a formát | `brief-angulo-oferta` (P0 a kontrola 10 otázek) | brief schválený; verdikt ANO |
| LP2 | Průzkum a šablona | `investigacion-y-contenido` krok 1, `viralidad`, pokud bude video | 3 až 5 příkladů toho, co se prodává, s jakým formátem a úhlem |
| LP3 | Název a úhel | `brief-angulo-oferta` P1 | rozhodnutí zapsané |
| LP4 | Nabídka a cena | `brief-angulo-oferta` P2 a 💲 | nabídka s celkovou hodnotou; cena na kartě |
| LP5 | Značka a sociální sítě (pokud je nová) | `contenido-organico` (bio, aspoň 3 příspěvky) | profil, který není prázdný, když lidé přijdou |
| LP6 | Obsah nebo rozsah služby | `investigacion-y-contenido` (megaprompt) nebo písemný rozsah | co zahrnuje a co ne, písemně |
| LP7 | Vzhled a obálka nebo hlavní obrázek | `tapas-y-mockups` | styl schválený a hlavní kus |
| LP8 | Produkt | `ebook-de-cero`, pokud je digitální; u služby postup a materiály | připravené k dodání nebo poskytnutí |
| LP9 | Bonusy, mockupy, „všechno, co dostanete“ | `tapas-y-mockups` | obrázky balíčku |
| LP10 | Sociální důkaz a prodejní formát | ve výchozím stavu jednoduchá stránka; `quiz-funnel` nebo `video-de-venta-y-testimonios`, pokud si to obor žádá | skutečné reference nebo poctivá sekce bez nich |
| LP11 | Prodejní stránka | `landing-de-venta` + `evaluar-landing` (PROŠLO) | zveřejněná a zkontrolovaná v telefonu |
| LP12 | Platba a doručení | vaše platební brána nebo e-shop, pokladna vyzkoušená skutečným nákupem | od začátku do konce: zaplatit, dostat, e-mail, který přijde |
| LP13 | Kanál návštěvnosti | WhatsApp (`whatsapp`), sociální sítě (`contenido-organico`), reklamy (`guiones-y-copys` na kusy; na platformu je nahrává majitel) | v den GO běží aspoň jeden kanál |
| LP14 | Čtení výsledků a první prodej, který se opakuje | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | výstup W nebo „neověřeno“ |

**Pořadí a souběh:** LP1 až LP4 za sebou (bez úhlu a nabídky není co vyrábět). LP13 začíná, když je úhel a hlavní obrázek: kusy pro návštěvnost se vyrábějí, zatímco vzniká produkt a stránka. LP5 před LP11. LP11 a LP12 spolu, obě před GO.

Každý kus: 🟢 hotovo a ověřeno · 🟡 čeká na majitele · 🔴 zaseknuté · ⚪ nezačato · ⏸️ záměrně pozastaveno.

## Krok 3 · 🛑 GO · Vyjít prodávat (s pokynem)

Tohle všechno v 🟢, než se utratí jediná koruna za přivádění lidí:

- [ ] LP11: stránka ohodnocená (PROŠLO) a zveřejněná.
- [ ] LP12: skutečný zkušební nákup nebo objednávka od začátku do konce; potvrzovací e-mail nebo zpráva přijde správně.
- [ ] LP13: kanál připravený (odpovědi pro WhatsApp, 3 příspěvky, nebo napsané a zkontrolované reklamy).
- [ ] Co slibuje stránka, reklama a pokladna, je v produktu.
- [ ] `clientes-privado/` s připravenými soubory pro sledování zákazníků a platby.

S GO se kanál zapne. Jeden řádek v `decisiones/registro.md`.

## Krok 4 · Čtení výsledků

Každý den 10 minut (Skill `manana` + `profit-y-caja`): kolik lidí přišlo, kolik se zeptalo, kolik koupilo, kolik stálo je přivést. Podle kanálu a pokud jsou reklamy, podle reklamy (útrata, prodeje, náklad na prodej). **Čísla ze zdroje, nikdy z paměti.**

- Když lidé přicházejí a neptají se: stránka.
- Když se ptají a nekupují: nabídka nebo cena.
- Když kupují a stěžují si: produkt nebo očekávání, které stránka vytvořila.
- Když nepřichází nikdo: kanál.

Mění se vždycky jen jedna věc.

## Krok 5 · 🛑 W · První prodej, který se opakuje

Kritérium: **4 a víc prodejů ze stejného kanálu nebo reklamy, s nákladem na prodej nižším, než je marže z jednoho prodeje** (`brief-angulo-oferta`, skutečná ekonomika). To znamená, že něco funguje.

S W:
1. Šablona se uloží: která reklama nebo zpráva, který úhel, které publikum, která stránka. Je to váš vítěz a to, co se dál obměňuje.
2. Škálovat postupně: víc rozpočtu tomu, co funguje (20 % každé 2 nebo 3 dny, dokud to vydělává), nikdy neměnit tři věci najednou.
3. Teprve potom druhý trh nebo druhý kanál.

## Krok 6 · Když se to ještě neověřilo

Uzavři tabulkou podle kanálů a tím, co jste se naučili. **Další krok, jeden ze tří, rozhoduje majitel:** jiný úhel (`brief-angulo-oferta` krok 3, otevřené úhly) · jiný prodejní formát · pauza. Co je pozastavené, zůstává pozastavené. Kdy říct „neověřeno“: když celková útrata bez prodejů přesáhne dvojnásobek marže jednoho prodeje, nebo po 7 dnech bez signálu.

## Karta („jak jde X?“)

```
📦 [produkt] · uvedení ([datum])
🟢 LP1 až LP4 · brief, šablona, úhel a nabídka
🟡 LP7 obálka · čeká na vaše OK k variantě B
⚪ LP8 produkt · začne s obálkou
🟡 LP13 kanál · odpovědi pro WhatsApp hotové, 2 ze 3 příspěvků
Další krok: vaše OK k obálce
```
