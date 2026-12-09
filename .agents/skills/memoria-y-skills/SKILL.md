---
name: memoria-y-skills
description: Ten, který učí, jak psát všechno ostatní. Co patří do paměti a co ne (a co do AGENTS.md, do contexto/, do Skillu, do estado.md nebo do decisiones/), jak se píše a aktualizuje poučení, jak funguje prořezávání (duplicity, prošlé věci, rozpory), estado.md pro návrat k dlouhé práci a jak napsat nový Skill (hlavička, spouštěče, kroky, zastávky, verze). Použij ho, když někdo řekne „ulož si to“, „pamatuj si, že“, „tohle je pravidlo“, „ukliď paměť“, „udělej Skill na X“, „udělej z toho Skill“, „jak se vrátím k X“, a před vytvořením nebo úpravou jakéhokoli SKILL.md.
---

# Paměť a Skilly

Aby se naučené neztratilo, žilo na jediném místě a každá relace ho našla a použila stejně.

## 1 · Kam co patří (než začneš psát, vyber místo)

| Co to je | Kam to patří |
|---|---|
| Oprava nebo přání majitele, které platí pro mnoho úkolů | `memoria/lecciones.md` (Skill `aprender`) |
| Údaj o firmě (cena, otevírací doba, pravidlo, nástroj) | `contexto/ficha-del-negocio.md` nebo příslušná stránka v `contexto/` |
| Kdo je majitel, jak pracuje, jaké chce odpovědi | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Pokyn, který musí mít každá relace vždycky načtený | `AGENTS.md` (a `CLAUDE.md` ho importuje). S OK majitele |
| Dlouhé podrobnosti něčeho (ceník, postup, příručka) | `referencias/` |
| Know-how úkolu, který má začátek a konec | **Skill** (sekce 4) |
| Postup dlouhé práce | `trabajos/<trabajo>/estado.md` (sekce 3) |
| Rozhodnutí, na kterém záleží | `decisiones/registro.md`, na konec, nikdy se nemaže |
| Co je otevřené k udělání | `clientes-privado/tareas.md` |

**Nikdy do paměti ani do `contexto/`:** údaje zákazníků (patří do `clientes-privado/`, která se nenahrává), hesla ani tokeny (patří do `.env`), co se dá zjistit přečtením souborů, čísla za daný den.

**Kdy ukládat:** když majitel něco opraví, potvrdí pravidlo nebo řekne „pamatuj si“, a když se objeví stálý údaj, který další relace potřebuje a sama nezjistí. Ne u každé drobnosti.

## 2 · Tři mechanismy (aby mozek nechátral)

| Mechanismus | Co to je | Jak se tu dělá |
|---|---|---|
| **Uklidit** | Při zavření každé relace jde nové do svého souboru, s datem a zdrojem | Skill `ordenar` |
| **Učit se** | Z každé chyby je poučení s varováním: „když se chystáš udělat tohle, přečti si tohle“ | Skill `aprender`; pokud patří k nějakému postupu, i do jeho Skillu |
| **Prořezat** | Pravidelná kontrola, která odstraní staré, sloučí opakované a označí rozporné | Tento Skill, sekce 5, jednou za měsíc |

## 3 · estado.md pro návrat k dlouhé práci

Asistent, který začíná znovu, nevidí chat. Každá práce delší než jedna relace má `trabajos/<trabajo>/estado.md` se třemi bloky:

1. **Tabulka fází** se semaforem a datem (🟢 hotovo · 🟡 čeká na majitele · 🔴 zaseknuté · ⚪ nezačato · ⏸️ záměrně pozastaveno).
2. **Platná rozhodnutí, nejvýš 15 řádků:** název, rozsah, co je schválené. Nové přepisuje staré. Je to jediné, co je potřeba přečíst, aby se dalo navázat.
3. **Záznam:** jeden řádek na událost, s datem, časem a původem („15. 3. 10:40 (majitel, v chatu): obálka schválena, varianta B“).

Píše se při otevření a zavření každé zastávky, když se něco vybere a když skončí fáze. Co se zamítne, jde do `descartados/`. „Pokračujme s X“ = přečti `estado.md` a pošli kartu s tím, co je hotové, která zastávka je otevřená a co je potřeba.

**Rozdíl:** paměť drží, jak se pracuje; `estado.md` drží, kde tahle práce skončila.

## 4 · Jak napsat Skill

### Předtím
1. Neexistuje už podobný? (`ls .claude/skills/`). Pokud ano, vylepši ten.
2. Seber zdroje: poučení k tématu, sousední Skilly, skripty, které už existují, co říkají `estado.md` skutečných prací.
3. Vyznač hranici se sousedy: co dělá tento a co nechává každému z ostatních. Když nějaký krok už pokrývá jiný, zavolá se, nekopíruje se.

### Složka a hlavička
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. Vlastní skripty patří do `scripts/` uvnitř té složky; pokud je používá víc Skillů, do `herramientas/`.

```
---
name: <stejné jako složka>
description: <co dělá, jednou nebo dvěma větami>. Použij ho, když někdo řekne „<přesná věta>“, „<další>“, <situace bez věty>.
---
```

**O tom, jestli se Skill spustí, rozhoduje `description`:** obsahuje věty tak, jak je říká majitel, v uvozovkách, a situace. Nejvýš 1 024 znaků. Uvnitř `description` nepoužívej dvojtečku s mezerou za ní (rozbila by hlavičku): místo ní čárku nebo středník.

### Tělo
1. **Kdy se používá a kdy ne** (a který Skill použít v tom případě).
2. **Co vyjde a kdy je hotovo.**
3. Očíslované **kroky**: co se čte, co se spouští (přesný příkaz), co vyjde. **Zastávky 🛑 s kódem:** co se ukáže, co majitel odpoví, kdo rozhoduje.
4. **Pravidla a kontrolní seznam**, který se odškrtává bod po bodu. Pevná pravidla z `AGENTS.md` se ve Skillu nezmírňují.
5. **Vylepšení:** verze a opravy, každá na jeden řádek.

Pokud se používá přes chat z telefonu: krátký formát, jeden údaj na řádek, očíslované možnosti.

### Po dokončení
1. Pokud je tam skript: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (kopie pro Codex).
3. `python herramientas/revisar_repo.py`.
4. Řádek v `AGENTS.md`, pokud majitel potřebuje vědět, že existuje (s jeho OK).

### Verze
- **0.1 koncept:** napsaný ze zdrojů, bez oprav od majitele.
- **0.x vyzkoušený:** majitel požádal o zkoušku nanečisto („řekni mi, jak bys to udělal, nic nedělej“) a opravil ho.
- **1.0:** proběhl na skutečném požadavku a dopadl dobře.

## 5 · Prořezávání (jednou za měsíc, 20 minut)

Projdi `memoria/lecciones.md`, `AGENTS.md`, `contexto/` a Skilly a hledej:

| Zjištění | Co se navrhne |
|---|---|
| Dvě poučení, která říkají totéž | Sloučit do úplnějšího; druhé se označí „sloučeno do L<n>“ |
| Prošlé poučení (mělo datum konce) | „PROŠLO <datum>“ a přesun do sekce Historie |
| Dvě, která si odporují | Zapíše se k oběma („v rozporu s L<n>: platí …“); vyhrává novější od majitele; pokud to není jasné, zeptej se |
| Poučení, které už hlídá skript nebo Skill | Do „Už automatická“, s tím, co ho hlídá |
| Skill nepoužitý 60 dní | Kandidát do `archivo/` (nemaže se) |
| Uvedená cesta, která neexistuje | Opraví se nebo odstraní |
| Kontext, na který se víc než 60 dní nesáhlo | Navrhni `entrevistame` k tomu tématu |

Každé zjištění je očíslovaný návrh, jeden po druhém, s OK majitele. Nic hromadně. Archivovat není mazat: přesouvá se do `archivo/memoria/<fecha>/`.

**Počítá se, co se měří, ne pocit:** před a po, kolik platných poučení, kolik duplicit, kolik nefunkčních cest. Zapisuje se do `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Zkoušky nanečisto (jak se Skill trénuje)

1. Majitel požádá o něco konkrétního: „nanečisto: připrav nabídku na rekonstrukci kuchyně“.
2. Asistent krok za krokem vysvětlí, jak by to udělal, **aniž by cokoli dělal:** co by četl, na co by se ptal (jen na to, co sám nezjistí), která zastávka je první, jak dlouho to trvá.
3. Majitel opraví. Každá oprava jde do Skillu (sekce „Vylepšení“) a pokud platí i pro jiné úkoly, do poučení.
4. Skutečný požadavek: použije se a zapíše se, co se opravilo.
5. Plánovat jen na požádání a s vyzkoušeným Skillem.
