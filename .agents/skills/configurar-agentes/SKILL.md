---
name: configurar-agentes
description: Põe para trabalhar um agente da pasta agentes/ (orçamentos sem resposta, compromissos de amanhã, avaliações, faturas a receber, vencimentos), com o seu dia e a sua hora. Usa-se somente quando escrevem o comando /configurar-agentes (no Codex, $configurar-agentes). Mencionar agentes em uma conversa não ativa esta Skill.
disable-model-invocation: true
---

# Os seus agentes

Um agente faz uma tarefa sozinho, no dia que a pessoa escolhe, e deixa o trabalho pronto para ela aprovar.

1. Leia `agentes/LEEME.md`, a profissão dela e `contexto/sobre-mi.md` (o que pesa no dia). Mostre os três que mais servem, uma linha cada: o que faz e o que deixa pronto. Mais abaixo, em uma linha, os outros pelo nome.
2. Com o que ela disser, abra o arquivo e complete os [colchetes] com a ficha.
3. Se usa o e-mail ou o calendário dela, primeiro isso conectado (`/configurar-correo`).
4. Faça a tarefa uma vez agora, com os dados dela, e mostre o resultado. Ajuste o que ela quiser.
5. Agende como diz o arquivo, com o dia e a hora que ela escolher (`tareas-programadas/LEEME.md` explica onde). No aplicativo do Claude: **Code > Scheduled > New task**.
6. Diga quando ela vai ter o primeiro e onde fica.

Some `- [x] /configurar-agentes` em `contexto/mis-opciones.md`.
