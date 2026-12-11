---
name: configurar-meta
description: Vytvoří s uživatelem jeho vlastní aplikaci Meta, která propojuje WhatsApp a Instagram s tímto druhým mozkem, s oprávněními, klíči a zkouškou. Použije se jen tehdy, když někdo napíše příkaz /configurar-meta (v Codexu $configurar-meta). Zmínka o Meta v rozhovoru ho nespustí.
disable-model-invocation: true
---

# Vaše aplikace Meta

Je to vlastní propustka na jméno jeho firmy, aby jeho nástroje mohly mluvit s WhatsAppem a Instagramem. Vytvoří se jednou a poslouží pro obojí. Vytvoření je zdarma.

**Jak pracuješ:** jeden krok na zprávu. Řekneš mu, na jakou adresu jít, jak se jmenuje tlačítko a co má vidět, když to vyšlo. Každé tlačítko mu vysvětli jednoduchými slovy, jedno po druhém. Když obrazovka ukazuje něco jiného, ať ti řekne, co tam stojí, nebo pošle snímek, na kterém nejsou vidět klíče.

Zeptej se jen na jednu věc: „Chcete ji pro WhatsApp, pro Instagram, nebo pro obojí?“ a dělej jen to, co k tomu patří. Postup zapisuj do `contexto/mi-app-de-meta.md`: název aplikace, App ID, identifikátory a hotové kroky. Klíče tam nepatří.

## Krok 1 · Jeho vývojářský účet
1. https://developers.facebook.com > **Get Started** (nebo **My Apps**, pokud ho už má), se svým obvyklým Facebookem.
2. Přijme podmínky, potvrdí telefon a vybere si libovolnou roli.

## Krok 2 · Jeho firma u Meta
https://business.facebook.com > **Vytvořit účet**: název firmy, jeho jméno a e-mail. Pokud už dělá reklamy nebo spravuje stránku, účet nejspíš existuje: použije se ten.

## Krok 3 · Aplikace
1. https://developers.facebook.com/apps > **Create app**. Název („Asistent firmy [firma]“) a e-mail.
2. K čemu slouží (**Use cases**): **Connect with customers through WhatsApp** a pokud chce Instagram, tak i ten pro Instagram (zveřejňování obsahu a zprávy). Když je druhý zašedlý, přidá se později v **Use cases > Add use case**; a když tam není, vytvoří se druhá aplikace přes **Other > Business** a v ní se přidá produkt **Instagram**.
3. Vybere svou firmu (Krok 2) > **Create app**.
4. Zapiš **App ID** do `contexto/mi-app-de-meta.md`.

## Krok 4 · Zveřejnit ji
Aby mohla přijímat zprávy zákazníků, musí být aplikace zveřejněná. Meta chce stránku se zásadami ochrany soukromí, podmínkami a ikonu.
1. Připrav `trabajos/landing/privacidad.html` podle `landing/privacidad.html` a údajů z karty. Ukaž mu ji a zveřejni stejně jako prodejní stránku (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** a **User data deletion** s touto adresou; **Terms of Service URL** tatáž adresa zakončená `#terminos`; **App icon** čtverec 1024 × 1024 s jeho logem; **Category** podle jeho oboru. **Save changes**.
3. Nabídka **Publish > Go live**. Když Meta chce firmu ověřit, tentýž panel řekne, které doklady přidat; než to zkontroluje, dá se všechno zkoušet s testovacím číslem.

## Krok 5 · WhatsApp
1. V aplikaci: **WhatsApp > API Setup**. Meta vytvoří testovací číslo. Přidat jeho telefon do **To** a ťuknout na **Send message**: přijde mu zpráva.
2. Jeho číslo: **Add phone number**, s číslem, které přijímá SMS nebo hovory a není v žádné aplikaci WhatsApp. Název firmy a kód, který přijde.
3. Do `contexto/mi-app-de-meta.md` zapiš **Phone number ID** a **WhatsApp Business Account ID** (může se jmenovat i **Messaging account ID**).
4. Platební karta: https://business.facebook.com/latest/billing_hub > účet WhatsApp > přidat způsob platby. Aktuální ceny: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Trvalý klíč: https://business.facebook.com/settings > **Systémoví uživatelé > Přidat** (role správce) > **Přiřadit podklady**: jeho aplikace, jeho účet WhatsApp a pokud je uvedený zvlášť, i účet pro zprávy, s úplnou kontrolou > **Vygenerovat token** s oprávněními `business_management`, `whatsapp_business_messaging` a `whatsapp_business_management` a platností **Nikdy nevyprší**. Zkopíruje ho a vloží přímo do n8n (`/configurar-whatsapp`, krok 3d).
6. Spusť `python whatsapp/revisar_conexion.py --abrir`: v samostatném okně aktivuje jeho číslo (chce, aby si zvolil šestimístný PIN), zkontroluje, že je všechno propojené, a doplní, co chybí.

## Krok 6 · Instagram
1. V aplikaci: **Instagram > API setup with Instagram login**. V části 1 musí být oprávnění ke zveřejňování obsahu (`instagram_business_content_publish`).
2. **Add account**: přihlásí se svým profesionálním Instagramem a přijme. Účet musí být veřejný.
3. **Generate token**: s tímto klíčem pokračuje `/configurar-instagram`, krok 3.

## Krok 7 · Zprávy z Instagramu a Messengeru
Nastavují se v **Meta Business Suite > Doručená pošta > Automatizace**: odpověď na první zprávu a časté dotazy, s texty z `whatsapp/mis-respuestas.md`. Oficiální průvodce: https://www.facebook.com/business/help/318238182723007

## Na závěr
Ve třech řádcích ukaž, co je propojené. Přidej `- [x] /configurar-meta` do `contexto/mis-opciones.md` a zapiš do `decisiones/registro.md`: „[datum] · Aplikace Meta vytvořená“.

Oficiální průvodci: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
