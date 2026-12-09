---
name: profesion-recursos-humanos
description: O dia a dia de quem faz recrutamento e seleção ou recursos humanos (consultoria, equipe de pessoas, recrutador independente) com o seu assistente; descrição de cargo e anúncio de vaga, uma triagem inicial de currículos anonimizados, roteiros de entrevista por competências, o comunicado difícil, integração de 30-60-90 dias, pesquisas de clima transformadas em temas, propostas para empresas, honorários. O empezar liga quando a profissão é recursos humanos. As decisões sobre pessoas são tomadas por uma pessoa.
---

# Recursos humanos e seleção: mais tempo com pessoas, menos com papelada

O assistente cuida da parte mecânica: anúncios de vaga, triagem inicial, roteiros de entrevista, comunicados. **Regra que não se negocia: os dados pessoais de candidatos e funcionários se anonimizam, e as decisões sobre pessoas são suas.**

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Para quem você trabalha (empresas clientes, a sua própria empresa), que perfis você procura com mais frequência.
- Como você cobra (por vaga, % do salário, mensalidade, por hora) e o que inclui uma busca.
- O seu processo (divulgação, triagem, entrevistas, lista final, referências) e quanto tempo leva.
- Que ferramentas você usa (sites de vagas, ATS, planilhas).
- O que a CLT, a LGPD e as normas contra discriminação exigem de você na seleção (o que não se pode perguntar, consentimento para os dados).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Abrir uma vaga | Prompt 1: descrição de cargo e um anúncio que atrai o perfil certo |
| Chegam 80 currículos | Prompt 2: triagem inicial com currículos anonimizados, critérios com peso e alerta de vieses |
| Entrevistar | Prompt 3: roteiro por competências, o que escutar, sinais de alerta, o que não perguntar |
| Comunicar algo difícil | Prompt 4 |
| Entra alguém novo | Prompt 5: integração de 30-60-90 dias |
| Pesquisa de clima | Prompt 6: 200 respostas abertas transformadas em temas e ações |
| Acompanhamento de candidatos | `clientes-privado/seguimiento.csv` por vaga: etapa, próximo passo, data |
| Honorários | `cobros.csv` por marco da busca |

## Prompts prontos

**1 · Descrição de cargo + anúncio da vaga**
> Escreva duas peças para a vaga de [cargo] em [empresa: setor, porte, cultura em 2 linhas]: 1) a descrição do cargo: missão, responsabilidades, requisitos obrigatórios e desejáveis (separados de verdade), 2) o anúncio para [site de vagas / LinkedIn]: que venda o desafio e a cultura, não uma lista de exigências. Tom [formal / próximo]. Nenhum requisito que a lei proíba (idade, gênero, estado civil…).

Separar com honestidade o obrigatório do desejável dobra a qualidade de quem se candidata.

**2 · Triagem inicial de currículos**
> Estou subindo [N] currículos anonimizados (sem nome, idade, foto nem dados pessoais) e o perfil que procuramos: [critérios com peso]. Me dê: 1) uma tabela com candidato (por código), nota por critério, nota total e o que conferir na entrevista, 2) um mini relatório dos 5 primeiros. Importante: avalie só experiência e habilidades demonstradas. Aponte se algum critério meu pode introduzir viés.

Anonimizar não é só uma questão legal: melhora a avaliação. A última palavra sobre pessoas é sempre humana.

**3 · Roteiro de entrevista por competências**
> Me dê um roteiro de entrevista para [cargo], avaliando: [competências]. Para cada uma: 2 perguntas sobre comportamentos passados (situação, tarefa, ação, resultado), o que escutar numa boa resposta e o que é sinal de alerta. Acrescente 3 perguntas técnicas do cargo e a lista de perguntas que legalmente eu NÃO posso fazer no Brasil.

**4 · O comunicado difícil**
> Escreva um comunicado interno sobre [situação, por exemplo: uma mudança na estrutura da equipe]. Contexto real: [o que está acontecendo e por quê]. Do que as pessoas provavelmente têm medo: [preocupações]. Tom honesto, empático e sem frases corporativas vazias. Estrutura: o que muda, por quê, o que NÃO muda, próximos passos e um canal para dúvidas. Sem eufemismos: se for uma notícia ruim, diz-se com respeito.

A seção «o que NÃO muda» é a que mais baixa a ansiedade.

**5 · Integração de 30-60-90 dias**
> Me dê o plano de integração de 30-60-90 dias para [cargo] que responde a [cargo do gestor]. Objetivos do cargo no primeiro ano: [objetivos]. Para cada etapa: o que precisa aprender, com quem precisa se reunir, que pequena entrega comprova, e como o gestor sabe que está indo bem.

**6 · Pesquisa de clima: das respostas abertas aos temas**
> Seguem [N] respostas abertas da pesquisa de clima (anonimizadas): [cole]. 1) Agrupe em temas com frequência, 2) cite 2 comentários representativos por tema (literais), 3) separe o urgente do importante, 4) proponha uma ação concreta por tema.

**7 · Proposta para uma empresa**
> Com estas anotações da reunião com [empresa] [cole], monte a proposta para a busca de [cargo]: entendimento do perfil e do contexto, o processo passo a passo com prazos, o que eu garanto (reposição em até [N] meses), o que eu preciso deles, honorários [da ficha] e forma de pagamento.

## Mensagens de sempre

- **Para um candidato que avança:** «Oi, [nome], obrigado pelo seu tempo. Gostaríamos de seguir para a próxima etapa: [qual é]. [Opções] fica bom para você?»
- **Para um candidato que não avança (sempre se responde):** «Oi, [nome], obrigado por participar. Para esta vaga seguimos com perfis mais próximos de [critério]. Guardamos o seu currículo para futuras vagas, se você estiver de acordo.»
- **Para a empresa, atualização semanal:** «Situação da busca de [cargo]: [N] candidatos, [N] entrevistados, [N] na lista final. Esta semana: [o que vem]. O que eu preciso de vocês: [disponibilidade para entrevistas].»
- **Honorários:** «Com a contratação de [cargo] confirmada, segue a nota fiscal no valor de [valor], com vencimento em [data].»

## O que nunca se faz

- **Nunca currículos ou dados de funcionários com nome, idade, foto, CPF ou RG** no assistente. Anonimizar antes, sempre. A LGPD exige e, além disso, melhora a avaliação.
- **O assistente organiza e sugere; quem decide sobre pessoas é uma pessoa.** Contratação, avaliação e demissão precisam de critério humano e de respaldo legal.
- Nada de perguntas nem requisitos discriminatórios nos anúncios e nas entrevistas.
- Comunicados sensíveis: como rascunho, revisados por quem responde por eles (jurídico, direção) antes de sair.
- Todo candidato recebe resposta, também quem não avança.

## Esta semana

Escolha um processo completo (uma vaga ou um comunicado) e faça toda a parte escrita com o assistente. O seu tempo vai para as conversas, não para os documentos.
