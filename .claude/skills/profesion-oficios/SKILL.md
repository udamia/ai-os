---
name: profesion-oficios
description: Každodenní práce elektrikáře, instalatéra, plynaře, malíře, servisního technika, zahradníka nebo jakéhokoli řemesla s výjezdy, s asistentem. Odpovídání na dotazy z WhatsAppu, zatímco jste na zakázce, rychlá cenová nabídka s materiálem a prací, domlouvání a potvrzování výjezdů, zpráva „jsem na cestě“, vybrání peněz po dokončení, záruka na práci, připomínky údržby, recenze a fotky před a po. Zapíná ho empezar, když je profesí řemeslo.
---

# Řemesla: telefon se zvedá, zatímco pracujete

Kdo pracuje rukama, nemůže každých pár minut odpovídat na WhatsApp, a každý nezodpovězený dotaz je zakázka, kterou vezme někdo jiný. Asistent odpovídá na opakované dotazy, sestaví nabídku na místě, domlouvá výjezdy a připomíná vám, že je potřeba vybrat peníze.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Přesně co děláte a co ne (například: instalace ano, stavební práce ne).
- Oblast, kterou pokrýváte, a cena výjezdu nebo diagnostiky (a jestli se odečítá od zakázky).
- Orientační ceny nejčastějších prací (za hodinu, za bod, za metr, za celou práci) a jak naceňujete materiál.
- Pracovní doba, havárie (jestli je berete a kolik stojí) a dny, kdy nepracujete.
- Záruka, kterou dáváte, a na jak dlouho.
- Oprávnění nebo osvědčení, pokud je vaše řemeslo vyžaduje (plyn, elektro, revize).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| „Kolik si účtujete za…?“ | `whatsapp/mis-respuestas.md`: orientační cena, nebo 3 otázky k nacenění |
| Cenová nabídka | Prompt 1: materiál, práce, termín, co není zahrnuto, za 5 minut z telefonu |
| Výjezdy | Potvrzení den předem; „jsem na cestě“ s odhadovaným časem; přeobjednání |
| Havárie | Odpověď, která řekne, jestli to dnes stihnete a kolik to stojí |
| Vybrání peněz | Po dokončení: zpráva s celkovou částkou a způsoby platby; `cobros.csv`, pokud zůstává doplatek |
| Záruka | Text, který pošlete po dokončení, s tím, co pokrývá |
| Údržba | Připomínka po [6/12] měsících (servis kotle, čištění nádrže, prořez) |
| Recenze a fotky | `plantillas/resenas.md`; před a po na sociální sítě, se svolením |

## Hotové prompty

**1 · Nabídka z telefonu**
> Cenová nabídka na [práce, například: výměnu rozvaděče v bytě 2+1] v [oblast]. Podle mých orientačních cen: práce [za hodinu / za zakázku], materiál [seznam s přibližnou cenou nebo „nacením“], odhadovaný čas, co je zahrnuto a co ne (zednické práce, malování, odvoz suti), záruka, způsob platby. Musí se dobře číst v telefonu: 10 řádků.

**2 · 3 otázky k nacenění**
> U [typ práce]: jaké 3 otázky mám zákazníkovi položit přes WhatsApp, abych mu mohl dát cenu, aniž bych se jel podívat? (rozměry, současný stav, fotky, které mi má poslat). Napiš je tak, jak bych je poslal já.

**3 · Vysvětlit zákazníkovi problém**
> Našel jsem [technický problém]. Vysvětli ho zákazníkovi bez odborných výrazů: co se děje, proč, jaké je riziko, když se to neopraví, a možnosti (rychlá oprava / trvalé řešení) s přibližnou cenou každé. 6 řádků, bez strašení.

**4 · Reklamace nebo něco, co selhalo**
> Zákazník říká [problém] po práci z [datum]. Moje záruka pokrývá [z karty]. Napiš odpověď: uznej to, řekni, jestli se na to záruka vztahuje a co udělám (přijedu v [den], zdarma), nebo pokud ne, proč a kolik to stojí. Klidně a jasně.

**5 · Příspěvky z prací na sítě**
> S těmito fotkami před a po [práce] napiš příspěvek: jaký problém tam byl, co jsme udělali, jak dlouho to trvalo, rada, aby se to neopakovalo. 4 řádky, bez ceny, se svolením zákazníka.

## Typické zprávy

- **Dotaz:** „Dobrý den! Ano, [práce] dělám. Abych vám mohl dát cenu, potřebuji: [3 otázky]. Pokud chcete, můžu se přijet podívat: výjezd stojí [částka] a při zakázce se odečítá.“
- **Mimo oblast:** „Děkuji, že jste napsal. [Oblast] je mimo oblast, kterou pokrývám; doporučuji najít někoho místního. Hodně štěstí!“
- **Potvrzení výjezdu:** „Potvrzuji zítřek, [den] mezi [čas] a [čas] na adrese [adresa]. Dám vám vědět, až vyrazím.“
- **Na cestě:** „Jedu k vám, budu tam asi za [minuty].“
- **Havárie:** „Dnes můžu přijet v [čas]. Havarijní výjezd mimo pracovní dobu má příplatek [částka]. Vyhovuje vám to?“
- **Po dokončení:** „Práce je hotová: [co se udělalo]. Celkem: [částka]. Zaplatit můžete [způsoby]. Záruka je [lhůta] a vztahuje se na [co]. Děkuji!“
- **Údržba:** „Dobrý den, [jméno], od [práce] uběhlo [6] měsíců. Je dobré udělat [údržba], aby všechno dál fungovalo. Domluvíme termín?“

## Co se nikdy nedělá

- **Ceny:** orientační z karty; pevná cena až po prohlídce nebo podle fotek. Bot nikdy sám pevnou cenu nestanoví.
- **Bezpečnost:** žádné návody, jak si má zákazník „opravit sám“ plyn nebo elektřinu. Když se ptá, odpovědí je výjezd.
- **Oprávnění:** práce, které vyžadují oprávnění (plyn, elektroinstalace), dělá a revize podepisuje osoba s příslušným oprávněním; asistent nevystavuje revizní zprávy ani osvědčení.
- Neslibujte čas, který nedodržíte: lepší skutečné časové okno.
- Fotky domovů zákazníků na sítích jen se svolením a bez ukázání, kde bydlí.

## Tento týden

Nastavte rychlé odpovědi na WhatsAppu s 5 pracemi, na které se lidé ptají nejvíc, a 3 otázkami k nacenění. Spočítejte, na kolik dotazů jste odpověděli během práce, aniž byste se zastavili.
