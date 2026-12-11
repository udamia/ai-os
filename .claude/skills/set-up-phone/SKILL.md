---
name: set-up-phone
description: Connects the Claude app on the phone to this folder, to follow and send work from the phone. Used only when they type the command /set-up-phone (in Codex, $set-up-phone).
disable-model-invocation: true
---

# Your assistant, in the phone app

1. Have them install the **Claude** app (iPhone or Android) and sign in with the same account they use on the computer.
2. On the computer, with this folder open, have them type `/remote-control`. A QR code or a link appears: they open it with the phone.
3. In the app, **Code** tab, they see this same conversation. Have them ask from there: «How are we doing?».
4. Have them send the photo of an invoice: it is recorded with the subagent `invoice-organizer`.

Leave your computer on: that is where your assistant works from. Official guide: https://code.claude.com/docs/en/remote-control

If they would rather chat as they would with a person, there is `/set-up-telegram`.

Add `- [x] /set-up-phone` to `context/my-options.md`.
