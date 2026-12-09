---
name: profesion-oficios
description: O dia a dia de um eletricista, encanador, gasista, pintor, técnico de eletrodomésticos, jardineiro ou qualquer ofício com visitas a domicílio, com o seu assistente; responder o WhatsApp enquanto está no serviço, um orçamento rápido com material e mão de obra, agendar e confirmar visitas, o aviso de «estou a caminho», receber ao terminar, a garantia do serviço, lembretes de manutenção, avaliações e fotos de antes e depois. O empezar liga quando a profissão é um ofício.
---

# Ofícios: o celular se responde enquanto você trabalha

Quem trabalha com as mãos não consegue responder o WhatsApp a cada poucos minutos, e cada pergunta sem resposta é um serviço que outro pega. O assistente responde as perguntas repetidas, monta o orçamento na hora, agenda as visitas e lembra você de cobrar.

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- O que você faz exatamente e o que não faz (por exemplo: instalações sim, obra de alvenaria não).
- Região que você atende e o custo da visita ou do diagnóstico (e se é descontado do serviço).
- Preços de referência dos serviços mais comuns (por hora, por ponto, por metro, por serviço fechado) e como você orça o material.
- Horário, urgências (se atende e quanto custam) e os dias em que não trabalha.
- A garantia que você dá e por quanto tempo.
- Habilitação ou certificação, se o seu ofício exigir (gás, eletricidade).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| «Quanto você cobra para…?» | `whatsapp/mis-respuestas.md`: preço de referência ou as 3 perguntas para orçar |
| Orçamento | Prompt 1: material, mão de obra, prazo, o que não inclui, em 5 minutos pelo celular |
| Visitas | Confirmação na véspera; «estou a caminho» com um horário estimado; remarcação |
| Urgências | A resposta que diz se você consegue ir hoje e quanto custa |
| Receber | Ao terminar: a mensagem com o total e as formas de pagamento; `cobros.csv` se ficar saldo |
| Garantia | O texto que você manda ao terminar, com o que cobre |
| Manutenção | Lembrete aos [6/12] meses (revisão do aquecedor, limpeza da caixa-d'água, poda) |
| Avaliações e fotos | `plantillas/resenas.md`; antes e depois para as redes, com permissão |

## Prompts prontos

**1 · Um orçamento pelo celular**
> Orçamento para [serviço, por exemplo: troca do quadro de distribuição de uma casa de 2 quartos], em [bairro]. Com os meus preços de referência: mão de obra [por hora / por serviço], material [lista com preço aproximado ou «a orçar»], tempo estimado, o que inclui e o que não inclui (alvenaria, pintura, retirada de entulho), garantia, forma de pagamento. Que se leia bem no celular: 10 linhas.

**2 · As 3 perguntas para orçar**
> Para [tipo de serviço], que 3 perguntas eu devo fazer ao cliente pelo WhatsApp para dar um preço sem ir ver? (medidas, estado atual, fotos que ele deve me mandar). Escreva do jeito que eu mandaria.

**3 · Explicar o problema ao cliente**
> Encontrei [problema técnico]. Explique ao cliente sem jargão: o que está acontecendo, por quê, qual o risco se não consertar, as opções (conserto rápido / solução definitiva) com um preço aproximado para cada uma. 6 linhas, sem assustar.

**4 · Uma reclamação ou algo que falhou**
> O cliente diz [problema] depois do serviço do dia [data]. A minha garantia cobre [da ficha]. Escreva a resposta: reconheça, diga se está na garantia e o que vou fazer (vou na [dia], sem custo), ou, se não estiver, por que e quanto custa. Com calma e clareza.

**5 · Publicações de serviços para as redes**
> Com estas fotos de antes e depois de [serviço], escreva a publicação: que problema tinha, o que fizemos, quanto tempo levou, uma dica para não acontecer de novo. 4 linhas, sem preço, com a permissão do cliente.

## Mensagens de sempre

- **Consulta:** «Oi! Sim, faço [serviço]. Para te passar o preço eu preciso de: [as 3 perguntas]. Se preferir, posso ir ver: a visita custa [valor] e é descontada se fizermos o serviço.»
- **Fora da região:** «Obrigado por escrever. [Bairro] fica fora da região que eu atendo; recomendo procurar alguém da sua região. Boa sorte!»
- **Confirmar visita:** «Confirmo amanhã, [dia], entre [hora] e [hora] em [endereço]. Te aviso quando estiver saindo.»
- **A caminho:** «Estou indo para a sua casa, chego em uns [minutos].»
- **Urgência:** «Consigo passar hoje às [hora]. Urgência fora do horário tem um adicional de [valor]. Fica bom para você?»
- **Ao terminar:** «Serviço pronto: [o que foi feito]. Total: [valor]. Você pode pagar por [formas]. A garantia é de [prazo] e cobre [o quê]. Obrigado!»
- **Manutenção:** «Oi, [nome], já faz [6] meses desde [o serviço]. É bom fazer [a manutenção] para continuar funcionando bem. Marcamos uma data?»

## O que nunca se faz

- **Preços:** os de referência da ficha; preço fechado só depois de ver o serviço ou com fotos. O bot nunca fecha um preço sozinho.
- **Segurança:** nada de instruções para o cliente «consertar sozinho» com gás ou eletricidade. Se ele perguntar, a resposta é a visita.
- **Habilitações:** os serviços que exigem um profissional habilitado (gás, algumas instalações elétricas) são assinados por ele; o assistente não emite laudos, ART nem certificados.
- Não prometa um horário que você não vai cumprir: melhor uma faixa de horário real.
- Fotos das casas dos clientes nas redes só com permissão e sem mostrar onde moram.

## Esta semana

Monte as respostas rápidas do WhatsApp com os seus 5 serviços mais perguntados e as 3 perguntas para orçar. Conte quantas perguntas você respondeu durante o serviço sem parar.
