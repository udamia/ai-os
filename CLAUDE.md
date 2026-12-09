@AGENTS.md

## Só para o Claude Code

- As Skills estão em `.claude/skills/` e os subagentes em `.claude/agents/`. As mesmas Skills estão copiadas em `.agents/skills/` para o Codex: se você mudar uma, rode `python herramientas/sincronizar_skills.py` para que fiquem iguais.
- Se `contexto/ficha-del-negocio.md` tiver [colchetes], comece com `/empezar`.
- Nas primeiras semanas, trabalhe no modo Manual ou Plan: pergunte antes de editar arquivos ou rodar comandos.
- Antes de um commit, rode `herramientas/revisar_repo.py` com o Python (no Mac, `python3`) e me mostre o resultado. Se faltar o Python, me avise e me ajude a instalar pelo python.org.
- O que precisar rodar com horário: primeiro um teste à mão, depois uma tarefa agendada (`tareas-programadas/LEEME.md`). Nunca deixe rodando sozinho antes de eu ler a primeira vez.
