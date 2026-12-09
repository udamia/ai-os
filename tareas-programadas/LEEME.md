# 定期タスク: テンプレート

よいタスクの公式: **いつ + 何をしてほしいか + 誰のために + どんな形で + どこに置いてほしいか。**

## それぞれの予約の場所

| アプリ | やり方 | パソコンの電源が切れていても動く？ |
|---|---|---|
| Claude（アプリ、有料プランならどれでも） | チャットで「月曜日から金曜日の7時30分に、次のことをしてください: …」と書いて**スケジュール**（Schedule）。または**スケジュール**（Scheduled）> **新規タスク**（New task）> **手動で設定**（Set up manually） | 動きます。クラウドで動きます（パソコンのフォルダを選んだ場合を除く） |
| Claude Code、クラウドで（定期タスク、以前の「routines」） | ターミナルで`/schedule`、またはclaude.ai/code/routines > New task。GitHubのリポジトリのコピーの上で動くので、`clientes-privado/`は見えません | 動きます |
| Claude Code、パソコンで | Codeタブ > **スケジュール**（Scheduled）> **新規タスク**（New task）> **手動で設定**（Set up manually）> 詳細設定 > **このパソコンのみ**（Only on this computer） | 動きません。アプリを開き、パソコンがスリープしていない必要があります |
| ChatGPT | 新しいチャットで、指示の中に時間を書きます。**スケジュール**の中に表示されます | 動きます |
| ChatGPT、メールが届いたとき（Plus以上） | Gmailをつないだ**Work**で: きっかけ、条件、依頼を確認します | 動きます |
| Gemini | 曜日と時間を入れた依頼（スケジュール機能）か、入力欄の下の**Task** | 動きます。ただしTaskがパソコンのChromeを使う場合は別 |
| Grok | grok.com/automations | 動きます |

## テンプレート

| タスク | いつ | いちばん向いている場所 |
|---|---|---|
| [朝のお知らせ](aviso-de-la-manana.md) | 月曜日〜金曜日の7時30分 | Claude Code、あなたのフォルダで動くパソコンのタスク（`clientes-privado/`が見えます）。`manana`のSkill |
| [おはようございます](buenos-dias.md) | 月曜日〜金曜日の7時30分 | Claude（チャットからの定期タスク、クラウド）か、アプリをつないだChatGPT/Gemini |
| [未処理の書類](papeles-pendientes.md) | 毎週月曜日の8時 | Googleのコネクタ（ドライブとGmail）をつないだClaude |
| [月曜日のまとめ](resumen-del-lunes.md) | 毎週月曜日の8時 | Claude Code、あなたのフォルダで動くパソコンのタスク（パソコンはスリープなし） |
| [朝のメール](correos-de-la-manana.md) | 平日の8時 | Claude、Gmailのコネクタつきの定期タスク |
| [月末の締め](cierre-del-mes.md) | 毎月1日 | Claude Code、あなたのフォルダで動くパソコンのタスク |
| [引き継ぎ1 · 金曜日のメール](relevo-viernes-1-correo.md) | 金曜日の16時 | 有料のClaudeかChatGPT、Gmailつき |
| [引き継ぎ2 · 月曜日の準備](relevo-viernes-2-lunes-listo.md) | 金曜日の17時（引き継ぎ1の1時間後） | Claude Code、あなたのフォルダで動くパソコンのタスク |

**引き継ぎ:** 金曜日の2つのタスクは、順番に動きます。1つ目がファイルを残し、2つ目がそれを読みます。最初の数週間は、両方の結果を読んでください。
