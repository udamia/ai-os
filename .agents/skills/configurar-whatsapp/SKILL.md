---
name: configurar-whatsapp
description: シートにある料金、営業時間、言葉で、仕事用のWhatsAppが返信できるようにします。まず返信文、次にアプリの中のWhatsAppのエージェント、そしてMetaの公式APIとn8nを使う本格的な方法（インポートするだけの流れつき）。/configurar-whatsapp（Codexでは$configurar-whatsapp）と入力されたときだけ使います。会話の中でWhatsAppの話が出ても、動きません。返信文を書いたり変えたりするには、Skill whatsappがあります。
disable-model-invocation: true
---

# 返信してくれるWhatsApp

本人の隣を歩くように進めます。1つのメッセージに1つのステップ、やさしい言葉で、「できました」と言われるまで次に進みません。ボタンの名前は少し違うことがあります。何という名前で、どこにあるかを伝えます。

**すべての元になるもの:** `contexto/ficha-del-negocio.md`。料金、営業時間、よくある質問が足りなければ、先にひとつずつ聞いて、シートに保存します。

**答えること:** シートにあること。苦情、急ぎの用件、そのほかはすべて本人に届きます。

## ステップ1 · 用意した返信文

`whatsapp/mis-respuestas.md`にまだ[かっこ]が残っていれば、Skill `whatsapp`のレベル1のとおりに進め、アプリ **WhatsApp Business** に貼り付けるところまで終えます。あいさつ、不在メッセージ、クイック返信です。これだけで、数秒で返信できるようになります。

そのあと、自動で返信する2つの方法を、それぞれ1行で伝え、選ばれたほうに進みます:

- **WhatsAppのエージェント:** アプリの中で動き、今の番号のまま使えます。30分ほど。
- **本格的な方法:** 仕事用の番号を公式APIにつなぎます。流れが返信し、Telegramで本人に知らせ、お客様をひとりずつ書き留めます。半日。

## ステップ2 · WhatsAppのエージェント

Metaの公式のエージェント（Meta Business Agent）です。アプリの中で返信し、本人はいつでもチャットに入れます。

1. スマホで: **WhatsApp Business > ツール > Meta Business Agent**（AIエージェント、ビジネス向けAIと表示されることもあります）。Metaがアカウントごとに順番に使えるようにしています。ボタンがまだなければ、アプリを更新してもう一度見てもらいます。それでもなければ、本格的な方法で進めます。
2. それを押し、ログインして、求められたらアカウントをつなぎます。その画面で、プランに含まれるものが表示されます。 **確認** を押す前に、一緒に読みます。現在のプランと料金: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. その間に、コピーして貼り付けられる4つのブロックを`whatsapp/para-el-agente-de-meta.md`に書きます: **知識** （サービス、「固定」の料金、営業時間、対応エリア、支払い方法、よくある質問）、 **性格** （`contexto/voz.md`の呼び方と口調）、 **指示** （「この情報にないことは、[名前]が確認しますと伝える」「予約は[名前]が確定する」「最大4行」）、 **チャットを私に渡すとき** （苦情、返金、急ぎの用件、人と話したいという希望）。
4. それぞれのブロックを決まった場所に貼り付け、アプリのテストで5つ質問します: 料金、営業時間、シートにないこと、苦情、「人と話したい」。5つともよい答えになるまで、文章を直します。
5. 新しいお客様向けに有効にして、不在メッセージを切ります。これで、どの時間もエージェントが返信します。最初の数日は、チャットを読んでもらいます。変えたいところは、あなたが文章を直します。

公式の情報: https://faq.whatsapp.com/291930066973116

## ステップ3 · 本格的な方法

仕事用のWhatsAppを、Metaの公式APIにつなぎます。流れはインターネット上の道具 **n8n** で動くので、パソコンの電源が切れていても、昼も夜も返信します。そのほかのメッセージには、本人がTelegramから返信します。メッセージをスワイプして書くと、お客様にはWhatsAppで届きます。

**使うもの:**
- WhatsAppのアプリで使っていない、仕事用の番号。別のSIMがいちばん手軽です。今の番号は、スマホでそのまま使えます。
- Metaのアプリ。なければ、先に`/configurar-meta`。
- n8nのアカウント。無料で試せて、そのあとは月額プランです。現在の料金: https://n8n.io/pricing/
- Metaに登録するカード。番号ごとに毎月無料の返信があり、それを超えた分は国ごとの料金です。現在の料金: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · お知らせ用のボット
これ専用のボットです。`/configurar-telegram`のものとは別に作ります。Telegramで、 **@BotFather** > `/newbot` > 名前「[お店]のWhatsApp」> `bot`で終わるユーザー名。ボットのチャットを開いて **開始** を押してもらいます。BotFatherから届くキーは、n8nに貼り付けます（ステップ3d）。

お知らせは、本人のチャットの番号に届きます。`/configurar-telegram`が済んでいれば、もう保存されています。まだなら、 **@userinfobot** にメッセージを送り、返ってきた番号を教えてもらいます（ユーザーの番号で、キーではありません）。流れのシートに`telegram_chat`として入れます。

### 3b · 流れのシート
`whatsapp/flujos/ficha-de-ejemplo.json`と同じ形で、`whatsapp/flujos/mi-ficha.json`を書きます:
- 聞かれることごとにテーマをひとつ（料金、営業時間、対応エリア、予約、支払い、よくある質問のそれぞれ）。文章は`mis-respuestas.md`のものを使います。
- `palabras`には、お客様が書くとおりの言葉を入れます。テーマごとにいくつか。何にでも当てはまる言葉より、「いくら」「何時から」のような具体的な言い方を選びます。
- 料金は「固定」のものだけ。ほかは「〜から」をつけます。
- `modo`: `"mirando"`。

`python whatsapp/armar_flujo.py --revisar`を動かし、求められたものを埋めます。答えを3つ見せて聞きます: 「あなたらしく聞こえますか？」。

### 3c · 作る
`python whatsapp/armar_flujo.py`を動かすと、`whatsapp/flujos/mi-flujo-n8n.json`ができます。

### 3d · n8n
1. **n8n.io** でアカウントを作り、自分のスペースに入ってもらいます。
2. **Create workflow** > 右上のメニュー **⋯** > **Import from File** > `mi-flujo-n8n.json`（フォルダの`whatsapp/flujos`にあります）。
3. **例で試す** を実行し、ブロック **送るもの** で、それぞれのメッセージに何と答えるかを一緒に見ます。変えるときは、`mi-ficha.json`を直し、ステップ3cをもう一度して、`mi-ficha-para-pegar.txt`をブロック **私のシート** の中に貼り付けます。
4. キーはn8nに貼り付けます。ブロックごとに、 **Credential > Create new credential** で:
   - **WhatsAppが届く** （WhatsApp OAuth）: *Client ID* = App ID、*Client Secret* = App Secret。Metaのアプリの **App settings > Basic** にあります。
   - **WhatsAppで返信** と **私の返信を送る** （WhatsApp API）: *Access Token* = 永続キー、そして*Business Account ID*。どちらも`/configurar-meta`で手に入ります。
   - **Telegramのブロック**: *Access Token* = ステップ3aのボットのキー。
5. **Publish** （または **Activate** ）を押します。

キーは、MetaやBotFatherからn8nへ直接貼り付けます。もしチャットにキーが出てきたら、新しいものを作るところまで付き添います。そうすれば、使えるキーを持っているのは本人だけです。

### 3e · 最初のやり取り
1. 別のスマホから、仕事用の番号に「こんにちは。〜はいくらですか？」と送ってもらいます。 **mirandoモード** では、お客様には何も送られません。届いたメッセージと、アシスタントが答えたはずの内容が、Telegramで本人に届きます。
2. そのお知らせをスワイプして、返事を書いてもらいます。もうひとつのスマホに届くはずです。
3. メッセージがn8nに届かなければ、`python whatsapp/revisar_conexion.py --abrir`を動かします。別のウィンドウでMetaとの接続を確認し、仕上げます。アプリが公開されているかも見ます（`/configurar-meta`のステップ4）。

### 3f · 自動で返信する
数日お知らせを読んで、答えが気に入ったと言われたら、`modo`を`"solo"`に変え、ステップ3cをもう一度して、`mi-ficha-para-pegar.txt`をブロック **私のシート** に貼り付けます > 保存して **Publish** 。

本人がTelegramから誰かに返信すると、アシスタントは数時間、そのチャットを本人にまかせます。お知らせに「続きをお願い」と返信すると、またアシスタントが対応します。

WhatsAppで返信できるのは、お客様の最後のメッセージから24時間以内です。そのあとに送りたいときは、本人の電話から送ります。お知らせにリンクがついています。

### 3g · お客様を、自分のフォルダに
n8nで **Data tables > WhatsAppのお客様 > ⋯ > Download CSV** 、そのあと`python whatsapp/traer_clientes.py <ファイル>`。ひとりずつ`clientes-privado/seguimiento.csv`に追加され、次の朝には`/manana`が、誰に連絡するかを教えてくれます。

### Claudeにも考えてもらう
シートに答えはあるのに、違う言い方で届く質問のためのものです。`mi-ficha.json`で`"usar_claude": true`にして、ステップ3cをもう一度し、流れをインポートして、ブロック **Claudeに聞く** に、利用上限を決めたAPIキーを入れます（`apis/LEEME.md`）。Claudeが書いたものは、送る前に確認されます。シートにない数字が入っていれば、そのメッセージは本人に届きます。

## 料金が変わったとき
まず仕事のシート、次に`mis-respuestas.md`、`para-el-agente-de-meta.md`、`mi-ficha.json`（使っているもの）を直し、必要なところに貼り付けます。どの答えが変わったかを伝えます。

## いつも
- 番号は、この案内にあるMetaの公式の方法でつなぎます。だから、いつも安心して使えます。
- `decisiones/registro.md`に書き残します: 「[日付] · WhatsApp: [方法]が稼働」。
