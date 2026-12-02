---
name: profesion-marketing
description: The day-to-day of a community manager, marketing freelancer or small agency with their assistant: a content calendar per brand, each brand's voice cloned, post-mortems of ads and posts, reel scripts, proposals to clients, monthly reports the client understands, competitor research, approvals and payments. It is turned on by empezar when the profession is marketing or social media.
---

# Marketing and social media: a month of content in an afternoon, in each brand's voice

The assistant is your on-call creative team: calendars, scripts, ads and reports. The difference between generic content and content that converts lies in giving it the brand's voice and the data on what worked before.

## What I need to know about your business (asked by `empezar`)

- How many brands you handle and in which fields; what you do for each one (content, ads, both).
- How you charge (monthly fee per package, per campaign, % of ad spend) and what each package includes (pieces, reels, reports, ad management).
- Your approval process with the client (when, through which channel, how many rounds).
- The tools you use (scheduling, design, reporting).
- An example of a monthly report and a proposal that worked for you.

## The everyday work

| Task | How the assistant does it |
|---|---|
| The month's calendar per brand | Prompt 1, on the 25th |
| Each brand's voice | Prompt 2, once per brand; it stays in `referencias/voz-<marca>.md` |
| Pieces and scripts | `contenido-organico` (the bar) and `guiones-y-copys`; `viralidad` for the reel template |
| Ads | Prompt 3: post-mortem of what ran and 5 new ones with the winners' DNA |
| Monthly report | Prompt 4: so the client understands and renews |
| Proposal to a new client | Prompt 5 |
| Competitors | Prompt 6: the space nobody is filling |
| Approvals and payments | `seguimiento.csv` (piece sent, approved), `cobros.csv` (monthly fee) |

## Ready-made prompts

**1 · The month's content calendar**
> Put together the [month] calendar for [brand]: field [field], audience [description], goal for the month [sales / reach / community]. [N] pieces mixing educational (40%), entertainment or trends (30%), social proof (15%) and direct selling (15%). Table: date, format (reel, carousel, story, post), the piece's hook, call to action. Each piece comes from something real about the brand (a frequent question, a job, a season).

New account, more educational; warm audience, more selling.

**2 · The brand's voice, cloned**
> This is the voice of [brand]. Real examples of how it writes: [paste 3 texts]. First list the rules you detect (tone, form of address, length, words it uses, words it doesn't use, emojis). Then rewrite these texts keeping that exact voice: [paste]. Save the rules so they can be reused.

The «list the rules first» step makes the imitation twice as accurate.

**3 · Ad post-mortem**
> Here are the texts and metrics of my last [N] ads on [platform]: [text + reach, CTR, cost per result for each one]. 1) What patterns do you see in the winners? (hook, length, angle, call to action) 2) What do the losers have in common? 3) Write 5 new ads based on the winners' DNA, with angles that differ from each other, no price.

Run this every 15 days: it is the optimization meeting nobody has time for.

**4 · A monthly report the client understands**
> [Brand]'s data for the month: [main metrics and comparison with the previous month]. Put together the report: 1) the summary in 3 sentences without jargon, 2) what worked and why (with the piece), 3) what didn't and what we are adjusting, 4) plan for next month, 5) what I need from the client. The client is not technical: «reach» yes; «CPM» explained or left out.

**5 · From notes to proposal**
> Notes from the meeting with a potential client: [paste]. Put together the proposal: 1) diagnosis in their own words, 2) work plan by month, 3) concrete deliverables (number of pieces, reels, reports), 4) what I need from them (access, approvals within 48 h, material), 5) investment [from the sheet]. One page, selling without fluff.

**6 · Competitor research**
> Here is public material from [brand]'s competitors: text from their websites, active ads (from the Meta Ad Library) and latest posts [paste]. Analyze: 1) the core promise each one uses, 2) which angles and objections they work on, 3) what space they leave open that [brand, with what makes it different] can fill, 4) 5 campaign ideas for that space.

**7 · Reel scripts that hold attention**
> Write 5 reel scripts of [length] seconds for [brand], audience [description]. Each one: a hook in the first 2 seconds (visual + line + on-screen text), development in 3 filmable bullets, close. Hooks that create curiosity or recognition, not empty clickbait. No price.

## Typical messages

- **Sending pieces for approval:** «Here are next week's pieces: [link]. If you give me the OK before [day], they go out as scheduled. Changes all together in one message, please.»
- **Client who doesn't approve on time:** «For the pieces to go out on [day] I need your OK today. If it doesn't come, I'll move them to the following week and this week we'll publish [plan B].»
- **Monthly fee:** «Here is the invoice for [month] for [amount], due on [date]. The month's report is attached.»
- **Request outside the package:** «That's not part of the [N]-piece package; I can do it as an extra for [amount] or add it to next month. Which do you prefer?»

## What is never done

- **Never content without the brand's voice or without data on what worked:** without that, the assistant gives opinions; with data, it optimizes.
- **Publishing without a human pass:** the assistant does 90%; you add the final 10% (the touch, the local detail).
- **Platform policies and advertising rules** in each country: no claiming the viewer's personal attributes, no health or money promises, no made-up testimonials, no figures without a source. `evaluar-landing` has the list for ads.
- Access to clients' accounts: with your own user and minimum permissions; never passwords in this folder or in the chat.
- Results: reported as they are; metrics are not dressed up.

## This week

Pick one brand and do all of its weekly content with the assistant (calendar, scripts, copy). Measure the hours against your normal week.
