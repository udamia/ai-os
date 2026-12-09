---
name: viralidad
description: Najde virální videa na dané téma, rozebere je (háček od 0 do 2 vteřin, struktura, tempo, text na obrazovce, zvuk, konec a proč se chytila) a sestaví repliku záběr po záběru s vaším vlastním materiálem, ke zveřejnění bez placení. Použij ho, když někdo řekne „ať je to virální“, „najdi virální videa o X“, „jaký formát teď funguje“, „proč se tohle chytilo“, „rozeber tohle video“, „zopakuj tohle virální video“, a před každým videem na sociální sítě. Potom změří, co se zveřejnilo, a naučené se vrátí do seznamu vzorců.
---

# Virálnost: radar, rozbor a replika

**Video se nestane virálním kvůli tématu: stane se virálním, protože lidi přiměje něco udělat** (dívat se do konce, pustit si ho znovu, uložit si ho, poslat ho někomu, okomentovat ho). Tento Skill najde ta, kterým se to ve vašem tématu povedlo, rozebere je, aby pochopil proč, a postaví to vaše se stejnou šablonou a vaším materiálem. Cizí video se nikdy nekopíruje: kopíruje se struktura.

## 1 · Požadavek

| Požádají | Uděláš |
|---|---|
| „najdi virální videa o X“, „jaký formát teď funguje“ | Radar (§2), listy (§3) a vzorce (§4) |
| odkaz a „proč se to chytilo“, „rozeber to“ | Rozbor toho videa (§3) |
| „ať je to virální“, „zopakuj tohle“ | Replika záběr po záběru (§5) |
| „jak dopadlo, co jsme zveřejnili“ | Měření (§6) |
| jakékoli nové video na sítě | Nejdřív šablona: virální video s listem. Bez šablony žádná výroba |

Než začneš, do `trabajos/virales/<fecha>-<tema>/00-pedido.md`: účet, kam se bude zveřejňovat, téma a jazyky (váš plus angličtina; formáty bez hlasu cestují), k čemu (organicky, reklama), období (posledních 12 měsíců; co je starší, je „klasika“: šablona, ne trend).

## 2 · Radar: hledání virálních videí

**Zlaté pravidlo: řadit podle toho, kolikrát video překonalo medián účtu, ne podle zhlédnutí.** Video se 400 000 zhlédnutími na účtu, který má obvykle 20 000 (dvacetkrát víc), řekne víc než video se 2 miliony na účtu, který má 2 miliony vždycky. Tak se najdou virální videa lidí, kteří učí do kamery, a která se v celkovém žebříčku ztrácejí.

**Co se počítá jako virální:** 10násobek mediánu účtu a víc, za posledních 12 měsíců (od 5 do 10 „na vzestupu“). V obrovských oborech se laťka zvedá na 1 milion; v malých platí pravidlo desetinásobku.

**Jak hledat bez programování:**
- **YouTube Shorts:** do vyhledávání téma + „pro začátečníky“, „chyby“, „proč“, „před a po“, „pov“ (zkuste i anglicky: „for beginners“, „mistakes“); filtr „nejsledovanější“ za tento rok. Potom otevřete každý kanál, který se objeví dvakrát, a podívejte se na jeho záložku Shorts: tam je medián vidět od oka a ta, která ho výrazně překonala.
- **Instagram Reels:** účty k tématu, které se už objevily na YouTube nebo TikToku (skoro všichni publikují na všech třech). Na profilu reels s ikonou nejvíc zhlédnutí.
- **TikTok:** vyhledejte téma a filtrujte „nejvíc lajků“ za poslední měsíc; podívejte se na profily.
- **Hashtagy techniky** fungují lépe než hashtagy země („#prořez“ víc než „#zahradacesko“). Zkuste i jiné jazyky: formáty bez hlasu cestují.
- **Pokud máte nástroje:** `yt-dlp` stahuje metadata a veřejná videa (požádejte asistenta, ať ho nainstaluje a použije); nikdy s osobním účtem ani přihlášením.

Během radaru se z vlastního účtu nikdy nic nekomentuje, nezveřejňuje ani nestahuje. Co se stáhne, jde do `ref/` a **slouží jen k rozboru: nikdy se znovu nenahrává**.

## 3 · Rozbor: list ke každému virálnímu videu

1. Podívej se na něj třikrát: jednou celé, jednou bez zvuku, jednou záběr po záběru v prvních 3 vteřinách.
2. Přepiš ho (`transcribir-video`), pokud má hlas; pokud ne, text se čte ze záběrů.
3. List v `informe.md`, seskupený podle formátu:

```
### <n> · <účet> · „<název>“
- Odkaz · platforma · datum · jazyk · sledující
- Zhlédnutí · kolikrát medián · lajky · komentáře (uložení a sdílení, pokud jsou vidět)
- Délka · počet záběrů (jeden každých X s)
- Formát: <ze seznamu níže>
- Háček 0-2 s: co je vidět · text na obrazovce „…“ · řečené „…“
- Struktura: 1 … (0-2 s) · 2 … · 3 … (s vteřinami)
- Text na obrazovce: pevný titulek, titulky (kolik slov najednou, barva, pozice)
- Zvuk: hlas (kdo, tón), hudba, skutečný zvuk
- Konec: pointa a výzva (otázka, „napiš do komentáře X“, sledovat)
- Proč se chytilo: jeden řádek
- Osy: kterého zkreslení se dotýká · jaká emoce · co říká a jak · co předává · jaké chování spouští (sledování do konce, opakované pouštění, uložení, sdílení, komentář)
- K zopakování: struktura, tempo, typ háčku, zvuk
- Ne k zopakování: jejich materiál, jejich hudba, jejich text, cokoli nepravdivého
```

**Formáty ke třídění:** člověk, který učí do kamery · učitel s příběhem a ponaučením · selfie s názorem · odpověď na komentář · vypravěč zajímavostí · detektiv nebo záchrana · před a po · proces s odhalením · krok za krokem se štítky · ruce bez hlasu (ASMR) · krátká smyčka · POV · časosběr · kola („začátečník vs. veterán“) · seznam nebo top N · karusel triků · jeden snímek s faktem · mikrodrama · rozdělená obrazovka · návod na obrazovce · zvláštní zpráva.

**Vyřazené (a říct proč):** obsah dělaný AI, který ukazuje něco nemožného jako skutečné, obsah, který učí něco, co váš obor nedoporučuje, obsah mimo téma, memy.

## 4 · Vzorce (živý seznam)

Ty, které se opakují ve virálních videích skoro u jakéhokoli tématu. Každý se označuje „viděno jinde“, dokud ho nepotvrdí některé z vašich.

- **Výsledek v záběru 0:** hotová věc se ukáže dřív, než se cokoli vysvětlí; video je „jak se k tomu došlo“.
- **Skutečný důvod něčeho, co vidí každý:** „proč to japonští zahradníci dělají takhle?“.
- **90 % to dělá špatně:** s chybou na očích, aniž by se někdo zesměšňoval.
- **Kola:** začátečník vs. odborník, 3 úrovně, před a po ve 3 fázích.
- **Červená šipka v první vteřině:** ukazuje na detail, na který se lidé mají podívat.
- **Řemeslo dělané dobře, i když se nikdo nedívá:** ruce, nářadí, ticho, uspokojení.
- **Detektiv s opravou:** něco je špatně, najde se příčina a opraví se to před kamerou.
- **Otázka, na kterou video odpoví brzy** (ne až na konci: lidé odcházejí).
- **Věta stvořená ke sdílení:** končí něčím, co by někdo poslal dál („pošlete to kamarádce, která přelévá květiny“).
- **Emotivní obsah se skutečným příběhem nebo řemeslem funguje; volný koncept ne.**
- **Obsah dělaný AI:** pokud jde o postavu, řekněte to (štítek AI na platformě); realismus s nedokonalými detaily; přirozený hlas, nikdy robotický.

Co skoro nikdy nefunguje: začít logem nebo představováním, „přestaň scrollovat“, mluvit 10 vteřin, než se něco ukáže, hlasitá hudba pod dlouhým textem.

## 5 · Replika záběr po záběru

1. **Vyber šablonu,** která má list, stejného formátu a nejlépe stejného tématu. Řekni kterou a proč.
2. **Tabulka záběr po záběru:** vteřina · co je vidět v šabloně · co je vidět ve vašem (s vaším materiálem) · text na obrazovce · co se říká · zvuk. Stejná délka každého záběru, stejné tempo střihu.
3. **Váš materiál:** vlastní fotky a videa vaší práce a vašeho místa; skutečné snímky obrazovky, pokud něco učíte na obrazovce; vygenerované obrázky, jen pokud jsou zjevně ilustrační a řeknete to. Žádné obecné obrázky z fotobanky: je to poznat.
4. **Scénář přes `guiones-y-copys`** (jeden styl oslovení, žádná cena, nic vymyšleného).
5. **Titulky** vždycky (většina lidí se dívá bez zvuku), nad spodní třetinou, 3 až 5 slov najednou.
6. **Před zveřejněním:** `auditor-de-contenido` ho ohodnotí laťkou z `contenido-organico`. Vyjde jen tehdy, když na ni dosáhne.
7. Zveřejňuje majitel (nebo nástroj na plánování, který používá), nikdy tento Skill.

## 6 · Měření

- Po 24 h a 72 h: zhlédnutí, kolikrát medián **vašeho** účtu, % lidí, kteří ho dosledovali do konce, uložení, sdílení, komentáře. Rozhoduje to po 72 h.
- **Laťka je váš vlastní medián** z předchozího měsíce, ne čísla šablony.
- Co dosáhlo trojnásobku mediánu, se stane vaší vlastní šablonou; co zůstalo pod 0,5, se zapíše s pravděpodobným důvodem a stejně se neopakuje.
- Každé měření se vrací do §4: potvrzený vzorec se označí ✅ s údaji.

## Pravidla

- Nikdy znovu nenahrávat ani nestříhat cizí video. Kopíruje se formát, nikdy materiál, hudba chráněná autorským právem ani text.
- Nic, co učí něco, co vaše profese nedoporučuje, a žádné sliby zdraví nebo peněz.
- Žádná jména ani tváře zákazníků bez svolení.
- Cokoli vygenerovaného AI se přizná.
