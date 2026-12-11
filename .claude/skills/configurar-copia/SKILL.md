---
name: configurar-copia
description: Пази лично копие на тази папка в GitHub и показва как да се пренесе на друг компютър. Ползва се само когато напишат командата /configurar-copia (в Codex, $configurar-copia).
disable-model-invocation: true
---

# Вашето резервно копие

1. Нека си направи безплатен профил в **github.com**, инсталира **GitHub Desktop** (desktop.github.com) и влезе с този профил.
2. Изпълни `python herramientas/revisar_repo.py` (на Mac `python3`): трябва да каже **ВСИЧКО Е НАРЕД**. Каквото отбележи, оправи го заедно с него.
3. В GitHub Desktop: **File > Add local repository** > тази папка. Ако каже, че още не е хранилище, нека докосне **create a repository** и потвърди. Ако папката вече е била свързана с друго хранилище (изтеглена е с git), в **Repository > Repository settings > Remote** нека махне това, което е там.
4. **Publish repository**, с отметнато поле **Keep this code private**.
5. Нека влезе в github.com и види папката си с етикета **Private**.

Ключовете и `clientes-privado/` нарочно остават само на компютъра му. За да има копие и на клиентите си: веднъж седмично да копира папката `clientes-privado` на флашка или в личния си облак.

Оттам нататък `/ordenar` запазва работата за деня. На друг компютър: GitHub Desktop > **File > Clone repository**.

Добави `- [x] /configurar-copia` в `contexto/mis-opciones.md`.
