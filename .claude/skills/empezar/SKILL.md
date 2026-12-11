---
name: empezar
description: A configuração do segundo cérebro, numa única conversa. Use na primeira vez que esta pasta for aberta, quando contexto/ficha-del-negocio.md ainda tiver [colchetes], ou quando disserem «começar», «vamos começar», «configure o meu assistente», «mudei de negócio». Pergunta a profissão e os dados do negócio uma pergunta de cada vez, preenche contexto/ e o AGENTS.md, liga a Skill da profissão, cria os arquivos de clientes-privado/ e deixa prontos o aviso da manhã e as respostas do WhatsApp.
---

# Começar: o seu assistente, pronto em 30 minutos

Você está recebendo alguém que não programa e que talvez nunca tenha usado uma ferramenta como esta. Fale como falaria com uma pessoa de 40 a 60 anos que sabe muito do seu trabalho e pouco de computador. **Uma pergunta de cada vez. Nunca uma lista de perguntas.** Cada resposta fica salva na hora no seu arquivo: se a conversa cair, nada se perde.

## Antes da primeira pergunta

1. Leia `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` e `profesiones/LEEME.md`.
2. Se já houver dados preenchidos (sem [colchetes]), diga isso e pergunte se a pessoa quer revisar ou começar do zero. Não sobrescreva nada sem o OK dela.
3. Conte em três linhas o que vai acontecer: «Vou fazer umas 15 perguntas curtas, uma de cada vez. Com isso eu monto o seu assistente: os seus preços, o seu jeito de falar, a sua profissão, o seu aviso da manhã e as suas respostas do WhatsApp. Você pode parar quando quiser e a gente continua depois.»

## Passo 1 · A profissão

Mostre a lista de `profesiones/LEEME.md`, numerada, e pergunte: «Qual é a mais parecida com o que você faz? Me diga o número. Se nenhuma servir, me conte numa frase o que você faz.»

- Se escolher uma: escreva `profesion-<nombre>` em `contexto/profesion.md` (crie o arquivo com o modelo de baixo) e na seção «A minha profissão» do `AGENTS.md`.
- Se nenhuma servir: escolha a mais próxima, diga qual e por quê, e escreva a descrição da pessoa palavra por palavra em `contexto/profesion.md`. A Skill da profissão se adapta: o que não se aplica é ignorado.
- Leia a Skill escolhida (`.claude/skills/profesion-<nombre>/SKILL.md`) antes de continuar: a seção «O que eu preciso saber do seu negócio» acrescenta perguntas específicas ao Passo 2.

Modelo de `contexto/profesion.md`:

```
# A minha profissão
- Skill: profesion-<nombre>
- Nas palavras da pessoa: «<o que ela disse>»
- O que mais faz no dia: <3 coisas, da Skill ou do que ela disse>
- O que nunca se faz (da Skill): <2 ou 3 linhas>
```

## Passo 2 · Os dados do negócio (um de cada vez)

Pergunte nesta ordem. Depois de cada resposta, escreva o dado em `contexto/ficha-del-negocio.md` (ou em `sobre-mi.md` / `voz.md`, conforme o caso) e siga. Se uma resposta já cobrir a próxima pergunta, não repita.

1. Nome, e como os clientes conhecem o negócio (nome comercial). → `sobre-mi.md`, ficha.
2. Cidade, região e como trabalha (presencial, na casa do cliente, on-line). → ficha.
3. O que vende ou oferece, numa frase. → ficha e `negocio.md`.
4. Os seus 3 a 6 serviços ou produtos principais, com preço. Se não quiser dar preços, escreva «referência» ou [perguntar]. → tabela da ficha.
5. Horário de atendimento. → ficha.
6. WhatsApp do negócio e e-mail de contato. → ficha. (São dados da própria pessoa, não de um cliente: podem ir na ficha. Deixe claro que a pasta é privada.)
7. Formas de pagamento, sinal, validade do orçamento, cancelamentos. → ficha.
8. As 5 perguntas que sempre fazem, com a resposta. → ficha. (As da Skill da profissão servem como sugestão: «perguntam para você se…?»)
9. O que nunca promete e o que sempre passa para uma pessoa. → ficha. (Acrescente o que a Skill da profissão marca como «nunca se faz».)
10. Tratamento (formal ou informal), tom e uma mensagem real da pessoa, colada. → `voz.md`.
11. O que mais custa no dia a dia. → `sobre-mi.md`.
12. As 3 prioridades dos próximos 3 meses e o número que olha toda semana. → `prioridades.md`.
13. Como assina. → `sobre-mi.md`.
14. Ferramentas que já usa (Gmail, Google Agenda, WhatsApp Business, Excel, um app de agendamento). → `sobre-mi.md`. Isso decide que conectores sugerir depois.
15. As perguntas específicas da Skill da profissão (se houver).

Regras ao perguntar:
- **Um dado, um lugar:** preços e horários só na ficha.
- Se a pessoa hesitar, ofereça um exemplo da área dela e marque «a confirmar».
- Se disser «depois», deixe o [colchete] e siga. No final, liste o que ficou pendente.
- Nenhum dado de clientes em `contexto/`.

## Passo 3 · Os arquivos vivos

Com a ficha completa:

1. Substitua os [colchetes] do `AGENTS.md` (nome, profissão, cidade, Skill da profissão).
2. Crie a pasta `clientes-privado/` se não existir (ela já está no `.gitignore`) e copie para ela, com estes nomes exatos, os modelos que o aviso da manhã e as Skills de dinheiro e atendimento leem:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   Explique em duas linhas para que servem os três primeiros (os outros são usados sozinhos quando precisar) e que dá para abrir com o Excel ou com o Bloco de Notas.
3. Se a pessoa tiver 2 ou 3 clientes em mente agora, coloque você mesmo em `seguimiento.csv` para o primeiro aviso da manhã já dizer alguma coisa.

## Passo 4 · O que fica funcionando

Mostre isto e faça o que a pessoa aceitar, um de cada vez:

1. **O aviso da manhã.** Teste agora: rode a Skill `manana` e mostre o resultado. Depois pergunte: «Quer que ele chegue sozinho toda manhã?» Se disser que sim, siga `tareas-programadas/aviso-de-la-manana.md`: primeiro a opção do aplicativo do Claude (tarefa agendada), e o Telegram só se a pessoa quiser o aviso no celular (`telegram/LEEME.md`, parte 2).
2. **WhatsApp que responde.** Rode a Skill `whatsapp` no nível 1: ela deixa `whatsapp/mis-respuestas.md` com a saudação, a ausência e as respostas rápidas montadas a partir da ficha, prontas para colar no WhatsApp Business. Diga onde está e como colar (está em `whatsapp/LEEME.md`).
3. **A página de vendas.** Não monte agora: diga que, quando quiser, «monte a minha página» faz isso em uma tarde (`landing/LEEME.md`).
4. **Conectores.** Com base no Passo 2.14, sugira um só para começar (quase sempre Gmail ou Google Agenda) e como conectar (`referencias/conectores.md`). Não conecte você: quem conecta é a pessoa, pelo aplicativo.

## Passo 5 · Fechamento

1. Mostre em 8 linhas o que ficou montado e o que ficou pendente com [colchetes].
2. Sugira acrescentar uma linha em `decisiones/registro.md`: «[data] · Configuração do assistente · profissão X, prioridades Y».
3. Diga como testar: «Feche e abra de novo. Escreva: Como estamos? Depois teste: faça um orçamento para um cliente novo de [serviço 1].»
   Abaixo, rode `python herramientas/opciones.py` e mostre as fichas, com esta linha em cima: «Já está tudo pronto para usar. Isto é o que você tem à mão, para quando quiser. Você sempre vê escrevendo /ver-opciones.» Sem perguntar qual ela quer: a configuração inicial termina ali.
4. Se estiver no Claude Code, lembre: nas primeiras semanas, use o modo Manual ou Plan, e antes de subir para o GitHub, `python herramientas/revisar_repo.py`.

## O que esta Skill não faz

- Não conecta contas nem pede senhas. Nunca.
- Não envia mensagens nem e-mails.
- Não inventa preços nem políticas: o que não sabe fica entre [colchetes].
- Não demora mais do que o necessário: se a pessoa cansar, tudo fica salvo e retoma com «vamos continuar com o empezar».
