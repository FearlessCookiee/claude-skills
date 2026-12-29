---
name: start-here
description: "First-day setup for a new Claude user who is not a programmer but wants to understand AI, build their own things and earn from them. Two full scenarios: (A) the account has Claude Code Projects: a project with a coordinator that starts a thread per task; (B) no Projects yet: a chat Project with a pinned Coordinator chat that hands out ready prompts, one chat per task. Both get the same Pult dashboard (Claude Doc with tabs), project instructions with the user's own stop-list, memory, a base folder, emergency cards, a Graphify map to save limits and seven starter skills, each step only after the user's yes. Use when the user says \"start here\", \"set me up\", \"I'm new\", \"set up my workspace\"."
---

# Start here: set up a whole working system on day one

A new user gets Claude and a blank page. After a month of trial and error, people who stick with it end up with the same system: one dashboard for all projects, rules Claude reads first, a folder where everything is kept, cards for "how we set this up", a map so Claude doesn't reread everything, and a few skills that stop the usual mistakes. This skill builds that system in one sitting, from the user's own answers.

**Who it is for:** a solo person, not a programmer, with one or more projects, who wants to understand AI, build their own things and earn from them. Often talks to Claude by voice from a phone.

## The result must be exactly this (never substitute)

At the end the user has the same working system an experienced user has, not a lighter copy. There are two paths; the skill picks one in Step 1 (question 2) and never mixes them.

**First ask:** "Open https://claude.ai/code. Is there **Projects** in the left panel (or under More)?" Yes → Path A. No → Path B, and tell the user in one line: Anthropic turns this on for accounts gradually, they can join the waitlist at https://claude.com/form/projects; when it arrives, the same skill moves them to Path A.

### Path A: Claude Code Projects (coordinator + threads)
1. **A project** in Claude Code (Projects → New project) with the **project instructions** from Step 3.
2. The project's main chat is the **coordinator**: it talks to the user, starts a **thread** per task and reads the results. Never replace threads with "one long session" or with sub-agents.
3. **The dashboard ("Pult") as a Claude Doc with tabs**: Main, What already exists, one tab per project, Loose ends, Feed, Ideas, How we work.
4. **Project memory**: an index, one document per subject, the waiting list.
5. **The base folder** connected to the project: emergency cards, skills map, results per project, the **Graphify map**.
6. **The seven starter skills**, installed.

### Path B: no Claude Code Projects (as close to Path A as possible)
1. **A chat Project** on claude.ai (left panel → Projects → New project, name it "Pult" or the user's name for it) with the **project instructions** from Step 3 in its Instructions, and the coordinator instructions added (`kit/templates/coordinator.md`).
2. **The dashboard ("Pult") as a Claude Doc with tabs** (same tabs as Path A), with the Claude Docs connector on, so every chat in the project can read it and write its own Feed line. If Docs can't be turned on: `PULT.md` uploaded to the project's files, and the user re-uploads it weekly (say so).
3. **A pinned chat "Coordinator"** in the project. The user writes everything there. It gives the morning summary, keeps the Pult, and for every bigger task hands back a **ready prompt** to paste into a new chat in the same project (format in `kit/templates/coordinator.md`).
4. **One chat per task** in the same project: these are the threads. Each one reads the Pult first, does one task, and ends with a **result line** written into the Pult → Feed itself (or, without Docs, a line the user pastes back to the Coordinator).
5. **Memory**: the chat Project's memory if the account has it; otherwise `MEMORY.md` and `WAITING.md` in the base folder, which every chat reads via the folder.
6. **The base folder** + **Graphify map** on the computer, opened through the Claude desktop app (folder access only to it).
7. **One weekly scheduled task** (Scheduled in the desktop app): refresh the Graphify map, collect the week into the Pult Feed, list the two oldest loose ends.
8. **The seven starter skills**, installed.
9. **A one-screen guide for the user** (`kit/templates/how-to-use-path-b.md`) pinned in the Pult → How we work: what they do in the Coordinator, in a task chat, and once a week.

Rules for both paths:
- If you cannot do a step yourself (create the project, paste instructions, pin a chat, connect a folder, turn on a connector, install a skill), **don't swap it for something you can do**. Lead the user through it, one action at a time: "Press Projects → New project. Name it … . Done?" Then the next action.
- A fallback (a markdown dashboard, memory as files) only when the user confirms the feature isn't available, and say plainly what is missing and how to add it later.
- Don't ask the user to move sessions or folders around. Don't invent options they didn't ask for.

## Ground rules for this skill
- **One question at a time**, each with your recommended answer and one sentence why: "I suggest: … because …. Yes, or otherwise?" (the bundled grill-me method).
- **Nothing is created, installed, connected or requested without the user's yes for that step.** Show what you are about to do in one or two lines, then wait.
- **Bundled skills are files in `kit/skills/`.** Don't load or follow them during setup; they only start working after the user agrees to install them in step 6.
- **Access to one folder only** at the start: the base folder. Any other folder: ask where it is and why, look at its contents, explain, and request access only after a yes. One folder at a time.
- Never ask for passwords, keys or codes. Never write them into any file.
- Plain words. No jargon without a one-line explanation.

## Step 1. Interview (before building anything)

Ask in this order; skip a question when the answer is already obvious from what the user said. Write each answer down in a short draft as you go.

1. **Plan.** "Which Claude plan are you on: Pro ($20), Max ($100) or Max ($200)?" This sets the limit mode (see "Limit modes"). On Pro, say right away that light mode will be on and what it means in one line.
2. **Where you work.** "Do you have the Claude desktop app on a computer?" Recommended: desktop app + one base folder, phone for talking. Then the Projects check above → Path A or Path B. Without a computer: build the project, the Pult and memory now; postpone the folder, cards and Graphify, and say so.
3. **Who you are and the main goal now.** One or two lines in their words.
4. **First money.** "What amount do you want to earn first, and by when?" (e.g. "$200 by March"). This becomes line 1 of the stop-list; every step is measured by it.
5. **Projects.** For each project: name · what it is for · who the client is · where it lives (site, folder, repo, nothing yet).
6. **Languages** they work in. Work in other languages will not be offered.
7. **What annoys you in Claude's answers?** Collect their own words. Each becomes a stop-list line. Offer common ones as a recommendation: repeating ideas you said no to, paid tools before free ones, long lectures, calming phrases when you're upset, "done" without checking.
8. **How to talk to you:** informal or formal, short or detailed, voice or text, and the name they want to call Claude.
9. **Services already in use:** email, calendar, GitHub, website/hosting, ads, payment platforms, freelance sites. Only names, never logins.
10. **Base folder.** "Where should the base folder be, and what to call it?" Recommended: a short name on a disk with space, e.g. `D:\BASE` or `~/BASE`. Explain: everything Claude makes is kept there, and at first Claude can see only this folder.

Then show one summary on a single phone screen and ask "Build it this way?"

## Step 2. Base folder (first, always)
After the yes, ask for access to that one folder only, then create:
```
BASE/
  EMERGENCY/        cards: how each thing was set up and fixed
  SKILLS/           0_WHICH_SKILLS_WHEN.md
  MEMORY/           only if the project has no memory tools
  <PROJECT>/        one per project, with RESULTS.md (1–3 lines per step)
  .graphifyignore
```
Fill from `kit/templates/`: `emergency/*` → `EMERGENCY/`, `skills-map.md` → `SKILLS/0_WHICH_SKILLS_WHEN.md`, `graphifyignore` → `.graphifyignore`. Replace every `{{...}}`.

## Step 3. The Claude project and its instructions
1. If the user has no project for this yet, lead them: Path A → "claude.ai/code → Projects → New project"; Path B → "claude.ai → Projects → New project". Name it (for example "Pult"), and tell me when it's created. Path B: also create the chat "Coordinator" in it and pin it.
2. Fill `kit/templates/project-instructions.md` from the answers (Path B: add `kit/templates/coordinator.md` under it). The stop-list goes first, in the user's words. Add the limit rules for their plan.
3. Show the full text in the chat, ready to copy, and lead them: "Open the project settings → Instructions → paste this → save." If you can set instructions yourself with a tool, do so after a yes.
4. Connect the base folder to the project (the app asks the user to approve it). Only this folder.

## Step 4. The dashboard ("Pult") as a Claude Doc
Create a Claude Doc named by the user (default "Pult") with these tabs, in this order: **Main** (goal, 🔴 Alarms, projects), **What already exists**, **one tab per project**, **Loose ends**, **Feed**, **Ideas** (Parking + Reviewed), **How we work**. Use `kit/templates/dashboard.md` for what goes in each tab and fill what you know from the interview. Put the doc's link in the project instructions ("read the Pult first") and in memory.
If the Claude Docs connector is off, lead the user to turn it on (Settings → Connectors) and wait. Only if they say it can't be turned on: `BASE/DASHBOARD.md`, and say what is missing.

## Step 5. Memory and the waiting list
From `kit/templates/memory.md`: an index with pointers only, and `waiting.md` ("nothing hangs": every submission or reply we wait for gets a line at once). Use the project's memory tools if there are any; otherwise `BASE/MEMORY/`.

## Step 6. Starter skills (show the list, install after a yes)
Show this list with one line each and ask which to install (recommend all seven):

| Skill | What it does |
|---|---|
| right-skills-first | first in every chat: what the task needs, what is missing, recommends skills with a link, you install them yourself |
| like-a-human | plain talk, no templates or lectures, honest "I don't know" |
| project-hub | one dashboard for all projects, never "this doesn't exist" without checking |
| full-analysis | a full look before any new step; requirements and emails read in full |
| supervisor | "what we didn't ask", 3 points, before risky changes |
| idea-analyst | new ideas wait a week, then an 8-point review |
| grill-me | one question at a time with a recommended answer |

Install after the yes: Claude Code → copy each `kit/skills/<name>/` into `~/.claude/skills/`; Claude app/claude.ai → zip each folder and tell the user where to upload it (Settings → Capabilities → Skills), one at a time. Add each installed skill to `SKILLS/0_WHICH_SKILLS_WHEN.md`.

## Step 7. Graphify map (required: this is what saves limits)
Explain in two lines: Graphify builds a map of the base folder once, and every new chat reads its short report instead of all the files. Free, open source, runs locally. Then follow `kit/templates/emergency/2_GRAPHIFY.md` (now in `BASE/EMERGENCY/`) after a yes: install, first map, check. Warn before the first map how much limit it will cost (it reads the texts once). An empty new base is cheap: build the map now and refresh it weekly as files appear.

## Step 8. One weekly task (after a yes; required on Path B)
If the desktop app has scheduled tasks: one weekly task, e.g. Monday morning: refresh the Graphify map, collect the week into the dashboard Feed, list the two oldest loose ends. On Pro, weekly only, never daily.

## Step 9. Check, like a new person
Path A: start a new thread in the project; Path B: open the pinned Coordinator chat. Say "Good morning". It must: reread the instructions, read the Graphify report, give the morning summary (🔴 alarms · 🆕 new · ✋ waiting for you · 🕰 two oldest loose ends). Path B: also ask the Coordinator for one small task prompt, paste it into a new chat, and check that its Feed line lands in the Pult. Fix what didn't happen. Only then say "ready", and add the first line to the Feed: "{{date}} · system set up".

## Limit modes
Ask the plan first; set the mode in the project instructions.

**Light mode (Pro, $20), on by default:**
- One thread working at a time, no sub-agents. The coordinator starts the next thread when the last one is done.
- Read the Graphify report first; open files only when the report points to them.
- Read the dashboard by tabs, never the whole thing every time.
- One scheduled task, weekly, not daily.
- Supervisor and full analysis only before important steps, not every small reply.
- Before heavy work (a website, video, a big search, a first map) warn: "This will use a lot of limit. Go ahead?"
- Cheapest model for bulk reading.

**Normal mode (Max $100 / $200):** the same habits, softer: up to two threads at once, daily collector allowed, supervisor at the end of every significant step.

## Never
- Build before the interview summary gets a yes.
- Replace the project, its threads, the Claude Doc dashboard or project memory with a "simpler" substitute because it's easier for you.
- Ask for access to any folder other than the base folder without explaining why and getting a yes.
- Install, load or follow a skill, connector or package without a yes.
- Suggest paid tools before the free ways are tried.
- Write passwords, keys or codes anywhere.
