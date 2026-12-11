---
name: configurar-telegram
description: Telegramをこのセカンドブレインにつなぎ、スマホから話しかけたり、お知らせを受け取ったりできるようにします。本人と一緒に、一歩ずつ設定します。/configurar-telegram（Codexでは$configurar-telegram）と入力されたときだけ使います。会話の中でTelegramの話が出ても、動きません。
disable-model-invocation: true
---

# Telegramで話せるアシスタント

終わったときには、どこにいても自分のボットにメッセージを送れます（「まだ入金がないのは誰？」「田中さんの見積もりを作って」）。答えるのはこの同じセカンドブレインで、ファイルもルールも同じです。

**仕組みの伝え方:** パソコンで、Telegramに答えるウィンドウを開いたままにします。パソコンの電源は入れておきましょう。アシスタントはそこから働きます。これはClaude Codeの「チャンネル」という機能で、今のプランに含まれています。Anthropicがプレビューとして提供し、改良を続けています。公式ガイド: https://code.claude.com/docs/en/channels

**進め方:** 1つのメッセージに1つのステップ。パソコンの作業はあなたが、スマホの操作は本人がします。何かをインストールする前に、それが何かを1行で伝え、OKを待ちます。いつも`python telegram/conectar.py --revisar`から始めます（Macでは`python3`）。何ができていて、次のステップはどれかがわかります。済んでいるステップがあれば、その続きから進めます。

## ステップ1 · ボット（スマホで）

1. Telegramを開いて、 **@BotFather** を探します（青いチェックがついているもの）。
2. `/newbot`と送ります。名前（「花子のアシスタント」）と、`bot`で終わるユーザー名（`hanako_assistant_bot`。使われていれば別のもの）を聞かれます。
3. BotFatherから **キー** が届きます。数字、コロン、文字でできています。本人だけのものです。そのままにしておきます。ステップ3で使います。

## ステップ2 · プログラム（あなたがします）

`--revisar`で足りないものに合わせて:

| | Windows（PowerShell） | Mac |
|---|---|---|
| ターミナルのClaude Code | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun（TelegramとClaudeをつなぎます） | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

そのあと、Telegramの公式プラグイン（数分かかることがあります）:

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

開いたばかりのウィンドウで`claude`が見つからないと出たら、フルパスを使います: `~/.local/bin/claude`。

## ステップ3 · キーを保存する

`python telegram/conectar.py --abrir-llave`を動かします。ウィンドウが開くので、そこにキーを貼り付けてEnterキーを押してもらいます。貼り付けても表示されません。プログラムがキーを確かめ、本人のパソコンに保存します。

チャットに貼り付けてしまったら、新しいものを作るところまで付き添います（BotFatherで`/revoke`）。そうすれば、使えるキーを持っているのは本人だけです。

## ステップ4 · ペアリング

1. `python telegram/conectar.py --abrir`を動かします。アシスタントのウィンドウが開きます。初回は、Claudeのアカウントでのログインと、フォルダを信頼するかどうかの確認を求められることがあります。「はい」を選んでもらいます。
2. スマホから、ボットに「こんにちは」と送ります。ボットからコードが返ってきます。
3. **そのウィンドウ** で、`/telegram:access pair`に続けてコードを入力します。
4. 次に: `/telegram:access policy allowlist`。これで、ボットは本人だけに答えます。

## ステップ5 · お知らせとショートカット

1. `python telegram/conectar.py --vincular`: お知らせ（朝のもの、終わったタスクのもの）が、同じボットから届きます。
2. `python telegram/avisar.py "こんにちは、あなたのセカンドブレインです"`: 本人に届くはずです。
3. `python telegram/conectar.py --acceso`: デスクトップに「Telegramのアシスタント」を作ります。ダブルクリックすると、答え始めます。
4. 一日中答えられるように、電源につないでいる間はパソコンがスリープしないようにします（Windows: **設定 > システム > 電源** 。Mac: **システム設定 > バッテリー** または **省エネルギー** ）。

## ステップ6 · 最初の会話

スマホから、この順番で試してもらいます: 「今日はどう？」·「ここから何を頼める？」· 本物の見積もり。アシスタントに許可が必要なときは、「はい」か「いいえ」を選ぶボタンがTelegramに届きます。

ひとつだけ聞きます: 「Telegramで、お客様のお名前を出してもいいですか？それとも、件数だけのほうがいいですか？」。答えを`contexto/telegram.md`に保存します（`お客様の名前: はい`か`いいえ`）。「はい」なら、OKをもらって、`AGENTS.md`のルールの最後にこの1行を足します: 「Telegramの、私とボットだけのチャットでは、お客様の名前を出してよい。電話番号、書類、健康の情報は出さない」。

スマホへの答え方: Skill `atender-telegram`。

最後に`python telegram/conectar.py --revisar`を動かし、すべて✅にします。`decisiones/registro.md`に書き残します: 「[日付] · Telegramを接続」。

## 答えが返ってこないとき

- ボットが答えない: ウィンドウが開いている必要があります。ショートカットをダブルクリックします。
- ほかのプログラムがボットを読んでいると出る（409）: 別のウィンドウが開いたままです。全部閉じて、ひとつだけ開きます。
- キーを変えた: もう一度`--abrir-llave`。
- すべて✅なのに静かなまま: ウィンドウを閉じて開き直し、最初に出る行を見ます。
