---
name: profesion-arquitecto
description: Každodenní práce architekta, ateliéru nebo stavební firmy s asistentem. Technické zprávy, výkazy výměr a rozpočty podle profesí, stavební předpisy s citovaným ustanovením, nepříjemný e-mail ze stavby (vícepráce, zpoždění), od první schůzky k nabídce honoráře, sledování stavby, každý projekt proměněný v obsah. Zapíná ho empezar, když je profesí architekt nebo stavebnictví. Technická odpovědnost je vaše.
---

# Architektura a stavebnictví: méně času nad zprávami a e-maily ze stavby, víc času na navrhování

Asistent exceluje v té části, kterou vás nikdo nenaučil mít rád: technické zprávy, rozpočty, předpisy a nepříjemná komunikace ze stavby. Dáte mu technické údaje a on vám vrátí dokument připravený k doladění.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Co děláte (projekty, technický dozor, realizace, rekonstrukce, interiéry) a v jakém rozsahu.
- Jak účtujete (procento z ceny stavby, za m², po fázích, hodinově) a co každá fáze zahrnuje.
- Stavební předpisy a územní plán vaší obce (nahrávají se do `referencias/`, aby asistent citoval ustanovení).
- Vaše šablony: nejlepší technická zpráva, struktura výkazu výměr, nabídka honoráře (anonymizované, do `referencias/`).
- Situace na stavbě, které se vám nejhůř sdělují (vícepráce, zpoždění, změny od klienta).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Technická zpráva | Prompt 1, s vaší šablonou jako vzorem |
| Výkaz výměr a rozpočet | Prompt 2: celá struktura podle profesí s jednotkami; množství a ceny doplníte vy |
| Stavební předpisy | Prompt 3: s číslem ustanovení a stranou, abyste to ověřili během vteřin |
| Nepříjemný e-mail | Prompt 4: profesionální, empatický a pevný, s krátkou verzí na WhatsApp |
| Nový klient | Prompt 5: ze zápisu ze schůzky nabídka s „co není zahrnuto“ |
| Sledování stavby | Týdenní zpráva klientovi: postup, další kroky, rozhodnutí, která od něj potřebujete, jako koncept |
| Platby po fázích | `cobros.csv` s každou fakturací nebo fází |
| Obsah | Prompt 6: každý dokončený projekt, měsíc příspěvků (`contenido-organico`) |

## Hotové prompty

**1 · Profesionální technická zpráva**
> Napiš technickou zprávu k [projekt, například: rodinný dům o dvou podlažích, 180 m²]. Technické údaje: [umístění, dispozice, konstrukční systém, povrchy, technické zařízení, koncepce návrhu]. Odborný a profesionální, ale srozumitelný tón, vhodný pro [stavební úřad / klienta / soutěž]. Struktura: umístění na pozemku, koncepce, materiály, technické zařízení. Nevymýšlej si technické údaje: co chybí, nech [v hranatých závorkách]. Jako vzor stylu použij tuto moji zprávu: [vložte]

**2 · Výkaz výměr a rozpočet podle profesí**
> Dej mi strukturu výkazu výměr a rozpočtu podle profesí pro [typ stavby, například: přístavbu 60 m² s koupelnou a kuchyní]. Zahrň všechny typické profese a položky s jednotkou (m², m³, bm, ks, kpl). Množství nech [v hranatých závorkách]. Tabulka na každou profesi, s mezisoučty a položkou rezervy. Na konci: na které položky se u tohoto typu stavby obvykle zapomíná?

Už jen ten poslední seznam se vyplatí.

**3 · Předpisy s citovaným ustanovením**
> Nahrávám územní plán a regulativy pro [obec]. Pro pozemek [rozměry] v ploše [funkční využití] mi řekni: koeficient zastavění a zeleně, maximální výšku, předepsané odstupy, přípustné využití a požadavky na parkování. Každou odpověď s číslem ustanovení a stranou, kde je.

Citovat ustanovení je nevyjednatelné: dovolí vám ověřit to během vteřin a kryje vás před úřadem.

**4 · Nepříjemný e-mail ze stavby**
> Napiš e-mail [klientovi / zhotoviteli] o [situace, například: nečekané vícepráci kvůli zesílení konstrukce]. Kontext: [co se stalo, částky, termíny]. Cíl: [co potřebuji, aby se stalo]. Profesionální a empatický, ale pevný tón: bez přehnaného omlouvání a bez pochyb o dalších krocích. Dej mi i krátkou verzi na WhatsApp.

**5 · Od schůzky k nabídce**
> Tohle jsou moje poznámky ze schůzky s možným klientem: [vložte]. Sestav nabídku projekčních služeb: 1) co klient potřebuje, jeho slovy, 2) rozsah po fázích, 3) co je zahrnuto a co ne, 4) honorář a platební podmínky [z karty nebo v hranatých závorkách]. Vřelý profesionální tón, jedna stránka.

Bod „co není zahrnuto“ vám ušetří 80 % budoucích sporů.

**6 · Váš projekt jako obsah**
> Dokončil jsem tento projekt: [krátký popis, výzvy, řešení, materiály]. Dej mi 3 příspěvky na Instagram: 1) příběh projektu (problém → řešení), 2) technický detail vysvětlený jednoduše, 3) před a po s důrazem na klienta. Každý s úvodním háčkem, 5 až 8 řádky textu a hashtagy z oboru. Bez cen.

**7 · Týdenní zpráva ze stavby**
> Z těchto poznámek z týdne [vložte] sestav zprávu pro klienta: postup podle profesí (v %), co se udělalo, co přijde dál, rozhodnutí, která od něj potřebuji, s termínem, a navržené fotky. Srozumitelný tón, bez zbytečného žargonu, jedna stránka.

## Typické zprávy

- **Nový dotaz:** „Děkuji, že jste napsal. Abych vám mohl poradit, potřebuji vědět: [co chcete dělat, kde, přibližnou plochu, jestli máte výkresy, termín a odhadovaný rozpočet]. Pak se můžeme domluvit na prohlídce nebo schůzce.“
- **Prohlídka:** „Potvrzuji prohlídku v [den] v [čas] na adrese [adresa]. Pokud máte výkresy nebo fotky, pošlete mi je prosím předem.“
- **Vícepráce (WhatsApp):** „[jméno], objevilo se [situace], které v rozpočtu nebylo. Znamená to [částka a dny]. Podrobnosti posílám e-mailem; potřebuji vaše OK do [datum], aby se stavba nezastavila.“
- **Fakturace fáze:** „Posílám fakturu za fázi [n] na [částka], s podrobnostmi o postupu. Splatnost je [datum].“

## Co se nikdy nedělá

- **Nenechte ho vymýšlet technické údaje:** dejte mu rozměry, materiály a konstrukční systém, nebo ho požádejte, ať nechá hranaté závorky.
- **Nikdy nepoužívejte předpisy, které si „pamatuje“:** vždycky platný územní plán a předpisy vaší obce nahrané jako soubor a citace ověřená.
- Statické výpočty a výpočty technického zařízení patří autorizovaným odborníkům: asistent nenahrazuje výpočet ani nepodepisuje výkres.
- Nepříjemné e-maily se před odesláním čtou dvakrát: asistent píše koncept, konečný tón se svým klientem nastavujete vy.
- Žádné fotky projektů klientů na sociálních sítích bez jejich svolení.

## Tento týden

Každý textový dokument v ateliéru (technická zpráva, e-mail ze stavby, nabídka) začíná u asistenta. Vy kreslíte a rozhodujete; on píše první verzi.
