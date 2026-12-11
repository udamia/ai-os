---
name: configurar-telegram
description: Conecta o Telegram a este Segundo Cérebro para falar com ele pelo celular e receber avisos. Faz a instalação junto com a pessoa, um passo de cada vez. Usa-se somente quando escrevem o comando /configurar-telegram (no Codex, $configurar-telegram). Mencionar o Telegram em uma conversa não ativa esta Skill.
disable-model-invocation: true
---

# O seu assistente, no Telegram

No final, a pessoa escreve para o bot dela de onde estiver («quem está me devendo?», «monte um orçamento para a Marta») e quem responde é este mesmo cérebro, com os seus arquivos e as suas regras.

**Como funciona, para contar a ela:** no computador fica aberta uma janela que atende o Telegram. Deixe o computador ligado: é dali que o seu assistente trabalha. É uma função do Claude Code chamada «canais», incluída no plano dela; a Anthropic a oferece como prévia e vai melhorando. Guia oficial: https://code.claude.com/docs/en/channels

**Como você trabalha:** um passo por mensagem. Você faz a parte do computador; ela, a do celular. Antes de instalar algo, diga o que é em uma linha e espere o OK. Comece sempre por `python telegram/conectar.py --revisar` (no Mac, `python3`): diz o que está pronto e qual é o próximo passo. Se já houver passos feitos, siga dali.

## Passo 1 · O bot (no celular)

1. Abrir o Telegram e procurar **@BotFather** (o que tem o selo azul).
2. Escrever para ele `/newbot`. Ele pede um nome («Assistente da Marta») e um nome de usuário terminado em `bot` (`assistente_marta_bot`; se estiver ocupado, outro).
3. O BotFather responde com uma **chave**: números, dois pontos e letras. É só dela. Que deixe ali: vai usar no Passo 3.

## Passo 2 · Os programas (você faz)

Conforme o que faltar em `--revisar`:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Claude Code no terminal | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (une o Telegram ao Claude) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Depois, o complemento oficial do Telegram (pode levar alguns minutos):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Se uma janela recém-aberta disser que não encontra `claude`, use o caminho completo: `~/.local/bin/claude`.

## Passo 3 · Guardar a chave

Rode `python telegram/conectar.py --abrir-llave`. Abre uma janela: ali ela cola a chave e aperta Enter. A chave não aparece ao colar. O programa confere se é válida e a guarda no computador dela.

Se ela colar no chat, acompanhe para pedir outra (no BotFather, `/revoke`): assim a que vale está somente com ela.

## Passo 4 · Parear

1. Rode `python telegram/conectar.py --abrir`. Abre a janela do assistente dela. Na primeira vez pode pedir que entre com a conta do Claude e confirme que confia na pasta: que diga que sim.
2. Pelo celular, que escreva «oi» para o bot. O bot responde com um código.
3. **Nessa janela**, que escreva `/telegram:access pair` e o código.
4. E depois: `/telegram:access policy allowlist`. Com isso o bot responde somente a ela.

## Passo 5 · Os avisos e o atalho

1. `python telegram/conectar.py --vincular`: os avisos (o da manhã, os de tarefas que terminam) saem pelo mesmo bot.
2. `python telegram/avisar.py "Oi, sou o seu cérebro"`: tem que chegar para ela.
3. `python telegram/conectar.py --acceso`: deixa na Área de Trabalho «Meu assistente no Telegram». Dois cliques e ele fica atendendo.
4. Para atender o dia todo: que o computador não entre em suspensão enquanto está na tomada (Windows: **Configurações > Sistema > Energia**; Mac: **Ajustes do Sistema > Bateria** ou **Energia**).

## Passo 6 · A primeira conversa

Que ela teste pelo celular, nesta ordem: «Como estamos?» · «O que posso pedir a você por aqui?» · um orçamento de verdade. Quando o assistente precisa de permissão para algo, chegam a ela no Telegram os botões para dizer sim ou não.

Pergunte uma coisa só: «Você quer que pelo Telegram eu cite os seus clientes pelo nome, ou prefere que eu diga só as quantidades?». Guarde a resposta em `contexto/telegram.md` (`Nomes de clientes: sim` ou `não`). Se disser que sim, some com o OK dela esta linha no final das regras de `AGENTS.md`: «Pelo Telegram, no meu chat privado com o bot, pode citar os meus clientes; telefones, documentos e dados de saúde, não».

Como ele responde pelo celular: Skill `atender-telegram`.

Feche com `python telegram/conectar.py --revisar`: tudo em ✅. Anote em `decisiones/registro.md`: «[data] · Telegram conectado».

## Se algo não responder

- O bot não responde: a janela precisa estar aberta. Dois cliques no atalho.
- Diz que outro programa lê o bot (409): ficou outra janela aberta. Fechar todas e abrir uma.
- Trocou de chave: `--abrir-llave` de novo.
- Tudo em ✅ e continua calado: fechar a janela, abrir de novo e olhar a primeira linha que ela escreve.
