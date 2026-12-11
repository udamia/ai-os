---
name: actualizar-mi-cerebro
description: Traz a última versão desta pasta sem mexer nas informações da pessoa. Use quando disserem «atualize o meu cérebro», «traga a última versão da pasta» ou escreverem /actualizar-mi-cerebro.
---

# Atualizar o meu cérebro

1. Rode `python herramientas/actualizar.py` (no Mac, `python3`). Só olha e mostra o que traria.
2. Conte em três linhas: o que se soma, o que se renova e que as informações dela ficam intactas (contexto, clientes, decisões, memória, trabalhos, respostas do WhatsApp e chaves).
3. Com o OK dela, `python herramientas/actualizar.py --hacer`. Guarda cópia de tudo o que substitui.
4. Rode `python herramientas/revisar_repo.py`: precisa dizer **TUDO CERTO**.
5. Peça que feche e abra de novo o Claude nesta pasta.

Se houver arquivos que ela adaptou, ficam os dela. A versão da pasta está em `archivo/copias-de-la-carpeta/<data>/para-mirar/`: olhe as duas e, se houver algo que sirva a ela, proponha somar à dela, com o OK. `AGENTS.md` sempre é deste grupo.

Para deixar tudo como estava antes: `python herramientas/actualizar.py --volver`.
