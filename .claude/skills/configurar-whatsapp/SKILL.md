---
name: configurar-whatsapp
description: Nastaví firemní WhatsApp, aby odpovídal s cenami, otevírací dobou a slovy z karty. Nejdřív hotové odpovědi, pak agent WhatsApp přímo v aplikaci a úplná cesta s oficiálním API od Meta a n8n, s tokem připraveným k importu. Použije se jen tehdy, když někdo napíše příkaz /configurar-whatsapp (v Codexu $configurar-whatsapp). Zmínka o WhatsAppu v rozhovoru ho nespustí; na psaní a úpravu odpovědí je Skill whatsapp.
disable-model-invocation: true
---

# Váš WhatsApp odpovídá

Jdeš vedle uživatele: jeden krok na zprávu, jednoduchými slovy, a před dalším čekáš, až řekne „hotovo“. Názvy tlačítek se můžou trochu lišit: řekni mu, jak se jmenuje a kde je.

**Odkud se všechno bere:** `contexto/ficha-del-negocio.md`. Když chybí ceny, otevírací doba nebo časté dotazy, zeptej se na ně nejdřív, po jednom, a ulož je na kartu.

**Na co odpovídá:** na to, co je na kartě. Reklamace, naléhavé věci a všechno ostatní přijde uživateli.

## Krok 1 · Hotové odpovědi

Pokud má `whatsapp/mis-respuestas.md` ještě [hranaté závorky], postupuj podle Skillu `whatsapp`, úroveň 1, dokud nejsou vložené v aplikaci **WhatsApp Business**: uvítání, zpráva o nepřítomnosti a rychlé odpovědi. S tím už uživatel odpovídá během vteřin.

Potom mu na jednom řádku popiš každou ze dvou cest, jak má odpovídat sám, a pokračuj tou, kterou řekne:

- **Agent WhatsApp:** žije přímo v aplikaci, se stejným číslem. Půl hodiny nebo o něco víc.
- **Úplná cesta:** firemní číslo připojené k oficiálnímu API, s tokem, který odpovídá, upozorňuje ho na Telegramu a zapisuje každého zákazníka. Jedno odpoledne.

## Krok 2 · Agent WhatsApp

Je to oficiální agent od Meta („Meta Business Agent“). Odpovídá v aplikaci a uživatel vstoupí do chatu, kdy chce.

1. V telefonu: **WhatsApp Business > Nástroje > Meta Business Agent** (může se jmenovat i agent AI nebo AI pro firmy). Meta ho zapíná účet po účtu: když tam tlačítko ještě není, ať aktualizuje aplikaci a podívá se znovu; když se pořád neobjeví, jde úplnou cestou.
2. Ať na něj ťukne, přihlásí se a propojí svůj účet, pokud o to aplikace požádá. Na té obrazovce Meta ukáže, co jeho tarif zahrnuje: přečtete si to spolu, než dá **Potvrdit**. Aktuální tarify a ceny: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Mezitím napiš `whatsapp/para-el-agente-de-meta.md` se čtyřmi bloky ke zkopírování a vložení: **Znalosti** (služby, ceny označené „pevná“, otevírací doba, oblast, způsoby platby a časté dotazy), **Osobnost** (oslovení a tón z `contexto/voz.md`), **Pokyny** („když to v těchto informacích není, řekni, že to potvrdí [jméno]“; „termíny potvrzuje [jméno]“; „nejvýš 4 řádky“) a **Kdy mi chat předat** (reklamace, vrácení peněz, naléhavé věci, přání mluvit s člověkem).
4. Ať vloží každý blok na jeho místo a v testu aplikace položí pět otázek: na cenu, na otevírací dobu, na něco, co na kartě není, jednu stížnost a „chci mluvit s člověkem“. Upravuj texty, dokud všech pět nevyjde dobře.
5. Ať ho zapne pro nové zákazníky a vypne zprávu o nepřítomnosti, takže v každou hodinu odpovídá agent. První dny ať si chaty čte: co chce změnit, opravíš v textu.

Oficiální informace: https://faq.whatsapp.com/291930066973116

## Krok 3 · Úplná cesta

Firemní WhatsApp se připojí k oficiálnímu API od Meta. Odpovídá ve dne i v noci, i s vypnutým počítačem, protože tok žije v **n8n**, nástroji na internetu. Na zbytek odpovídá uživatel z Telegramu: přejede prstem po zprávě, napíše a zákazníkovi to přijde na WhatsApp.

**Co k tomu použije:**
- Číslo pro firmu, které není v žádné aplikaci WhatsApp: nejpohodlnější je samostatná SIM karta. Jeho dosavadní číslo zůstává v telefonu beze změny.
- Svou aplikaci Meta. Pokud ji nemá, nejdřív `/configurar-meta`.
- Účet v n8n: má bezplatnou zkušební dobu a pak měsíční tarif. Aktuální cena: https://n8n.io/pricing/
- Platební kartu uloženou u Meta. Každé číslo má každý měsíc odpovědi zdarma; další se účtují podle země. Aktuální ceny: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Jeho bot na upozornění
Vlastní bot jen na tohle, jiný než ten z `/configurar-telegram`. Na Telegramu **@BotFather** > `/newbot` > název „WhatsApp firmy [firma]“ > uživatelské jméno, které končí na `bot`. Ať otevře chat s botem a ťukne na **Spustit**. Klíč, který mu BotFather dá, se vkládá do n8n (krok 3d).

Upozornění chodí na číslo jeho chatu. Pokud prošel `/configurar-telegram`, je už uložené. Když ne, ať napíše botovi **@userinfobot** a dá ti číslo, které mu odpoví (je to číslo uživatele, ne klíč): patří na kartu toku jako `telegram_chat`.

### 3b · Karta toku
Napiš `whatsapp/flujos/mi-ficha.json` ve stejné podobě jako `whatsapp/flujos/ficha-de-ejemplo.json`:
- Jedno téma na každou věc, na kterou se ptají (ceny, otevírací doba, oblast, termíny, platby a každý častý dotaz), s textem z `mis-respuestas.md`.
- Do `palabras` to, jak to lidé píšou: několik na téma, raději krátká spojení („kolik stojí“, „které dny“) než jednotlivá slova, která se hodí na všechno.
- Jen ceny označené „pevná“; ostatní s „od“.
- `modo`: `"mirando"`.

Spusť `python whatsapp/armar_flujo.py --revisar` a doplň, co chce. Ukaž mu tři odpovědi: „Zní to jako vy?“.

### 3c · Sestavit
`python whatsapp/armar_flujo.py` vytvoří `whatsapp/flujos/mi-flujo-n8n.json`.

### 3d · n8n
1. Ať si založí účet na **n8n.io** a vstoupí do svého prostoru.
2. **Create workflow** > nabídka **⋯** vpravo nahoře > **Import from File** > `mi-flujo-n8n.json` (je v jeho složce, ve `whatsapp/flujos`).
3. Spustit **Vyzkoušet na příkladech** a spolu se v bloku **Co odejde** podívat, co na každou zprávu odpoví. Když je potřeba něco změnit: opravíš `mi-ficha.json`, zopakuješ krok 3c a vložíš `mi-ficha-para-pegar.txt` dovnitř bloku **Moje karta**.
4. Klíče se vkládají v n8n, v každém bloku, do **Credential > Create new credential**:
   - **Přijde WhatsApp** (WhatsApp OAuth): *Client ID* = App ID a *Client Secret* = App Secret. Jsou v jeho aplikaci Meta, **App settings > Basic**.
   - **Odpovědět přes WhatsApp** a **Poslat moji odpověď** (WhatsApp API): *Access Token* = trvalý klíč a *Business Account ID*. Obojí pochází z `/configurar-meta`.
   - **Bloky Telegramu**: *Access Token* = klíč bota z kroku 3a.
5. Ťuknout na **Publish** (nebo **Activate**).

Klíče jdou z Meta nebo od BotFathera přímo do n8n. Když se nějaký objeví v chatu, pomoz mu vytvořit nový: ten platný tak má jen on.

### 3e · První rozhovor
1. Ať napíše z jiného telefonu na firemní číslo: „Dobrý den, kolik stojí…?“. V **režimu „mirando“** zákazníkovi nic neodejde: uživateli přijde na Telegram zpráva a to, co by asistent odpověděl.
2. Ať po tom upozornění přejede prstem a napíše odpověď: má přijít na druhý telefon.
3. Když zpráva do n8n nedorazí, spusť `python whatsapp/revisar_conexion.py --abrir`: v samostatném okně zkontroluje spojení s Meta a doplní ho. Podívej se také, jestli je aplikace zveřejněná (`/configurar-meta`, krok 4).

### 3f · Ať odpovídá sám
Po několika dnech čtení upozornění, až ti řekne, že se mu odpovědi líbí: změň `modo` na `"solo"`, zopakuj krok 3c a vlož `mi-ficha-para-pegar.txt` do bloku **Moje karta** > uložit a **Publish**.

Když uživatel někomu odpoví z Telegramu, asistent mu ten chat na pár hodin nechá. Když na upozornění odpoví „pokračuj ty“, převezme ho zase asistent.

WhatsApp dovoluje odpovídat 24 hodin od poslední zprávy každého zákazníka. Když mu chce napsat později, udělá to ze svého telefonu: v upozornění je odkaz.

### 3g · Jeho zákazníci, v jeho složce
V n8n **Data tables > Zákazníci z WhatsAppu > ⋯ > Download CSV** a potom `python whatsapp/traer_clientes.py <soubor>`: přidá každého do `clientes-privado/seguimiento.csv` a druhý den ráno už `/manana` řekne, komu napsat.

### Ať přemýšlí i Claude
Na dotazy, na které karta odpověď má, ale přijdou jinými slovy. V `mi-ficha.json` nastav `"usar_claude": true`; zopakuj krok 3c, naimportuj tok a do bloku **Zeptat se Clauda** zadej klíč API s limitem útraty (`apis/LEEME.md`). Co Claude napíše, se před odesláním kontroluje: když zmíní číslo, které na kartě není, zpráva přijde uživateli.

## Když se změní ceny
Nejdřív karta firmy, pak `mis-respuestas.md`, `para-el-agente-de-meta.md` a `mi-ficha.json` (ty, které používá), a vložit, co je potřeba. Řekni mu, které odpovědi se změnily.

## Vždycky
- Číslo se připojuje oficiálními cestami Meta, těmi z tohoto průvodce: je tak pořád v bezpečí.
- Zapiš do `decisiones/registro.md`: „[datum] · WhatsApp: [cesta] běží“.
