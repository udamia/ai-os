# WhatsApp, který odpovídá s vašimi cenami, otevírací dobou a vaším způsobem řeči

Chcete-li to udělat s asistentem po boku, krok za krokem, napište `/configurar-whatsapp`: přinese i tok připravený k importu.

Tři úrovně. Začněte úrovní 1: zabere půl hodiny a vyřeší 80 % opakovaných zpráv. Úrovně 2 a 3 jsou pro chvíli, kdy si to objem zpráv žádá.

| Úroveň | Co dělá | Co potřebuje | Jak dlouho to trvá |
|---|---|---|---|
| **1 · Hotové odpovědi** | WhatsApp Business sám pozdraví, řekne, když nejste k zastižení, a vy odpovídáte zkratkami (`/precios`, `/turno`), které váš asistent napsal podle karty firmy | Aplikaci **WhatsApp Business** (zdarma) a vyplněnou kartu firmy | 30 minut |
| **2 · Skutečná automatizace** | Tok, který přijme každou zprávu a sám odpoví jen na časté dotazy, zbytek předá vám a zákazníka zapíše do tabulky | **Oficiální API WhatsAppu** (Meta) a nástroj bez programování (Make, Zapier nebo n8n) | Jedno odpoledne plus schválení od Mety |
| **3 · Ten, který přemýšlí** | Tok z úrovně 2, ale odpovědi píše Claude podle vaší karty firmy, v mezích, které nastavíte | Všechno z úrovně 2 plus API klíč pro Claude (`apis/`) | Další odpoledne |

**Vaše pevné pravidlo na všech třech úrovních:** bot odpovídá jen na to, co je v `contexto/ficha-del-negocio.md`. Ceny, stížnosti, naléhavé případy a cokoli, co tam není, jdou na člověka. Nikdy si nic nevymýšlí, nic neslibuje a nikdy nechce údaje o kartě.

---

## Úroveň 1 · Hotové odpovědi (dnes)

### Co vám asistent připraví

Požádejte ho: **„Nastav mi odpovědi pro WhatsApp“** (Skill `whatsapp`). Nechá vám `whatsapp/mis-respuestas.md`, ve vašem tónu a s vašimi údaji:

- **uvítací zprávu** (posílá se jen poprvé, když vám někdo napíše),
- **zprávu o nepřítomnosti** (mimo otevírací dobu),
- **10 až 20 rychlých odpovědí** se zkratkou: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento` a ty pro vaše časté dotazy,
- **odpověď na to, co neví** („Hned vám to ověřím a ozvu se“) a
- **text profilu** (popis, otevírací doba, adresa, web).

Zkratky můžete přejmenovat na česká slova (`/ceny`, `/hodiny`, `/termin`…): slouží jen vám k psaní v chatu.

### Jak je vložit do WhatsApp Business

Nabídky se mezi Androidem a iPhonem trochu liší a podle verze se můžou jmenovat jinak; pokud nějaký název nesedí, hledejte ten nejpodobnější.

1. **Nainstalujte WhatsApp Business** (je to samostatná aplikace; můžete ji používat se stávajícím číslem nebo s novým). Po otevření vyplňte profil textem z `mis-respuestas.md`.
2. Klepněte na **tři tečky** (Android) nebo **Nastavení** (iPhone) > **Nástroje pro firmy**.
3. **Uvítací zpráva:** zapněte odesílání uvítací zprávy, vložte text, vyberte „Všem“ nebo „Novým kontaktům“.
4. **Zpráva o nepřítomnosti:** zapněte ji, vložte text a vyberte **Vlastní plán** s otevírací dobou z karty firmy.
5. **Rychlé odpovědi:** klepněte na **+**, vložte text, nastavte zkratku (bez lomítka: `precios`) a uložte. Opakujte pro každou. V chatu napíšete `/` a objeví se.
6. **Štítky** (nepovinné, velmi užitečné): vytvořte „Nový“, „Nabídka odeslána“, „Vybrat platbu“, „Zákazník“. Odpovídají `clientes-privado/seguimiento.csv`.
7. **Katalog** (pokud prodáváte produkty nebo služby s pevnou cenou): **Nástroje pro firmy > Katalog**. Přidejte jen to, co je na kartě firmy označené jako „pevná“.

📹 **Video 1 · „Odpovědi pro WhatsApp za 10 minut“** (60 s): záznam obrazovky telefonu, jak se vkládá uvítání, zpráva o nepřítomnosti a tři rychlé odpovědi. *[připravuje se]*

### Co děláte s tím, co přijde

Každé ráno (Skill `manana`) projdete WhatsApp: co jste vyřídili zkratkou, je hotové; kdo chce nabídku, přidá se do `seguimiento.csv` („přidej [jméno], chce nabídku na X“); na stížnost se odpovídá ručně, v klidu, týž den (tón najdete v `plantillas/resenas.md`).

---

## Úroveň 2 · Skutečná automatizace, bez programování

### Než začnete: co je oficiální API a kolik stojí

- Aplikace WhatsApp Business **se nepřipojuje k ničemu venku.** Aby tok mohl číst zprávy a odpovídat, potřebujete **WhatsApp Business Platform** (API od Mety, říká se mu i Cloud API). Aktivuje se zdarma na **developers.facebook.com** s vaším účtem Meta a telefonním číslem, které **není** použité ve WhatsAppu (nebo přesunete stávající a o aplikaci v telefonu pro toto číslo přijdete).
- **Náklady (ověřeno na oficiální stránce s cenami Mety 30. 11. 2026):** zprávy, které vám píše zákazník, jsou zdarma. Do 24 hodin od jeho poslední zprávy jsou vaše odpovědi zprávy „služby“: každé číslo má **1 000 servisních zpráv měsíčně zdarma**; od **1. října 2026** se ty nad tento limit platí. Zprávy, které začínáte vy (připomínky, akce), se platí vždycky, za zprávu, podle země; potřebují **šablonu schválenou** Metou a uloženou kartu. Malá firma, která jen odpovídá, se skoro vždycky vejde do bezplatného rozsahu. Než se rozhodnete, podívejte se na sazbu pro Česko v sekci „Rate cards“ na té stránce.
- **Nepoužívejte** „neoficiální“ připojení přes QR kód, která slibují obejít API: Meta za to čísla blokuje.

### Tři nástroje bez programování

| Nástroj | Výhody | Nevýhody | Pro koho |
|---|---|---|---|
| **Make** | Má hotový modul WhatsApp Business Cloud; vizuální; bezplatný tarif na vyzkoušení | S růstem platíte za každou operaci | Pro většinu: začněte tady |
| **Zapier** | Nejrychlejší nastavení; tisíce aplikací | S růstem nejdražší; WhatsApp jde přes „Webhooks“ v placených tarifech | Pokud ho už používáte |
| **n8n** | S větším objemem nejlevnější; dá se provozovat na vlastním serveru | Potřebuje trochu víc zručnosti; uzel pro WhatsApp je oficiální | Pokud máte někoho, kdo ho nainstaluje, nebo už platíte n8n cloud |

Ještě jednodušší možnost: **platforma se sdílenou schránkou** (je jich víc; hledejte „WhatsApp sdílená schránka pro firmy“). Dají vám připojené číslo, automatické odpovědi a štítky za měsíční poplatek, bez sahání do Make. Ztratíte flexibilitu a platíte každý měsíc, ale nic nestavíte.

### Tok, který postavíte (ve všech třech stejný)

Krok za krokem je v `flujos/flujo-faq.md`. Ve zkratce:

1. **Spouštěč:** na číslo přijde zpráva (webhook WhatsApp Cloud API).
2. **Filtr:** pokud jde o známého zákazníka s otevřenou konverzací, pokračuje se; pokud píše poprvé, pošle se uvítání.
3. **Třídění:** odpovídá otázka některému z častých dotazů? (podle klíčových slov: „cena“, „otevírací doba“, „kde“, „termín“, „platba“). Pokud ano, odpoví textem z `mis-respuestas.md`.
4. **Pokud ne:** odpoví „Hned vám to ověřím a ozvu se“ a **dá vědět vám** (Telegram, e-mail nebo řádek v tabulce) se zprávou zákazníka.
5. **Záznam:** každá nová konverzace přidá řádek do vaší tabulky sledování (Tabulky Google nebo CSV).
6. **Nikdy:** nevybírá peníze, neslibuje lhůty, nedává ceny, které nejsou na kartě firmy, neodpovídá na stížnosti.

📹 **Video 2 · „Tok v Make od začátku do konce“** (60 s, zrychlené): vytvoření scénáře, webhook WhatsAppu, filtr podle klíčových slov, odpověď a upozornění. *[připravuje se]*

### O co požádáte asistenta

- „Připrav kartu pro tok WhatsAppu“ → `flujos/ficha-del-flujo.md` s klíčovými slovy ke každému častému dotazu, textem každé odpovědi a pravidlem předání, podle vaší karty firmy.
- „Proveď mě aktivací API WhatsAppu“ → povede vás krok za krokem přes developers.facebook.com, **aniž byste do chatu vkládali jakýkoli token**: tokeny patří do Make/n8n, nikdy do této složky.

---

## Úroveň 3 · Ten, který přemýšlí (odpovědi píše Claude)

Totéž co úroveň 2, ale v kroku 3 jde místo klíčových slov zpráva zákazníka přes API ke Claudovi s **promptem bota** (`flujos/prompt-del-bot.md`), který obsahuje vaši kartu firmy a pevná pravidla. Claude vrátí odpověď nebo slovo `DERIVAR` (předat) a tok podle toho jedná.

- API klíč: vytvořte ho s limitem útraty a uložte **v Make/n8n**, ne v této složce (`apis/LEEME.md` vysvětluje, jak ho vytvořit a nastavit limit).
- Náklady: krátká odpověď stojí zlomek koruny. Při 300 zprávách měsíčně o málo víc než jedna káva.
- **Nejdřív ve stínovém režimu:** jeden týden, kdy Claude odpověď napíše, ale tok ji **pošle vám**, ne zákazníkovi. Přečtete si 20 nebo 30, opravíte prompt a teprve potom ho necháte odpovídat.
- Co bot nikdy neudělá, ani když zákazník naléhá: nedá ceny mimo kartu firmy, nepotvrdí termín (to děláte vy nebo váš kalendář), nebude mluvit o zdraví, penězích ani právních věcech nad rámec „to probereme na schůzce“.

📹 **Video 3 · „Týden ve stínovém režimu a pak sám“** (45 s): jak číst, co by bot odpověděl, a jak opravit prompt. *[připravuje se]*

---

## Otázky, které přijdou vždycky

- **Přijdu o svůj osobní WhatsApp?** Ne. WhatsApp Business může být ve stejném telefonu s jiným číslem, nebo s vaším stávajícím číslem (a osobní přejde na jiné). Pro API (úroveň 2) je lepší mít číslo jen pro firmu.
- **Co když zákazník napíše něco zvláštního?** Bot řekne „Hned vám to ověřím a ozvu se“ a dá vám vědět. Lepší krátká pravdivá odpověď než vymyšlená.
- **Můžu posílat akce?** Ano, se šablonami schválenými Metou a s platbou za zprávu, jen lidem, kteří s tím souhlasili. Opatrně: blokování snižuje hodnocení kvality čísla.
- **A údaje zákazníků?** Zůstávají ve WhatsAppu a ve vaší tabulce. Nekopírujte je do této složky mimo `clientes-privado/`.
