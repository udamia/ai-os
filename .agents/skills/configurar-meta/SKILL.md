---
name: configurar-meta
description: Създава с човека собственото му приложение на Meta, това, което свързва WhatsApp и Instagram с този Втори мозък, с разрешения, ключове и проба. Ползва се само когато напишат командата /configurar-meta (в Codex, $configurar-meta). Ако Meta се спомене в разговор, това не го пуска.
disable-model-invocation: true
---

# Вашето приложение на Meta

Това е собствен пропуск, на името на бизнеса му, за да говорят инструментите му с WhatsApp и с Instagram. Прави се веднъж и служи и за двете. Създаването е безплатно.

**Как работиш:** по една стъпка на съобщение. Казваш му на кой адрес да влезе, името на бутона и какво трябва да види, когато е минало добре. Обяснявай всеки бутон с прости думи, един по един. Ако екранът показва нещо друго, нека ти каже какво пише или ти прати екранна снимка без видими ключове.

Попитай само едно: „За WhatsApp ли го искате, за Instagram или за двете?“ и прави само каквото трябва. Напредъкът – в `contexto/mi-app-de-meta.md`: име на приложението, App ID, идентификатори и направени стъпки. Ключовете не отиват там.

## Стъпка 1 · Профилът му за разработчици
1. https://developers.facebook.com > **Get Started** (или **My Apps**, ако вече има), с обичайния си Facebook.
2. Приема условията, потвърждава телефона си и избира каквато и да е роля.

## Стъпка 2 · Бизнесът му в Meta
https://business.facebook.com > **Създаване на акаунт**: име на бизнеса, неговото име и имейлът му. Ако вече пуска реклами или управлява страница, вероятно го има: ползва се той.

## Стъпка 3 · Приложението
1. https://developers.facebook.com/apps > **Create app**. Име („Асистентът на [бизнес]“) и имейл.
2. За какво се ползва (**Use cases**): **Connect with customers through WhatsApp** и, ако иска Instagram, този за Instagram (публикуване на съдържание и съобщения). Ако вторият е сив, добавя се после от **Use cases > Add use case**; а ако го няма, прави се второ приложение с **Other > Business** и в него се добавя продуктът **Instagram**.
3. Избира бизнеса си (Стъпка 2) > **Create app**.
4. Запиши **App ID** в `contexto/mi-app-de-meta.md`.

## Стъпка 4 · Публикуване
За да получава съобщения от клиентите си, приложението трябва да е публикувано. Meta иска страница с политиката му за поверителност, условията му и икона.
1. Подготви `trabajos/landing/privacidad.html` от `landing/privacidad.html` и данните от картона. Покажи му я и я публикувай като страницата му за продажби (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** и **User data deletion** с този адрес; **Terms of Service URL** – същият, завършващ на `#terminos`; **App icon** – квадрат 1024 × 1024 с логото му; **Category** – тази на бранша му. **Save changes**.
3. Меню **Publish > Go live**. Ако Meta поиска да потвърди бизнеса, същият панел казва какви документи да се добавят; докато проверява, всичко може да се пробва с тестовия номер.

## Стъпка 5 · WhatsApp
1. В приложението: **WhatsApp > API Setup**. Meta създава тестов номер. Добавя телефона си в **To** и докосва **Send message**: идва му съобщение.
2. Неговият номер: **Add phone number**, с номер, който получава SMS или обаждания и не е в приложение на WhatsApp. Име на бизнеса и кодът, който идва.
3. Запиши в `contexto/mi-app-de-meta.md` **Phone number ID** и **WhatsApp Business Account ID** (може да се казва **Messaging account ID**).
4. Картата: https://business.facebook.com/latest/billing_hub > профилът в WhatsApp > добавяне на начин на плащане. Актуални цени: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Постоянният ключ: https://business.facebook.com/settings > **Системни потребители > Добавяне** (роля администратор) > **Присвояване на активи**: приложението му, профилът му в WhatsApp и, ако се вижда отделно, профилът му за съобщения, с пълен контрол > **Генериране на токен** с разрешенията `business_management`, `whatsapp_business_messaging` и `whatsapp_business_management` и срок **Никога**. Копира го и го поставя направо в n8n (`/configurar-whatsapp`, стъпка 3d).
6. Изпълни `python whatsapp/revisar_conexion.py --abrir`: в отделен прозорец активира номера му (иска да избере 6-цифрен PIN), проверява дали всичко е свързано и допълва каквото липсва.

## Стъпка 6 · Instagram
1. В приложението: **Instagram > API setup with Instagram login**. В част 1 трябва да има разрешенията за публикуване на съдържание (`instagram_business_content_publish`).
2. **Add account**: влиза с професионалния си Instagram и приема. Профилът трябва да е публичен.
3. **Generate token**: с този ключ продължава `/configurar-instagram`, стъпка 3.

## Стъпка 7 · Съобщения от Instagram и Messenger
Настройват се в **Meta Business Suite > Входяща кутия > Автоматизации**: отговор на първото съобщение и чести въпроси, с текстовете от `whatsapp/mis-respuestas.md`. Официално ръководство: https://www.facebook.com/business/help/318238182723007

## Накрая
Покажи в три реда какво е свързано. Добави `- [x] /configurar-meta` в `contexto/mis-opciones.md` и запиши в `decisiones/registro.md`: „[дата] · Създадено приложение на Meta“.

Официални ръководства: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
