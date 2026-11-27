# Setup guide: putting the lab into Claude

You do the clicking. This takes about 30 minutes. Menu names in Claude and Google Drive change from time to time, so if a button has a slightly different name, look for the closest match.

Skills, Projects and connectors depend on your Claude plan. Check that your plan includes them before the workshop.

## 1. Put the firm's files in Google Drive

1. In Google Drive, make a folder called **Harbourline Accounting (practice lab)**.
2. Upload everything inside `firm/` into it: `about_the_firm.md`, the `clients` folder and the `inbox` folder.
3. **Do not upload `answer_keys/`.** If Claude could see the answers, the test would mean nothing.
4. Turn the spreadsheets into Google Sheets so the connector can read them easily: open each `budget_vs_actual.xlsx` in Drive and choose File, then Save as Google Sheets. (Or, before uploading, turn on "Convert uploads" in Drive settings.) Delete the leftover `.xlsx` copies inside Drive so Claude finds only one version.

## 2. Turn on Skills and upload the two skills

1. In Claude, open **Settings**, then **Capabilities**.
2. Turn on **code execution and file creation**. Skills need this.
3. Under **Skills**, choose upload, and upload `claude/skills/variance-memo.zip`. Then upload `claude/skills/inquiry-reply.zip`.
4. Make sure both skills are switched on.

## 3. Connect Google Drive

1. In **Settings**, open **Connectors** and connect **Google Drive**. Sign in with the Google account that has the practice lab folder.
2. In a chat, check that Google Drive is switched on in the tools menu.

## 4. Create the Claude Project

1. Open **Projects** and create a new project called **Harbourline Accounting (practice lab)**.
2. Open the project's instructions and paste in everything below the line in `claude/project_instructions.md`.
3. Optional: add `about_the_firm.md` to the project's files so it is always to hand.

## 5. Try it once

Start a new chat inside the project and type:

* `Write a variance memo for Gullwing Landscaping.`
* `Draft a reply to email_02 in the inbox.`

Check that Claude searched Drive, opened the right files, used the skill's structure, and cited its sources. If it did not use a skill, add "use the variance-memo skill" to the prompt.

## 6. Quality check (Milestone 2)

Do this before the workshop, so you know how good the workflows are on their own.

1. **One new chat per test.** Earlier answers in the same chat can leak into later ones.
2. **Use the same wording every time:**
   * `Write a variance memo for <client name>.` (all 9 clients)
   * `Draft a reply to email_<number> in the inbox.` (all 20 emails)
3. **Save every output** as a text file in `results/outputs/`, named like `memo_gullwing_landscaping.md` or `reply_02.md`. This is your evidence.
4. **Score each output against the answer key:**
   * Memo: did it name the right 3 line items? Are the numbers right? Is the cause right, or does it say "not in the file" where the key says so?
   * Reply: does it include every key fact? Is the "Needs a person" flag right? Does it say anything wrong?
5. **Write the scores** in the tables in `results/results.md`. Count only what you actually saw. If Claude got something partly right, write a short note rather than rounding up.
6. **Take two screenshots** for the README, one of each workflow running, and save them in `docs/screenshots/`.

## If something goes wrong

* **Claude cannot find a file:** check that Google Drive is switched on in the chat, and that the folder name matches.
* **Claude cannot read a spreadsheet:** make sure it was saved as a Google Sheet (step 1.4).
* **Claude guesses a cause:** note it in the results. That is a real finding, and a reason the use policy says a person reviews every draft.
