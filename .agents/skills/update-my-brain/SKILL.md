---
name: update-my-brain
description: Brings the latest version of this folder without touching the person's information. Use it when they say «update my brain», «bring the latest version of the folder» or type /update-my-brain.
---

# Update my brain

1. Run `python tools/update.py` (on a Mac, `python3`). It only looks and shows what it would bring.
2. Tell them in three lines: what is added, what is refreshed and that their information stays intact (context, clients, decisions, memory, work, WhatsApp replies and keys).
3. With their OK, `python tools/update.py --hacer`. It keeps a copy of everything it replaces.
4. Run `python tools/check_repo.py`: it has to say **ALL GOOD**.
5. Ask them to close Claude and open it again in this folder.

If there are files they adapted, theirs stay. The folder's version is in `archive/folder-copies/<date>/para-mirar/`: look at both and, if there is something useful to them, suggest adding it to theirs, with their OK. `AGENTS.md` always belongs to this group.

To put everything back as it was before: `python tools/update.py --volver`.
