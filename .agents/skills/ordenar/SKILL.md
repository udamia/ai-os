---
name: ordenar
description: Uzavření sezení. Uloží na své místo jen to, co je z tohoto rozhovoru nové (poučení, rozhodnutí, kontext, stav dlouhé práce), předtím hledá, aby aktualizoval místo duplikování, spustí kontrolu repozitáře a zazálohuje na GitHub jedním commitem. Použij ho, když někdo řekne „ukliď“, „ulož dnešní práci“, „zavři sezení“, „ať se nic neztratí“, „udělej zálohu“, a při uzavírání dlouhé práce. Když není nic nového, řekne to a na nic nesáhne.
---

# Uklidit: co je nové, nezůstává v chatu

Při zavírání jde to, co se rozhodlo, naučilo nebo posunulo, do svého souboru a zazálohuje se. Je to první ze tří mechanismů mozku (uklidit, učit se, prořezat).

## O1 · Co bylo nového

Projdi rozhovor a vypiš jen to, co přineslo nový údaj:

| Co to bylo | Kam to patří |
|---|---|
| Oprava, pravidlo nebo přání majitele | `memoria/lecciones.md` (přes Skill `aprender`) nebo řádek v `AGENTS.md`, pokud je trvalé (s jeho OK) |
| Údaj o firmě (cena, otevírací doba, pravidlo, nový nástroj) | `contexto/ficha-del-negocio.md` nebo příslušná stránka v `contexto/` |
| Rozhodnutí | `decisiones/registro.md`, jeden řádek na konec: datum · co · proč |
| Napůl hotová dlouhá práce | její `trabajos/<trabajo>/estado.md` (tabulka fází, platná rozhodnutí, záznam) |
| Něco otevřeného, co pokračuje později | `clientes-privado/tareas.md` |
| Chyba, která dala několik pokusů | poučení (`aprender`) |

**Co tam nepatří:** co už v souborech je, nebo co je důležité jen pro tento rozhovor.

**Pokud seznam vyjde prázdný a `git status` neukazuje změny:** „nic nového k uložení“ a konec. Žádný prázdný commit.

## O2 · Než začneš psát, hledej

U každého bodu prohledej (Grep) cílový soubor dvěma nebo třemi slovy z tématu. Jedna ze čtyř možností:

- **PŘIDAT:** neexistuje. Přidá se.
- **AKTUALIZOVAT:** už existuje. Upraví se to místo, aniž by se ztratil důvod („Aktualizováno 15. 3.: …“). Nikdy nový záznam za každou opravu stejného tématu.
- **NAHRADIT:** nové ruší staré. Staré se označí „NAHRAZENO <datum>: teď …“. **Nic se nemaže.**
- **NIC:** už je to řečeno stejně.

Cokoli, co přesouvá, slučuje nebo archivuje víc než materiál z tohoto sezení, se navrhne a čeká na OK.

## O3 · Zápis

- Přesná data (15. 3. 2026), nikdy „dnes“ ani „včera“.
- Kdo to řekl, pokud na tom záleží (majitel, účetní, zákazník bez jména).
- Žádné údaje zákazníků mimo `clientes-privado/`. Nikdy hesla.
- Než soubor upravíš, přečti si ho znovu: mohla na něj sáhnout jiná relace.

## O4 · Kontrola a záloha

1. `python herramientas/revisar_repo.py` (na Macu `python3`). **Pokud najde heslo nebo osobní údaje na špatném místě, commit se nedělá:** nejdřív to oprav.
2. Pokud jsi změnil Skill: `python herramientas/sincronizar_skills.py`, aby kopie pro Codex seděla.
3. `git add` **podle cesty** pro to, na co se sahalo (nikdy `git add -A`: tak neproklouzne žádný soubor, který tam nemá být).
4. **Jeden commit** se zprávou „Ordenar <datum> <čas>: <co se uložilo>“.
5. `git push`. Pokud napíše, že se větve rozešly („diverged“, „non-fast-forward“): zastav se a upozorni. Nikdy automatický merge ani vynucený push. Bez internetu: lokální commit už je uložení; řekni „uloženo lokálně, ještě je potřeba nahrát“.

Pokud majitel GitHub nepoužívá, O4 končí krokem 1: soubory už jsou v jeho složce (a v jakékoli záloze, kterou má nastavenou).

## O5 · Odpověď

```
🗂️ Uklizeno <datum> <čas>
Poučení: <n> nových · <n> aktualizovaných
Rozhodnutí: <n> (nebo „žádné“)
Kontext: <který soubor se změnil, nebo „beze změn“>
Práce: <dotčený estado.md, nebo „žádná“>
Záloha: 🟢 nahráno na GitHub · 🟡 jen lokálně: <důvod> · ⚪ bez GitHubu
K prořezání: <co viděl ke sloučení nebo archivaci, nebo „nic“>
```

## Pravidla

- Commit se dělá na požádání: „ukliď“ se počítá jako požádání. Mimo to nikdo sám commit nedělá.
- Nikdy `git add -A`, nikdy automatický merge, nikdy vynucený push.
- Nic se nemaže: staré se označí nebo přesune do `archivo/`.
- `ordenar` neprořezává: když vidí něco ke sloučení nebo archivaci, zapíše to pro prořezávání (`memoria-y-skills`).
- Když jdou spolu, nejdřív `aprender`, potom `ordenar`.
