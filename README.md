# Seu Segundo Cérebro de IA

Uma pasta com tudo pronto para o Claude Code (ou o Codex) trabalhar como **assistente do seu negócio desde o primeiro dia**: sabe quem você é, o que vende, quanto cobra e como você fala; conhece a sua profissão; toda manhã diz o que você precisa fazer; deixa o seu WhatsApp respondendo com os seus preços; e monta a sua página de vendas em uma tarde.

Você não precisa saber programar. São 4 passos e uns 40 minutos na primeira vez.

---

## Passo 0 · O que você precisa (5 minutos)

- **Uma conta paga do Claude** (plano Pro ou superior). O Claude Code não funciona com a conta grátis.
- **O aplicativo do Claude no seu computador** (Windows ou Mac), que tem a aba **Code**. Se preferir o Codex (ChatGPT), também funciona: veja «Com o Codex» mais abaixo.
- **Python:** agora você não precisa. Quando uma Skill precisar (o aviso da manhã, a revisão antes de subir), o Claude avisa e ajuda você a instalar pelo python.org em 3 minutos.
- **GitHub:** opcional. O repositório é público e você pode baixar sem conta; a conta só serve se você quiser um backup do seu cérebro (no final desta página).

Quanto leva cada passo: Passo 1, de 5 a 10 minutos · Passo 2, 1 minuto · Passo 3, de 15 a 20 minutos · Passo 4, 5 minutos.


---

## Instalação em 4 passos

### 1 · Baixe a pasta e abra (de 5 a 10 minutos)

O Claude Code trabalha **dentro de uma pasta**: primeiro você escolhe a pasta e só depois conversa. Por isso este passo tem três partes.

**1a · Abra o Claude Code na sua pasta Documentos.** No aplicativo do Claude, aba **Code**, toque em «abrir pasta» (ou «escolher projeto») e escolha **Documentos**.

**1b · Cole esta mensagem:**

```
Baixe a branch «pt» do repositório https://github.com/udamia/ai-os (a versão em português do Brasil) numa pasta nova chamada mi-cerebro, aqui dentro de Documentos. Se eu não tiver o git instalado, baixe o zip da branch «pt» (https://github.com/udamia/ai-os/archive/refs/heads/pt.zip) e descompacte com esse nome. Quando terminar, me diga «pronto: agora feche e abra o Claude Code dentro de mi-cerebro» e não faça mais nada.
```

**1c · Feche e abra de novo dentro de `mi-cerebro`.** Esta é a parte importante: as Skills (`/empezar` e as outras 52) só existem quando o Claude Code está aberto **dentro** dessa pasta. Volte à aba Code, «abrir pasta», e escolha `Documentos > mi-cerebro`. Escreva:

```
/empezar
```

Se `/empezar` não aparecer, você está na pasta de cima: feche e abra de novo dentro de `mi-cerebro`.

**Sem git e sem colar nada:** abra o repositório no navegador, no canto de cima à esquerda troque de «main» para a branch **pt**, depois botão verde **Code > Download ZIP**, descompacte em `Documentos` e mude o nome da pasta para `mi-cerebro`. Depois, 1c.

📹 **Vídeo 1 · «Baixe a pasta e abra» (60 s).** Roteiro: *«Você abre o Claude, aba Code, escolhe Documentos. Cola a mensagem. O Claude baixa a pasta e diz “pronto”. Agora a parte importante: você fecha, abre de novo e escolhe mi-cerebro. Escreve /empezar. Se não aparecer, você está na pasta de cima: feche e entre de novo em mi-cerebro.»*

### 2 · Escolha a sua profissão (1 minuto)

O Claude mostra uma lista numerada (contador, advogado, médico, arquiteto, comerciante, ofícios, empreendedor… 18 no total) e pergunta qual é a mais parecida com a sua. Você diz o número. Com isso ele liga a Skill da sua profissão: o que você faz todo dia, as mensagens de sempre, os documentos e o que não se faz por lei.

📹 **Vídeo 2 · «A sua profissão» (30 s).** Roteiro: *«Ele mostra a lista. Você diz “o número 8, comerciante”. O Claude lê a Skill do comerciante e a partir daí pensa como o assistente de uma loja: preços, estoque, entregas, promoções.»*

### 3 · Conte sobre o seu negócio, uma vez só (de 15 a 20 minutos)

Umas 15 perguntas curtas, **uma de cada vez**: o seu nome, o que vende, os preços, o horário, como recebe, as perguntas que sempre fazem para você, como você escreve. Cada resposta fica salva na hora em `contexto/`. Se cansar, pare e continue depois com «vamos continuar com o empezar».

📹 **Vídeo 3 · «O seu negócio» (60 s).** Roteiro: *«Uma pergunta de cada vez. Você responde como se estivesse falando com alguém novo que começa a trabalhar com você. No final ele mostra a ficha completa: preços, horário, políticas, perguntas frequentes. Tudo num único arquivo, que ele depois usa para tudo.»*

### 4 · Pronto: já está funcionando (5 minutos)

Quando termina, o Claude mostra o **aviso da manhã** (o que você tem para receber, para quem escrever, o que vence; para isso ele instala o Python se você não tiver, guiando você), deixa as **respostas do WhatsApp** prontas com os seus preços para colar no WhatsApp Business e explica como pedir a sua **página de vendas** quando quiser. Feche, abra de novo dentro de `mi-cerebro` e escreva: **Como estamos?**

📹 **Vídeo 4 · «Já está funcionando» (60 s).** Roteiro: *«Você fecha e abre. “Como estamos?” e ele diz o que fazer hoje. “Faça um orçamento para a dona Maria para limpar a caixa-d'água” e ele monta com os seus preços. “Prepare as minhas respostas do WhatsApp” e ele deixa prontas. Nada sai sem o seu OK: você sempre olha antes.»*

**Com o Codex (ChatGPT):** abra o aplicativo do ChatGPT no seu computador, escolha **Codex** no menu e abra a pasta `mi-cerebro`. As Skills estão em `.agents/skills/`: peça «use a skill empezar» (ou `$empezar` no terminal).

---

## O que tem dentro

| Pasta ou arquivo | O que é | Você mexe… |
|---|---|---|
| `AGENTS.md` | **O manual do seu assistente.** Quem você é, como ele fala com você, o que ele nunca faz, onde está cada coisa. O Codex e o Claude Code leem este arquivo | O `empezar` preenche; depois, quando muda uma regra |
| `CLAUDE.md` | Diz ao Claude Code «leia o AGENTS.md», mais o que é só do Claude | Quase nunca |
| `contexto/` | As suas informações: a **ficha do negócio** (preços, horário, políticas, perguntas frequentes), quem você é, a sua voz, as suas prioridades | O `empezar` preenche; você, quando muda um preço |
| `profesiones/` | O índice das **18 Skills por profissão** | Você escolhe uma no `empezar` |
| `.claude/skills/` | **52 Skills** (métodos passo a passo): a configuração, o aviso da manhã, o WhatsApp, a página de vendas, 30 para o negócio e 18 por profissão | Escreva `/` e o nome, ou peça com as suas palavras |
| `.agents/skills/` | As mesmas Skills, para o Codex | Igual: andam juntas |
| `.claude/agents/` | **7 subagentes**: revisor de rascunhos, pesquisador, organizador de notas fiscais, revisor de regras, revisor da landing, auditor de conteúdo, tradutor nativo | «Use o revisor-de-landing com…» |
| `asistentes/` | **20 assistentes prontos** (e-mails, clientes, orçamentos, papelada, cardápio, viagens…) para usar aqui ou copiar num Projeto do ChatGPT, do Claude ou do Gemini | Escolha um e use |
| `agentes/` | **16 agentes** com o seu perfil e a sua instrução, para agendar (orçamentos sem resposta, consultas de amanhã, avaliações, vencimentos, o aviso de cada manhã…) | Escolha um e agende |
| `tareas-programadas/` | Modelos agendados para o Claude, o ChatGPT, o Gemini ou o Grok, e o aviso da manhã | Quando você quiser que algo rode sozinho |
| `plantillas/` | **Planilhas para o negócio andar sozinho:** orçamento, acompanhamento de clientes, cobranças e vencimentos, tarefas, caixa, reclamações, pendências, notas fiscais para o contador, avaliações, conteúdo da semana, ata de reunião, plano da semana | São copiadas para `clientes-privado/` ou `trabajos/` |
| `whatsapp/` | **O WhatsApp que responde** com os seus preços e o seu jeito de falar, em 3 níveis: respostas prontas (hoje), automação com Make/Zapier/n8n e a API oficial (uma tarde) e o bot que escreve com o Claude | `whatsapp/LEEME.md` |
| `landing/` | **A sua página de vendas em uma tarde:** o modelo, como preencher, como revisar e como publicar de graça | `landing/LEEME.md` |
| `telegram/` | Falar com o seu cérebro pelo celular e receber avisos | Quando quiser o aviso no celular |
| `apis/` | Testar uma chave de API (só se um programa seu precisar) | Quase nunca |
| `herramientas/` | `revisar_repo.py` (revisão antes de subir: nada de chaves, nada de dados pessoais fora do lugar), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py`, e os guias para montar um PDF e entregar um arquivo | O seu assistente roda |
| `referencias/` | As suas listas e documentos de referência, e `conectores.md`: o que conectar (Gmail, Agenda, Drive, Notion) e como usar tudo pelo celular | Quando você acrescenta algo |
| `decisiones/registro.md` | O que foi decidido e por quê. Só se acrescenta no final | Cada decisão importante |
| `memoria/lecciones.md` | As regras que saíram das suas correções | O seu assistente preenche, com o seu OK |
| `trabajos/` · `archivo/` | O que o seu assistente produz · O que é antigo (nada se apaga: se move) | Você lê |
| `clientes-privado/` | **Os dados dos seus clientes** (acompanhamento, cobranças, caixa, reclamações, pendências, tarefas). O `empezar` cria. **Não sobe para o GitHub** | O seu assistente, com o seu OK |
| `.gitignore` · `.claude/settings.json` | O que nunca sobe · O que o Claude Code não pode ler nem mostrar (as suas chaves) | Nunca apague |

---

## As Skills, pelo que fazem

**Começar e manter:** `empezar` · `manana` (o aviso de cada manhã) · `aprender` (as lições; `lecciones-del-dia` é o atalho) · `ordenar` (salvar e fazer backup) · `entrevistame` · `mejorar-una-tarea` (a tarefa da semana) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Clientes e dinheiro:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Vender:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Conteúdo e redes sociais:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Produtos digitais:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Por profissão:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

No Claude Code: `/` e o nome. No Codex: «use a skill X» ou `$X`. Ou peça com as suas palavras: se a Skill servir, ele usa sozinho.

---

## As regras que não se negociam (já estão no AGENTS.md)

1. O que ele envia, apaga, publica ou paga, você aprova. Um OK vale só para aquela coisa e aquela vez.
2. E-mails e mensagens para clientes ficam como rascunho.
3. **Nunca** chaves, senhas ou tokens nesta pasta. Elas vão num arquivo `.env` que não sobe (veja `.env.ejemplo`).
4. Os dados reais dos clientes vão em `clientes-privado/`, que também não sobe.
5. Os preços saem da ficha do negócio. O que não estiver lá: [perguntar]. Nunca inventado.
6. O que é antigo não se apaga: vai para `archivo/`.
7. Orientação médica, jurídica, contábil ou financeira: rascunhos e material; a decisão e a assinatura são suas.

---

## Pelo celular

Três jeitos (detalhes em `referencias/conectores.md`):

- **O aplicativo do Claude** (iOS e Android), aba **Code**: você vê e gerencia as suas sessões. Com o **Remote Control** (`/remote-control` no seu computador) você controla pelo celular a sessão que está rodando no computador, com os seus arquivos.
- **Telegram:** um bot que responde com o seu cérebro enquanto o computador está ligado (`telegram/LEEME.md`), e o aviso da manhã que chega mesmo que você não fale com ele.
- **WhatsApp:** não fala com o seu cérebro; é o seu WhatsApp que responde os seus clientes (`whatsapp/`).

---

## Backup no GitHub (opcional)

Se quiser o seu cérebro guardado: crie uma conta no GitHub, instale o **GitHub Desktop** e nele use **File > Add local repository** com a pasta `mi-cerebro`; depois **Publish repository** com **Private** marcado. A partir daí, toda vez que quiser salvar, a Skill `ordenar` faz isso (e antes roda a revisão):

```
python herramientas/revisar_repo.py
```

(No Mac, `python3`.) Tem que dizer **TUDO CERTO**. Se avisar de algo, quase sempre é uma chave colada onde não devia, dados de clientes fora de `clientes-privado/` ou um [colchete] sem preencher.

---

## Quando você quiser ir mais longe

O seu Segundo Cérebro já trabalha com os 4 passos. E tem mais à mão, para quando você quiser. Escreva:

```
/ver-opciones
```

Você vai ver cada possibilidade com para que serve, um exemplo e o que escrever. Elas também estão no arquivo **`opciones.html`** da sua pasta: abre com dois cliques.

| Para ter… | Escreva |
|---|---|
| A sua página de vendas, publicada | `/configurar-pagina` |
| O seu WhatsApp respondendo com os seus preços | `/configurar-whatsapp` |
| O seu assistente no Telegram, pelo celular | `/configurar-telegram` |
| O seu Instagram: você vê a publicação, diz que sim e ela sai | `/configurar-instagram` |
| Lembretes de pagamentos, ligações e vencimentos | `/configurar-recordatorios` |
| O seu e-mail e a sua agenda no aviso da manhã | `/configurar-correo` |
| Agentes que deixam o trabalho pronto para você | `/configurar-agentes` |
| Um assistente para cada assunto | `/configurar-asistentes` |
| O aplicativo do Claude do celular, conectado | `/configurar-celular` |
| Uma cópia privada da sua pasta | `/configurar-copia` |
| O seu livro ou guia à venda | `/configurar-producto` |
| O seu aplicativo da Meta, para WhatsApp e Instagram | `/configurar-meta` |
| Várias tarefas ao mesmo tempo, no VS Code | `/configurar-experto` |

O seu assistente vai junto com você, um passo de cada vez. No Codex, com `$`: `$configurar-telegram`.

**Para trazer a última versão da sua pasta**, diga a ele: «atualize o meu cérebro». As suas informações ficam como estão. Se o seu assistente não conhecer, cole isto:

```
Baixe https://raw.githubusercontent.com/udamia/ai-os/pt/herramientas/actualizar.py para a pasta herramientas do meu cérebro, rode python herramientas/actualizar.py, me conte o que traz e, com o meu OK, rode de novo com --hacer.
```

---

## Se algo não funcionar

| Se acontecer isto… | Tente assim |
|---|---|
| `/empezar` não aparece | Você está na pasta de cima. Feche e abra o Claude Code **dentro** de `mi-cerebro` (Passo 1c). Se ainda não aparecer, escreva «use a skill empezar» |
| O Claude não lê as minhas regras | A mesma coisa: abra dentro de `mi-cerebro`, não em Documentos |
| O `/` não mostra as minhas Skills | Cada uma tem que estar em `.claude/skills/<nome>/SKILL.md` com `name` igual ao da pasta. O `python herramientas/revisar_repo.py` mostra |
| O Codex não vê as Skills | `python herramientas/sincronizar_skills.py` copia para `.agents/skills/` |
| Diz que não encontra o `python` | Peça ao Claude: «instale o Python para mim e me explique o que é». Ou pelo python.org (no Windows, marque «Add python.exe to PATH»; no Mac, escreva `python3`) |
| O aviso da manhã diz «Falta: cobros.csv» | Copie os modelos para `clientes-privado/` com os nomes que ele mostra (o `empezar` faz isso, Passo 3) |
| O GitHub Desktop quer subir um `.env` ou `clientes-privado/` | Não suba. Confira se o `.gitignore` continua na pasta |
| Não sei o que o meu assistente fez | «Me diga o que você fez esta semana, numa tabela curta» |

Os aplicativos mudam muito: se um botão tiver outro nome, procure o mais parecido. A parte importante desta pasta (o manual, o seu contexto, os seus métodos) continua funcionando.

---

© UDAMIA · Licença de uso em `LICENCIA.md`.
