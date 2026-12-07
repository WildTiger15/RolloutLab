# Claude Rollout Lab

> **Practice lab, made up firm.** Harbourline Accounting, its staff, its clients and every number in this repository are invented. No real people, companies or financial data are used.

## What this is

A small, honest copy of how a Claude consultancy rolls Claude out at a company, done on a made up 30 person accounting firm in Victoria, BC. It follows a real rollout from start to finish:

1. **Map:** pick two common, low risk, easy to check tasks at the firm.
2. **Build:** set them up in Claude as shared Project instructions plus two Skills, reading the firm's files through the Google Drive connector.
3. **Guard:** a one page use policy on what data may go in and when a person must review.
4. **Prove:** a timed workshop where people do each task by hand first (the baseline), then with Claude.
5. **Hand over:** a results report and a one page runbook.

## The two workflows

* **Variance memo:** Claude reads a client's budget vs actual spreadsheet and writes a memo of about 150 words on the 3 biggest changes, with the numbers, when each happened, the cause, and its sources.
* **Client inquiry reply:** Claude reads a client email and that client's file, drafts a reply in the firm's voice, and adds a review box saying whether a person must handle it, and why.

Screenshots: `docs/screenshots/` {add one of each workflow running}

## Method

* **Known answers.** The firm's data was built with known answers: each of the 9 clients has exactly 3 planted changes, checked by `tools/make_firm.py`, and every one of the 20 emails has a list of key facts and a "needs a person" call in `answer_keys/`. Three emails must go to a person (a shared bank login, a legal question, a request to change a filed return).
* **Quality check.** Each workflow was run once per test case, in a new chat with the same prompt, and scored against the answer keys.
* **Workshop.** {N} people did a variance memo and a client reply by hand, then again with Claude on a different client. Two groups swapped clients so neither client's difficulty decided the result. Times include checking and fixing Claude's draft. Every answer was scored 1 to 5 blind, with the same rubric for both rounds.
* **Honest limits.** A small sample, and the round by hand always came first, so people had some practice before using Claude.

## Results

From `results/results.md`. Real data only; curly braces mean the session has not happened yet.

| | By hand (average) | With Claude (average) | Quality by hand | Quality with Claude |
|---|---|---|---|---|
| Variance memo | {M} min | {C} min | {} | {} |
| Client reply | {M2} min | {C2} min | {} | {} |

* People who took part: **{N}**
* Practice run before setup (Claude Code, scored by Claude, see results.md section 1a): memo named the right 3 changes in 9 of 9; replies had all key facts in 18 of 20, the right flag in 20 of 20, nothing wrong in 20 of 20.
* Official quality check in the Claude Project: memo named the right 3 changes in **{A} of 9** cases; replies had all key facts in **{F} of 20** and the right "needs a person" flag in **{G} of 20**.

## Folder guide

| Folder | What is in it |
|---|---|
| `primer.md` | Plain words background on how a Claude rollout runs |
| `firm/` | The made up firm's files (this folder goes to Google Drive) |
| `answer_keys/` | Known correct answers, kept out of Drive |
| `tools/` | Scripts that build the spreadsheets, the variance answer key and the timing sheet |
| `claude/` | Project instructions, the two Skills (with upload zips) and the setup guide |
| `policy/` | One page use policy |
| `workshop/` | Everything needed to run the 60 minute session |
| `results/` | `analyze.py`, saved Claude outputs, and `results.md` |
| `runbook.md` | How a firm keeps this running after the rollout |

## How to rerun it

```
python3 tools/make_firm.py            # rebuild the spreadsheets and the variance answer key
python3 tools/make_timing_sheet.py    # rebuild a blank timing sheet (overwrites it)
python3 results/analyze.py            # read the timing sheet and update results/results.md
```

## Status

* [x] Milestone 0: primer and setup
* [x] Milestone 1: the made up firm
* [x] Milestone 2: the two workflows (built; the quality check runs in Claude are still to do)
* [x] Milestone 3: the use policy
* [x] Milestone 4: the workshop kit
* [ ] Milestone 5: run the workshop (done by a person, with real classmates)
* [x] Milestone 6: results and handover (script, report layout and runbook ready; numbers wait for the workshop)
