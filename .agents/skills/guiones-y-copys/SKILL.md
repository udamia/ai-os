---
name: guiones-y-copys
description: Writes short video scripts (ads, reels) in segments of up to 10 seconds and the ad copy (primary text, headline, description), from a validated angle and in the customer's voice. Use it when someone says «write the script», «do the copy», «the ad text», «5 copies for X», «new hooks», «turn this script into [register or language]», «check this script». It leaves everything in trabajos/ and never puts the price in the video.
---

# Scripts and copy

A video that sells is short, talks like people do and tells the transformation. This Skill writes the script in segments, the on-screen text and the ad copy. The angle is not made up here: it comes from `brief-angulo-oferta` (or from the ad that already sells for you).

## What comes in

| Code | Request | Output |
|---|---|---|
| G1 | The scripts for a batch (3 to 5 videos) | `trabajos/<producto>/guiones.md`, one table per video |
| G2 | The ad copy for new pieces | text, headline and description, ready to paste |
| G3 | Turning a script or copy into another register or language | the new version, reviewed by the `traductor-nativo` |
| G4 | Reviewing a script written by someone else | the checklist with what fails |

## Non-negotiable

1. **Each product copies its own winner.** If you already have a video that sold, its structure is the template; not a generic one. «Don't listen to me: listen to what sells.»
2. **Validated angle and format**, not repeated between the videos of a batch. Changing only the hook is not a new video.
3. **No price** in the voice, the on-screen text or the ad copy. The price lives on the page.
4. **Exact CTA at the end and nothing after it:** «Tap the button below to [what happens]». If there is time left over, the video AI fills it with its own phrases: the script ends there.
5. **A single register per piece** (for example US, UK or international English; in Spanish, one form of address). Never mixed.
6. **Nothing made up:** no earnings figures, no countdown timers, no «thousands of people» if it is not true. Whatever the script mentions (a feature, a page, a result) has to exist in the product.
7. **Do not claim the viewer's situation** («you, who are in debt»): platforms reject it. The pain is told in general, in the third person or in the character's first person.
8. **Positive tone:** «making every dollar count», never insults or humiliation.

## G1 · The script in segments

### Step 1 · Read the template

- The product's winning video (transcript with `transcribir-video`, key frames) or, if there is none, the 3 competitor winners that have been advertising the longest.
- The brief and the customer's voice (`brief-angulo-oferta`): the hook and the objection come from an almost word-for-word [V] phrase.
- The product: everything that is named gets verified.

### Step 2 · The measurements

- **Segments of up to 10 seconds** (what video AIs generate per take): **28 to 31 words per segment** in natural spoken Spanish; in English, about 25 to 28; in Portuguese, up to 23. With fewer, the AI fills in; with more, it speaks choppily.
- Total: 90 to 120 words in 25 to 35 seconds. A 10-second video can also sell.
- **Numbers in words in what is spoken** («sixty-two years old») and in digits in the on-screen text.
- **Whole sentences per segment:** cut where a person would pause, not every 5 words.

### Step 3 · The structure (if there is no template of your own)

The five that repeat most in videos that sell, to name the batch row:

| Template | Structure |
|---|---|
| **Testimonial with profession** | «I'm X, a [profession]» → recommendation → 2 or 3 concrete tasks it solved → objection («people like me, who aren't computer people») → ease → CTA |
| **Unfair contrast** | Two people, same problem, one takes an afternoon and the other 10 minutes → what the second one uses → CTA |
| **Belief that holds back** | «I thought this wasn't for me» → the day they tried → result → CTA |
| **Costly mistake** | What happens when it is done wrong (in general) → it wasn't your fault → how to avoid it → CTA |
| **Value first** | A complete useful tip in 15 s → «this is one of the 40 things that come in…» → CTA |

Three things tend to show up in videos that sell: the skill objection removed («without knowing anything, just following the steps»), the transformation and the method (not the list of features), and a first-person or direct second-person voice, never corporate («at our company we offer…» does not work).

### Step 4 · Write

The table for each video:

```
## <PRODUCT · angle · format · register>
Angle: <one line> · Comes from: <own winner / competitor / customer's voice> · Voice: <age, sex, tone, accent>

| Segment | Length | Says (exact text) | Words | On-screen text | What is seen |
|---|---|---|---|---|---|
| T1 hook | 10 s | ... | 29 | ... | person, selfie |
| T2 | 10 s | ... | 30 | ... | product + person small |
| T3 close | 10 s | ... Tap the button below to download it. | 28 | TAP THE BUTTON BELOW 👇 | person |

Mentioned from the product: <what> → <where it is>
```

- **The hook (0 to 3 s)** stops the thumb: a [V] phrase from the customer's voice, a concrete claim, a visible contrast. No logo or introduction in the first 3 seconds.
- **The «On-screen text» column only holds the literal text that will be seen.** Size or emphasis go in «What is seen» (if you write «HUGE» to indicate size, the AI draws it).
- **You have left your market** if words like «entrepreneur», «scale», «financial freedom» show up in a product whose audience does not talk like that.
- The same voice and person description in every segment of the same video.

### Step 5 · Check before delivering

The checklist in the final section, one per video. Whatever could not be written is stated with the reason; it is not lost in silence.

## G2 · The ad copy

- **First look at which copy sells today** for that product. If there is one, start from it (reread against today's offer). If not, the formula:
  - First line: the product name as a command + a benefit, before «see more». Nothing lukewarm and no questions like «do you want…?».
  - The problem told in general (the afternoon that slips away, the money someone else takes), never claiming something about the person.
  - The solution with what it really includes: ✅ list, the gifts, the total.
  - The trust line: «💳 One-time payment · ⚡ Instant access · 🛡️ 7-day guarantee» (adapted to your real offer).
  - Close: «👉 Tap the button below to…».
- Headline: up to 40 characters. Primary text: the hook within the first 125.
- **Watch out:** no price; no `**` (platforms do not format them); urgency only if real; social proof only with a real number; no AI tics («It's not X, it's Y», «The result?», «to the next level»); the variants in a batch do not start the same way.
- **The ad link** is the sales page, not the download.

## G3 · To another register or language

- In Spanish, from voseo to neutral tuteo: tenés → tienes, tocá → toca, tené → ten, vení → ven. «Cada peso» → «hasta el último centavo».
- If a version already exists in that register, it is used word for word.
- Spain Spanish uses tú, «pulsa», «ordenador»; neutral Spanish is Latin American without local slang.
- What is not text is adapted too: currencies, names, cities, tools people use there.
- The `traductor-nativo` reviews it; the grammatical gender of words like «guide» or «course» stays consistent across the video when the language has it.

| Language | Form of address | Spoken CTA |
|---|---|---|
| Argentina | vos | Tocá el botón de abajo para descargarla. |
| Neutral Spanish | tú without slang | Toca el botón de abajo para descargarla. |
| Spain | tú | Pulsa el botón de abajo para descargarla. |
| English | you | Tap the button below to download it. |
| Portuguese (BR) | você | Toque no botão abaixo para baixar. |

## Checklist (ticked per video)

- [ ] Angle with its source; none repeats another in the batch.
- [ ] Structure of the product's winner (or one of the 5 templates, saying which).
- [ ] 28 to 31 words per 10 s segment in Spanish (about 25 to 28 in English); numbers in words.
- [ ] Hook in 3 s, from a real customer phrase; no logo at the start.
- [ ] Skill objection removed; transformation and method; voice never corporate.
- [ ] Every promise exists in the product. Nothing made up.
- [ ] On-screen text with the literal text; exact CTA at the end and nothing after it.
- [ ] No price, no «one-time payment» or «instant access» in the video (yes in the ad copy).
- [ ] A single register. Nothing that claims the viewer's situation.
- [ ] Copy: name + benefit in the first line, no price, no `**`, link to the page.
