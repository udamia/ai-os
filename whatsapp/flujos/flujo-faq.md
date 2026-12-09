# O fluxo de WhatsApp que responde perguntas frequentes

Serve para Make, Zapier ou n8n: mudam os nomes dos blocos, a lógica é a mesma. Antes de montar, peça ao assistente «prepare a ficha do fluxo» para ter `ficha-del-flujo.md` com os seus textos e palavras-chave.

## O que você precisa ter antes

1. **Uma conta na Meta for Developers** (developers.facebook.com) com a sua conta do Facebook ou do Meta Business.
2. **Um app** do tipo «Business» com o produto **WhatsApp** acrescentado. Ali você vai ver: o **número de teste** (permite montar tudo de graça), o seu **ID do número de telefone**, o **token** (primeiro um temporário; depois um permanente, de um «usuário do sistema» no Meta Business Suite) e a tela de **Webhooks**.
3. **O seu número real** verificado nesse app (quando o fluxo já funcionar com o número de teste).
4. Uma conta no **Make** (ou no Zapier ou no n8n).
5. Uma **planilha** de acompanhamento (Planilhas Google) ou o CSV de `clientes-privado/`.

**Regra:** o token e o ID do telefone são colados **dentro do Make/n8n**, na conexão. Nunca num chat com o seu assistente nem nesta pasta.

## Os blocos, em ordem

### 1 · Gatilho: «chegou uma mensagem»

- **Make:** módulo *WhatsApp Business Cloud > Watch Events* (ele cria o webhook). Copie a URL que ele der e cole em Meta > WhatsApp > Configuração > Webhooks, com o «verify token» que o Make mostrar. Marque o campo `messages`.
- **n8n:** nó *WhatsApp Trigger* (mesmo procedimento).
- **Zapier:** *Webhooks by Zapier > Catch Hook* e você cola a URL na Meta.

Teste mandando uma mensagem do seu celular para o número de teste: ela tem que aparecer no fluxo com o texto e o número de quem mandou.

### 2 · Filtro: é uma mensagem de texto de uma pessoa?

Deixe passar só `type = text`. As confirmações de entrega e os status também chegam pelo webhook e não precisam de resposta. Se for áudio ou imagem: responda com `/nose` («Já leio isto») e avise você.

### 3 · É a primeira vez que a pessoa escreve?

Procure o número na sua planilha (*Google Sheets > Search rows*). Se não estiver:
- envie a **mensagem de saudação** de `mis-respuestas.md`,
- acrescente a linha na planilha (`cliente` = o nome do perfil, `ultimo_contacto` = hoje, `estado` = abierto, `notas` = primeira mensagem).

### 4 · Classificar por palavras-chave (um «Router» no Make, um «Switch» no n8n, «Paths» no Zapier)

Um ramo por pergunta frequente. Cada ramo tem a sua lista de palavras (em minúsculas e sem acentos, que é como o fluxo compara):

| Ramo | Se o texto tiver… | Responde com |
|---|---|---|
| preços | preco, quanto, custa, valor, tabela | `/precios` |
| horário | horario, hora, abre, fecha, quando, funciona | `/horarios` |
| endereço | onde, endereco, localizacao, como chego | `/ubicacion` |
| agendar | agendar, marcar, agenda, consulta, visita | `/turno` |
| pagamento | pagamento, pagar, pix, transferencia, cartao, parcelado, boleto, dinheiro | `/pago` |
| faq1… | [palavras da sua ficha] | `/faq1`… |
| obrigado | obrigado, obrigada, valeu, otimo, perfeito, beleza | `/gracias` curto |
| **resto** | nenhuma das anteriores | `/nose` + **avisar você** (bloco 6) |

Se o texto tiver **«reclamacao», «devolucao», «reembolso», «golpe», «ruim», «urgente», «procon»**: não envia nada automático além de `/reclamo`, e avisa você marcado como urgente.

### 5 · Responder

Módulo *WhatsApp Business Cloud > Send a Message*, do tipo texto, para o número de quem escreveu. Dentro das 24 horas depois da última mensagem dele você não precisa de modelo aprovado.

### 6 · Avisar você do que ele não soube responder

Uma destas, a que você já usar:
- **Telegram:** módulo *Telegram Bot > Send a Message* para o seu chat (crie o bot com o @BotFather e guarde o token no Make, não aqui).
- **E-mail:** *Gmail > Send an Email* para você mesmo, assunto «WhatsApp sem resposta: [nome]».
- **Planilha:** uma linha nova numa aba chamada «Para responder».

O aviso leva: nome, número, hora e a mensagem exata. É para você: não vai para mais ninguém.

### 7 · Registrar

A cada mensagem, atualize `ultimo_contacto` = hoje na planilha. Se o ramo foi «agendar» ou «orçamento», coloque `proximo_paso` = «confirmar horário» / «mandar orçamento» e `fecha_proximo` = hoje. Assim o aviso da manhã (Skill `manana`) traz isso para você sem você fazer nada.

## Teste antes de ligar

1. Com o **número de teste**, mande 10 mensagens diferentes: uma por ramo e três que não se encaixam. Cada uma tem que receber a resposta esperada, e as três «estranhas» têm que avisar você.
2. Mande «quero meu dinheiro de volta», «isso é golpe»: não envia nada automático além de `/reclamo` e avisa você como urgente.
3. Mande um áudio: responde `/nose` e avisa você.
4. Troque para o número real. Deixe uma semana com uma pessoa olhando cada aviso.

## Quando você quiser que ele pense (nível 3)

No ramo **resto**, antes do `/nose`, acrescente um módulo HTTP para a API do Claude (`apis/LEEME.md` para criar a chave com limite; ela fica guardada no Make) com o prompt de `prompt-del-bot.md`. Se a resposta for `DERIVAR`, siga com `/nose` e o aviso; se não, envie o texto. Primeiro uma semana no modo sombra: a resposta do Claude chega para você, não para o cliente.
