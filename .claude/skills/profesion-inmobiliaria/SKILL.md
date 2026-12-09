---
name: profesion-inmobiliaria
description: O dia a dia de uma imobiliária ou corretor com o seu assistente; anúncios de imóveis que vendem, respostas a consultas dos portais e do WhatsApp, agendar e confirmar visitas, acompanhar interessados, relatórios ao proprietário, documentação de um negócio como rascunho, administração de aluguéis (vencimentos, reajustes, reclamações de inquilinos). O empezar liga quando a profissão é imobiliária.
---

# Imobiliária: nenhuma consulta sem resposta, nenhuma visita sem confirmar

Os negócios imobiliários se perdem pelo tempo de resposta: o interessado que escreve para três imobiliárias fica com a que respondeu primeiro e melhor. O assistente responde as perguntas repetidas, agenda visitas, acompanha cada interessado e informa o proprietário.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- O que você faz: vendas, aluguéis, administração de imóveis, avaliações, lançamentos.
- Regiões e tipo de imóveis.
- Honorários e comissões conforme o costume da região e a tabela do seu CRECI, e o que paga cada parte.
- Que documentação você pede para alugar (fiador, seguro-fiança, caução, comprovante de renda) e para vender (matrícula, certidões, débitos de IPTU e condomínio).
- Os portais onde você anuncia e por onde chegam as consultas.
- Quantas consultas por semana e quantas visitas terminam em negócio.

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Um anúncio de imóvel | Prompt 1: título, descrição que vende, dados concretos, que fotos tirar |
| Consultas dos portais e do WhatsApp | `whatsapp/mis-respuestas.md`: disponibilidade, preço, condomínio, requisitos, agendar visita |
| Visitas | Confirmação na véspera; depois da visita, a mensagem de acompanhamento |
| Acompanhar interessados | `clientes-privado/seguimiento.csv` com `proximo_paso`; o aviso da manhã diz para quem escrever |
| Relatório ao proprietário | Prompt 3: consultas, visitas, o que disseram, o que ajustar |
| Documentação | Prompt 4: a lista do que falta e a mensagem para o cliente |
| Aluguéis | Vencimentos e reajustes em `cobros.csv`; reclamações de inquilinos com a resposta modelo e o aviso ao proprietário |
| Avaliação | Prompt 5: a estrutura do laudo com comparativos que você preenche |

## Prompts prontos

**1 · O anúncio do imóvel**
> Monte o anúncio de [tipo de imóvel] em [bairro]: dados concretos [m², cômodos, idade, face (sol da manhã ou da tarde), condomínio, estado], e o que não está na planilha [luz, vista, vizinhança, o que tem perto]. Escreva: 1) um título de até 60 caracteres que coloque o melhor primeiro, 2) a descrição para os portais (de 120 a 180 palavras, para quem é, como é morar ali, sem adjetivos vazios), 3) a versão curta para o WhatsApp, 4) a lista de 10 fotos para tirar e em que ordem mostrar. Não invente nada.

**2 · Responder um interessado**
> Um interessado pergunta «[cole, sem o nome]» sobre [imóvel]. Responda em 4 linhas: a resposta concreta (disponibilidade, preço, condomínio, requisitos da ficha), uma pergunta para qualificar (para quando, quantas pessoas, que garantia) e a oferta de visita com duas opções de horário.

**3 · Relatório ao proprietário**
> Com estes dados das últimas 2 semanas [consultas, visitas, comentários dos visitantes, preços de imóveis parecidos], monte o relatório para o proprietário de [imóvel]: o que aconteceu em números, o que as pessoas disseram (agrupado, sem nomes), como o preço se compara com o mercado, e uma recomendação concreta (manter, ajustar o preço, melhorar as fotos, pequenos reparos). Tom honesto e respeitoso, uma página.

**4 · Documentação de um negócio**
> Para o [aluguel / a venda] de [tipo de imóvel] em [cidade e estado], liste a documentação que costuma ser pedida a cada parte, e a mensagem pedindo ao [inquilino / comprador / proprietário], com prazos. Deixe [entre colchetes] o que depender das normas locais ou do cartório, para eu conferir.

**5 · Estrutura de avaliação**
> Monte a estrutura de um laudo de avaliação para [imóvel]: descrição, método (comparativo, com a tabela para eu carregar [N] imóveis parecidos com os seus dados), ajustes, valor sugerido com faixa, e premissas. Linguagem clara para o proprietário. Os números quem preenche sou eu.

**6 · Reclamação de inquilino**
> Um inquilino avisa «[problema, por exemplo: um vazamento]». Escreva: 1) a resposta ao inquilino (o que se vai fazer e quando), 2) o aviso ao proprietário com a proposta (quem paga conforme o contrato, orçamento necessário), 3) a mensagem para o prestador de serviço, se precisar. Tom de quem resolve.

## Mensagens de sempre

- **Consulta pelo portal:** «Oi! Sim, [imóvel] está disponível. [Preço / aluguel], condomínio de [valor], [requisito principal]. Para quando você precisa e quantas pessoas seriam? Posso mostrar [dia e hora] ou [dia e hora].»
- **Confirmar visita:** «Confirmo a visita em [endereço] amanhã, [dia], às [hora]. Nos encontramos na porta. Se não puder, me avise por aqui.»
- **Depois da visita:** «O que achou de [imóvel]? Se tiver interesse, te mando os requisitos para reservar; se não, me conte o que você procura que eu aviso quando entrar algo assim.»
- **Vencimento do aluguel:** «Oi, [nome], lembrando que o aluguel de [mês] vence no dia [dia]. Valor: [valor]. Formas de pagamento: [ficha].»
- **Reajuste:** «Conforme o contrato, a partir de [mês] o aluguel passa para [valor] ([índice ou cláusula]). Segue o cálculo em anexo.»

## O que nunca se faz

- **Nunca invente dados do imóvel** (m², condomínio, idade, estado): o que faltar se pergunta ou fica em branco.
- **Honorários, comissões, garantias e contratos** seguem a lei (a Lei do Inquilinato, nos aluguéis) e o costume da região; o que o assistente escreve é rascunho, e o corretor responsável ou o advogado revisa.
- Um imóvel não se promete a dois interessados; a reserva é o seu processo.
- Dados de inquilinos, proprietários e fiadores só em `clientes-privado/`.
- Publicidade: nada de fotos de outros imóveis, nada de «oportunidade única» se não for, nada de discriminação nos requisitos (o que a lei proíbe, está proibido).

## Esta semana

Coloque cada interessado ativo em `seguimiento.csv` com o próximo passo. O aviso da manhã diz para quem escrever a cada dia.
