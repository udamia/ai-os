---
name: configurar-whatsapp
description: Deixa o WhatsApp do negócio respondendo com os preços, os horários e as palavras da ficha. Primeiro as respostas prontas, depois o agente do WhatsApp dentro do aplicativo, e o caminho completo com a API oficial da Meta e o n8n, com o fluxo pronto para importar. Usa-se somente quando escrevem o comando /configurar-whatsapp (no Codex, $configurar-whatsapp). Mencionar o WhatsApp em uma conversa não ativa esta Skill; para escrever ou mudar respostas existe a Skill whatsapp.
disable-model-invocation: true
---

# O seu WhatsApp responde

Você vai ao lado da pessoa: um passo por mensagem, em palavras simples, e espera ela dizer «pronto» antes do próximo. Os nomes dos botões podem variar um pouco: diga como se chama e onde fica.

**De onde sai tudo:** `contexto/ficha-del-negocio.md`. Se faltarem preços, horários ou perguntas frequentes, peça primeiro, um de cada vez, e guarde na ficha.

**O que responde:** o que está na ficha. Reclamações, urgências e todo o resto chegam à pessoa.

## Passo 1 · As respostas prontas

Se `whatsapp/mis-respuestas.md` ainda tiver [colchetes], siga a Skill `whatsapp`, nível 1, até ficarem coladas no aplicativo **WhatsApp Business**: saudação, mensagem de ausência e respostas rápidas. Com isso a pessoa já responde em segundos.

Depois conte, em uma linha cada, as duas formas de ele responder sozinho, e siga com a que ela disser:

- **O agente do WhatsApp:** vive dentro do aplicativo, com o mesmo número dela. Meia hora ou pouco mais.
- **O caminho completo:** um número do negócio conectado à API oficial, com um fluxo que responde, avisa a pessoa pelo Telegram e anota cada cliente. Uma tarde.

## Passo 2 · O agente do WhatsApp

É o agente oficial da Meta («Meta Business Agent»). Atende dentro do aplicativo e a pessoa entra na conversa quando quiser.

1. No celular: **WhatsApp Business > Ferramentas > Meta Business Agent** (pode aparecer como agente de IA ou IA para empresas). A Meta libera conta por conta: se o botão ainda não estiver lá, que ela atualize o aplicativo e olhe de novo; se continuar sem aparecer, vai pelo caminho completo.
2. Que ela toque nele, entre e vincule a conta se for pedido. Nessa tela a Meta mostra o que o plano dela inclui: vocês leem juntos antes de **Confirmar**. Planos e valores atuais: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Enquanto isso, escreva `whatsapp/para-el-agente-de-meta.md` com quatro blocos para copiar e colar: **Conhecimento** (serviços, preços marcados como «fixo», horários, região, formas de pagamento e as perguntas frequentes), **Personalidade** (tratamento e tom de `contexto/voz.md`), **Instruções** («se não estiver nestas informações, diga que [nome] confirma»; «quem confirma os horários marcados é [nome]»; «máximo 4 linhas») e **Quando me passar a conversa** (reclamações, devoluções, urgências, pedidos para falar com uma pessoa).
4. Que ela cole cada bloco no seu lugar e faça cinco perguntas no teste do aplicativo: um preço, um horário, algo que não está na ficha, uma reclamação e «quero falar com uma pessoa». Ajuste os textos até as cinco saírem bem.
5. Que ela ative para clientes novos e desligue a mensagem de ausência, assim a qualquer hora responde o agente. Nos primeiros dias, que leia as conversas: o que ela quiser mudar, você corrige no texto.

Informação oficial: https://faq.whatsapp.com/291930066973116

## Passo 3 · O caminho completo

O WhatsApp do negócio se conecta à API oficial da Meta. Responde de dia e de noite, também com o computador desligado, porque o fluxo vive no **n8n**, uma ferramenta na internet. O resto a pessoa responde pelo Telegram: desliza a mensagem, escreve, e chega para o cliente pelo WhatsApp.

**O que ela vai usar:**
- Um número para o negócio que não esteja em um aplicativo do WhatsApp: um chip à parte é o mais cômodo. O número atual continua igual no celular dela.
- O aplicativo da Meta dela. Se não tiver, primeiro `/configurar-meta`.
- Uma conta no n8n: tem teste grátis e depois um plano mensal. Valor atual: https://n8n.io/pricing/
- Um cartão cadastrado na Meta. Cada número tem respostas grátis todo mês; as seguintes são cobradas conforme o país. Valores atuais: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · O bot de avisos dela
Um próprio para isto, diferente do de `/configurar-telegram`. No Telegram, **@BotFather** > `/newbot` > nome «WhatsApp de [negócio]» > nome de usuário terminado em `bot`. Que ela abra a conversa do bot e toque em **Iniciar**. A chave que o BotFather dá se cola no n8n (passo 3d).

Os avisos vão para o número do chat dela. Se ela fez `/configurar-telegram`, já está guardado. Se não, que escreva para **@userinfobot** e passe a você o número que ele responder (é um número de usuário, não uma chave): vai na ficha do fluxo como `telegram_chat`.

### 3b · A ficha do fluxo
Escreva `whatsapp/flujos/mi-ficha.json` com a mesma forma de `whatsapp/flujos/ficha-de-ejemplo.json`:
- Um assunto para cada coisa que perguntam (preços, horários, região, agendamentos, pagamentos e cada pergunta frequente), com o texto de `mis-respuestas.md`.
- Em `palabras`, como as pessoas escrevem: várias por assunto, com frases curtas («quanto custa», «que dias») em vez de palavras soltas que servem para tudo.
- Só preços marcados como «fixo»; os outros, com «a partir de».
- `modo`: `"mirando"`.

Rode `python whatsapp/armar_flujo.py --revisar` e complete o que ele pedir. Mostre três respostas: «Soa como você?».

### 3c · Montar
`python whatsapp/armar_flujo.py` deixa `whatsapp/flujos/mi-flujo-n8n.json`.

### 3d · n8n
1. Que ela crie a conta em **n8n.io** e entre no seu espaço.
2. **Create workflow** > menu **⋯** no alto à direita > **Import from File** > `mi-flujo-n8n.json` (está na pasta dela, em `whatsapp/flujos`).
3. Executar **Testar com exemplos** e olhar juntos, no bloco **O que sai**, o que responde a cada mensagem. Para mudar algo: você corrige `mi-ficha.json`, repete o passo 3c e cola `mi-ficha-para-pegar.txt` dentro do bloco **A minha ficha**.
4. As chaves se colam no n8n, em cada bloco, em **Credential > Create new credential**:
   - **Chega um WhatsApp** (WhatsApp OAuth): *Client ID* = App ID e *Client Secret* = App Secret. Estão no aplicativo da Meta dela, **App settings > Basic**.
   - **Responder pelo WhatsApp** e **Mandar a minha resposta** (WhatsApp API): *Access Token* = a chave permanente, e *Business Account ID*. As duas saem de `/configurar-meta`.
   - **Os blocos do Telegram**: *Access Token* = a chave do bot do passo 3a.
5. Tocar em **Publish** (ou **Activate**).

As chaves vão direto da Meta ou do BotFather para o n8n. Se alguma aparecer no chat, acompanhe a pessoa para gerar outra: assim a que vale está somente com ela.

### 3e · A primeira conversa
1. Que ela escreva de outro celular para o número do negócio: «Oi, quanto custa…?». Em **modo «mirando»** não sai nada para o cliente: chegam a ela pelo Telegram a mensagem e o que o assistente teria respondido.
2. Que ela deslize esse aviso e escreva uma resposta: tem que chegar ao outro celular.
3. Se a mensagem não chegar ao n8n, rode `python whatsapp/revisar_conexion.py --abrir`: em uma janela à parte confere a conexão com a Meta e a completa. Veja também se o aplicativo está publicado (`/configurar-meta`, passo 4).

### 3f · Para responder sozinho
Depois de alguns dias lendo os avisos, quando ela disser que gosta das respostas: mude `modo` para `"solo"`, repita o passo 3c e cole `mi-ficha-para-pegar.txt` no bloco **A minha ficha** > salvar e **Publish**.

Quando ela responde a alguém pelo Telegram, o assistente deixa essa conversa com ela por algumas horas. Com «continue você» como resposta ao aviso, ele volta a atender.

O WhatsApp permite responder durante as 24 horas seguintes à última mensagem de cada cliente. Para escrever depois disso, a pessoa usa o próprio telefone: o aviso traz o link.

### 3g · Os clientes dela, na pasta dela
No n8n, **Data tables > Clientes do WhatsApp > ⋯ > Download CSV**, e depois `python whatsapp/traer_clientes.py <arquivo>`: soma cada pessoa em `clientes-privado/seguimiento.csv`, e na manhã seguinte `/manana` já diz para quem escrever.

### Para o Claude também pensar
Para as perguntas que a ficha responde mas que chegam com outras palavras. Em `mi-ficha.json`, `"usar_claude": true`; repita o passo 3c, importe o fluxo e coloque no bloco **Perguntar ao Claude** uma chave de API com teto de gasto (`apis/LEEME.md`). O que o Claude escreve é conferido antes de sair: se citar um número que não está na ficha, a mensagem chega à pessoa.

## Quando os preços mudarem
Primeiro a ficha do negócio, depois `mis-respuestas.md`, `para-el-agente-de-meta.md` e `mi-ficha.json` (os que ela usar), e colar o que corresponder. Diga quais respostas mudaram.

## Sempre
- O número se conecta pelos caminhos oficiais da Meta, os deste guia: assim fica sempre a salvo.
- Anote em `decisiones/registro.md`: «[data] · WhatsApp: [caminho] funcionando».
