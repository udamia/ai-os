---
name: configurar-meta
description: WhatsAppとInstagramをこのセカンドブレインにつなぐ、本人専用のMetaのアプリを一緒に作ります。権限、キー、テストまで。/configurar-meta（Codexでは$configurar-meta）と入力されたときだけ使います。会話の中でMetaの話が出ても、動きません。
disable-model-invocation: true
---

# あなたのMetaのアプリ

仕事の名義で作る、自分専用の通行証のようなものです。これで、道具がWhatsAppやInstagramと話せるようになります。一度作れば、両方で使えます。作るのは無料です。

**進め方:** 1つのメッセージに1つのステップ。開くアドレス、ボタンの名前、うまくいったときに見えるものを伝えます。ボタンはひとつずつ、やさしい言葉で説明します。画面が違っていたら、何と書いてあるかを教えてもらうか、キーが見えないスクリーンショットを送ってもらいます。

ひとつだけ聞きます: 「WhatsApp用、Instagram用、それとも両方ですか？」。必要な分だけ進めます。進み具合は`contexto/mi-app-de-meta.md`に書きます: アプリの名前、App ID、識別子、終わったステップ。キーはここに書きません。

## ステップ1 · 開発者アカウント
1. https://developers.facebook.com > **Get Started** （すでにあれば **My Apps** ）。いつものFacebookで入ります。
2. 規約に同意し、電話番号を確認し、役割はどれかひとつを選びます。

## ステップ2 · Metaでの仕事の登録
https://business.facebook.com > **アカウントを作成** 。仕事の名前、本人の名前、メールアドレス。広告を出していたり、ページを管理していたりすれば、たいていもうあります。それを使います。

## ステップ3 · アプリ
1. https://developers.facebook.com/apps > **Create app** 。名前（「[お店]のアシスタント」）とメールアドレス。
2. 使い道（ **Use cases** ）: **Connect with customers through WhatsApp** 。Instagramも使うなら、Instagramのもの（コンテンツの公開とメッセージ）も選びます。2つ目が灰色なら、あとで **Use cases > Add use case** から追加します。見当たらなければ、 **Other > Business** で2つ目のアプリを作り、そこに **Instagram** の製品を追加します。
3. 仕事（ステップ2）を選ぶ > **Create app** 。
4. **App ID** を`contexto/mi-app-de-meta.md`に書き留めます。

## ステップ4 · 公開する
お客様からのメッセージを受け取るには、アプリを公開しておく必要があります。Metaには、プライバシーポリシーと利用規約のページ、アイコンを用意します。
1. `landing/privacidad.html`とシートの情報で、`trabajos/landing/privacidad.html`を作ります。見てもらい、販売ページと同じように公開します（`landing/publicar.md`）。
2. **App settings > Basic:** **Privacy Policy URL** と **User data deletion** にそのアドレス。 **Terms of Service URL** には、同じアドレスの最後に`#terminos`をつけたもの。 **App icon** は、ロゴを入れた1024 × 1024の正方形。 **Category** は、その業種のもの。 **Save changes** 。
3. メニュー **Publish > Go live** 。仕事の確認を求められたら、どの書類を足すかが同じ画面に出ます。確認を待つ間も、テスト番号ですべて試せます。

## ステップ5 · WhatsApp
1. アプリで: **WhatsApp > API Setup** 。Metaがテスト番号を作ります。 **To** に自分のスマホを追加し、 **Send message** を押すと、メッセージが届きます。
2. 自分の番号: **Add phone number** 。SMSか電話を受けられて、WhatsAppのアプリで使っていない番号にします。仕事の名前と、届いたコードを入れます。
3. **Phone number ID** と **WhatsApp Business Account ID** （ **Messaging account ID** と表示されることもあります）を、`contexto/mi-app-de-meta.md`に書き留めます。
4. カード: https://business.facebook.com/latest/billing_hub > WhatsAppのアカウント > 支払い方法を追加。現在の料金: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. 永続キー: https://business.facebook.com/settings > **システムユーザー > 追加** （管理者の役割）> **アセットを割り当てる** : 自分のアプリ、WhatsAppのアカウント、別に表示されていればメッセージ用のアカウント。すべて完全な管理権限で > **トークンを生成** 。権限は`business_management`、`whatsapp_business_messaging`、`whatsapp_business_management`、有効期限は **なし** 。コピーして、n8nに直接貼り付けます（`/configurar-whatsapp`のステップ3d）。
6. `python whatsapp/revisar_conexion.py --abrir`を動かします。別のウィンドウで番号を有効にし（6桁のPINを選びます）、すべてつながっているかを確認して、足りないところを仕上げます。

## ステップ6 · Instagram
1. アプリで: **Instagram > API setup with Instagram login** 。パート1に、コンテンツを公開する権限（`instagram_business_content_publish`）が必要です。
2. **Add account** : Instagramのプロアカウントでログインして、許可します。アカウントは公開にしておきます。
3. **Generate token** : そのキーを使って、`/configurar-instagram`のステップ3に進みます。

## ステップ7 · InstagramとMessengerのメッセージ
**Meta Business Suite > 受信箱 > 自動化** で設定します。最初のメッセージへの返信と、よくある質問です。文章は`whatsapp/mis-respuestas.md`のものを使います。公式ガイド: https://www.facebook.com/business/help/318238182723007

## 終わったら
何がつながったかを3行で見せます。`contexto/mis-opciones.md`に`- [x] /configurar-meta`を足し、`decisiones/registro.md`に書き残します: 「[日付] · Metaのアプリを作成」。

公式ガイド: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
