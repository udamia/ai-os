---
name: configurar-instagram
description: Conecta a conta profissional do Instagram pela API oficial da Meta e publica fotos, carrosséis e reels depois de mostrar como ficam, com o calendário da semana. Também ensina o caminho sem conectar nada, com o Meta Business Suite. Usa-se somente quando escrevem o comando /configurar-instagram (no Codex, $configurar-instagram). Mencionar o Instagram em uma conversa não ativa esta Skill.
disable-model-invocation: true
---

# O seu Instagram, com o seu assistente

No final, a pessoa diz «publique a foto do trabalho de hoje», vê como fica e, com o sim dela, sai na conta.

**Como você trabalha:** um passo por mensagem, esperando o «pronto» dela. Comece por `python instagram/publicar.py --revisar` (no Mac, `python3`): se já estiver conectada, vá direto a «Publicar».

Conte em uma linha cada caminho e siga com o que ela disser:
- **Com o Meta Business Suite:** você monta a publicação e ela sobe ou deixa com dia e hora. Poucos minutos.
- **Conectado:** você monta, mostra e, com o sim dela, publica. Meia hora ou pouco mais, uma vez só.

## Com o Meta Business Suite

1. No computador, que ela entre em https://business.facebook.com com a conta do Facebook ou do Instagram do negócio.
2. Você deixa as fotos e o texto em `trabajos/instagram/`, prontos para copiar (Skill `contenido-organico`).
3. **Planejador > Criar post**: escolhe o Instagram, sobe as fotos, cola o texto e escolhe **Publicar** ou **Programar** com dia e hora.

## Conectado

### Passo 1 · A conta dela
No Instagram: **Configurações > Tipo de conta e ferramentas > Mudar para conta profissional** (Empresa ou Criador, é grátis). E que a conta seja **pública**.

### Passo 2 · O aplicativo da Meta dela
Se não tiver, siga `/configurar-meta` com a parte do Instagram e volte. Para publicar na própria conta basta esse aplicativo, sem passar pela análise da Meta.

### Passo 3 · A chave
1. Em https://developers.facebook.com/apps, o aplicativo dela > **Instagram > API setup with Instagram login** > **Generate token** ao lado da conta > entra > aceita as permissões > copia a chave.
2. Rode `python instagram/publicar.py --abrir-llave`: abre uma janela, ela cola e aperta Enter. Fica guardada no computador, só para ela. A partir daí se renova sozinha cada vez que ela publica; se passar dois meses sem publicar, gera outra com este mesmo passo.
3. `python instagram/publicar.py --revisar` mostra o nome da conta.

Se a chave aparecer no chat, que ela gere outra: assim a que vale está somente com ela.

## Publicar (sempre nesta ordem)

1. Monte o texto com a Skill `contenido-organico`, com a voz da ficha, e guarde em `trabajos/instagram/texto.txt`.
2. As fotos: as dela primeiro. Verticais de 1080 × 1350 ou quadradas de 1080 × 1080. Se uma imagem ou um vídeo foi feito com IA, some `--ia`: o Instagram mostra isso na publicação.
3. `python instagram/publicar.py preparar <foto ou fotos ou vídeo> --texto trabajos/instagram/texto.txt`. Abre a prévia.
4. Pergunte: «Publico assim?». Se algo mudar, você corrige e prepara de novo.
5. **Só com um sim a essa prévia:** `python instagram/publicar.py publicar "<pasta>" --ok <código>`. Um sim vale para essa publicação. Se algo mudou depois, o programa pede para olhar outra vez.
6. Passe o link para ela. Na primeira vez, que abra o perfil em outro celular e veja publicada.

Para a primeira vez, `ensayar "<pasta>"` manda tudo para o Instagram e para logo antes de publicar.

## O calendário da semana

«Monte o conteúdo da semana»: a Skill `contenido-organico` preenche `plantillas/contenido-semanal.md` em `trabajos/contenido/`. Todo dia, o aviso da manhã pode trazer a peça do dia: você mostra e, com o sim dela, sai. O que foi publicado fica em `trabajos/instagram/registro.csv`.

## Mensagens e comentários

As respostas quem monta é a Skill `comentarios-y-dms`. Para o Instagram e o Messenger responderem sozinhos a uma primeira mensagem: **Meta Business Suite > Caixa de Entrada > Automações** (guia oficial: https://www.facebook.com/business/help/318238182723007).

Guia oficial de publicação: https://developers.facebook.com/documentation/instagram-platform/content-publishing
