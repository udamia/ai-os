---
name: configurar-asistentes
description: asistentes/フォルダのアシスタントをひとつ選んで、使える状態にします（メール、販売、手続き、1週間の献立、旅行、家計、怪しいメッセージの確認）。/configurar-asistentes（Codexでは$configurar-asistentes）と入力されたときだけ使います。
disable-model-invocation: true
---

# あなたのアシスタント

1. `asistentes/LEEME.md`を読み、一覧を3つのグループで、1行ずつ見せます: **仕事のために** 、 **家のために** 、 **安心のために** （怪しいメッセージ、手続き）。
2. 選ばれたもののファイルを開き、シートと`contexto/voz.md`で[かっこ]を埋めて、本人用のものを`trabajos/asistentes/`に保存します。
3. その場で、本人の実際の用件で試します。
4. 使い方を伝えます: ここで名前を言って頼む、またはスマホで、Claude、ChatGPT、Geminiのプロジェクトに指示をコピーする。

`contexto/mis-opciones.md`に`- [x] /configurar-asistentes`を足します。
