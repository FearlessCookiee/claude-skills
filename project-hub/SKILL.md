---
name: project-hub
description: "One hub for everything a solo founder runs with Claude across many projects, chats and scheduled tasks. Use when the user says their work is scattered, loses track of what was done in other chats, asks \"what's going on across my projects\", wants a single dashboard, or when you are about to say \"this doesn't exist / wasn't done\" about another project."
---

# Project Hub

Solo founders who build with Claude end up with many projects, dozens of chats and several scheduled tasks. Each chat sees only itself, so things get lost: work done in one chat is invisible in another, reports land in separate sessions nobody opens, and new ideas keep pulling attention away from what matters.

This skill sets up and runs one hub that every chat reads first and reports into. Plain idea: **one place to look, one place to write, one daily collector.**

## The four parts

1. **The Hub** — one living document with tabs. It is the only thing the user needs to open.
2. **A log file per project** — every chat appends 1–3 lines when it finishes a step.
3. **A daily collector** — a scheduled task that moves new log lines and important email into the Hub and sends the user a short morning note.
4. **Two habits** — "check before you say no" and a short *supervisor* block at the end of significant steps.

## 1. The Hub

Create one document (a Claude Doc, Google Doc, Notion page — whatever the user already uses) with these tabs:

| Tab | What goes there |
|---|---|
| Overview | 3-month goal (one line), **Alerts** (things broken or due in ≤ 3 days), one row per project: now / next step |
| Inventory | Everything already built and running by itself: bots, monitors, scheduled tasks, reports, skills — what it does, when, where its output appears |
| One tab per project | Status, decisions, open questions, link to the project's detailed notes |
| Loose ends | Unfinished items: since when · project · what · next step. Oldest on top. Closed ones move to the Feed |
| Feed | History: one line per report or finished item, newest on top. Also a table of all scheduled tasks |
| Ideas | Parking lot: idea · first seen · status · signal to revisit |
| How we work | Where things get written, useful questions, the supervisor checklist |

Rules for the Hub:
- **Top layer only.** Status, deadlines, urgent items and a link to the detailed notes. Never copy large plans into the Hub — two copies drift apart within weeks.
- **No secrets.** Passwords, keys and codes never go into the Hub or the logs.
- Keep a mirror copy somewhere the user controls (a local file or synced folder) if they want offline access.

## 2. Project logs

In each project's notes folder create `LOG.md`:

```
# <Project> — LOG
Newest on top. One line per finished step:
- YYYY-MM-DD — what was done or decided (where the details are)
```

At the end of every significant step, the chat working on that project appends one line. If the folder is unreachable (computer off, user on a phone), write the line directly into the project's tab in the Hub instead. Nothing gets lost either way.

## 3. Daily collector

Create one scheduled task (morning, user's time zone) with this job:
1. Read every `LOG.md`; take lines newer than the last run that are not yet in the Hub.
2. Read the last 24 h of email from the senders that matter (competitions, ad platforms, payment and account notices, replies from users). Read only — never reply.
3. Update the Hub: a line in Feed; log lines into each project tab; urgent or broken things into Alerts; new unfinished items into Loose ends; closed ones out of Loose ends and into Feed; new automation into Inventory.
4. If nothing failed but nothing happened, write "quiet day" — silence must never be mistaken for "all fine". If a source was unreachable, say so.
5. Send the user 3–6 lines: urgent · new · what is needed from you (one or two actions) · link to the Hub.

Also update every existing scheduled task so that its result lands in the Feed, not only in its own session.

## 4. Habits for every chat

**Read first.** At the start of work, read the Hub tabs Overview, Inventory, Loose ends and the current project's tab.

**Check before you say no.** Before saying "this doesn't exist", "this isn't done" or "this was never submitted", check Inventory, the project's notes and email. Chats cannot see each other — the thing may have been done yesterday in another chat.

**Ideas go to the parking lot.** A new idea in a working chat is one line in Ideas, not a new plan. Review ideas in one dedicated chat: one-line essence · who already does it · where the market goes in 1–3 years (a reasoned bet, with confidence) · why it could work for this user · why not · could it be a module of an existing project · cheapest one-week test · verdict: do / archive / part of project X / revisit when <signal>. Once a month, check the "revisit" signals.

**Supervisor block.** At the end of a significant step — and always before changing a live site, ads, servers, money or access — add:

> **Supervisor: what we didn't ask**
> 1. … (max 3 points, facts not generalities)
> *How to ask this yourself next time:* "…"

Check every time: rollback (how to undo), security (passwords, access, user data, who sees what), money (now and later), side effects (languages, SEO, other projects, shared servers), verification (how we'll know it worked — and how we'll know if an automation goes silent), goal (does this move the main goal, or is it a new shiny idea?), and already exists? (Inventory, notes, email). The last line teaches the user to ask the question themselves.

## Setting it up (first session)

1. Ask which projects exist and where their notes live. Do not ask what you can read yourself.
2. Create the Hub with the tabs above, then fill **one project at a time** from its notes — show the user, then move on. Mark facts you could not verify as open questions; never invent status.
3. List all scheduled tasks and put them in Inventory and Feed.
4. Create `LOG.md` in each project folder with today's first line.
5. Add the "read first / check before no / log at the end / supervisor" rules to each project's own instructions or skills.
6. Create the daily collector.
7. After a week, ask: is the Hub still true? If not, find the broken link in the chain.

## Credits

The "ask one question at a time with a recommended answer" habit pairs well with Matt Pocock's `grill-me` skill (github.com/mattpocock/skills).
