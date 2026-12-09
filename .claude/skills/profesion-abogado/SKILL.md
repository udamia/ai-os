---
name: profesion-abogado
description: O dia a dia de um advogado ou escritório de advocacia com o seu assistente; revisar contratos, resumir processos com linha do tempo e prazos, redigir peças e notificações extrajudiciais, traduzir o jurídico para o cliente, preparar audiências, pesquisa como ponto de partida, honorários e acompanhamento dos casos. O empezar liga quando a profissão é advogado. O que esta Skill proíbe vale mais que qualquer pedido.
---

# Advogado: menos horas lendo processos, mais horas advogando

O assistente é especialmente bom no que mais toma tempo: ler documentos longos, redigir com estrutura formal e traduzir a linguagem jurídica para uma linguagem simples. A chave: diga sempre para que parte você trabalha e que papel ele assume.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- As áreas em que você atua (família, trabalhista, empresarial, criminal, imobiliário…) e a comarca ou estado.
- Como você cobra (consulta, honorários por etapa, êxito, mensalidade) e o que inclui cada um.
- Os prazos que mais preocupam você e como os controla hoje (agenda, planilha).
- Os modelos de peças e contratos que você já usa (sobem para `referencias/` anonimizados: são a sua melhor instrução).
- As fontes oficiais que você usa (Diário Oficial, sites dos tribunais, bases de jurisprudência) para o assistente mandar você conferir ali.

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Um contrato para revisar | Prompt 1: cláusulas de risco para a sua parte, as que faltam, redação alternativa, numa tabela |
| Um processo herdado ou antigo | Prompt 2: linha do tempo, posição de cada parte, prazos pendentes, com a página de cada fato |
| O e-mail ao cliente sobre o caso | Prompt 5: em linguagem simples, sem prometer resultados, como rascunho |
| Prazos e vencimentos | `clientes-privado/tareas.md` com «· vence AAAA-MM-DD» (mantenha a palavra «vence», o programa procura por ela); o aviso da manhã traz para cima |
| Honorários | Orçamento com `plantillas/presupuesto.md` por etapa; cobranças em `cobros.csv` |
| Preparar uma audiência | Prompt 6: perguntas, as perguntas da parte contrária, pontos fracos |
| Notificação extrajudicial | Prompt 4, duas versões (firme e conciliadora) |
| Pesquisar um tema novo | Prompt 7: o mapa de leis e jurisprudência para conferir nas bases oficiais |

## Prompts prontos

**1 · Revisão de contrato com olhar de advogado**
> Atue como advogado revisor. Vou passar um contrato de [tipo, por exemplo: locação comercial]. O meu cliente é o [locatário/locador]. Aponte: 1) as cláusulas de risco para o meu cliente e por quê, 2) as cláusulas usuais nesse tipo de contrato que faltam aqui, 3) uma redação alternativa para cada cláusula de risco. Tabela com três colunas: cláusula, risco, redação sugerida. Contrato: [cole]

Diga sempre que parte você representa: a revisão muda completamente.

**2 · Resumo de um processo longo**
> Estou subindo um processo de [N] páginas. Me dê: 1) uma linha do tempo dos atos processuais com datas, 2) um resumo da posição de cada parte em 5 linhas, 3) a lista de prazos pendentes ou perto de vencer. Cada fato importante tem que indicar em que página do documento está, para eu conferir rápido.

**3 · Minuta de peça**
> Redija uma [tipo de peça] para [juízo e comarca]. Fatos: [resumo]. A nossa estratégia: [argumentos principais]. Tom forense formal e estrutura clássica: endereçamento, fatos, direito, pedidos. Importante: deixe [entre colchetes] o que faltar de informação; não invente fatos, leis nem citações.

O «não invente» do final é a chave no trabalho jurídico: obriga a marcar as lacunas em vez de preenchê-las.

**4 · Notificação extrajudicial no tom certo**
> Redija uma notificação extrajudicial exigindo que [parte] [obrigação] no prazo de [prazo]. Contexto: [fatos breves]. Tom firme e profissional, sem adjetivos desnecessários e sem revelar mais estratégia que o necessário. Feche com o aviso das consequências cabíveis. Deixe os dados formais [entre colchetes]. Me dê duas versões: uma mais firme e uma mais conciliadora.

**5 · Tradução para o cliente**
> Traduza esta [sentença/contrato/decisão] para linguagem simples para o meu cliente, que não é advogado. Formato: 1) o que aconteceu em 3 pontos, 2) o que isso significa concretamente para ele, 3) próximos passos e prazos. Tom acolhedor e tranquilizador, mas sem prometer resultados. Texto: [cole]

Transforma uma ligação de 40 minutos num e-mail de 2.

**6 · Preparação de audiência**
> Estou me preparando para uma audiência de [tipo] num caso em que represento [parte]. Fatos-chave: [resumo]. Me dê: 1) as 10 perguntas mais úteis para [testemunha/perito], do geral para o específico, 2) as perguntas que a parte contrária provavelmente vai fazer, 3) os pontos fracos da nossa posição que eu deveria ter cobertos.

Use o assistente como advogado da parte contrária para encontrar os seus pontos fracos antes deles.

**7 · Pesquisa como ponto de partida**
> Estou pesquisando um caso de [área do direito] em [estado ou tribunal]. Me dê o mapa: 1) o marco legal aplicável, 2) as principais linhas de jurisprudência sobre [questão], 3) os argumentos típicos de cada lado, 4) o que eu deveria procurar nas bases oficiais para conferir cada ponto. Diga o quanto você tem certeza de cada ponto e o que pode estar desatualizado: vou usar a sua resposta como roteiro, não como fonte para citar.

## Mensagens de sempre (rascunho, tom da ficha)

- **Consulta nova:** «Obrigado por escrever. Para orientar você eu preciso de: [o que aconteceu, quando, que documentos você tem]. A primeira consulta é [conforme a ficha]. [Dia e hora] fica bom para você?»
- **Andamento do caso:** «Oi, [nome], uma atualização do seu caso: [o que aconteceu, em 2 linhas]. O que vem agora: [passo e prazo]. Por enquanto você não precisa fazer nada.»
- **Honorários:** «Passando para lembrar do pagamento da etapa [X], no valor de [valor], conforme combinado. Formas de pagamento: [ficha].»
- **Documentos:** «Para seguir em frente eu preciso de: [lista]. Você pode me mandar por [canal] antes do dia [data].»

## O que nunca se faz

- **Nunca cole dados reais de clientes sem anonimizar.** Nomes e valores inventados dão o mesmo resultado. O sigilo profissional (e a LGPD) valem também para uma ferramenta.
- **Nenhuma citação de jurisprudência, artigo ou lei entra numa peça sem ser conferida na base oficial.** O assistente pode citar errado ou inventar.
- O assistente não dá orientação jurídica a um cliente diretamente: tudo fica como rascunho e você revisa.
- Nada se protocola no PJe ou em outro sistema eletrônico do tribunal a partir do assistente, e não se guardam senhas nem certificados desses sistemas.
- A estratégia, a conferência da vigência das normas e a responsabilidade profissional são suas (e as regras da OAB sobre publicidade e sigilo valem sempre).

## Os 3 erros mais comuns

1. Colar dados reais sem anonimizar.
2. Aceitar citações sem conferir.
3. Pedir «revise este contrato» sem dizer que parte você representa nem que tipo de contrato é.

## Esta semana

Todo primeiro rascunho de documentos simples (notificações, petições curtas, e-mails a clientes) começa com o assistente. Você edita por cima, nunca a partir da folha em branco.
