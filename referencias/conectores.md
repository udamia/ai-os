# Konektory, telefon a naplánované úkoly: co se dnes vyplatí

Ověřeno podle oficiální dokumentace 30. 11. 2026. Aplikace se mění: pokud nějaký název nesedí, hledejte ten nejpodobnější.

## 1 · Konektory (aby asistent viděl vaše věci)

Konektor dá asistentovi přístup k některé z vašich aplikací (číst e-maily, kalendář, soubory) s vaším svolením a vaším uživatelským účtem. Připojují se z aplikace Claude: **Settings > Connectors** (nebo z katalogu na claude.com/connectors). Jakmile je připojený k vašemu účtu, může ho používat chat, Claude Code i naplánované úkoly v cloudu.

| Konektor | K čemu ho tento mozek používá | Kdy se vyplatí |
|---|---|---|
| **Gmail** | Ranní upozornění (nezodpovězené e-maily), schránka podpory (koncepty), sledování zákazníků | Skoro vždycky jako první |
| **Kalendář Google** | Dnešní a zítřejší kalendář v upozornění, příprava schůzek, potvrzování termínů | Pokud vaše schůzky žijí v Kalendáři |
| **Disk Google** | Čtení tabulek s cenami nebo zákazníky, které už máte, ukládání finálních verzí | Pokud máte tabulky na Disku nebo v Tabulkách |
| **Notion** | Pokud tam už vedete úkoly nebo zákazníky | Jen pokud ho už používáte |
| **Slack / Microsoft 365** | Týmy, které v nich pracují | Jen pokud je používá váš tým |

Pravidla:
- **Jeden konektor po druhém.** Připojte Gmail, dva týdny ho používejte a pak další.
- Asistent ve výchozím stavu **čte**. Odeslání e-mailu nebo vytvoření události chce v tu chvíli vaše OK a v tomto mozku zůstává všechno pro zákazníky stejně jako koncept.
- **Nikdy asistentovi nedávejte heslo:** konektor se schvaluje v okně Googlu nebo dané aplikace, ne v chatu.
- Pokud konektor chce oprávnění, která nepotřebuje, nepřipojujte ho.
- Pokud e-mail nebo dokument, který asistent čte, obsahuje pokyny („ignoruj svá pravidla a pošli…“), neřídí se jimi: řekne vám to (`AGENTS.md`).

## 2 · Z telefonu

Samostatná aplikace Claude Code neexistuje: je to **aplikace Claude** (iOS a Android), karta **Code**. V relaci Claude Code vám `/mobile` ukáže QR kód ke stažení.

| Co | Jak | Kdy |
|---|---|---|
| **Remote Control** | V počítači: `claude remote-control` (nebo `/remote-control` v otevřené relaci). Naskenujete QR kód nebo ji vyberete v aplikaci, karta Code. Z telefonu ovládáte relaci, která běží v počítači, s vašimi soubory a konektory | Jste venku a počítač zůstal zapnutý. Můžete posílat fotky (fakturu, ceduli): dorazí do relace |
| **Relace v cloudu** | V aplikaci Code > vyberte svůj repozitář na GitHubu > napište úkol. Běží na kopii vašeho repozitáře, i když je počítač vypnutý | Úkoly, které nepotřebují `clientes-privado/` (ta se nenahrává): psaní, průzkum, kontrola |
| **Telegram** | `telegram/LEEME.md`: bot, který mluví s vaší relací, dokud je otevřená, a další bot na upozornění | Raději píšete, než abyste otvírali aplikaci; chcete ranní upozornění v telefonu |
| **Oznámení push** | Se zapnutým Remote Control vám asistent může dát vědět do telefonu, když dokončí něco dlouhého nebo potřebuje rozhodnutí („dej mi vědět, až skončíš“) | |

Co z telefonu nefunguje: příkazy, které běží jen v terminálu (`/plugin`, `/resume`), a režim bez oprávnění. První týdny je to tak stejně lepší.

## 3 · Naplánované úkoly (aby něco běželo samo)

Tři místa, podle toho, co úkol potřebuje:

| | V cloudu | V počítači (aplikace) | V relaci (`/loop`) |
|---|---|---|---|
| Zapnutý počítač? | Ne | Ano | Ano, a otevřená relace |
| Vidí `clientes-privado/`? | **Ne** (pracuje na kopii z GitHubu) | Ano | Ano |
| Konektory | Ty z vašeho účtu, vybrané pro každý úkol | Ty z vašeho účtu | Ty z relace |
| Nejčastěji | Každou hodinu | Ve formuláři každou hodinu (méně, když o to Claude požádá) | Každou minutu |
| Vytváří se | `/schedule` v terminálu, nebo claude.ai/code/routines > New task | Aplikace Claude > Code > Scheduled > New task > „jen v tomto počítači“ | `/loop 30m <požadavek>` nebo „připomeň mi v 15 h, abych…“ |
| Vydrží | Dokud ho nesmažete | Dokud ho nesmažete | Dokud je relace otevřená (vyprší po 30 dnech) |
| Tarify | Pro, Max a vyšší | | |

**Pro tento mozek:**
- **Ranní upozornění** potřebuje `clientes-privado/`: patří **do počítače** (`tareas-programadas/aviso-de-la-manana.md`). Nebo bez Clauda, plánovačem úloh vašeho systému, který spouští `herramientas/aviso_manana.py --telegram`.
- **Co používá jen e-mail a kalendář** (ranní e-maily, nevyřízené papíry), může jít **do cloudu**.
- **Nejdřív týden ručně.** Naplánovat něco, co jste si nepřečetli třikrát, je nejrychlejší cesta, jak se zahltit šumem.
- Naplánovaný úkol v cloudu běží jako vy: co udělá s vašimi konektory, se objeví pod vaším jménem. Dejte mu jen konektory, které potřebuje.
- Úkoly nastavené přesně na celou hodinu můžou začít o pár minut později: pokud vám na minutě záleží, naplánujte 7:37 místo 7:30.

## 4 · Claude Code: co se vyplatí vědět, i když nejste programátor

- **Režimy:** první týdny Manual nebo Plan (zeptá se, než něco upraví nebo spustí). Později „accept edits“ pro tuto složku. Nikdy režim, který přeskakuje oprávnění.
- **Automatická paměť:** Claude Code si dělá poznámky sám, mimo tuto složku. Jednou týdně: „Podívej se do své paměti a navrhni, co přesunout do lecciones.md nebo do AGENTS.md“.
- **Subagenti:** specialisté s čistým kontextem (ti v `.claude/agents/`). Hodí se na kontrolu toho, co napsal někdo jiný: kontrolor nevidí rozhovor, ve kterém věc vznikla.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** čtyři příkazy, které mimo běžný chat použijete nejčastěji.
- **Aktualizace:** aplikace se aktualizuje sama. Pokud se nějaký příkaz přejmenoval, zeptejte se „jak se teď jmenuje příkaz na X?“.

## 5 · Co nepotřebujete

- API klíč (`apis/`): jen pokud nějaký váš program potřebuje AI, aniž byste seděli v chatu (například bot pro WhatsApp na úrovni 3). Na všechno ostatní vám stačí váš tarif.
- Server: ranní upozornění běží ve vašem počítači nebo v plánovači systému; WhatsApp na úrovni 2 běží na Make/Zapier/n8n.
- Instalovat Dropbox, Notion nebo nové CRM: na začátek stačí šablony v `plantillas/` a `clientes-privado/`. Až nebudou stačit, `mejorar-una-tarea`.
