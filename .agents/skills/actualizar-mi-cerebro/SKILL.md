---
name: actualizar-mi-cerebro
description: 本人の情報には触れずに、このフォルダの最新版を取り込みます。「セカンドブレインを更新して」「フォルダの最新版を取り込んで」と言われたとき、または/actualizar-mi-cerebroと入力されたときに使います。
---

# セカンドブレインを更新する

1. `python herramientas/actualizar.py`を動かします（Macでは`python3`）。見るだけで、何が届くかを表示します。
2. 3行で伝えます: 何が追加され、何が更新され、本人の情報はそのままであること（コンテキスト、お客様、決定、記憶、仕事、WhatsAppの返信文、キー）。
3. OKをもらったら、`python herramientas/actualizar.py --hacer`。置き換えるものは、すべて控えを残します。
4. `python herramientas/revisar_repo.py`を動かします。 **すべてOK** と出る必要があります。
5. Claudeを閉じて、このフォルダでもう一度開いてもらいます。

本人が手を加えたファイルは、本人のものが残ります。フォルダの版は`archivo/copias-de-la-carpeta/<日付>/para-mirar/`にあります。両方を見て、役に立つところがあれば、OKをもらって本人のものに足すことを提案します。`AGENTS.md`は、いつもこのグループに入ります。

すべてを前の状態に戻すには: `python herramientas/actualizar.py --volver`。
