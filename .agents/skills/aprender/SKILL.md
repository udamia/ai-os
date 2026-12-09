---
name: aprender
description: Poučení ze sezení. Projde rozhovor a hledá chyby, věci, které vyšly až po několika pokusech, a opravy od majitele; každou zapíše jako poučení se signálem („chystáš se udělat X → zastav se“), očísluje je a uloží do memoria/lecciones.md tak, že přidá nové, posílí existující nebo ho nahradí. Použij ho, když někdo řekne „nauč se to“, „co jsme se naučili?“, „vytáhni poučení“, „ať se to neopakuje“, „zapiš tu chybu“, po něčem, co se nepovedlo, a před „uklidit“ (ordenar). Je to plná verze lecciones-del-dia.
---

# Učit se: každá chyba se platí jen jednou

Z každé chyby se stane poučení s varováním: „když se chystáš udělat tohle, přečti si nejdřív tohle“. Je to jeden ze tří mechanismů, které udržují mozek naživu (uklidit, učit se, prořezat: `memoria-y-skills`).

## AP1 · Najdi kandidáty

Projdi rozhovor a zapiš si:

- Chybu asistenta: špatný údaj, pravidlo, které se nepoužilo, příkaz, který selhal z důvodu, kterému se dalo předejít.
- Opravu od majitele („ne, takhle ne“, „říkal jsem ti, že…“).
- Něco, co vyšlo až po několika pokusech.
- Chybu na straně majitele, které mohl asistent předejít tím, že by varoval nebo zastavil.

**Počítá se jen tehdy, když by budoucí asistent po jeho přečtení udělal něco jinak.** Co už říká nějaké zapsané pravidlo a jen se nepřečetlo, není nové poučení: je to opakování toho existujícího (AP3).

## AP2 · Napiš a ukaž

Každý kandidát s číslem a čtyřmi řádky:

```
L<n> · <téma několika slovy>
Co se stalo: <fakt, s datem>
Proč: <příčina, ne příznak>
Jak se tomu vyhnout: <pravidlo>
Signál: <chystáš se udělat X → zastav se a Y>
Kam patří: <nové poučení | posiluje L<m> | nahrazuje L<m> | pravidlo v AGENTS.md | nějaký Skill>
```

**Co se uloží samo a na co se ptá:**
- Poučení, která systém zrychlují (méně kroků pro majitele, méně opakovaných otázek, méně zaseknutí), **se uloží bez ptaní** a ukážou se na konci: „pokud je některé špatně, řekněte mi které a smažu ho“.
- Poučení, která majiteli přidávají krok navíc nebo se dotýkají pevného pravidla v `AGENTS.md`, **se nejdřív ukážou** a zapíšou se, jen když je majitel potvrdí: „Která mám uložit? Klidně i žádné.“ Co se nepotvrdí, se nezapíše.

## AP3 · Než začneš psát, hledej

Prohledej (Grep) `memoria/lecciones.md` podle tématu.

- **Žádné podobné není → PŘIDAT:** poučení ve formátu níže.
- **Je tam jedno, které říká totéž → POSÍLIT:** přidej případ s datem a zvyš počítadlo.
- **Je tam jedno, které říká opak → NAHRADIT:** staré se označí „NAHRAZENO L<n> dne <datum>“. Nic se nemaže.
- Pokud jde o pravidlo nějakého postupu, patří i do Skillu toho postupu, do kroku, kde se používá.

Formát v `memoria/lecciones.md`:

```
### L<n> · <téma> · <datum> · kolikrát: 1
Signál: Když se chystáš <X>, zastav se a <Y>.
Proč: <co se stalo a kdy>.
Jak: <konkrétní krok>.
```

## AP4 · Žebříček

| Kolikrát se to muselo říct | Co se udělá |
|---|---|
| 1 | Poučení v `memoria/lecciones.md` |
| 2 | `kolikrát: 2` a **navrhne se řádek do `AGENTS.md`** (upravuje se s OK majitele) |
| 3 | `kolikrát: 3` a **navrhne se pojistka**: kontrola ve skriptu, povinný krok ve Skillu nebo automatická připomínka. Pravidlo, které se musí opakovat třikrát, se nevyřeší tím, že se napíše lépe |

## AP5 · Strop

`memoria/lecciones.md` nemá víc než zhruba 60 platných poučení. Když se k tomu blíží, před přidáním: poučení, která už hlídá nějaký skript, se přesunou do sekce „Už automatická“; dvě se stejnou příčinou se sloučí; ta, která se 90 dní neopakovala, jdou do „Historie“. Dělá to prořezávání (`memoria-y-skills`), s OK majitele.

## AP6 · Závěr

```
🧠 Poučení <datum>
Uloženo: L<n> nové · L<m> posiluje L<k> (podruhé)
Neuloženo: L<j>
K rozhodnutí: <navržený řádek do AGENTS.md nebo pojistka, pokud nějaká je>
```

Tento Skill nedělá zálohu (commit): dělá ji `ordenar`. Když jdou spolu, nejdřív `aprender` a potom `ordenar`.

## Pravidla

- Nikdo se neobviňuje: poučení je tu proto, aby to systém neopakoval.
- V poučení žádné údaje zákazníků ani hesla.
- Přesná data (15. 3. 2026), nikdy „včera“.
- Poučení je signál, ne odstavec: když se nevejde do 4 řádků, žádá si pojistku, ne víc textu.
