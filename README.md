# claude-skills

**Claude skills for people who are not programmers but want to build their own things with AI and earn from them.**

New to Claude? Install **[start-here](./start-here/SKILL.md)** and say *"Start here."* Claude asks you one question at a time, then sets up a whole working system in one sitting: a base folder, your own stop-list, a dashboard, memory, emergency cards, a map that saves your limits, and seven starter skills. Nothing is installed or opened without your yes.

![Day 1 without a system and day 1 with start-here](./assets/before-after.png)

Already working with Claude across several projects, dozens of chats and scheduled tasks? Each chat sees only itself, so work done in one chat is invisible in the next, and Claude sometimes says "that doesn't exist" about something you built last week. The other skills fix that, and help you decide what to work on next.

| Skill | What it does |
|---|---|
| [start-here](./start-here/SKILL.md) | First-day setup for a new user who is not a programmer. Two full scenarios: with Claude Code Projects (a coordinator that starts a thread per task) or without them (a chat Project with a pinned Coordinator chat that hands out ready prompts). Both get the same dashboard, project instructions with your own stop-list, memory, emergency cards, a Graphify map that saves limits and seven starter skills. Light mode on the $20 plan. Nothing is installed or opened without your yes. |
| [project-hub](./project-hub/SKILL.md) | One hub for all your projects, chats and scheduled tasks: a living dashboard, a short log per project, a daily collector that gathers everything into the hub, and a "check before you say no" habit. |
| [supervisor](./supervisor/SKILL.md) | A short "what we didn't ask" block at the end of big steps and before risky changes: rollback, security, money, side effects. Three points at most, plus the question to ask yourself next time. |
| [idea-analyst](./idea-analyst/SKILL.md) | An honest filter for new ideas: park it for a week, then an 8-point review with a 1–3 year forecast and one of four verdicts, including "return later" with a clear signal. |
| [free-google-photos](./free-google-photos/SKILL.md) | Free up Google storage from photos and videos: export with Takeout, download, sort by year, verify, then bulk-delete from Google Photos by date with a safe browser script (dry run by default). |
| [google-yandex-login](./google-yandex-login/SKILL.md) | Add "Continue with Google" and "Continue with Yandex ID" sign-in to a website: create both OAuth clients, save the 4 keys to a .env file without ever showing them, and hand the developer chat a ready prompt. Includes the gotchas that cost hours. |
| [beautiful-website](./beautiful-website/SKILL.md) | A beautiful, alive website for non-designers on the first try: collect reference images and mood first, show 3 truly different directions in the chat, artistic generated background with real HTML text on top. Lists the mistakes that cost hours and checks readability, phone and right-to-left. |
| [all-products-everywhere](./all-products-everywhere/SKILL.md) | Every product you built, in every profile, portfolio, site page and application: a checklist Claude walks through before saying "done", fills every free field and leaves you only what needs your face, password, key or money. |
| [right-skills-first](./right-skills-first/SKILL.md) | A dispatcher before any task, not only code: what knowledge, data, access and skills the task needs, "to do this properly I need…", a search of skill catalogs, a full safety read of every candidate (source, license, every file), and install only after your yes. |
| [full-analysis](./full-analysis/SKILL.md) | A full look before the first action, and the whole chain instead of one torn-out step: what it stands on, provider emails for the last two weeks, what depends on it, where the result lands, what comes next. Requirements and rejections read in full. Every proposed action starts with a visible "Chain:" line. |

## Before and after

**Without the hub**

> **You:** Is the contest application done?
> **Claude:** I don't see any application in this conversation. Would you like to start one?

*(You submitted it yesterday, in another chat.)*

**With the hub**

> **You:** Is the contest application done?
> **Claude:** Yes, it was submitted yesterday (Feed, Dec 7). Still open: the second application is waiting for an answer, and mentor sessions can be booked until Dec 29.

## Install

**Claude Code, one command:**
```
npx skills add FearlessCookiee/claude-skills
```

**Claude Code, as a plugin marketplace:**
```
/plugin marketplace add FearlessCookiee/claude-skills
/plugin install project-hub@fearlesscookiee-skills
/plugin install supervisor@fearlesscookiee-skills
/plugin install idea-analyst@fearlesscookiee-skills
/plugin install free-google-photos@fearlesscookiee-skills
/plugin install google-yandex-login@fearlesscookiee-skills
/plugin install beautiful-website@fearlesscookiee-skills
/plugin install all-products-everywhere@fearlesscookiee-skills
/plugin install right-skills-first@fearlesscookiee-skills
/plugin install start-here@fearlesscookiee-skills
```

**By hand:** copy the skill folder into `~/.claude/skills/`
```
git clone https://github.com/FearlessCookiee/claude-skills.git
cp -r claude-skills/project-hub claude-skills/supervisor claude-skills/idea-analyst claude-skills/free-google-photos claude-skills/google-yandex-login claude-skills/beautiful-website claude-skills/all-products-everywhere claude-skills/right-skills-first claude-skills/start-here claude-skills/full-analysis ~/.claude/skills/
```

**Claude.ai / Claude app:** zip a skill folder (for example `project-hub`) and upload it in Settings → Capabilities → Skills.

Then just tell Claude: *"My work is scattered across projects — set up a project hub."* New to Claude? Install start-here and say *"Start here."*

## License

MIT: use, change and share freely.

## Author

Yuliya Orlyanska, founder of [Rassvet](https://rassvet-ai.com) and [Imago](https://imago.rassvet-ai.com). More skills coming. Questions and ideas welcome in [Issues](https://github.com/FearlessCookiee/claude-skills/issues).
