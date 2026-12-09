---
name: transcribir-video
description: Převede video nebo zvuk (nahranou schůzku, hlasovou zprávu, referenční video, referenci zákazníka) na text, aby se dal shrnout, vytáhnout z něj scénář nebo přeložit. Použij ho, když někdo pošle zvukový nebo video soubor a požádá „přepiš to“, „co tam říká?“, „vytáhni scénář“, „shrň schůzku“, „přelož tohle video“. Použije Whisper v počítači, pokud je nainstalovaný; pokud ne, provede instalací nebo použitím přepisu přímo v aplikaci.
---

# Přepsat video nebo zvuk

Asistent sám zvuk neposlouchá: program na rozpoznávání řeči ho převede na text a s textem se pak pracuje.

## Krok 1 · Soubor

- Soubor v počítači (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): dejte mu cestu.
- Hlasová zpráva z WhatsAppu: exportujte ji do telefonu nebo počítače (sdílet → uložit).
- Video z internetu: pokud je vaše nebo veřejné, stáhněte ho přes `yt-dlp` (požádejte asistenta, ať ho nainstaluje: `pip install yt-dlp`); nikdy s přihlášením k sociálním sítím.
- Schůzka přes videohovor: skoro všechny aplikace (Meet, Zoom, Teams) už přepisují samy; vložte sem ten přepis a krok 2 přeskočte.

## Krok 2 · Přepis

**Varianta A · Whisper ve vašem počítači (zdarma, soukromě, instaluje se jen jednou):**

```
pip install faster-whisper
```

a asistent napíše do vaší složky `herramientas/transcribir.py` (20 řádků: otevře soubor, vybere model `small` nebo `medium`, jazyk, a zapíše text s časovými značkami). Čte přímo zvuk i video. Poprvé si stáhne model (pár minut).

- **Vždycky skutečný jazyk nahrávky** (pro češtinu `cs`). S jiným jazykem program překládá nebo se plete.
- `small` stačí, abyste věděli, co se tam říká; `medium` pro scénář, který se bude znovu používat, nebo když je tam hlasitá hudba či víc hlasů (je třikrát pomalejší).
- Orientační časy: s `small` na běžném počítači asi 20 vteřin na minutu zvuku.

**Varianta B · Bez instalace čehokoli:** aplikace na poznámky v telefonu nebo diktafon v počítači často přepisují; také diktování v systému. Vložte text.

**Varianta C · Online služba:** soubor nahraje třetí straně; nepoužívejte ji pro schůzky s údaji zákazníků.

## Krok 3 · Úklid před použitím

Rozpoznávání řeči chybuje u jmen, značek a hovorových tvarů. Než text ukážete, opravte:

- Vlastní jména a značky (porovnejte s tím, co o tématu víte).
- Špatně slyšená nebo slepená slova a chybějící háčky a čárky.
- Hovorové tvary: obecnou češtinu („dobrej“, „mlíko“) nechte, jen pokud ji člověk opravdu používá a jde o doslovnou citaci; jinak spisovně. V jednom textu se tvary nemíchají.
- Co není jasné, se nehádá: zůstane, jak to vyšlo, s `[?]`.
- S časovými značkami spojte úseky useknuté uprostřed věty.
- Věty, které si program vymyslí přes hudbu nebo ticho („děkuji za pozornost“, „titulky vytvořil…“): pryč.

## Krok 4 · Práce s textem

- **Schůzka:** `resumen-de-reunion` → zápis s rozhodnutími a úkoly (`plantillas/acta-de-reunion.md`).
- **Referenční video:** `viralidad` (rozbor) nebo `guiones-y-copys` (šablona).
- **Překlad:** nejdřív přepsat v původním jazyce a uklidit; potom přeložit text. Nikdy po programu nechtějte cílový jazyk. Do češtiny podle publika: vykání, nebo tykání; do angličtiny americká, nebo britská.
- **Hlasová zpráva s požadavkem:** odpovězte na požadavek, neukazujte celý přepis.

## Krok 5 · Odevzdání

- Krátké (minutové video): rovnou čistý text.
- Dlouhé (víc než stránka): do `trabajos/transcripciones/RRRR-MM-DD-<tema>.txt` a do chatu závěr a první řádky.
- Pokud nahrávka obsahuje údaje zákazníků (schůzka se jmény a částkami): soubor jde do `clientes-privado/` a neposílá se přes Telegram ani e-mailem.
