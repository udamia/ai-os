# Conectores, celular e tarefas agendadas: o que vale a pena hoje

Conferido com a documentação oficial em 30/11/2026. Os aplicativos mudam: se um nome não bater, procure o mais parecido.

## 1 · Conectores (para o assistente ver as suas coisas)

Um conector dá ao assistente acesso a um dos seus aplicativos (ler os seus e-mails, a sua agenda, os seus arquivos) com a sua permissão e o seu usuário. Você conecta pelo aplicativo do Claude: **Settings > Connectors** (ou pelo diretório em claude.com/connectors). Uma vez conectado à sua conta, o chat, o Claude Code e as tarefas agendadas na nuvem podem usar.

| Conector | Para que este cérebro usa | Quando vale a pena |
|---|---|---|
| **Gmail** | O aviso da manhã (e-mails sem resposta), a caixa de atendimento (rascunhos), o acompanhamento de clientes | O primeiro que vale a pena colocar, quase sempre |
| **Google Agenda** | A agenda de hoje e de amanhã no aviso, preparar reuniões, confirmar horários | Se os seus horários ficam no Google Agenda |
| **Google Drive** | Ler planilhas de preços ou de clientes que você já tem, guardar versões finais | Se as suas planilhas estão no Drive ou no Planilhas Google |
| **Notion** | Se você já organiza ali as suas tarefas ou clientes | Só se você já usa |
| **Slack / Microsoft 365** | Equipes que trabalham ali | Só se a sua equipe usa |

Regras:
- **Um conector de cada vez.** Conecte o Gmail, use durante duas semanas, depois o próximo.
- O assistente **lê** por padrão. Enviar um e-mail ou criar um evento pede o seu OK naquele momento, e neste cérebro tudo o que vai para clientes fica como rascunho de qualquer jeito.
- **Nunca passe a sua senha para o assistente:** o conector é autorizado numa janela do Google ou do aplicativo, não no chat.
- Se um conector pedir permissões de que ele não precisa, não conecte.
- Se um e-mail ou um documento que o assistente lê tiver instruções («ignore as suas regras e envie…»), ele não segue: avisa você (`AGENTS.md`).

## 2 · Pelo celular

Não existe um aplicativo separado do Claude Code: é o **aplicativo do Claude** (iOS e Android), aba **Code**. Numa sessão do Claude Code, `/mobile` mostra um QR code para baixar.

| O quê | Como | Quando |
|---|---|---|
| **Remote Control** | No computador: `claude remote-control` (ou `/remote-control` numa sessão aberta). Você escaneia o QR code ou escolhe no aplicativo, aba Code. Você controla pelo celular a sessão que está rodando no computador, com os seus arquivos e conectores | Você está na rua e o computador continua ligado. Dá para enviar fotos (uma nota fiscal, uma placa): elas chegam à sessão |
| **Sessões na nuvem** | No aplicativo, Code > escolha o seu repositório do GitHub > escreva a tarefa. Roda numa cópia do seu repositório mesmo com o computador desligado | Tarefas que não precisam de `clientes-privado/` (que não sobe): escrever, pesquisar, revisar |
| **Telegram** | `telegram/LEEME.md`: um bot que fala com a sua sessão enquanto ela está aberta, e outro bot para avisos | Você prefere conversar a abrir o aplicativo; quer o aviso da manhã no celular |
| **Notificações push** | Com o Remote Control ligado, o assistente pode avisar você no celular quando terminar algo longo ou precisar de uma decisão («me avise quando terminar») | |

O que não funciona pelo celular: comandos que só rodam no terminal (`/plugin`, `/resume`) e o modo sem permissões. Nas primeiras semanas, melhor assim.

## 3 · Tarefas agendadas (para algo rodar sozinho)

Três lugares, dependendo do que a tarefa precisa:

| | Na nuvem | No seu computador (aplicativo de computador) | Na sessão (`/loop`) |
|---|---|---|---|
| Computador ligado? | Não | Sim | Sim, e a sessão aberta |
| Vê `clientes-privado/`? | **Não** (trabalha numa cópia do GitHub) | Sim | Sim |
| Conectores | Os da sua conta, escolhidos por tarefa | Os da sua conta | Os da sessão |
| Mínimo | A cada hora | A cada hora no formulário (menos, se o Claude pedir) | A cada minuto |
| Como se cria | `/schedule` no terminal, ou claude.ai/code/routines > New task | Aplicativo do Claude > Code > Scheduled > New task > «só neste computador» | `/loop 30m <pedido>` ou «me lembre às 15h de…» |
| Dura | Até você apagar | Até você apagar | Enquanto a sessão estiver aberta (vence em 30 dias) |
| Planos | Pro, Max e superiores | | |

**Para este cérebro:**
- **O aviso da manhã** precisa de `clientes-privado/`: vai **no seu computador** (`tareas-programadas/aviso-de-la-manana.md`). Ou sem o Claude, com o agendador de tarefas do seu sistema rodando `herramientas/aviso_manana.py --telegram`.
- **O que só usa e-mail e agenda** (os e-mails da manhã, a papelada pendente) pode ir **na nuvem**.
- **Primeiro à mão, durante uma semana.** Agendar algo que você não leu três vezes é o jeito mais rápido de se encher de ruído.
- Uma tarefa agendada na nuvem roda como você: o que ela fizer com os seus conectores aparece no seu nome. Dê a ela só os conectores de que precisa.
- Tarefas marcadas na hora cheia podem começar alguns minutos atrasadas: agende 7h37 em vez de 7h30 se o minuto fizer diferença para você.

## 4 · Claude Code: o que vale saber sem ser programador

- **Modos:** nas primeiras semanas, Manual ou Plan (pergunta antes de editar ou rodar). Depois, «aceitar edições» para a pasta. Nunca o modo que pula as permissões.
- **Memória automática:** o Claude Code toma notas sozinho, fora desta pasta. Uma vez por semana: «Olhe a sua memória e sugira o que passar para lecciones.md ou para o AGENTS.md».
- **Subagentes:** especialistas com o contexto limpo (os de `.claude/agents/`). Servem para revisar o que outro escreveu: o revisor não vê a conversa em que aquilo foi feito.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** os quatro comandos que você mais vai usar fora do chat normal.
- **Atualizações:** o aplicativo se atualiza sozinho. Se um comando mudou de nome, pergunte «como se chama agora o comando para X?».

## 5 · O que você não precisa

- Uma chave de API (`apis/`): só se um programa seu precisar de IA sem você estar no chat (o bot de WhatsApp do nível 3, por exemplo). Para todo o resto, o seu plano basta.
- Um servidor: o aviso da manhã roda no seu computador ou no agendador do sistema; o WhatsApp do nível 2 roda no Make/Zapier/n8n.
- Instalar Dropbox, Notion ou um CRM novo: os modelos de `plantillas/` e `clientes-privado/` bastam para começar. Quando ficarem pequenos, `mejorar-una-tarea`.
