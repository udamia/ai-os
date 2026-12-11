---
name: set-up-backup
description: Saves a private copy of this folder on GitHub and shows how to bring it to another computer. Used only when they type the command /set-up-backup (in Codex, $set-up-backup).
disable-model-invocation: true
---

# Your backup copy

1. Have them create their free account at **github.com**, install **GitHub Desktop** (desktop.github.com) and sign in with that account.
2. Run `python tools/check_repo.py` (on a Mac, `python3`): it has to say **ALL GOOD**. Whatever it flags, fix it with them.
3. In GitHub Desktop: **File > Add local repository** > this folder. If it says it isn't a repository yet, have them tap **create a repository** and confirm. If the folder was already joined to another repository (it was downloaded with git), in **Repository > Repository settings > Remote** have them remove the one listed.
4. **Publish repository**, with the **Keep this code private** box ticked.
5. Have them go to github.com and see their folder with the **Private** label.

The keys and `private-clients/` stay only on their computer, by design. To have a copy of their clients too: once a week, copy the `private-clients` folder to a USB drive or to their personal cloud.

From then on, `/tidy-up` saves the day's work. On another computer: GitHub Desktop > **File > Clone repository**.

Add `- [x] /set-up-backup` to `context/my-options.md`.
