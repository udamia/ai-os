---
name: contenido-organico
description: Monta as publicações do negócio nas redes (imagens para salvar, carrosséis, vídeos curtos, status do WhatsApp) e manda avaliar por quem não as fez, com uma régua fixa de 3 filtros e 5 critérios de 0 a 2; uma peça sai com 7 ou mais e nenhum 0. Use quando disserem «monte o conteúdo da semana», «um carrossel sobre X», «uma imagem para salvar», «passa na régua?», «dê nota a esta peça», «a publicação orgânica de hoje». Propõe; quem publica é o dono. Qualidade antes de frequência.
---

# Conteúdo orgânico com régua

«Não queremos fazer conteúdo só por fazer, e que fique ruim.» A cada semana se monta o que vai sair, e só passa o que chega na régua. Se não houver uma peça boa, naquele dia não se publica nada e o motivo é anotado.

## Como usar

- «monte o conteúdo da semana» → a grade de `plantillas/contenido-semanal.md` com os textos completos, em `trabajos/contenido/semana-<fecha>.md`.
- «um carrossel / uma imagem / um vídeo sobre X» → uma peça, com nota.
- «dê nota a esta peça» → a régua, pelo `auditor-de-contenido`.
- «como foi» → a medição (§6).

## Não se negocia

- Quem publica é o dono (ou a ferramenta de agendamento dele), com a peça e os textos prontos. Esta Skill não publica.
- As perguntas dos clientes viram ideia, nunca com o nome, o rosto ou a captura de tela de quem escreveu.
- Um único registro, o da ficha.
- Nunca o preço, a não ser que a ficha marque como «fixo» e o dono peça.
- Nada que a profissão proíba (orientação médica, jurídica ou financeira como se fosse uma consulta): o que se ensina leva o seu aviso quando precisa.
- O que já foi publicado não se refaz, não se sobe de novo e não se apaga.
- A régua nunca baixa para manter o ritmo.

## Antes de começar

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (com quem você fala).
- O que já funcionou: as suas próprias peças com mais salvamentos ou compartilhamentos (pergunte ao dono ou leia `trabajos/contenido/registro.csv`), as perguntas que se repetem no WhatsApp (sem nomes), um trabalho terminado mostrado com permissão.
- O relógio: a hora em que o seu público está on-line (no Instagram, Insights > Público). Se você não souber, entre 19h e 22h no seu horário.

## A semana, passo a passo

1. **Planejar:** 3 peças que ensinam ou mostram, 1 que vende com delicadeza (um serviço, com o botão «me mande uma mensagem»). Menos, se não houver material bom.
2. **Ideia com evidência:** cada peça sai de algo que aconteceu: uma pergunta repetida, um antes e depois, um erro que você vê muito, uma mudança do mês (preços, temporada, uma norma). Sem evidência, não há peça.
3. **Roteiro e texto** na voz da marca: texto da publicação, texto alternativo de cada imagem (para quem não consegue ver), até 5 hashtags do tema. Vídeos: o molde de `viralidad`, o roteiro de `guiones-y-copys`.
4. **Produzir:** imagens únicas e carrosséis com uma ferramenta de design simples (o seu assistente dá o texto de cada lâmina e a paleta de cores); fotos próprias antes das geradas; se gerar uma imagem, confira em tamanho real antes de usar.
5. **Auditar:** o `auditor-de-contenido` dá a nota com a régua de baixo, uma linha de motivo por critério. Quem fez nunca dá a nota.
6. **Propor:** o que passa, com a nota, o horário de publicação e os textos para colar. O que não passa é anotado com o motivo e não sai.
7. **Publicar:** o dono, no horário de publicação.

## A régua de qualidade

**Filtros (se um falhar, não sai, mesmo com 7 pontos):**
- **A · Original:** feita por nós para esta conta. Nada de outros do jeito que está (fotos de banco ou vídeos alheios), sem marca d'água, não repetida de outra conta.
- **B · As suas regras:** as de «Não se negocia»; o que foi feito com IA, avisado; temas de saúde, dinheiro e jurídicos com aviso; sem dados de clientes.
- **C · Sem atalhos:** nada de «comente X que eu te mando», «marque um amigo», sorteios (uma pergunta genuína pode). Um título que cumpre o que promete. Sem números inventados: o que se ensina, conferido. «Link na bio» só se a bio tiver link.

**Pontos, de 0 a 2:**
- **Gancho:** a primeira lâmina ou o primeiro segundo para o dedo e faz sentido sozinho. 0 se começa com logo ou apresentação.
- **Valor:** alguém do público salvaria ou mandaria para outra pessoa. 2 se ensina algo concreto que a conta não disse em 14 dias.
- **Evidência:** sai de algo que já funcionou. Próprio e recente, 2; de fora, 1; ideia solta, 0.
- **Encaixe:** fala com o público da ficha, com a cara da conta e um passo suave (seguir, salvar, mandar mensagem). 0 se for um anúncio disfarçado.
- **Acabamento:** nítido, sem erros de português, texto legível no celular, cortes de vídeo de até 2 s, áudio por igual.

**Sai com os 3 filtros e 7 ou mais, sem nenhum 0.** Com 7 ou 8, sai; com 9 ou 10, o formato é candidato a repetir.

## O auditor (prompt base para o subagente)

> Você é o auditor de conteúdo de [marca]. Você não fez esta peça. Com «A régua de qualidade» de `.claude/skills/contenido-organico/SKILL.md`: (1) diga se ela passa em cada filtro A, B e C, com o motivo numa linha; (2) dê nota de 0 a 2 para Gancho, Valor, Evidência, Encaixe e Acabamento, com uma linha cada; (3) total, veredito (sai / não sai) e o ajuste concreto que subiria a nota. Sem amaciar: se um critério é 0, é 0.

Saída: `peça · filtros A/B/C · G/V/Ev/En/Ac · total · veredito · ajuste`. Fica salva em `trabajos/contenido/registro.csv` (data, rede, formato, tema, nota, saiu sim/não, resultado em 72 h).

## Ritmo

- Até 1 peça por dia por conta. Começo: 3 por semana.
- Duas semanas para subir e duas para baixar: se em 2 semanas seguidas metade ou mais do que foi publicado passou a sua mediana, vá para diário; se em 2 semanas seguidas ficou abaixo, baixe para 2 por semana.
- **Recarga:** duas semanas sem nada que passe na régua → uma semana sem produzir: só olhar o que funciona (seu e de contas que você admira) e juntar material.

## O que vai em cada tipo

- **Imagem para salvar:** um mapa, uma lista, uma fórmula; 1080×1350; título em cima, de 5 a 7 itens, logo pequeno.
- **Carrossel:** de 5 a 10 lâminas 4:5; a primeira é o gancho, a última é o passo suave.
- **Vídeo curto:** de 15 a 45 s, o molde de `viralidad`, sempre com legendas.
- **Status do WhatsApp:** o formato mais barato e o que os seus clientes mais veem: a foto de um trabalho, uma pergunta frequente respondida, um horário especial.

## Medição

- Capturas das métricas em 24 h e em 72 h. A de 72 h decide.
- A sua régua é a mediana das suas peças do mês anterior, congelada no dia 1º.
- Fotos e carrosséis ganham se passam da mediana em 2 de 4: compartilhamentos por alcance, salvamentos por alcance, visitas ao perfil, seguidores ganhos. Vídeos, em 2 de 3: compartilhamentos, salvamentos, tempo médio assistido.
- Um formato que ganha 3 vezes vira molde próprio. Um que perde 3 vezes seguidas vai para o arquivo.
- Todo mês, com 10 peças ou mais, recalibre: se os 7 rendem como os 9, mude o peso do critério que não prevê.
