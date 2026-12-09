---
name: profesion-medico
description: Každodenní práce lékaře, fyzioterapeuta nebo jiného zdravotníka s asistentem, jen na administrativu a komunikaci. Poznámky do strukturované zprávy, materiály pro pacienty, shrnuté odborné články, dokumenty ordinace, šablony zpráv (termíny, kontroly, přesměrování dotazů z WhatsAppu), kazuistiky. Zapíná ho empezar, když je profesí lékař nebo zdravotník. Nikdy diagnóza ani rozhodování o léčbě.
---

# Zdravotnictví: méně času psaním, víc času s pacientem

Dvě absolutní pravidla: **nikdy údaje, které identifikují pacienta, a nikdy jako diagnostický nástroj.** S tímhle jasně daným jsou úspory u zpráv, materiálů pro pacienty, odborných článků a provozu ordinace obrovské.

## Co potřebuji vědět o vašem podnikání (ptá se `empezar`)

- Obor, kde pacienty přijímáte (vlastní ordinace, klinika, návštěvy doma, online) a se kterými zdravotními pojišťovnami máte smlouvu, nebo jen samoplátci.
- Co vysvětlujete desetkrát denně (příprava, péče, pokyny): to budou vaše první letáky.
- Formát vašich zpráv a záznamů (SOAP nebo jiný) a anonymizovaná šablona.
- Jak se dnes objednává a potvrzuje termín a kolik termínů propadne, protože se nepotvrdily.
- Na co se vás ptají na WhatsAppu a co by se tam odpovídat nemělo (diagnóza, recepty, výsledky).

## Každodenní práce

| Úkol | Jak to asistent dělá |
|---|---|
| Poznámky z dne | Prompt 1: z volných poznámek (bez identifikátorů) zpráva ve vašem formátu, nic, co tam není, nepřidá |
| Co vysvětlujete pořád | Prompt 2: leták k vytištění a krátká verze na WhatsApp |
| Termíny | Zprávy s připomínkou, potvrzením a přeobjednáním v `whatsapp/mis-respuestas.md`; ranní upozornění přinese ty dnešní, pokud máte připojený kalendář |
| Žádosti o diagnózu přes WhatsApp | Šablona 3 z promptu 5: pevná v hranici, vlídná ve formě |
| Odborná literatura | Prompt 3: článek shrnutý s metodikou, omezeními a tím, co z něj plyne (a co ne) |
| Dokumenty ordinace | Prompt 4: dopisy pojišťovnám, šablony informovaných souhlasů, potvrzení, s [hranatými závorkami] a s tím, co ověřit u své komory |
| Platby samoplátců | `cobros.csv` a vlídná připomínka |
| Prezentace případu | Prompt 6 |

## Hotové prompty

**1 · Z volných poznámek strukturovaná zpráva**
> Uspořádej tyto poznámky z vyšetření (bez identifikačních údajů) do strukturované zprávy ve formátu [SOAP nebo jiný]: důvod návštěvy, relevantní anamnéza, hodnocení, plán. Zachovej přesnou odbornou terminologii, kterou používám; jen to uspořádej a napiš profesionálně. Nepřidávej nic, co v mých poznámkách není. Poznámky: [vložte anonymizované]

„Nepřidávej nic, co v mých poznámkách není“ mu zabrání doplňovat obraz informacemi, které jste nezapsali.

**2 · Materiály pro pacienty, které dávají smysl**
> Vysvětli [pokyn nebo téma, například: přípravu na vyšetření / péči po zákroku] jednoduchým a empatickým jazykem pro pacienta, který je [věk/situace]. Formát letáku: co dělat (krok za krokem s časy), čemu se vyhnout, příznaky, se kterými hned vyhledat pomoc, a 3 časté otázky s odpověďmi. Úroveň čtení: musí tomu rozumět kdokoli bez zdravotnického vzdělání. Tón, který uklidní, ne vyděsí. Dej mi verzi k vytištění a krátkou na WhatsApp.

**3 · Odborný článek shrnutý pořádně**
> Nahrávám odborný článek. Shrň ho takhle: 1) výzkumná otázka, 2) metodika a velikost vzorku, 3) hlavní výsledky s čísly, 4) omezení, která přiznávají autoři, a ta, která vidíš ty, 5) jaký praktický dopad má (a jaký NEMÁ) pro klinickou praxi. Pokud je něco slabé nebo abstrakt přehání, řekni mi to na rovinu.

**4 · Administrativní dokumenty ordinace**
> Napiš koncept [dokument, například: žádost pojišťovně o schválení / šablonu informovaného souhlasu s X]. Kontext: [bez údajů pacienta]. Formální úřední tón. Údaje k doplnění nech [v hranatých závorkách] a řekni mi, které body si mám ověřit u právníka nebo u své profesní komory.

**5 · Zprávy z ordinace**
> Dej mi šablony zpráv pro moji ordinaci [obor]: 1) připomínka termínu s pokyny předem, 2) kontrola po 7 dnech, 3) vlídná odpověď pacientům, kteří chtějí diagnózu nebo výsledky přes WhatsApp, s přesměrováním na termín, 4) přeobjednání termínu. Profesionální, vřelý a stručný tón. Musím je umět přizpůsobit za 30 vteřin.

**6 · Seminář nebo prezentace případu**
> Pomoz mi uspořádat prezentaci klinického případu (anonymizovaného) na seminář oboru [obor]. Údaje o případu: [shrnutí bez identifikátorů]. Dej mi: 1) sled snímků s obsahem každého, 2) jaké otázky kolegové pravděpodobně položí, 3) jakou literaturu bych měl mít po ruce.

## Typické zprávy (v `whatsapp/mis-respuestas.md`)

- **Připomínka:** „Dobrý den, připomínáme váš termín zítra, [den] v [čas] u [zdravotník]. [Pokyn předem, pokud nějaký je]. Pokud nemůžete přijít, dejte nám prosím vědět [24 h] předem, ať termín můžeme dát někomu jinému. Potvrdíte nám to?“
- **Chce diagnózu přes WhatsApp:** „Rozumím vaší obavě. Tímto kanálem nemohu nic odpovědně posoudit ani doporučit: potřebuji vás vidět. Volné termíny mám [možnosti]. Pokud jde o akutní stav, volejte 155 nebo 112.“
- **Výsledky:** „Výsledky spolu projdeme na vašem termínu, abych vám je mohl pořádně vysvětlit. Hodí se vám [den a čas]?“
- **Kontrola:** „Jak se máte od [návštěvy/zákroku]? Pokud vás trápí něco nového, napište mi.“

## Co se nikdy nedělá

- **Nikdy nenahrávejte nic, co identifikuje pacienta:** jméno, rodné číslo, číslo pojištěnce, datum narození, číslo dokumentace, fotku. Vždycky anonymizované, bez výjimky. Je to lékařské tajemství i ochrana osobních údajů (GDPR).
- **Nikdy k diagnostice ani rozhodování o léčbě.** Je to asistent na administrativu a komunikaci. Když se ho někdo zeptá „co mi je?“, odpověď je šablona 3.
- **Vygenerované zdravotnické informace se ověřují ve spolehlivých zdrojích,** než se použijí u pacientů. Leták s chybou je vážný problém.
- Přes WhatsApp se nedávají diagnózy, recepty ani výsledky.
- Informované souhlasy a dopisy pojišťovnám jsou koncepty: před použitím je zkontroluje právník a ověří se pravidla komory.
- Propagace: jen to, co vám dovoluje vaše profesní komora (Česká lékařská komora, Unie fyzioterapeutů…) a zákon. Žádné „léčíme“, žádné reference identifikovatelných pacientů, žádné slíbené výsledky.

## 3 nejčastější chyby

1. Nahrát jakýkoli identifikační údaj.
2. Používat ho jako klinický nástroj.
3. Neověřit vygenerované zdravotnické informace, než se použijí.

## Tento týden

Vyberte jednu kategorii (lékařské zprávy, letáky, nebo zprávy pacientům) a celou ji tento týden zvládněte s asistentem. Jedna zvládnutá kategorie má větší cenu než pět vyzkoušených.
