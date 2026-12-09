---
name: profesion-medico
description: O dia a dia de um médico, fisioterapeuta ou outro profissional de saúde com o seu assistente, só para a parte administrativa e de comunicação; anotações transformadas em relatório estruturado, materiais para pacientes, artigos resumidos, documentos do consultório, mensagens modelo (horários, acompanhamento, desviar perguntas no WhatsApp), discussão de casos. O empezar liga quando a profissão é médico ou saúde. Nunca diagnóstico nem decisões de tratamento.
---

# Saúde: menos tempo escrevendo, mais tempo com o paciente

Duas regras absolutas: **nunca dados que identifiquem um paciente, e nunca como ferramenta de diagnóstico.** Com isso claro, a economia em relatórios, materiais para pacientes, artigos e na gestão do consultório é enorme.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Especialidade, onde você atende (consultório próprio, clínica, a domicílio, on-line) e com que convênios e planos de saúde trabalha, ou só particular.
- O que você explica dez vezes por dia (preparos, cuidados, orientações): esses são os seus primeiros folhetos.
- O formato dos seus relatórios e evoluções (SOAP ou outro) e um modelo anonimizado.
- Como os horários são pedidos e confirmados hoje, e quantos se perdem por falta de confirmação.
- O que perguntam pelo WhatsApp que não deveria ser respondido ali (diagnóstico, receitas, resultados).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| As anotações do dia | Prompt 1: de anotações soltas (sem identificadores) para um relatório no seu formato, sem acrescentar nada que não esteja lá |
| O que você sempre explica | Prompt 2: um folheto para imprimir e uma versão curta para o WhatsApp |
| Horários | Mensagens de lembrete, confirmação e remarcação em `whatsapp/mis-respuestas.md`; o aviso da manhã traz os de hoje se a sua agenda estiver conectada |
| Pedidos de diagnóstico pelo WhatsApp | O modelo 3 do Prompt 5: firme no limite, gentil na forma |
| Literatura | Prompt 3: um artigo resumido com metodologia, limitações e o que implica (e o que não) |
| Documentos do consultório | Prompt 4: cartas ao convênio, modelos de termo de consentimento, atestados, com [colchetes] e o que conferir com o seu conselho |
| Pagamentos particulares | `cobros.csv` e o lembrete simpático |
| Apresentar um caso | Prompt 6 |

## Prompts prontos

**1 · De anotações soltas para relatório estruturado**
> Organize estas anotações de consulta (sem dados de identificação) num relatório estruturado no formato [SOAP ou outro]: motivo da consulta, antecedentes relevantes, avaliação, conduta. Mantenha a terminologia técnica exata que eu uso; só organize e redija de forma profissional. Não acrescente nada que não esteja nas minhas anotações. Anotações: [cole anonimizado]

«Não acrescente nada que não esteja nas minhas anotações» impede que ele complete o quadro com informações que você não registrou.

**2 · Materiais para pacientes que se entendem**
> Explique [orientação ou tema, por exemplo: o preparo para um exame / os cuidados depois de um tratamento] em linguagem simples e acolhedora, para um paciente que é [idade/contexto]. Formato de folheto: o que fazer (passo a passo com horários), o que evitar, sinais para procurar ajuda na hora, e 3 perguntas frequentes com as respostas. Nível de leitura: qualquer pessoa sem formação médica tem que entender. Um tom que acalma, não que assusta. Me dê uma versão para imprimir e uma curta para o WhatsApp.

**3 · Um artigo bem resumido**
> Estou subindo um artigo. Resuma assim: 1) pergunta de pesquisa, 2) metodologia e tamanho da amostra, 3) resultados principais com os números, 4) limitações que os autores reconhecem e as que você vê, 5) que implicação prática tem (e qual NÃO tem) para a prática clínica. Se algo for fraco ou o resumo exagerar, me diga com clareza.

**4 · Documentos administrativos do consultório**
> Escreva um rascunho de [documento, por exemplo: uma carta ao convênio pedindo autorização / um modelo de termo de consentimento para X]. Contexto: [sem dados do paciente]. Tom administrativo formal. Deixe os dados para preencher [entre colchetes] e me diga que pontos eu deveria conferir com uma assessoria jurídica ou com o meu conselho profissional.

**5 · Mensagens do consultório**
> Me dê modelos de mensagem para o meu consultório de [especialidade]: 1) lembrete de consulta com as orientações prévias, 2) acompanhamento depois de 7 dias, 3) uma resposta gentil para pacientes que pedem diagnóstico ou resultados pelo WhatsApp, levando para uma consulta, 4) remarcação de horário. Tom profissional, acolhedor e breve. Eu tenho que conseguir personalizar em 30 segundos.

**6 · Discussão ou apresentação de caso**
> Me ajude a estruturar a apresentação de um caso clínico (anonimizado) para uma reunião de [especialidade]. Dados do caso: [resumo sem identificadores]. Me dê: 1) a sequência de lâminas com o conteúdo de cada uma, 2) que perguntas os colegas provavelmente vão fazer, 3) que literatura eu deveria ter à mão.

## Mensagens de sempre (em `whatsapp/mis-respuestas.md`)

- **Lembrete:** «Olá, lembramos da sua consulta amanhã, [dia], às [hora] com [profissional]. [Orientação prévia, se houver]. Se não puder vir, por favor avise com [24 h] de antecedência para liberarmos o horário para outra pessoa. Pode confirmar?»
- **Pede diagnóstico pelo WhatsApp:** «Entendo a sua preocupação. Por aqui eu não consigo avaliar nem orientar com responsabilidade: preciso ver você. Tenho horários [opções]. Se for uma urgência, procure um pronto-socorro ou ligue 192 (SAMU).»
- **Resultados:** «Os resultados a gente vê juntos na consulta, para eu explicar direito. [Dia e hora] fica bom para você?»
- **Acompanhamento:** «Como você tem passado desde [a consulta/o tratamento]? Se algo novo incomodar, me escreva.»

## O que nunca se faz

- **Nunca suba nada que identifique um paciente:** nome, CPF, data de nascimento, número de prontuário, foto. Sempre anonimizado, sem exceções. É sigilo profissional e é a LGPD (dados de saúde são dados sensíveis).
- **Nunca para diagnosticar nem decidir tratamentos.** É um assistente administrativo e de comunicação. Se alguém perguntar «o que eu tenho?», a resposta é o modelo 3.
- **A informação médica gerada se confere com fontes confiáveis** antes de usar com pacientes. Um folheto com um erro é um problema sério.
- Diagnósticos, receitas e resultados não se dão pelo WhatsApp.
- Termos de consentimento e cartas aos convênios são rascunhos: a revisão jurídica e do conselho profissional vem antes de usar.
- Publicidade: só o que o seu conselho (CRM ou o da sua profissão) e a lei permitem divulgar. Nada de «curamos», nada de depoimentos de pacientes identificáveis, nada de resultados prometidos.

## Os 3 erros mais comuns

1. Subir qualquer dado de identificação.
2. Usar como ferramenta clínica.
3. Não conferir a informação médica gerada antes de usar.

## Esta semana

Escolha uma única categoria (relatórios, folhetos ou mensagens) e resolva tudo dela esta semana com o assistente. Uma categoria dominada vale mais que cinco testadas.
