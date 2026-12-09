# Tarefa · O aviso da manhã

- **Quando:** de segunda a sexta às 7h30 (ou meia hora antes de você começar).
- **Onde funciona melhor:** o aplicativo do Claude no seu computador, como tarefa agendada sobre esta pasta (ele precisa da pasta, por isso não é uma tarefa na nuvem). Se você quiser que rode com o computador desligado, veja a opção 3.
- **O que nunca faz:** enviar, apagar ou pagar. Deixa o relatório em `trabajos/` e, se você configurar, um aviso curto no Telegram.

## Opção 1 · Teste à mão (faça isto primeiro)

No seu assistente, dentro da pasta:

```
Como estamos?
```

Ele usa a Skill `manana`. Se o resultado servir três dias seguidos, agende.

## Opção 2 · Que rode sozinho no seu computador (recomendado)

No aplicativo do Claude: aba **Code**, abra esta pasta e, no menu **Scheduled**, toque em **New task** > **Set up manually**. Nas opções avançadas escolha rodar **só neste computador** (assim ele vê a sua pasta). Cole esta instrução:

```
De segunda a sexta às 7h30, faça isto: use a Skill manana. Rode python herramientas/aviso_manana.py (no Mac, python3), acrescente os e-mails sem resposta e a agenda de hoje se eu tiver conectores, salve o relatório em trabajos/ e deixe os 3 rascunhos mais urgentes em trabajos/borradores/. Não envie nada, não apague nada e não mude a agenda. Se o bot de avisos estiver configurado, rode python herramientas/aviso_manana.py --telegram no final.
```

O computador tem que estar ligado (ou acordado) nesse horário. Toque em **Run now** na primeira vez e leia o resultado.

## Opção 3 · Com o computador desligado (se o seu plano permitir)

As tarefas agendadas na nuvem do Claude Code (`/schedule` no terminal ou claude.ai/code/routines) rodam sem o seu computador, mas trabalham numa cópia do seu repositório no GitHub e não veem `clientes-privado/` (que não sobe). Servem para a parte de e-mail e agenda com conectores, não para as suas cobranças e acompanhamentos. Se quiser as duas coisas com o computador desligado, a alternativa é deixar um computador pequeno ligado ou usar a opção 2 num que fique sempre ligado.

## Opção 4 · Só o aviso, sem o Claude

Se você só quer os números de cobranças, acompanhamentos e tarefas, não precisa de IA: o agendador de tarefas do seu sistema operacional pode rodar `python herramientas/aviso_manana.py --telegram` toda manhã. Peça ao seu assistente para guiar você a criar essa tarefa no computador (Windows: Agendador de Tarefas; Mac: um trabalho «launchd» ou um lembrete com o app Atalhos). Só lê e não custa nada.

## Antes de deixar sozinho

1. Rode uma vez à mão e confira o resultado.
2. Se faltar algo, acrescente em `clientes-privado/` (cobranças, acompanhamento, tarefas): o aviso só mostra o que estiver escrito ali.
3. Na primeira semana, leia cada resultado.
