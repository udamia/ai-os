# Tarefas agendadas: modelos

A fórmula de uma boa tarefa: **quando + o que você quer + para quem + em que formato + onde deixa para você.**

## Onde se agenda cada uma

| Aplicativo | Como | Continua rodando com o computador desligado? |
|---|---|---|
| Claude (aplicativo, qualquer plano pago) | Num chat: «De segunda a sexta às 7h30, faça isto: …» e **Schedule**. Ou **Scheduled > New task > Set up manually** | Sim, roda na nuvem (a não ser que você escolha uma pasta do seu computador) |
| Claude Code, na nuvem (tarefas agendadas, antes chamadas de «rotinas») | `/schedule` no terminal ou claude.ai/code/routines > New task. Trabalha numa cópia do seu repositório do GitHub: não vê `clientes-privado/` | Sim |
| Claude Code, no seu computador | Aba Code > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | Não: o aplicativo tem que estar aberto e o computador acordado |
| ChatGPT | Um chat novo com o horário escrito na instrução. Aparecem em **Scheduled** | Sim |
| ChatGPT, quando chega um e-mail (a partir do Plus) | **Work**, com o Gmail conectado: confira o gatilho, a condição e o pedido | Sim |
| Gemini | Um pedido com dia e hora (ações programadas) ou **Task** embaixo da caixa de texto | Sim, a não ser que o Task use o Chrome do seu computador |
| Grok | grok.com/automations | Sim |

## Os modelos

| Tarefa | Quando | Onde funciona melhor |
|---|---|---|
| [O aviso da manhã](aviso-de-la-manana.md) | De segunda a sexta às 7h30 | Claude Code, tarefa de computador na sua pasta (vê `clientes-privado/`); a Skill `manana` |
| [Bom dia](buenos-dias.md) | De segunda a sexta às 7h30 | Claude (tarefa agendada pelo chat, na nuvem) ou ChatGPT/Gemini com os seus aplicativos conectados |
| [Papelada pendente](papeles-pendientes.md) | Toda segunda às 8h | Claude com o conector do Google (Drive e Gmail) |
| [O resumo da segunda](resumen-del-lunes.md) | Toda segunda às 8h | Claude Code, tarefa de computador na sua pasta (o computador acordado) |
| [Os e-mails da manhã](correos-de-la-manana.md) | Dias úteis às 8h | Claude, tarefa agendada com o conector do Gmail |
| [O fechamento do mês](cierre-del-mes.md) | Todo dia 1º | Claude Code, tarefa de computador na sua pasta |
| [Revezamento 1 · O e-mail da sexta](relevo-viernes-1-correo.md) | Sexta às 16h | Claude ou ChatGPT pago, com Gmail |
| [Revezamento 2 · Segunda pronta](relevo-viernes-2-lunes-listo.md) | Sexta às 17h (uma hora depois do revezamento 1) | Claude Code, tarefa de computador na sua pasta |

**Revezamento:** as duas tarefas de sexta trabalham uma depois da outra. A primeira deixa um arquivo e a segunda lê esse arquivo. Nas primeiras semanas, leia os dois resultados.
