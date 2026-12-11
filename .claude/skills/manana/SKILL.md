---
name: manana
description: O aviso da manhã, o que você precisa fazer hoje. Use quando disserem «como estamos?», «o que tem para hoje», «vamos começar o dia», «o aviso da manhã», ou quando uma tarefa agendada chamar. Junta cobranças e vencimentos, acompanhamentos de clientes, tarefas e, se houver conectores, e-mails sem resposta e a agenda de hoje. Deixa o detalhe em trabajos/ e, se estiver configurado, manda uma mensagem curta para o Telegram.
---

# O aviso da manhã

Objetivo: em 2 minutos você sabe o que importa hoje, sem abrir cinco coisas. O urgente primeiro. Nada é enviado para clientes: só se prepara.

## Passo 1 · O que já está na pasta (sempre)

Rode:

```
python herramientas/aviso_manana.py
```

(No Mac, `python3`.) Ele lê `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` e `clientes-privado/tareas.md`, e monta:

- 🔴 Vencidas: cobranças com data passada e situação pendente.
- 🟡 Vencem hoje ou amanhã.
- 📞 Acompanhamentos com `fecha_proximo` hoje ou antes.
- ☐ Tarefas abertas que vencem esta semana.
- ⏰ Lembretes de hoje, se a pessoa registrou algum (`/configurar-recordatorios`).

Se faltar um dos três arquivos, o script avisa: copie o modelo de `plantillas/` com o nome que ele mostrar (está na Skill `empezar`, Passo 3). Não invente dados para preencher o espaço.

## Passo 2 · O que vem de fora (só se houver conectores)

Se o Gmail ou o Google Agenda (ou equivalentes) estiverem conectados na sessão, acrescente:

- **E-mails das últimas 24 h que pedem resposta** e não têm: remetente (só o nome), assunto e o que pede, numa linha cada. Marque [URGENTE] se houver data ou irritação. Não abra e-mails de promoção.
- **A agenda de hoje:** hora, com quem e o que preparar (procure os últimos e-mails com essa pessoa se precisar).
- **Mensagens do WhatsApp:** não se leem daqui. Se você usa o WhatsApp Business, a pasta `whatsapp/` tem as respostas prontas; o aviso só lembra de olhar.

Se não houver conectores, não fale disso todo dia: uma vez só, sugira conectar o Gmail (`referencias/conectores.md`).

## Passo 3 · O relatório

Formato fixo, no chat e salvo em `trabajos/manana-AAAA-MM-DD.md`:

```
☀️ Hoje, [dia], [data]

Primeiro o mais importante:
1. [o mais urgente, com o próximo passo na mesma linha]
2. ...
3. ...

💰 Cobranças vencidas: [N] · vencem hoje: [N] (detalhe abaixo)
📞 Acompanhamentos para hoje: [N]
☐ Tarefas abertas esta semana: [N]
📧 E-mails sem resposta: [N, ou «sem conector»]
📅 Agenda: [N compromissos, o primeiro às HH:MM]

Rascunhos prontos para você revisar: [N, em trabajos/borradores/]
```

No rodapé, sempre, a linha que o script traz: «Escreva /ver-opciones para ver tudo o que você pode somar.»

Abaixo, o detalhe por bloco, uma linha por item. No máximo 25 linhas no total: se houver mais, agrupe («e mais 6 cobranças abaixo de [valor]»).

## Passo 4 · O que você prepara sem pedirem

Para os 3 itens mais urgentes, deixe o rascunho pronto em `trabajos/borradores/AAAA-MM-DD-<cliente>.md`:

- Cobrança vencida: um lembrete de pagamento curto e simpático, com o valor e a forma de pagamento da ficha (`plantillas/tareas.md` tem o texto modelo).
- Acompanhamento: a mensagem do próximo passo que `seguimiento.csv` indicar.
- E-mail urgente: uma resposta curta no seu tom (`contexto/voz.md`).

Sempre rascunho. Daqui nunca se envia nada.

## Passo 5 · A mensagem no seu celular (opcional)

Se o bot de avisos estiver configurado (`telegram/LEEME.md`, parte 2), envie o resumo curto, sem nomes de clientes:

```
python herramientas/aviso_manana.py --telegram
```

Ele envia só os números e «o detalhe está em trabajos/manana-<fecha>.md». Se você quiser nomes no celular, acrescente `--con-nombres` (decisão sua: fica no seu Telegram).

## Regras

- Só leitura em e-mails, agenda e arquivos. Só se escrevem o relatório e os rascunhos em `trabajos/`.
- Dados de clientes: são lidos de `clientes-privado/` e ficam ali e em `trabajos/`, que também é seu. Pelo Telegram, só números, a não ser que você peça `--con-nombres`.
- Se um número não bater (uma cobrança que aparece paga e vencida ao mesmo tempo), diga; não corrija sozinho.
- Se uma tarefa agendada chamar, não faça perguntas: com o que houver, o relatório sai do mesmo jeito e o duvidoso fica marcado «[conferir]».
