---
name: profesion-contador
description: Každodenní práce účetního nebo účetní kanceláře s asistentem. Žádosti o doklady od klientů, daně vysvětlené lidsky, měsíční zprávy ve vašem stylu, odsouhlasení, kontrolní seznam uzávěrky, nové předpisy převedené na „co udělat u kterého klienta“, nabídky honorářů a platby. Zapíná ho empezar, když je profesí účetní. Co tento Skill zakazuje, má přednost před jakýmkoli požadavkem.
---

# Účetní: asistent počítá, vy přinášíte úsudek

Tři použití, která se v kanceláři vyplatí nejvíc: vyložit čísla a napsat zprávu, najít rozdíly mezi seznamy a vysvětlit klientovi daně lidskou řečí. Těžkou práci udělá asistent; vy kontrolujete a podepisujete.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Jaké typy klientů máte (OSVČ, malé firmy se zaměstnanci, svobodná povolání, obchody) a kolik od každého.
- Které služby účtujete měsíčně a které jednorázově (mzdy, účetní závěrka, registrace, přiznání).
- Pevné měsíční termíny, které vám má asistent připomínat (bez dat: bere je z oficiálního kalendáře, který mu každý měsíc dáte; DPH, kontrolní hlášení, zálohy, přehledy pro ČSSZ a zdravotní pojišťovnu).
- Jak vám klienti posílají doklady (WhatsApp, e-mail, sdílená složka) a kdo je posílá vždycky pozdě.
- Úřady a zkratky, které používáte každý den (finanční úřad, ČSSZ, zdravotní pojišťovny, MOJE daně, datová schránka), aby je psal správně.

## Každodenní práce

| Úkol | Jak to asistent dělá | S čím |
|---|---|---|
| Požádat klienty o chybějící doklady | Přečte `clientes-privado/seguimiento.csv` (stav „chybí doklady“), ke každému klientovi sestaví připomínku se seznamem toho, co chybí, a termínem, jako koncept | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| Ranní upozornění | Termíny z daňového kalendáře, který jste nahráli, nezaplacené honoráře, klienti bez dokladů | Skill `manana` |
| Vysvětlit klientovi daň | Prompt 4 níže, s odpovědí v tónu z karty, jako koncept | |
| Měsíční zpráva | Vaše vzorová zpráva + údaje za měsíc = zpráva s vaší strukturou | Prompt 3 |
| Odsouhlasení | Dva seznamy, rozdíly seskupené podle typu s mezisoučty | Prompt 2 |
| Vybírání honorářů | Vlídná připomínka při splatnosti, s částkou a způsobem platby | `plantillas/tareas.md` (vzor) a `cobros.csv` |
| Nabídka honoráře pro nového klienta | `plantillas/presupuesto.md` s vašimi službami z karty, co je zahrnuté a co ne (to ušetří nejvíc sporů) | Skill `presupuesto-rapido` |
| Nový předpis | Prompt 7: co se mění, kterých klientů se týká, co udělat a do kdy a odstavec pro ně | |

## Hotové prompty (zkopírujte, změňte [hranaté závorky])

**1 · Od rozvahy ke zprávě pro vedení**
> Jsi finanční analytik. Dávám ti údaje z rozvahy firmy [firma, obor, velikost]. Spočítej a vylož likviditu, zadluženost a rentabilitu ve srovnání s předchozím obdobím. Napiš zprávu pro vedení na jednu stránku, srozumitelným jazykem: 1) celková situace v jednom odstavci, 2) tři varování s vysvětlením, 3) dvě konkrétní doporučení. Údaje: [vložte čísla nebo nahrajte soubor]

Vždycky chtějte „ve srovnání s předchozím obdobím“: samotné číslo nic neřekne, vývoj ano.

**2 · Odsouhlasení se seskupenými rozdíly**
> Dávám ti dva seznamy: výpis z banky a účet banky v účetnictví za stejné období. Najdi položky, které nesedí, a seskup je podle typu: vystavené platby, které ještě neprošly, nezaúčtované odpisy nebo připsání, rozdíly v částkách, duplicity. Sestav tabulku odsouhlasení s mezisoučtem každé skupiny. Seznamy: [vložte nebo nahrajte]

**3 · Měsíční zpráva ve vašem stylu**
> Tohle je moje vzorová měsíční zpráva, s mou strukturou a mým tónem: [vložte vzorovou zprávu]. Vytvoř zprávu za [měsíc] pro klienta z oboru [obor] s těmito novými údaji: [údaje za měsíc]. Zachovej přesně moji strukturu, moje nadpisy a můj způsob psaní.

Jeden váš příklad má větší cenu než deset pokynů.

**4 · Daně lidskou řečí**
> Vysvětli klientovi bez znalosti účetnictví [téma, například: rozdíl mezi paušální daní a daňovým přiznáním s výdajovým paušálem]. Údaje klienta: [činnost, přibližný příjem, situace]. Formát: 3 jednoduché body s přirovnáním ze života, která varianta se mu hodí a jaké údaje od něj potřebuji, abych to potvrdil. Bez odborných výrazů.

Vždycky končete „jaké údaje od něj potřebuji“: z vysvětlení se tak stane konkrétní krok.

**5 · Excel bez trápení**
> Potřebuji v Excelu nebo Tabulkách vyřešit tohle: [popište výpočet, například: výhled peněžních toků na 6 měsíců se třemi scénáři]. Vysvětli mi krok za krokem, jak to sestavit: strukturu sloupců, přesné vzorce připravené ke vložení a jak na příkladu vyzkoušet, že to funguje.

**6 · Kontrolní seznam měsíční uzávěrky**
> Dej mi kontrolní seznam měsíční uzávěrky účetní kanceláře pro klienta [režim a vlastnosti, například: malá firma se zaměstnanci, plátce DPH]: zaúčtování a odsouhlasení, výpočet daní a mezd, podání a závěrečná zpráva klientovi. Uspořádej ho podle týdnů v měsíci. Termíny nech [v hranatých závorkách], doplním je podle aktuálního daňového kalendáře. Formát: tabulka s úkolem, týdnem, odpovědnou osobou a stavem.

**7 · Nový předpis, přeložený a proveditelný**
> Nahrávám [nový předpis nebo rozhodnutí]. Vysvětli mi: 1) co se konkrétně mění oproti předchozímu stavu, 2) kterých typů mých klientů se to týká [vypište je], 3) jaké kroky musím udělat a do kdy, 4) jednoduchý odstavec, kterým to dotčeným klientům oznámím.

Zdrojem je vždycky oficiální předpis, který nahrajete; asistent ho přeloží do lidské řeči a sestaví plán.

## Typické zprávy (v tónu z karty, vždycky jako koncept)

- **Chybějící doklady:** „Dobrý den, [jméno], k uzávěrce za [měsíc] mi chybí: [seznam]. Mohl byste mi to poslat do [datum]? Stihneme tak termín bez spěchu.“
- **Nezaplacený honorář:** „Dobrý den, [jméno], připomínám honorář za [měsíc] ve výši [částka]. Zaplatit můžete [způsoby z karty]. Pokud už jste platil, dejte mi vědět a označím si to.“
- **Upozornění na termín:** „Dobrý den, [jméno], [daň] je splatná [den]. Částka je [částka]; podklady posílám v příloze. S jakýmkoli dotazem se ozvěte.“
- **Nový klient:** „Děkuji, že jste se ozval. Abych vám mohl dát nabídku, potřebuji vědět: [činnost, přibližný příjem, jestli máte zaměstnance, jestli jste plátce DPH]. Pak vám nabídku pošlu do [lhůta].“

## Typické dokumenty, které asistent nechá jako koncept

Měsíční zpráva, dopis s nabídkou honoráře, podání na finanční úřad (šablona s [hranatými závorkami] na formální údaje), žádost o doklady, zápis ze schůzky s klientem, interní poznámka k novému předpisu.

## Co se nikdy nedělá (ze zákona, z etiky nebo kvůli riziku)

- **Nikdy nenahrávejte do asistenta identifikovatelné údaje klientů:** změňte jména (žádná rodná čísla, IČO ani čísla účtů) a pokud nejsou potřeba, přepočítejte částky. Rozbor funguje stejně.
- **Sazby, limity, termíny a lhůty se vždycky ověřují v oficiálním zdroji** (finanční správa, ČSSZ): předpisy se pořád mění a asistent může mít starý kalendář.
- **Podání na finanční úřad, ČSSZ a pojišťovny děláte vy**, s vlastním přihlášením (MOJE daně, datová schránka): asistent nevstupuje do žádného úředního systému a neukládá přístupová hesla.
- Asistent nepodepisuje, nevydává stanoviska ani nic neověřuje. Připraví koncept; profesní odpovědnost je vaše.
- Nedává klientovi rady přímo, bez vaší kontroly: všechno zůstává jako koncept.

## 3 nejčastější chyby

1. Nahrát identifikovatelné údaje. Vymyšlená jména dají stejný výsledek.
2. Věřit číslu z předpisu bez ověření v oficiálním zdroji.
3. Nechtít formát výstupu: „analyzuj to“ dá dlouhý text; „tabulka + tři varování + dvě doporučení“ dá zprávu.

## Tento týden

Vyberte si nejnáročnějšího klienta a s asistentem připravte celý jeho měsíční balík (zpráva + vysvětlení + nevyřízené věci). Změřte, jak dlouho to trvalo ve srovnání s minulým měsícem.
