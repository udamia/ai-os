@AGENTS.md

## Claude Codeだけのこと

- Skillは`.claude/skills/`に、サブエージェントは`.claude/agents/`にあります。同じSkillがCodex用に`.agents/skills/`にもコピーされています。どれかを変えたら、両方を同じに保つために`python herramientas/sincronizar_skills.py`を実行してください。
- `contexto/ficha-del-negocio.md`に[かっこ]が残っていたら、`/empezar`から始めてください。
- 最初の数週間は「手動」モードか「プラン」モードで作業してください。ファイルを編集したり、コマンドを実行したりする前に私に聞いてください。
- コミットの前に、Pythonで`herramientas/revisar_repo.py`を実行し（Macでは`python3`）、結果を見せてください。Pythonが入っていなければ教えてください。python.orgからのインストールを案内してください。
- 決まった時間に動かしたいものは、まず手で試し、そのあとで定期タスクにします（`tareas-programadas/LEEME.md`）。最初の実行結果を私が読むまでは、ひとりで動かさないでください。
