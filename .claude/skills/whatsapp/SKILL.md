---
name: whatsapp
description: Nastaví WhatsApp, aby odpovídal s cenami, otevírací dobou a způsobem řeči z karty firmy. Použij ho, když někdo řekne „udělej mi odpovědi pro WhatsApp“, „WhatsApp, který odpovídá sám“, „uvítací zpráva“, „rychlé odpovědi“, „chci bota na WhatsApp“, „připrav kartu pro tok“, „sestav prompt bota“. Úroveň 1 napíše whatsapp/mis-respuestas.md; úroveň 2 kartu toku pro Make, Zapier nebo n8n; úroveň 3 prompt bota s Claudem. Nepřipojuje účty a nepracuje s tokeny.
---

# WhatsApp, který odpovídá

Nejdřív si přečti `whatsapp/LEEME.md` (tři úrovně) a `contexto/ficha-del-negocio.md`. Pokud má karta [hranaté závorky] u cen, otevírací doby nebo častých dotazů, zastav se a nejdřív o ty údaje požádej: bot s mezerami si vymýšlí.

## Úroveň 1 · „Udělej mi odpovědi pro WhatsApp“

1. Přečti si `contexto/voz.md` (oslovení, tón, pozdrav, slova, která se nepoužívají) a skutečnou zprávu, která je tam vložená.
2. Vyplň celý `whatsapp/mis-respuestas.md`: profil, uvítání, zprávu o nepřítomnosti a tabulku rychlých odpovědí. Pravidla:
   - Každá odpověď 2 až 5 řádků. Čte se v telefonu. Nejvýš jedno emoji, a jen pokud je styl majitele používá.
   - **Ceny:** jen ty z karty. „Orientační“ jdou jako „od“. Když ceny nejsou, `/precios` řekne, jak se dělají nabídky a za jak dlouho.
   - **Zkratky:** jedno slovo, bez diakritiky a mezer. Časté dotazy z karty nahradí `/faq1`… zkratkou, která je pojmenuje (`/parkovani`, `/pojisteni`).
   - Co karta předává člověku, nemá jinou automatickou odpověď než `/reclamo` nebo `/nose`.
   - Žádné „vážený zákazníku“, žádné sliby, žádné diagnózy.
3. Ukaž uvítání, zprávu o nepřítomnosti a 3 odpovědi a zeptej se: „Zní to jako vy? Řekněte mi, co byste změnil.“ Uprav a ulož.
4. V 5 řádcích řekni, jak je vložit (`whatsapp/LEEME.md`, úroveň 1, kroky 1 až 7), a že to ukazuje video 1.
5. Zapiš do `decisiones/registro.md`: „[datum] · Odpovědi pro WhatsApp v1 sestavené z karty“.

## Úroveň 2 · „Připrav kartu pro tok“

Napiš `whatsapp/flujos/ficha-del-flujo.md` s:

1. **Tabulkou větví:** ke každé rychlé odpovědi klíčová slova malými písmeny a bez diakritiky (aspoň 5 na větev, s variantami, které lidé používají: „kolik“, „cena?“, „kolik si rikate“).
2. **Přesným textem** každé odpovědi (zkopírovaným z `mis-respuestas.md`).
3. **Červeným seznamem:** slova, na která se automaticky neodpovídá (reklamace, vraceni penez, podvod, nalehave, bolest, stiznost…), a co tok udělá (naléhavé upozornění).
4. **Poli tabulky:** názvy sloupců z `plantillas/seguimiento-clientes.csv`, aby tok zapisoval stejně jako ranní upozornění.
5. **Jaké upozornění** majitel dostane a kam (Telegram, e-mail nebo tabulka), podle toho, co už používá (`contexto/sobre-mi.md`).

Potom, pokud o to požádá, ho proveď `whatsapp/flujos/flujo-faq.md` blok po bloku. **Tokeny, ID a klíče se vkládají do Make, Zapier nebo n8n; pokud nějaký vloží do chatu, řekni mu, ať ho odtamtud smaže a v Metě ho změní** (token v chatu se považuje za uniklý).

## Úroveň 3 · „Sestav prompt bota“

1. Vyplň `whatsapp/flujos/prompt-del-bot.md` z karty. Blok „JEDINÉ, CO VÍŠ“ obsahuje jen to, co je na kartě, slovo od slova.
2. Vyzkoušej ho sám: vezmi 15 zpráv od zákazníků (vymyšlených, ale realistických, bez jmen), odpověz tak, jak by odpověděl prompt, a ukaž tabulku zpráva → odpověď nebo DERIVAR (předat člověku). Ty, které na kartě nejsou, a chytáky musí dát DERIVAR.
3. Vysvětli stínový týden a limit útraty na klíči (`apis/LEEME.md`). Tento asistent o klíč nežádá a neukládá se tady.

## Údržba

- „Změnil jsem ceny“ → nejdřív aktualizuj kartu, potom znovu vytvoř `mis-respuestas.md` a pokud existují, i `ficha-del-flujo.md` a `prompt-del-bot.md`. Řekni, které odpovědi se změnily.
- Jednou za měsíc: „jaké nové otázky přišly?“ → přidají se na kartu a do odpovědí.

## Co tento Skill nedělá

- Nečte WhatsApp a neposílá zprávy: nemá konektor. Co přijde, vidíte vy (nebo vás upozorní tok z úrovně 2).
- Nezakládá účty v Metě ani v Make. Provází, neobsluhuje.
- Nevymýšlí si ceny ani pravidla.
