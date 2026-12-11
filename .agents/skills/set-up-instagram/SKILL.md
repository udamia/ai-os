---
name: set-up-instagram
description: Connects the professional Instagram account through Meta's official API and publishes photos, carousels and reels after showing how they look, with the weekly calendar. It also teaches the route without connecting anything, with Meta Business Suite. Used only when they type the command /set-up-instagram (in Codex, $set-up-instagram). Mentioning Instagram in a conversation doesn't start it.
disable-model-invocation: true
---

# Your Instagram, with your assistant

At the end, the person says «publish the photo of today's work», sees how it looks and, with their yes, it goes out on their account.

**How you work:** one step per message, waiting for their «done». Start with `python instagram/publish.py --revisar` (on a Mac, `python3`): if it is already connected, go straight to «Publish».

Tell them each route in one line and carry on with the one they say:
- **With Meta Business Suite:** you prepare the post and they upload it or leave it with a day and time. A few minutes.
- **Connected:** you prepare it, show it to them and, with their yes, publish it. Half an hour or a bit more, only once.

## With Meta Business Suite

1. On the computer, have them go to https://business.facebook.com with their business's Facebook or Instagram account.
2. You leave the photos and the text in `work/instagram/`, ready to copy (Skill `organic-content`).
3. **Planner > Create post**: they choose Instagram, upload the photos, paste the text and choose **Publish** or **Schedule** with a day and time.

## Connected

### Step 1 · Their account
In Instagram: **Settings > Account type and tools > Switch to professional account** (Business or Creator, it is free). And the account should be **public**.

### Step 2 · Their Meta app
If they don't have it, follow `/set-up-meta` with the Instagram part and come back. To publish on their own account that app is enough, without going through Meta's review.

### Step 3 · The key
1. At https://developers.facebook.com/apps, their app > **Instagram > API setup with Instagram login** > **Generate token** next to their account > sign in > accept the permissions > copy the key.
2. Run `python instagram/publish.py --abrir-llave`: a window opens, they paste it and press Enter. It stays saved on their computer, just for them. From then on it renews itself every time they publish; if two months go by without publishing, they generate another with this same step.
3. `python instagram/publish.py --revisar` shows the name of their account.

If the key shows up in the chat, have them generate another: that way only they have the one that works.

## Publish (always in this order)

1. Write the text with the Skill `organic-content`, in the voice of the sheet, and save it in `work/instagram/text.txt`.
2. The photos: their own first. Portrait 1080 × 1350 or square 1080 × 1080. If an image or a video was made with AI, add `--ia`: Instagram shows it on the post.
3. `python instagram/publish.py preparar <photo or photos or video> --texto work/instagram/text.txt`. The preview opens.
4. Ask: «Shall I publish it like this?». If something changes, you correct it and prepare it again.
5. **Only with a yes to that preview:** `python instagram/publish.py publicar "<folder>" --ok <code>`. One yes counts for that post. If something changed afterwards, the program asks to look at it again.
6. Give them the link. The first time, have them open their profile on another phone and see it published.

For the first time, `ensayar "<folder>"` sends everything to Instagram and stops right before publishing.

## The weekly calendar

«Prepare this week's content»: the Skill `organic-content` fills in `templates/weekly-content.md` in `work/content/`. Every day, the morning alert can bring the post of the day: you show it and, with their yes, it goes out. What was published is kept in `work/instagram/log.csv`.

## Messages and comments

The Skill `comments-and-dms` prepares the replies. To have Instagram and Messenger answer a first message by themselves: **Meta Business Suite > Inbox > Automations** (official guide: https://www.facebook.com/business/help/318238182723007).

Official publishing guide: https://developers.facebook.com/documentation/instagram-platform/content-publishing
