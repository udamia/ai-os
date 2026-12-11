---
name: set-up-meta
description: Creates with the person their own Meta app, the one that joins WhatsApp and Instagram to this Second Brain, with permissions, keys and a test. Used only when they type the command /set-up-meta (in Codex, $set-up-meta). Mentioning Meta in a conversation doesn't start it.
disable-model-invocation: true
---

# Your Meta app

It is a pass of their own, in their business's name, so their tools can talk to WhatsApp and Instagram. It is built once and works for both. Creating it is free.

**How you work:** one step per message. You tell them which address to open, the name of the button and what they should see when it went well. Explain each button in plain words, one by one. If the screen shows something different, have them tell you what it says or send you a screenshot with no keys in view.

Ask one single thing: «Do you want it for WhatsApp, for Instagram or for both?» and do only what applies. The progress, in `context/my-meta-app.md`: name of the app, App ID, identifiers and steps done. The keys don't go there.

## Step 1 · Their developer account
1. https://developers.facebook.com > **Get Started** (or **My Apps**, if they already have it), with their usual Facebook.
2. They accept the terms, confirm their phone and choose any role.

## Step 2 · Their business on Meta
https://business.facebook.com > **Create account**: business name, their name and their email. If they already run ads or manage a page, it probably exists already: use that one.

## Step 3 · The app
1. https://developers.facebook.com/apps > **Create app**. Name («Assistant of [business]») and email.
2. What it is used for (**Use cases**): **Connect with customers through WhatsApp** and, if they want Instagram, the Instagram one (publish content and messages). If the second one appears greyed out, it is added later from **Use cases > Add use case**; and if it isn't listed, make a second app with **Other > Business** and add the **Instagram** product there.
3. They choose their business (Step 2) > **Create app**.
4. Note the **App ID** in `context/my-meta-app.md`.

## Step 4 · Publish it
To receive messages from their clients, the app has to be published. Meta asks for a page with their privacy policy, their terms and an icon.
1. Build `work/landing/privacy.html` from `landing/privacy.html` and the details in the sheet. Show it to them and publish it the same way as their sales page (`landing/publish.md`).
2. **App settings > Basic:** **Privacy Policy URL** and **User data deletion** with that address; **Terms of Service URL**, the same one ending in `#terminos`; **App icon**, a 1024 × 1024 square with their logo; **Category**, the one for their line of work. **Save changes**.
3. Menu **Publish > Go live**. If Meta asks to verify the business, the same panel says which documents to add; while it reviews them, everything can be tried out with the test number.

## Step 5 · WhatsApp
1. In the app: **WhatsApp > API Setup**. Meta creates a test number. Add their phone under **To**, tap **Send message**: a message reaches them.
2. Their number: **Add phone number**, with one that receives SMS or calls and isn't in a WhatsApp app. Business name and the code that arrives.
3. Note in `context/my-meta-app.md` the **Phone number ID** and the **WhatsApp Business Account ID** (it may appear as **Messaging account ID**).
4. The card: https://business.facebook.com/latest/billing_hub > the WhatsApp account > add a payment method. Current prices: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. The permanent key: https://business.facebook.com/settings > **System users > Add** (admin role) > **Assign assets**: their app, their WhatsApp account and, if it is listed separately, their messaging account, with full control > **Generate token** with the permissions `business_management`, `whatsapp_business_messaging` and `whatsapp_business_management`, and expiration **Never**. They copy it and paste it straight into n8n (`/set-up-whatsapp`, step 3d).
6. Run `python whatsapp/check_connection.py --abrir`: in a separate window it activates their number (it asks them to choose a 6-digit PIN), checks that everything is joined and completes whatever is missing.

## Step 6 · Instagram
1. In the app: **Instagram > API setup with Instagram login**. Part 1 has to include the permissions to publish content (`instagram_business_content_publish`).
2. **Add account**: they sign in with their professional Instagram and accept. The account has to be public.
3. **Generate token**: with that key, carry on in `/set-up-instagram`, step 3.

## Step 7 · Instagram and Messenger messages
They are set up in **Meta Business Suite > Inbox > Automations**: reply to the first message and frequently asked questions, with the texts from `whatsapp/my-replies.md`. Official guide: https://www.facebook.com/business/help/318238182723007

## At the end
Show what is now joined, in three lines. Add `- [x] /set-up-meta` to `context/my-options.md` and note in `decisions/log.md`: «[date] · Meta app created».

Official guides: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
