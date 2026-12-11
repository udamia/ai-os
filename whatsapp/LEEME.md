# Um WhatsApp que responde com os seus preços, o seu horário e o seu jeito de falar

Para fazer com o seu assistente ao lado, um passo de cada vez, escreva `/configurar-whatsapp`: traz o fluxo pronto para importar.

Três níveis. Comece pelo nível 1: leva meia hora e resolve 80 % das mensagens repetidas. Os níveis 2 e 3 são para quando o volume pedir.

| Nível | O que faz | O que precisa | Quanto leva |
|---|---|---|---|
| **1 · Respostas prontas** | O WhatsApp Business cumprimenta sozinho, avisa quando você não está, e você responde com atalhos (`/precios`, `/turno`) que o seu assistente escreveu a partir da sua ficha do negócio | O aplicativo **WhatsApp Business** (grátis) e a sua ficha do negócio completa | 30 minutos |
| **2 · Automação de verdade** | Um fluxo que recebe cada mensagem e responde sozinho só as perguntas frequentes, passa o resto para você e registra o cliente na sua planilha | A **API oficial do WhatsApp** (Meta) e uma ferramenta sem código (Make, Zapier ou n8n) | Uma tarde, mais a aprovação da Meta |
| **3 · O que pensa** | O fluxo do nível 2, mas quem escreve as respostas é o Claude, usando a sua ficha, dentro dos limites que você definir | Tudo do nível 2 mais uma chave de API do Claude (`apis/`) | Mais uma tarde |

**A sua regra fixa, nos três níveis:** o bot só responde o que está em `contexto/ficha-del-negocio.md`. Preços, reclamações, urgências e tudo o que não estiver lá vão para uma pessoa. Nunca inventa, nunca promete, nunca pede dados de cartão.

---

## Nível 1 · Respostas prontas (hoje)

### O que o assistente prepara para você

Peça: **«Prepare as minhas respostas do WhatsApp»** (Skill `whatsapp`). Ele deixa `whatsapp/mis-respuestas.md` com, no seu tom e com os seus dados:

- a **mensagem de saudação** (é enviada só na primeira vez que alguém escreve),
- a **mensagem de ausência** (fora do seu horário),
- entre **10 e 20 respostas rápidas** com o seu atalho: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento`, e as das suas perguntas frequentes,
- a **resposta para o que ele não sabe** («Já confirmo isso para você»), e
- o **texto do perfil** (descrição, horário, endereço, site).

Você pode trocar os atalhos por palavras em português (`/precos`, `/horario`, `/agendar`…): eles só servem para você digitar no chat.

### Como colar no WhatsApp Business

Os menus mudam um pouco entre Android e iPhone; se um nome não bater, procure o mais parecido.

1. **Instale o WhatsApp Business** (é um aplicativo separado; dá para usar com o seu número atual ou com um novo). Ao abrir, preencha o perfil com o texto de `mis-respuestas.md`.
2. Toque nos **três pontinhos** (Android) ou em **Configurações** (iPhone) > **Ferramentas comerciais**.
3. **Mensagem de saudação:** ligue «Enviar mensagem de saudação», cole o texto, escolha «Todos» ou «Contatos novos».
4. **Mensagem de ausência:** ligue «Enviar mensagem de ausência», cole o texto e escolha **Horário personalizado** com o horário da sua ficha.
5. **Respostas rápidas:** toque em **+**, cole o texto, defina o atalho (sem a barra: `precios`) e salve. Repita para cada uma. No chat, você digita `/` e elas aparecem.
6. **Etiquetas** (opcional, muito útil): crie «Novo», «Orçamento enviado», «A receber», «Cliente». Elas espelham `clientes-privado/seguimiento.csv`.
7. **Catálogo** (se você vende produtos ou serviços com preço fixo): **Ferramentas comerciais > Catálogo**. Coloque só o que a ficha diz que é «fixo».

📹 **Vídeo 1 · «As suas respostas do WhatsApp em 10 minutos»** (60 s): gravação da tela do celular colando a saudação, a ausência e três respostas rápidas. *[espaço reservado]*

### O que você faz com o que chega

Toda manhã (Skill `manana`) você confere o WhatsApp: o que você respondeu com um atalho está resolvido; o que pede orçamento vai para `seguimiento.csv` («coloque [nome], pediu orçamento de X»); uma reclamação se responde à mão, com calma, no mesmo dia (`plantillas/resenas.md` tem o tom).

---

## Nível 2 · Automação de verdade, sem programar

### Antes de começar: o que é a API oficial e quanto custa

- O aplicativo WhatsApp Business **não se conecta a nada de fora.** Para um fluxo ler e responder mensagens você precisa da **WhatsApp Business Platform** (a API da Meta, também chamada de Cloud API). Ela é ativada de graça em **developers.facebook.com** com a sua conta da Meta e um número de telefone que **não** esteja em uso no WhatsApp (ou você migra o seu atual, e perde o aplicativo do celular para esse número).
- **Custos (conferidos na página oficial de preços da Meta em 30/11/2026):** as mensagens que o cliente manda são grátis. Dentro das 24 horas depois da última mensagem dele, as suas respostas são mensagens de «serviço»: cada número tem **1.000 mensagens de serviço grátis por mês**; a partir de **1º de outubro de 2026**, as que passarem desse limite são cobradas. As mensagens que você inicia (lembretes, promoções) são sempre cobradas, por mensagem, dependendo do país; elas precisam de um **modelo aprovado** pela Meta e de um cartão cadastrado. Para um pequeno negócio que só responde, quase sempre fica dentro da faixa grátis. Confira o valor para o Brasil na seção «Rate cards» dessa página antes de decidir.
- **Não use** conexões «não oficiais» por QR code que prometem evitar a API: a Meta bloqueia números por isso.

### As três ferramentas sem código

| Ferramenta | A favor | Contra | Para quem |
|---|---|---|---|
| **Make** | Tem o módulo WhatsApp Business Cloud pronto; visual; plano grátis para testar | Você paga por operação conforme cresce | A maioria: comece por aqui |
| **Zapier** | A mais rápida de configurar; milhares de aplicativos | A mais cara conforme cresce; o WhatsApp entra por «Webhooks» nos planos pagos | Se você já usa |
| **n8n** | A mais barata com volume; pode ficar no seu próprio servidor | Pede um pouco mais de jeito; o nó do WhatsApp é oficial | Se você tem alguém para instalar ou já paga o n8n na nuvem |

Outra opção, ainda mais simples: uma **plataforma de atendimento compartilhado** (existem várias no Brasil; procure «plataforma de atendimento WhatsApp para pequenas empresas»). Elas dão o número conectado, respostas automáticas e etiquetas por uma mensalidade, sem mexer no Make. Você perde flexibilidade e paga todo mês, mas não monta nada.

### O fluxo que você monta (o mesmo nas três)

Está passo a passo em `flujos/flujo-faq.md`. Resumido:

1. **Gatilho:** chega uma mensagem no número (webhook da WhatsApp Cloud API).
2. **Filtro:** se for um cliente conhecido com conversa aberta, segue; se escreve pela primeira vez, envia a saudação.
3. **Classificar:** a pergunta bate com alguma das frequentes? (por palavras-chave: «preço», «horário», «onde», «agendar», «pagamento»). Se bater, responde com o texto de `mis-respuestas.md`.
4. **Se não bater:** responde «Já confirmo isso para você» e **avisa você** (Telegram, e-mail ou uma linha na sua planilha) com a mensagem do cliente.
5. **Registrar:** cada conversa nova acrescenta uma linha na sua planilha de acompanhamento (Planilhas Google ou o CSV).
6. **Nunca:** cobrar, prometer prazos, dar preços que não estão na ficha, responder reclamações.

📹 **Vídeo 2 · «O fluxo no Make, de ponta a ponta»** (60 s, acelerado): criar o cenário, o webhook do WhatsApp, o filtro por palavras, a resposta e o aviso. *[espaço reservado]*

### O que você pede ao assistente

- «Prepare a ficha do fluxo do WhatsApp» → `flujos/ficha-del-flujo.md` com as palavras-chave de cada pergunta frequente, o texto de cada resposta e a regra de passar para uma pessoa, tirados da sua ficha do negócio.
- «Me guie para ativar a API do WhatsApp» → ele leva você passo a passo pelo developers.facebook.com **sem você colar nenhum token no chat**: os tokens vão no Make/n8n, nunca nesta pasta.

---

## Nível 3 · O que pensa (respostas escritas pelo Claude)

Igual ao nível 2, mas no passo 3, em vez de palavras-chave, a mensagem do cliente vai para o Claude pela API com o **prompt do bot** (`flujos/prompt-del-bot.md`), que tem a sua ficha dentro e as regras duras. O Claude devolve a resposta ou a palavra `DERIVAR` (passar para uma pessoa), e o fluxo age conforme.

- Chave de API: crie com limite de gasto e guarde **no Make/n8n**, não nesta pasta (`apis/LEEME.md` explica como criar e colocar limite).
- Custo: uma resposta curta custa uma fração de centavo. Com 300 mensagens por mês, pouco mais que um cafezinho.
- **Primeiro no modo sombra:** uma semana em que o Claude escreve a resposta mas o fluxo **manda para você** em vez de para o cliente. Você lê 20 ou 30, ajusta o prompt, e só então deixa ele responder.
- O que o bot nunca faz, mesmo que o cliente insista: dar preços fora da ficha, confirmar horários (quem confirma é você ou a sua agenda), falar de saúde, dinheiro ou temas jurídicos além de «isso a gente vê no atendimento».

📹 **Vídeo 3 · «Uma semana no modo sombra e depois sozinho»** (45 s): como ler o que o bot teria respondido e como ajustar o prompt. *[espaço reservado]*

---

## Perguntas que sempre aparecem

- **Eu perco o meu WhatsApp pessoal?** Não. O WhatsApp Business pode ficar no mesmo celular com outro número, ou com o seu número atual (e o pessoal passa para outro). Para a API (nível 2) é melhor ter um número só para o negócio.
- **E se o cliente escrever algo estranho?** O bot diz «Já confirmo isso para você» e avisa você. Melhor uma resposta curta e verdadeira do que uma inventada.
- **Posso mandar promoções?** Sim, com modelos aprovados pela Meta e pagando por mensagem, só para quem aceitou receber. Faça com cuidado: os bloqueios baixam a nota de qualidade do número.
- **E os dados dos clientes?** Ficam no WhatsApp e na sua planilha. Não copie para esta pasta fora de `clientes-privado/`. Pela LGPD, use esses dados só para atender a pessoa e apague quando não precisar mais.
