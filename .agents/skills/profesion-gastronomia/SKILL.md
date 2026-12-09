---
name: profesion-gastronomia
description: O dia a dia de um restaurante, café, padaria, bufê ou negócio de marmitas com o seu assistente; reservas e pedidos pelo WhatsApp, o cardápio e as descrições, custo das receitas e preço de venda, pedidos a fornecedores, cardápio da semana, orçamentos de eventos e bufê, avaliações, conteúdo com fotos do que sai da cozinha. O empezar liga quando a profissão é gastronomia.
---

# Gastronomia: as contas fecham quando o cardápio tem custo e o WhatsApp responde sozinho

Na gastronomia as margens são pequenas e as perguntas, muitas. O assistente calcula o custo das receitas, escreve o cardápio, responde reservas e pedidos, monta orçamentos de eventos e dá conteúdo a partir do que você já cozinha.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Tipo de negócio (salão, delivery, marmitas, encomendas de confeitaria, bufê) e horário da cozinha e do atendimento.
- O cardápio ou os produtos com preços, e os 5 pratos que mais vendem.
- Custos dos ingredientes principais (ou a última compra) para calcular o custo das receitas.
- Delivery: regiões, taxa, aplicativos que você usa (iFood ou outros), tempo de entrega.
- Reservas: como você recebe, quantas pessoas não aparecem, se pede sinal para grupos.
- Eventos ou encomendas: com quanta antecedência, o que inclui, sinal.

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Reservas e pedidos | `whatsapp/mis-respuestas.md`: horário, cardápio, delivery, reserva com confirmação |
| Custo de uma receita | Prompt 1: custo por porção, preço sugerido com a sua margem, que ingrediente pesa mais |
| O cardápio | Prompt 2: descrições curtas que dão fome, alergênicos, sem adjetivos vazios |
| Pedido a fornecedores | Da lista da semana a um pedido organizado por fornecedor |
| Cardápio da semana (marmitas) | Prompt 3: equilibrado, com custo, repetível |
| Orçamento de evento | `plantillas/presupuesto.md` + Prompt 4 |
| Avaliações | `plantillas/resenas.md`: todas respondidas em até 48 h, as ruins com calma |
| Conteúdo | Prompt 5: o que sai da cozinha, filmado com o celular |
| Sinais e pagamentos de eventos | `cobros.csv` |

## Prompts prontos

**1 · Custo da receita e preço de venda**
> Calcule o custo desta receita: [ingredientes com quantidades e o preço de compra de cada um, rende N porções]. Me dê: custo por porção, o custo dos ingredientes em % se eu vender a [preço atual], o preço sugerido para um custo de ingredientes de [30 %] e que ingrediente pesa mais no custo. Uma tabela simples. Se faltar um preço, deixe [entre colchetes].

**2 · Um cardápio que dá fome**
> Escreva a descrição do cardápio para [prato]: 2 linhas, o que leva e como é feito, sem adjetivos vazios («delicioso»), com o detalhe que faz a diferença. Marque os alergênicos e se é [vegetariano/sem glúten]. Uma versão curta para o aplicativo de delivery.

**3 · Cardápio da semana de marmitas**
> Monte o cardápio desta semana de marmitas: [N] opções por dia, [restrições: sem glúten, vegetariano], usando os pratos que eu já faço [lista] e 2 novos por semana. Para cada prato: custo aproximado por porção com os meus preços, preço de venda com a minha margem, e a lista de compras agrupada por fornecedor. Tem que dar para cozinhar em [horas] com [pessoas].

**4 · Orçamento de bufê ou evento**
> Monte o orçamento para [evento: tipo, número de pessoas, data, local, horário]: cardápio proposto por momento (recepção, prato principal, sobremesa, bebidas), o que inclui (louça, equipe, transporte, montagem) e o que não inclui, preço por pessoa e total com a minha margem, sinal e condições da ficha, o que acontece se mudar o número de convidados. Uma página, linguagem clara.

**5 · Conteúdo da cozinha**
> Com os pratos da semana [lista], me dê 4 publicações: o preparo de um (vídeo curto de 15 s, o que filmar), o prato pronto com a história de por que fazemos assim, uma pergunta para os clientes (qual preferem), e uma dica útil (como guardar, com o que combinar). De 3 a 5 linhas de texto cada, gancho primeiro, sem preço.

**6 · Responder uma avaliação ruim**
> Esta avaliação [cole, sem o nome]: escreva a resposta pública em 4 linhas: obrigado por nos contar, reconheça o ponto concreto sem desculpas, o que fizemos ou vamos fazer, um convite para continuar no privado. Com calma, sem discutir.

## Mensagens de sempre

- **Reserva:** «Oi! Sim, temos mesa na [dia] às [hora] para [N]. Reservo no nome de [nome]. Para grupos de mais de [N] pedimos um sinal de [valor]. Seguramos a mesa por [15 min] depois do horário.»
- **Pedido de delivery:** «Oi! Segue o cardápio: [link ou lista curta]. Entregamos em [regiões] com taxa de [valor], leva [tempo]. O que eu posso mandar para você?»
- **Confirmar pedido:** «Pronto: [pedido] por [total], pagamento por [forma]. Sai em [tempo] para [endereço].»
- **Encomenda:** «Sim, conseguimos fazer para [data]. [Produto] para [N] pessoas sai [preço]. Confirmamos com um sinal de [valor] até [data]. Quer que eu reserve?»
- **Fechado:** «Agora estamos fechados ([horário]). Deixe o seu pedido ou reserva que confirmamos assim que abrirmos.»

## O que nunca se faz

- **Alergênicos e ingredientes:** nunca afirme «não contém X» se não estiver conferido na receita real. Um erro aqui é um problema de saúde (e nos produtos embalados a informação de alergênicos é obrigatória no rótulo).
- Preços só do cardápio e da ficha; promoções com o custo à vista.
- Reservas: o bot recebe o pedido de reserva; a confirmação final é de uma pessoa se o salão estiver quase cheio.
- Avaliações: nunca discutir em público, nunca inventar avaliações, nunca oferecer dinheiro por uma.
- Alvarás, vigilância sanitária e nota fiscal são seus; o assistente lembra dos vencimentos se você carregar.
- Fotos de clientes no salão sem permissão: não.

## Esta semana

Calcule o custo dos seus 5 pratos mais vendidos com o Prompt 1. Quase sempre há um que não deixa margem.
