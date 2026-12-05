---
name: translate-book
description: Translates an already approved guide, ebook or long document into another language, adapted to the country (laws, names, apps that are not available there, no prices), in segments with a glossary, with a mechanical check, a native editor's review, a cover in that language and a PDF. Use it when someone says «translate [guide] into [language]», «put the document into English», «make the version for [country]», «covers in [language]». Two routes: a text PDF with cover (fast, to test a market) or an illustrated edition page by page.
---

# Translate a book or document

Translating is not swapping words: it is making a person from that country read it as if it had been written there. That is why there is a glossary, adaptation to the country, a mechanical check and a native editor who reviews.

## Step 0 · 🛑 TL0 · Brief (one screen)

1. **What is translated, into which language, for which country.** The same language changes by country (Brazilian or European Portuguese; Mexican or Spain Spanish; US or UK English).
2. **The route:** A, text PDF with cover (to test whether the market responds: fast and cheap), or B, illustrated edition page by page (when the market has already sold). By default, A.
3. **The source:** the most reviewed version you have. If you are translating into several languages, it is best to first make a clean English version and translate from that one («pivot»): whatever was outdated gets fixed once, not in every language.
4. **How to address the reader** (formal or informal; some languages have two forms) and the title of each chapter.
5. **What already exists**, so nothing is redone.

## Step 1 · The language glossary (🛑 TL1)

`work/<libro>/translation/glossary-<idioma>.md`:

- **Register** toward the reader (and toward the AI if the book includes prompts: it can be different), the language's quotation marks and number format.
- **Fixed labels** in the book (DAY 1, «Result:», «Try this:») always the same throughout the book.
- **Proper names and characters:** an original → local table, the same name throughout the book, cities from that country.
- **Country-specific details:** data protection law and local authority, emergency numbers, «your bank's app» instead of a service that does not exist there, local ID document. **No made-up laws, articles or figures:** if there is no safe equivalent, keep it generic.
- **Apps and tools that are missing or different** in that language or country (menus in English, features not available). What could not be verified is noted «to verify» and the book uses the phrase «or a similar name».
- **No prices or amounts with currency**, not even in examples.

The glossary and the titles are shown. Who approves: the owner (or a trusted native speaker).

## Step 2 · Translation in segments

- Segments of up to 30,000 characters; one subagent per segment (or the assistant one at a time), with the instruction: read the glossary and the rules before starting; **nothing is added, summarized or skipped** (same headings, lists, boxes, prompts and tables as the source); it should sound native, not translated; the glossary's register.
- What is not touched: the document structure (headings, formatting marks), the numbering, the file names.

## Step 3 · Mechanical check

- Same number of headings, lists, boxes and prompts as the source, file by file (a small script counts them). Differences = segment to redo.
- Stray words in the original language (search for the 50 most common ones).
- Replacement characters (�) and leftovers from the original country (currencies, service names).

## Step 4 · Review as a native editor

- One reviewer per book (two short ones together; a long one in two halves): the `native-translator` subagent, with the country specified. It corrects in the file, it does not rewrite.
- What it usually corrects: amounts with currency in examples, inflection of brands and names, characters left with their original name, mixed gender in the first person (unified to one form), titles that differ between two halves of the same book (the coordinator makes them match at the end).
- No edition dates, no chat model numbers, no team names.
- Each reviewer answers in 6 lines: what changed, with counts, and **which buttons or names were left unverified, app by app.** That goes into the log.

## Step 5 · Cover (🛑 TL2)

`covers-and-mockups` Step 4: the whole cover to the image tool, with the exact texts in the language; it is redone for real errors, not for an accent mark. Letter-by-letter review, including the small decorative texts (seals, spine).

## Step 6 · PDF and wrap-up (🛑 TL3)

- PDF with table of contents, page numbers and bookmarks (`ebook-from-scratch`, «The PDF»). Fixed PDF texts (contents, «page») in the language.
- Check: complete bookmarks, last chapter present, no �, no leftovers from the original country.
- A sheet with 6 pages as thumbnails to check glyphs and line breaks.
- Delivery: the final folder for the language, the link tested while logged out, and the «to review» list (unverified buttons, doubtful local names).

**Go out with what there is:** fine adjustments by country are made if the market responds; if it does not sell, nothing is adjusted.

## Route B · Illustrated edition

When the market has already sold: each page is redone in the image tool **with the source's final page as the only reference** (it comes out identical, only the language changes), a pilot of the cover plus 2 pages with OK before the rest, two review passes (the tool slips in 10 to 15% of pages with defects), page number added when building the PDF, never burned into the image.

## Rules

- [ ] Approved source. Nothing is added, summarized or skipped.
- [ ] No prices or amounts with currency.
- [ ] Nothing from the original country: characters, laws, documents, services.
- [ ] Nothing made up: without a safe fact for the country, keep it generic.
- [ ] Whole cover, no patches.
- [ ] Unverified buttons, noted.
- [ ] If the target is Spanish: Argentine voseo, neutral tuteo or Spain Spanish, only one. If it is English: US or UK spelling, only one.
