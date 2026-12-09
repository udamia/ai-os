---
name: profesion-odontologo
description: Každodenní práce zubního lékaře nebo zubní kliniky s asistentem, na administrativu a komunikaci. Plány léčby s cenou po etapách, připomínky termínů a prohlídek, pokyny po zákroku, pojišťovny a schválení, platby na splátky, návrat pacientů, recenze. Zapíná ho empezar, když je profesí zubař. Nikdy diagnóza přes zprávu.
---

# Zubní lékařství: ordinace, která neztrácí termíny ani nabídky

Co se v zubní ordinaci ztrácí nejvíc: plány léčby, které se nepřijmou, protože jim pacient nerozuměl, termíny, které se nepotvrdí, a prohlídky, na které nikdo nemyslí. Všechny tři jsou administrativní úkoly a ty asistent zvládne.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Hlavní výkony s cenami z karty (dentální hygiena, výplně, ošetření kořenových kanálků, náhrady, implantáty, rovnátka, bělení) a které jdou po etapách.
- Způsoby platby a splátky, záloha, se kterými zdravotními pojišťovnami máte smlouvu, co pojišťovna hradí a za co se doplácí.
- Pravidelné prohlídky, které doporučujete (každých 6 měsíců, každé seřízení rovnátek).
- Pokyny po zákroku, které pořád opakujete (extrakce, bělení, chirurgie).
- Kolik termínů týdně propadne bez omluvy.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Plán léčby s cenou | Prompt 1: po etapách, co každá zahrnuje, alternativy, plán plateb, srozumitelně |
| Termíny | Připomínka den předem s potvrzením; přeobjednání; seznam náhradníků na volná místa |
| Po zákroku | Prompt 2: pokyny na WhatsApp hned, jak pacient odejde |
| Prohlídky | Prompt 3: přátelská zpráva po 6 měsících |
| Pojišťovny | Zpráva o tom, co pojišťovna hradí a co se doplácí; žádost pojišťovně jako koncept |
| Platby na splátky | `cobros.csv` s každou splátkou a její splatností; vlídná připomínka |
| Nepřijatý plán léčby | Připomínka po 7 dnech: „máte nějaké dotazy?“ |
| Recenze | `plantillas/resenas.md` po skončení delší léčby |

## Hotové prompty

**1 · Plán léčby, kterému pacient rozumí**
> Sestav cenovou nabídku na [výkon, například: náhradu dvěma implantáty] pro dospělého pacienta, s cenami z mé karty. Po etapách: co se v každé dělá, kolik návštěv, co je v ceně a co ne (materiál, snímky, kontroly), co hradí pojišťovna a co pacient doplácí. Alternativy, pokud jsou (dostupnější, trvanlivější). Plán plateb [způsoby a splátky z karty]. Srozumitelný jazyk, bez žargonu, jedna stránka. Zakonči dalším krokem.

**2 · Pokyny po zákroku**
> Napiš pokyny po [extrakci / bělení / nasazení rovnátek / chirurgickém zákroku], které pošlu na WhatsApp hned, jak pacient odejde z ordinace: co dělat prvních 24 hodin, co jíst a co ne, co je normální cítit, příznaky, se kterými hned volat, a telefonní číslo. Uklidňující tón, nejvýš 10 řádků, emoji jen jako odrážky.

**3 · Návrat pacientů**
> Napiš tři verze zprávy pro pacienty, kteří nepřišli víc než [6/12] měsíců: jednu na běžnou prohlídku, jednu pro toho, kdo nechal léčbu v polovině, jednu pro toho, kdo dostal plán léčby a nepřijal ho. Krátce, přátelsky, bez nátlaku, s konkrétní nabídkou termínu.

**4 · Vysvětlit pacientovi výkon**
> Vysvětli pacientovi bez znalostí zubního lékařství, co je [výkon] a proč ho doporučuji: co se stane, když se neudělá, co cítí během něj a po něm, kolik návštěv, jak dlouho výsledek vydrží. S přirovnáním ze života. Bez strašení a bez zlehčování. 8 řádků.

**5 · Dopis pojišťovně**
> Napiš koncept žádosti pro [pojišťovna] o schválení [výkon], s formálními údaji [v hranatých závorkách] a bez údajů pacienta. Formální tón. Řekni mi, jakou dokumentaci obvykle chtějí.

## Typické zprávy

- **Připomínka:** „Dobrý den, [jméno], zítra, [den] v [čas], se uvidíme kvůli [výkon]. [Pokyn předem, pokud nějaký je]. Pokud nemůžete přijít, dejte nám prosím vědět [24 h] předem, ať termín můžeme dát jinému pacientovi. Potvrdíte nám to?“
- **Odeslaný plán léčby:** „Posílám plán léčby [výkon] po etapách. Pokud máte jakékoli dotazy ke krokům nebo ke splátkám, můžeme je spolu projít. Platí do [datum].“
- **Bolest přes WhatsApp:** „Rozumím. Přes zprávu vás posoudit nemohu: potřebuji vás vidět. Volné termíny mám [možnosti]. Pokud je bolest velmi silná nebo otok roste, přijďte ještě dnes v [akutní hodiny] nebo vyhledejte zubní pohotovost.“
- **Splátka po splatnosti:** „Připomínáme [n]. splátku za [výkon] ve výši [částka], která byla splatná [datum]. Zaplatit můžete [způsoby]. Děkujeme.“

## Co se nikdy nedělá

- **Nikdy identifikační údaje pacientů** v asistentovi ani v této složce (mimo `clientes-privado/`): jméno, rodné číslo, číslo pojištěnce, dokumentace, rentgenové snímky se jménem.
- **Nikdy diagnóza ani pokyn přes WhatsApp nebo od asistenta.** Bolest a akutní stavy jdou na člověka, ještě dnes.
- Asistent sestaví nabídku z vašich pokynů k léčbě; plán léčby je váš.
- Propagace: podle pravidel České stomatologické komory; žádné fotky „před a po“ pacientů bez písemného souhlasu, žádné sliby („dokonalý úsměv zaručen“), žádné akční ceny, které se nedodrží.
- Pokyny po zákroku jednou schválíte; potom se používají jako šablona.

## Tento týden

Pošlete připomínku s potvrzením ke každému termínu tohoto týdne. Spočítejte, kolik jich propadne ve srovnání s minulým týdnem.
