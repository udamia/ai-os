# Telegram: falar com o seu cérebro pelo celular

Para fazer com o seu assistente ao lado, um passo de cada vez, escreva `/configurar-telegram`.

Há dois jeitos. Comece pelo primeiro.

| | Para quê | O que precisa |
|---|---|---|
| **1 · O canal do Claude Code** | Você escreve para o bot e o seu cérebro responde, com os seus arquivos e as suas regras | Um plano pago do Claude, o Claude Code aberto com o canal e o computador ligado |
| **2 · O aviso** (`avisar.py`) | Uma tarefa agendada envia uma mensagem quando termina: «Resumo pronto» | Python no seu computador e **outro bot**, só para avisos, com o token dele no seu `.env` |

---

## 1 · O canal do Claude Code (em fase de testes)

**Passo 1 · Crie o bot.** No Telegram, procure **@BotFather** (com o selo azul), escreva `/newbot`, escolha um nome e um nome de usuário que termine em `bot`. Ele dá um **token**: quem tiver o token controla o seu bot. Não cole em nenhum chat nem neste repositório.

**Passo 2 · Instale o canal.** Você precisa do Bun instalado (peça ao Claude Code: «Instale o Bun no meu computador e me explique o que é»). Depois, dentro do Claude Code:

```
/plugin install telegram@claude-plugins-official
```

Se aparecer «Run /reload-plugins to apply», escreva `/reload-plugins`.

**Passo 3 · Passe o token.**

```
/telegram:configure <seu-token>
```

O token fica guardado no seu computador, fora desta pasta.

**Passo 4 · Abra o Claude Code com o canal.** Saia com `/exit` e, no terminal, dentro da sua pasta:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Passo 5 · Pareie o seu Telegram.** Escreva qualquer coisa para o seu bot. Ele responde com um código. No Claude Code:

```
/telegram:access pair <código>
```

**Passo 6 · Feche a porta.** Para ele responder só você:

```
/telegram:access policy allowlist
```

**Tenha em mente:**

- As mensagens só chegam **enquanto essa sessão estiver aberta** e o computador ligado.
- Quem estiver na allowlist pode aprovar ou negar permissões: só você (ou alguém de muita confiança).
- Se o bot não responder, você esqueceu de abrir com `--channels`.
- Se o token vazou: no @BotFather, `/token` dá um novo e o antigo deixa de funcionar.

---

## 2 · O aviso no seu celular (`avisar.py`)

Serve para uma tarefa que roda no seu computador avisar você quando termina.

1. **Crie um bot novo só para avisos** com o @BotFather (como no passo 1 de cima). Se você usar o mesmo bot do canal, o Telegram não deixa os dois lerem ao mesmo tempo.
2. **Abra você mesmo o terminal** (não peça ao Claude Code: assim o token nunca passa por nenhum chat), entre na sua pasta com `cd` e escreva:

```
python telegram/avisar.py --configurar
```

   (No Mac, `python3`.) Cole o token quando ele pedir (fica escondido enquanto você cola), escreva «oi» para o bot novo pelo Telegram e aperte Enter. O programa guarda o token e o número do seu chat no arquivo `.env`, que não sobe para o GitHub.
3. Teste sem enviar nada: `python telegram/avisar.py --ver "Oi, sou o seu cérebro"`.
4. Envie de verdade: `python telegram/avisar.py "Oi, sou o seu cérebro"`.

Se disser que não encontra o Python, instale pelo python.org (no Windows, marque «Add python.exe to PATH»).

**O aviso da manhã** já usa: `python herramientas/aviso_manana.py --telegram` envia os números do dia (sem nomes de clientes) assim que este bot estiver configurado.

Numa tarefa agendada, acrescente no final da instrução: «Quando terminar, rode `python telegram/avisar.py "<resumo numa linha>"`».

**O que nunca passa pelo Telegram:** chaves, senhas, dados de clientes. O aviso diz «pronto, está em trabajos/», não o conteúdo.
