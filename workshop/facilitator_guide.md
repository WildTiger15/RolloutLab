# Facilitator guide: 60 minute workshop

> Practice lab, made up firm.

You will need: this guide, `tasks.md`, `participant_handout.md`, `feedback_form.md`, `quality_rubric.md`, `timing_sheet.xlsx`, and the answer keys (for you only).

## The week before

* Recruit 4 to 6 people. Put half in Group A and half in Group B, and give each person a code: P1, P2 and so on. Write the codes on the timing sheet.
* Make sure every participant can open the Harbourline Project in Claude, with the Google Drive connector and both skills working. Test one participant's setup end to end.
* Share the Drive folder **without** the answer keys.
* Make a blank answer document for each person and each task (4 per person), named only with their code and a number.
* Run the quality check yourself first (see `claude/setup_guide.md`), so you know what Claude gets right on its own.

## On the day, before people arrive

* Open a large count up timer on a shared screen.
* Open the timing sheet.
* Print the handout and the feedback form, or have the links ready.

## Minute by minute

| Time | What happens | What you say or do |
|---|---|---|
| 0 to 5 | **Welcome** | "Thanks for coming. Everything today is a made up firm, no real data. We will do two short tasks by hand, then the same kind of tasks with Claude, and I will time both. I am timing the tasks, not you. Your times use a code, not your name." Hand out the handout. Show where the files are. |
| 5 to 17 | **Round 1, memo, by hand** (12 minutes at most) | Tell each group their client (see `tasks.md`). Start the timer. When someone finishes, they write the time on screen next to their code; you copy it into the timing sheet. At 12 minutes, everyone stops. |
| 17 to 25 | **Round 1, reply, by hand** (8 minutes at most) | Same again with the emails. Stop at 8 minutes. |
| 25 to 30 | **Demo** | Show Claude on Gullwing Landscaping and email 02. Show three things: Claude reading the Drive files, the sources it cites, and the review box. Say: "Claude writes a draft. You are still the one who checks it and decides what gets sent." |
| 30 to 42 | **Round 2, memo, with Claude** (12 minutes at most) | Each group gets their second client. The clock runs from when they start typing to Claude until they are happy with the final version, including their checking and fixing. |
| 42 to 50 | **Round 2, reply, with Claude** (8 minutes at most) | Same with the second email. |
| 50 to 60 | **Feedback and discussion** | First 3 minutes: everyone fills in the feedback form on their own. Then ask: "Where did Claude help? Where did you have to fix it? Would you trust it at a real firm? What would make you trust it more?" Write down quotes word for word. |

## Rules to keep it fair

* Same people, same time limits, same files and tools in both rounds. The only difference is Claude.
* No talking about answers until the discussion.
* Time to the nearest half minute. If someone hits the limit, write the limit and mark "not finished". Do not let anyone run over.
* If Claude or the connector breaks for someone, write it in the Notes column and keep going. Do not quietly drop their row.

## After the session

1. Check every row of the timing sheet is filled in.
2. Score every answer blind with `quality_rubric.md`, then put the scores in the sheet.
3. Run `python3 results/analyze.py`.
4. Add three quotes and what worked, what did not, and what you would change to `results/results.md`.
