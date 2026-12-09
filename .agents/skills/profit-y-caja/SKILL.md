---
name: profit-y-caja
description: Quanto dinheiro o dia, a semana ou o mês deixaram de verdade, entradas reais recebidas menos saídas reais pagas, por produto ou serviço e por canal, com o Caixa do negócio em dia. Use quando disserem «como estamos?», «quanto ganhamos este mês?», «o lucro de ontem», «atualize o Caixa», «este número não bate», «quanto me deixou cada serviço?», «quanto dinheiro tem?». Nunca estima; se faltar um dado, diz.
---

# Lucro e Caixa

**Lucro = o que entrou de verdade menos o que saiu de verdade.** Nunca por média, nunca com um câmbio fixo, nunca «mais ou menos». Se uma fonte não responder, o número sai com essa fonte marcada como pendente, não com um zero nem com um número inventado.

## Onde ficam os números

- **O Caixa:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` é `ingreso` (entrada) ou `egreso` (saída). Se você usar uma planilha do Google, mesma estrutura, e o assistente lê pelo conector.
- **As fontes:** a plataforma de pagamento (Mercado Pago, PagSeguro, Stripe, PayPal, a sua loja), o banco, o Pix, o dinheiro em espécie, o caixinha. O que a plataforma mostra como «líquido» (depois da taxa dela) é o que entrou. As devoluções se descontam no dia em que são feitas.
- **Saídas:** publicidade (o painel da plataforma de anúncios, dia a dia), insumos, fornecedores, taxas, fretes. Os **custos fixos do mês** (aluguel, salários, assinaturas) não se descontam do dia: vão para o resultado do mês.

## Antes de dar um número

1. **Que dia e que corte.** «Como estamos?» é hoje até agora; «o de ontem» é o dia fechado. Se não disserem, hoje.
2. **Nunca um número anterior.** Toda vez que perguntarem, olhe a fonte de novo. Nem o da conversa, nem o do Caixa.
3. **Se houver moeda estrangeira,** o câmbio real do dia da fonte que você sempre usa (a mesma, anotada na linha). Sem câmbio, o número sai na moeda original e isso se diz.

## P1 · O lucro do dia

```
💰 [dia] [data] · corte [hora]

Entradas recebidas: [valor] ([N] vendas · por canal: …)
Devoluções: −[valor]
Saídas do dia: −[valor] (publicidade [x] · insumos [y] · taxas [z])
LUCRO DO DIA: [valor] 🟢/🔴

Por produto ou serviço: [cada um com vendas, entradas, gasto direto e lucro, mesmo que dê 0]
Pendente: [fonte que não respondeu, se houver]
```

- **Todos os produtos ou serviços, mesmo os que estão em 0.** Um que falta é um erro de registro, não um zero.
- Se você vende em dois circuitos (Brasil e exterior, duas lojas, duas moedas), **cada um separado e nunca misturado**; o total embaixo, numa única moeda e com o câmbio dito.
- As vendas de um anúncio se atribuem pelo que diz a plataforma ou a loja (a origem do pedido), não pelo que «parece».

## P2 · Atualizar o Caixa

- Uma linha por movimento real. O assistente propõe a partir das fontes; você confirma e ele escreve. Nunca registra nada «no olho».
- Uma saída sem comprovante se registra mesmo assim, com `comprobante` = «sem nota», e vai para a lista do contador.
- Um dia fechado não se reescreve: se uma devolução ou uma saída chegar atrasada, **entra como linha com a data de hoje e a observação «é do dia [dia]»**. Assim o rastro fica.

## P3 · A semana e o mês

```
📊 [mês]
Entradas recebidas · Devoluções · Gastos diretos · LUCRO OPERACIONAL
Custos fixos do mês (por categoria) · RESULTADO DO MÊS
Por produto ou serviço: tabela
Por canal: tabela
O que mais deixou · O que menos deixou · O que mudou em relação ao mês passado
```

- Antes de fechar um mês: confira que estão todas as saídas (assinaturas, tarifas bancárias, impostos pagos, o DAS se você for MEI ou do Simples). A lista de assinaturas fica em `contexto/ficha-del-negocio.md` ou em `clientes-privado/suscripciones.md`.
- Se você colocou dinheiro do próprio bolso, vai à parte como «aporte», não como entrada.

## P4 · «Quanto dinheiro tem?» (formato fixo)

```
TOTAL: [soma de tudo]
Disponível (hoje): banco [x] · plataforma já liberado [y] · espécie [z]
A receber: plataforma a liberar [a] · clientes que devem [b] (de clientes-privado/cobros.csv)
A pagar esta semana: [c]
```

## P5 · Um número que não bate

1. De onde sai cada versão (que fonte, que hora de corte).
2. Olhe a fonte ao vivo de novo.
3. As causas de sempre: bruto contra líquido (a plataforma cobra a taxa dela), o dia da conta de anúncios contra o seu dia (fusos horários), uma venda contada duas vezes (a loja e a plataforma são o mesmo pagamento), uma devolução que já tinha sido descontada.
4. Responda em três linhas: o número, de onde sai e por que difere.

## P6 · Auditoria (uma vez por mês, 20 minutos)

Cada fonte contra o Caixa: plataforma, banco, espécie, painel de anúncios. Uma tabela fonte por fonte, diferença e causa. O que não tiver explicação se diz assim.

## Regras

- Lucro = entradas reais menos saídas reais. Nada estimado.
- Nunca contar o mesmo pagamento duas vezes (loja e plataforma).
- Circuitos e moedas separados; o total com o câmbio dito.
- Todos os produtos, mesmo os que estão em 0.
- Sem fonte, «sem dado», nunca zero.
- Esta Skill lê e atualiza o Caixa. Não mexe nas plataformas, não move dinheiro nem paga.
- Dados de clientes só em `clientes-privado/`. Os números do negócio não se mandam por Telegram nem por e-mail, a não ser que você peça.
