---
name: revisar-mi-cerebro
description: Confere se o segundo cérebro está bem montado e em dia; contexto completo e vigente, regras sem contradições, Skills e subagentes bem formados e copiados para o Codex, caminhos que existem, nada de senhas ou dados de clientes fora do lugar, e o que se usa e o que não. Deixa um relatório com data em trabajos/revisiones/ com nota por área e as 3 melhorias que mais somam. Use quando disserem «revise o meu cérebro», «audite a pasta», «está tudo bem montado?», uma vez por mês e antes de uma mudança de computador.
---

# Revisar o meu cérebro

Uma revisão de estrutura: está bem montado? (Que parte do negócio melhorar é com o `mejorar-una-tarea`.) Só lê. Deixa um relatório e propõe; muda algo só com o OK.

## Passo 1 · A parte mecânica

```
python herramientas/revisar_repo.py
```

(No Mac, `python3`.) Arquivos obrigatórios, Skills com cabeçalho e name igual ao da pasta, cópia idêntica para o Codex, subagentes bem formados, `.gitignore` com o que não sobe, nada de senhas, nada de dados pessoais fora de `contexto/` e `clientes-privado/`. O que ele apontar vai primeiro no relatório.

## Passo 2 · As quatro áreas (nota de 0 a 5 cada)

### A · Contexto (ele me conhece?)
- `contexto/` sem [colchetes] em ficha, sobre-mi, voz e prioridades.
- A ficha tem preços, horário, políticas e pelo menos 5 perguntas frequentes.
- `prioridades.md` revisado há menos de 60 dias (veja a data do arquivo ou a última linha).
- `voz.md` com pelo menos uma mensagem real colada.

### B · Regras (ele sabe trabalhar?)
- `AGENTS.md` e `CLAUDE.md` coerentes (o CLAUDE importa o AGENTS; nada que diga o contrário nos dois).
- As regras duras estão lá (nada se envia sem OK; senhas no `.env`; clientes em `clientes-privado/`; o antigo para `archivo/`).
- `memoria/lecciones.md` com lições vivas e sem contradição entre duas delas.
- Nenhum caminho citado no `AGENTS.md` ou numa Skill aponta para um arquivo que não existe (Grep por `` `ruta/` `` e conferir).

### C · Capacidades (ele tem o que precisa?)
- Skills: cada uma com `name` igual ao da pasta e uma `description` que diz quando usar; não há duas chamadas pela mesma frase (compare as descrições).
- Subagentes com `name`, `description` e ferramentas mínimas.
- Scripts em `herramientas/`: cada um roda com `--help` ou sem argumentos sem quebrar (`python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"` no mínimo).
- Conectores: os que a pessoa disse que usa em `sobre-mi.md` estão conectados de verdade (pergunte se não der para conferir).

### D · Uso (ele é usado?)
- `trabajos/` com arquivos dos últimos 14 dias.
- `decisiones/registro.md` com entradas do último mês.
- As tarefas agendadas listadas como ativas em `tareas-programadas/` rodam de verdade? (a última saída em `trabajos/`).
- Skills sem nenhum uso em 60 dias: candidatas a arquivar, não a apagar.

## Passo 3 · O relatório

`trabajos/revisiones/AAAA-MM-DD.md`:

```
# Revisão · <data>
Mecânica: TUDO CERTO / <n> avisos
A Contexto: n/5 · B Regras: n/5 · C Capacidades: n/5 · D Uso: n/5 · Total: n/20

## O que falhou, com evidência
- <área> · <o quê> · <onde> · <como foi conferido>

## As 3 melhorias que mais somam (em ordem)
1. <o quê> → <quem> → <como conferir que ficou pronto>
2. ...
3. ...

## Comparado com a revisão anterior (se houver)
<o que subiu, o que baixou, o que foi corrigido>
```

Cada falha com evidência: caminho, linha ou comando. Sem evidência não é falha, é suspeita, e se chama assim.

## Passo 4 · O que se faz com cada coisa

- O mecânico (uma Skill sem cópia para o Codex, um name diferente da pasta): corrige-se na hora com o OK, não oferece risco.
- Uma contradição entre regras: mostra-se e o dono decide. Não se escolhe sozinho.
- Um caminho quebrado: corrige-se para o nome certo ou tira-se a referência.
- Contexto velho: propor o `entrevistame` com o tema concreto.
- Uma capacidade que falta: propor o `mejorar-una-tarea`.
- Não declare uma nota mais alta até a próxima revisão: o uso se constrói usando.

## Regras

- Só leitura. A única coisa que escreve é o relatório (e as correções mecânicas com OK).
- Nunca abre `.env` nem `clientes-privado/` para mostrar o conteúdo: só confirma que existem e que estão fora do git.
- Uma vez por mês basta. Antes de levar o cérebro para outro computador, é obrigatória.
