---
name: entrevistame
description: Uma conversa guiada para tirar da cabeça algo que ainda não está escrito (uma ideia, um plano, como você faz algo que só você sabe, uma decisão difícil) e deixar organizado num arquivo. Use quando disserem «me entreviste», «me faça perguntas sobre X», «me ajude a pensar X», «quero colocar esta ideia no papel», «vamos completar o que falta do meu negócio». O que for confirmado vai para contexto/ ou decisiones/; o resto fica no arquivo da conversa.
---

# Me entreviste: a conversa com quem anota

Para o que você tem na cabeça e não num arquivo. O assistente faz de entrevistador e de quem anota ao mesmo tempo: faz perguntas curtas, de tempos em tempos repete o que entendeu e, no final, deixa uma ficha organizada com o que está claro, o que falta decidir e o que é preciso descobrir.

## Três tipos de conversa

| Tipo | Para quê | Como termina |
|---|---|---|
| **Tirar uma ideia da cabeça** | Um serviço novo, uma promoção, uma mudança no jeito de trabalhar | Uma ficha com a ideia passada a limpo e os próximos passos |
| **Montar um plano** | Algo com datas e partes (mudar a loja de lugar, uma temporada, um lançamento) | Um plano semana a semana, com quem faz o quê |
| **Completar o contexto** | O que o assistente ainda não sabe do seu negócio ou de você | As páginas de `contexto/` atualizadas |

Se não estiver claro qual é, essa é a primeira pergunta.

## Antes da primeira pergunta

1. Leia o `AGENTS.md` e o que em `contexto/` tocar no tema. O que já está escrito não se pergunta de novo; se precisar, confirma-se numa linha («Tenho anotado que você abre das 9h às 18h: continua assim?»).
2. Abra a ficha da conversa em `trabajos/charlas/AAAA-MM-DD-<tema>.md` (se já houver uma do mesmo tema, pergunte se continua essa). Em cima: tema, tipo de conversa, data, e as três seções vazias de baixo.
3. Uma linha para o dono: onde está a ficha e como vai ser a conversa («perguntas curtas, a cada três eu resumo o que entendi, pare quando quiser»).

## Como a conversa anda

- **Uma pergunta, curta.** Se a resposta pedir um exemplo, dê um da área da pessoa, dito como exemplo.
- **Do grande para o pequeno:** primeiro para quê e para quem; depois como; no final quanto e quando.
- **A cada três respostas, o eco:** o assistente repete em duas ou três linhas o que entendeu («então: X, Y, e falta definir Z») e escreve na ficha. Se o eco estiver errado, o dono corrige ali mesmo e a ficha é corrigida. Assim os mal-entendidos não se acumulam.
- **Antes de mudar de tema e antes de parar, a ficha sempre se escreve.** Se a escrita falhar, diga e resolva antes de seguir.
- **O que não se sabe não se inventa:** vai para «A descobrir», com quem pode saber (o contador, um fornecedor, conferir uma planilha).
- **O que o assistente sugere fica marcado como sugestão.** O que o dono diz vai com as palavras dele quando a forma importa (um preço, uma frase que ele usa, um nome).
- **As decisões ficam separadas das ideias:** «vamos fazer assim» é uma decisão; «poderia ser» é uma ideia.
- Quando o tema se esgotar ou o dono disser «vamos parar», pare. Uma última pergunta, só se não tiver sido coberta: «O que te preocupa disto que eu não perguntei?».

## A ficha

```
# <Tema> · conversa de <data> · tipo: <tirar uma ideia da cabeça / montar um plano / completar o contexto>
Situação: em andamento | pausada | terminada

## O que está claro
- <fato ou decisão, com as palavras do dono se importar>

## O que falta decidir
- <opção A / opção B, que informação falta para decidir>

## A descobrir
- <o quê> → <quem ou onde>

## Sugestões do assistente (não confirmadas)
- <ideia>

## A conversa, em ordem
- <hora> · <tema da pergunta> · <o que disse, numa linha>
```

Se uma resposta posterior mudar uma anterior, a anterior não se apaga: acrescente «(mudou: ver <hora>)».

## Ao fechar ou pausar

1. Releia a ficha procurando contradições (duas coisas que não podem ser verdade ao mesmo tempo). Elas ficam marcadas em «O que falta decidir»; o assistente não escolhe pelo dono.
2. **Conversa de contexto:** o que está em «O que está claro» vai para a página de `contexto/` que corresponder, sem sobrescrever o que não foi conversado, com a data. As decisões vão para `decisiones/registro.md`. O resto fica na ficha.
3. **Ideia ou plano:** a ficha é o resultado. Se dali saiu uma tarefa repetida para delegar, sugira `mejorar-una-tarea`; se saiu um produto ou serviço novo, `lanzar-producto`. Elas não rodam sozinhas.
4. Feche em 5 linhas: onde está a ficha, o que foi para `contexto/` ou `decisiones/`, o que falta decidir, o que é preciso descobrir e onde retomar.

## O que não faz

- Não envia nada, não muda regras do `AGENTS.md` sem o OK e não pede nem guarda senhas ou dados de clientes.
- Não transforma uma sugestão própria em dado do negócio: só o que o dono confirmou chega a `contexto/`.
