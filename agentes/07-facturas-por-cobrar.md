# Agente 07 · Notas a receber

Para ofícios, consultores e pequenas empresas · **Tipo:** Despertador · **Aplicativo e plano mínimo:** Claude pago, com Drive e Gmail

## O perfil

| | |
|---|---|
| O que ele olha | A planilha de notas fiscais emitidas. |
| Nunca | envia nem mexe no banco ou na emissão de notas. |
| Onde deixa o resultado | As vencidas, o total e os lembretes. |
| Quando pede o seu OK | Antes de enviar, publicar, criar ou mudar qualquer coisa |

## A instrução (troque os [colchetes])

```
Toda quinta às 9h, abra a planilha [Notas emitidas] no Google Drive (colunas: cliente, e-mail, número, valor, vencimento, situação). Procure as notas marcadas como «a receber» que estejam vencidas há pelo menos [7] dias. Para cada uma prepare um lembrete de pagamento como rascunho: uma saudação com o nome da pessoa, número, valor e vencimento, uma frase gentil e o meu contato para dúvidas. No máximo 5 linhas, nunca em tom duro. Não escreva dados bancários nem chave Pix: eu mesmo coloco. Não mude a planilha e não envie nada. No final, me diga o total.
```

## Onde você agenda

Com horário. No Claude: uma tarefa agendada pelo chat (Scheduled > New task) ou no Claude Code (Scheduled > New task). No ChatGPT: um chat novo com o horário escrito na instrução. No Gemini: ações programadas ou Task. Veja `tareas-programadas/LEEME.md`.

**Antes, um teste à mão:** cole a instrução num chat e troque o horário por «agora» (ou «pegue o último e-mail»). Se o resultado servir durante uma semana, só então agende.

Você vai receber: as notas vencidas, o total a receber e um lembrete simpático para cada uma. Um cliente com várias? Acrescente: «Prepare um lembrete só, com a lista de todas.»
