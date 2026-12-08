# claude-skills

**Claude skills for solo founders running many projects at once.**

You work with Claude across several projects, dozens of chats and a few scheduled tasks. Each chat sees only itself, so work done in one chat is invisible in the next, reports land where nobody looks, and Claude sometimes says "that doesn't exist" about something you built last week. These skills fix that.

| Skill | What it does |
|---|---|
| [project-hub](./project-hub/SKILL.md) | One hub for all your projects, chats and scheduled tasks: a living dashboard, a short log per project, a daily collector that gathers everything into the hub, and a "check before you say no" habit. |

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
```

**By hand:** copy the skill folder into `~/.claude/skills/`
```
git clone https://github.com/FearlessCookiee/claude-skills.git
cp -r claude-skills/project-hub ~/.claude/skills/
```

**Claude.ai / Claude app:** zip the `project-hub` folder and upload it in Settings → Capabilities → Skills.

Then just tell Claude: *"My work is scattered across projects — set up a project hub."*

## License

MIT: use, change and share freely.

## Author

Yuliya Orlyanska, founder of [Rassvet](https://rassvet-ai.com) and [Imago](https://imago.rassvet-ai.com). More skills coming. Questions and ideas welcome in [Issues](https://github.com/FearlessCookiee/claude-skills/issues).
