---
name: landing-de-venta
description: Za jedno odpoledne postaví, opraví nebo přeloží prodejní stránku firmy, z karty a šablony v landing/. Použij ho, když někdo řekne „postav mi prodejní stránku“, „udělej mi landing“, „chci stránku na prodej X“, „změň [něco] na landingu“, „přelož landing do [jazyk]“, „předělej stránku“. Napíše trabajos/landing/index.html, zkontroluje ho přes herramientas/revisar_landing.py a revisor-de-landing a vysvětlí, jak ho zveřejnit (landing/publicar.md). Sám nezveřejňuje.
---

# Prodejní stránka

Přečti si `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` a `contexto/negocio.md`. Pokud má karta [hranaté závorky] u cen nebo otevírací doby, požádej o ty údaje dřív, než začneš psát.

## 3 pravidla, o kterých se nevyjednává

1. **Nic vymyšleného:** žádné reference, žádná čísla („500+ zákazníků“), žádná loga, žádná naléhavost. Když skutečný údaj není, sekce se upraví nebo skryje (`clase_testimonios` = `oculto`).
2. **Ceny jen z karty.** „Orientační“ ceny jdou jako „od“ nebo „nezávazná nabídka zdarma“.
3. **Jedna výzva k akci,** opakovaná: tlačítko WhatsApp (`https://wa.me/<číslo>?text=<předvyplněná zpráva>`), nahoře, uprostřed, v nabídce, v závěru a plovoucí. Text tlačítka říká, co se stane po kliknutí: „Chci nabídku přes WhatsApp“, ne „Odeslat“.

## Krok 1 · 5 otázek (jedna po druhé)

1. Na koho mluvíte? (jeden konkrétní člověk: „majitelé malých obchodů, kterým se hromadí papíry“)
2. Jaký problém mu řešíte, slovy, která ten člověk používá, když vám volá?
3. Jaká je hlavní služba, kterou chcete touto stránkou prodávat? (jedna; ostatní jdou do častých dotazů)
4. Jaké máte důkazy? (roky, skutečný počet zákazníků nebo zakázek, reference se svolením, fotky prací)
5. Jakou záruku nebo závazek dáváte? (z karty: vrácení peněz, oprava zdarma, „když nebudete spokojeni…“)

Zbytek je z karty: název, město, otevírací doba, ceny, způsoby platby, časté dotazy, WhatsApp, e-mail, tón.

## Krok 2 · Napiš stránku

Zkopíruj `landing/plantilla.html` do `trabajos/landing/index.html` a nahraď **všechna** `{{campos}}`. Vodítko po blocích:

| Blok | Co tam patří | Pravidlo |
|---|---|---|
| B1 Slib | `titulo_promesa`: konkrétní výsledek + pro koho + jak nebo jak rychle („Účetnictví v pořádku, aniž byste na něj museli myslet“). `subtitulo`: jedna upřesňující věta. `etiqueta_arriba`: profese a oblast | Žádná prázdná přídavná jména („nejlepší“). Musí dávat smysl za 3 vteřiny |
| B2 Problém | 2 krátké odstavce se slovy z otázky 2. Popsané obecně, nikdy s tvrzením o čtenáři | Nestrašit: popisovat, ne vyhrožovat |
| B3 Řešení | 3 kroky: co udělá zákazník, co uděláte vy, co dostane | Jednoduchá slovesa |
| B4 Důkazy | 3 **skutečná** čísla (roky, zakázky, oblast) a nejvýš 3 reference s křestním jménem a oborem, **se svolením**. Když nejsou, `clase_testimonios` = `oculto` a `nota_prueba` = „Naše první reference brzy přibudou“ | Nikdy vymyšlené |
| B5 Nabídka | Hlavní služba se 4 věcmi, které zahrnuje; `precio_texto` z karty („Od X Kč“, „Nezávazná nabídka zdarma“); `condiciones_precio` (záloha, platnost) | Co nezahrnuje, jde do častých dotazů |
| B6 Záruka | Ta z otázky 5, na 2 řádky | Jen pokud se opravdu dodržuje |
| B7 O mně | Kdo jste, roky, proč to děláte, v první osobě, 4 řádky | Žádný vymyšlený diplom |
| B8 Dotazy | Těch 5 z karty | Přesně tak, jak na ně odpovídáte |
| B9 Závěr | Zopakuje slib jinými slovy + tlačítko + otevírací doba a oblast | |
| Barvy | `color_marca` a `color_marca_oscuro`: když značka nemá barvy, střídmá modrá nebo zelená (`#1f5fbf` / `#174a94`) | U profesionální služby nikdy křiklavá červená |
| `link_whatsapp` | `https://wa.me/420XXXXXXXXX?text=Dobr%C3%BD%20den%2C%20vid%C4%9Bl%20jsem%20va%C5%A1i%20str%C3%A1nku%20a%20m%C3%A1m%20dotaz%20na%20[služba]` (číslo z karty, jen číslice s předvolbou země; text zakódovaný pro URL) | Předvyplněný text vám řekne, že přišli ze stránky |
| `pie_legal` | Jméno nebo název, sídlo a IČO (podnikatel je na webu uvádí), případně zápis v rejstříku | Bez cookies není potřeba žádná lišta |

Styl oslovení: ten z karty, **jen jeden na celé stránce.** V češtině pro publikum 40 až 60 let skoro vždycky vykání („Napište nám“, „vaše účetnictví“), a to od nadpisu až po text tlačítka.

## Krok 3 · Podívat se a opravit

1. Spusť `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Opravuj, dokud nenapíše PROŠLO.
2. Ukaž majiteli text každého bloku, očíslovaný B1 až B9 (ne HTML). Pokud umíš stránku zachytit v šířce telefonu (390 px), tím lépe: jeden obrázek na blok.
3. Připomínky přicházejí podle čísla („B2 kratší“). Zapracuj je, spusť kontrolu znovu a ukaž jen to, co se změnilo.

## Krok 4 · Kontrolor, který ji nepsal

Před zveřejněním spusť subagenta `revisor-de-landing` s HTML, kartou a seznamem kritérií z `evaluar-landing`. Zveřejňuje se jen s **PROŠLO**. Když napíše NEPROŠLO, oprav to a spusť celou kontrolu znovu.

## Krok 5 · Zveřejnění

Vysvětli ve 4 řádcích variantu 1 z `landing/publicar.md` (Netlify Drop), nebo variantu 2, pokud už GitHub používá. **Zveřejnění je práce majitele** (přetáhne složku), ledaže tě s výslovným OK požádá, abys udělal commit do jeho repozitáře na GitHub Pages.

## Změny a překlady

- „Změň X“ → uprav jen to, spusť kontrolu a řekni mu, ať složku přetáhne znovu. Předchozí verzi ulož do `archivo/landing-RRRR-MM-DD.html`.
- „Přelož ji do [jazyk]“ → zkopíruj do `trabajos/landing/<idioma>/index.html`, přelož **všechno** (i `<title>`, předvyplněný text pro WhatsApp a otázky), přizpůsob měnu a obraty a výsledek pošli přes `traductor-nativo`. Žádné slovo z původního jazyka nesmí zůstat vidět.
- „Proč mi nikdo nepíše?“ → než stránku předěláš, ověř, jestli úzké hrdlo není jinde: chodí lidé (návštěvy)? Je nabídka jasná? Odpovídá cena trhu? Měnit stránku bez údajů je ztracený čas. Navrhni vždycky jen jednu věc k otestování.

## Co nedělá

- Nevymýšlí si sociální důkaz ani naléhavost. Nepoužívá ceny mimo kartu. Sám nezveřejňuje. Nepřidává pixely ani analytiku, pokud o to nikdo nepožádá.
