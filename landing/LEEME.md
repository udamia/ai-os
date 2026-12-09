# Vaše prodejní stránka, postavená s AI za jedno odpoledne

Jedna stránka, která vysvětlí, co děláte, pro koho, proč vám věřit a jak se s vámi spojit. Bez programování: váš asistent ji vyplní z karty firmy, vy se na ni podíváte v telefonu a zdarma ji zveřejníte přetažením složky.

## Co tu je

| Soubor | Co to je |
|---|---|
| `plantilla.html` | Prázdná stránka s prodejní strukturou, která funguje: slib, problém, řešení, důkazy, nabídka, záruka, tlačítko. Asistent nahradí `{{pole}}` |
| `publicar.md` | Jak ji zdarma nahrát, krok za krokem, ve třech variantách |
| `../herramientas/revisar_landing.py` | Kontrola před zveřejněním: že nezůstalo žádné pole nevyplněné, že tlačítka někam vedou, že odkaz na WhatsApp je napsaný správně |

## 4 kroky

### 1 · Řekněte si o ni (10 minut)

U svého asistenta: **„Postav mi prodejní stránku“** (Skill `landing-de-venta`). Položí vám 5 otázek (na koho mluvíte, jaký problém mu řešíte, hlavní služba, kterou chcete prodávat, jaké máte důkazy, jakou dáváte záruku) a napíše stránku do `trabajos/landing/index.html` s vašimi údaji z karty firmy.

### 2 · Podívejte se na ni v telefonu (10 minut)

Asistent vám nechá snímky obrazovky každé sekce. Pokud ji chcete vidět „naživo“: otevřete `trabajos/landing/index.html` dvojklikem v počítači, nebo ji zveřejněte jako koncept (krok 4 s Netlify Drop trvá 1 minutu) a otevřete ji z telefonu. Skoro všichni vaši zákazníci ji uvidí v telefonu: posuzujte ji tam.

Co změnit, mu říkejte podle čísla bloku: „B2 kratší“, „B5 smaž druhou referenci“. Opakujte, dokud se vám nebude líbit.

### 3 · Ať ji zkontroluje někdo, kdo ji nepsal (5 minut)

„Pusť na landing kontrolora“ → subagent `revisor-de-landing` spustí `herramientas/revisar_landing.py` a podívá se na ni s úsudkem: jasný slib, nic vymyšleného, jedno tlačítko k akci, ceny jen z karty firmy. Vrátí PROŠLO nebo NEPROŠLO se seznamem. Zveřejňuje se jen s PROŠLO.

### 4 · Zveřejněte ji zdarma (10 minut)

`publicar.md`. Nejjednodušší: **Netlify Drop**, přetáhnete složku a za minutu máte veřejnou adresu se zámkem (https). Později, pokud chcete, vlastní doménu.

## Co stránka má a co ne

**Má:** nadpis, který slibuje něco konkrétního, problém, který řešíte, slovy vašich zákazníků, jak ho řešíte ve 3 krocích, důkazy (skutečné reference se svolením, hotové práce, roky v oboru, počet zákazníků, pokud je skutečný), nabídku (co zahrnuje, cenu od nebo „nezávazná nabídka zdarma“), záruku nebo závazek, časté dotazy z karty firmy a **tlačítko na váš WhatsApp** opakované nahoře, uprostřed a na konci.

**Nemá:** falešná počítadla, „zbývají poslední 3 místa“, vymyšlené reference, loga médií, ve kterých jste nikdy nebyli, ceny, které nejsou na kartě firmy, sliby výsledků, které nemůžete dodržet. Pokud ještě reference nemáte, sekce říká „Co říkají lidé, kteří se mnou už spolupracovali“ s místem pro první tři a mezitím zůstává skrytá.

## Videa ke každému kroku (natočí se později)

- 📹 **„Řekněte si o stránku“** (45 s): rozhovor s asistentem, 5 otázek, soubor, který se objeví. *[připravuje se]*
- 📹 **„Podívejte se na ni a opravte ji po blocích“** (45 s): otevření HTML, pohled v telefonu, „B3 kratší“. *[připravuje se]*
- 📹 **„Zveřejněte ji za minutu“** (60 s): Netlify Drop, přetažení složky, odkaz, vyzkoušení v telefonu. *[připravuje se]*
- 📹 **„Vlastní doména“** (60 s): koupě domény, dva záznamy DNS, čekání. *[připravuje se]*

## Když už běží

- Každá změna: „změň na landingu cenu X“ → asistent upraví HTML, spustí kontrolora a řekne vám, ať složku přetáhnete znovu (nebo to udělá sám, pokud používáte GitHub Pages s repozitářem).
- Jak poznat, že funguje: kolik lidí vám napsalo na WhatsApp „viděl/a jsem vaši stránku“. Zapište to do `clientes-privado/seguimiento.csv` s poznámkou „landing“. Po měsíci se zeptejte „kolik jich přišlo ze stránky?“.
- Reklama: stránka jako tahle je to, co potřebujete, než začnete platit za reklamu. Než spustíte reklamy, požádejte asistenta „zkontroluj landing pro reklamu“ (Skill `evaluar-landing`): ověří, co reklamní platformy zamítají.
