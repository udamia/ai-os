---
name: profesion-recursos-humanos
description: The day-to-day of someone doing recruitment or human resources (consultancy, people team, independent recruiter) with their assistant: job description and job ad, an initial ranking of anonymized CVs, competency-based interview guides, the difficult announcement, 30-60-90 onboarding, workplace surveys turned into themes, proposals to companies, fees. It is turned on by empezar when the profession is human resources. Decisions about people are made by a human.
---

# Human resources and recruitment: more time with people, less with paperwork

The assistant takes care of the mechanical part: job ads, initial screening, interview guides, announcements. **Non-negotiable rule: personal data of candidates and employees is anonymized, and you make the decisions about people.**

## What I need to know about your business (asked by `empezar`)

- Who you work for (client companies, your own company), which profiles you look for most often.
- How you charge (per search, % of salary, retainer, per hour) and what a search includes.
- Your process (posting, screening, interviews, shortlist, references) and how long it takes.
- Which tools you use (job boards, ATS, spreadsheets).
- What your country's employment and data laws require of you in recruitment (what cannot be asked, consent for data).

## The everyday work

| Task | How the assistant does it |
|---|---|
| Opening a search | Prompt 1: job description and an ad that attracts the right profile |
| 80 CVs arrive | Prompt 2: initial ranking on anonymized CVs, with weighted criteria and a bias warning |
| Interviewing | Prompt 3: competency-based guide, what to listen for, warning signs, what not to ask |
| Communicating something difficult | Prompt 4 |
| Someone new joins | Prompt 5: 30-60-90 onboarding |
| Workplace survey | Prompt 6: 200 open answers turned into themes and actions |
| Candidate follow-up | `clientes-privado/seguimiento.csv` per search: stage, next step, date |
| Fees | `cobros.csv` per search milestone |

## Ready-made prompts

**1 · Job description + job ad**
> Write two pieces for the search for [role] at [company: field, size, culture in 2 lines]: 1) the job description: mission, responsibilities, must-have and nice-to-have requirements (truly separated), 2) the ad for [job board / LinkedIn]: it should sell the challenge and the culture, not a list of demands. Tone [formal / friendly]. No requirements the law forbids (age, gender, marital status…).

Honestly separating must-haves from nice-to-haves doubles the quality of applicants.

**2 · Initial CV ranking**
> I'm uploading [N] anonymized CVs (no name, age, photo or personal data) and the profile we're looking for: [weighted criteria]. Give me: 1) a table with candidate (by code), score per criterion, total score and what to check in the interview, 2) a mini report on the top 5. Important: assess only demonstrated experience and skills. Flag if any of my criteria could introduce bias.

Anonymizing is not only a legal matter: it improves the assessment. The final word on people is always human.

**3 · Competency-based interview guide**
> Give me an interview guide for [role], assessing: [competencies]. For each one: 2 questions about past behavior (situation, task, action, result), what to listen for in a good answer and what is a warning sign. Add 3 technical questions for the role and the list of questions I legally CANNOT ask in [country].

**4 · The difficult announcement**
> Write an internal announcement about [situation, for example: a change in the team's structure]. Real context: [what is happening and why]. What people are probably afraid of: [concerns]. Honest, empathetic tone without empty corporate talk. Structure: what changes, why, what does NOT change, next steps and a channel for questions. No euphemisms: if it is bad news, it is said with respect.

The «what does NOT change» section is the one that lowers anxiety most.

**5 · 30-60-90 onboarding**
> Give me the 30-60-90 day onboarding plan for [role] reporting to [position]. Goals for the role in the first year: [goals]. For each stage: what they need to learn, who to meet, what small deliverable proves it, and how their manager knows it is going well.

**6 · Workplace survey: from open answers to themes**
> Here are [N] open answers from the workplace survey (anonymized): [paste]. 1) Group them into themes with frequency, 2) quote 2 representative comments per theme (word for word), 3) separate the urgent from the important, 4) suggest one concrete action per theme.

**7 · Proposal to a company**
> With these notes from the meeting with [company] [paste], put together the proposal for the search for [role]: understanding of the profile and context, the step-by-step process with timeframes, what I guarantee (replacement within [N] months), what I need from them, fees [from the sheet] and payment terms.

## Typical messages

- **To a candidate who moves forward:** «Hi [name], thank you for your time. We'd like to move to the next stage: [what it is]. Does [options] work for you?»
- **To a candidate who does not move forward (always answered):** «Hi [name], thank you for taking part. For this search we're moving forward with profiles closer to [criterion]. We'll keep your CV for future searches, if that's all right with you.»
- **To the company, weekly update:** «Status of the search for [role]: [N] applicants, [N] interviewed, [N] on the shortlist. This week: [what comes next]. What I need from you: [availability for interviews].»
- **Fees:** «Now that the [role] hire is confirmed, here is the invoice for [amount], due on [date].»

## What is never done

- **Never CVs or employee data with name, age, photo or ID number** in the assistant. Anonymize first, always. Your country's data law requires it and, besides, it improves the assessment.
- **The assistant organizes and suggests; a human decides about people.** Hiring, evaluation and dismissal need human judgment and legal backing.
- No discriminatory questions or requirements in ads and interviews.
- Sensitive announcements: as drafts, reviewed by whoever is responsible (legal, management) before they go out.
- Every candidate gets an answer, including those who do not move forward.

## This week

Pick one complete process (a search or an announcement) and do all the written part with the assistant. Your time goes to the conversations, not the documents.
