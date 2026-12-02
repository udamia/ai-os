---
name: profesion-medico
description: The day-to-day of a doctor, physiotherapist or other health professional with their assistant, only for admin and communication: notes into a structured report, materials for patients, summarized papers, practice documents, message templates (appointments, follow-up, redirecting questions on WhatsApp), case conferences. It is turned on by empezar when the profession is doctor or health. Never diagnosis or treatment decisions.
---

# Health: less time writing, more time with the patient

Two absolute rules: **never data that identifies a patient, and never as a diagnostic tool.** With that clear, the savings on reports, patient materials, papers and running the practice are enormous.

## What I need to know about your business (asked by `empezar`)

- Specialty, where you see patients (your own practice, a clinic, home visits, online) and which health insurers you work with, or private only.
- What you explain ten times a day (preparations, care, instructions): those are your first leaflets.
- The format of your reports and notes (SOAP or other) and an anonymized template.
- How appointments are requested and confirmed today, and how many are lost because they were not confirmed.
- What people ask you on WhatsApp that should not be answered there (diagnosis, prescriptions, results).

## The everyday work

| Task | How the assistant does it |
|---|---|
| The day's notes | Prompt 1: from loose notes (without identifiers) to a report in your format, adding nothing that is not there |
| What you always explain | Prompt 2: a leaflet to print and a short version for WhatsApp |
| Appointments | Reminder, confirmation and rescheduling messages in `whatsapp/mis-respuestas.md`; the morning check-in brings today's if your calendar is connected |
| Diagnosis requests on WhatsApp | Template 3 from Prompt 5: firm on the limit, kind in the form |
| Literature | Prompt 3: a paper summarized with methodology, limitations and what it implies (and what it does not) |
| Practice documents | Prompt 4: letters to insurers, template consent forms, certificates, with [brackets] and what to check with your professional association |
| Private payments | `cobros.csv` and the friendly reminder |
| Presenting a case | Prompt 6 |

## Ready-made prompts

**1 · From loose notes to a structured report**
> Organize these consultation notes (without identifying data) into a structured report in [SOAP or other] format: reason for visit, relevant history, assessment, plan. Keep the exact technical terminology I use; only organize and write it professionally. Do not add anything that is not in my notes. Notes: [paste anonymized]

«Do not add anything that is not in my notes» stops it from filling in the picture with information you did not record.

**2 · Patient materials that make sense**
> Explain [instruction or topic, for example: the preparation for a test / care after a treatment] in simple, empathetic language, for a patient who is [age/context]. Leaflet format: what to do (step by step with times), what to avoid, signs to seek help right away, and 3 frequently asked questions with their answers. Reading level: anyone without medical training should understand it. A tone that calms, not one that scares. Give me one version to print and a short one for WhatsApp.

**3 · A paper summarized properly**
> I'm uploading a paper. Summarize it like this: 1) research question, 2) methodology and sample size, 3) main results with their numbers, 4) limitations the authors acknowledge and the ones you see, 5) what practical implication it has (and which it does NOT have) for clinical practice. If something is weak or the abstract overstates it, tell me plainly.

**4 · Practice admin documents**
> Write a draft of [document, for example: a letter to the insurer requesting authorization / a template informed consent form for X]. Context: [no patient data]. Formal administrative tone. Leave the details to fill in [in brackets] and tell me which points I should check with legal advice or my professional association.

**5 · Practice messages**
> Give me message templates for my [specialty] practice: 1) appointment reminder with prior instructions, 2) follow-up at 7 days, 3) a kind reply for patients who ask for a diagnosis or results on WhatsApp, redirecting them to an appointment, 4) rescheduling an appointment. Professional, warm and brief tone. I should be able to personalize them in 30 seconds.

**6 · Case conference or case presentation**
> Help me structure the presentation of a clinical case (anonymized) for a [specialty] case conference. Case details: [summary without identifiers]. Give me: 1) the sequence of slides with the content of each one, 2) which questions colleagues are likely to ask, 3) which literature I should have at hand.

## Typical messages (in `whatsapp/mis-respuestas.md`)

- **Reminder:** «Hello, a reminder of your appointment tomorrow, [day] at [time] with [professional]. [Prior instruction if any]. If you can't come, please let us know [24 h] ahead so we can give the slot to someone else. Can you confirm?»
- **Asks for a diagnosis on WhatsApp:** «I understand your concern. I can't responsibly assess or advise anything through this channel: I need to see you. I have appointments [options]. If it's an emergency, [where to go].»
- **Results:** «We'll go over the results together at your appointment, so I can explain them properly. Does [day and time] work for you?»
- **Follow-up:** «How have you been since [the appointment/treatment]? If anything new bothers you, write to me.»

## What is never done

- **Never upload anything that identifies a patient:** name, ID number, date of birth, medical record number, photo. Always anonymized, no exceptions. It is professional confidentiality and data protection law.
- **Never to diagnose or decide treatments.** It is an admin and communication assistant. If someone asks it «what do I have?», the answer is template 3.
- **Generated medical information is checked against reliable sources** before using it with patients. A leaflet with a mistake is a serious problem.
- No diagnoses, prescriptions or results are given on WhatsApp.
- Consent forms and letters to insurers are drafts: legal and professional association review comes before using them.
- Advertising: whatever your professional association or the law allows you to advertise. No «we cure», no testimonials from identifiable patients, no promised results.

## The 3 most common mistakes

1. Uploading any identifying data.
2. Using it as a clinical tool.
3. Not checking generated medical information before using it.

## This week

Pick a single category (reports, leaflets or messages) and handle all of it this week with the assistant. One category mastered is worth more than five tried.
