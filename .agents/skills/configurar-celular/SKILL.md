---
name: configurar-celular
description: スマホのClaudeアプリをこのフォルダにつなぎ、電話から作業を見守ったり頼んだりできるようにします。/configurar-celular（Codexでは$configurar-celular）と入力されたときだけ使います。
disable-model-invocation: true
---

# スマホのアプリで使うアシスタント

1. **Claude** のアプリ（iPhoneかAndroid）をインストールし、パソコンと同じアカウントで入ってもらいます。
2. パソコンで、このフォルダを開いたまま、`/remote-control`と入力してもらいます。QRコードかリンクが出るので、スマホで開きます。
3. アプリの **Code** タブに、この同じ会話が出ます。そこから聞いてもらいます: 「今日はどう？」。
4. 請求書の写真を送ってもらいます。サブエージェント`ordenador-de-facturas`で記録します。

パソコンの電源は入れておきましょう。アシスタントはそこから働きます。公式ガイド: https://code.claude.com/docs/en/remote-control

人とやり取りするようにチャットしたいときは、`/configurar-telegram`があります。

`contexto/mis-opciones.md`に`- [x] /configurar-celular`を足します。
