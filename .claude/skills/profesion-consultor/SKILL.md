---
name: profesion-consultor
description: O dia a dia de um consultor, assessor ou mentor independente com o seu assistente; diagnóstico inicial, uma proposta que fecha (o problema do cliente com as palavras dele), orçamentos por projeto ou mensalidade, atas e acompanhamento de cada cliente, relatórios que se entendem, preparação de reuniões, funil de interessados, cobranças por marco e conteúdo que mostra critério. O empezar liga quando a profissão é consultor ou assessor.
---

# Consultoria e assessoria: vender critério, não horas

Um consultor vive de três documentos: a proposta que fecha, o relatório que se entende e a ata que mantém tudo em ordem. E de um hábito: o acompanhamento. O assistente faz os três documentos e não esquece o acompanhamento.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Em que você assessora, que tipo de cliente (tamanho, setor) e o resultado típico que você consegue.
- Como você cobra (projeto, mensal, hora, por resultado) e o que inclui cada formato.
- O seu método em 3 a 5 passos (o que você repete com cada cliente): é o seu «mecanismo com nome».
- Os seus modelos: proposta, relatório, ata.
- Quantas propostas você manda por mês e quantas fecham.

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Primeira reunião | Prompt 1: o roteiro de perguntas do diagnóstico |
| Proposta | Prompt 2: no mesmo dia da reunião, com o problema do cliente com as palavras dele |
| Ata de cada reunião | `resumen-de-reunion` → `plantillas/acta-de-reunion.md`, com quem faz o quê |
| Relatório mensal ou final | Prompt 3: o resumo em 3 frases, o que foi feito, o que se conseguiu, o que vem depois |
| Funil | `clientes-privado/seguimiento.csv`: interessado, proposta enviada, acompanhamento aos 3 e aos 7 dias |
| Preparar uma reunião | Prompt 4: últimos e-mails e atas anteriores → o que levar, o que pedir |
| Cobranças por marco | `cobros.csv` |
| Conteúdo | Prompt 5: uma ideia por semana que mostre critério, sem entregar o método inteiro |

## Prompts prontos

**1 · O diagnóstico inicial**
> Monte o roteiro de perguntas para a primeira reunião com um possível cliente de [setor] que chega por causa de [problema aparente]: 12 perguntas em ordem (situação atual com números, o que já tentou, o que é difícil, o que acontece se nada mudar, quem decide, prazo e orçamento), com o que prestar atenção em cada resposta. E os 3 sinais de que não é um cliente para mim.

**2 · A proposta que fecha**
> Com estas anotações da reunião [cole], monte a proposta: 1) diagnóstico da situação com as palavras do próprio cliente, 2) o que vamos conseguir (um resultado concreto e mensurável), 3) como: o meu método em [N] passos com o que acontece em cada um, 4) entregas e prazos, 5) o que eu preciso dele, 6) investimento [da ficha ou entre colchetes] e forma de pagamento, 7) próximo passo com data. Uma ou duas páginas, profissional, sem enrolação.

O «diagnóstico com as palavras dele» é o que fecha: o cliente sente que foi ouvido.

**3 · Um relatório que se entende**
> Dados do período [cole: o que foi feito, métricas, comparação]. Monte o relatório para o cliente: 1) resumo em 3 frases sem jargão, 2) o que foi feito, 3) que resultados houve e por quê, 4) o que ajustamos, 5) plano para o próximo período, 6) o que eu preciso dele. Uma página. O cliente não é técnico: cada métrica explicada ou fora.

**4 · Preparar a reunião**
> Amanhã tenho reunião com [cliente]. Com as atas anteriores [cole] e estes e-mails [cole], me diga em 10 linhas: o que está pendente de cada lado, o que eu preciso levar, o que preciso pedir, que tema pode ser difícil e como abordo, e as 3 perguntas que abrem a reunião.

**5 · Conteúdo que mostra critério**
> Para [o meu tema], me dê 4 publicações para esta semana: um erro que vejo muito em [tipo de cliente] e como evito, um minicaso (anonimizado) com o antes e depois, uma pergunta que sempre faço num diagnóstico e por quê, e uma opinião fundamentada sobre [tendência]. De 5 a 8 linhas cada, gancho primeiro, sem vender em 3 das 4.

**6 · Advogado do diabo**
> Esta é a minha recomendação para [cliente]: [cole]. Faça o advogado do diabo: 5 motivos pelos quais pode falhar, que informação me falta para ter certeza, e o que um concorrente meu diria a ele. Sem amaciar.

## Mensagens de sempre

- **Depois da primeira reunião:** «Obrigado pelo seu tempo hoje. Como combinamos, te mando a proposta no dia [data]. Se surgir algo antes, é só me escrever.»
- **Acompanhamento da proposta (dia 3):** «Oi, [nome], conseguiu ver a proposta? Se houver algo para ajustar ou alguma dúvida, a gente conversa em 15 minutos quando você quiser.»
- **Acompanhamento (dia 7, o último):** «Escrevo uma última vez sobre isto para não incomodar: se não for o momento, entendo e estou aqui quando precisar. Se for, começamos quando você disser.»
- **Cobrança por marco:** «Concluímos [marco]. Segue a nota fiscal de [X %] no valor de [valor], com vencimento em [data].»

## O que nunca se faz

- **Os dados dos clientes e os números deles só em `clientes-privado/`.** No conteúdo, os casos se anonimizam, e com permissão se forem reconhecíveis.
- **Nunca prometa numa proposta um resultado que você não controla;** prometa o trabalho e estime o resultado com premissas.
- As recomendações que mexem com dinheiro, impostos ou temas jurídicos de um cliente se conferem com o profissional da área.
- Confidencialidade: o que um cliente conta não alimenta o conteúdo nem a proposta de outro.
- O assistente prepara; a recomendação final e a assinatura são suas.

## Esta semana

Mande a proposta no mesmo dia da reunião, com o Prompt 2. A velocidade de resposta fecha mais negócios que o preço.
