---
name: profit-y-caja
description: Kolik peněz den, týden nebo měsíc opravdu vynesl, tedy skutečné vybrané příjmy minus skutečně zaplacené výdaje, podle produktu nebo služby a podle kanálu, s aktuální pokladní knihou firmy. Použij ho, když někdo řekne „jak na tom jsme?“, „kolik jsme tento měsíc vydělali?“, „včerejší zisk“, „aktualizuj pokladnu“, „tohle číslo mi nesedí“, „kolik mi vynesla která služba?“, „kolik je peněz?“. Nikdy neodhaduje; když nějaký údaj chybí, řekne to.
---

# Zisk a pokladna

**Zisk = co opravdu přišlo minus co opravdu odešlo.** Nikdy průměrem, nikdy s pevným kurzem, nikdy „zhruba“. Když nějaký zdroj neodpoví, číslo vyjde s tím zdrojem označeným jako nevyřízený, ne s nulou nebo s vymyšleným údajem.

## Kde čísla žijí

- **Pokladna:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` je `ingreso` (příjem) nebo `egreso` (výdaj). Pokud používáte Tabulky Google, stejná struktura a asistent je čte přes konektor.
- **Zdroje:** platební brána (Stripe, PayPal, GoPay, váš e-shop), banka, hotovost, drobná pokladna. Co vám brána ukazuje jako „čisté“ (po svém poplatku), je to, co přišlo. Vrácené peníze se odečítají v den, kdy se vrátily.
- **Výdaje:** reklama (přehled reklamní platformy, den po dni), materiál, dodavatelé, poplatky, doprava. **Fixní náklady měsíce** (nájem, mzdy, předplatné) se od dne neodečítají: jdou do výsledku měsíce.

## Než řekneš číslo

1. **Který den a jaký čas uzávěrky.** „Jak na tom jsme?“ je dnešek do teď; „včerejší“ je uzavřený den. Když to neřeknou, dnešek.
2. **Nikdy starší číslo.** Pokaždé, když se zeptají, podívej se znovu do zdroje. Ne to z rozhovoru, ne to z pokladny.
3. **Pokud je tam cizí měna,** skutečný kurz toho dne ze zdroje, který používáte vždycky (stejný, zapsaný v řádku; například kurz ČNB). Bez kurzu vyjde číslo v původní měně a řekne se to.

## P1 · Zisk za den

```
💰 [den] [datum] · uzávěrka [čas]

Vybrané příjmy: [částka] ([N] prodejů · podle kanálu: …)
Vrácené peníze: −[částka]
Výdaje dne: −[částka] (reklama [x] · materiál [y] · poplatky [z])
ZISK ZA DEN: [částka] 🟢/🔴

Podle produktu nebo služby: [každý s prodeji, příjmy, přímými výdaji a ziskem, i když je 0]
Nevyřízené: [zdroj, který neodpověděl, pokud nějaký je]
```

- **Všechny produkty nebo služby, i když jsou na 0.** Ten, který chybí, je chyba v zápisu, ne nula.
- Pokud prodáváte ve dvou okruzích (doma a v zahraničí, dva e-shopy, dvě měny), **každý zvlášť a nikdy smíchaně**; celkem dole, v jedné měně a s uvedeným kurzem.
- Prodeje z reklamy se přiřazují podle toho, co říká brána nebo e-shop (původ objednávky), ne podle toho, jak to „vypadá“.

## P2 · Aktualizace pokladny

- Jeden řádek na jeden skutečný pohyb. Asistent je navrhne ze zdrojů; vy je potvrdíte a on je zapíše. Nikdy nic nezapisuje „od oka“.
- Výdaj bez dokladu se zapíše také, s `comprobante` = „sin“ (bez dokladu), a jde na seznam pro účetního.
- Uzavřený den se nepřepisuje: když vrácení nebo výdaj přijde pozdě, **zapíše se jako řádek s dnešním datem a poznámkou „patří ke dni [den]“**. Tak zůstane stopa.

## P3 · Týden a měsíc

```
📊 [měsíc]
Vybrané příjmy · Vrácené peníze · Přímé výdaje · PROVOZNÍ ZISK
Fixní náklady měsíce (podle kategorií) · VÝSLEDEK MĚSÍCE
Podle produktu nebo služby: tabulka
Podle kanálu: tabulka
Co vyneslo nejvíc · Co vyneslo nejméně · Co se změnilo proti minulému měsíci
```

- Před uzavřením měsíce: ověř, že jsou tam všechny výdaje (předplatné, bankovní poplatky, zaplacené daně a odvody). Seznam předplatného žije v `contexto/ficha-del-negocio.md` nebo v `clientes-privado/suscripciones.md`.
- Pokud jste vložili peníze z vlastní kapsy, jdou zvlášť jako „vklad“, ne jako příjem.

## P4 · „Kolik je peněz?“ (pevný formát)

```
CELKEM: [součet všeho]
K dispozici (dnes): banka [x] · brána, už uvolněno [y] · hotovost [z]
K vybrání: brána, čeká na uvolnění [a] · zákazníci, kteří dluží [b] (z clientes-privado/cobros.csv)
K zaplacení tento týden: [c]
```

## P5 · Číslo, které nesedí

1. Odkud se bere která verze (který zdroj, jaký čas uzávěrky).
2. Podívej se znovu do živého zdroje.
3. Obvyklé příčiny: hrubé proti čistému (brána si bere poplatek), den reklamního účtu proti vašemu dni (časová pásma), prodej započítaný dvakrát (e-shop a brána jsou stejná platba), vrácení, které už bylo odečtené.
4. Odpověz ve třech řádcích: číslo, odkud je a proč se liší.

## P6 · Audit (jednou za měsíc, 20 minut)

Každý zdroj proti pokladně: brána, banka, hotovost, přehled reklam. Tabulka zdroj po zdroji, rozdíl a příčina. Co se vysvětlit nedá, se tak i řekne.

## Pravidla

- Zisk = skutečné příjmy minus skutečné výdaje. Nic odhadnutého.
- Nikdy nepočítat stejnou platbu dvakrát (e-shop a brána).
- Okruhy a měny odděleně; celkem s uvedeným kurzem.
- Všechny produkty, i když jsou na 0.
- Bez zdroje „bez údaje“, nikdy nula.
- Tento Skill čte a aktualizuje pokladnu. Nesahá na brány, nepřevádí peníze a neplatí.
- Údaje zákazníků jen v `clientes-privado/`. Čísla firmy se neposílají přes Telegram ani e-mailem, pokud o to nepožádáte.
