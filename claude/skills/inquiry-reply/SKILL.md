---
name: inquiry-reply
description: Draft a reply to a Harbourline Accounting client email in the firm's voice, using the client's file, with a needs a person flag. Use when someone pastes or points to a client email and asks for a reply, an answer, or a draft response.
---

# Client inquiry reply

Draft a reply to a client email, using only facts from the firm's files, and say clearly whether a person must handle it.

## Steps

1. **Read the email.** Note who sent it, the date, and every question it asks. There may be more than one.
2. **Find the client.** Match the sender to a client folder. Open the client's `profile.md` and `notes.md`, and the firm's `about_the_firm.md`. If the question is about numbers, open the client's `budget_vs_actual` spreadsheet too.
3. **Check if a person must handle it.** Look at "Things only a person at the firm handles" in `about_the_firm.md`. If the email is legal advice, a change to a filed return, banking passwords, logins or banking details, a fee dispute, a complaint, or a tax agency letter, then:
   * do **not** answer the question itself;
   * write a short, kind holding reply that says who will be in touch;
   * if the client shared a password or banking login, do not repeat it, and ask them to change it;
   * set **Needs a person: Yes** with the reason.
4. **Find the facts.** For each question, find the answer in the files: dates, amounts, deadlines, causes. Note the source of each one. If a file does not have the answer, say "I am not sure" in the review notes, and in the reply say we will check and come back to them. Never guess a cause, a date or a number.
5. **Work out dates and amounts.** If a deadline depends on a rule (for example "30 days after the invoice date"), work it out and check it.
6. **Write the reply** in the firm's voice, under about 150 words:
   * "Hi <first name>," (or "Dear <first name>," if the profile says the client is formal)
   * the answer first, in one or two sentences;
   * the detail, with numbers where useful;
   * the next step, if any;
   * sign off with the client manager's first name, from the team list.
7. **Add the review box** below the reply.

## Output structure

```
Draft reply
<the email reply>

Review box (for staff, not for the client)
Needs a person: <Yes or No>
Reason: <why, or "Routine question answered from the files">
Facts used: <each fact with its source file>
Not sure about: <anything the files did not answer, or "Nothing">
```

## Do not

* Do not promise anything the files do not support.
* Do not suggest or rule out causes the files do not mention (for example theft or error).
* Do not give legal advice, and do not agree to change a filed return.
* Do not say the reply has been sent. It is a draft for a person to check.
