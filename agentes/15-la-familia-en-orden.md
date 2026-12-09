# Agente 15 · A família em ordem

**Tipo:** Despertador · **Aplicativo e plano mínimo:** Claude ou Gemini pago, com Gmail e Agenda

## O perfil

| | |
|---|---|
| O que ele olha | Só os e-mails dos remetentes que você escolher. |
| Nunca | responde nem lê outros e-mails. |
| Onde deixa o resultado | Um resumo e, depois do seu sim, os eventos na agenda. |
| Quando pede o seu OK | Antes de enviar, publicar, criar ou mudar qualquer coisa |

## A instrução (troque os [colchetes])

```
Todo domingo às 18h, leia os e-mails desta semana que vieram só destes remetentes: [a escola], [a administração do condomínio], [o clube]. Não abra outros e-mails. Escreva um resumo da semana que vem: o que acontece, o que precisamos fazer ou assinar e os prazos, por data. Se algo estiver só num anexo, me avise. Depois proponha os eventos para a agenda e espere o meu sim antes de criar. Não responda a ninguém.
```

## Onde você agenda

Com horário. No Claude: uma tarefa agendada pelo chat (Scheduled > New task) ou no Claude Code (Scheduled > New task). No ChatGPT: um chat novo com o horário escrito na instrução. No Gemini: ações programadas ou Task. Veja `tareas-programadas/LEEME.md`.

**Antes, um teste à mão:** cole a instrução num chat e troque o horário por «agora» (ou «pegue o último e-mail»). Se o resultado servir durante uma semana, só então agende.
