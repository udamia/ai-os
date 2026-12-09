---
name: profesion-inmobiliaria
description: Každodenní práce realitní kanceláře nebo makléře s asistentem. Inzeráty nemovitostí, které prodávají, odpovědi na dotazy z realitních portálů a WhatsAppu, domlouvání a potvrzování prohlídek, sledování zájemců, zprávy pro majitele, dokumenty k obchodu jako koncept, správa nájmů (splatnosti, valorizace, stížnosti nájemníků). Zapíná ho empezar, když je profesí realitní makléř.
---

# Reality: žádný dotaz bez odpovědi, žádná prohlídka bez potvrzení

Realitní obchody se ztrácejí na rychlosti odpovědi: zájemce, který napíše třem kancelářím, jde k té, která odpověděla první a nejlépe. Asistent odpovídá na opakované dotazy, domlouvá prohlídky, sleduje každého zájemce a informuje majitele.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Co děláte: prodej, pronájem, správa nemovitostí, odhady, developerské projekty.
- Oblasti a typ nemovitostí.
- Provize a odměny podle místní praxe a zákona a co platí která strana.
- Jaké podklady chcete u pronájmu (kauce, příjmy) a u prodeje (výpis z katastru nemovitostí, dluhy, PENB).
- Portály, kde inzerujete a odkud chodí dotazy (Sreality, Bezrealitky, iDNES Reality…).
- Kolik dotazů týdně a kolik prohlídek končí obchodem.

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Inzerát nemovitosti | Prompt 1: titulek, popis, který prodává, tvrdé údaje, jaké fotky pořídit |
| Dotazy z portálů a WhatsAppu | `whatsapp/mis-respuestas.md`: dostupnost, cena, poplatky, požadavky, domluva prohlídky |
| Prohlídky | Potvrzení den předem; po prohlídce zpráva s dalším krokem |
| Sledování zájemců | `clientes-privado/seguimiento.csv` s `proximo_paso`; ranní upozornění řekne, komu napsat |
| Zpráva pro majitele | Prompt 3: dotazy, prohlídky, co lidé říkali, co upravit |
| Dokumenty | Prompt 4: seznam toho, co chybí, a zpráva klientovi |
| Pronájmy | Splatnosti a valorizace v `cobros.csv`; stížnosti nájemníků se šablonou odpovědi a oznámením majiteli |
| Odhad ceny | Prompt 5: struktura zprávy se srovnatelnými nemovitostmi, které doplníte |

## Hotové prompty

**1 · Inzerát nemovitosti**
> Sestav inzerát na [typ nemovitosti] v [lokalita]: tvrdé údaje [m², dispozice, stáří, orientace, poplatky, stav, třída energetické náročnosti] a to, co v tabulce není [světlo, výhled, okolí, co je poblíž]. Napiš: 1) titulek nejvýš o 60 znacích, který dá nejlepší věc na začátek, 2) popis pro portály (120 až 180 slov, pro koho je, jaké to je tam bydlet, bez prázdných přídavných jmen), 3) krátkou verzi na WhatsApp, 4) seznam 10 fotek, které pořídit, a v jakém pořadí je ukázat. Nic si nevymýšlej.

**2 · Odpověď zájemci**
> Zájemce se ptá „[vložte, bez jména]“ na [nemovitost]. Odpověz ve 4 řádcích: konkrétní odpověď (dostupnost, cena, poplatky, požadavky z karty), jedna kvalifikační otázka (od kdy, kolik osob, jaká kauce) a nabídka prohlídky se dvěma termíny.

**3 · Zpráva pro majitele**
> S těmito údaji za poslední 2 týdny [dotazy, prohlídky, komentáře návštěvníků, ceny podobných nemovitostí] sestav zprávu pro majitele [nemovitost]: co se stalo v číslech, co lidé říkali (seskupené, bez jmen), jak je na tom cena vůči trhu a jedno konkrétní doporučení (nechat, upravit cenu, vylepšit fotky, drobné opravy). Upřímný a uctivý tón, jedna stránka.

**4 · Dokumenty k obchodu**
> Pro [pronájem / prodej] [typ nemovitosti] v Česku vypiš podklady, které se obvykle chtějí od každé strany, a zprávu, kterou o ně požádám [nájemce / kupujícího / majitele], s termíny. Co závisí na předpisech, nech [v hranatých závorkách], ověřím si to.

**5 · Struktura odhadu ceny**
> Sestav strukturu zprávy s odhadem ceny pro [nemovitost]: popis, metoda (srovnání, s tabulkou, do které zadám [N] podobných nemovitostí s jejich údaji), úpravy, navržená cena s rozpětím a předpoklady. Srozumitelný jazyk pro majitele. Čísla doplním já.

**6 · Stížnost nájemníka**
> Nájemník hlásí „[problém, například: zatékání vody]“. Napiš: 1) odpověď nájemníkovi (co se udělá a kdy), 2) oznámení majiteli s návrhem (kdo platí podle smlouvy, potřebný rozpočet), 3) zprávu řemeslníkovi, pokud je potřeba. Tón, který řeší.

## Typické zprávy

- **Dotaz z portálu:** „Dobrý den! Ano, [nemovitost] je volná. [Cena / nájem], poplatky [částka], [hlavní požadavek]. Od kdy byste ji potřebovali a kolik osob by tam bydlelo? Ukázat vám ji můžu [den a čas] nebo [den a čas].“
- **Potvrzení prohlídky:** „Potvrzuji prohlídku na [adresa] zítra, [den] v [čas]. Sejdeme se u vchodu. Pokud nemůžete, dejte mi vědět tady.“
- **Po prohlídce:** „Jak se vám [nemovitost] líbila? Pokud máte zájem, pošlu vám podmínky rezervace; pokud ne, řekněte mi, co hledáte, a dám vám vědět, až se objeví něco takového.“
- **Splatnost nájmu:** „Dobrý den, [jméno], připomínám, že nájem za [měsíc] je splatný [den]. Částka: [částka]. Způsoby platby: [karta].“
- **Valorizace:** „Podle nájemní smlouvy se od [měsíc] nájem upravuje na [částka] ([inflační doložka nebo ustanovení]). Podrobnosti posílám v příloze.“

## Co se nikdy nedělá

- **Nikdy si nevymýšlet údaje o nemovitosti** (m², poplatky, stáří, stav, energetická třída): co chybí, se zjistí nebo nechá prázdné.
- **Provize, odměny, kauce a smlouvy** se řídí zákonem a praxí; co asistent napíše, je koncept a kontroluje ho odpovědný makléř nebo advokát či notář (úschova kupní ceny, převod v katastru).
- Nemovitost se neslibuje dvěma zájemcům; rezervace je váš proces.
- Údaje nájemníků, majitelů a ručitelů jen v `clientes-privado/`.
- Inzerce: žádné fotky jiných nemovitostí, žádná „příležitost, která se už nebude opakovat“, pokud to není pravda, žádná diskriminace v požadavcích (co zákon zakazuje, je zakázané); v inzerátu uvádějte energetickou třídu z PENB.

## Tento týden

Zapište každého živého zájemce do `seguimiento.csv` s dalším krokem. Ranní upozornění vám každý den řekne, komu napsat.
