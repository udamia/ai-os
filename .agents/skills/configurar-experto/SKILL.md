---
name: configurar-experto
description: この同じフォルダをVS CodeとClaude Codeで開き、タブを分けていくつもの作業を同時に進められるようにします。/configurar-experto（Codexでは$configurar-experto）と入力されたときだけ使います。
disable-model-invocation: true
---

# 上級モード

同じフォルダを、左にファイル、そして複数の会話が並ぶ画面で使います。これまでに用意したものは、すべてそのままです。

1. **Visual Studio Code** （無料）を https://code.visualstudio.com からインストールしてもらいます。
2. **File > Open Folder** > `mi-cerebro`。フォルダを信頼することを確認してもらいます。
3. 拡張機能（小さな四角のアイコン）> Anthropicの **Claude Code** を探す > **Install** 。Claudeのアカウントでログインします。
4. チャットを開きます: `Ctrl+Shift+P`（Macでは`Cmd+Shift+P`）> **Claude Code: Open in New Tab** 。「今日はどう？」と入力すると、いつものアシスタントが答えます。
5. **いくつもの作業を同時に:** 同じコマンドで、もうひとつタブを開きます。試してみましょう: ひとつでは見積もり、もうひとつでは今週の投稿。いちばんうまくいくのは、1つのタブに1つの作業、ファイルも別々にすることです。
6. **変わったところを見る:** 編集のたびに、前とあとが表示され、承認か却下を選べます。
7. **日時を決めた作業:** Claudeアプリの **Code > Scheduled** で、この同じフォルダに（`tareas-programadas/LEEME.md`）。
8. **自分だけのことを教える:** Skill `memoria-y-skills`で、いつもの作業をスラッシュのコマンドにします。

公式ガイド: https://code.claude.com/docs/en/vs-code

`contexto/mis-opciones.md`に`- [x] /configurar-experto`を足します。
