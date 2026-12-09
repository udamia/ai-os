# Naplánované úkoly: šablony

Vzorec dobrého úkolu: **kdy + co chcete + pro koho + v jakém formátu + kam vám to nechá.**

## Kde se který plánuje

| Aplikace | Jak | Běží dál i s vypnutým počítačem? |
|---|---|---|
| Claude (aplikace, jakýkoli placený tarif) | V chatu: „Od pondělí do pátku v 7:30 udělej tohle: …“ a **Schedule**. Nebo **Scheduled > New task > Set up manually** | Ano, běží v cloudu (pokud nevyberete složku ve svém počítači) |
| Claude Code v cloudu (naplánované úkoly, dříve „routines“) | `/schedule` v terminálu nebo claude.ai/code/routines > New task. Pracuje na kopii vašeho repozitáře na GitHubu: nevidí `clientes-privado/` | Ano |
| Claude Code ve vašem počítači | Karta Code > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | Ne: aplikace musí být otevřená a počítač probuzený |
| ChatGPT | Nový chat s časem napsaným v pokynu. Objeví se v sekci naplánovaných úloh | Ano |
| ChatGPT, když přijde e-mail (od Plus) | **Work**, s připojeným Gmailem: zkontrolujte spouštěč, podmínku a požadavek | Ano |
| Gemini | Požadavek se dnem a časem (naplánované akce) nebo **Task** pod polem pro text | Ano, pokud Task nepoužívá Chrome ve vašem počítači |
| Grok | grok.com/automations | Ano |

## Šablony

| Úkol | Kdy | Kde funguje nejlépe |
|---|---|---|
| [Ranní upozornění](aviso-de-la-manana.md) | Od pondělí do pátku v 7:30 | Claude Code, úkol v počítači ve vaší složce (vidí `clientes-privado/`); Skill `manana` |
| [Dobré ráno](buenos-dias.md) | Od pondělí do pátku v 7:30 | Claude (naplánovaný úkol z chatu, v cloudu) nebo ChatGPT/Gemini s připojenými aplikacemi |
| [Nevyřízené papíry](papeles-pendientes.md) | Každé pondělí v 8 | Claude s konektorem Google (Disk a Gmail) |
| [Pondělní shrnutí](resumen-del-lunes.md) | Každé pondělí v 8 | Claude Code, úkol v počítači ve vaší složce (počítač probuzený) |
| [Ranní e-maily](correos-de-la-manana.md) | V pracovní dny v 8 | Claude, naplánovaný úkol s konektorem Gmail |
| [Uzávěrka měsíce](cierre-del-mes.md) | 1. den každého měsíce | Claude Code, úkol v počítači ve vaší složce |
| [Štafeta 1 · Páteční pošta](relevo-viernes-1-correo.md) | V pátek v 16 h | Placený Claude nebo ChatGPT, s Gmailem |
| [Štafeta 2 · Pondělí připravené](relevo-viernes-2-lunes-listo.md) | V pátek v 17 h (hodinu po štafetě 1) | Claude Code, úkol v počítači ve vaší složce |

**Štafeta:** dva páteční úkoly běží jeden po druhém. První nechá soubor a druhý ho přečte. První týdny si přečtěte oba výsledky.
