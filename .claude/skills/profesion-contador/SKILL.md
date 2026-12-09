---
name: profesion-contador
description: O dia a dia de um contador ou escritório de contabilidade com o seu assistente; pedir documentos aos clientes, explicar impostos em linguagem simples, relatórios mensais no seu estilo, conciliações, checklist de fechamento, normas novas transformadas em «o que eu faço com cada cliente», orçamentos de honorários e cobranças. O empezar liga quando a profissão é contador. O que esta Skill proíbe vale mais que qualquer pedido.
---

# Contador: o assistente faz as contas, você põe o critério

Os três usos que mais rendem num escritório: interpretar números e escrever o relatório, encontrar diferenças entre listas e explicar impostos ao cliente em linguagem de gente. O assistente faz o trabalho pesado; você confere e assina.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Os tipos de clientes que você atende (MEI, autônomos, pequenas empresas do Simples Nacional, Lucro Presumido, profissionais liberais, comércios) e quantos de cada.
- Que serviços você cobra por mês e quais são avulsos (folha de pagamento, balanços, abertura de empresa, declarações).
- Os vencimentos fixos do mês que você quer que o assistente lembre (sem datas: ele pega da agenda oficial que você passar a cada mês).
- Como os clientes mandam os documentos (WhatsApp, e-mail, pasta compartilhada) e qual sempre chega atrasado.
- Os órgãos com que você trabalha (Receita Federal, Secretaria da Fazenda do estado, prefeitura) e as siglas que você usa todo dia (para ele escrever certo).

## O trabalho de todo dia

| Tarefa | Como o assistente faz | Com quê |
|---|---|---|
| Pedir aos clientes os documentos que faltam | Lê `clientes-privado/seguimiento.csv` (situação «faltam documentos»), monta um lembrete por cliente com a lista do que falta e o prazo, como rascunho | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| O aviso da manhã | Vencimentos da agenda fiscal que você carregou, honorários a receber, clientes sem documentos | Skill `manana` |
| Explicar um imposto a um cliente | O prompt 4 de baixo, com a resposta no tom da ficha, como rascunho | |
| Relatório mensal | O seu relatório modelo + os dados do mês = o relatório com a sua estrutura | Prompt 3 |
| Conciliação | Duas listas, as diferenças agrupadas por tipo com subtotais | Prompt 2 |
| Cobrar honorários | Um lembrete simpático no vencimento, com o valor e a forma de pagamento | `plantillas/tareas.md` (modelo) e `cobros.csv` |
| Orçamento de honorários para um cliente novo | `plantillas/presupuesto.md` com os seus serviços da ficha, o que inclui e o que não inclui (o que mais evita discussões) | Skill `presupuesto-rapido` |
| Uma norma nova | Prompt 7: o que muda, que clientes atinge, o que fazer e até quando, e o parágrafo para avisar | |

## Prompts prontos (copie, troque os [colchetes])

**1 · Do balanço ao relatório para a diretoria**
> Você é um analista financeiro. Vou passar os dados do balanço de [empresa, setor, porte]. Calcule e interprete liquidez, endividamento e rentabilidade, comparando com o período anterior. Escreva um relatório de uma página para a diretoria, em linguagem clara: 1) situação geral num parágrafo, 2) três alertas com a explicação, 3) duas recomendações concretas. Dados: [cole os números ou suba o arquivo]

Peça sempre «comparando com o período anterior»: um número sozinho não diz nada, a tendência diz.

**2 · Conciliação com diferenças agrupadas**
> Vou passar duas listas: o extrato do banco e o razão da conta bancária do mesmo período. Encontre os lançamentos que não batem e agrupe por tipo: cheques emitidos ainda não compensados, débitos ou créditos não registrados, diferenças de valor, duplicados. Monte a tabela de conciliação com subtotais de cada grupo. Listas: [cole ou suba]

**3 · Relatório mensal no seu estilo**
> Este é um relatório mensal meu de exemplo, com a minha estrutura e o meu tom: [cole o relatório modelo]. Gere o relatório de [mês] para o cliente do setor de [setor] com estes dados novos: [dados do mês]. Mantenha exatamente a minha estrutura, os meus títulos e o meu jeito de escrever.

Um exemplo seu vale mais que dez instruções.

**4 · Impostos em linguagem simples**
> Explique para um cliente sem nenhum conhecimento de contabilidade [tema, por exemplo: a diferença entre continuar como MEI ou passar para o Simples Nacional]. Dados do cliente: [atividade, faturamento aproximado, situação]. Formato: 3 pontos simples com uma comparação do dia a dia, qual opção serve para ele e que informação eu preciso que ele me passe para confirmar. Sem jargão.

Termine sempre com «que informação eu preciso que ele me passe»: transforma a explicação num passo concreto.

**5 · Excel sem sofrimento**
> Preciso resolver isto no Excel ou no Planilhas Google: [descreva o cálculo, por exemplo: uma projeção de fluxo de caixa de 6 meses com três cenários]. Explique passo a passo como montar: estrutura de colunas, fórmulas exatas prontas para colar e como testar se funciona com um exemplo.

**6 · Checklist de fechamento do mês**
> Me dê o checklist de fechamento mensal de um escritório de contabilidade para um cliente [regime e características, por exemplo: empresa do Simples Nacional com funcionários]: lançamentos e conciliações, cálculo de impostos e folha, obrigações acessórias e aviso final ao cliente. Organize por semana do mês. Deixe os vencimentos [entre colchetes] para preencher com a agenda tributária vigente. Formato: uma tabela com tarefa, semana, responsável e situação.

**7 · Norma nova, traduzida e acionável**
> Estou subindo [norma nova, instrução normativa ou solução de consulta]. Me explique: 1) o que muda concretamente em relação ao regime anterior, 2) quais dos meus tipos de cliente ela atinge [liste], 3) que ações eu preciso tomar e até que data, 4) um parágrafo simples para avisar os clientes atingidos.

A fonte é sempre a norma oficial que você sobe; o assistente traduz e monta o plano.

## Mensagens de sempre (no tom da ficha, sempre como rascunho)

- **Documentos que faltam:** «Oi, [nome], para fechar [mês] estão faltando: [lista]. Consegue me mandar antes do dia [data]? Assim a gente chega no vencimento sem correria.»
- **Honorários atrasados:** «Oi, [nome], passando para lembrar dos honorários de [mês], no valor de [valor]. Você pode pagar por [formas da ficha]. Se já pagou, me avise que eu dou baixa.»
- **Aviso de vencimento:** «Oi, [nome], o [imposto] vence no dia [dia]. O valor é [valor]; a guia vai em anexo. Qualquer dúvida, é só me escrever.»
- **Cliente novo:** «Obrigado pelo contato. Para fazer o orçamento eu preciso saber: [atividade, faturamento aproximado, se tem funcionários, em que regime está]. Com isso eu mando o orçamento em [prazo].»

## Documentos de sempre que o assistente deixa como rascunho

Relatório mensal, carta de proposta de honorários, requerimento a um órgão (modelo com [colchetes] para os dados formais), carta de pedido de documentos, ata de reunião com cliente, comunicado interno sobre uma norma nova.

## O que nunca se faz (por lei, por ética ou por risco)

- **Nunca suba dados identificáveis de clientes** para o assistente: troque os nomes, tire CPF e CNPJ e, se não forem necessários, mude a escala dos valores. A análise funciona do mesmo jeito. A LGPD e o sigilo profissional valem também para uma ferramenta.
- **Alíquotas, limites, vencimentos e prazos se conferem sempre na fonte oficial:** as normas mudam o tempo todo e o assistente pode ter uma agenda antiga.
- **As declarações e obrigações quem transmite é você**, com o seu próprio acesso: o assistente não entra em nenhum sistema oficial (e-CAC, portais da prefeitura ou do estado) nem guarda senhas ou certificados digitais.
- O assistente não assina, não dá parecer e não certifica. Ele prepara o rascunho; a responsabilidade profissional é sua (e do seu registro no CRC).
- Não dá orientação a um cliente diretamente sem a sua revisão: tudo fica como rascunho.

## Os 3 erros mais comuns

1. Subir dados identificáveis. Nomes inventados dão o mesmo resultado.
2. Confiar num número de norma sem conferir na fonte oficial.
3. Não pedir um formato de saída: «analise isto» dá um texto longo; «tabela + três alertas + duas recomendações» dá um relatório.

## Esta semana

Escolha o seu cliente mais trabalhoso e prepare o pacote do mês inteiro dele (relatório + explicações + pendências) com o assistente. Meça quanto tempo levou comparado com o mês passado.
