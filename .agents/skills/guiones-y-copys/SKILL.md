---
name: guiones-y-copys
description: Píše scénáře krátkých videí (reklamy, reels) v úsecích nejvýš po 10 vteřinách a texty reklam (hlavní text, titulek, popis), z ověřeného úhlu a hlasem zákazníka. Použij ho, když někdo řekne „napiš scénář“, „udělej texty“, „text reklamy“, „5 textů pro X“, „nové háčky“, „převeď tento scénář do [styl nebo jazyk]“, „zkontroluj tento scénář“. Všechno nechá v trabajos/ a nikdy nedává cenu do videa.
---

# Scénáře a texty

Video, které prodává, je krátké, mluví jako lidé a vypráví proměnu. Tento Skill píše scénář po úsecích, text na obrazovce a text reklamy. Úhel se tady nevymýšlí: přichází z `brief-angulo-oferta` (nebo z reklamy, která už vám prodává).

## Co přichází

| Kód | Požadavek | Výstup |
|---|---|---|
| G1 | Scénáře pro sérii (3 až 5 videí) | `trabajos/<producto>/guiones.md`, jedna tabulka na video |
| G2 | Texty reklam pro nové kusy | text, titulek a popis, připravené ke vložení |
| G3 | Převod scénáře nebo textu do jiného stylu oslovení nebo jazyka | nová verze, zkontrolovaná `traductor-nativo` |
| G4 | Kontrola scénáře, který napsal někdo jiný | kontrolní seznam s tím, co neprošlo |

## O čem se nevyjednává

1. **Každý produkt kopíruje svého vítěze.** Pokud už máte video, které prodalo, jeho struktura je šablona; ne nějaká obecná. „Neposlouchejte mě: poslouchejte, co prodává.“
2. **Ověřený úhel a formát**, mezi videi jedné série se neopakují. Změnit jen háček není nové video.
3. **Žádná cena** v hlase, v textu na obrazovce ani v textu reklamy. Cena žije na stránce.
4. **Přesná výzva k akci na konci a nic po ní:** „Klikněte na tlačítko níže a [co se stane]“. Pokud zbude čas, AI pro video ho zaplní vlastními větami: scénář končí tam.
5. **Jeden styl oslovení na kus** (v češtině vykání, nebo tykání; v angličtině americká, britská nebo mezinárodní varianta). Nikdy smíchané.
6. **Nic vymyšleného:** žádná čísla o výdělcích, žádné odpočty, žádné „tisíce lidí“, pokud to není pravda. Co scénář zmiňuje (funkce, stránka, výsledek), musí v produktu existovat.
7. **Netvrdit nic o situaci diváka** („vy, kdo máte dluhy“): platformy to odmítají. Bolest se vypráví obecně, ve třetí osobě nebo v první osobě postavy.
8. **Pozitivní tón:** „aby každá koruna stála za to“, nikdy urážky ani ponižování.

## G1 · Scénář po úsecích

### Krok 1 · Přečti si šablonu

- Vítězné video produktu (přepis přes `transcribir-video`, klíčové záběry) nebo, pokud není, 3 vítězná videa konkurence, která inzerují nejdéle.
- Brief a hlas zákazníka (`brief-angulo-oferta`): háček a námitka pocházejí ze skoro doslovné věty [O].
- Produkt: všechno, co se jmenuje, se ověří.

### Krok 2 · Míry

- **Úseky nejvýš po 10 vteřinách** (tolik AI pro video vytvoří v jednom záběru): **v přirozené mluvené češtině 22 až 25 slov na úsek**; ve španělštině 28 až 31, v angličtině asi 25 až 28, v portugalštině nejvýš 23. S méně slovy AI doplňuje; s více mluví trhaně.
- Celkem 70 až 100 slov za 25 až 35 vteřin. Prodávat umí i video o 10 vteřinách.
- **Čísla v tom, co se říká, slovy** („dvaašedesát let“) a v textu na obrazovce číslicemi.
- **Celé věty v každém úseku:** střih tam, kde by se člověk nadechl, ne po každých 5 slovech.

### Krok 3 · Struktura (pokud nemáte vlastní šablonu)

Pět, které se ve videích, jež prodávají, opakují nejčastěji, abyste mohli pojmenovat řádek série:

| Šablona | Struktura |
|---|---|
| **Reference s profesí** | „Jsem X, [profese]“ → doporučení → 2 nebo 3 konkrétní úkoly, které to vyřešilo → námitka („lidi jako já, co nejsou na počítače“) → snadnost → výzva k akci |
| **Nespravedlivý kontrast** | Dva lidé, stejný problém, jednomu to trvá odpoledne a druhému 10 minut → co používá ten druhý → výzva k akci |
| **Přesvědčení, které brzdí** | „Myslel jsem, že tohle není pro mě“ → den, kdy to zkusil → výsledek → výzva k akci |
| **Drahá chyba** | Co se stane, když se to udělá špatně (obecně) → nebyla to vaše vina → jak se tomu vyhnout → výzva k akci |
| **Nejdřív hodnota** | Celá užitečná rada za 15 s → „tohle je jedna ze 40 věcí, které najdete v…“ → výzva k akci |

Ve videích, která prodávají, se obvykle objevují tři věci: odstraněná námitka „to neumím“ („aniž byste cokoli uměli, jen podle kroků“), proměna a metoda (ne seznam funkcí) a hlas v první osobě nebo s přímým oslovením, nikdy firemní („naše společnost nabízí…“ nefunguje).

### Krok 4 · Psaní

Tabulka ke každému videu:

```
## <PRODUKT · úhel · formát · styl oslovení>
Úhel: <jeden řádek> · Pochází z: <vlastní vítěz / konkurence / hlas zákazníka> · Hlas: <věk, pohlaví, tón, přízvuk>

| Úsek | Délka | Říká (přesný text) | Slova | Text na obrazovce | Co je vidět |
|---|---|---|---|---|---|
| T1 háček | 10 s | ... | 24 | ... | člověk, selfie |
| T2 | 10 s | ... | 23 | ... | produkt + malý člověk |
| T3 závěr | 10 s | ... Klikněte na tlačítko níže a stáhněte si ho. | 22 | KLIKNĚTE NA TLAČÍTKO NÍŽE 👇 | člověk |

Zmíněno z produktu: <co> → <kde to je>
```

- **Háček (0 až 3 s)** zastaví palec: věta [O] z hlasu zákazníka, konkrétní tvrzení, viditelný kontrast. V prvních 3 vteřinách žádné logo ani představování.
- **Sloupec „Text na obrazovce“ obsahuje jen doslovný text, který bude vidět.** Velikost nebo důraz patří do „Co je vidět“ (když napíšete „OBROVSKÉ“, abyste naznačili velikost, AI to tam nakreslí).
- **Odešli jste ze svého trhu,** když se objeví slova jako „podnikatelský mindset“, „škálovat“, „finanční svoboda“ u produktu, jehož publikum takhle nemluví.
- Stejný popis hlasu a člověka v každém úseku téhož videa.

### Krok 5 · Kontrola před odevzdáním

Kontrolní seznam v poslední sekci, jeden na video. Co se napsat nedalo, se řekne i s důvodem; neztratí se mlčením.

## G2 · Text reklamy

- **Nejdřív se podívej, který text dnes u toho produktu prodává.** Pokud nějaký je, vychází se z něj (přečtený znovu proti dnešní nabídce). Pokud ne, vzorec:
  - První řádek: název produktu jako výzva + přínos, ještě před „zobrazit víc“. Nic vlažného a žádné otázky typu „chcete…?“.
  - Problém popsaný obecně (odpoledne, které uteče, peníze, které si vezme někdo jiný), nikdy s tvrzením o člověku.
  - Řešení s tím, co opravdu zahrnuje: seznam ✅, dárky, celková hodnota.
  - Řádek důvěry: „💳 Jednorázová platba · ⚡ Okamžitý přístup · 🛡️ Záruka 7 dní“ (přizpůsobený vaší skutečné nabídce).
  - Závěr: „👉 Klikněte na tlačítko níže a…“.
- Titulek: nejvýš 40 znaků. Hlavní text: háček v prvních 125 znacích.
- **Pozor:** žádná cena; žádné `**` (platformy je neformátují); naléhavost jen skutečná; sociální důkaz jen se skutečným číslem; žádné tiky AI („Není to X, je to Y“, „A výsledek?“, „na další úroveň“); varianty v jedné sérii nezačínají stejně.
- **Odkaz reklamy** vede na prodejní stránku, ne na stažení.

## G3 · Do jiného stylu oslovení nebo jazyka

- V češtině z tykání na vykání: klikni → klikněte, máš → máte, stáhni si → stáhněte si, tvůj → váš. Pro publikum 40 až 60 let skoro vždycky vykání.
- Pokud už verze v tom stylu existuje, použije se slovo od slova.
- Ve španělštině: z voseo na neutrální tuteo (tenés → tienes, tocá → toca); španělština ze Španělska používá tú, „pulsa“, „ordenador“; neutrální je latinskoamerická bez místního slangu.
- Přizpůsobuje se i to, co není text: měny, jména, města, nástroje, které tam lidé používají.
- Kontroluje to `traductor-nativo`; mluvnický rod slov jako „průvodce“ nebo „kurz“ zůstává v celém videu stejný.

| Jazyk | Oslovení | Výzva k akci nahlas |
|---|---|---|
| Čeština | vy (vykání) | Klikněte na tlačítko níže a stáhněte si ho. |
| Argentina | vos | Tocá el botón de abajo para descargarla. |
| Neutrální španělština | tú bez slangu | Toca el botón de abajo para descargarla. |
| Španělsko | tú | Pulsa el botón de abajo para descargarla. |
| Angličtina | you | Tap the button below to download it. |
| Portugalština (BR) | você | Toque no botão abaixo para baixar. |

## Kontrolní seznam (odškrtává se u každého videa)

- [ ] Úhel se zdrojem; žádný neopakuje jiný v sérii.
- [ ] Struktura vítěze produktu (nebo jedna z 5 šablon, s uvedením které).
- [ ] 22 až 25 slov na desetivteřinový úsek v češtině; čísla slovy.
- [ ] Háček do 3 s, ze skutečné věty zákazníka; žádné logo na začátku.
- [ ] Odstraněná námitka „to neumím“; proměna a metoda; hlas nikdy firemní.
- [ ] Každý slib v produktu existuje. Nic vymyšleného.
- [ ] Text na obrazovce s doslovným textem; přesná výzva k akci na konci a nic po ní.
- [ ] Žádná cena, žádné „jednorázová platba“ ani „okamžitý přístup“ ve videu (v textu reklamy ano).
- [ ] Jeden styl oslovení. Nic, co tvrdí něco o situaci diváka.
- [ ] Text reklamy: název + přínos v prvním řádku, bez ceny, bez `**`, odkaz na stránku.
