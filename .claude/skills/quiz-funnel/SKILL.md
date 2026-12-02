---
name: quiz-funnel
description: Builds a sales quiz (15 to 25 screens that diagnose and end in your offer) or a qualifying quiz (8 to 12 questions and then the page), with the screen script, the images, the aligned offer and measurement by stage. Use it when someone says «build a quiz», «a test for my page», «turn it into a quiz», «where are people dropping off in the quiz», «measure the quiz». Validate first with a simple page; a quiz multiplies, it does not rescue.
---

# Quiz funnel

A quiz converts better than a page when the customer's problem «can be diagnosed» (what skin type do you have?, what holds you back with the computer?, which plan suits you?), the product is explained inside the quiz and the price is low. If those three are not met, it is a page with questions, and `landing-de-venta` is the better choice.

## The two architectures

| Method | When | Screens |
|---|---|---|
| **1 · The quiz sells** | It is explained inside the quiz and the price is low | 15 to 25, straight to the offer and the payment or WhatsApp button |
| **2 · The quiz qualifies** | Custom service, high price, a conversation is needed | 8 to 12 questions and then a page or WhatsApp with the result |

Default: 1 if you sell something digital or standard; 2 if you sell a professional service.

## Stops

| 🛑 | What is approved | What is sent |
|---|---|---|
| Q0 💲 | Offer brief: what, to whom, price, what is NOT promised, the voice | The brief in the message (`brief-angulo-oferta`) |
| Q1 | The angle, with the customer's voice and the breakdown of a quiz that already works in your field | 5 lines and the file |
| Q2 | The screen script, as text | `trabajos/<quiz>/guion.md` |
| Q3 | The screens seen at phone width, by movement | Screenshots or PDF |
| Q4 | The images for the options: one as a sample, then all of them | Image and sheet |
| Q5 💲 | The offer aligned with the payment: names, bonuses, guarantee and price the same in the quiz and at checkout | Short table |
| Q6 | The end-to-end test | Report with 🟢 and 🔴 |
| Q7 | Publish | With an explicit order |

## The seven movements of the script (the order rules, not the number of screens)

1. **Entry:** the ad's promise repeated on screen 1 («Find out in 2 minutes which…»). A «Start» button.
2. **Segmentation:** 1 to 3 questions about who they are (age, situation, profession). One mental question per screen, at most 6 options, each option with a standalone image.
3. **Pains:** 3 to 5 questions about what is happening to them. After every 3, a short relief screen («Don't worry: 70% of people who answer this are in the same spot, and there's a solution»). Never state anything medical or personal as a real diagnosis.
4. **Desire:** 1 or 2 questions about where they want to get to.
5. **Authority and proof:** only with verifiable credentials and real testimonials with permission. Without them, it is left out.
6. **Loading and diagnosis:** a «putting your answers together» screen (never «analyzing»: it is not a clinical analysis), and the result with its own name («Your profile: the organized person who gets stuck with technology»), explained as coming from their answers.
7. **Offer:** what it includes, for which profile, the price read from your checkout (not typed by hand), guarantee, a single button.

Copy: a single, real social proof figure; no emojis in authority, diagnosis and price; a single register; gender based on the answer if the language requires it.

## Technical side (what makes it work)

- Each screen with a single forward button. Two ways of moving forward make screens get skipped.
- The answers are stored in the browser session and the result is calculated from them, not at random.
- **The price is read from the payment page**, not written in the quiz: that way it changes in one place only.
- The ad parameters (where they came from) are passed on to the final button: without that you do not know which ad sold.
- Option images: standalone photos without text or interface, uploaded to wherever the quiz is hosted, never linked from another site.
- If you build it with a quiz tool (there are several no-code ones), follow its builder; if the assistant builds it in HTML, one file per screen and an automatic test that goes through every path.

## Q6 · The test before publishing

- Go through the whole quiz along 3 different paths on a phone: no errors, no dead buttons, the result changes with the answers.
- Price screen: the right number and in the country's currency; with a name that has accents and quotation marks in the fields; going back and reloading does not break anything.
- A real test purchase or submission end to end (with your own card or a 100% coupon).

## Measure and iterate (what almost nobody does)

| Stage | Rough target |
|---|---|
| Arrives → starts | ≥ 60% |
| Completes the quiz | ≥ 50% |
| Leaves their email (if asked) | ≥ 40% of those who finish |
| Result → payment button | ≥ 25% |
| Payment → purchase | ≥ 10% |

Decision rules, in order: optimize sales per visit, not completion · drop on screen 1 → rewrite screen 1 · drop in the middle → that question is not needed · high completion and low sales → diagnosis and offer · from email to purchase under 3% → the offer, not the traffic. **One variable per test**, noted in `trabajos/<quiz>/pruebas.csv` (date, what A, what B, metric, result, decision). Wait 2 or 3 days of traffic before touching anything.
