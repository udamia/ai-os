# あなたのAIセカンドブレイン

Claude Code（またはCodex）が、**初日からあなたの仕事のアシスタント**として働けるように、すべてを設定済みのフォルダです。あなたが誰か、何を売っていて、いくらで、どんな話し方をするかを知っています。あなたの職業を理解しています。毎朝、その日にやることを教えてくれます。あなたの料金でWhatsAppに返信できるようにします。そして販売ページを半日で作ります。

プログラミングの知識はいりません。4つのステップで、初回は40分ほどです。

---

## ステップ0 · 用意するもの（5分）

- **Claudeの有料アカウント**（Proプラン以上）。Claude Codeは無料プランでは使えません。
- **パソコンのClaudeアプリ**（WindowsまたはMac）。ここに**Code**のタブがあります。Codex（ChatGPT）が好みなら、それでも使えます。下の「Codexで使う場合」を見てください。
- **Python:** 今は必要ありません。Skillが必要とするとき（朝のお知らせ、アップロード前の確認）に、Claudeがそう伝え、python.orgからのインストールを3分で案内します。
- **GitHub:** なくてもかまいません。リポジトリは公開されていて、アカウントがなくてもダウンロードできます。アカウントが役に立つのは、セカンドブレインのバックアップを取りたいときだけです（このページの最後）。

各ステップの所要時間: ステップ1は5〜10分 · ステップ2は1分 · ステップ3は15〜20分 · ステップ4は5分。


---

## 4つのステップで導入

### 1 · フォルダをダウンロードして開く（5〜10分）

Claude Codeは**フォルダの中で**働きます。まずフォルダを選び、そのあとでチャットします。そのため、このステップは3つに分かれています。

**1a · 「ドキュメント」フォルダでClaude Codeを開きます**（Macでは「書類」）。Claudeアプリの**Code**タブで「フォルダを開く」（または「プロジェクトを選択」など、似た名前のボタン）をタップし、**ドキュメント**を選びます。

**1b · 次のメッセージを貼り付けます**

```
リポジトリ https://github.com/udamia/ai-os の「ja」ブランチ（日本語版）を、ここ「ドキュメント」の中の mi-cerebro という新しいフォルダにダウンロードしてください。gitが入っていなければ、「ja」ブランチのzip（https://github.com/udamia/ai-os/archive/refs/heads/ja.zip）をダウンロードし、その名前のフォルダに展開してください。終わったら「完了: Claude Codeを閉じて、mi-cerebroの中で開き直してください」とだけ伝え、ほかには何もしないでください。
```

**1c · 閉じて、`mi-cerebro`の中で開き直します。** ここが大事なところです。Skill（`/empezar`とほかの52個）は、Claude Codeをそのフォルダの**中で**開いたときにだけ使えます。Codeタブに戻り、「フォルダを開く」で`ドキュメント > mi-cerebro`を選びます。次のように入力します。

```
/empezar
```

`/empezar`が出てこないときは、ひとつ上のフォルダにいます。閉じて、`mi-cerebro`の中で開き直してください。

**gitを使わず、何も貼り付けない方法:** ブラウザでリポジトリを開き、左上の「main」をブランチ**ja**に切り替え、緑のボタン**Code > Download ZIP**を押します。`ドキュメント`の中に展開し、フォルダの名前を`mi-cerebro`に変えます。そのあと1cへ。

📹 **動画1 · 「フォルダをダウンロードして開く」（60秒）。** 台本: *「Claudeを開いて、Codeタブで『ドキュメント』を選びます。メッセージを貼り付けます。Claudeがフォルダをダウンロードして『完了』と教えてくれます。ここからが大事です。閉じて、開き直して、mi-cerebroを選びます。/empezarと入力します。出てこなければ、ひとつ上のフォルダにいます。閉じて、mi-cerebroに入り直してください。」*

### 2 · 職業を選ぶ（1分）

Claudeが番号つきの一覧（税理士・会計士、弁護士、医師、建築士、店舗経営、職人、起業家など、全部で18）を見せて、あなたにいちばん近いものを聞きます。番号を答えるだけです。それで職業のSkillが有効になります。毎日の仕事、よくあるメッセージ、書類、そして法律上やってはいけないことが入っています。

📹 **動画2 · 「あなたの職業」（30秒）。** 台本: *「一覧が表示されます。『8番、店舗経営』と答えます。Claudeは店舗経営のSkillを読み、そこからはお店のアシスタントとして考えます。料金、在庫、発送、キャンペーン。」*

### 3 · 仕事のことを一度だけ伝える（15〜20分）

短い質問が15ほど、**1回にひとつずつ**来ます。名前、売っているもの、料金、営業時間、支払い方法、いつも聞かれる質問、書き方。答えるたびに、すぐ`contexto/`に保存されます。疲れたら止めて、あとで「empezarの続きをしましょう」と言えば再開できます。

📹 **動画3 · 「あなたの仕事」（60秒）。** 台本: *「質問は1回にひとつ。一緒に働き始める新しい人に話すつもりで答えます。最後に、料金、営業時間、方針、よくある質問がそろったシートを見せてくれます。全部がひとつのファイルにまとまり、そのあとは何をするにもそれを使います。」*

### 4 · 完了: もう動いています（5分）

終わると、Claudeが**朝のお知らせ**（入金を確認すること、連絡する相手、期日が来るもの）を見せてくれます。そのためにPythonが入っていなければ、案内しながらインストールします。WhatsApp Businessに貼り付けるだけの、あなたの料金入りの**WhatsAppの返信文**も用意します。そして、いつでも頼める**販売ページ**の頼み方を教えてくれます。閉じて、`mi-cerebro`の中で開き直し、こう入力してください: **今日はどう？**

📹 **動画4 · 「もう動いています」（60秒）。** 台本: *「閉じて、開きます。『今日はどう？』と聞くと、今日やることを教えてくれます。『佐藤さんに貯水タンク清掃の見積もりを作って』と言えば、あなたの料金で作ります。『WhatsAppの返信を用意して』と言えば、そろえてくれます。あなたのOKなしには何も送りません。必ずあなたが先に確認します。」*

**Codexで使う場合（ChatGPT）:** パソコンでChatGPTアプリを開き、メニューで**Codex**を選んで、`mi-cerebro`フォルダを開きます。Skillは`.agents/skills/`にあります。「empezarのスキルを使って」と頼んでください（ターミナルなら`$empezar`）。

---

## 中に入っているもの

| フォルダまたはファイル | 中身 | さわるのは… |
|---|---|---|
| `AGENTS.md` | **アシスタントのマニュアル**。あなたが誰か、どう話すか、絶対にしないこと、どこに何があるか。CodexとClaude Codeが読みます | `empezar`が記入します。あとはルールが変わったとき |
| `CLAUDE.md` | Claude Codeに「AGENTS.mdを読んで」と伝え、Claudeだけのことを足します | ほとんどさわりません |
| `contexto/` | あなたの情報: **仕事のシート**（料金、営業時間、方針、よくある質問）、あなたについて、書き方、優先事項 | `empezar`が記入します。料金が変わったらあなたが |
| `profesiones/` | **職業別の18のSkill**の索引 | `empezar`でひとつ選びます |
| `.claude/skills/` | **52のSkill**（手順書）: 初期設定、朝のお知らせ、WhatsApp、販売ページ、仕事向けの30個と職業別の18個 | `/`と名前を入力するか、自分の言葉で頼みます |
| `.agents/skills/` | Codex用の同じSkill | 同じです。いつもセットで動きます |
| `.claude/agents/` | **7つのサブエージェント**: 下書きの見直し役、調査役、請求書の整理役、ルールの確認役、販売ページの見直し役、投稿の採点役、ネイティブの翻訳チェック役 | 「revisor-de-landingで…を見て」 |
| `asistentes/` | **すぐ使える20のアシスタント**（メール、お客様対応、見積もり、手続き、献立、旅行など）。ここで使うか、ChatGPT、Claude、Geminiのプロジェクトにコピーして使えます | ひとつ選んで使います |
| `agentes/` | 定期的に動かせる**16のエージェント**。人物像と指示つき（返事のない見積もり、明日の予約、口コミ、期日、毎朝のお知らせなど） | ひとつ選んで、予定に入れます |
| `tareas-programadas/` | Claude、ChatGPT、Gemini、Grok用の定期タスクのテンプレートと、朝のお知らせ | 何かを自動で動かしたいとき |
| `plantillas/` | **仕事がひとりでに回るための表**: 見積もり、お客様のフォローアップ、入金と期日、タスク、現金出納、苦情、未完了のこと、税理士に渡す請求書、口コミ、週の投稿、議事録、週の計画 | `clientes-privado/`か`trabajos/`にコピーして使います |
| `whatsapp/` | あなたの料金と話し方で**返信するWhatsApp**。3段階: すぐ使える返信文（今日から）、Make/Zapier/n8nと公式APIでの自動化（半日）、Claudeが書くボット | `whatsapp/LEEME.md` |
| `landing/` | **半日で作る販売ページ**: テンプレート、記入のしかた、見直し方、無料での公開方法 | `landing/LEEME.md` |
| `telegram/` | スマホからセカンドブレインと話し、お知らせを受け取ります | スマホでお知らせを受け取りたいとき |
| `apis/` | APIキーのテスト（自分のプログラムが必要とするときだけ） | ほとんどさわりません |
| `herramientas/` | `revisar_repo.py`（アップロード前の確認: キーがないか、個人情報が場違いな場所にないか）、`aviso_manana.py`、`revisar_landing.py`、`sincronizar_skills.py`、それにPDFの作り方とファイルの渡し方のガイド | アシスタントが実行します |
| `referencias/` | 参考資料や一覧、そして`conectores.md`: 何をつなぐか（Gmail、カレンダー、ドライブ、Notion）と、スマホから全部を使う方法 | 何かを足すとき |
| `decisiones/registro.md` | 何を決めたか、その理由。末尾に足すだけです | 大事なことを決めるたびに |
| `memoria/lecciones.md` | あなたの修正から生まれたルール | アシスタントが、あなたのOKを得て記入します |
| `trabajos/` · `archivo/` | アシスタントが作ったもの · 古いもの（何も削除せず、ここに移します） | 読むだけです |
| `clientes-privado/` | **お客様のデータ**（フォローアップ、入金、現金出納、苦情、未完了のこと、タスク）。`empezar`が作ります。**GitHubにはアップロードされません** | アシスタントが、あなたのOKを得て |
| `.gitignore` · `.claude/settings.json` | 絶対にアップロードしないもの · Claude Codeが読んだり見せたりできないもの（あなたのキー） | 削除しないでください |

---

## Skillの一覧（できること別）

**始める・保つ:** `empezar` · `manana`（毎朝のお知らせ） · `aprender`（教訓。`lecciones-del-dia`はその近道） · `ordenar`（保存とバックアップ） · `entrevistame` · `mejorar-una-tarea`（今週のタスク） · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`。

**お客様とお金:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`。

**売る:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`。

**投稿とSNS:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`。

**デジタル商品:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`。

**職業別:** `profesion-contador`、`-abogado`、`-medico`、`-psicologo`、`-odontologo`、`-nutricionista`、`-arquitecto`、`-comerciante`、`-inmobiliaria`、`-gastronomia`、`-docente`、`-disenador`、`-consultor`、`-marketing`、`-recursos-humanos`、`-oficios`、`-emprendedor`、`-veterinario`。

Claude Codeでは`/`と名前。Codexでは「Xのスキルを使って」か`$X`。自分の言葉で頼んでもかまいません。合うSkillがあれば、自分で使います。

---

## 譲れないルール（AGENTS.mdに書いてあります）

1. 送る、消す、公開する、支払うものは、あなたが承認します。OKはそのこと、その1回にだけ有効です。
2. お客様へのメールやメッセージは下書きのままにします。
3. キー、パスワード、トークンは**絶対に**このフォルダに置きません。アップロードされない`.env`ファイルに入れます（`.env.ejemplo`を参照）。
4. お客様の実際のデータは`clientes-privado/`へ。ここもアップロードされません。
5. 料金は仕事のシートから取ります。載っていないものは[要確認]。作り話はしません。
6. 古いものは削除しません。`archivo/`に移します。
7. 医療、法律、会計、お金の助言は、下書きと資料です。判断と署名はあなたがします。

---

## スマホから使う

方法は3つです（詳しくは`referencias/conectores.md`）。

- **Claudeアプリ**（iOSとAndroid）の**Code**タブ: セッションを見て管理できます。**Remote Control**（パソコンで`/remote-control`）を使えば、パソコンで動いているセッションを、あなたのファイルごとスマホから操作できます。
- **Telegram:** パソコンがついている間、セカンドブレインを使って返事をくれるボット（`telegram/LEEME.md`）。話しかけなくても届く朝のお知らせも。
- **WhatsApp:** セカンドブレインとは話しません。お客様に返信する、あなたのWhatsAppです（`whatsapp/`）。日本でLINE公式アカウントを使っている場合も、同じ返信文を応答メッセージに使えます。

---

## GitHubでのバックアップ（任意）

セカンドブレインのバックアップを取りたいときは、GitHubのアカウントを作り、**GitHub Desktop**をインストールします。**File > Add local repository**で`mi-cerebro`フォルダを追加し、**Private**にチェックを入れて**Publish repository**を押します。それからは、保存したいときに`ordenar`のSkillがやってくれます（先に確認も実行します）。

```
python herramientas/revisar_repo.py
```

（Macでは`python3`。）**すべてOK**と表示されれば大丈夫です。何か知らせてきたら、ほとんどの場合、キーを場違いな場所に貼り付けた、`clientes-privado/`の外にお客様のデータがある、記入していない[かっこ]がある、のどれかです。

---

## もっと先へ進みたいとき

セカンドブレインは、4つのステップだけでもう働いています。そして、使いたくなったときのために、ほかにも用意があります。こう入力します:

```
/ver-opciones
```

できることがひとつずつ、何に役立つか、例、入力する言葉と一緒に出てきます。フォルダの **`opciones.html`** にも同じものがあります。ダブルクリックで開きます。

| ほしいもの | 入力する言葉 |
|---|---|
| 公開された、あなたの販売ページ | `/configurar-pagina` |
| あなたの料金で返信するWhatsApp | `/configurar-whatsapp` |
| スマホから話せる、Telegramのアシスタント | `/configurar-telegram` |
| Instagram: 投稿を見て、「はい」と言えば公開 | `/configurar-instagram` |
| 支払い、電話、期限のリマインダー | `/configurar-recordatorios` |
| 朝のお知らせに、メールと予定 | `/configurar-correo` |
| 仕事を用意しておいてくれるエージェント | `/configurar-agentes` |
| テーマごとのアシスタント | `/configurar-asistentes` |
| スマホのClaudeアプリとの接続 | `/configurar-celular` |
| フォルダの非公開の控え | `/configurar-copia` |
| あなたの本やガイドの販売 | `/configurar-producto` |
| WhatsAppとInstagram用の、Metaのアプリ | `/configurar-meta` |
| VS Codeで、いくつもの作業を同時に | `/configurar-experto` |

アシスタントが、一歩ずつ一緒に進めます。Codexでは`$`をつけます: `$configurar-telegram`。

**フォルダの最新版を取り込むには** 、こう伝えます: 「セカンドブレインを更新して」。あなたの情報はそのままです。アシスタントが知らなければ、これを貼り付けてください:

```
https://raw.githubusercontent.com/udamia/ai-os/ja/herramientas/actualizar.py を私のセカンドブレインのherramientasフォルダにダウンロードして、python herramientas/actualizar.py を動かし、何が届くかを教えてください。私がOKと言ったら、--hacer をつけてもう一度動かしてください。
```

---

## うまくいかないとき

| こうなったら… | これを試します |
|---|---|
| `/empezar`が出てこない | ひとつ上のフォルダにいます。閉じて、Claude Codeを`mi-cerebro`の**中で**開いてください（ステップ1c）。それでも出なければ「empezarのスキルを使って」と入力します |
| Claudeが私のルールを読まない | 同じ原因です。ドキュメントではなく、`mi-cerebro`の中で開いてください |
| `/`でSkillが出てこない | どれも`.claude/skills/<名前>/SKILL.md`にあり、`name`がフォルダ名と同じでなければなりません。`python herramientas/revisar_repo.py`が教えてくれます |
| CodexがSkillを見つけない | `python herramientas/sincronizar_skills.py`が`.agents/skills/`にコピーします |
| `python`が見つからないと言われる | Claudeに「Pythonをインストールして、それが何か説明して」と頼みます。またはpython.orgから（Windowsでは「Add python.exe to PATH」にチェック。Macでは`python3`と入力） |
| 朝のお知らせに「ありません: cobros.csv」と出る | 表示された名前でテンプレートを`clientes-privado/`にコピーします（`empezar`のステップ3でやります） |
| GitHub Desktopが`.env`や`clientes-privado/`をアップロードしようとする | アップロードしないでください。フォルダに`.gitignore`が残っているか確認します |
| アシスタントが何をしたかわからない | 「今週やったことを短い表で教えて」 |

アプリはよく変わります。ボタンの名前が違ったら、いちばん近いものを探してください。このフォルダの大事な部分（マニュアル、あなたの情報、手順）は、それでも変わらず使えます。

---

© UDAMIA · 利用ライセンスは`LICENCIA.md`にあります。
