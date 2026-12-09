---
name: viralidad
description: Encontra vídeos virais de um tema, desmonta cada um (gancho de 0 a 2 segundos, estrutura, ritmo, texto na tela, som, final e por que estourou) e monta a réplica plano a plano com o seu próprio material, para publicar sem pagar. Use quando disserem «faça viralizar», «procure vídeos virais de X», «que formato está funcionando», «por que isto estourou», «desmonte este vídeo», «replique este viral», e antes de qualquer vídeo para redes. Depois mede o que foi publicado e o aprendido volta para a lista de padrões.
---

# Viralidade: radar, desmonte e réplica

**Um vídeo não viraliza pelo tema: viraliza porque faz as pessoas fazerem algo** (assistir até o fim, assistir de novo, salvar, mandar para alguém, comentar). Esta Skill encontra os que conseguiram isso no seu tema, desmonta para entender por quê e monta o seu com o mesmo molde e o seu material. O vídeo de outra pessoa nunca se copia: copia-se a estrutura.

## 1 · O pedido

| Pedem | Você faz |
|---|---|
| «procure vídeos virais de X», «que formato está funcionando» | Radar (§2), fichas (§3) e padrões (§4) |
| um link e «por que estourou», «desmonte» | Desmonte desse vídeo (§3) |
| «faça viralizar», «replique este» | Réplica plano a plano (§5) |
| «como foi o que publicamos» | Medição (§6) |
| qualquer vídeo novo para redes | Primeiro o molde: um viral com a sua ficha. Sem molde, não há produção |

Antes de começar, em `trabajos/virales/<fecha>-<tema>/00-pedido.md`: a conta onde vai sair, tema e idiomas (o seu mais o inglês; os formatos sem voz viajam), para quê (orgânico, anúncios), período (últimos 12 meses; o mais antigo é «clássico»: molde, não tendência).

## 2 · Radar: encontrar os virais

**A regra de ouro: ordenar por quantas vezes a mediana da conta o vídeo fez, não pelas visualizações.** Um vídeo com 400 mil visualizações numa conta que costuma fazer 20 mil (20 vezes) diz mais do que um com 2 milhões numa conta que sempre faz 2 milhões. É assim que aparecem os virais de quem ensina para a câmera, que ficam enterrados no ranking geral.

**O que conta como viral:** 10 vezes a mediana da conta ou mais, nos últimos 12 meses (de 5 a 10, «em alta»). Em nichos enormes o piso sobe para 1 milhão; em nichos pequenos vale a regra das 10 vezes.

**Como procurar sem programar:**
- **YouTube Shorts:** no buscador, o tema + «para iniciantes», «erros», «por que», «antes e depois», «pov»; filtre por «mais vistos» do ano. Depois entre em cada canal que aparecer duas vezes e olhe a aba de Shorts: ali se vê a mediana no olho e os que passaram muito dela.
- **Reels do Instagram:** as contas do tema que já apareceram no YouTube ou no TikTok (quase todo mundo publica nos três). No perfil, os reels com o ícone de mais visualizações.
- **TikTok:** procure o tema e filtre por «mais curtidos» do último mês; olhe os perfis.
- **As hashtags de técnica** funcionam melhor que as de país («#poda» mais que «#jardimsp»). Teste outros idiomas: os formatos sem voz viajam.
- **Se você tiver ferramentas:** `yt-dlp` baixa metadados e vídeos públicos (peça ao seu assistente para instalar e usar); nunca com a sua conta pessoal nem com login.

Durante o radar, nunca se comenta, se publica nem se baixa nada pela sua conta. O que se baixa vai para `ref/` e **é só para análise: nunca se sobe de novo**.

## 3 · Desmonte: a ficha de cada viral

1. Assista três vezes: uma direto, uma sem som, uma quadro a quadro nos primeiros 3 segundos.
2. Transcreva (`transcribir-video`) se tiver voz; se não, o texto se lê dos quadros.
3. A ficha, em `informe.md`, agrupada por formato:

```
### <n> · <conta> · «<título>»
- Link · plataforma · data · idioma · seguidores
- Visualizações · vezes a mediana · curtidas · comentários (salvamentos e compartilhamentos se aparecerem)
- Duração · número de planos (um a cada X s)
- Formato: <da lista de baixo>
- Gancho 0-2 s: o que se vê · texto na tela «…» · falado «…»
- Estrutura: 1 … (0-2 s) · 2 … · 3 … (com segundos)
- Texto na tela: título fixo, legendas (palavras por vez, cor, posição)
- Som: voz (quem, tom), música, som real
- Final: a recompensa e a chamada (pergunta, «comente X», seguir)
- Por que estourou: uma linha
- Eixos: que viés toca · que emoção · o que diz e como · o que transmite · que comportamento dispara (retenção, assistir de novo, salvar, compartilhar, comentar)
- Para replicar: estrutura, ritmo, tipo de gancho, som
- Para não replicar: o material dele, a música, o texto, nada que não seja verdade
```

**Formatos para classificar:** pessoa ensinando para a câmera · professor com história e moral · selfie com opinião · resposta a um comentário · narrador de curiosidades · detetive ou resgate · antes e depois · processo com revelação · passo a passo com etiquetas · mãos sem voz (ASMR) · loop curto · POV · timelapse · rodadas («iniciante vs. veterano») · lista ou top N · carrossel de truques · lâmina única com um dado · microdrama · tela dividida · tutorial de tela · notícia curiosa.

**Descartados (e diga por quê):** conteúdo feito com IA que mostra algo impossível como se fosse real, conteúdo que ensina algo que a sua área desaconselha, conteúdo fora do tema, memes.

## 4 · Padrões (lista viva)

Os que se repetem nos virais de quase qualquer tema. Cada um fica marcado «visto fora» até um seu confirmar.

- **O resultado no quadro 0:** mostra-se o pronto antes de explicar qualquer coisa; o vídeo é «como se chegou lá».
- **O motivo real de algo que todo mundo vê:** «por que os jardineiros japoneses fazem isto?».
- **90 % fazem errado:** com o erro à vista, sem zombar de ninguém.
- **Rodadas:** iniciante vs. especialista, 3 níveis, antes e depois em 3 etapas.
- **A seta vermelha no primeiro segundo:** apontando o detalhe que é preciso olhar.
- **O ofício bem feito mesmo sem ninguém olhando:** mãos, ferramenta, silêncio, satisfação.
- **Detetive com conserto:** algo está errado, a causa aparece, conserta-se na câmera.
- **Uma pergunta que o vídeo responde cedo** (não no final: as pessoas vão embora).
- **Uma frase feita para compartilhar:** termina com algo que alguém mandaria para outra pessoa («mande para a amiga que rega demais»).
- **O emocional com uma história ou um ofício reais funciona; um conceito solto, não.**
- **O feito com IA:** se é um personagem, diga (a etiqueta de IA da plataforma); realismo com detalhes imperfeitos; voz natural, nunca robótica.

O que quase nunca funciona: começar com logo ou apresentação, «pare de rolar», falar 10 segundos antes de mostrar algo, música alta sobre texto longo.

## 5 · Réplica plano a plano

1. **Escolha o molde** que tenha ficha, do mesmo formato e de preferência do mesmo tema. Diga qual e por quê.
2. **Tabela plano a plano:** segundo · o que se vê no molde · o que se vê no seu (com o seu material) · texto na tela · o que se diz · som. Mesma duração por plano, mesmo ritmo de corte.
3. **O seu material:** fotos e vídeos próprios, do seu trabalho, do seu local; capturas reais se você ensina algo na tela; imagens geradas só se estiverem claramente como ilustração e você avisar. Nada de imagens genéricas de banco: dá para perceber.
4. **Roteiro com `guiones-y-copys`** (um único registro, sem preço, nada inventado).
5. **Legendas** sempre (a maioria assiste sem som), acima do terço inferior, de 3 a 5 palavras por vez.
6. **Antes de publicar:** o `auditor-de-contenido` dá a nota com a régua de `contenido-organico`. Só sai se chegar.
7. Quem publica é o dono (ou a ferramenta de agendamento que ele usa), nunca esta Skill.

## 6 · Medir

- Em 24 h e em 72 h: visualizações, vezes a mediana da **sua** conta, % que assistiu até o fim, salvamentos, compartilhamentos, comentários. A de 72 h decide.
- **A régua é a sua própria mediana** do mês anterior, não os números do molde.
- O que chegou a 3 vezes a mediana vira molde próprio; o que ficou abaixo de 0,5 se anota com o motivo provável e não se repete igual.
- Cada medição volta para o §4: um padrão confirmado se marca ✅ com o dado.

## Regras

- Nunca subir de novo nem cortar o vídeo de outra pessoa. Copia-se o formato, nunca o material, a música com direitos ou o texto.
- Nada que ensine algo que a sua profissão desaconselha, e nada de promessas de saúde ou de dinheiro.
- Nada de nomes ou rostos de clientes sem permissão.
- O que foi gerado com IA, avisado.
