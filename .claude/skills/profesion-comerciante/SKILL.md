---
name: profesion-comerciante
description: O dia a dia de um comerciante, loja ou distribuidor com o seu assistente; responder preço e estoque pelo WhatsApp, descrições de produtos, promoções que não dão a margem de presente, pedidos a fornecedores, controle de estoque e margem numa planilha, avaliações, conteúdo de produto, cobranças e envios. O empezar liga quando a profissão é comerciante ou loja.
---

# Comércio: cada pergunta respondida e cada venda com margem

Numa loja o assistente vale por três coisas: responder rápido as perguntas repetidas (preço, estoque, frete), escrever o que vende (descrições, promoções, publicações) e ter os números à mão (margem, estoque, o que devem os clientes que compram fiado).

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- O que você vende, quantos produtos e se tem catálogo (planilha, loja virtual, lista de preços impressa).
- Canais: loja física, WhatsApp, loja virtual, redes, marketplaces (Mercado Livre, Shopee…).
- Envios: regiões, custos, prazos, retirada na loja.
- Formas de pagamento, parcelamento, descontos à vista ou por quantidade, política de trocas.
- Fornecedores principais e a cada quanto tempo você repõe.
- A margem aproximada por família de produtos (para as promoções não darem dinheiro de presente).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| «Quanto custa? Tem?» | `whatsapp/mis-respuestas.md` com os preços fixos da ficha e do catálogo; o estoque você confirma, ou o fluxo lê a sua planilha |
| Descrições de produtos | Prompt 1: benefícios, medidas, para quem é, no seu tom |
| Promoções | Prompt 2: com a margem à vista, nunca abaixo do custo |
| Pedidos a fornecedores | Prompt 3: da sua planilha de estoque a um pedido organizado |
| Reposição | Um alerta no aviso da manhã quando um produto fica abaixo do mínimo (se você controla o estoque numa planilha) |
| Avaliações e publicações | `plantillas/resenas.md`, `contenido-organico` (uma peça por produto, com uso real) |
| Contas de clientes | `cobros.csv` por cliente; um lembrete simpático |
| Trocas e reclamações | A política da ficha, aplicada igual para todos; o que for fora do comum, para você (`reclamos-y-devoluciones`) |

## Prompts prontos

**1 · Uma descrição que vende**
> Escreva a descrição de [produto] para [loja virtual / catálogo do WhatsApp / publicação]: para quem é, que problema resolve ou que momento acompanha, 3 características transformadas em benefícios, medidas ou dados técnicos, como cuidar, o que inclui. Tom da minha ficha. Duas versões: uma de 4 linhas e uma de 10. Sem exagerar e sem características inventadas.

**2 · Uma promoção que não dá a margem de presente**
> Quero fazer uma promoção de [produto ou família] por [motivo: uma data, estoque parado, um lançamento]. O meu custo é [x], o meu preço [y]. Proponha 3 mecânicas (por exemplo: leve 2 pague 1 no que está sobrando, um kit com um produto de margem alta, desconto por quantidade), com a margem que cada uma deixa e quantas unidades eu preciso vender para valer a pena. Texto para o WhatsApp e para uma publicação. Nada de «últimas unidades» se não for verdade.

**3 · Pedido a um fornecedor**
> Com esta planilha de estoque [cole: produto, estoque atual, mínimo, vendas do mês] monte o pedido para [fornecedor]: o que pedir, quanto (para cobrir [N] semanas conforme as vendas), e o e-mail ou a mensagem para o fornecedor com o pedido ordenado por código. Aponte o que está abaixo do mínimo.

**4 · Planilha de margem e estoque**
> Me dê uma planilha simples para controlar estoque e margem na minha loja: colunas exatas, fórmulas prontas para colar no Excel ou no Planilhas Google (margem por produto, giro, alerta de mínimo), como atualizar em 10 minutos por semana, e os 3 alertas que eu deveria olhar todo mês.

**5 · Responder uma reclamação sobre um produto**
> Um cliente escreve: «[cole, sem o nome]». A minha política de trocas é [da ficha]. Escreva a resposta: reconheça, aplique a política com clareza, ofereça a solução concreta (troca, devolução, conserto) e o próximo passo. Tom tranquilo, 5 linhas, para o WhatsApp.

**6 · Conteúdo de produto**
> Para [produto], me dê 4 ideias de publicação com uso real: como se usa, para quem é, um erro comum na hora de escolher, antes e depois ou uma comparação honesta. Cada uma com um gancho, de 4 a 6 linhas de texto e que foto ou vídeo tirar com o celular. Sem preço (vai por mensagem privada).

## Mensagens de sempre

- **Preço e estoque:** «Oi! O [produto] está [preço]. Temos [cores/tamanhos/variantes]. Entregamos em [região] [custo e prazo] ou você retira em [endereço]. Quer que eu separe um para você?»
- **Sem estoque:** «Acabou de esgotar. Chega mais por volta de [data aproximada]; se quiser, eu aviso assim que chegar. Enquanto isso, tenho [alternativa].»
- **Confirmar pedido:** «Pronto: [produto × quantidade] por [total]. Pagamento por [forma]. Despachamos na [dia] pelos [Correios ou transportadora] e mandamos o código de rastreio.»
- **Conta de cliente:** «Oi, [nome], passando para lembrar do saldo de [valor] do dia [data]. Você pode pagar por [formas]. Obrigado!»
- **Troca:** «Sim, você tem [prazo] para trocar com a nota fiscal e sem uso. Traga quando quiser ou combinamos uma retirada.»

## O que nunca se faz

- **Preços só da ficha ou do catálogo.** O assistente nunca «calcula de cabeça» um preço nem promete um desconto que você não deu.
- **Estoque:** o bot não confirma estoque a não ser que leia a sua planilha em tempo real; diz «já confirmo para você».
- Promoções de «últimas unidades» ou «só hoje», só se forem verdade: o Código de Defesa do Consumidor proíbe a publicidade enganosa, e os clientes percebem.
- A política de trocas vale igual para todos; as exceções quem decide é você. Nas vendas pela internet, lembre dos 7 dias de direito de arrependimento.
- Dados de cartão nunca se pedem nem se guardam no WhatsApp.
- A emissão de nota fiscal e a cobrança é você ou o seu sistema que fazem; o assistente prepara, não cobra.

## Esta semana

Monte as respostas rápidas do WhatsApp para os seus 10 produtos mais perguntados. Conte quantas perguntas você respondeu com um atalho.
