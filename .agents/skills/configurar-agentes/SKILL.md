---
name: configurar-agentes
description: agentes/フォルダのエージェントをひとつ、曜日と時刻を決めて動かします（返事のない見積もり、明日の予約、口コミ、未入金の請求書、期限）。/configurar-agentes（Codexでは$configurar-agentes）と入力されたときだけ使います。会話の中でエージェントの話が出ても、動きません。
disable-model-invocation: true
---

# あなたのエージェント

エージェントは、本人が選んだ日にひとりで作業をして、確認するだけの状態にしておきます。

1. `agentes/LEEME.md`、本人の職業、`contexto/sobre-mi.md`（一日の中で負担になっていること）を読みます。いちばん役に立ちそうな3つを、1行ずつ見せます: 何をして、何を用意しておくか。その下に1行で、ほかのものを名前だけ並べます。
2. 選ばれたもののファイルを開き、シートの情報で[かっこ]を埋めます。
3. メールやカレンダーを使うものなら、先にそれをつなぎます（`/configurar-correo`）。
4. 今すぐ本人のデータで一度作業をして、結果を見せます。望みに合わせて直します。
5. ファイルにあるとおり、選ばれた曜日と時刻で予定に入れます（どこでするかは`tareas-programadas/LEEME.md`にあります）。Claudeアプリでは: **Code > Scheduled > New task** 。
6. 最初の結果がいつ、どこに届くかを伝えます。

`contexto/mis-opciones.md`に`- [x] /configurar-agentes`を足します。
