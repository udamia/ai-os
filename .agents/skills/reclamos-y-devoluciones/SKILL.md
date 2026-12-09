---
name: reclamos-y-devoluciones
description: Lista tudo o que pode terminar em dinheiro devolvido (reclamações na plataforma de pagamento, e-mails ou mensagens pedindo reembolso, clientes que esperavam outra coisa), propõe o que fazer com cada um com o seu código e só age com uma ordem explícita, uma de cada vez, pelo canal certo. Use quando disserem «tem reclamações?», «R3 devolve», «querem o dinheiro de volta», «esperava outra coisa», «quantas devoluções teve este mês?», e quando a caixa de atendimento ou uma DM passar uma reclamação.
---

# Reclamações e devoluções

**Nenhuma reclamação fica aberta sem ser vista, cada devolução se faz uma vez só, pelo canal certo, sem tirar do cliente o que ele já tem, e a mensagem que ele recebe deixa a pessoa tranquila.** A reclamação é o que custa: dinheiro, tempo e reputação.

## Não se negocia

- **Uma devolução precisa de uma ordem explícita do dono, caso a caso, nunca em bloco nem por dedução.** «Devolve as três» não vale: cada uma se confirma com o seu código.
- **O pedido nunca se cancela** se isso tirar o acesso ao produto ou serviço: o dinheiro é devolvido e o cliente fica com o que tinha. (Em quase todas as plataformas e lojas, «cancelar» e «reembolsar» são botões diferentes.)
- **Uma reclamação aberta na plataforma se resolve na plataforma** (Mercado Pago, PagSeguro, Stripe, PayPal, a sua loja): se houver uma mediação ou disputa aberta, uma devolução feita por outro lugar é rejeitada pela plataforma ou conta duas vezes.
- **Uma contestação no cartão (chargeback) não se briga nem se devolve de novo:** já é dinheiro devolvido. Anota-se e segue-se em frente.
- O assistente lê as plataformas; **quem aperta o botão de devolver é o dono**, a não ser que exista um script próprio testado e o dono dê a ordem com o código.
- **No Brasil, compras feitas pela internet têm 7 dias de direito de arrependimento** pelo Código de Defesa do Consumidor: dentro desse prazo, a devolução pedida se faz sem discutir o motivo.

## Passo 1 · Listar

1. Fontes: a caixa de reclamações ou disputas de cada plataforma e loja que você usa (confira no painel delas ou com um conector só de leitura), mais o que entra por e-mail (`casilla-de-soporte`), DM ou comentário (`comentarios-y-dms`) pedindo o dinheiro ou esperando outra coisa. Uma reclamação no Procon ou no consumidor.gov.br também entra aqui, com prioridade.
2. Cada caso com o seu **R#** (numerado em ordem dentro do mês), pedido ou pagamento, valor e moeda, produto, o que o cliente pede e **há quanto tempo está esperando**. O registro fica em `clientes-privado/reclamos.csv` (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Para olhar um: a sua linha, sem dados de cartão.

## Passo 2 · O que se propõe em cada caso

| Caso | O que se propõe | Por onde |
|---|---|---|
| **Reclamação ou mediação aberta na plataforma** | «R1: vou devolver, OK?», como o que vai ser feito, não como pergunta aberta. Brigar numa mediação por um valor pequeno quase sempre sai mais caro | Pela plataforma |
| **Contestação no cartão (chargeback)** | Uma linha, ⏸️. Sem devolução, sem briga, sem mensagem para a pessoa | Nada |
| **Esperava outra coisa** (um objeto físico, outro serviço) | Devolução + mensagem curta de desculpas, **duplo OK:** um antes de devolver, outro antes de enviar a mensagem | Por onde você cobrou |
| **Pede o dinheiro sem reclamação aberta** («me arrependi», «não me serve») | Dentro dos 7 dias de arrependimento ou do prazo da sua garantia: devolução a pedido, com o seu R#. Fora do prazo: o dono decide caso a caso; o assistente traz os dados (quando comprou, se usou o produto) | Por onde você cobrou |
| **Queixa sem pedir o dinheiro** | Uma resposta humana, no mesmo dia, com uma solução concreta (`casilla-de-soporte`, estrutura do rascunho). Se não se resolver em 2 mensagens, ofereça a devolução | E-mail ou WhatsApp |
| **Disputa de cartão no Stripe ou parecido** | Entra na lista. Se houver evidência clara (entrega confirmada, uso), apresenta-se; se não, aceita-se. O dono decide | Pela plataforma |

- **Não pergunte de novo** o que a pessoa esperava receber. Se está claro, resolve-se; se não, o dono olha.
- Se claramente esperava outra coisa, a devolução sai sem fazer a pessoa esperar.

## Passo 3 · Antes de agir

1. **Já foi devolvido?** Confira na plataforma ao vivo e em `reclamos.csv`. Uma devolução feita duas vezes é dinheiro dado de presente.
2. **O rastro:** mostre ao dono o pedido, o valor, a moeda, a data, o produto e se há reclamação aberta ou «SEM RECLAMAÇÃO». E a pergunta: «R3: devolvo o total de [valor], OK?».
3. Com «R3 devolve», faz-se essa e só essa, pelo valor total (uma devolução parcial se pede à parte, com o valor explícito) e na moeda em que a pessoa pagou.

## Passo 4 · Depois de devolver

- Confira ao vivo que aparece como devolvido e responda com o resultado.
- **A mensagem para o cliente, com a sua própria ordem** (o segundo do duplo OK): desculpas primeiro, confirmação da devolução com o prazo em que aparece no cartão ou na conta (a plataforma informa: de 5 a 10 dias úteis no cartão é comum; Pix costuma ser na hora), e uma porta aberta. Se o cliente fica com o produto, diga como algo normal («o guia continua sendo seu para usar»). Registro da ficha, assinatura do negócio. Sempre rascunho.
- Se a sua emissão de notas exigir, o cancelamento ou a nota de devolução: uma linha em `clientes-privado/pendientes.md` para o contador.
- Atualize `reclamos.csv` e, se existir, a linha do cliente em `seguimiento.csv`.

## Passo 5 · A taxa do mês

«Quantas devoluções teve este mês?» → devoluções do mês sobre vendas do mês, por plataforma, com os motivos agrupados. É o número que diz se há um problema de expectativa (o que a página ou o anúncio promete não é o que chega) ou de produto. Mais de 3 a 5 % em produtos digitais pede olhar primeiro a página de vendas.

## Regras

- [ ] Reclamações primeiro, em cada passada e no aviso da manhã.
- [ ] Reclamação aberta na plataforma: devolução proposta como fato, não apresentada como pergunta.
- [ ] Chargeback: ⏸️, nada mais.
- [ ] Ordem explícita para cada devolução, uma de cada vez, com o seu R#. Nunca em bloco.
- [ ] Nunca cancelar um pedido de um jeito que tire o acesso. Nunca uma devolução parcial sem valor explícito.
- [ ] Antes de agir, conferir se já foi devolvido.
- [ ] Esperava outra coisa: duplo OK; mensagem de desculpas sem a frase «não fazemos…».
- [ ] Nunca dados de cartão no chat, no relatório ou num arquivo.
- [ ] Vocabulário tranquilo: os dados como são, o tom sem drama.
