---
name: ebook-de-cero
description: Cria um guia, um e-book ou um material para baixar do começo ao fim, com paradas para aprovar; brief, pesquisa, oferta, sumário, texto completo escrito pelo assistente, visual e capa, PDF, bônus, página de vendas e entrega. Use quando disserem «faça um guia sobre X», «quero vender um e-book», «faça o PDF de X», «vamos continuar com [guia]». Serve para vender (um produto digital) ou para dar de presente (o isca digital da sua página).
---

# Um e-book do zero, com paradas

O assistente escreve todo o texto; uma ferramenta de imagens desenha a capa e as ilustrações; um script monta o PDF. Você aprova em cada parada. **Primeiro um de cada vez:** uma amostra, o OK, e só depois o resto.

## Não se negocia

- **Nenhuma parada se pula**, nem com «siga sem parar». Se você quiser pular uma, diga com o código («pule a P4»).
- **Uma única parada aberta por livro.** Cada mensagem repete o livro, o código e o que se aprova.
- **Todo o andamento fica em `trabajos/<libro>/estado.md`**: tabela de fases com semáforo, decisões vigentes (no máximo 15 linhas) e um registro. É isso que permite retomar.
- **Nada inventado:** dados com fonte, nada de números de compradores, nada de depoimentos falsos. O que a capa promete (número de páginas, prompts, receitas) se conta no PDF final.
- **Uma única forma de gênero e um único registro** por livro.
- O que se rejeita não se apaga: vai para `trabajos/<libro>/descartados/`.

## O caminho

| Passo | 🛑 | O que se envia | Com quê |
|---|---|---|---|
| Brief | P0 | De 8 a 10 linhas: tema, para quem, promessa, tamanho, idioma, marca, para vender ou para dar; até 3 perguntas | `brief-angulo-oferta` Passo 1 |
| Pesquisa | P1 | O que existe sobre o tema (3 concorrentes, 3 livros reais, o que os leitores elogiam e criticam), 2 ou 3 nomes, o ângulo recomendado | `investigacion-y-contenido` Passo 1 e `brief-angulo-oferta` |
| Oferta e sumário | P2 | Sumário em 10 a 15 linhas, cada bônus numa linha, o modo (versão curta de teste ou livro completo), o preço se for vendido | `brief-angulo-oferta` Passos 4 e 5 |
| Conteúdo | P2B | O «megaprompt»: o que o livro vende e o que não, o que é proibido, o que é obrigatório, estrutura, como se escreve | `investigacion-y-contenido` Passo 3 |
| Texto | PILOTO | Um capítulo de amostra completo num PDF simples. Com o OK, o resto sem parar | O assistente escreve; subagentes por capítulo se for longo |
| Revisão | sem parada | «Revisei 12 capítulos: 0 palavras proibidas, 0 mudanças de registro, 3 dados conferidos com fonte» | Grep sobre os `.md` + o `traductor-nativo` se for outro idioma |
| Paleta e capa | P3 | Uma única imagem com 3 opções A, B, C e uma linha por opção; depois a capa escolhida com a sua miniatura (como se vê no celular) | Ferramenta de imagens; `tapas-y-mockups` |
| PDF | PDF | O PDF (se tiver menos de 50 MB) e uma folha com todas as páginas em miniatura | `herramientas/armar_pdf.md` (Markdown → HTML → PDF com o navegador) |
| Bônus | BÔNUS | O bônus 1 de amostra; com o OK, o resto | Mesmo método, mais curto |
| Página de vendas | L | Se for vendido: `landing-de-venta` | |
| Entrega | FINAL | Onde fica o arquivo final, como o cliente recebe, o link testado sem estar logado | `herramientas/entrega.md` |

## Como se escreve o texto

- **Um `.md` por capítulo** em `trabajos/<libro>/texto/`, com o megaprompt do lado. Cada página ou seção funciona sozinha; uma ideia por seção.
- **Registro:** o da ficha ou o do mercado (em português do Brasil, «você» do começo ao fim). Nunca misturado.
- **O que se confere, com fonte e data.** Ferramentas, aplicativos, planos e preços de terceiros mudam: confira no site oficial no dia em que escrever e anote a data. O que vence em meses não se ensina.
- **Nada de preços ou valores com moeda** dentro do livro (envelhecem), a não ser que o livro seja sobre isso.
- **Proibido:** o que o megaprompt proibir (em temas de saúde, dinheiro ou corpo: curas, números de quilos perdidos, prazos garantidos). **Obrigatório:** o aviso onde o megaprompt pedir.
- **Cada capítulo se confere contra o megaprompt** antes do PDF: Grep pelas palavras proibidas, pelo outro registro, pelos números prometidos.

## O PDF (sem designer)

1. Markdown → HTML com um CSS de livro (letra legível, 11 a 12 pontos, margens largas, títulos na paleta, caixas para prompts ou dicas).
2. HTML → PDF com o navegador em modo sem janela (`chrome --headless --print-to-pdf`), com a capa como primeira página sangrada.
3. Sumário com números de página e marcadores. Os números de página se colocam ao montar, nunca «gravados» numa imagem.
4. Conferir: que o PDF abre, que estão todos os capítulos, que o total de páginas e de prompts bate com o que a capa diz.

`herramientas/armar_pdf.md` tem o passo a passo e o CSS base para o assistente escrever o script na sua pasta (umas 60 linhas de Python com o que o seu computador já tem mais o navegador).

## Se for de presente (isca digital)

O mesmo caminho, mais curto: de 10 a 20 páginas, um único tema, um único resultado («a lista das 7 coisas para conferir antes de…»). P0, P2, PILOTO, P3, PDF, FINAL. Entrega: o link do PDF atrás de um formulário que pede o e-mail (a sua ferramenta de e-mail faz isso) ou direto pelo WhatsApp.

## Prazos para dizer antes

- Um guia de umas 60 páginas de texto, com capa e PDF: um dia de trabalho do assistente se as respostas vierem rápido.
- Com uma ilustração por página: 2 ou 3 dias e centenas de imagens (cada uma conferida em tamanho real).
- O gargalo é a espera nas paradas, não a produção: quadros curtos, uma decisão por mensagem.

## Retomar

«vamos continuar com [livro]» → leia o `estado.md`, coloque a tabela em dia e mande o quadro: o que está pronto, que parada está aberta, o que falta.
