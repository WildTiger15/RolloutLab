# Project Plan: Claude Rollout Lab

## What this is (read first)

Claude Rollout Lab is a small, honest copy of how a Claude consultancy rolls Claude out at a company, done on a made up firm so no real client data is involved.

1. A practice workspace for a made up 30 person accounting firm, "Harbourline Accounting" in Victoria, BC: realistic but fake client files, emails and spreadsheets.
2. Two real workflows built in Claude on top of those files:
   * **Workflow A: monthly variance memo.** Claude reads a client's budget vs actual spreadsheet and drafts a short memo explaining the biggest changes, citing the numbers.
   * **Workflow B: client inquiry reply.** Claude reads a client email plus that client's file and drafts a reply in the firm's voice, flagging anything it is unsure about for a person to check.
3. Each workflow is packaged as a Claude Skill plus shared Project instructions, and reads the files through the Google Drive connector.
4. A one page use policy: what data can and cannot go into Claude, and when a person must review.
5. A hands on workshop where 4 to 6 classmates do each task by hand first (the Day 0 baseline), then with Claude, and I measure the difference.
6. A short results report and a one page runbook, like the handover a real rollout ends with.

This project is mostly files, writing and measurement, not a big code base. Claude Code's job is to generate the fake firm, write the skills and documents, build the timing sheets, and analyze the results.

## Ground rules for Claude Code (follow strictly)

* Work one milestone at a time. Finish it, show me the output, then wait for me to say continue.
* Everything about Harbourline Accounting is made up. Use fake names, fake businesses and fake numbers. Never use real people, real companies or real financial data. Say "practice lab, made up firm" in the README.
* Never invent results. Workshop times, accuracy and feedback must come from real sessions, written to results/results.md. Use placeholders in curly braces until then. Always report how many people took part.
* Keep writing plain and short. The policy, runbook and workshop guide are for non technical people.
* No hyphens in any writing, except in "co-op". No acronyms in the documents for participants; write words out.
* The fake data must have known answers so I can check Claude's output (for example, the 3 biggest budget changes for each client are known in advance and listed in an answer key).
* I will be asked about this in an interview with a Claude consultancy founder. After each milestone, explain what you made and why, in plain words.
* Commit after each milestone with a clear message.

## Folder structure

```
rolloutlab/
  PLAN.md  README.md
  firm/                  the made up firm (upload this folder to Google Drive)
    about_the_firm.md    who they are, services, tone of voice, team list
    clients/             8 to 10 client folders, each with a profile, budget_vs_actual.xlsx and notes
    inbox/               20 fake client emails (.txt), mixed difficulty
  answer_keys/           known correct answers for each task (kept out of the Drive folder)
  claude/
    project_instructions.md   shared instructions for the Claude Project
    skills/variance-memo/SKILL.md
    skills/inquiry-reply/SKILL.md
  policy/use_policy.md   one page data and review rules
  workshop/
    facilitator_guide.md  minute by minute plan for a 60 minute session
    participant_handout.md
    tasks.md              the exact tasks people time
    timing_sheet.xlsx     one row per person per task: manual time, Claude time, quality score
    feedback_form.md      5 short questions
  results/
    analyze.py            reads timing_sheet.xlsx and writes results.md
    results.md
  runbook.md             how a firm would keep running this after the rollout
```

## Milestones

### Milestone 0: primer and setup
* One page primer for me in plain words: how a Claude rollout usually runs (map, prove, scale), what a baseline is and why it comes first, what Claude Projects, Skills and connectors are, what a use policy covers, and how to measure time saved fairly (same task, same people, average and median, small sample warnings).
* Create the folder structure and README stub.
* Done when: the primer exists and I understand it.

### Milestone 1: the made up firm
* about_the_firm.md: Harbourline Accounting, 30 people, services (bookkeeping, tax, advisory), the firm's tone of voice, and a short team list with fake names.
* 8 to 10 client folders: a short profile, a budget_vs_actual.xlsx with 12 months and about 10 line items, and a notes file. Build in clear patterns (a big jump in one cost, a missed revenue month, a one time expense) so each client has 3 known "biggest changes".
* inbox/: 20 fake client emails about real accounting questions (deadlines, missing documents, why a number changed, invoice questions). Mix easy, medium and tricky ones, including 3 that Claude should not answer on its own (for example legal advice, or a request to change filed numbers).
* answer_keys/: the 3 biggest changes per client, and for each email the key facts a good reply must include and whether it needs a person.
* Done when: the folder looks like a real small firm's files and every task has an answer key.

### Milestone 2: the two workflows
* claude/project_instructions.md: firm context, tone of voice, always cite the numbers or file used, say "I am not sure" instead of guessing, flag anything that needs a person.
* claude/skills/variance-memo/SKILL.md: steps for reading a budget_vs_actual file, finding the biggest changes, and writing a 150 word memo with a fixed structure.
* claude/skills/inquiry-reply/SKILL.md: steps for reading an email and the client's file, drafting a reply in the firm's voice, and a "needs review" flag with a reason.
* A short setup guide for me: how to create the Claude Project, add the instructions, upload the skills, and connect the Google Drive folder (I will do the clicking myself).
* Quality check: I run both workflows on every client and email. Compare each output with the answer keys and record in results/results.md how many memos named the right 3 changes and how many replies had all key facts and the right review flag.
* Done when: both workflows run in Claude on the Drive files and the quality numbers are recorded.

### Milestone 3: the use policy
* policy/use_policy.md, one page: what data can go into Claude (and what cannot, like client tax numbers or banking details in real life), which tools Claude can connect to, that a person reviews every client facing draft, how to report a mistake, and who owns the policy.
* Done when: a non technical person can read it in 3 minutes and know what is allowed.

### Milestone 4: the workshop kit
* workshop/tasks.md: 2 tasks (one variance memo, one inquiry reply) with matched difficulty for the manual and Claude rounds. Use different clients for each round so people do not just reuse their first answer.
* facilitator_guide.md: a 60 minute plan (5 minute intro, manual round timed, short Claude demo, Claude round timed, 10 minute discussion).
* participant_handout.md and feedback_form.md (5 short questions: how useful, how confident, what was confusing, would you use it, what is missing).
* timing_sheet.xlsx ready to fill in, plus a simple 1 to 5 quality score rubric based on the answer keys.
* Done when: I could run the session tomorrow with only these files.

### Milestone 5: run the workshop (I do this)
* I run the session with 4 to 6 classmates and fill in the timing sheet and feedback.
* Done when: the timing sheet has real data.

### Milestone 6: results and handover
* results/analyze.py: read timing_sheet.xlsx, report average and median manual time vs Claude time per task, the change in quality score, and how many people took part. Say clearly that the sample is small.
* results/results.md: the numbers, 3 quotes from feedback, what worked, what did not, and what I would change.
* runbook.md, one page: who owns the practice, how to add a new workflow, how often to review usage, and how to update the policy.
* README: what this is, the "made up firm" notice, the method, the results table, and screenshots of both workflows running.
* Done when: a Claude consultancy founder could read the README in 3 minutes and see the whole rollout, start to finish.

## Resume lines to fill (from results only, never guess)

* Built a practice workspace for a made up 30 person accounting firm and two Claude workflows on it (a monthly variance memo and a client inquiry reply) using shared instructions, skills and a Google Drive connector; the memo named the right 3 changes in {A} of {B} test cases
* Wrote a one page use policy and ran a hands on workshop with {N} classmates who timed each task by hand and with Claude, cutting average time from {M} to {C} minutes for the variance memo and from {M2} to {C2} minutes for the inquiry reply

## Cut order if time runs out

Cut in this order and tell me what was cut so I do not claim it: the runbook, the feedback form, Workflow B (keep the variance memo). Never cut the baseline, the answer keys, the use policy or the workshop.

## Things I must do myself

* Set up the Claude Project, upload the skills and connect Google Drive.
* Recruit 4 to 6 classmates and run the 60 minute workshop.
* Be able to explain without notes: why the baseline comes first, how I made the comparison fair, what the policy allows, and what I would do differently at a real firm.
