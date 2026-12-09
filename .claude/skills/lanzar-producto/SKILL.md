---
name: lanzar-producto
description: A Skill mãe para lançar um produto ou serviço novo, do brief até a primeira venda que se repete; monta o checklist de 14 peças num estado.md e chama cada Skill filha em ordem, com três paradas próprias (arranque, saída para vender, primeira venda que se repete). Use quando disserem «lance X», «vamos começar um produto novo», «o que falta para X sair?», «o checklist de X», «como vai o lançamento?».
---

# Lançar um produto ou serviço

É uma Skill mãe: **não faz as peças, coloca as peças em ordem.** Cada peça é feita pela sua Skill filha, com as paradas dela. Esta segura o checklist, sabe o que vem depois e para quem, e tem três paradas próprias: LP0 (arranque), SAI (saída para vender) e W (a primeira venda que se repete).

## Passo 0 · Ler o que já existe

`trabajos/<producto>/` (pode ser um lançamento já começado), `contexto/`, `decisiones/registro.md`, produtos parecidos que você já vendeu. Uma linha: o que há e em que peça começa.

## Passo 1 · 🛑 LP0 · Arranque (até 3 perguntas com opções)

- **O que é:** um serviço, um produto físico, um digital (guia, curso), uma assinatura.
- **Marca:** a de sempre ou uma nova.
- **Mercado para começar:** um só (a sua cidade, o seu estado, o Brasil, outro idioma). Nunca «todos».
- **Modo:** versão mínima para testar (barata, rápida) ou versão completa. Recomendado: testar barato primeiro.
- **Custo de entrada** em dias e dinheiro, dito antes.

## Passo 2 · O checklist no `estado.md`

| # | Peça | Skill filha | Pronta quando |
|---|---|---|---|
| LP1 | Brief, potencial e formato | `brief-angulo-oferta` (P0 e o teste das 10 perguntas) | brief aprovado; veredito VAI |
| LP2 | Pesquisa e molde | `investigacion-y-contenido` Passo 1, `viralidad` se houver vídeo | de 3 a 5 referências do que vende, com que formato e que ângulo |
| LP3 | Nome e ângulo | `brief-angulo-oferta` P1 | decisão anotada |
| LP4 | Oferta e preço | `brief-angulo-oferta` P2 e 💲 | oferta com o total; preço na ficha |
| LP5 | Marca e redes (se for nova) | `contenido-organico` (bio, pelo menos 3 publicações) | um perfil que não esteja vazio quando as pessoas chegarem |
| LP6 | Conteúdo ou alcance do serviço | `investigacion-y-contenido` (megaprompt) ou o alcance por escrito | o que inclui e o que não inclui, por escrito |
| LP7 | Visual e capa ou imagem principal | `tapas-y-mockups` | estilo aprovado e peça principal |
| LP8 | O produto | `ebook-de-cero` se for digital; num serviço, o procedimento e os materiais | pronto para entregar ou prestar |
| LP9 | Bônus, mockups, «tudo o que você recebe» | `tapas-y-mockups` | imagens do pacote |
| LP10 | Prova social e formato de venda | uma página simples por padrão; `quiz-funnel` ou `video-de-venta-y-testimonios` se a área pedir | depoimentos reais ou a seção honesta sem eles |
| LP11 | Página de vendas | `landing-de-venta` + `evaluar-landing` (APROVADA) | publicada e conferida no celular |
| LP12 | Pagamento e entrega | a sua plataforma de pagamento ou loja, o checkout testado com uma compra real | de ponta a ponta: pagar, receber, o e-mail que chega |
| LP13 | Canal de tráfego | WhatsApp (`whatsapp`), redes (`contenido-organico`), anúncios (`guiones-y-copys` para as peças; quem sobe na plataforma é o dono) | pelo menos um canal funcionando no dia da saída |
| LP14 | Leitura e primeira venda que se repete | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | saída W ou «não validou» |

**Ordem e trabalho em paralelo:** de LP1 a LP4 em sequência (sem ângulo e oferta não há o que produzir). O LP13 começa quando há ângulo e imagem principal: as peças de tráfego se produzem enquanto se faz o produto e a página. LP5 antes do LP11. LP11 e LP12 juntos, os dois antes da saída.

Cada peça: 🟢 feita e conferida · 🟡 esperando o dono · 🔴 travada · ⚪ não começou · ⏸️ parada de propósito.

## Passo 3 · 🛑 SAI · Saída para vender (com ordem)

Tudo isto em 🟢 antes de gastar um único real para trazer gente:

- [ ] LP11: página avaliada (APROVADA) e publicada.
- [ ] LP12: uma compra ou pedido de teste real feito de ponta a ponta; o e-mail ou a mensagem de confirmação chega certo.
- [ ] LP13: o canal pronto (respostas do WhatsApp, 3 publicações, ou os anúncios escritos e revisados).
- [ ] O que a página, o anúncio e o checkout prometem está no produto.
- [ ] `clientes-privado/` com os arquivos de acompanhamento e cobranças prontos.

Com a ordem de saída, liga-se o canal. Uma linha em `decisiones/registro.md`.

## Passo 4 · Leitura

Todo dia, 10 minutos (Skill `manana` + `profit-y-caja`): quantos chegaram, quantos perguntaram, quantos compraram, quanto custou trazer cada um. Por canal e, se houver anúncios, por anúncio (gasto, vendas, custo por venda). **Números da fonte, nunca de memória.**

- Se as pessoas chegam e não perguntam: a página.
- Se perguntam e não compram: a oferta ou o preço.
- Se compram e reclamam: o produto ou a expectativa que a página criou.
- Se ninguém chega: o canal.

Muda-se uma única coisa de cada vez.

## Passo 5 · 🛑 W · A primeira venda que se repete

Critério: **4 vendas ou mais do mesmo canal ou anúncio, com um custo por venda menor que a margem que cada venda deixa** (`brief-angulo-oferta`, economia real). Isso quer dizer que algo funciona.

Com W:
1. Guarda-se o molde: que anúncio ou mensagem, que ângulo, que público, que página. É o seu vencedor e é o que se itera.
2. Escalar aos poucos: mais verba para o que funciona (20 % a cada 2 ou 3 dias enquanto continuar ganhando), nunca mudando três coisas de uma vez.
3. Só depois, o segundo mercado ou o segundo canal.

## Passo 6 · Se ainda não validou

Feche com a tabela por canal e o que se aprendeu. **Próximo passo, um de três, quem decide é o dono:** outro ângulo (`brief-angulo-oferta` Passo 3, ângulos abertos) · outro formato de venda · pausar. O que se pausa fica pausado. Quando chamar de «não validou»: quando o gasto total passar de 2 vezes a margem de uma venda sem vendas, ou depois de 7 dias sem sinal.

## O quadro («como vai X?»)

```
📦 [produto] · lançamento ([data])
🟢 LP1 a LP4 · brief, molde, ângulo e oferta
🟡 LP7 capa · esperando o seu OK na opção B
⚪ LP8 produto · começa com a capa
🟡 LP13 canal · respostas do WhatsApp prontas, 2 de 3 publicações
Próximo: o seu OK na capa
```
