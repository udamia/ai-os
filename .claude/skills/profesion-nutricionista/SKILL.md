---
name: profesion-nutricionista
description: Každodenní práce nutričního terapeuta nebo poradce pro výživu s asistentem, na administrativu a komunikaci. Jídelníčky a nákupní seznamy podle VAŠICH pokynů, vzdělávací materiály, upravené recepty, kontakt mezi konzultacemi, objednávání, honoráře, obsah na sítě s upozorněním. Zapíná ho empezar, když je profesí nutriční terapeut. Asistent nikdy sám nepředepisuje jídelníčky ani množství.
---

# Výživa: víc času s klientem, méně tabulek

Nejvíc času vám zabere sepsat, co jste na konzultaci rozhodli: jídelníček, nákupní seznam, recepty, materiály. Asistent to udělá podle vašich pokynů. **Pokyny jsou vaše; on je uspořádá a vysvětlí.**

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Forma (osobně, online), délka konzultace a četnost kontrol.
- Honorář za první konzultaci a kontroly, měsíční programy, pokud je máte, způsoby platby.
- Vaše formáty: jak dnes jídelníček předáváte (PDF, fotka, aplikace), jakou má strukturu.
- Co vysvětlujete pořád (porce, pitný režim, čtení etiket, jídlo mimo domov).
- Na které požadavky se nemá odpovídat ve zprávě (změny jídelníčku bez konzultace, doplňky stravy, módní diety).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Sepsaný jídelníček | Prompt 1: vaše pokyny z konzultace → uspořádaný jídelníček, nákupní seznam a 3 vzorové dny, ve vašem formátu |
| Upravené recepty | Prompt 2: recept, který klient chce, upravený podle toho, co jste předepsali |
| Vzdělávací materiály | Prompt 3: jeden list na téma, jednoduchým jazykem |
| Kontakt mezi konzultacemi | Zpráva po 7 dnech: jak to jde, co bylo těžké, bez změny jídelníčku |
| Termíny a honoráře | Připomínky a platby, `whatsapp/mis-respuestas.md` a `cobros.csv` |
| Sociální sítě | `contenido-organico` s upozorněním u každého kusu o zdraví |
| Žádosti o změnu jídelníčku přes WhatsApp | Šablona, která přesměruje na konzultaci |

## Hotové prompty

**1 · Sepsaný jídelníček**
> Tohle jsou moje pokyny z konzultace (bez údajů klienta): [cíl, energie nebo porce podle skupin potravin, omezení, preference, denní režim, rozpočet]. Dej mi: 1) týdenní jídelníček v mém formátu [vložte šablonu], 2) nákupní seznam seskupený podle oddělení v obchodě, 3) tři vzorové dny jídel s jednoduchou přípravou. Neměň množství ani skupiny potravin: drž se přesně toho, co jsem předepsal. Srozumitelný jazyk, bez žargonu.

**2 · Upravený recept**
> Klient chce jíst [jídlo]. Uprav ho podle těchto mých pokynů: [omezení, porce, způsob přípravy]. Suroviny s množstvím, krátké kroky, čas a kam do jídelníčku zapadá. Nepřidávej doplňky stravy a neměň jídelníček.

**3 · Vzdělávací materiály**
> Vysvětli [téma, například: jak číst etiketu potravin / co jíst, když jdete ven / pitný režim] pro dospělého klienta bez vzdělání ve výživě. Jeden list: hlavní myšlenka, 5 praktických rad, častá chyba a „zeptejte se svého nutričního terapeuta, pokud…“. Povzbudivý tón, bez viny, bez absolutních zákazů.

**4 · Kontakt mezi konzultacemi**
> Napiš zprávu po 7 dnech pro klienta, který začal [typ jídelníčku]: zeptej se, jak to jde, co bylo těžké, co šlo snadno, a připomeň další kontrolu. Přes zprávu se v jídelníčku nic nemění. 5 řádků, vřele.

**5 · Vysvětlit proč**
> Vysvětli klientovi, proč jsem předepsal [změnu, například: víc bílkovin u snídaně / vynechat slazené nápoje], s přirovnáním ze života, v 6 řádcích, bez strašení a bez slibování výsledků.

## Typické zprávy

- **Připomínka:** „Dobrý den, [jméno], zítra, [den] v [čas], máme kontrolu. Pokud můžete, vezměte s sebou [záznam jídel / hmotnost / otázky napsané na papíře]. Potvrdíte nám to?“
- **Chce změnit jídelníček přes zprávu:** „Dobrá otázka. Jídelníček měníme na konzultaci, abych ho mohl pořádně upravit podle vašich údajů. Volné termíny mám [možnosti]. Do té doby pokračujte podle toho, na čem jsme se domluvili.“
- **Ptá se na doplněk stravy nebo módní dietu:** „Probereme to na příští konzultaci, protože to je potřeba posoudit pro váš případ. Do té doby nic nového nepřidávejte.“
- **Kontakt:** „Jak jde první týden? Napište mi, co bylo těžké a co šlo samo.“

## Co se nikdy nedělá

- **Nikdy identifikační údaje klientů** v asistentovi ani v této složce mimo `clientes-privado/`.
- **Asistent nikdy sám nepředepisuje jídelníček, množství, doplňky ani omezení:** uspořádá a vysvětlí, co jste předepsali vy. Pokud ho někdo požádá o jídelníček bez vašich pokynů, odpoví, že ho předepisuje odborník na konzultaci.
- Jídelníček se nemění přes WhatsApp ani botem: jde na konzultaci.
- Propagace a sociální sítě: žádné „zhubněte X kilo za Y dní“, žádné fotky před a po bez souhlasu, žádné slíbené výsledky. Každý kus o zdraví nese upozornění („nenahrazuje konzultaci“).
- Co o propagaci a výkonu profese říká zákon nebo vaše profesní organizace, má přednost.

## Tento týden

Sepište jídelníčky tohoto týdne promptem 1 (s vašimi pokyny). Změřte, jak dlouho to trvalo ve srovnání s minulým týdnem.
