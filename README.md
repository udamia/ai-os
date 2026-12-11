# Váš druhý mozek s AI

Složka, ve které je všechno připravené tak, aby Claude Code (nebo Codex) fungoval jako **váš asistent pro podnikání od prvního dne**: ví, kdo jste, co prodáváte, kolik si účtujete a jak mluvíte; zná vaši profesi; každé ráno vám řekne, co je potřeba udělat; nastaví vám WhatsApp, aby odpovídal s vašimi cenami; a za jedno odpoledne vám postaví prodejní stránku.

Programovat umět nemusíte. Jsou to 4 kroky a napoprvé zhruba 40 minut.

---

## Krok 0 · Co budete potřebovat (5 minut)

- **Placený účet Claude** (tarif Pro nebo vyšší). S bezplatným účtem Claude Code nefunguje.
- **Aplikaci Claude v počítači** (Windows nebo Mac), která má kartu **Code**. Pokud dáváte přednost Codexu (ChatGPT), funguje to také: viz „S Codexem“ níže.
- **Python:** teď ho nepotřebujete. Až ho bude nějaký Skill potřebovat (ranní upozornění, kontrola před nahráním), Claude vám to řekne a provede vás instalací z python.org za 3 minuty.
- **GitHub:** nepovinný. Repozitář je veřejný a stáhnete ho i bez účtu; účet se hodí jen tehdy, když chcete mít zálohu svého mozku (na konci této stránky).

Kolik který krok trvá: Krok 1, 5 až 10 minut · Krok 2, 1 minuta · Krok 3, 15 až 20 minut · Krok 4, 5 minut.


---

## Instalace ve 4 krocích

### 1 · Stáhněte složku a otevřete ji (5 až 10 minut)

Claude Code pracuje **uvnitř složky**: nejdřív vyberete složku a teprve potom píšete. Proto má tento krok tři části.

**1a · Otevřete Claude Code ve složce Dokumenty.** V aplikaci Claude na kartě **Code** klikněte na „open folder“ (nebo „choose project“) a vyberte **Dokumenty**.

**1b · Vložte tuto zprávu:**

```
Stáhni větev „cs“ repozitáře https://github.com/udamia/ai-os (českou verzi) do nové složky s názvem mi-cerebro, tady v Dokumentech. Pokud nemám nainstalovaný git, stáhni zip větve „cs“ (https://github.com/udamia/ai-os/archive/refs/heads/cs.zip), rozbal ho a složku ai-os-cs přejmenuj na mi-cerebro. Až skončíš, napiš mi „hotovo: teď zavřete Claude Code a otevřete ho znovu uvnitř mi-cerebro“ a nic dalšího nedělej.
```

**1c · Zavřete a otevřete znovu uvnitř `mi-cerebro`.** Tohle je ta důležitá část: Skilly (`/empezar` a dalších 52) existují jen tehdy, když je Claude Code otevřený **uvnitř** této složky. Vraťte se na kartu Code, „open folder“, a vyberte `Dokumenty > mi-cerebro`. Napište:

```
/empezar
```

Pokud se `/empezar` neobjeví, jste o složku výš: zavřete a otevřete znovu uvnitř `mi-cerebro`.

**Bez gitu a bez vkládání čehokoli:** otevřete repozitář v prohlížeči, přepněte na větev `cs`, zelené tlačítko **Code > Download ZIP**, rozbalte ho v `Dokumenty` a složku `ai-os-cs` přejmenujte na `mi-cerebro`. Pak krok 1c.

📹 **Video 1 · „Stáhněte složku a otevřete ji“ (60 s).** Scénář: *„Otevřete Claude, kartu Code, vyberete Dokumenty. Vložíte zprávu. Claude stáhne složku a napíše vám ‚hotovo‘. A teď to důležité: zavřete, otevřete znovu a vyberete mi-cerebro. Napíšete /empezar. Když se neobjeví, jste o složku výš: zavřete a vraťte se do mi-cerebro.“*

### 2 · Vyberte svou profesi (1 minuta)

Claude vám ukáže očíslovaný seznam (účetní, advokát, lékař, architekt, obchodník, řemeslník, podnikatel… celkem 18) a zeptá se, který má k vaší profesi nejblíž. Řeknete číslo. Tím se zapne Skill vaší profese: co děláte každý den, typické zprávy, dokumenty a co se podle zákona nedělá.

📹 **Video 2 · „Vaše profese“ (30 s).** Scénář: *„Ukáže vám seznam. Řeknete ‚číslo 8, obchodník‘. Claude si přečte Skill pro obchodníka a od té chvíle přemýšlí jako asistent obchodu: ceny, sklad, doprava, akce.“*

### 3 · Povězte mu o svém podnikání, jen jednou (15 až 20 minut)

Asi 15 krátkých otázek, **jedna po druhé**: vaše jméno, co prodáváte, vaše ceny, otevírací doba, jak vám lidé platí, na co se vás pořád ptají, jak píšete. Každá odpověď se hned uloží do `contexto/`. Když vás to unaví, přestaňte a pokračujte později větou „pokračujme s empezar“.

📹 **Video 3 · „Vaše podnikání“ (60 s).** Scénář: *„Jedna otázka po druhé. Odpovídáte, jako byste mluvili s někým novým, kdo s vámi začíná pracovat. Na konci vám ukáže celou kartu: ceny, otevírací dobu, pravidla, časté dotazy. Všechno v jednom souboru, který pak používá na všechno.“*

### 4 · Hotovo: funguje to (5 minut)

Až skončí, Claude vám ukáže **ranní upozornění** (co máte vybrat, komu napsat, co vám propadá; k tomu nainstaluje Python, pokud ho nemáte, a provede vás tím), připraví vám **odpovědi pro WhatsApp** s vašimi cenami, které vložíte do WhatsApp Business, a řekne vám, jak si kdykoli řeknete o **prodejní stránku**. Zavřete, otevřete znovu uvnitř `mi-cerebro` a napište: **Jak na tom jsme?**

📹 **Video 4 · „Funguje to“ (60 s).** Scénář: *„Zavřete a otevřete. ‚Jak na tom jsme?‘ a řekne vám, co dnes udělat. ‚Připrav cenovou nabídku pro paní Novákovou na vyčištění nádrže na vodu‘ a sestaví ji s vašimi cenami. ‚Nastav mi odpovědi pro WhatsApp‘ a nechá je připravené. Nic se neodešle bez vašeho OK: vždycky se nejdřív podíváte vy.“*

**S Codexem (ChatGPT):** otevřete v počítači aplikaci ChatGPT, v nabídce vyberte **Codex** a otevřete složku `mi-cerebro`. Skilly jsou v `.agents/skills/`: napište „použij skill empezar“ (nebo `$empezar` v terminálu).

---

## Co je uvnitř

| Složka nebo soubor | Co to je | Sáhnete na to… |
|---|---|---|
| `AGENTS.md` | **Příručka vašeho asistenta.** Kdo jste, jak s vámi mluví, co nikdy nedělá, kde co je. Čtou ji Codex i Claude Code | Vyplní ji `empezar`; později, když se změní nějaké pravidlo |
| `CLAUDE.md` | Říká Claude Code „přečti si AGENTS.md“ a k tomu to, co platí jen pro Clauda | Skoro nikdy |
| `contexto/` | Vaše informace: **karta firmy** (ceny, otevírací doba, pravidla, časté dotazy), kdo jste, váš styl psaní, vaše priority | Vyplní ji `empezar`; vy, když se změní cena |
| `profesiones/` | Rejstřík **18 Skillů podle profese** | Jeden vyberete v `empezar` |
| `.claude/skills/` | **52 Skillů** (postupy krok za krokem): nastavení, ranní upozornění, WhatsApp, prodejní stránka, 30 pro podnikání a 18 podle profese | Napište `/` a název, nebo se zeptejte vlastními slovy |
| `.agents/skills/` | Tytéž Skilly pro Codex | Stejně: patří k sobě |
| `.claude/agents/` | **7 subagentů**: kontrolor konceptů, rešeršista, třídič faktur, kontrolor pravidel, kontrolor prodejní stránky, auditor obsahu, rodilý překladatel | „Použij revisor-de-landing na…“ |
| `asistentes/` | **20 hotových asistentů** (e-maily, zákazníci, nabídky, úřední věci, jídelníček, cesty…), které použijete tady nebo zkopírujete do projektu v ChatGPT, Claude nebo Gemini | Vyberte si jednoho a používejte ho |
| `agentes/` | **16 agentů** s profilem a pokynem, k naplánování (nezodpovězené nabídky, zítřejší schůzky, recenze, termíny, upozornění každé ráno…) | Vyberte si jednoho a naplánujte ho |
| `tareas-programadas/` | Naplánované šablony pro Claude, ChatGPT, Gemini nebo Grok a ranní upozornění | Když chcete, aby něco běželo samo |
| `plantillas/` | **Tabulky, aby podnikání běželo samo:** cenová nabídka, sledování zákazníků, platby a termíny, úkoly, pokladna, reklamace, nevyřízené věci, faktury pro účetní, recenze, obsah na týden, zápis ze schůzky, plán týdne | Kopírují se do `clientes-privado/` nebo `trabajos/` |
| `whatsapp/` | **WhatsApp, který odpovídá** s vašimi cenami a vaším způsobem řeči, ve 3 úrovních: hotové odpovědi (dnes), automatizace přes Make/Zapier/n8n a oficiální API (jedno odpoledne) a bot, který píše s Claudem | `whatsapp/LEEME.md` |
| `landing/` | **Vaše prodejní stránka za jedno odpoledne:** šablona, jak ji vyplnit, jak ji zkontrolovat a jak ji zdarma zveřejnit | `landing/LEEME.md` |
| `telegram/` | Mluvte se svým mozkem z telefonu a dostávejte upozornění | Když chcete upozornění v telefonu |
| `apis/` | Vyzkoušení API klíče (jen pokud ho potřebuje nějaký váš program) | Skoro nikdy |
| `herramientas/` | `revisar_repo.py` (kontrola před nahráním: žádné klíče, žádné osobní údaje na špatném místě), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py` a návody, jak sestavit PDF a předat soubor | Spouští je váš asistent |
| `referencias/` | Vaše referenční seznamy a dokumenty a `conectores.md`: co propojit (Gmail, Kalendář, Disk, Notion) a jak všechno používat z telefonu | Když něco přidáte |
| `decisiones/registro.md` | Co se rozhodlo a proč. Jen se připisuje na konec | Při každém důležitém rozhodnutí |
| `memoria/lecciones.md` | Pravidla, která vznikla z vašich oprav | Vyplňuje ho váš asistent, s vaším OK |
| `trabajos/` · `archivo/` | Co váš asistent vytvoří · Staré věci (nic se nemaže: přesouvá se) | Čtete to vy |
| `clientes-privado/` | **Údaje vašich zákazníků** (sledování, platby, pokladna, reklamace, nevyřízené věci, úkoly). Vytvoří ji `empezar`. **Nenahrává se na GitHub** | Váš asistent, s vaším OK |
| `.gitignore` · `.claude/settings.json` | Co se nikdy nenahrává · Co Claude Code nesmí číst ani ukazovat (vaše klíče) | Nikdy je nemažte |

---

## Skilly podle toho, co dělají

**Začátek a údržba:** `empezar` · `manana` (upozornění každé ráno) · `aprender` (poučení; zkratkou je `lecciones-del-dia`) · `ordenar` (uložit a zazálohovat) · `entrevistame` · `mejorar-una-tarea` (úkol týdne) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Zákazníci a peníze:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Prodej:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Obsah a sociální sítě:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Digitální produkty:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Podle profese:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

V Claude Code: `/` a název. V Codexu: „použij skill X“ nebo `$X`. Nebo se zeptejte vlastními slovy: když se Skill hodí, použije ho sám.

---

## Pravidla, o kterých se nevyjednává (už jsou v AGENTS.md)

1. Cokoli se odesílá, maže, zveřejňuje nebo platí, schvalujete vy. Jedno OK platí jen pro tu jednu věc a ten jeden okamžik.
2. E-maily a zprávy zákazníkům zůstávají jako koncepty.
3. **Nikdy** žádné klíče, hesla ani tokeny v této složce. Patří do souboru `.env`, který se nenahrává (viz `.env.ejemplo`).
4. Skutečné údaje zákazníků patří do `clientes-privado/`, která se také nenahrává.
5. Ceny se berou z karty firmy. Co tam není: [doptat se]. Nikdy nic vymyšleného.
6. Staré věci se nemažou: přesouvají se do `archivo/`.
7. Lékařské, právní, účetní nebo finanční rady: koncepty a podklady; rozhodnutí a podpis jsou vaše.

---

## Z telefonu

Tři způsoby (podrobnosti v `referencias/conectores.md`):

- **Aplikace Claude** (iOS a Android), karta **Code**: vidíte a řídíte své relace. S **Remote Control** (`/remote-control` v počítači) ovládáte z telefonu relaci, která běží v počítači, s vašimi soubory.
- **Telegram:** bot, který vám odpovídá s vaším mozkem, dokud je počítač zapnutý (`telegram/LEEME.md`), a ranní upozornění, které vám přijde, i když s ním nemluvíte.
- **WhatsApp:** s vaším mozkem nemluví; je to váš WhatsApp, který odpovídá zákazníkům (`whatsapp/`).

---

## Záloha na GitHubu (nepovinná)

Pokud chcete mít mozek zazálohovaný: založte si účet na GitHubu, nainstalujte **GitHub Desktop** a v něm použijte **File > Add local repository** se složkou `mi-cerebro`; potom **Publish repository** se zaškrtnutým **Private**. Od té chvíle, kdykoli budete chtít uložit, to udělá Skill `ordenar` (a předtím spustí kontrolu):

```
python herramientas/revisar_repo.py
```

(Na Macu `python3`.) Musí napsat **VŠE V POŘÁDKU**. Pokud na něco upozorní, je to skoro vždycky klíč vložený tam, kam nepatří, údaje zákazníků mimo `clientes-privado/` nebo nevyplněná [hranatá závorka].

---

## Až budete chtít dál

Váš druhý mozek už se 4 kroky pracuje. A má po ruce ještě víc, kdykoli budete chtít. Napište:

```
/ver-opciones
```

Uvidíte každou možnost s tím, k čemu vám je, s příkladem a s tím, co napsat. Jsou také v souboru **`opciones.html`** ve vaší složce: otevře se dvojklikem.

| Co chcete mít… | Napište |
|---|---|
| Svou prodejní stránku, zveřejněnou | `/configurar-pagina` |
| WhatsApp, který odpovídá s vašimi cenami | `/configurar-whatsapp` |
| Svého asistenta na Telegramu, z telefonu | `/configurar-telegram` |
| Instagram: uvidíte příspěvek, řeknete ano a vyjde | `/configurar-instagram` |
| Připomínky plateb, telefonátů a termínů | `/configurar-recordatorios` |
| Svůj e-mail a kalendář v ranním upozornění | `/configurar-correo` |
| Agenty, kteří vám nechají práci připravenou | `/configurar-agentes` |
| Asistenta na každé téma | `/configurar-asistentes` |
| Aplikaci Claude v telefonu, propojenou | `/configurar-celular` |
| Soukromou kopii své složky | `/configurar-copia` |
| Svou knihu nebo průvodce v prodeji | `/configurar-producto` |
| Svou aplikaci Meta, pro WhatsApp a Instagram | `/configurar-meta` |
| Víc úkolů najednou, ve VS Code | `/configurar-experto` |

Asistent jde s vámi, krok za krokem. V Codexu s `$`: `$configurar-telegram`.

**Chcete-li nejnovější verzi své složky**, řekněte mu: „aktualizuj můj mozek“. Vaše informace zůstanou, jak jsou. Když to váš asistent nezná, vložte mu tohle:

```
Stáhni https://raw.githubusercontent.com/udamia/ai-os/cs/herramientas/actualizar.py do složky herramientas mého mozku, spusť python herramientas/actualizar.py, řekni mi, co přináší, a s mým OK ho spusť znovu s --hacer.
```

---

## Když něco nefunguje

| Když se stane tohle… | Zkuste tohle |
|---|---|
| Neobjeví se `/empezar` | Jste o složku výš. Zavřete a otevřete Claude Code **uvnitř** `mi-cerebro` (krok 1c). Pokud se ani tak neobjeví, napište „použij skill empezar“ |
| Claude nečte moje pravidla | To samé: otevřete ho uvnitř `mi-cerebro`, ne v Dokumentech |
| Po napsání `/` nevidím své Skilly | Každý musí být v `.claude/skills/<název>/SKILL.md` a `name` musí být stejné jako složka. Řekne vám to `python herramientas/revisar_repo.py` |
| Codex nevidí Skilly | `python herramientas/sincronizar_skills.py` je zkopíruje do `.agents/skills/` |
| Píše, že nemůže najít `python` | Požádejte Clauda: „nainstaluj mi Python a vysvětli mi, co to je“. Nebo z python.org (ve Windows zaškrtněte „Add python.exe to PATH“; na Macu pište `python3`) |
| Ranní upozornění píše „Chybí: cobros.csv“ | Zkopírujte šablony do `clientes-privado/` pod názvy, které ukazuje (dělá to `empezar`, krok 3) |
| GitHub Desktop chce nahrát `.env` nebo `clientes-privado/` | Nenahrávejte to. Zkontrolujte, že je ve složce pořád `.gitignore` |
| Nevím, co můj asistent udělal | „Řekni mi v krátké tabulce, co jsi tento týden udělal“ |

Aplikace se často mění: pokud se nějaké tlačítko jmenuje jinak, hledejte to nejpodobnější. To důležité v této složce (příručka, váš kontext, vaše postupy) funguje dál.

---

© UDAMIA · Licence k užití v `LICENCIA.md`.
