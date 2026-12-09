---
name: guiones-y-copys
description: Escreve roteiros de vídeos curtos (anúncios, reels) em trechos de até 10 segundos e os textos do anúncio (texto principal, título, descrição), a partir de um ângulo validado e com a voz do cliente. Use quando disserem «escreva o roteiro», «faça o copy», «o texto do anúncio», «5 copies para X», «ganchos novos», «passe este roteiro para [registro ou idioma]», «revise este roteiro». Deixa tudo em trabajos/ e nunca coloca o preço no vídeo.
---

# Roteiros e copy

Um vídeo que vende é curto, fala como as pessoas falam e conta a transformação. Esta Skill escreve o roteiro em trechos, o texto na tela e o copy do anúncio. O ângulo não se inventa aqui: vem do `brief-angulo-oferta` (ou do anúncio que já vende para você).

## O que entra

| Código | Pedido | Saída |
|---|---|---|
| G1 | Os roteiros de um lote (de 3 a 5 vídeos) | `trabajos/<producto>/guiones.md`, uma tabela por vídeo |
| G2 | O copy do anúncio para as peças novas | texto, título e descrição, prontos para colar |
| G3 | Passar um roteiro ou copy para outro registro ou idioma | a versão nova, revisada pelo `traductor-nativo` |
| G4 | Revisar um roteiro escrito por outra pessoa | a lista de conferência com o que falha |

## Não se negocia

1. **Cada produto copia o seu próprio vencedor.** Se você já tem um vídeo que vendeu, a estrutura dele é o molde; não um genérico. «Não escute a mim: escute o que vende.»
2. **Ângulo e formato validados**, sem repetir entre os vídeos de um lote. Mudar só o gancho não é um vídeo novo.
3. **Sem preço** na voz, no texto na tela nem no copy do anúncio. O preço fica na página.
4. **Chamada exata no final e nada depois:** «Toque no botão abaixo para [o que acontece]». Se sobrar tempo, a IA de vídeo preenche com frases dela: o roteiro termina ali.
5. **Um único registro por peça** (em português do Brasil, «você» do começo ao fim). Nunca misturado.
6. **Nada inventado:** nem números de ganhos, nem contagens regressivas, nem «milhares de pessoas» se não for verdade. O que o roteiro citar (uma função, uma página, um resultado) tem que existir no produto.
7. **Não afirme a situação de quem assiste** («você, que está endividado»): as plataformas rejeitam. A dor se conta em geral, na terceira pessoa ou na primeira pessoa do personagem.
8. **Tom positivo:** «fazer cada real render», nunca insultos nem humilhação.

## G1 · O roteiro em trechos

### Passo 1 · Ler o molde

- O vídeo vencedor do produto (transcrição com `transcribir-video`, quadros-chave) ou, se não houver, os 3 vencedores da concorrência que anunciam há mais tempo.
- O brief e a voz do cliente (`brief-angulo-oferta`): o gancho e a objeção saem de uma frase [V] quase literal.
- O produto: tudo o que se cita se confere.

### Passo 2 · As medidas

- **Trechos de até 10 segundos** (o que as IAs de vídeo geram por tomada): **de 20 a 23 palavras por trecho** em português do Brasil falado com naturalidade; em espanhol, de 28 a 31; em inglês, uns 25 a 28. Com menos, a IA completa; com mais, fala atropelado.
- Total: de 60 a 80 palavras em português (de 90 a 120 em espanhol) em 25 a 35 segundos. Um vídeo de 10 segundos também pode vender.
- **Números por extenso no que se fala** («sessenta e dois anos») e em algarismos no texto na tela.
- **Frases inteiras por trecho:** corte onde uma pessoa faria uma pausa, não a cada 5 palavras.

### Passo 3 · A estrutura (se não houver um molde próprio)

As cinco que mais se repetem nos vídeos que vendem, para dar nome à linha do lote:

| Molde | Estrutura |
|---|---|
| **Depoimento com profissão** | «Sou X, [profissão]» → recomendação → 2 ou 3 tarefas concretas que resolveu → objeção («gente como eu, que não é de computador») → facilidade → chamada |
| **Contraste injusto** | Duas pessoas, mesmo problema, uma leva a tarde inteira e a outra 10 minutos → o que a segunda usa → chamada |
| **Crença que trava** | «Eu achava que isto não era para mim» → o dia em que testou → resultado → chamada |
| **Erro caro** | O que acontece quando se faz errado (em geral) → não foi culpa sua → como evitar → chamada |
| **Valor primeiro** | Uma dica útil completa em 15 s → «esta é uma das 40 coisas que vêm em…» → chamada |

Três coisas costumam aparecer nos vídeos que vendem: a objeção de capacidade removida («sem saber nada, só seguindo os passos»), a transformação e o método (não a lista de funções), e uma voz em primeira pessoa ou falando direto com quem assiste, nunca corporativa («na nossa empresa oferecemos…» não funciona).

### Passo 4 · Escrever

A tabela de cada vídeo:

```
## <PRODUTO · ângulo · formato · registro>
Ângulo: <uma linha> · Vem de: <vencedor próprio / concorrência / voz do cliente> · Voz: <idade, sexo, tom, sotaque>

| Trecho | Duração | Diz (texto exato) | Palavras | Texto na tela | O que se vê |
|---|---|---|---|---|---|
| T1 gancho | 10 s | ... | 22 | ... | pessoa, selfie |
| T2 | 10 s | ... | 21 | ... | produto + pessoa pequena |
| T3 fechamento | 10 s | ... Toque no botão abaixo para baixar. | 20 | TOQUE NO BOTÃO ABAIXO 👇 | pessoa |

Citado do produto: <o quê> → <onde está>
```

- **O gancho (0 a 3 s)** para o dedo: uma frase [V] da voz do cliente, uma afirmação concreta, um contraste visível. Nada de logo nem apresentação nos primeiros 3 segundos.
- **A coluna «Texto na tela» leva só o texto literal que vai aparecer.** O tamanho ou o destaque vão em «O que se vê» (se você escrever «ENORME» para indicar tamanho, a IA desenha a palavra).
- **Você saiu do seu mercado** se aparecem palavras como «empreendedor», «escalar», «liberdade financeira» num produto cujo público não fala assim.
- A mesma descrição de voz e de pessoa em todos os trechos do mesmo vídeo.

### Passo 5 · Conferir antes de entregar

A lista de conferência da seção final, uma por vídeo. O que não deu para escrever se diz com o motivo; não se perde em silêncio.

## G2 · O copy do anúncio

- **Primeiro veja que copy vende hoje** para esse produto. Se houver, parta dele (releia contra a oferta de hoje). Se não, a fórmula:
  - Primeira linha: o nome do produto como uma ordem + um benefício, antes do «ver mais». Nada morno nem perguntas do tipo «você quer…?».
  - O problema contado em geral (a tarde que escapa, o dinheiro que outro leva), nunca afirmando algo sobre a pessoa.
  - A solução com o que inclui de verdade: lista com ✅, os presentes, o total.
  - A linha de confiança: «💳 Pagamento único · ⚡ Acesso imediato · 🛡️ Garantia de 7 dias» (adaptada à sua oferta real).
  - Fechamento: «👉 Toque no botão abaixo para…».
- Título: até 40 caracteres. Texto principal: o gancho dentro dos primeiros 125.
- **Atenção:** sem preço; sem `**` (as plataformas não formatam); urgência só se for real; prova social só com um número real; nada de tiques de IA («Não é X, é Y», «O resultado?», «para outro nível»); as variantes de um lote não começam igual.
- **O link do anúncio** é a página de vendas, não o download.

## G3 · Para outro registro ou idioma

- Do português do Brasil para o de Portugal: o tratamento e as palavras mudam (celular → telemóvel, tela → ecrã, baixar → descarregar); não basta trocar a ortografia.
- Em espanhol, do voseo ao tuteo neutro: tenés → tienes, tocá → toca, tené → ten, vení → ven. «Cada peso» → «hasta el último centavo».
- Se já existir uma versão nesse registro, ela é usada palavra por palavra.
- O espanhol da Espanha usa tú, «pulsa», «ordenador»; o espanhol neutro é o latino-americano sem gírias locais.
- O que não é texto também se adapta: moedas, nomes, cidades, ferramentas que as pessoas usam lá.
- O `traductor-nativo` revisa; o gênero de palavras como «guia» ou «curso» se mantém coerente em todo o vídeo quando o idioma tem gênero.

| Idioma | Tratamento | Chamada falada |
|---|---|---|
| Português (BR) | você | Toque no botão abaixo para baixar. |
| Argentina | vos | Tocá el botón de abajo para descargarla. |
| Espanhol neutro | tú sem gírias | Toca el botón de abajo para descargarla. |
| Espanha | tú | Pulsa el botón de abajo para descargarla. |
| Inglês | you | Tap the button below to download it. |

## Lista de conferência (marcada por vídeo)

- [ ] Ângulo com a sua fonte; nenhum repete outro do lote.
- [ ] Estrutura do vencedor do produto (ou um dos 5 moldes, dizendo qual).
- [ ] De 20 a 23 palavras por trecho de 10 s em português (de 28 a 31 em espanhol); números por extenso.
- [ ] Gancho em 3 s, de uma frase real do cliente; sem logo no começo.
- [ ] Objeção de capacidade removida; transformação e método; voz nunca corporativa.
- [ ] Cada promessa existe no produto. Nada inventado.
- [ ] Texto na tela com o texto literal; chamada exata no final e nada depois.
- [ ] Sem preço, sem «pagamento único» nem «acesso imediato» no vídeo (sim no copy do anúncio).
- [ ] Um único registro. Nada que afirme a situação de quem assiste.
- [ ] Copy: nome + benefício na primeira linha, sem preço, sem `**`, link para a página.
