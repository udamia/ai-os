---
name: contenido-organico
description: Vytváří příspěvky firmy na sociální sítě (obrázky k uložení, karusely, krátká videa, statusy na WhatsAppu) a nechá je ohodnotit někým, kdo je nedělal, pevnou laťkou se 3 filtry a 5 kritérii od 0 do 2; kus vyjde se 7 body a víc a bez nuly. Použij ho, když někdo řekne „udělej obsah na tento týden“, „karusel o X“, „obrázek k uložení“, „projde to laťkou?“, „ohodnoť tento kus“, „dnešní organický příspěvek“. Navrhuje; zveřejňuje majitel. Kvalita před četností.
---

# Organický obsah s laťkou

„Nechceme dělat obsah jen proto, abychom ho dělali, a ještě špatně.“ Každý týden se připraví, co má vyjít, a projde jen to, co dosáhne na laťku. Když není dobrý kus, ten den se nezveřejní nic a zapíše se důvod.

## Jak ho použít

- „udělej obsah na tento týden“ → tabulka z `plantillas/contenido-semanal.md` s celými texty, v `trabajos/contenido/semana-<fecha>.md`.
- „karusel / obrázek / video o X“ → jeden kus, ohodnocený.
- „ohodnoť tento kus“ → laťka, od `auditor-de-contenido`.
- „jak to dopadlo“ → měření (§6).

## O čem se nevyjednává

- Zveřejňuje majitel (nebo jeho nástroj na plánování), s hotovým kusem a texty. Tento Skill nezveřejňuje.
- Otázky zákazníků se používají jako nápady, nikdy se jménem, tváří nebo snímkem obrazovky toho, kdo psal.
- Jeden styl oslovení, ten z karty firmy.
- Nikdy cena, pokud ji karta neoznačuje jako „pevnou“ a majitel o to nepožádá.
- Nic, co profese zakazuje (lékařské, právní nebo finanční rady, jako by šlo o konzultaci): co se učí, má v případě potřeby své upozornění.
- Co je zveřejněné, se nepředělává, znovu nenahrává ani nemaže.
- Laťka se nikdy nesnižuje kvůli udržení tempa.

## Než začneš

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (na koho se mluví).
- Co už fungovalo: vlastní kusy s nejvíc uloženími nebo sdíleními (zeptej se majitele nebo si přečti `trabajos/contenido/registro.csv`), otázky, které se na WhatsAppu opakují (bez jmen), hotová práce ukázaná se svolením.
- Hodiny: čas, kdy je publikum online (na Instagramu Insights > Publikum). Pokud ho neznáš, mezi 19. a 22. hodinou.

## Týden krok za krokem

1. **Plán:** 3 kusy, které učí nebo ukazují, 1, který jemně prodává (služba s tlačítkem „napište mi“). Méně, pokud není dobrý materiál.
2. **Nápad s důkazem:** každý kus vychází z něčeho, co se stalo: opakovaná otázka, před a po, chyba, kterou člověk v oboru často vidí, změna tento měsíc (ceny, sezóna, předpis). Bez důkazu žádný kus.
3. **Scénář a texty** hlasem značky: text příspěvku, alternativní text ke každému obrázku (pro ty, kdo ho nevidí), nejvýš 5 hashtagů k tématu. Videa: šablona z `viralidad`, scénář z `guiones-y-copys`.
4. **Výroba:** jednotlivé obrázky a karusely v jednoduchém grafickém nástroji (asistent dá text na každý snímek a barevnou paletu); vlastní fotky před generovanými; když obrázek generuješ, zkontroluj ho před použitím v plné velikosti.
5. **Audit:** `auditor-de-contenido` ho ohodnotí laťkou níže, u každého kritéria jeden řádek důvodu. Kdo ho dělal, ho nikdy nehodnotí.
6. **Návrh:** co projde, s hodnocením, časem zveřejnění a texty k vložení. Co neprojde, se zapíše s důvodem a nevyjde.
7. **Zveřejnění:** majitel, v čas zveřejnění.

## Laťka kvality

**Filtry (když jeden neprojde, kus nevyjde, ani se 7 body):**
- **A · Originalita:** udělané námi pro tento účet. Nic cizího tak, jak to je (fotobanky nebo cizí klipy), žádné vodoznaky, nic zopakovaného z jiného účtu.
- **B · Vaše pravidla:** ta z části „O čem se nevyjednává“; co je udělané s AI, je přiznané; zdraví, peníze a právo s upozorněním; žádné údaje zákazníků.
- **C · Bez zkratek:** žádné „napiš do komentáře X a pošlu ti to“, „označ kamaráda“, soutěže (upřímná otázka je v pořádku). Nadpis, který splní, co slibuje. Žádná vymyšlená čísla: co se učí, je ověřené. „Odkaz v biu“ jen tehdy, když v biu odkaz je.

**Body od 0 do 2:**
- **Háček:** první snímek nebo první vteřina zastaví palec a dává smysl i sama o sobě. 0, když začíná logem nebo představováním.
- **Hodnota:** někdo z publika by si to uložil nebo poslal dál. 2, když učí něco konkrétního, co účet za posledních 14 dní neřekl.
- **Důkaz:** vychází z něčeho, co už fungovalo. Vlastní a čerstvé 2; zvenku 1; volný nápad 0.
- **Soulad:** mluví k publiku z karty firmy, se vzhledem účtu a s jemným krokem (sledovat, uložit, napsat). 0, když je to skrytá reklama.
- **Zpracování:** ostré, bez pravopisných chyb, text čitelný v telefonu, záběry videa nejvýš 2 s, vyrovnaný zvuk.

**Vyjde, když projde 3 filtry a má 7 bodů a víc, bez nuly.** Se 7 nebo 8 vyjde; s 9 nebo 10 je formát kandidátem na zopakování.

## Auditor (základní prompt pro subagenta)

> Jsi auditor obsahu pro [značka]. Tento kus jsi nedělal. Podle „Laťky kvality“ v `.claude/skills/contenido-organico/SKILL.md`: (1) řekni, jestli projde každým filtrem A, B a C, s důvodem na jeden řádek; (2) ohodnoť Háček, Hodnotu, Důkaz, Soulad a Zpracování od 0 do 2, každé jedním řádkem; (3) součet, verdikt (vyjde / nevyjde) a konkrétní oprava, která by ho zvedla. Bez změkčování: když má kritérium 0, má 0.

Výstup: `kus · filtry A/B/C · Há/Ho/Dů/So/Zp · součet · verdikt · oprava`. Ukládá se do `trabajos/contenido/registro.csv` (datum, síť, formát, téma, hodnocení, vyšlo ano/ne, výsledek po 72 h).

## Tempo

- Nejvýš 1 kus denně na účet. Začátek: 3 týdně.
- Dva týdny nahoru a dva dolů: pokud 2 týdny po sobě polovina a víc zveřejněného překonala váš medián, přejděte na denní tempo; pokud 2 týdny po sobě zůstalo pod ním, snižte na 2 týdně.
- **Dobití:** dva týdny, kdy nic neprojde laťkou → jeden týden bez výroby: jen se dívat, co funguje (u vás i u účtů, které obdivujete), a sbírat materiál.

## Co patří do kterého typu

- **Obrázek k uložení:** mapa, seznam, vzorec; 1080×1350; nadpis nahoře, 5 až 7 položek, malé logo.
- **Karusel:** 5 až 10 snímků 4:5; první je háček, poslední jemný krok.
- **Krátké video:** 15 až 45 s, šablona z `viralidad`, vždycky s titulky.
- **Statusy na WhatsAppu:** nejlevnější formát a ten, který zákazníci vidí nejčastěji: fotka práce, zodpovězená častá otázka, mimořádná otevírací doba.

## Měření

- Snímky metrik po 24 h a 72 h. Rozhoduje ten po 72 h.
- Vaše laťka je medián vašich kusů z předchozího měsíce, zmrazený 1. den.
- Fotky a karusely vyhrávají, když překonají medián ve 2 ze 4: sdílení na dosah, uložení na dosah, návštěvy profilu, získaní sledující. Videa ve 2 ze 3: sdílení, uložení, průměrná doba sledování.
- Formát, který vyhraje třikrát, se stane vaší vlastní šablonou. Ten, který třikrát po sobě prohraje, se archivuje.
- Každý měsíc, při 10 kusech a víc, přenastavte: pokud si sedmičky vedou stejně jako devítky, změňte váhu kritéria, které nic nepředpovídá.
