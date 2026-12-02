---
name: evaluar-landing
description: Reviews a sales page the way someone who did not write it would, with a fixed checklist, and returns PASS or FAIL with the fixes. Use it when someone says «evaluate the landing page», «check my page», «is it ready to publish?», «check the landing page for ads», «run the reviewer on it», before publishing any new or changed page and before paying for ads that send traffic to it. It is run by the revisor-de-landing subagent or a new chat; never by the one that wrote it.
---

# The sales page evaluator

**Whoever writes cannot judge what they wrote.** This Skill is run by someone else: the `revisor-de-landing` subagent, or another conversation. It receives only three things: the HTML (or the published address), the business sheet and this checklist. It does not receive the conversation where the page was built.

The evaluator **does not fix:** it measures, looks and returns the report. Whoever wrote it makes the corrections and the whole new version is evaluated again.

## Step 1 · The machine gates

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

If it says FAIL, the verdict is already FAIL: list its points and still continue with Step 2 so everything is returned together.

## Step 2 · The hard gates (if one fails, FAIL)

| Code | What it checks |
|---|---|
| E1 | **A concrete promise in the headline:** it says what the customer achieves, who it is for and (if possible) in how much time. «Comprehensive solutions» does not pass |
| E2 | **Nothing made up that can be checked:** testimonials, customer numbers, years, logos, awards, «as seen on». If there is no real source, it goes |
| E3 | **Only the prices in the sheet,** and what the page promises is included is what the service includes |
| E4 | **A single register** (formal or informal) from start to finish, also in the `<title>` and in the pre-filled WhatsApp text |
| E5 | **No made-up urgency or scarcity:** countdown timers, «only 3 left», «today only» |
| E6 | **A single call to action,** repeated, that leads to WhatsApp (or to the booking calendar) and works |
| E7 | **The guarantee is actually honored** and is written the same as in the sheet |
| E8 | **No promise that the law or ad platforms reject:** guaranteed results in health, money, body; claims about the reader's personal situation («your debt», «your pain»); named comparisons with competitors |
| E9 | **No third-party data:** full customer names without permission, photos of people without permission |
| E10 | **It reads well on a phone:** headlines that do not break oddly, buttons that fit, text of 16 px or more (check at 390 px wide if you can take a screenshot) |

## Step 3 · The soft criteria (reported, they do not stop it)

- B1 The first screen makes sense in 3 seconds without scrolling.
- B2 The problem is told in the customer's words, not the professional's.
- B3 The 3 steps are actions, not adjectives.
- B4 There is social proof or a commitment that honestly replaces it.
- B5 The FAQ answers the real objections (price, time, what if it doesn't work, where).
- B6 There is a single idea per block and no block over 120 words.
- B7 The footer has name, city and contact.

## Step 4 · The verdict

```
Landing page · [name] · [date]
VERDICT: PASS / FAIL
Machine: PASS / FAIL (N points)
Hard: 10/10 (or which ones failed, with their code and one line)
Soft: B1 to B7 green (or which one and why)
Fix before publishing:
1. E3: the «from USD 180» in B5 is not in the sheet
2. ...
Suggestions (they do not stop it):
1. B2: ...
```

It is only published (or advertised) with PASS. If what fails is a decision the owner stated («I want the price anyway»), it is noted as their decision in `decisiones/registro.md` and published.

## For ads (when someone asks «check it for ads»)

Add: E8 is checked closely (platforms reject promises about health, money and personal attributes); the page loads fast (no images over 300 KB); what the ad says is also said by the page on the first screen; and the WhatsApp button has pre-filled text so you know they came from the ad.
