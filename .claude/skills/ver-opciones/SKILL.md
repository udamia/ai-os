---
name: ver-opciones
description: Mostra tudo o que se pode somar a este Segundo Cérebro, em fichas simples com o seu comando, e marca com ✅ o que a pessoa já usa. Use quando escreverem «/ver-opciones», «ver opções», «o menu» ou «o que mais posso fazer com isto». Também quando pedirem uma configuração sem a barra («configure o WhatsApp», «configurar-instagram»), para dizer o comando exato.
---

# Ver opções

1. Rode `python herramientas/opciones.py` (no Mac, `python3`).
2. Mostre as fichas completas e nessa ordem, com os emojis e com o ✅ onde aparecer. Os comandos, com a barra na frente.
3. Feche com uma linha só: «Elas também estão no arquivo `opciones.html` da sua pasta: abre com dois cliques.»

As fichas ficam à vista e a pessoa decide quando usar uma. Não pergunte qual ela quer nem proponha começar. Se nenhuma tiver ✅, mostre e pronto, sem comentar.

Se não houver Python, leia a lista `FICHAS` de `herramientas/opciones.py` e mostre do mesmo jeito.

Quando uma configuração termina sem deixar um rastro que o programa possa ver (e-mail, agentes, assistentes, celular, cópia, produto, meta, especialista), a Skill que fez isso soma uma linha em `contexto/mis-opciones.md`: `- [x] /configurar-correo`.

No Codex, os comandos se escrevem com `$`: `$configurar-whatsapp`.

Se alguém pedir uma configuração sem a barra, não comece por conta própria: diga em uma frase o que escrever, por exemplo: «Escreva `/configurar-whatsapp` e fazemos juntos, passo a passo». Todos esses comandos existem, mesmo que você não os veja entre as suas Skills.
