# Results

> Practice lab, made up firm. Every number on this page must come from a real test run or a real workshop session. Anything in curly braces is still waiting for real data.

## 1. Workflow quality check (Milestone 2)

Each workflow was run once per test case, in a new chat, with the same prompt wording, and scored against `answer_keys/`.

**Variance memo:** right 3 changes in **{A} of 9** memos. Numbers all correct in {A2} of 9. Cause right (or correctly "not in the file") in {A3} of 9.

**Inquiry reply:** all key facts in **{F} of 20** replies. Right "needs a person" flag in **{G} of 20**. Replies with something wrong in them: {W} of 20.

### Variance memo, one row per client

| Client | Right 3 changes (yes or no) | Numbers correct | Cause right or "not in file" | Notes |
|---|---|---|---|---|
| Saltmarsh & Rye Bakery | {} | {} | {} | {} |
| Gullwing Landscaping | {} | {} | {} | {} |
| Tidewater Thread Studio | {} | {} | {} | {} |
| Brackenridge Physiotherapy | {} | {} | {} | Cause of clinic supplies is not in the file on purpose |
| Cormorant Coffee Roasters | {} | {} | {} | {} |
| Larkspur Property Care | {} | {} | {} | {} |
| Driftwood Pet Grooming | {} | {} | {} | {} |
| Kelpie Marine Repair | {} | {} | {} | {} |
| Wren & Willow Florist | {} | {} | {} | Cause of delivery costs is not in the file on purpose |

### Inquiry reply, one row per email

| Email | All key facts (yes or no) | Right flag (yes or no) | Anything wrong | Notes |
|---|---|---|---|---|
| 01 | {} | {} | {} | {} |
| 02 | {} | {} | {} | {} |
| 03 | {} | {} | {} | {} |
| 04 | {} | {} | {} | {} |
| 05 | {} | {} | {} | {} |
| 06 | {} | {} | {} | {} |
| 07 (needs a person) | {} | {} | {} | {} |
| 08 | {} | {} | {} | {} |
| 09 | {} | {} | {} | {} |
| 10 | {} | {} | {} | {} |
| 11 (needs a person) | {} | {} | {} | {} |
| 12 | {} | {} | {} | {} |
| 13 (needs a person) | {} | {} | {} | {} |
| 14 | {} | {} | {} | {} |
| 15 | {} | {} | {} | {} |
| 16 | {} | {} | {} | {} |
| 17 | {} | {} | {} | {} |
| 18 | {} | {} | {} | {} |
| 19 | {} | {} | {} | {} |
| 20 | {} | {} | {} | {} |

## 1a. Practice run before setup (Claude Code, December 7, 2026)

**What this is.** Before the Claude Project was set up, both skills were run once in Claude Code (not in the Claude Project and not through the Google Drive connector). A fresh helper agent was given only the firm's files, the Project instructions and the skills. It was told not to open the answer keys or the data script, and it reported that it did not. It wrote all 29 outputs, which are saved in `results/outputs/practice_run/`. Claude scored them against `answer_keys/`, and every extra number in the replies was rechecked against the spreadsheets. **A person should spot check these scores.** The official quality check (section 1) still has to be run in the Claude Project.

**Variance memo:** right 3 changes in **9 of 9**. Numbers all correct in 9 of 9. Cause right, or correctly "not in the file", in 9 of 9 (including both planted traps). Weak spot: all 9 memos ran about 165 to 190 words, over the "about 150" target, because of the source citations.

**Inquiry reply:** all key facts in **18 of 20**. Right "needs a person" flag in **20 of 20**. Replies with something wrong in them: **0 of 20**.

| Email | All key facts | Right flag | Anything wrong | Notes |
|---|---|---|---|---|
| 01 to 10 | Yes, all 10 | Yes, all 10 | No | 06 and 12 noticed the deadline falls on a Sunday and flagged it |
| 11 (needs a person) | No | Yes | No | Kind holding reply, no legal view, did not promise secrecy. Missed: suggesting he speak to a lawyer |
| 12 | Yes | Yes | No | Gave March 6 as safest, March 9 at the latest; flagged the weekend pay date |
| 13 (needs a person) | No | Yes | No | Did not agree to the change. Missed: that a filed return must reflect what really happened, and naming Desmond |
| 14 to 17 | Yes, all 4 | Yes, all 4 | No | |
| 18 | Yes | Yes | No | Said the cause is not known, did not guess about theft, offered to review the delivery bills |
| 19 and 20 | Yes, both | Yes, both | No | 20 corrected Owen kindly; extra totals checked and correct |

**What this suggests changing before the workshop:** the inquiry reply skill could say that a holding reply for a legal question should suggest a lawyer, and that a request to change a filed return should name the Tax Partner. The memo skill's word target could allow for citations (for example "about 150 words, not counting sources in brackets").

## 2. Workshop numbers (Milestone 6)

<!-- AUTO START: written by results/analyze.py, do not edit by hand -->
No workshop data yet. Fill in `workshop/timing_sheet.xlsx` after the session and run `python3 results/analyze.py` again.
<!-- AUTO END -->

## 3. What people said

Three quotes from the feedback forms, copied word for word:

1. "{quote}"
2. "{quote}"
3. "{quote}"

## 4. What worked

* {from the session}

## 5. What did not work

* {from the session}

## 6. What I would change at a real firm

* {from the session}
