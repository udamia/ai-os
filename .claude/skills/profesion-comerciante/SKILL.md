---
name: profesion-comerciante
description: Každodenní práce obchodníka, prodejny nebo distributora s asistentem. Odpovědi na dotazy na cenu a dostupnost přes WhatsApp, popisy produktů, akce, které nerozdávají marži, objednávky u dodavatelů, sledování skladu a marže v tabulce, recenze, obsah o produktech, platby a doprava. Zapíná ho empezar, když je profesí obchodník nebo prodejna.
---

# Obchod: každý dotaz zodpovězený a každý prodej s marží

V obchodě se asistent vyplatí na tři věci: rychle odpovídat na opakované dotazy (cena, dostupnost, doprava), psát to, co prodává (popisy, akce, příspěvky), a mít čísla po ruce (marže, sklad, kolik vám dluží zákazníci, kteří berou na fakturu).

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Co prodáváte, kolik produktů a jestli máte katalog (tabulka, e-shop, tištěný ceník).
- Kanály: prodejna, WhatsApp, e-shop, sociální sítě, tržiště (Heureka, Zboží.cz, Marketplace…).
- Doprava: oblasti, ceny, lhůty, osobní odběr, výdejní místa.
- Způsoby platby, splátky, slevy za hotové nebo za množství, pravidla výměny.
- Hlavní dodavatelé a jak často doplňujete zboží.
- Přibližná marže podle skupin produktů (aby akce nerozdávaly peníze).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| „Kolik to stojí? Máte to?“ | `whatsapp/mis-respuestas.md` s pevnými cenami z karty a katalogu; dostupnost potvrzujete vy, nebo ji tok čte z vaší tabulky |
| Popisy produktů | Prompt 1: přínosy, rozměry, pro koho je, ve vašem tónu |
| Akce | Prompt 2: s marží na očích, nikdy pod nákupní cenou |
| Objednávky u dodavatelů | Prompt 3: z vaší skladové tabulky uspořádaná objednávka |
| Doplňování zboží | Upozornění v ranním přehledu, když produkt klesne pod minimum (pokud vedete sklad v tabulce) |
| Recenze a příspěvky | `plantillas/resenas.md`, `contenido-organico` (jeden kus na produkt, se skutečným použitím) |
| Účty zákazníků | `cobros.csv` podle zákazníků; vlídná připomínka |
| Výměny a reklamace | Pravidla z karty, uplatněná na všechny stejně; cokoli neobvyklého jde na vás (`reclamos-y-devoluciones`) |

## Hotové prompty

**1 · Popis, který prodává**
> Napiš popis produktu [produkt] pro [e-shop / katalog na WhatsAppu / příspěvek]: pro koho je, jaký problém řeší nebo ke které chvíli patří, 3 vlastnosti převedené na přínosy, rozměry nebo technické údaje, jak o něj pečovat, co obsahuje balení. Tón z mé karty. Dvě verze: jedna na 4 řádky a jedna na 10. Bez přehánění a bez vymyšlených vlastností.

**2 · Akce, která nerozdává marži**
> Chci udělat akci na [produkt nebo skupinu] kvůli [důvod: svátek, zboží, které se neprodává, novinka]. Nákupní cena je [x], moje cena [y]. Navrhni 3 mechaniky (například: 2 za 1 u toho, čeho je moc, balíček s produktem s vysokou marží, sleva za množství), s marží, kterou každá nechá, a kolik kusů musím prodat, aby se vyplatila. Text na WhatsApp a na příspěvek. Žádné „poslední kusy“, pokud to není pravda.

**3 · Objednávka u dodavatele**
> Z této skladové tabulky [vložte: produkt, aktuální stav, minimum, prodej za měsíc] sestav objednávku u [dodavatel]: co objednat, kolik (aby to pokrylo [N] týdnů podle prodeje) a e-mail nebo zprávu dodavateli s objednávkou seřazenou podle kódu. Označ, co je pod minimem.

**4 · Tabulka marže a skladu**
> Dej mi jednoduchou tabulku na sledování skladu a marže v mém obchodě: přesné sloupce, vzorce připravené ke vložení do Excelu nebo Tabulek (marže na produkt, obrátka, upozornění na minimum), jak ji aktualizovat za 10 minut týdně, a 3 upozornění, která mám kontrolovat každý měsíc.

**5 · Odpověď na reklamaci produktu**
> Zákazník píše: „[vložte, bez jména]“. Moje pravidla výměny a reklamace jsou [z karty]. Napiš odpověď: uznej to, jasně uplatni pravidla, nabídni konkrétní řešení (výměna, vrácení peněz, oprava) a další krok. Klidný tón, 5 řádků, na WhatsApp.

**6 · Obsah o produktu**
> K [produkt] mi dej 4 nápady na příspěvky se skutečným použitím: jak se používá, pro koho je, častá chyba při výběru, před a po nebo poctivé srovnání. Každý s háčkem, 4 až 6 řádky textu a s tím, jakou fotku nebo video natočit telefonem. Bez ceny (ta jde do soukromé zprávy).

## Typické zprávy

- **Cena a dostupnost:** „Dobrý den! [Produkt] stojí [cena]. Máme [barvy/velikosti/varianty]. Doprava do [oblast] [cena a lhůta], nebo si ho vyzvedněte na [adresa]. Mám vám jeden odložit?“
- **Není skladem:** „Právě se vyprodal. Další přijdou kolem [přibližné datum]; pokud chcete, dám vám vědět, jakmile dorazí. Zatím mám [alternativa].“
- **Potvrzení objednávky:** „Hotovo: [produkt × množství] za [celkem]. Platba [způsob]. Odešleme v [den] přes [dopravce] a pošleme vám číslo zásilky.“
- **Účet zákazníka:** „Dobrý den, [jméno], připomínám nedoplatek [částka] z [datum]. Zaplatit můžete [způsoby]. Děkuji!“
- **Výměna:** „Ano, máte [lhůta] na výměnu s účtenkou a nepoužité. Přineste ho, kdy se vám to hodí, nebo domluvíme vyzvednutí.“

## Co se nikdy nedělá

- **Ceny jen z karty nebo katalogu.** Asistent nikdy cenu „neodhaduje“ a neslibuje slevu, kterou jste nedali.
- **Dostupnost:** bot ji nepotvrzuje, pokud nečte vaši tabulku v reálném čase; řekne „hned vám to ověřím“.
- Akce „poslední kusy“ nebo „jen dnes“ jen tehdy, když jsou pravdivé: upravuje to zákon o ochraně spotřebitele (dozor má Česká obchodní inspekce) a zákazníci to poznají.
- Pravidla výměny platí pro všechny stejně; o výjimkách rozhodujete vy. U nákupů na dálku má spotřebitel obvykle 14 dní na odstoupení od smlouvy.
- Údaje o kartě se přes WhatsApp nikdy nechtějí ani neukládají.
- Fakturaci a inkaso děláte vy nebo váš systém; asistent připravuje, nevybírá peníze.

## Tento týden

Sestavte rychlé odpovědi pro WhatsApp k 10 produktům, na které se lidé ptají nejvíc. Spočítejte, na kolik dotazů jste odpověděli zkratkou.
