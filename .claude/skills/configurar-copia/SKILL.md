---
name: configurar-copia
description: Uloží soukromou kopii této složky na GitHub a ukáže, jak ji přenést na jiný počítač. Použije se jen tehdy, když někdo napíše příkaz /configurar-copia (v Codexu $configurar-copia).
disable-model-invocation: true
---

# Vaše záložní kopie

1. Ať si založí bezplatný účet na **github.com**, nainstaluje **GitHub Desktop** (desktop.github.com) a přihlásí se tímto účtem.
2. Spusť `python herramientas/revisar_repo.py` (na Macu `python3`): musí říct **VŠE V POŘÁDKU**. Co označí, s ním oprav.
3. V GitHub Desktop: **File > Add local repository** > tato složka. Když řekne, že to ještě není repozitář, ať ťukne na **create a repository** a potvrdí. Pokud už složka byla spojená s jiným repozitářem (stáhla se přes git), ať v **Repository > Repository settings > Remote** odebere ten, který tam je.
4. **Publish repository**, se zaškrtnutým políčkem **Keep this code private**.
5. Ať jde na github.com a uvidí svou složku se štítkem **Private**.

Klíče a `clientes-privado/` záměrně zůstávají jen v jeho počítači. Aby měl kopii i svých zákazníků: jednou týdně zkopírovat složku `clientes-privado` na flash disk nebo do svého osobního cloudu.

Od té chvíle `/ordenar` uloží práci daného dne. Na jiném počítači: GitHub Desktop > **File > Clone repository**.

Přidej `- [x] /configurar-copia` do `contexto/mis-opciones.md`.
