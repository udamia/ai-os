---
name: profesion-odontologo
description: O dia a dia de um dentista ou clínica odontológica com o seu assistente, para a parte administrativa e de comunicação; orçamentos de tratamento por etapas, lembretes de consulta e de revisão, orientações pós-tratamento, convênios e autorizações, pagamentos parcelados, recuperar pacientes, avaliações. O empezar liga quando a profissão é dentista. Nunca um diagnóstico por mensagem.
---

# Odontologia: o consultório que não perde horários nem orçamentos

O que mais se perde numa clínica odontológica: orçamentos que não são aceitos porque não foram entendidos, horários que não se confirmam e revisões de que ninguém se lembra. As três coisas são administrativas, e o assistente resolve.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Os principais tratamentos com os preços da ficha (limpeza, restaurações, canal, próteses, implantes, ortodontia, clareamento) e quais vão por etapas.
- Formas de pagamento e parcelamento, sinal, que convênios você aceita e que autorizações demoram.
- As revisões periódicas que você indica (a cada 6 meses, a cada manutenção do aparelho).
- As orientações pós-tratamento que você repete sem parar (extração, clareamento, cirurgia).
- Quantos horários se perdem por semana sem aviso.

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Orçamento de tratamento | Prompt 1: por etapas, o que inclui cada uma, alternativas, plano de pagamento, em linguagem clara |
| Horários | Lembrete na véspera com confirmação; remarcação; lista de espera para os buracos |
| Pós-tratamento | Prompt 2: orientações pelo WhatsApp assim que o paciente sai do consultório |
| Revisões | Prompt 3: a mensagem simpática de retorno aos 6 meses |
| Convênios | A mensagem sobre que autorização ele precisa e quanto demora; a carta ao convênio como rascunho |
| Pagamentos parcelados | `cobros.csv` com cada parcela e o vencimento; um lembrete simpático |
| Orçamento não aceito | Acompanhamento depois de 7 dias: «ficou alguma dúvida?» |
| Avaliações | `plantillas/resenas.md` quando termina um tratamento longo |

## Prompts prontos

**1 · Um orçamento que se entende**
> Monte o orçamento de [tratamento, por exemplo: reabilitação com dois implantes] para um paciente adulto, com os preços da minha ficha. Por etapas: o que se faz em cada uma, quantas sessões, o que inclui e o que não inclui (materiais, exames de imagem, controles). Alternativas, se houver (mais em conta, mais duradoura). Plano de pagamento com [formas e parcelas da ficha]. Linguagem clara, sem jargão, uma página. Feche com o próximo passo.

**2 · Orientações pós-tratamento**
> Escreva as orientações para depois de [uma extração / um clareamento / colocar o aparelho / uma cirurgia] para mandar pelo WhatsApp assim que o paciente sair: o que fazer nas primeiras 24 horas, o que comer e o que não, o que é normal sentir, sinais para ligar na hora e o telefone. Tom tranquilizador, no máximo 10 linhas, com emojis só como marcadores.

**3 · Recuperar pacientes**
> Escreva três versões de uma mensagem para pacientes que não vêm há mais de [6/12] meses: uma para revisão de rotina, uma para quem deixou um tratamento pela metade, uma para quem pediu orçamento e não aceitou. Curtas, simpáticas, sem pressão, com uma oferta concreta de horário.

**4 · Explicar um tratamento ao paciente**
> Explique a um paciente sem nenhum conhecimento de odontologia o que é [tratamento] e por que eu estou indicando: o que acontece se não fizer, o que ele sente durante e depois, quantas sessões, quanto tempo dura o resultado. Com uma comparação do dia a dia. Sem assustar, sem minimizar. 8 linhas.

**5 · Carta ao convênio**
> Escreva um rascunho de carta para [convênio] pedindo autorização para [procedimento], com os dados formais [entre colchetes] e sem dados do paciente. Tom formal. Me diga que documentação eles costumam pedir.

## Mensagens de sempre

- **Lembrete:** «Oi, [nome], esperamos você amanhã, [dia], às [hora] para [tratamento]. [Orientação prévia, se houver]. Se não puder vir, por favor avise com [24 h] de antecedência para liberarmos o horário para outro paciente. Pode confirmar?»
- **Orçamento enviado:** «Segue o orçamento de [tratamento] por etapas. Qualquer dúvida sobre os passos ou as parcelas, a gente conversa. Ele vale até [data].»
- **Dor pelo WhatsApp:** «Entendo. Por mensagem eu não consigo avaliar: preciso ver você. Tenho horários [opções]. Se a dor estiver muito forte ou houver um inchaço que só aumenta, venha hoje no [horário de urgência] ou procure [pronto-socorro odontológico].»
- **Parcela atrasada:** «Passando para lembrar da parcela [n] de [tratamento], no valor de [valor], que venceu em [data]. Você pode pagar por [formas]. Obrigado.»

## O que nunca se faz

- **Nunca dados que identifiquem pacientes** no assistente nem nesta pasta (fora de `clientes-privado/`): nome, CPF, prontuário, radiografias com nome.
- **Nunca um diagnóstico ou uma orientação pelo WhatsApp ou pelo assistente.** Dor e urgências vão para uma pessoa, hoje.
- O assistente monta o orçamento com as suas indicações de tratamento; o plano de tratamento é seu.
- Publicidade: o que o seu conselho (CRO) permite. Nada de «antes e depois» de pacientes sem consentimento por escrito, nada de promessas («sorriso perfeito garantido»), nada de preços promocionais que não se cumprem.
- As orientações pós-tratamento você aprova uma vez; depois se usam como modelo.

## Esta semana

Mande o lembrete com confirmação para todos os horários da semana. Conte quantos se perdem comparado com a semana passada.
