---
name: revisar-mi-cerebro
description: Zkontroluje, že je druhý mozek dobře postavený a aktuální (úplný a platný kontext, pravidla bez rozporů, Skilly a subagenti správně utvoření a zkopírovaní pro Codex, cesty, které existují, žádná hesla ani údaje zákazníků na špatném místě, co se používá a co ne). Nechá datovanou zprávu v trabajos/revisiones/ s hodnocením každé oblasti a 3 vylepšeními, která přinesou nejvíc. Použij ho, když někdo řekne „zkontroluj můj mozek“, „udělej audit složky“, „je všechno dobře nastavené?“, jednou za měsíc a před přesunem.
---

# Zkontrolovat můj mozek

Kontrola stavby: je dobře postavený? (Kterou část podnikání vylepšit, řeší `mejorar-una-tarea`.) Jen čte. Nechá zprávu a navrhuje; něco změní jen s OK.

## Krok 1 · Mechanická část

```
python herramientas/revisar_repo.py
```

(Na Macu `python3`.) Povinné soubory, Skilly s hlavičkou a jménem stejným jako složka, shodná kopie pro Codex, správně utvoření subagenti, `.gitignore` s tím, co se nenahrává, žádná hesla, žádné osobní údaje mimo `contexto/` a `clientes-privado/`. Co označí, jde do zprávy jako první.

## Krok 2 · Čtyři oblasti (každá hodnocená od 0 do 5)

### A · Kontext (zná mě?)
- `contexto/` bez [hranatých závorek] v ficha, sobre-mi, voz a prioridades.
- Karta má ceny, otevírací dobu, pravidla a aspoň 5 častých dotazů.
- `prioridades.md` zkontrolované před méně než 60 dny (podívej se na datum souboru nebo na poslední řádek).
- `voz.md` s aspoň jednou vloženou skutečnou zprávou.

### B · Pravidla (ví, jak pracovat?)
- `AGENTS.md` a `CLAUDE.md` v souladu (CLAUDE importuje AGENTS; nic, co by v nich říkalo opak).
- Jsou tam pevná pravidla (nic se neodesílá bez OK; hesla v `.env`; zákazníci v `clientes-privado/`; staré do `archivo/`).
- `memoria/lecciones.md` s platnými poučeními a bez rozporu mezi dvěma z nich.
- Žádná cesta uvedená v `AGENTS.md` nebo ve Skillu nevede na soubor, který neexistuje (vyhledej `` `ruta/` `` a ověř).

### C · Schopnosti (má, co potřebuje?)
- Skilly: každý s `name` stejným jako složka a `description`, která říká, kdy ho použít; žádné dva, které spouští stejná věta (porovnej popisy).
- Subagenti s `name`, `description` a minimálními nástroji.
- Skripty v `herramientas/`: každý se spustí s `--help` nebo bez argumentů, aniž by spadl (aspoň `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Konektory: ty, které člověk v `sobre-mi.md` uvedl, že používá, jsou opravdu připojené (zeptej se, pokud se to nedá ověřit).

### D · Používání (používá se?)
- `trabajos/` se soubory z posledních 14 dní.
- `decisiones/registro.md` se záznamy z posledního měsíce.
- Naplánované úkoly uvedené v `tareas-programadas/` jako aktivní opravdu běží? (poslední výstup v `trabajos/`).
- Skilly 60 dní nepoužité: kandidáti na archivaci, ne na smazání.

## Krok 3 · Zpráva

`trabajos/revisiones/RRRR-MM-DD.md`:

```
# Kontrola · <datum>
Mechanická část: VŠE V POŘÁDKU / <n> upozornění
A Kontext: n/5 · B Pravidla: n/5 · C Schopnosti: n/5 · D Používání: n/5 · Celkem: n/20

## Co neprošlo, s důkazem
- <oblast> · <co> · <kde> · <jak se to ověřilo>

## 3 vylepšení, která přinesou nejvíc (v pořadí)
1. <co> → <kdo> → <jak ověřit, že je hotovo>
2. ...
3. ...

## Ve srovnání s předchozí kontrolou (pokud byla)
<co šlo nahoru, co dolů, co se opravilo>
```

Každá chyba s důkazem: cesta, řádek nebo příkaz. Bez důkazu to není chyba, je to podezření, a tak se to i nazve.

## Krok 4 · Co se s čím udělá

- Mechanické věci (Skill bez kopie pro Codex, jméno jiné než složka): opraví se na místě s OK, je to neškodné.
- Rozpor mezi pravidly: ukáže se a rozhodne majitel. Sám se nevybírá.
- Nefunkční cesta: opraví se na správný název nebo se odkaz odstraní.
- Starý kontext: navrhni `entrevistame` s konkrétním tématem.
- Chybějící schopnost: navrhni `mejorar-una-tarea`.
- Vyšší hodnocení se netvrdí dřív než při další kontrole: používání se buduje používáním.

## Pravidla

- Jen čtení. Jediné, co zapisuje, je zpráva (a mechanické opravy s OK).
- Nikdy neotvírá `.env` ani `clientes-privado/`, aby ukázal jejich obsah: jen ověří, že existují a jsou mimo git.
- Jednou za měsíc stačí. Před přesunem mozku na jiný počítač je povinná.
