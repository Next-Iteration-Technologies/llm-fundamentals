# QAC – Roadmap Meeting 12 Nov 2026 (research input)

> Facts from the QAC roadmap meeting of 12 Nov 2026, input for the SDLC skills. Not a spine artifact. Added in the redo of the QAC inception; `qac-context.md` is unchanged.
>
> Source: `mom-agent/samples/2026-11-12-qac-roadmap-transcript.md` (Teams transcript, machine-made, so wording is rough). Timestamps are offsets from the start of the recording, written as **MoM 12 Nov mm:ss** (or h:mm:ss). Nothing is copied from the transcript except short quotes.
>
> Meeting content: do not commit this file to a shared repository without checking the rule in `mom-agent/AGENTS.md` (meeting content stays in gitignored folders).
>
> *(to be validated)* = said in the meeting but not confirmed, or my reading.

## 1. People in the meeting (by role)

| Role | In this meeting | Source |
|------|-----------------|--------|
| LoDA Manager (Balaji) | Highest-level stakeholder; states the need for QAC | User input |
| Two leads under the LoDA Manager | Not present as speakers; named in the greeting | User input; MoM 12 Nov 6:12 |
| QAC build team (Monika, Akshay, Durga) | Present the options, timeline and DC use case | User input |

## 2. What the LoDA Manager needs

- QAC is not only about documents or GDPR. The main focus is whether the defined **processes** are followed at each step. GDPR is one part of it. *(MoM 12 Nov 18:52, 19:19)*
- Some duties have no document behind them, for example user management (confirm the user list with the business) and the least-privilege model (role matrices approved by each business owner). *(MoM 12 Nov 17:16–18:16)*
- Today he tracks this "over the Excel sheets, over the emails" and in "a number of discussions"; it is "exhaustive" and he cannot track it. He wants to run it and see what has started and what is missing, daily or on demand. *(MoM 12 Nov 19:50)*
- He needs a **dashboard** that shows whether the process is followed, whichever system produces the data. *(MoM 12 Nov 22:12, 22:20)*
- If the steps are followed, the internal audit "should always be green"; the aim is to reduce the time spent maintaining and verifying. *(MoM 12 Nov 57:17, 58:31)*
- GDPR and process adherence are equally important; an external audit covers the whole portfolio. *(MoM 12 Nov 1:03:01–1:03:40)*
- It should be proactive: a system that watches Jira events ("pivots"), tells the owner what must happen for each event, and shows red or green per demand on the dashboard. *(MoM 12 Nov 6:12, 10:47, 55:15–55:42)* Example from Balaji: before development starts the design must exist; before testing the test cases must be approved. *(MoM 12 Nov 10:47)*
- The build team's view that "proactive" is only how often a check runs (MoM 12 Nov 56:08) was **not** taken as the definition. *(User input, 2026-11-16)*
- He wants a baseline product that the team can extend, not a 30–40% product that cannot be used. *(MoM 12 Nov 29:18)*

## 3. Who is responsible for what

- Proof is the responsibility of the product owner or stream lead. How they create it is their job. QAC's job is to find out whether it is done, "blindly". *(MoM 12 Nov 42:43, 43:42)*
- QAC must catch a blank document uploaded as proof. *(MoM 12 Nov 43:03)*
- The process documentation already lists, for each activity, the documents, the owner, the source and the next activity. *(MoM 12 Nov 1:01:31)*
- For DC, the demand data is stored in a database and in Jira, and documents in a shared drive. Balaji wants documents in CSP or Jira, not OneDrive, and asks whether two sources are needed. *(MoM 12 Nov 33:07–35:19)*

## 4. Boundaries stated in the meeting

| Topic | Said | Source |
|-------|------|--------|
| Systems QAC reads | Jira and CSP only; "everything should go through Jira"; QAC should not go to email | MoM 12 Nov 38:06, 47:26 |
| Evidence that is an email or a vault URL | Provide it as a document in CSP; someone captures it | MoM 12 Nov 42:08 |
| Images and screenshots | Human in the loop for now; OCR later, quality to be checked | MoM 12 Nov 48:16, 49:17 |
| Content depth | The system cannot check whether a user guide is accurate; it can show that it exists; a person verifies | MoM 12 Nov 49:54 |
| When QAC acts | **Decided (user input, 2026-11-16): proactive, triggered by Jira events.** Raised in the meeting: the build team preferred a human-triggered check, for example monthly, and called monitoring of every system very large; Balaji said proactive or reactive is fine as long as it shows the state | MoM 12 Nov 6:12, 14:40, 15:00–16:32, 1:00:30 |
| Formal audit | Part B: a formal run once a year, separate from the proactive system *(user input, 2026-11-16)* | PRD §3 |
| First scope | The steps of the DC process only; other processes later, one by one *(user input, 2026-11-16)* | MoM 12 Nov 39:15, 40:50 |
| How to build | Build team: build the framework from real work, not in isolation. Balaji: build a framework from the two given processes (DC and CSP) | MoM 12 Nov 1:04:19–1:05:43 |
| Assumptions | Balaji asked for a list of assumptions, dependencies and out-of-scope items | MoM 12 Nov 50:33 |

## 5. Disagreements and open points

1. The build team believes watching every system would take a year or more and 2–3 months just to analyse. Balaji wants visibility across the process. *(MoM 12 Nov 14:40, 26:37)*
2. DC and the CSP process are the two processes named for the first scope. Whether GDPR rules and process rules are one problem or two is unresolved; two build-team members said they were confused. *(MoM 12 Nov 1:05:38–1:07:04)*
3. Timeline: the plan is already over 21 Dec and goes into January with DC added. To be reviewed on the Monday call. *(MoM 12 Nov 51:08–52:18)*
4. About 145 applications are in operation; new demands and development until handover are about 30–40% of daily BAU. *(MoM 12 Nov 59:04–59:50)* *(Balaji's estimate)*

## 6. Next steps agreed

- A planning call on Monday (the build team is in the office that week). *(MoM 12 Nov 51:40, 1:07:33)*
- The next day, the build team starts real work: a skill that turns regulations into rules, and one more fundamental item. *(MoM 12 Nov 1:08:46)*
- The build team lists assumptions, dependencies and out-of-scope items for Balaji. *(MoM 12 Nov 50:33)*
