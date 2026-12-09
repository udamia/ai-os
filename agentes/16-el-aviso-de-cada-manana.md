# Agent 16 · Upozornění každé ráno

Pro každého profesionála nebo firmu · **Typ:** Budík · **Aplikace a minimální tarif:** Claude Code (aplikace Claude, karta Code) ve vaší složce; Gmail a Kalendář nepovinně

## Profil

| | |
|---|---|
| Na co se dívá | Na vaše platby a termíny, sledování zákazníků a úkoly (v `clientes-privado/`); pokud jsou konektory, i na nezodpovězené e-maily a dnešní kalendář. |
| Nikdy | neodesílá, nemaže a nemění kalendář. |
| Kde nechá výsledek | `trabajos/manana-<fecha>.md`, koncepty v `trabajos/borradores/` a krátké upozornění na Telegramu, pokud ho máte nastavené. |
| Kdy chce vaše OK | Než odešle jakýkoli koncept. |

## Pokyn (je hotový: je to Skill `manana`)

```
Od pondělí do pátku v 7:30 udělej tohle: použij Skill manana. Spusť python herramientas/aviso_manana.py (na Macu python3), přidej nezodpovězené e-maily a dnešní kalendář, pokud mám konektory, ulož zprávu do trabajos/ a 3 nejnaléhavější koncepty nech v trabajos/borradores/. Nic neodesílej, nic nemaž a neměň kalendář. Pokud je nastavený bot na upozornění, na konci spusť python herramientas/aviso_manana.py --telegram.
```

## Kde ho naplánujete

V aplikaci Claude, karta **Code**, s otevřenou složkou: **Scheduled > New task > Set up manually** a v pokročilých volbách **jen v tomto počítači** (potřebuje vaši složku). Návod krok za krokem a alternativy (bez Clauda, v cloudu) jsou v `tareas-programadas/aviso-de-la-manana.md`.

**Nejdřív zkouška ručně:** napište „Jak na tom jsme?“. Pokud je výsledek tři dny užitečný, teprve potom ho naplánujte.

Dostanete: v 7:30 první věci, které dnes máte udělat, v 10 řádcích, s hotovými koncepty.
