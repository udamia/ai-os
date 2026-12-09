# Agente 16 · O aviso de cada manhã

Para qualquer profissional ou negócio · **Tipo:** Despertador · **Aplicativo e plano mínimo:** Claude Code (o aplicativo do Claude, aba Code) na sua pasta; Gmail e Agenda opcionais

## O perfil

| | |
|---|---|
| O que ele olha | As suas cobranças e vencimentos, os acompanhamentos de clientes e as suas tarefas (em `clientes-privado/`); se houver conectores, os e-mails sem resposta e a agenda de hoje. |
| Nunca | envia, apaga nem muda a agenda. |
| Onde deixa o resultado | `trabajos/manana-<fecha>.md`, os rascunhos em `trabajos/borradores/` e um aviso curto no Telegram, se você configurar. |
| Quando pede o seu OK | Antes de enviar qualquer rascunho. |

## A instrução (já está pronta: é a Skill `manana`)

```
De segunda a sexta às 7h30, faça isto: use a Skill manana. Rode python herramientas/aviso_manana.py (no Mac, python3), acrescente os e-mails sem resposta e a agenda de hoje se eu tiver conectores, salve o relatório em trabajos/ e deixe os 3 rascunhos mais urgentes em trabajos/borradores/. Não envie nada, não apague nada e não mude a agenda. Se o bot de avisos estiver configurado, rode python herramientas/aviso_manana.py --telegram no final.
```

## Onde você agenda

No aplicativo do Claude, aba **Code**, com a sua pasta aberta: **Scheduled > New task > Set up manually**, e nas opções avançadas, **só neste computador** (ele precisa da sua pasta). O passo a passo e as alternativas (sem o Claude, na nuvem) estão em `tareas-programadas/aviso-de-la-manana.md`.

**Antes, um teste à mão:** escreva «Como estamos?». Se o resultado servir durante três dias, só então agende.

Você vai receber: às 7h30, o mais importante que você precisa fazer hoje, em 10 linhas, com os rascunhos prontos.
