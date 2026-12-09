---
name: tapas-y-mockups
description: Capas de guias, bônus e produtos digitais, o mockup quadrado do produto ou do pacote, o infográfico «tudo o que você recebe» e a capa em outro idioma, feitos com uma ferramenta de imagens com IA a partir de um estilo aprovado, primeiro uma amostra e com uma folha numerada para aprovar. Use quando disserem «faça a capa», «o mockup do pacote», «refaça os mockups com o mesmo visual», «a imagem de tudo o que vem dentro», «traduza a capa para [idioma]».
---

# Capas e mockups

Uma capa vende antes de alguém ler uma linha. Esta Skill parte de um estilo aprovado e monta a partir dele a família inteira (bônus, pacote, infográfico, idiomas), com uma amostra primeiro e uma folha numerada para aprovar tudo junto.

## Passo 0 · Ler o que já existe

- O estilo aprovado: `trabajos/<producto>/marca/estilo.txt` (paleta, fontes, mockup, logo, o que é proibido). Se não existir, monte antes (abaixo, «O arquivo de estilo»).
- A capa principal, o logo real e, se for uma loja que já vende, os mockups no ar como referência.
- **Meça antes de pedir** se a imagem vai num lugar que já está montado: em que tamanho aparece, que paleta tem em volta, onde fica ao rolar no celular. Sem isso, você pede no escuro.

## O arquivo de estilo (uma vez por produto)

`marca/estilo.txt`: formato do mockup (quadrado 1:1 com o livro em pé, inteiro e com espaço em volta), paleta (3 cores com os seus códigos), fontes (uma para títulos, uma para texto), tratamento do logo (a imagem real anexada e descrita em palavras, porque a IA inventa letras se só vê a imagem), elemento visual recorrente, e o que é proibido: cartõezinhos brancos com ícones («cara de feito com IA»), «mais vendido», números, preços, logos de outras marcas, rostos reconhecíveis, marcas d'água, notas e cifrões se o tema for dinheiro.

Monta-se na parada P3 de `ebook-de-cero`: uma imagem com 3 opções A, B, C e uma linha por opção. Escolhe-se uma. **Toda imagem posterior parte desse arquivo**, mesmo que seja em outro chat ou em outro dia.

## Passo 1 · O pedido de cada peça

Cada pedido à ferramenta de imagens leva, nesta ordem:

1. **Formato:** «UMA única imagem quadrada 1:1», com o livro retangular em pé (A4), inteiro e com espaço em volta. Nunca uma colagem. «Não faça perguntas.»
2. **Família:** imagem de referência = a capa principal. «Faça OUTRO livro da MESMA coleção»: mesmo mockup, fontes, hierarquia, logo e lombada; mude a palavra grande, o subtítulo, a paleta e o elemento visual, **bem diferente** da principal.
3. **Textos exatos, letra por letra,** no idioma e no registro do mercado. O tema ou o destino é o elemento maior e se lê numa miniatura de celular.
4. **O logo real** como imagem e descrito em palavras.
5. **O que é proibido** do arquivo de estilo.

**Cada opção com base numa referência real** (uma capa que vende na sua área): pegue a estrutura e a mecânica, nunca a marca, o logo ou as imagens dela.

## Passo 2 · Primeiro uma amostra (🛑)

- Faça **uma** capa, confira e mande sozinha. Com o OK, o resto sem parar.
- Se não gostarem, refaça o desenho **dentro do estilo aprovado**, não mude de estilo.
- Se houver dúvidas de design, 3 opções numa única folha. Nunca menos de 3 quando pedirem para comparar.

## Passo 3 · Mockups do pacote e infográfico

- **Pacote:** as capas reais como imagens de referência. Se a ferramenta deformar ou inventar capas, o caminho seguro é pedir só a cena vazia (estúdio, mesa) e colar as capas reais com um script de imagens (PIL/Pillow). Fundo sóbrio; nada de neon.
- **«Tudo o que você recebe»:** quadrado, fundo claro; em cima «ISTO É TUDO O QUE VOCÊ RECEBE» (RECEBE enorme); o produto principal num pedestal; cartões numerados dos bônus com uma mini prévia; uma faixa de ícones embaixo. **O número da frente é o total do pacote**, contando os bônus. Nada de números inventados como «+2.500 clientes». Depoimentos só se forem reais ou estiverem marcados.

## Passo 4 · Capa em outro idioma

- Primeiro confira se já não está feita.
- **Passe a capa inteira para a ferramenta, com os textos exatos naquele idioma, e peça que faça no outro idioma.** Nada de remendos de texto por cima da imagem.
- Refaz-se por erros reais (palavra mal escrita, letras duplicadas, logo errado), **não por um acento**. O conserto: a capa gerada como referência e um pedido para corrigir só aquela palavra.
- Os detalhes locais se adaptam (uma ferramenta que não existe lá se troca pela que existe).

## Passo 5 · Revisão, letra por letra

- Cada peça em tamanho real: título, subtítulo, lombada, logo, reflexos (é ali que aparece texto fantasma).
- **Teste de miniatura a 384 px de largura:** o tema se lê primeiro; todo o texto se julga ali, não no monitor.
- **Resolução:** pelo menos o dobro da largura em que vai aparecer (os celulares são retina). Um cartão de produto que aparece a 300 px precisa de 600 px ou mais.
- Paleta dentro das famílias de cor do estilo; em áreas sérias, destaques de baixa saturação.
- Erros típicos: dedos a mais, texto deformado, letras inventadas no logo, capas inventadas no mockup, rostos reconhecíveis.
- **As capas nunca se remendam à mão:** se uma falhar, peça a capa inteira de novo. A única exceção: tirar o rodapé que a ferramenta às vezes acrescenta, pintando esse canto com o fundo.
- Nada incompleto se envia.

## Passo 6 · Folha e aprovação (🛑)

Uma folha numerada com todas as peças (um script de imagens monta em um minuto), com a referência do lado se for a mesma família. O dono responde com o número: «OK», «refaça a 3 e a 5».

## Passo 7 · Guardar e subir

- Aprovados: para `trabajos/<producto>/productos/` **com um nome que descreva** («mockup pacote.png», «bonus 2 - modelos.png»), nunca o nome que a ferramenta dá (entrega com o que foi feito). O rejeitado vai para `descartados/`.
- Subir numa loja que já vende: com ordem explícita, uma de cada vez, só a imagem (título, preço e arquivo não se mexem), e confira de fora que a nova aparece.

## Lista de conferência

- [ ] Parte do estilo aprovado; mesma família e diferente ao mesmo tempo.
- [ ] 1:1 com o livro em pé, inteiro e com espaço em volta.
- [ ] Textos exatos, no idioma e no registro do mercado.
- [ ] Tema ou destino como o elemento maior, legível a 384 px.
- [ ] Resolução 2× a largura em que aparece.
- [ ] Cada imagem aberta e olhada antes de dizer que está pronta.
- [ ] Logo real, sem letras inventadas.
- [ ] Sem preço, sem «mais vendido», sem números inventados, sem cartõezinhos de ícones, sem logos de outras marcas nem rostos reconhecíveis.
- [ ] Nenhuma capa remendada à mão.
- [ ] Infográfico com o total do pacote.
- [ ] Nome que descreva ao guardar.
