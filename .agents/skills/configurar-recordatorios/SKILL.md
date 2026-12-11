---
name: configurar-recordatorios
description: 支払い、電話、期限のリマインダーを登録し、朝のお知らせやスマホの予定表に出るようにします。/configurar-recordatorios（Codexでは$configurar-recordatorios）と入力されたときだけ使います。
disable-model-invocation: true
---

# あなたのリマインダー

1. ひとつずつ聞きます: 「毎月の支払いは、何が何日にありますか？」「近いうちに電話する人は？」「今年、期限が来るものは？（保険、免許、契約、税金）」。フォルダにもうあれば、聞く代わりに見せます。
2. それぞれを登録します（Macでは`python3`）:
   ```
   python herramientas/recordatorios.py agregar "家賃を払う" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "田中さんに電話" 2026-03-12 --hora 15:00
   ```
   `clientes-privado/recordatorios.csv`に保存されます。本人だけのもので、Excelで開けます。
3. 一覧（`python herramientas/recordatorios.py todos`）を見せて、`python herramientas/aviso_manana.py`を動かします。毎朝どう見えるかがわかります。
4. 届き方:
   - **毎朝、お知らせと一緒に:** `tareas-programadas/aviso-de-la-manana.md`で自動になります。`/configurar-telegram`を済ませていれば、スマホに届きます。
   - **決まった時刻に:** Googleカレンダーがつながっていれば（`/configurar-correo`）、OKをもらって、通知つきの予定を作ります。パソコンの電源が切れていても、スマホが知らせます。

この日からは、言うだけで大丈夫です: 「10日に家賃を払うのを知らせて」「もう払ったよ」。
