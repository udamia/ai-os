---
name: configurar-experto
description: Otevře tutéž složku ve VS Code s Claude Code, aby šlo vést víc prací najednou na kartách. Použije se jen tehdy, když někdo napíše příkaz /configurar-experto (v Codexu $configurar-experto).
disable-model-invocation: true
---

# Expertní režim

Stejná složka na obrazovce se soubory vlevo a s několika rozhovory najednou. Všechno, co už má připravené, zůstává stejné.

1. Ať si nainstaluje **Visual Studio Code**, zdarma, z https://code.visualstudio.com
2. **File > Open Folder** > `mi-cerebro`. Ať potvrdí, že složce důvěřuje.
3. Rozšíření (ikona s malými čtverečky) > najít **Claude Code**, to od Anthropicu > **Install**. Přihlásit se účtem Claude.
4. Otevřít chat: `Ctrl+Shift+P` (na Macu `Cmd+Shift+P`) > **Claude Code: Open in New Tab**. Napsat „Jak na tom jsme?“: odpoví tentýž asistent.
5. **Víc úkolů najednou:** další karta se stejným příkazem. Vyzkoušej: na jedné nabídka, na druhé příspěvky na týden. Nejlépe se osvědčuje jedna práce na kartu, v různých souborech.
6. **Vidět, co se změnilo:** každá úprava se ukáže před a po, s možností přijmout nebo odmítnout.
7. **Úkoly se dnem a hodinou:** z aplikace Claude v **Code > Scheduled**, nad touto složkou (`tareas-programadas/LEEME.md`).
8. **Naučit ho něco vlastního:** Skill `memoria-y-skills`, aby se z jeho úkolu stal příkaz s lomítkem.

Oficiální průvodce: https://code.claude.com/docs/en/vs-code

Přidej `- [x] /configurar-experto` do `contexto/mis-opciones.md`.
