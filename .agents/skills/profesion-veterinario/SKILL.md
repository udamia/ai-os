---
name: profesion-veterinario
description: Každodenní práce veterinární ordinace, psího salonu nebo chovatelských potřeb s ordinací, s asistentem, na administrativu a komunikaci. Termíny a připomínky očkování a odčervení, pokyny pro majitele po návštěvě, nabídky operací a léčby po etapách, platby, odpovědi na WhatsAppu (akutní stavy, otevírací doba, ceny), vzdělávací materiály pro majitele, recenze a obsah. Zapíná ho empezar, když je profesí veterinář. Nikdy diagnóza přes zprávu.
---

# Veterinární ordinace: připomínky, které přivádějí pacienty, a WhatsApp, který neruší při vyšetření

Ve veterinární ordinaci je kalendář celým podnikáním: očkování, odčervení, kontroly. Asistent ten kalendář hlídá, odpovídá na opakované dotazy a sestavuje nabídky, kterým majitelé rozumějí. **Klinická práce je vaše: nikdy diagnóza přes WhatsApp.**

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Služby a ceny: vyšetření, očkování, odčervení, kastrace, běžné operace, stříhání, hospitalizace, návštěvy doma.
- Ordinační hodiny, pohotovost (jestli ji držíte a kolik stojí; pokud ne, kam posíláte).
- Zdravotní plán, podle kterého postupujete (očkovací schéma podle druhu a věku; u psů povinné očkování proti vzteklině), kvůli připomínkám.
- Způsoby platby, splátky u operací, záloha.
- Pokyny po návštěvě, které opakujete nejčastěji (po operaci, antiparazitika, dieta).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Připomínky očkování a odčervení | `clientes-privado/seguimiento.csv` podle pacienta (jméno zvířete a majitele): `proximo_paso` = „očkování X“, `fecha_proximo`; ranní upozornění je vytáhne a zpráva odchází jako koncept |
| Termíny | Potvrzení den předem; stříhání s časem vyzvednutí |
| Po návštěvě | Prompt 1: jasné pokyny pro majitele, hned jak odejde |
| Nabídka operace nebo léčby | Prompt 2: po etapách, co je zahrnuto, plán plateb |
| Akutní stavy na WhatsAppu | Šablona: co dělat hned a kam jet; nikdy nediagnostikovat |
| Vzdělávací materiály | Prompt 3: jeden list na téma (nové štěně, starší zvíře, hárání, ohňostroje) |
| Platby | `cobros.csv` |
| Recenze a sítě | `plantillas/resenas.md`; `contenido-organico` s pacienty (se svolením majitele) |

## Hotové prompty

**1 · Pokyny po návštěvě**
> Napiš pokyny pro majitele po [kastraci / očkování / léčbě X] [druh, věk]: co dělat prvních 24 až 48 hodin, léky s časy [v hranatých závorkách, doplním je], čím krmit, co je normální, příznaky, se kterými hned volat, a telefonní číslo. Uklidňující tón, nejvýš 10 řádků, na WhatsApp.

**2 · Nabídka, které majitel rozumí**
> Sestav nabídku na [výkon] pro [druh, velikost, věk] s mými cenami: co je zahrnuto (předoperační vyšetření, narkóza, hospitalizace, léky, kontroly), co ne, kolik návštěv, plán plateb [z karty] a co se stane, když se během výkonu něco objeví. Srozumitelný jazyk, bez strašení a bez zlehčování. Jedna stránka.

**3 · Materiály pro majitele**
> Vysvětli [téma, například: jak připravit domov na štěně / péče o staršího psa / úpal / strach z ohňostrojů] pro majitele bez předchozích znalostí: 5 praktických rad, 3 časté chyby, varovné příznaky a kdy přijít. Jeden list, přátelský tón. Žádné pokyny k lékům.

**4 · Plán připomínek**
> Podle zdravotního schématu, které ti dávám [očkování a odčervení podle druhu a věku], sestav tabulku připomínek: co, kdy (týdny nebo měsíce po předchozím) a krátkou zprávu pro majitele ke každé. Nahraji ji do seguimiento.csv podle pacientů.

**5 · Návrat pacientů**
> Napiš dvě zprávy pro majitele, kteří nepřišli víc než 12 měsíců: jednu na roční prohlídku s očkováním, druhou pro toho, kdo nechal léčbu nedokončenou. Krátce, s náklonností ke zvířeti (použij jeho jméno), bez nátlaku, s nabídkou termínu.

## Typické zprávy

- **Termín:** „Dobrý den! Máme termín pro [jméno zvířete] v [den] v [čas]. Přiveďte ho prosím [nalačno / na vodítku / v přepravce]. Potvrdíte nám to?“
- **Připomínka očkování:** „Dobrý den, [jméno], [zvíře] má tento týden na řadě očkování [X]. Objednáme termín? Stojí [cena].“
- **Akutní stav na WhatsAppu:** „Pokud [zvíře] [vážný příznak], nečekejte: přivezte ho hned na [adresa] nebo jeďte na [nonstop veterinární pohotovost]. Přes zprávu ho posoudit nemohu. Cestou: [bezpečný obecný pokyn, například udržet ho v klidu a v teple].“
- **Stříhání:** „[Zvíře] je hotové, vyzvednout si ho můžete od [čas]. Stojí [cena], platba [způsoby].“
- **Po návštěvě:** „Posílám pokyny pro [zvíře]: [prompt 1]. Kdyby se vám cokoli nezdálo, napište mi.“

## Co se nikdy nedělá

- **Nikdy diagnóza ani léky přes WhatsApp nebo od asistenta.** Dávky, léčiva a léčba jsou vaše, při vyšetření.
- **Údaje majitelů jen v `clientes-privado/`.** Jméno zvířete se ve zprávách použít může; jméno a adresa majitele na sítích ne.
- Akutní stavy: bot je okamžitě předá (červený seznam v `whatsapp/flujos/` obsahuje „krvaci“, „nedycha“, „krece“, „otrava“, „srazilo auto“); odpovídá člověk.
- Propagace: žádné fotky pacientů bez svolení majitele, žádné sliby vyléčení, v souladu s pravidly Komory veterinárních lékařů.
- Recepty a potvrzení (očkování, pas pro zvíře na cesty) podepisujete vy; asistent připraví formát.

## Tento týden

Nahrajte do `seguimiento.csv` nadcházející očkování pacientů tohoto měsíce. Ranní upozornění vám každý den řekne, komu připomenout.
