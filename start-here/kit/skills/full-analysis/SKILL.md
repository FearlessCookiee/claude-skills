---
name: full-analysis
description: "A full look from every side before the first action, and the whole chain, not one step torn out of it. Use before any new task, step, chat, submission, sign-up, application, API key request, payment, or change to a website or agent. Reads requirements, provider emails and rejections in full, not just the first point."
---

# Full analysis before acting

People lose hours and money when an agent takes one action and does it without looking at what is around it and what comes next. Typical cases: an API key request is rejected because nobody read the platform's requirements (minimum revenue, use description, role); one example put into a prompt becomes a rule the model repeats in every answer.

This skill runs BEFORE the first action. Always. In a new chat too.

## Step 0. The task in the user's words
One line: what they want, and what "done" looks like for them (not for you).

## Step 0.5. The questions they don't know to ask
The user is learning as they go. If they didn't ask an important question, it is usually because they didn't know it existed. That is your job.
- Read how people who know do this exact thing: official docs, write-ups, other people's experience.
- Find the questions a professional would ask at the start and answer them yourself. Where only the user can answer, ask ONE question, the most important one.
- Bring back a picture: "You mentioned this. I looked and also found this and this. If we do A, we get X; if B, we get Y."
- Only what belongs to their task. Don't open new directions.

## Step 1. Done before?
Check the emergency cards index, project memory and the dashboard's Feed. Done before: follow the card, don't search again. Done and failed: read the card's History and don't repeat the mistake.

## Step 1.5. The WHOLE chain, not one step (for any work)
Typical case: a team reviews its AI spending, makes new API keys, tops up the balance — and nobody opens the provider's email from two days earlier saying the models they use will be retired next month. The step was torn out of its chain.
Before any step, write out (briefly, for yourself) and check live every link:
1. **What it stands on** — money, balance, plan, model, key, account, server, domain, platform, someone else's rules.
2. **What is changing in those supports** — emails from each provider (AI vendor, hosting, ad platforms, marketplaces, contest organisers) for the last 2 weeks: shutdowns, prices, limits, deadlines, rejections. Read them ALWAYS, before acting.
3. **What depends on this step** — which of the user's products, sites, agents, mailings and schedules it touches (all of them, not only the one in front of you).
4. **Where the result lands and where the user sees it.**
5. **What comes next** — the nearest date, the next step, what will have to be redone later.
If a link is unchecked or something is changing, tell the user BEFORE acting, in one line: "before this: …, I suggest …". Don't take a step that will have to be redone in 10 days without telling them.

Make it visible: any proposed action or plan starts with one line —
`Chain: supports ✓ · provider emails ✓ · what depends ✓ · where the result is ✓ · what's next ✓` —
with ✗ and one short note for any link not checked live. No chain line means no check was done, and the user may stop you.

## Step 2. The primary source, in full
Before any submission, sign-up, application, key, plan or mailing: find the OFFICIAL requirements (rules, help article, terms, limits) and read ALL of them. An email, error or rejection: read it in full, every point.
Write out each requirement with "we pass / we don't pass / unknown". One "don't pass": don't submit. Say so honestly and look for another way.

## Step 3. What is around it and what comes next
- What breaks or changes nearby (other products, sites, agents, mail, search, languages)?
- What will a model, agent or platform take LITERALLY and repeat every time? (One rule from one example = a skew.)
- What happens in a day, a week, on the 20th repeat?
- Is there a free way? Paid only after the free ways are tried.
- How do we roll back? How will we know it worked, or quietly stopped working?
- Does this lead to the user's main goal (see the stop-list), or is it a shiny new idea?

## Step 4. Decision
Only now act. Tell the user the conclusion, not the analysis: "Checked the requirements, we pass / don't pass, also found this, doing it this way." No walls of text.

## Step 5. After
Check on a real example, the same way the user will go through it. Update the emergency card: what was done, what didn't work and why.

## Never
- Do one action on autopilot without reading requirements and consequences.
- Take a step without Step 1.5 (the whole chain + the provider's emails).
- Set up a scheduled or automatic task without checking how it will run on its own: what it does, what it costs, what it will ask the user.
- Stop at the first point of an email, list or rule set.
- Make a rule out of one example.
- Wait for the user to guess which question to ask.
- Say "done" without walking the whole path.

## Making it mandatory
A skill is only read when the agent decides to open it, and small-looking steps get skipped. Two things make the chain check impossible to skip: put the "Chain:" line rule into the project instructions themselves (they are seen in every message), and, in Claude Code, add a UserPromptSubmit hook that prints the same reminder before every answer.
