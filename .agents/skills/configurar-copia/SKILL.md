---
name: configurar-copia
description: このフォルダの非公開の控えをGitHubに保存し、別のパソコンに持っていく方法を案内します。/configurar-copia（Codexでは$configurar-copia）と入力されたときだけ使います。
disable-model-invocation: true
---

# あなたのバックアップ

1. **github.com** で無料のアカウントを作り、 **GitHub Desktop** （desktop.github.com）をインストールして、そのアカウントで入ってもらいます。
2. `python herramientas/revisar_repo.py`を動かします（Macでは`python3`）。 **すべてOK** と出る必要があります。指摘されたところは、一緒に直します。
3. GitHub Desktopで: **File > Add local repository** > このフォルダ。まだリポジトリではないと出たら、 **create a repository** を押して確認します。フォルダがすでに別のリポジトリにつながっていたら（gitでダウンロードした場合）、 **Repository > Repository settings > Remote** で、表示されているものを外します。
4. **Publish repository** 。 **Keep this code private** にチェックを入れたままにします。
5. github.comに入って、自分のフォルダに **Private** の表示があるのを確認します。

キーと`clientes-privado/`は、本人のパソコンだけに残ります。そう作ってあります。お客様の情報も控えておくには、週に1回、`clientes-privado`フォルダをUSBメモリか、自分のクラウドにコピーします。

そのあとは、`/ordenar`がその日の分を保存します。別のパソコンでは: GitHub Desktop > **File > Clone repository** 。

`contexto/mis-opciones.md`に`- [x] /configurar-copia`を足します。
