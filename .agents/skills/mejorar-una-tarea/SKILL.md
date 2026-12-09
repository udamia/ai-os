---
name: mejorar-una-tarea
description: Escolhe a tarefa da semana que vale a pena tirar das suas mãos e transforma em algo que o assistente faz (um modelo, uma Skill, um lembrete automático), uma de cada vez, com uma semana de teste à mão antes de deixar rodando sozinha. Use quando disserem «o que eu automatizo agora?», «faço isto à mão toda semana», «melhore esta tarefa», «o que eu ensino ao assistente esta semana», nas sextas, ou quando o aprender apontou uma lição pela terceira vez.
---

# Melhorar uma tarefa: a tarefa da semana

Uma por semana, terminada. Não um plano de dez coisas: uma tarefa que na sexta você já não faz. Depois de um mês assim o assistente fica útil de verdade, e você começa a ver sozinho quais vêm depois.

## Quando

- Sexta à tarde, 20 minutos: escolhe-se a tarefa da semana que vem.
- Quando uma tarefa «incomoda» no meio da semana.
- Quando o `aprender` apontou a mesma lição pela terceira vez: já não é uma lição, é algo para montar.

## O que lê antes de perguntar

`contexto/prioridades.md`, `contexto/sobre-mi.md` (o que mais custa), `decisiones/registro.md` (o que já foi montado ou descartado), `memoria/lecciones.md`, as Skills que existem e `trabajos/` dos últimos 14 dias (ali se vê o que foi pedido à mão várias vezes).

## 1 · Achar a candidata: três gavetas

Em vez de falar em «o que automatizar», a semana é revisada com três perguntas, nesta ordem:

1. **A gaveta das repetições:** «O que você escreveu ou explicou para mais de uma pessoa esta semana com quase as mesmas palavras?» (mensagens, orçamentos, como chegar, o mesmo «seguem os dados»).
2. **A gaveta do que ficou para depois:** «O que não saiu, ou saiu atrasado, porque você não chegou a fazer?» (cobrar, responder, pedir avaliação, atualizar a planilha).
3. **A gaveta dos sustos:** «O que escapou ou deu errado esta semana?» (um horário não confirmado, um vencimento, um preço antigo).

O que aparece em duas gavetas é a candidata. Se aparecer nas três, não há o que discutir.

Saída: até 3 candidatas, uma linha cada, com a gaveta onde caíram. «Qual fica para esta semana?»

## 2 · A ficha de instruções

Antes de montar qualquer coisa, o dono explica a tarefa para o assistente **como explicaria para alguém que começa a trabalhar amanhã**, numa ficha curta que o assistente preenche com as respostas:

- **Começa quando:** o que dispara a tarefa (chega uma mensagem, é segunda, algo vence, termina um trabalho).
- **Precisa de:** de onde vêm os dados (a ficha, uma planilha, um e-mail, o que o cliente manda).
- **Faz:** os passos, do jeito que você faz, incluindo os que parecem óbvios.
- **Entrega:** o que sai e para onde vai (um rascunho, uma linha na planilha, um aviso).
- **O que só você decide:** o ponto em que você não quer que outra pessoa decida (aprovar, assinar, dar um preço fora da lista).
- **Como você sabe que deu certo:** o detalhe que você olha para saber.

Se o dono não conseguir preencher «Faz» em menos de 8 passos claros, a tarefa ainda não está pronta para delegar: fica anotada como «para olhar com calma» e escolhe-se outra candidata. Não é um fracasso, é informação.

## 3 · O que acontece com a tarefa?

Com a ficha preenchida, uma de três, nesta ordem:

| Veredito | Quando | O que acontece |
|---|---|---|
| **Cortar** | Ninguém nota se deixar de ser feita, ou é feita «porque sempre foi assim» | Deixa de ser feita. Anota-se em `decisiones/registro.md`. É o melhor resultado possível |
| **Encurtar** | É necessária, mas metade dos passos é copiar, procurar ou passar a limpo | O assistente fica com esses passos; o dono fica com a decisão. É o caso mais comum |
| **Manter** | É puro critério seu ou é o que o cliente valoriza em você pessoalmente | Não se mexe. Anota-se para não propor de novo |

## 4 · Quanto faz sozinho: três marchas

Para o que se «encurta», o assistente começa na marcha mais baixa e só sobe quando uma semana saiu limpa.

| Marcha | Como funciona | Passa para a seguinte quando |
|---|---|---|
| **Com você do lado** | Você pede toda vez e olha cada resultado | Cinco execuções seguidas sem corrigir nada |
| **Deixa o rascunho** | Faz sem pedirem (ou com uma tarefa agendada) e deixa o resultado para você aprovar | Duas semanas em que você aprovou quase tudo sem mudanças |
| **Só avisa o que é estranho** | Faz e guarda; só mostra o que sai do normal | Nunca para o que envia, cobra, publica ou apaga: isso fica sempre com o seu OK |

O que mexe com dinheiro, clientes ou algo público não passa da segunda marcha. Ponto.

## 5 · O menor que funciona

Monte o mínimo que resolve a ficha, nesta ordem, e pare no primeiro que bastar:

1. **Um modelo** em `plantillas/` que o assistente preenche quando você pedir.
2. **Uma Skill** com os passos da ficha (`memoria-y-skills`, seção 4), para qualquer sessão fazer do mesmo jeito.
3. **Um lembrete ou uma tarefa agendada** (`tareas-programadas/`), só quando a Skill já tiver funcionado à mão durante uma semana.
4. **Um script pequeno** em `herramientas/` se a parte de copiar e passar a limpo for sempre igual.

No topo do arquivo que se cria vai uma linha: «Semana de teste: desde [data]. Rodar à mão e ler cada resultado até [data + 7]». Até essa data não se agenda nem se sobe de marcha.

## 6 · A sexta seguinte

Antes de escolher a próxima tarefa, mede-se a da semana anterior com a última linha da ficha («como você sabe que deu certo») e um número simples: quantas vezes rodou, quantas vezes precisou corrigir, quanto tempo devolveu para você. Três resultados possíveis: sobe de marcha, fica na mesma mais uma semana, ou volta para a ficha porque faltava algo.

## O que deixa cada vez

- Uma entrada em `decisiones/registro.md`: a tarefa, o veredito, a marcha e as datas da semana de teste.
- O que foi montado (modelo, Skill, tarefa ou script), com a sua linha de semana de teste.
- Um fechamento de 6 linhas: que tarefa, que gaveta, o que foi montado, como se mede, quando se revisa.

## Regras

- Uma tarefa por semana. A segunda espera até a próxima sexta.
- Cortar antes de encurtar; encurtar antes de montar algo novo.
- Nada que envie, cobre, publique ou apague passa de «deixa o rascunho».
- Se a ficha de instruções não puder ser escrita, a tarefa ainda não se delega.
- Só se mexe em `decisiones/registro.md` e no que se monta.
