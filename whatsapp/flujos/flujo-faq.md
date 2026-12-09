# Tok pro WhatsApp, který odpovídá na časté dotazy

Funguje pro Make, Zapier i n8n: názvy bloků se liší, logika je stejná. Než ho začnete stavět, požádejte asistenta „připrav kartu pro tok“, ať máte `ficha-del-flujo.md` se svými texty a klíčovými slovy.

## Co potřebujete mít předem

1. **Účet Meta for Developers** (developers.facebook.com) s vaším účtem na Facebooku nebo Meta Business.
2. **Aplikaci** typu „Business“ s přidaným produktem **WhatsApp**. Tam uvidíte: **testovací číslo** (díky němu postavíte všechno zdarma), **ID vašeho telefonního čísla**, **token** (nejdřív dočasný; potom trvalý od „systémového uživatele“ v Meta Business Suite) a obrazovku **Webhooks**.
3. **Své skutečné číslo** ověřené v té aplikaci (až tok funguje s testovacím číslem).
4. Účet v **Make** (nebo Zapier, nebo n8n).
5. **Tabulku** sledování (Tabulky Google) nebo CSV v `clientes-privado/`.

**Pravidlo:** token a ID telefonu se vkládají **dovnitř Make/n8n**, do připojení. Nikdy do chatu s asistentem ani do této složky.

## Bloky v pořadí

### 1 · Spouštěč: „přišla zpráva“

- **Make:** modul *WhatsApp Business Cloud > Watch Events* (vytvoří webhook). Zkopírujte adresu URL, kterou vám dá, a vložte ji v Meta > WhatsApp > Configuration > Webhooks, s „verify token“, který vám Make ukáže. Zaškrtněte pole `messages`.
- **n8n:** uzel *WhatsApp Trigger* (stejný postup).
- **Zapier:** *Webhooks by Zapier > Catch Hook* a URL vložíte v Metě.

Vyzkoušejte to tak, že si z telefonu pošlete zprávu na testovací číslo: musí se v toku objevit s textem a číslem odesílatele.

### 2 · Filtr: je to textová zpráva od člověka?

Propusťte jen `type = text`. Přes webhook přicházejí i potvrzení o doručení a stavy a ty odpověď nepotřebují. Pokud jde o hlasovou zprávu nebo obrázek: odpovězte `/nose` („Hned si to přečtu“) a dejte vědět vám.

### 3 · Píše poprvé?

Vyhledejte číslo ve své tabulce (*Google Sheets > Search rows*). Pokud tam není:
- pošlete **uvítací zprávu** z `mis-respuestas.md`,
- přidejte řádek do tabulky (`cliente` = jméno z profilu, `ultimo_contacto` = dnes, `estado` = abierto, `notas` = první zpráva).

### 4 · Třídění podle klíčových slov („Router“ v Make, „Switch“ v n8n, „Paths“ v Zapieru)

Jedna větev na každý častý dotaz. Každá větev má svůj seznam slov (malými písmeny a bez diakritiky, aby je tok tak i porovnával; text zprávy převeďte na malá písmena a odstraňte háčky a čárky):

| Větev | Když text obsahuje… | Odpoví |
|---|---|---|
| ceny | cena, kolik, stoji, cenik, poplatek | `/precios` |
| otevírací doba | oteviraci, otevreno, zavreno, hodiny, kdy mate | `/horarios` |
| poloha | kde, adresa, kudy, jak se k vam dostanu | `/ubicacion` |
| termín | termin, rezervace, objednat, schuzka, navsteva | `/turno` |
| platba | platba, zaplatit, prevod, karta, splatky, hotove, qr | `/pago` |
| faq1… | [slova z vaší karty firmy] | `/faq1`… |
| poděkování | dekuji, diky, super, perfektni, hotovo | `/gracias` krátce |
| **zbytek** | nic z výše uvedeného | `/nose` + **upozornění pro vás** (blok 6) |

Pokud text obsahuje **„reklamace“, „vratit penize“, „podvod“, „spatne“, „nalehave“**: automaticky nepošle nic kromě `/reclamo` a dá vám vědět s označením naléhavé.

### 5 · Odpověď

Modul *WhatsApp Business Cloud > Send a Message*, typ text, na číslo odesílatele. Do 24 hodin od jeho poslední zprávy nepotřebujete schválenou šablonu.

### 6 · Upozornění na to, na co nedokázal odpovědět

Jedno z těchto, podle toho, co už používáte:
- **Telegram:** modul *Telegram Bot > Send a Message* do vašeho chatu (bota vytvořte přes @BotFather a token uložte v Make, ne tady).
- **E-mail:** *Gmail > Send an Email* sami sobě, předmět „WhatsApp bez odpovědi: [jméno]“.
- **Tabulka:** nový řádek v listu „K odpovědi“.

Upozornění obsahuje: jméno, číslo, čas a přesnou zprávu. Je pro vás: nejde nikomu jinému.

### 7 · Záznam

U každé zprávy aktualizujte v tabulce `ultimo_contacto` = dnes. Pokud byla větev „termín“ nebo „nabídka“, nastavte `proximo_paso` = „potvrdit termín“ / „poslat nabídku“ a `fecha_proximo` = dnes. Tak vám to ranní upozornění (Skill `manana`) přinese, aniž byste cokoli dělali.

## Vyzkoušejte, než ho zapnete

1. Z **testovacího čísla** si pošlete 10 různých zpráv: jednu na každou větev a tři, které nikam nesedí. Každá musí dostat očekávanou odpověď a ty tři „zvláštní“ vám musí dát vědět.
2. Pošlete „chci vrátit peníze“, „tohle je podvod“: automaticky nepošle nic kromě `/reclamo` a dá vám vědět jako naléhavé.
3. Pošlete hlasovou zprávu: odpoví `/nose` a dá vám vědět.
4. Přepněte na skutečné číslo. Týden ho nechte běžet s člověkem, který sleduje každé upozornění.

## Když chcete, aby přemýšlel (úroveň 3)

Ve větvi **zbytek** přidejte před `/nose` modul HTTP na API Claude (`apis/LEEME.md` vysvětluje, jak vytvořit klíč s limitem; ukládá se v Make) s promptem z `prompt-del-bot.md`. Pokud je odpověď `DERIVAR`, pokračujte s `/nose` a upozorněním; pokud ne, pošlete text. Nejdřív jeden týden ve stínovém režimu: odpověď od Clauda chodí vám, ne zákazníkovi.
