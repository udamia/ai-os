---
name: profesion-psicologo
description: Každodenní práce psychologa nebo terapeuta s asistentem, jen na administrativu a komunikaci. Termíny a připomínky, pravidla rušení, psychoedukační materiály, uspořádání poznámek ze sezení bez identifikátorů, zprávy pro třetí strany jako koncept, literatura, honoráře a pojišťovny. Zapíná ho empezar, když je profesí psycholog. Nikdy diagnóza, nikdy identifikovatelný obsah sezení.
---

# Psychologie a terapie: praxe v pořádku, mlčenlivost nedotčená

Asistent vám sundá z ramen administrativu (termíny, připomínky, platby, materiály) a pomůže vám lépe psát (psychoedukace, koncepty zpráv). **Klinická práce je vaše a povinnost mlčenlivosti platí i vůči nástroji.**

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Forma (osobně, online, kombinovaně), délka sezení a obvyklá frekvence.
- Honorář za sezení, pravidla rušení (s jakým předstihem, co se účtuje) a jestli spolupracujete se zdravotními pojišťovnami, nebo jen s klienty, kteří si platí sami.
- Jaký materiál často vysvětlujete (co je úzkost, spánková hygiena, co čekat od terapie).
- Jak dnes vedete kalendář a platby.
- Na co se vás ptají ve zprávách a co se tam nehodí (krizová podpora mimo sezení, diagnózy, urgentní potvrzení) a jaký na to máte postup.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Termíny | Připomínka den předem, potvrzení, přeobjednání, v `whatsapp/mis-respuestas.md` |
| Rušení | Zpráva s pravidly z karty, vlídná a pevná |
| Psychoedukační materiály | Prompt 1: jednoduchým jazykem, s „co dělat“ a „kdy hned vyhledat pomoc“ |
| Poznámky ze sezení | Prompt 2: uspořádá **vaše** poznámky, bez jmen, nic nepřidá; ukládáte je tam, kam patří, nikdy do této složky |
| Zprávy pro třetí strany (škola, pojišťovna, soud) | Prompt 3: struktura a formulace jako koncept; klinický obsah píšete vy |
| Honoráře a pojišťovny | `cobros.csv`, měsíční připomínka, údaje, které pojišťovna chce |
| První konzultace | Zpráva s rámcem: co čekat, délka, honorář, rušení |
| Profesní rozvoj | Prompt 4: shrnutí literatury s omezeními |

## Hotové prompty

**1 · Psychoedukační materiály**
> Vysvětli [téma, například: co je panická ataka a co dělat v tu chvíli / jak podpořit dospívajícího, který nechce mluvit] jednoduchým a vřelým jazykem pro [dospělého klienta / rodinu / dospívajícího]. Formát: co se děje (bez žargonu), co pomáhá, co nepomáhá, kdy hned vyhledat pomoc a kde. Bez diagnóz a bez slibů. Verze na jednu stránku a verze na 5 řádků do zprávy.

**2 · Uspořádání poznámek ze sezení (bez identifikátorů)**
> Uspořádej tyto moje poznámky (bez jména a bez jakéhokoli údaje, který by člověka identifikoval) do formátu, který používám: [důvod sezení, na čem se pracovalo, pozorování, plán]. Nepřidávej nic, co v mých poznámkách není, nevykládej a nediagnostikuj: jen uspořádej a napiš jasně. Poznámky: [vložte anonymizované]

Co vyjde, jde do vašeho systému klinické dokumentace, nikdy do této složky ani do `trabajos/`.

**3 · Zpráva pro třetí stranu (struktura konceptu)**
> Potřebuji napsat zprávu pro [školu / pojišťovnu / soud] o terapeutickém procesu. Dej mi strukturu a formální formulace s [hranatými závorkami] tam, kam patří klinický obsah, který napíšu sám. Zahrň, co tento adresát obvykle chce, co je lepší vynechat kvůli povinnosti mlčenlivosti a jaký souhlas potřebuji, než ji pošlu.

**4 · Shrnutí literatury**
> Nahrávám článek. Shrň ho: otázka, metoda a vzorek, výsledky s čísly, omezení (autorů i ta, která vidíš ty) a jaký praktický dopad má pro klinickou práci a jaký ne. Pokud abstrakt přehání, řekni mi to.

**5 · Rámec první konzultace**
> Napiš zprávu, kterou posílám před první konzultací: co se bude na prvním sezení dít, délka, honorář a způsob platby [z karty], pravidla rušení, mlčenlivost a její meze a jak mě kontaktovat mezi sezeními. Vřelý a jasný tón, bez žargonu. Nejvýš 10 řádků.

## Typické zprávy

- **Připomínka:** „Dobrý den, [jméno], připomínám naše zítřejší sezení, [den] v [čas]. Pokud ho potřebujete přesunout, dejte mi vědět [24 h] předem, jak jsme se dohodli. Těším se!“
- **Pozdní zrušení:** „Rozumím, stává se to. Jak jsme se domluvili na začátku, zrušení méně než [24 h] předem se účtuje [podle karty]. Pokud chcete, najdeme jiný termín ještě tento týden.“
- **Krizová zpráva mimo sezení:** [postup, který si určíte: krátká podpora, připomenutí krizových kontaktů (v Česku Linka první psychické pomoci 116 123, v ohrožení života 155 nebo 112), nabídka nejbližšího volného termínu. Asistent ji napíše podle vašich pokynů; nikdy ji neimprovizuje.]
- **Chce diagnózu nebo potvrzení ve zprávě:** „To je něco, na čem pracujeme na sezení, kde to mohu odpovědně posoudit. Volné termíny mám [možnosti].“

## Co se nikdy nedělá

- **Nikdy identifikovatelný obsah sezení** v asistentovi, v této složce ani ve zprávách. Poznámky se nejdřív anonymizují; co vyjde, jde do vašeho systému klinické dokumentace.
- **Nikdy diagnóza, posouzení ani klinické vedení** od asistenta nebo přes WhatsApp.
- **Nikdy krizová podpora od bota na WhatsAppu:** jakýkoli signál rizika jde na člověka a do krizového postupu. V `whatsapp/flujos/` jsou slova rizika na červeném seznamu, který zprávu okamžitě předá.
- Zprávy pro třetí strany potřebují souhlas a respektují mlčenlivost: asistent postaví strukturu; obsah je váš.
- Propagace: jen to, co dovoluje vaše profesní organizace a etický kodex. Žádné reference klientů, žádné sliby („vyléčíte se“), žádné techniky prezentované jako zázrak.

## 3 nejčastější chyby

1. Vložit poznámky se jménem klienta, „protože je to rychlejší“.
2. Nechat bota na WhatsAppu odpovídat někomu v krizi.
3. Poslat zprávu třetí straně bez písemného souhlasu.

## Tento týden

Nastavte připomínky, potvrzení a pravidla rušení v `whatsapp/mis-respuestas.md`. Změřte, kolik sezení tento týden propadne ve srovnání s minulým.
