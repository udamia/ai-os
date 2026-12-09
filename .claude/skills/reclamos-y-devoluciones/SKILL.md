---
name: reclamos-y-devoluciones
description: Vypíše všechno, co může skončit vrácením peněz (reklamace v platební bráně, e-maily nebo zprávy s žádostí o vrácení, zákazníci, kteří čekali něco jiného), ke každému s kódem navrhne, co udělat, a jedná jen na výslovný pokyn, jeden po druhém, správným kanálem. Použij ho, když někdo řekne „jsou nějaké stížnosti?“, „R3 vrátit“, „chtějí zpátky peníze“, „čekali něco jiného“, „kolik peněz se tento měsíc vracelo?“, a když schránka nebo zpráva na sítích předá stížnost.
---

# Stížnosti a vrácení peněz

**Žádná stížnost nezůstane otevřená bez povšimnutí, každé vrácení se dělá jen jednou, správným kanálem, aniž by se zákazníkovi vzalo, co už má, a zpráva, kterou dostane, ho uklidní.** Stížnost je to, co stojí: peníze, čas a pověst.

## O čem se nevyjednává

- **Vrácení peněz potřebuje výslovný pokyn majitele, ke každému případu, nikdy hromadně ani odvozeně.** „Vrať všechny tři“ neplatí: každé se potvrzuje svým kódem.
- **Objednávka se nikdy neruší,** pokud by tím zákazník přišel o přístup k produktu nebo službě: peníze se vrátí a zákazník si nechá, co měl. (Skoro ve všech branách a e-shopech jsou „zrušit“ a „vrátit peníze“ různá tlačítka.)
- **Reklamace otevřená v platební bráně se řeší v bráně** (Stripe, PayPal, váš e-shop): pokud běží mediace nebo spor, vrácení provedené odjinud brána odmítne nebo ho započítá dvakrát.
- **Proti chargebacku z banky se nebojuje a znovu se nevrací:** peníze už jsou vrácené. Zapíše se to a pokračuje se dál.
- Asistent brány čte; **tlačítko pro vrácení mačká majitel**, ledaže existuje vlastní vyzkoušený skript a majitel dá pokyn s kódem.
- Při nákupu na dálku má spotřebitel v EU obvykle 14 dní na odstoupení od smlouvy (u digitálního obsahu se toto právo za určitých podmínek nevztahuje). Co přesně platí pro vaše produkty, ověřte u odborníka nebo na webu České obchodní inspekce (ČOI); asistent si zákony nevymýšlí.

## Krok 1 · Seznam

1. Zdroje: schránka reklamací nebo sporů každé brány a e-shopu, které se používají (kontroluj je v jejich přehledu nebo konektorem jen pro čtení), a k tomu, co přijde e-mailem (`casilla-de-soporte`), zprávou nebo komentářem (`comentarios-y-dms`) s žádostí o peníze nebo s tím, že čekali něco jiného.
2. Každý případ se svým **R#** (číslovaným popořadě v rámci měsíce), objednávkou nebo platbou, částkou a měnou, produktem, co zákazník chce a **jak dlouho čeká**. Evidence žije v `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Když se chce podívat na jeden: jeho řádek, bez údajů o kartě.

## Krok 2 · Co se v kterém případě navrhuje

| Případ | Co se navrhne | Kudy |
|---|---|---|
| **Reklamace nebo mediace otevřená v bráně** | „R1: vrátím to, OK?“, jako to, co se udělá, ne jako otevřená otázka. Bojovat o malou částku v mediaci skoro vždycky stojí víc | Z brány |
| **Chargeback z banky** | Jeden řádek, ⏸️. Žádné vrácení, žádný boj, žádná zpráva | Nic |
| **Čekal něco jiného** (fyzický předmět, jinou službu) | Vrácení + krátká omluvná zpráva, **dvojité OK:** jedno před vrácením, druhé před odesláním zprávy | Odkud se platilo |
| **Chce peníze bez otevřené reklamace** („rozmyslel jsem si to“, „k ničemu mi to není“) | V rámci vaší záruční doby: vrácení na požádání, s R#. Po ní rozhoduje majitel případ od případu; asistent přinese fakta (kdy koupil, jestli produkt používal) | Odkud se platilo |
| **Stížnost bez žádosti o peníze** | Lidská odpověď ještě týž den, s konkrétním řešením (`casilla-de-soporte`, struktura konceptu). Pokud se to nevyřeší ve 2 zprávách, nabídnout vrácení | E-mail nebo WhatsApp |
| **Spor o platbu kartou ve Stripe nebo podobně** | Zapíše se. Pokud máte jasný důkaz (potvrzené doručení, používání), předloží se; pokud ne, přijme se. Rozhoduje majitel | Z brány |

- **Neptat se znovu,** co čekal, že dostane. Když je to jasné, vyřeší se to; když ne, podívá se na to majitel.
- Když zjevně čekal něco jiného, vrácení jde dál, aniž by musel čekat.

## Krok 3 · Než se jedná

1. **Nevrátilo se to už?** Ověř v bráně naživo a v `reclamos.csv`. Vrácení provedené dvakrát jsou darované peníze.
2. **Stopa:** ukaž majiteli objednávku, částku, měnu, datum, produkt a jestli je otevřená reklamace, nebo „BEZ REKLAMACE“. A otázku: „R3: vrátím celých [částka], OK?“.
3. S „R3 vrátit“ se udělá tohle a jen tohle, v plné výši (částečné vrácení se zadává zvlášť, s výslovnou částkou) a v měně, ve které platil.

## Krok 4 · Po vrácení

- Ověř naživo, že se to ukazuje jako vrácené, a odpověz s výsledkem.
- **Zpráva zákazníkovi, s vlastním pokynem** (druhé z dvojitého OK): nejdřív omluva, potvrzení vrácení s dobou, za kterou se objeví na kartě (brána to uvádí: běžně 5 až 10 pracovních dní), a otevřené dveře. Pokud si zákazník produkt nechává, řekni to jako samozřejmost („návod vám zůstává k používání“). Styl oslovení z karty, podpis firmy. Vždycky koncept.
- Pokud to vaše fakturace vyžaduje, opravný daňový doklad: řádek v `clientes-privado/pendientes.md` pro účetního.
- Aktualizuj `reclamos.csv` a pokud existuje, i řádek zákazníka v `seguimiento.csv`.

## Krok 5 · Měsíční míra

„Kolik peněz se tento měsíc vracelo?“ → vrácení za měsíc vůči prodejům za měsíc, podle bran, se seskupenými důvody. Je to číslo, které řekne, jestli je problém v očekávání (co slibuje stránka nebo reklama, není to, co přijde), nebo v produktu. Víc než 3 až 5 % u digitálních produktů si žádá nejdřív se podívat na prodejní stránku.

## Pravidla

- [ ] Stížnosti jako první, při každém průchodu i v ranním upozornění.
- [ ] Reklamace otevřená v bráně: vrácení se navrhuje jako fakt, ne jako otázka.
- [ ] Chargeback: ⏸️, nic víc.
- [ ] Výslovný pokyn ke každému vrácení, jedno po druhém, s R#. Nikdy hromadně.
- [ ] Nikdy nerušit objednávku tak, aby zákazník přišel o přístup. Nikdy částečné vrácení bez výslovné částky.
- [ ] Než se jedná, ověřit, jestli se už nevrátilo.
- [ ] Čekal něco jiného: dvojité OK; omluvná zpráva bez věty „neděláme…“.
- [ ] Nikdy údaje o kartě v chatu, ve zprávě ani v souboru.
- [ ] Klidný slovník: fakta tak, jak jsou, tón bez dramatu.
