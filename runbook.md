# Runbook: keeping Claude running at Harbourline

> Practice lab, made up firm. One page for whoever looks after Claude at the firm after the rollout.

## Who owns what

| Who | Looks after |
|---|---|
| **Jordan Pike, Practice Manager** | Owns the practice day to day: the Claude Project, the skills, the use policy, the mistake log, and who has access. |
| **Eleanor Vasquez, Managing Partner** | Approves new workflows, new connections and policy changes. |
| **Each client manager** | Reviews every client facing draft from their team, and reports mistakes. |
| **One "Claude champion" per team** | First person to ask for help. Collects ideas for new workflows. |

## Every week (10 minutes)

* Read any mistakes reported that week. Fix the skill or the instructions if the same mistake happens twice.
* Check new staff have access and have read the use policy.

## Every month (30 minutes)

* Look at how much each workflow is used, and ask two or three users how it is going.
* Spot check five drafts against their source files: are the numbers right, are sources cited, is the "needs a person" flag right?
* Note anything that is slower or worse than doing it by hand.

## Every 3 months (1 hour)

* Review the use policy with the Managing Partner. Update it, change the "last updated" date, and tell the team what changed.
* Decide whether to keep, change or retire each workflow, using the monthly notes.
* Pick at most one new workflow to try next.

## How to add a new workflow

1. **Pick the task.** It should be common, repeat often, be low risk, and be easy to check.
2. **Measure the baseline first.** Time a few people doing it by hand and score the quality, before anyone sees Claude's version.
3. **Write the known answers** for a set of test cases.
4. **Write the skill:** clear steps, a fixed output layout, and "say I am not sure" and "needs a person" rules.
5. **Test it** on every test case, one new chat each, and score it against the answers.
6. **Try it with a small group** for two weeks, timing and scoring as in the workshop.
7. **Approve or stop.** Keep it only if it is faster at the same or better quality. Add it to the use policy and tell the team.

## How to update the use policy

1. Write the change and the reason in one or two sentences.
2. Get approval from the Managing Partner.
3. Update `policy/use_policy.md` and its "last updated" date.
4. Tell everyone what changed, in one short email.

## If something serious goes wrong

Something wrong reached a client, or data went where it should not:

1. Stop using the workflow involved until it is fixed.
2. The client manager contacts the client.
3. The Practice Manager logs what happened, fixes the cause, retests the workflow, and reports to the Managing Partner.
