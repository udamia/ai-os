---
name: configurar-correo
description: Conecta o e-mail e o calendário da pessoa, para o assistente dizer o que responder e quem ela vê hoje. Usa-se somente quando escrevem o comando /configurar-correo (no Codex, $configurar-correo). Mencionar um e-mail em uma conversa não ativa esta Skill.
disable-model-invocation: true
---

# O seu e-mail e a sua agenda

1. Conte o que ela consegue: toda manhã sabe quais e-mails esperam resposta e o que tem na agenda. O assistente lê e prepara rascunhos; quem envia é ela.
2. No aplicativo do Claude: **Configurações > Conectores > Gmail > Conectar**. Abre uma janela do Google: ela escolhe a conta e aceita. A senha ela escreve só ali.
3. Que feche e abra de novo esta pasta. Teste: «Quais e-mails de hoje esperam resposta?». Mostre três, em uma linha cada.
4. O mesmo com o **Google Calendar**. Teste: «O que eu tenho amanhã?».
5. Se ela usa Outlook ou outro e-mail, procure nessa mesma lista de conectores. Mais detalhes: `referencias/conectores.md`.
6. Rode a Skill `manana`: agora ela soma e-mails e agenda.

Para fechar, some `- [x] /configurar-correo` em `contexto/mis-opciones.md` (crie o arquivo se não existir).
