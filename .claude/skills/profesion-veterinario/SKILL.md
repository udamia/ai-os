---
name: profesion-veterinario
description: O dia a dia de uma clínica veterinária, banho e tosa ou pet shop com consultório, com o seu assistente, para a parte administrativa e de comunicação; consultas e lembretes de vacinas e vermífugos, orientações pós-consulta para o tutor, orçamentos de cirurgias e tratamentos por etapas, cobranças, respostas no WhatsApp (urgências, horário, preços), materiais educativos para tutores, avaliações e conteúdo. O empezar liga quando a profissão é veterinário. Nunca um diagnóstico por mensagem.
---

# Clínica veterinária: lembretes que trazem pacientes e um WhatsApp que não interrompe a consulta

Numa clínica veterinária a agenda é o negócio: vacinas, vermífugos, revisões. O assistente cuida dessa agenda, responde as perguntas repetidas e monta orçamentos que os tutores entendem. **O trabalho clínico é seu: nunca um diagnóstico pelo WhatsApp.**

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Serviços e preços: consulta, vacinas, vermífugos, castração, cirurgias comuns, banho e tosa, internação, atendimento a domicílio.
- Horário, plantão ou urgências (se atende e quanto custa; se não, para onde encaminha).
- O protocolo sanitário que você segue (calendário de vacinas por espécie e idade) para os lembretes.
- Formas de pagamento, parcelamento de cirurgias, sinal.
- As orientações pós-consulta que você mais repete (depois de uma cirurgia, antiparasitários, alimentação).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| Lembretes de vacinas e vermífugos | `clientes-privado/seguimiento.csv` por paciente (nome do pet e do tutor): `proximo_paso` = «vacina X», `fecha_proximo`; o aviso da manhã traz para cima e a mensagem sai como rascunho |
| Consultas | Confirmação na véspera; banho e tosa com horário de retirada |
| Pós-consulta | Prompt 1: orientações claras para o tutor, assim que ele sai |
| Orçamento de cirurgia ou tratamento | Prompt 2: por etapas, o que inclui, plano de pagamento |
| Urgências pelo WhatsApp | O modelo: o que fazer agora e para onde ir; nunca diagnosticar |
| Materiais educativos | Prompt 3: uma folha por tema (filhote novo, pet idoso, cio, fogos de artifício) |
| Cobranças | `cobros.csv` |
| Avaliações e redes | `plantillas/resenas.md`; `contenido-organico` com os pacientes (com a permissão do tutor) |

## Prompts prontos

**1 · Orientações pós-consulta**
> Escreva as orientações para o tutor depois de [castração / vacinação / tratamento X] de [espécie, idade]: o que fazer nas primeiras 24 a 48 horas, medicação com horários [entre colchetes, eu preencho], o que dar de comer, o que é normal, sinais para ligar na hora e o telefone. Tom tranquilizador, no máximo 10 linhas, para o WhatsApp.

**2 · Um orçamento que o tutor entende**
> Monte o orçamento de [procedimento] para [espécie, porte, idade] com os meus preços: o que inclui (exames pré-cirúrgicos, anestesia, internação, medicação, retornos), o que não inclui, quantas visitas, plano de pagamento [da ficha], e o que acontece se surgir algo durante o procedimento. Linguagem clara, sem assustar, sem minimizar. Uma página.

**3 · Materiais para tutores**
> Explique [tema, por exemplo: como preparar a casa para um filhote / cuidados com um cachorro idoso / insolação / medo de fogos de artifício] para um tutor sem conhecimento prévio: 5 dicas práticas, 3 erros comuns, sinais de alerta e quando vir à clínica. Uma folha, tom próximo. Sem indicações de medicamentos.

**4 · Plano de lembretes**
> Com o calendário sanitário que eu passo [vacinas e vermífugos por espécie e idade], monte a tabela de lembretes: o quê, quando (semanas ou meses depois do anterior), e a mensagem curta para o tutor de cada um. Eu carrego no seguimiento.csv por paciente.

**5 · Recuperar pacientes**
> Escreva duas mensagens para tutores que não vêm há mais de 12 meses: uma para a revisão anual com vacina, outra para quem deixou um tratamento sem terminar. Curtas, com carinho pelo pet (use o nome dele), sem pressão, com uma oferta de horário.

## Mensagens de sempre

- **Consulta:** «Oi! Temos consulta para o [nome do pet] na [dia] às [hora]. Por favor, traga [em jejum / na guia / na caixa de transporte]. Pode confirmar?»
- **Lembrete de vacina:** «Oi, [nome], esta semana é a vez da vacina [X] do [pet]. Marcamos um horário? Custa [preço].»
- **Urgência pelo WhatsApp:** «Se o [pet] está [sintoma grave], não espere: traga agora para [endereço] ou procure [plantão veterinário 24 horas]. Por mensagem eu não consigo avaliar. No caminho: [uma orientação geral e segura, como manter o animal quieto e aquecido].»
- **Banho e tosa:** «O [pet] está pronto, você pode buscar a partir das [hora]. Ficou [preço], pagamento por [formas].»
- **Pós-consulta:** «Seguem as orientações do [pet]: [Prompt 1]. Se algo parecer estranho, me escreva.»

## O que nunca se faz

- **Nunca um diagnóstico nem medicação pelo WhatsApp ou pelo assistente.** Doses, remédios e tratamentos são seus, na consulta.
- **Os dados dos tutores só em `clientes-privado/`.** O nome do pet pode ir nas mensagens; o nome e o endereço do tutor, não nas redes.
- Urgências: o bot passa na hora (a lista vermelha de `whatsapp/flujos/` inclui «sangrando», «nao respira», «convulsao», «envenenado», «atropelado»); quem responde é uma pessoa.
- Publicidade: o que o seu conselho (CRMV) permite. Nada de fotos de pacientes sem a permissão do tutor, nada de promessas de cura.
- Receitas e atestados (vacinação, viagem) quem assina é você; o assistente prepara o formato.

## Esta semana

Carregue as próximas vacinas dos pacientes deste mês em `seguimiento.csv`. O aviso da manhã diz quem lembrar a cada dia.
