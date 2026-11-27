# Primer: how a Claude rollout works

A one page background for this project, in plain words.

## 1. The three stages: map, prove, scale

* **Map.** Talk to the people who do the work. List the tasks that eat time and repeat every week or month (writing memos, answering routine emails). Pick one or two that are common, low risk and easy to check. Do not start with the hardest or riskiest task.
* **Prove.** Build the workflow for those one or two tasks, then test it with real staff on realistic files. Measure time and quality before and after. This stage decides whether the firm keeps going.
* **Scale.** If the proof holds up, write it down (policy, runbook, training), name an owner, and add more workflows one at a time.

This project covers map and prove for a made up firm, and ends with the documents a real firm would need to scale.

## 2. The baseline, and why it comes first

A baseline is how long a task takes, and how good the result is, **without** Claude. It is measured first, before anyone has seen the Claude version.

Without a baseline, "Claude saves time" is just a feeling. With one, you can say "the memo took 22 minutes by hand and 8 with Claude, at the same quality". It also has to come first: once people have seen Claude's draft, their manual work is shaped by it, and the baseline is no longer clean.

## 3. Claude Projects, Skills and connectors

* **Project.** A shared workspace in Claude. It holds instructions every chat in it follows (who the firm is, its tone, its rules) plus reference files. Think of it as the standing briefing for a new hire.
* **Skill.** A folder with a `SKILL.md` file that teaches Claude one specific job, step by step (for example, "how we write a variance memo"). Claude loads it when the task matches. Skills keep the method the same no matter who asks.
* **Connector.** A link between Claude and another tool, such as Google Drive. With the Drive connector, Claude can find and read the firm's files directly, so nobody has to copy and paste.

Simple rule of thumb: the Project says **who we are**, the Skill says **how we do this task**, the connector says **where the files live**.

## 4. What a use policy covers

A short, readable page that answers:

* What data may go into Claude, and what never may (in real life: tax numbers, banking details, anything a client has not agreed to share).
* Which tools Claude may connect to.
* That a person reviews every draft before it reaches a client.
* How to report a mistake, and who owns the policy and updates it.

If staff cannot read it in a few minutes, they will not follow it.

## 5. Measuring time saved fairly

* **Same people, same kind of task.** Each person does the task by hand, then with Claude. This removes "fast person versus slow person" from the comparison.
* **Matched difficulty, different files.** Use a different client in the Claude round so nobody reuses their first answer, but make the two clients equally hard.
* **Count the whole job.** Claude time includes reading, checking and fixing the draft, not just waiting for it.
* **Check quality, not just speed.** Score both rounds against the answer key with the same rubric. A fast wrong memo is not a saving.
* **Report average and median.** The average shows the overall picture; the median is not pulled around by one very slow or very fast person.
* **Warn about the small sample.** With 4 to 6 people, the result is a useful signal, not proof. Always say how many took part, and never claim more than the data shows.
* **Name the known bias.** Manual always comes first here, so people are a little warmed up for round two. Matching difficulty reduces this but does not remove it; say so in the results.
