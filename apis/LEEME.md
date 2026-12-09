# API: プログラムからClaude、ChatGPT、Geminiを使う

このフォルダは、あなたがチャットにいないときに、**あなたのプログラム**がAIを必要とする場合のためのものです（本の第17章）。チャットする、Claude Codeを使う、タスクを予約するだけなら、**このフォルダは必要ありません**。今のプランで足ります。

## 中に入っているもの

| ファイル | すること |
|---|---|
| `probar_api.py` | キーを画面に表示せずに`.env`に保存し、ごく小さな依頼でテストします。Claude、OpenAI、Geminiに対応 |
| `resumir_y_avisar.py` | 最初から最後までの練習: `trabajos/`のファイルをAPI経由のClaudeで要約し、Telegramに送ります |

どちらもPythonに最初から入っているものだけを使うので、何もインストールする必要はありません。Macでは`python`の代わりに`python3`と入力します。

## 手順（短く）

1. **会社はひとつだけ選びます。** すでに使っているところにしましょう。
2. **キーを作ります。** 何に使うかがわかる名前と、有効期限をつけます。画面はおもに英語です。
   - Claude: **platform.claude.com > API keys > Create key**。キーの**Workspace**（ワークスペース）を選びます: プログラム用のものか**Default**。ワークスペースなしのキーは、そのままでは動きません（すでにそういうキーがあるなら、`.env`の`ANTHROPIC_WORKSPACE_ID`を記入します）。
   - OpenAI: **platform.openai.com > API keys > Create new secret key**（何に使うかわかっているなら、権限は**Restricted**に）。
   - Gemini: **aistudio.google.com > API keys > Create API key**。そのあと**Add restrictions > Restrict to Gemini API only**。
   キーが表示されるのは**1回だけ**です。その場でコピーしてください。
3. **使う前に、利用上限を設定します。**
   - Claude: **Spend limits > Monthly spend limit > Set limit**（もっとよいのは、上限つきの専用**Workspace**を作り、その中でキーを作ること）。
   - OpenAI: **Limits > Spend > Edit spend limit**で、**Enforce a hard limit**をオンにします。最初の購入のときに、**Use auto-reload**をオフにします。
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**。
   最初はクレジットを最低額だけ入れ、自動チャージはオフにしておきます。
4. メインのフォルダから**保存します**。
   ```
   python apis/probar_api.py --configurar claude
   ```
   （または`openai`か`gemini`）。キーを画面に表示せずにたずね、`.env`に保存します。
5. **テストします。**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "APIとは何か、ひとことで教えてください"
   ```
6. その会社の管理画面の**Usage**のページで、**使った金額を確認します**。
7. **最初から最後までの練習**（お知らせ用のボットも必要です: `python telegram/avisar.py --configurar`）:
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **pushの前には毎回:** `python herramientas/revisar_repo.py`が「すべてOK」と表示すること。

## キーのルール

- チャット（Claude Codeのチャットも含む）、GitHub、AGENTS.md、CLAUDE.md、メッセージには**絶対に**書きません。
- このフォルダの`.env`**だけ**に入れます。ここはアップロードされません。パソコン全体の環境変数にはしません。そうすればClaude Codeは今のプランを使い続けます。
- **用途ごとにキーをひとつ。** 利用上限と有効期限をつけます。
- 3か月ごとに**入れ替えます**。新しいキーを作り、`.env`で書き換え、テストして、それから古いキーを削除します。

## キーがもれてしまったら

1. すぐに管理画面でオフにするか削除します（Claude: **Disable**か**Delete**。OpenAI: ごみ箱のアイコン。Google: Google Cloudのコンソールで無効にします）。
2. 新しいキーを作り、`--configurar`で保存します。
3. ここ数日の利用額を確認します。
4. どこにもれたのかを探します。GitHubにのってしまった場合、ファイルを消すだけでは足りません。履歴に残ります。何よりも先にキーの対処をします。
5. `decisiones/registro.md`に書き残します。

## 新しいAPIをつなぐ

アシスタントに、こう頼みます。

```
[アプリの名前]のAPIに私のセカンドブレインをつないで、[やってほしいこと]をしたいです。まず公式のドキュメントを読んで、必要な権限、費用、制限、止め方をわかりやすい言葉で説明してください。そのあとで計画を提案し、私のOKを待ってください。ルール: プログラムはapis/に置くこと。キーは、あなたが教えてくれる名前で.envから読むこと（私にキーを聞かないこと、.envを読まないこと）。読み取りだけで足りるなら読み取りだけにすること。実際には何もせずに、何をするかを表示する--verオプションをつけること。私のOKなしには、何も送らない、消さない、支払わないこと。コミットの前にherramientas/revisar_repo.pyを実行すること。
```

**Google（Gmail、カレンダー、ドライブ）:** ほとんどの場合、AIの**コネクタ**を使うほうがよい選択です。自分のプログラムがGoogleのAPIを必要とする場合、`credentials.json`と`token.json`のファイルはキーです。`.gitignore`で、すでにGitHubに入らないようになっています。
