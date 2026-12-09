# Agente 06 · Vencimentos dos clientes

Para contadores, consultores e agências com clientes fixos · **Tipo:** Despertador · **Aplicativo e plano mínimo:** Claude pago, com Drive e Gmail

## O perfil

| | |
|---|---|
| O que ele olha | A planilha de vencimentos. |
| Nunca | muda a planilha nem envia. |
| Onde deixa o resultado | A lista da semana e os lembretes. |
| Quando pede o seu OK | Antes de enviar, publicar, criar ou mudar qualquer coisa |

## A instrução (troque os [colchetes])

```
Toda sexta às 10h, abra a planilha [Vencimentos dos clientes] no Google Drive (colunas: cliente, e-mail, o que vence, data). Monte para mim a lista, por data, dos vencimentos da semana que vem. Para cada cliente prepare um lembrete como rascunho: uma saudação com o nome da pessoa, o que vence e quando, o que eu preciso e [até quando], e um agradecimento. No máximo 5 linhas. Se uma data não estiver clara, me avise e pule esse lembrete. Não mude a planilha e não envie nada.
```

## Onde você agenda

Com horário. No Claude: uma tarefa agendada pelo chat (Scheduled > New task) ou no Claude Code (Scheduled > New task). No ChatGPT: um chat novo com o horário escrito na instrução. No Gemini: ações programadas ou Task. Veja `tareas-programadas/LEEME.md`.

**Antes, um teste à mão:** cole a instrução num chat e troque o horário por «agora» (ou «pegue o último e-mail»). Se o resultado servir durante uma semana, só então agende.

Você vai receber: na sexta, a semana que vem de relance e os lembretes prontos. Não substitui a sua agenda de prazos: anda junto com ela.
