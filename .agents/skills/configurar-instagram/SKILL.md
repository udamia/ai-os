---
name: configurar-instagram
description: Připojí profesionální účet na Instagramu přes oficiální API od Meta a zveřejňuje fotky, karusely a reels poté, co ukáže, jak vypadají, i s kalendářem na týden. Naučí také cestu bez připojování, přes Meta Business Suite. Použije se jen tehdy, když někdo napíše příkaz /configurar-instagram (v Codexu $configurar-instagram). Zmínka o Instagramu v rozhovoru ho nespustí.
disable-model-invocation: true
---

# Váš Instagram s asistentem

Na konci uživatel řekne „zveřejni fotku dnešní práce“, uvidí, jak vypadá, a po jeho ano vyjde na jeho účtu.

**Jak pracuješ:** jeden krok na zprávu a čekáš na jeho „hotovo“. Začni příkazem `python instagram/publicar.py --revisar` (na Macu `python3`): pokud je účet už připojený, jdi rovnou na „Zveřejnit“.

Popiš mu každou cestu na jednom řádku a pokračuj tou, kterou řekne:
- **Přes Meta Business Suite:** ty příspěvek připravíš a on ho nahraje nebo naplánuje na den a hodinu. Pár minut.
- **Připojeno:** ty ho připravíš, ukážeš a po jeho ano zveřejníš. Půl hodiny nebo o něco víc, jen jednou.

## Přes Meta Business Suite

1. V počítači ať jde na https://business.facebook.com s účtem Facebook nebo Instagram své firmy.
2. Ty necháš fotky a text v `trabajos/instagram/`, připravené ke zkopírování (Skill `contenido-organico`).
3. **Plánovač > Vytvořit příspěvek**: vybere Instagram, nahraje fotky, vloží text a zvolí **Zveřejnit** nebo **Naplánovat** s dnem a hodinou.

## Připojeno

### Krok 1 · Jeho účet
Na Instagramu: **Nastavení > Typ účtu a nástroje > Přepnout na profesionální účet** (Firma nebo Tvůrce, je to zdarma). A účet ať je **veřejný**.

### Krok 2 · Jeho aplikace Meta
Pokud ji nemá, projdi `/configurar-meta` s částí o Instagramu a vrať se. Na zveřejňování na vlastním účtu tato aplikace stačí, bez schvalování u Meta.

### Krok 3 · Klíč
1. Na https://developers.facebook.com/apps jeho aplikace > **Instagram > API setup with Instagram login** > **Generate token** vedle jeho účtu > přihlásí se > přijme oprávnění > zkopíruje klíč.
2. Spusť `python instagram/publicar.py --abrir-llave`: otevře se okno, vloží klíč a stiskne Enter. Zůstane uložený v jeho počítači, jen pro něj. Odtud se obnoví sám při každém zveřejnění; když uplynou dva měsíce bez zveřejnění, vytvoří si tímto krokem nový.
3. `python instagram/publicar.py --revisar` ukáže název jeho účtu.

Když se klíč objeví v chatu, ať vytvoří nový: ten platný tak má jen on.

## Zveřejnit (vždycky v tomto pořadí)

1. Připrav text podle Skillu `contenido-organico`, tónem z karty, a ulož ho do `trabajos/instagram/texto.txt`.
2. Fotky: nejdřív jeho vlastní. Na výšku 1080 × 1350 nebo čtvercové 1080 × 1080. Když obrázek nebo video vznikly pomocí AI, přidej `--ia`: Instagram to u příspěvku ukáže.
3. `python instagram/publicar.py preparar <fotka, fotky nebo video> --texto trabajos/instagram/texto.txt`. Otevře se náhled.
4. Zeptej se: „Mám to takhle zveřejnit?“. Když se něco mění, opravíš to a připravíš znovu.
5. **Jen s ano k tomuto náhledu:** `python instagram/publicar.py publicar "<složka>" --ok <kód>`. Jedno ano platí pro tento příspěvek. Když se potom něco změnilo, program chce, aby se na něj podíval znovu.
6. Dej mu odkaz. Poprvé ať otevře svůj profil na jiném telefonu a uvidí příspěvek zveřejněný.

Napoprvé `ensayar "<složka>"` pošle všechno na Instagram a zastaví se těsně před zveřejněním.

## Kalendář na týden

„Připrav obsah na týden“: Skill `contenido-organico` vyplní `plantillas/contenido-semanal.md` v `trabajos/contenido/`. Ranní upozornění může každý den přinést příspěvek na ten den: ukážeš mu ho a po jeho ano vyjde. Co je zveřejněné, zůstává v `trabajos/instagram/registro.csv`.

## Zprávy a komentáře

Odpovědi připravuje Skill `comentarios-y-dms`. Aby Instagram a Messenger odpověděly na první zprávu samy: **Meta Business Suite > Doručená pošta > Automatizace** (oficiální průvodce: https://www.facebook.com/business/help/318238182723007).

Oficiální průvodce zveřejňováním: https://developers.facebook.com/documentation/instagram-platform/content-publishing
