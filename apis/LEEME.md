# APIs: o seu assistente usando o Claude, o ChatGPT ou o Gemini a partir de um programa

Esta pasta serve para quando **um programa seu** precisa de IA sem você estar no chat (capítulo 17 do livro). Para conversar, usar o Claude Code ou agendar tarefas, **você não precisa dela**: o seu plano basta.

## O que tem dentro

| Arquivo | O que faz |
|---|---|
| `probar_api.py` | Guarda a sua chave no `.env` sem mostrar e testa com um pedido bem pequeno. Serve para Claude, OpenAI e Gemini |
| `resumir_y_avisar.py` | O exercício de ponta a ponta: resume um arquivo de `trabajos/` com o Claude pela API e envia para você no Telegram |

Os dois só usam o que vem com o Python: você não precisa instalar nada. No Mac, escreva `python3` em vez de `python`.

## O passo a passo curto

1. **Escolha uma empresa só,** a que você já usa.
2. **Crie a chave** com um nome que diga para que serve, e com data de vencimento:
   - Claude: **platform.claude.com > API keys > Create key**, e escolha um **Workspace** para a chave: o do seu programa ou o **Default**. Uma chave sem workspace não funciona sozinha (se você já tiver uma assim, preencha `ANTHROPIC_WORKSPACE_ID` no `.env`).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (permissões **Restricted** se você souber o que ela usa).
   - Gemini: **aistudio.google.com > API keys > Create API key**, e depois **Add restrictions > Restrict to Gemini API only**.
   Ela aparece **uma vez só**: copie na hora.
3. **Coloque um limite de gasto antes de usar:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (melhor: um **Workspace** separado com o seu próprio limite, e a chave criada nesse workspace).
   - OpenAI: **Limits > Spend > Edit spend limit** e ligue **Enforce a hard limit**. Na primeira compra, desligue **Use auto-reload**.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   Coloque o crédito mínimo e deixe a recarga automática desligada no começo.
4. **Guarde a chave** a partir da pasta principal:
   ```
   python apis/probar_api.py --configurar claude
   ```
   (ou `openai`, ou `gemini`). Ele pede sem mostrar e guarda no `.env`.
5. **Teste:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "Me diga numa frase o que é uma API"
   ```
6. **Confira o gasto** na página **Usage** do console daquela empresa.
7. **O exercício de ponta a ponta** (também precisa do bot de avisos: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Antes de cada push:** `python herramientas/revisar_repo.py` tem que dizer TUDO CERTO.

## As regras de uma chave

- **Nunca** num chat (nem no do Claude Code), no GitHub, no AGENTS.md, no CLAUDE.md ou numa mensagem.
- **Só no `.env`** desta pasta, que não sobe. Não como variável do computador inteiro: assim o Claude Code continua usando o seu plano.
- **Uma chave por uso,** com limite de gasto e data de vencimento.
- **Troque** a cada 3 meses: crie a nova, troque no `.env`, teste, e só então apague a antiga.

## Se uma chave vazou

1. Desative ou apague na hora pelo console (Claude: **Disable** ou **Delete**; OpenAI: a lixeira; Google: desative no console do Google Cloud).
2. Crie outra e guarde com `--configurar`.
3. Confira o gasto dos últimos dias.
4. Descubra onde ela foi parar. Se foi no GitHub, apagar o arquivo não basta: fica no histórico. Primeiro a chave.
5. Anote em `decisiones/registro.md`.

## Conectar uma API nova

Peça ao seu assistente assim:

```
Quero conectar o meu cérebro à API de [nome do app] para [o que você quer que ele faça]. Primeiro leia a documentação oficial e me explique em palavras simples que permissões ela pede, quanto custa, que limites tem e como desligar. Depois me proponha o plano e espere o meu OK. Regras: o programa vai em apis/, lê a chave do .env com o nome que você me disser (não me peça a chave nem leia o .env), só leitura se isso bastar, com uma opção --ver que mostre o que faria sem fazer, e nada se envia, apaga ou paga sem o meu OK. Antes do commit, rode herramientas/revisar_repo.py.
```

**Google (Gmail, Agenda, Drive):** o **conector** da sua IA quase sempre é a melhor opção. Se um programa próprio precisar da API do Google, os arquivos `credentials.json` e `token.json` são chaves: o `.gitignore` já deixa eles fora do GitHub.
