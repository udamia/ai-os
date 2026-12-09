---
name: quiz-funnel
description: Sestaví prodejní kvíz (15 až 25 obrazovek, které diagnostikují a končí vaší nabídkou) nebo kvalifikační kvíz (8 až 12 otázek a potom stránka), se scénářem obrazovek, obrázky, sladěnou nabídkou a měřením po fázích. Použij ho, když někdo řekne „udělej kvíz“, „test na moji stránku“, „převeď to na kvíz“, „kde lidi v kvízu odpadávají“, „změř kvíz“. Nejdřív ověřit jednoduchou stránkou; kvíz násobí, nezachraňuje.
---

# Kvízový funnel

Kvíz prodává lépe než stránka, když se problém zákazníka „dá diagnostikovat“ (jaký máte typ pleti?, co vás s počítačem brzdí?, který tarif se vám hodí?), produkt se vysvětlí uvnitř kvízu a cena je nízká. Pokud tyhle tři věci neplatí, je to stránka s otázkami a lepší volbou je `landing-de-venta`.

## Dvě architektury

| Metoda | Kdy | Obrazovky |
|---|---|---|
| **1 · Kvíz prodává** | Vysvětlí se uvnitř kvízu a cena je nízká | 15 až 25, rovnou k nabídce a tlačítku platby nebo WhatsAppu |
| **2 · Kvíz kvalifikuje** | Služba na míru, vysoká cena, je potřeba rozhovor | 8 až 12 otázek a potom stránka nebo WhatsApp s výsledkem |

Výchozí: 1, pokud prodáváte něco digitálního nebo standardního; 2, pokud prodáváte odbornou službu.

## Zastávky

| 🛑 | Co se schvaluje | Co se posílá |
|---|---|---|
| Q0 💲 | Brief nabídky: co, komu, cena, co se NEslibuje, hlas | Brief ve zprávě (`brief-angulo-oferta`) |
| Q1 | Úhel, s hlasem zákazníka a rozborem kvízu, který ve vašem oboru už funguje | 5 řádků a soubor |
| Q2 | Scénář obrazovek, jako text | `trabajos/<quiz>/guion.md` |
| Q3 | Obrazovky viděné v šířce telefonu, po pohybech | Snímky obrazovky nebo PDF |
| Q4 | Obrázky k možnostem: jeden jako vzorek, potom všechny | Obrázek a přehledový list |
| Q5 💲 | Nabídka sladěná s platbou: názvy, bonusy, záruka a cena stejné v kvízu i v pokladně | Krátká tabulka |
| Q6 | Zkouška od začátku do konce | Zpráva s 🟢 a 🔴 |
| Q7 | Zveřejnit | S výslovným pokynem |

## Sedm pohybů scénáře (rozhoduje pořadí, ne počet obrazovek)

1. **Vstup:** slib z reklamy zopakovaný na obrazovce 1 („Zjistěte za 2 minuty, který…“). Tlačítko „Začít“.
2. **Segmentace:** 1 až 3 otázky na to, kdo jsou (věk, situace, profese). Jedna myšlenková otázka na obrazovku, nejvýš 6 možností, každá možnost se samostatným obrázkem.
3. **Bolesti:** 3 až 5 otázek na to, co se jim děje. Po každých třech krátká obrazovka úlevy („Nebojte se: 70 % lidí, kteří odpovídají takhle, je na tom stejně, a řešení existuje“). Nikdy nic lékařského ani osobního netvrdit jako skutečnou diagnózu.
4. **Touha:** 1 nebo 2 otázky na to, kam se chtějí dostat.
5. **Autorita a důkaz:** jen s ověřitelnými kvalifikacemi a skutečnými referencemi se svolením. Bez nich se to vynechá.
6. **Načítání a diagnóza:** obrazovka „dáváme dohromady vaše odpovědi“ (nikdy „analyzujeme“: není to klinický rozbor) a výsledek s vlastním názvem („Váš profil: pořádný člověk, který se zasekává na technice“), vysvětlený jako výsledek jejich odpovědí.
7. **Nabídka:** co zahrnuje, pro jaký profil, cena načtená z vaší pokladny (ne napsaná ručně), záruka, jedno tlačítko.

Texty: jediný, skutečný údaj sociálního důkazu; žádná emoji u autority, diagnózy a ceny; jeden styl oslovení; rod podle odpovědi, protože čeština ho vyžaduje („připravená / připravený“).

## Technická stránka (díky čemu to funguje)

- Každá obrazovka s jediným tlačítkem dopředu. Dva způsoby, jak jít dál, způsobí přeskakování obrazovek.
- Odpovědi se ukládají v relaci prohlížeče a výsledek se počítá z nich, ne náhodně.
- **Cena se načítá z platební stránky**, nepíše se do kvízu: tak se mění jen na jednom místě.
- Parametry reklamy (odkud přišli) se předávají až na poslední tlačítko: bez toho nevíte, která reklama prodala.
- Obrázky k možnostem: samostatné fotky bez textu a bez rozhraní, nahrané tam, kde kvíz běží, nikdy odkazované z jiného webu.
- Pokud ho stavíte v nástroji na kvízy (je jich víc bez programování), řiďte se jeho editorem; pokud ho asistent staví v HTML, jeden soubor na obrazovku a automatický test, který projde každou cestu.

## Q6 · Zkouška před zveřejněním

- Projděte celý kvíz po 3 různých cestách v telefonu: žádné chyby, žádná mrtvá tlačítka, výsledek se mění s odpověďmi.
- Obrazovka s cenou: správné číslo a v měně dané země; se jménem s háčky, čárkami a uvozovkami v polích; návrat zpět a obnovení stránky nic nerozbije.
- Skutečný zkušební nákup nebo odeslání od začátku do konce (vlastní kartou nebo se slevovým kódem na 100 %).

## Měřit a vylepšovat (to, co skoro nikdo nedělá)

| Fáze | Orientační cíl |
|---|---|
| Přijde → začne | ≥ 60 % |
| Dokončí kvíz | ≥ 50 % |
| Nechá e-mail (pokud se o něj žádá) | ≥ 40 % z těch, kdo dokončí |
| Výsledek → tlačítko platby | ≥ 25 % |
| Platba → nákup | ≥ 10 % |

Pravidla rozhodování, v pořadí: optimalizovat prodeje na návštěvu, ne dokončení · odpad na obrazovce 1 → přepsat obrazovku 1 · odpad uprostřed → ta otázka není potřeba · vysoké dokončení a nízké prodeje → diagnóza a nabídka · od e-mailu k nákupu pod 3 % → nabídka, ne návštěvnost. **Jedna proměnná na test**, zapsaná v `trabajos/<quiz>/pruebas.csv` (datum, co A, co B, metrika, výsledek, rozhodnutí). Než na cokoli sáhnete, počkejte 2 nebo 3 dny návštěvnosti.
