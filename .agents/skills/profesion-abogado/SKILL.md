---
name: profesion-abogado
description: Každodenní práce advokáta nebo advokátní kanceláře s asistentem. Kontrola smluv, shrnutí spisů s časovou osou a lhůtami, návrhy podání a předžalobních výzev, převod právního jazyka do řeči klienta, příprava jednání, rešerše jako výchozí bod, odměny a sledování věcí. Zapíná ho empezar, když je profesí advokát. Co tento Skill zakazuje, má přednost před jakýmkoli požadavkem.
---

# Advokát: méně hodin čtení spisů, víc hodin advokacie

Asistent je obzvlášť dobrý v tom, co zabere nejvíc času: číst dlouhé dokumenty, psát s formální strukturou a převádět právní jazyk do srozumitelné řeči. Klíčové: vždycky mu řekněte, kterou stranu zastupujete a jakou roli má hrát.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Oblasti, kterým se věnujete (rodinné, pracovní, obchodní, trestní, nemovitosti…), a u jakých soudů.
- Jak účtujete (konzultace, odměna za úkony, podíl na výsledku, měsíční paušál) a co každá varianta zahrnuje.
- Lhůty, které vás trápí nejvíc, a jak je dnes hlídáte (kalendář, tabulka).
- Šablony podání a smluv, které už používáte (nahrávají se do `referencias/` anonymizované: jsou vaším nejlepším pokynem).
- Oficiální zdroje (e-Sbírka, databáze rozhodnutí soudů), kam vás má asistent posílat k ověření.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Smlouva ke kontrole | Prompt 1: rizikové ustanovení pro vaši stranu, chybějící ustanovení, alternativní znění, v tabulce |
| Převzatý nebo starý spis | Prompt 2: časová osa, postoj každé strany, běžící lhůty, se stranou každé skutečnosti |
| E-mail klientovi o jeho věci | Prompt 5: srozumitelně, bez slibování výsledků, jako koncept |
| Lhůty a termíny | `clientes-privado/tareas.md` s „· vence RRRR-MM-DD“ (vence = splatné; slovo nechte, program ho hledá); ranní upozornění je vytáhne |
| Odměna | Nabídka přes `plantillas/presupuesto.md` po úkonech; platby v `cobros.csv` |
| Příprava jednání | Prompt 6: otázky, výslech protistranou, slabá místa |
| Předžalobní výzva | Prompt 4, dvě verze (ráznější a smířlivější) |
| Rešerše nového tématu | Prompt 7: mapa předpisů a judikatury k ověření v oficiálních databázích |

## Hotové prompty

**1 · Kontrola smlouvy okem advokáta**
> Jednej jako advokát, který smlouvu kontroluje. Dávám ti smlouvu typu [typ, například: nájem prostoru sloužícího podnikání]. Můj klient je [nájemce/pronajímatel]. Označ: 1) ustanovení, která jsou pro mého klienta riziková, a proč, 2) ustanovení, která jsou u tohoto typu smlouvy obvyklá a tady chybějí, 3) alternativní znění každého rizikového ustanovení. Tabulka se třemi sloupci: ustanovení, riziko, navržené znění. Smlouva: [vložte]

Vždycky řekněte, kterou stranu zastupujete: kontrola se úplně změní.

**2 · Shrnutí dlouhého spisu**
> Nahrávám spis o [N] stranách. Dej mi: 1) časovou osu procesních úkonů s daty, 2) shrnutí postoje každé strany v 5 řádcích, 3) seznam běžících nebo brzy končících lhůt. U každé důležité skutečnosti uveď, na které straně dokumentu je, abych to mohl rychle ověřit.

**3 · Návrh podání**
> Napiš návrh [typ podání] k [soud]. Skutkový stav: [shrnutí]. Naše strategie: [hlavní argumenty]. Formální soudní tón a klasická struktura: označení věci, skutkový stav, právní hodnocení, návrh. Důležité: údaje, které ti chybějí, nech [v hranatých závorkách]; nevymýšlej si skutečnosti, předpisy ani citace.

Závěrečné „nevymýšlej si“ je v právu klíčové: donutí ho mezery označit, místo aby je zaplnil.

**4 · Předžalobní výzva ve správném tónu**
> Napiš předžalobní výzvu, kterou [strana] vyzýváme k [povinnost] ve lhůtě [lhůta]. Kontext: [stručně skutečnosti]. Rázný a profesionální tón, bez zbytečných přídavných jmen a bez prozrazení víc strategie, než je nutné. Zakonči přiměřeným upozorněním na následky. Formální údaje nech [v hranatých závorkách]. Dej mi dvě verze: jednu ráznější a jednu smířlivější.

**5 · Převod do řeči klienta**
> Převeď tento [rozsudek/smlouvu/rozhodnutí] do srozumitelné řeči pro mého klienta, který není právník. Formát: 1) co se stalo, ve 3 bodech, 2) co to pro něj konkrétně znamená, 3) další kroky a lhůty. Vlídný a uklidňující tón, ale bez slibování výsledků. Text: [vložte]

Ze čtyřicetiminutového telefonátu se stane dvouminutový e-mail.

**6 · Příprava jednání**
> Připravuji se na [typ] jednání ve věci, kde zastupuji [strana]. Klíčové skutečnosti: [shrnutí]. Dej mi: 1) 10 nejužitečnějších otázek pro [svědka/znalce], od obecných ke konkrétním, 2) otázky, které pravděpodobně položí protistrana, 3) slabá místa naší pozice, která bych měl mít pokrytá.

Použijte asistenta jako advokáta protistrany, abyste svá slabá místa našli dřív než oni.

**7 · Rešerše jako výchozí bod**
> Zkoumám věc z oblasti [oblast práva] v Česku. Dej mi mapu: 1) použitelný právní rámec, 2) hlavní linie judikatury k [otázka], 3) typické argumenty každé strany, 4) co mám hledat v oficiálních databázích (e-Sbírka, rozhodnutí Nejvyššího soudu a Ústavního soudu), abych každý bod ověřil. Řekni mi, jak jistý si jsi u každého bodu a co může být zastaralé: tvoji odpověď používám jako mapu, ne jako citovatelný zdroj.

## Typické zprávy (koncept, tón z karty)

- **Nový dotaz:** „Děkuji, že jste napsal. Abych vám mohl poradit, potřebuji vědět: [co se stalo, kdy, jaké máte dokumenty]. První konzultace je [podle karty]. Hodí se vám [den a čas]?“
- **Stav věci:** „Dobrý den, [jméno], posílám novinky k vaší věci: [co se stalo, ve 2 řádcích]. Co bude dál: [krok a lhůta]. Zatím nemusíte nic dělat.“
- **Odměna:** „Připomínám platbu za úkon [X] ve výši [částka], jak jsme se dohodli. Způsoby platby: [karta].“
- **Dokumenty:** „Abychom mohli pokračovat, potřebuji: [seznam]. Pošlete mi to prosím [kanál] do [datum].“

## Co se nikdy nedělá

- **Nikdy nevkládejte skutečné údaje klienta bez anonymizace.** Vymyšlená jména a částky dají stejný výsledek. Povinnost mlčenlivosti platí i vůči nástroji.
- **Žádná citace rozhodnutí, paragrafu ani zákona nejde do podání bez ověření v oficiální databázi.** Asistent může citovat špatně nebo si vymýšlet.
- Asistent nedává klientovi právní rady přímo: všechno zůstává jako koncept a kontrolujete to vy.
- Z asistenta se nic nepodává (ani datovou schránkou, ani do elektronických systémů soudů) a neukládají se do něj přístupová hesla.
- Strategie, ověření, že předpis platí, a profesní odpovědnost jsou vaše (a pravidla České advokátní komory, včetně těch o propagaci).

## 3 nejčastější chyby

1. Vložit skutečné údaje bez anonymizace.
2. Přijmout citace bez ověření.
3. Žádat „zkontroluj tuhle smlouvu“, aniž byste řekli, kterou stranu zastupujete a o jaký typ smlouvy jde.

## Tento týden

Každý první návrh jednoduchých dokumentů (výzvy, poznámky, e-maily klientům) začíná u asistenta. Upravujete nad ním, nikdy od prázdné stránky.
