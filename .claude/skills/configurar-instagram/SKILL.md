---
name: configurar-instagram
description: Metaの公式APIでInstagramのプロアカウントをつなぎ、どう見えるかを確認してもらってから、写真、カルーセル、リールを公開します。1週間の予定表つき。何もつながず、Meta Business Suiteを使う方法も案内します。/configurar-instagram（Codexでは$configurar-instagram）と入力されたときだけ使います。会話の中でInstagramの話が出ても、動きません。
disable-model-invocation: true
---

# アシスタントと進めるInstagram

終わったときには、「今日の仕事の写真を公開して」と言えば、どう見えるかを確認でき、「はい」のひとことでアカウントに公開されます。

**進め方:** 1つのメッセージに1つのステップ。「できました」を待ちます。`python instagram/publicar.py --revisar`から始めます（Macでは`python3`）。もうつながっていれば、「公開する」に進みます。

それぞれの方法を1行で伝え、選ばれたほうに進みます:
- **Meta Business Suiteで:** あなたが投稿を作り、本人がアップロードするか、日時を決めて予約します。数分。
- **つないで:** あなたが作って見せ、「はい」をもらってから公開します。30分ほど、一度だけ。

## Meta Business Suiteで

1. パソコンで、仕事用のFacebookかInstagramのアカウントを使って https://business.facebook.com に入ってもらいます。
2. 写真と文章を、コピーするだけの状態で`trabajos/instagram/`に置きます（Skill `contenido-organico`）。
3. **プランナー > 投稿を作成**: Instagramを選び、写真をアップロードし、文章を貼り付けて、 **公開** か、日時を決めて **日時を指定** を選びます。

## つないで

### ステップ1 · アカウント
Instagramで: **設定 > アカウントの種類とツール > プロアカウントに切り替える** （ビジネスかクリエイター、無料です）。そして、アカウントを **公開** にしておきます。

### ステップ2 · Metaのアプリ
なければ、`/configurar-meta`のInstagramの部分を進めて、戻ってきます。自分のアカウントに公開するだけなら、そのアプリで足ります。Metaの審査は必要ありません。

### ステップ3 · キー
1. https://developers.facebook.com/apps で、自分のアプリ > **Instagram > API setup with Instagram login** > アカウントの隣の **Generate token** > ログイン > 権限を許可 > キーをコピー。
2. `python instagram/publicar.py --abrir-llave`を動かします。ウィンドウが開くので、貼り付けてEnterキーを押してもらいます。本人のパソコンに、本人だけのために保存されます。そのあとは、公開するたびに自動で更新されます。2か月公開しなかったときは、この同じステップで新しいキーを作ります。
3. `python instagram/publicar.py --revisar`で、アカウントの名前が表示されます。

キーがチャットに出てきたら、新しいものを作ってもらいます。そうすれば、使えるキーを持っているのは本人だけです。

## 公開する（いつもこの順番で）

1. Skill `contenido-organico`で、シートの口調で文章を作り、`trabajos/instagram/texto.txt`に保存します。
2. 写真は、まず本人のものを使います。縦長の1080 × 1350か、正方形の1080 × 1080。AIで作った画像や動画なら、`--ia`をつけます。Instagramが投稿に表示します。
3. `python instagram/publicar.py preparar <写真、または複数の写真、または動画> --texto trabajos/instagram/texto.txt`。プレビューが開きます。
4. 聞きます: 「このまま公開しますか？」。変わるところがあれば、直して作り直します。
5. **そのプレビューへの「はい」があるときだけ:** `python instagram/publicar.py publicar "<フォルダ>" --ok <コード>`。「はい」は、その投稿にだけ有効です。あとで何かが変わっていれば、プログラムがもう一度確認を求めます。
6. リンクを渡します。初めてのときは、別のスマホで自分のプロフィールを開き、公開されているのを見てもらいます。

初めてのときは、`ensayar "<フォルダ>"`で、すべてをInstagramに送り、公開の直前で止まります。

## 1週間の予定表

「今週の投稿を用意して」: Skill `contenido-organico`が、`plantillas/contenido-semanal.md`を`trabajos/contenido/`に埋めます。毎日、朝のお知らせがその日の投稿を届けることもできます。見せて、「はい」をもらえば公開します。公開したものは`trabajos/instagram/registro.csv`に残ります。

## メッセージとコメント

返信文は、Skill `comentarios-y-dms`が作ります。InstagramとMessengerが最初のメッセージに自動で答えるようにするには: **Meta Business Suite > 受信箱 > 自動化** （公式ガイド: https://www.facebook.com/business/help/318238182723007 ）。

公開についての公式ガイド: https://developers.facebook.com/documentation/instagram-platform/content-publishing
