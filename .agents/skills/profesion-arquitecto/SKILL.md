---
name: profesion-arquitecto
description: O dia a dia de um arquiteto, estúdio ou construtora com o seu assistente; memoriais descritivos, levantamento de quantitativos e orçamentos por etapa, normas urbanísticas com o artigo citado, o e-mail difícil da obra (aditivos, atrasos), da primeira reunião à proposta de honorários, acompanhamento de obra, cada projeto transformado em conteúdo. O empezar liga quando a profissão é arquiteto ou construção. A responsabilidade técnica é sua.
---

# Arquitetura e construção: menos tempo em memoriais e e-mails de obra, mais tempo projetando

O assistente brilha na parte que ninguém ensinou você a gostar: memoriais, orçamentos, normas e a comunicação difícil da obra. Você passa os dados técnicos e ele devolve o documento pronto para polir.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- O que você faz (projeto, direção de obra, construção, reformas, interiores) e em que escala.
- Como você cobra (porcentagem da obra, por m², por etapa, por hora) e o que inclui cada etapa.
- O Plano Diretor, o código de obras e a lei de uso e ocupação do solo da sua cidade (sobem para `referencias/` para o assistente citar artigos).
- Os seus modelos: o seu melhor memorial descritivo, a sua estrutura de quantitativos, a sua proposta de honorários (anonimizados, para `referencias/`).
- As situações de obra que mais custam comunicar (aditivos, atrasos, mudanças do cliente).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Memorial descritivo | Prompt 1, com o seu modelo como referência |
| Quantitativos e orçamento | Prompt 2: a estrutura completa por etapa com unidades; você preenche quantidades e preços |
| Normas urbanísticas | Prompt 3: com número de artigo e página, para conferir em segundos |
| O e-mail difícil | Prompt 4: profissional, empático e firme, com uma versão curta para o WhatsApp |
| Cliente novo | Prompt 5: das anotações da reunião à proposta com «o que não inclui» |
| Acompanhamento de obra | O relatório semanal para o cliente: avanço, próximos passos, decisões que você precisa dele, como rascunho |
| Cobranças por etapa | `cobros.csv` com cada medição ou etapa |
| Conteúdo | Prompt 6: cada obra terminada, um mês de publicações (`contenido-organico`) |

## Prompts prontos

**1 · Memorial descritivo profissional**
> Escreva o memorial descritivo de [projeto, por exemplo: uma casa térrea de 180 m² com dois pavimentos]. Dados técnicos: [localização, programa, sistema construtivo, acabamentos, instalações, critérios de projeto]. Tom técnico e profissional, mas claro, adequado para [a prefeitura / o cliente / um concurso]. Estrutura: implantação, partido arquitetônico, materiais, instalações. Não invente dados técnicos: deixe [entre colchetes] o que faltar. Use este memorial meu como modelo de estilo: [cole]

**2 · Quantitativos e orçamento por etapa**
> Me dê a estrutura de quantitativos e orçamento por etapa para [tipo de obra, por exemplo: uma ampliação de 60 m² com banheiro e cozinha]. Inclua todas as etapas e itens típicos com a sua unidade (m², m³, m linear, unidade, verba). Deixe as quantidades [entre colchetes]. Uma tabela por etapa, com subtotais e um item de imprevistos. No final: que itens costumam ser esquecidos nesse tipo de obra?

Só essa última lista já paga o dia.

**3 · Normas com o artigo citado**
> Estou subindo o Plano Diretor e o código de obras de [cidade]. Para um lote de [medidas] na zona [zoneamento], me diga: taxa de ocupação e coeficiente de aproveitamento, altura máxima, recuos obrigatórios, usos permitidos e vagas de estacionamento exigidas. Cada resposta com o número do artigo e a página onde está.

Citar o artigo não se negocia: permite conferir em segundos e protege você na prefeitura.

**4 · O e-mail difícil da obra**
> Escreva um e-mail para [cliente / empreiteiro] sobre [situação, por exemplo: um aditivo não previsto por reforço estrutural]. Contexto: [o que aconteceu, valores, prazos]. Objetivo: [o que eu preciso que aconteça]. Tom profissional e empático, mas firme: sem pedir desculpas demais e sem deixar dúvida sobre os próximos passos. Me dê também uma versão curta para o WhatsApp.

**5 · Da reunião à proposta**
> Estas são as minhas anotações da reunião com um possível cliente: [cole]. Monte uma proposta de serviços profissionais: 1) o que o cliente precisa, com as palavras dele, 2) alcance por etapas, 3) o que inclui e o que não inclui, 4) honorários e forma de pagamento [da ficha ou entre colchetes]. Tom profissional e acolhedor, uma página.

O ponto «o que não inclui» poupa 80 % das discussões futuras.

**6 · A sua obra transformada em conteúdo**
> Terminei esta obra: [descrição curta, desafios, soluções, materiais]. Me dê 3 publicações para o Instagram: 1) a história do projeto (problema → solução), 2) um detalhe técnico explicado de um jeito simples, 3) o antes e depois com foco no cliente. Cada uma com um gancho de abertura, de 5 a 8 linhas de texto e hashtags da área. Sem preços.

**7 · Relatório semanal de obra**
> Com estas anotações da semana [cole], monte o relatório para o cliente: avanço por etapa (em %), o que foi feito, o que vem agora, decisões que eu preciso dele com prazo, e fotos sugeridas. Tom claro, sem jargão desnecessário, uma página.

## Mensagens de sempre

- **Consulta nova:** «Obrigado por escrever. Para orientar você eu preciso de: [o que quer fazer, onde, metragem aproximada, se tem planta, prazo e orçamento estimado]. Com isso combinamos uma visita ou uma reunião.»
- **Visita:** «Confirmo a visita no dia [dia] às [hora] em [endereço]. Se tiver plantas ou fotos, me mande antes.»
- **Aditivo (WhatsApp):** «[nome], apareceu [situação] que não estava no orçamento. Isso significa [valor e dias]. Te mando o detalhe por e-mail; preciso do seu OK antes do dia [data] para a obra não parar.»
- **Medição:** «Segue a medição da etapa [n] no valor de [valor], com o detalhe do avanço. Vence no dia [data].»

## O que nunca se faz

- **Não deixe que ele invente dados técnicos:** passe medidas, materiais e sistema construtivo, ou peça que deixe colchetes.
- **Nunca use as normas que ele «lembra»:** sempre a norma vigente da sua cidade subida como arquivo, e a citação conferida.
- Os cálculos de estrutura e de instalações são dos profissionais responsáveis: o assistente não substitui um cálculo, não assina um projeto nem emite RRT ou ART.
- Os e-mails difíceis se leem duas vezes antes de enviar: o assistente redige, você dá o tom final com o seu cliente.
- Nada de fotos de obras de clientes nas redes sem a permissão deles.

## Esta semana

Todo documento de texto do estúdio (memorial, e-mail de obra, proposta) começa com o assistente. Você desenha e decide; ele escreve o primeiro rascunho.
