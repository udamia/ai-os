# A sua página de vendas, feita com IA em uma tarde

Uma página única que explica o que você faz, para quem, por que confiar em você e como entrar em contato. Sem programar: o seu assistente preenche a partir da ficha do negócio, você olha no celular e publica de graça arrastando uma pasta.

## O que tem aqui

| Arquivo | O que é |
|---|---|
| `plantilla.html` | A página vazia, com a estrutura de vendas que funciona: promessa, dor, solução, prova, oferta, garantia, botão. O assistente substitui os `{{campos}}` |
| `publicar.md` | Como subir de graça, passo a passo, com três opções |
| `../herramientas/revisar_landing.py` | A revisão antes de publicar: que nenhum campo fique sem preencher, que os botões levem a algum lugar, que o link do WhatsApp esteja bem escrito |

## Os 4 passos

### 1 · Peça (10 minutos)

No seu assistente: **«Monte a minha página de vendas»** (Skill `landing-de-venta`). Ele vai fazer 5 perguntas (com quem você fala, que problema você resolve, o serviço principal que quer vender, que provas você tem, que garantia você dá) e vai escrever a página em `trabajos/landing/index.html` com os seus dados da ficha do negócio.

### 2 · Olhe no celular (10 minutos)

O assistente deixa capturas de tela de cada seção. Se quiser ver «de verdade»: abra `trabajos/landing/index.html` com dois cliques no seu computador, ou publique como rascunho (o passo 4 com o Netlify Drop leva 1 minuto) e abra pelo celular. Quase todos os seus clientes vão ver no celular: avalie ali.

Diga o que mudar pelo número do bloco: «B2 mais curto», «B5 tire o segundo depoimento». Repita até gostar.

### 3 · Que alguém que não escreveu revise (5 minutos)

«Passe o revisor na landing» → o subagente `revisor-de-landing` roda `herramientas/revisar_landing.py` e olha com critério: promessa clara, nada inventado, um único botão de ação, preços só da ficha do negócio. Devolve APROVADA ou REPROVADA com a lista. Só se publica com APROVADA.

### 4 · Publique de graça (10 minutos)

`publicar.md`. O mais fácil: **Netlify Drop**, você arrasta a pasta e tem um endereço público com cadeado (https) em um minuto. Depois, se quiser, o seu próprio domínio.

## O que a página tem e o que não tem

**Tem:** um título que promete algo concreto, o problema que você resolve com as palavras dos seus clientes, como você resolve em 3 passos, provas (depoimentos reais com permissão, trabalhos feitos, anos, número de clientes se for real), a oferta (o que inclui, preço a partir de ou «orçamento sem compromisso»), a garantia ou o compromisso, perguntas frequentes da sua ficha e **um botão para o seu WhatsApp** repetido em cima, no meio e no final.

**Não tem:** contadores falsos, «restam só 3 vagas», depoimentos inventados, logos de veículos em que você nunca apareceu, preços que não estão na ficha, promessas de resultados que você não pode cumprir. Se você ainda não tiver depoimentos, a seção diz «O que dizem as pessoas que já trabalharam comigo» com espaço para os três primeiros, e fica escondida enquanto isso.

## Os vídeos de cada passo (gravados depois)

- 📹 **«Peça a sua página»** (45 s): a conversa com o assistente, as 5 perguntas, o arquivo que aparece. *[espaço reservado]*
- 📹 **«Olhe e corrija por blocos»** (45 s): abrir o HTML, a visão no celular, «B3 mais curto». *[espaço reservado]*
- 📹 **«Publique em um minuto»** (60 s): Netlify Drop, arrastar a pasta, o link, testar no celular. *[espaço reservado]*
- 📹 **«O seu próprio domínio»** (60 s): comprar o domínio, os dois registros DNS, esperar. *[espaço reservado]*

## Quando já estiver funcionando

- Cada mudança: «troque o preço de X na landing» → o assistente edita o HTML, passa o revisor e diz para você arrastar a pasta de novo (ou faz sozinho se você usar o GitHub Pages com o repositório).
- Para saber se funciona: quantas pessoas escreveram no seu WhatsApp dizendo «vi a sua página». Anote em `clientes-privado/seguimiento.csv` com a observação «landing». Depois de um mês, pergunte «quantos vieram pela página?».
- Anúncios: uma página assim é o que você precisa antes de pagar publicidade. Antes de anunciar, peça ao assistente «revise a landing para anúncios» (Skill `evaluar-landing`): ela confere o que as plataformas de anúncios rejeitam.
