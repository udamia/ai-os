# テンプレート: 仕事がひとりでに回るように

アシスタントが読める形の、空のシートです。コピーして一度記入すれば、あとはあなたのOKを得ながら、アシスタントが最新の状態に保ちます。

| テンプレート | 何のため | 実際に使うコピーの置き場所 |
|---|---|---|
| `presupuesto.md` | わかりやすく、受け入れやすい見積書 | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | 誰が何を待っていて、いつ連絡すべきか | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | 受け取るお金、その期日、支払われたもの | `clientes-privado/cobros.csv` |
| `tareas.md` | 日付つきのやることリスト | `clientes-privado/tareas.md` |
| `caja.csv` | 実際の収入と支出をすべて記録し、その日とその月にいくら残ったかを知る（`profit-y-caja`） | `clientes-privado/caja.csv` |
| `reclamos.csv` | 苦情や返金を、それぞれ番号つきで。見落としたまま残るものをなくします（`reclamos-y-devoluciones`） | `clientes-privado/reclamos.csv` |
| `pendientes.md` | 頼まれた請求書や領収書、返金の記録、領収書のない経費。週に一度まとめて片づけます | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | 毎月税理士に渡すもの | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | 口コミをお願いする、届いた口コミに返信する | そのまま使います |
| `contenido-semanal.md` | 毎週の投稿を、ひとつの場所で | `trabajos/contenido/` |
| `acta-de-reunion.md` | 何を話し、誰が何をするか | `trabajos/actas/` |
| `plan-de-la-semana.md` | 月曜日の10分で立てる計画 | `trabajos/semana-<fecha>.md` |

**お客様のデータが入るもの**（フォローアップ、入金、請求書、お客様の名前が出るならタスクも）は`clientes-privado/`に置きます。ここはGitHubにアップロードされません。ほかのものは`trabajos/`でかまいません。

**アシスタントへの頼み方:** 「[お客様]をフォローアップに足して。今日見積もりを送ったので、木曜日に連絡します」。「[お客様]の入金を支払い済みにして」。「今週の計画を立てて」。ファイルを編集し、変わった行を見せてくれます。

**CSVファイル**は、Excel、Googleスプレッドシート、Numbersで開けます。保存するときはいつもCSVで、1行目はそのままにしてください。Excelでは「**CSV UTF-8（コンマ区切り）**」を選びます（ふつうの「CSV」だと、日本語が文字化けすることがあります）。

**プログラムが読む言葉:** 1行目の列の名前と、いくつかの状態を表す言葉は、プログラムが探すのでそのままにしてください。`cobros.csv`のestadoは`pendiente`（未払い）、`pagado`（支払い済み）、`cancelado`（取り消し）。`seguimiento.csv`のestadoは`abierto`（対応中）か`cerrado`（完了）。`tareas.md`では、期日を「· vence YYYY-MM-DD」と書きます（vence = 期日。「期限」と書いても読めます）。
