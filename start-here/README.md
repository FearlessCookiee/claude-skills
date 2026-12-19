# start-here

First-day setup for a new Claude user who is not a programmer but wants to understand AI, build their own things and earn from them.

You install one skill and say *"start here"*. Claude asks you one question at a time (each with a suggested answer): your plan, your projects, your first money goal, your languages, what annoys you in Claude's answers, how you like to talk. Then, step by step and only after your yes, it builds:

- **a base folder**, the only folder Claude can see at first; other folders only after it explains why and you agree;
- **project instructions** with your own stop-list, your goal as line 1;
- **a dashboard** with tabs: Main, Alarms, Loose ends, Feed, Ideas, How we work;
- **memory** and a "nothing hangs" waiting list;
- **emergency cards**: how each thing was set up and fixed;
- **a Graphify map** of the base folder, so every new chat reads one short report instead of all your files (this is what saves limits);
- **seven starter skills**, bundled inside: right-skills-first, like-a-human, project-hub, full-analysis, supervisor, idea-analyst, grill-me.

**Two scenarios, both complete.** Claude first checks whether your account has Claude Code Projects:
- **Scenario A, you have Projects:** a project with a coordinator chat that starts a separate thread for every task.
- **Scenario B, no Projects yet:** a chat Project with a pinned Coordinator chat that hands out ready prompts, one chat per task writing its result into the dashboard, and a weekly scheduled task.

Both scenarios get the same dashboard, rules, memory, folder, map and skills.

On the $20 plan it turns on **light mode**: one chat at a time, map first, dashboard by tabs, one weekly task, and a warning before anything heavy.

## Install
```
/plugin marketplace add FearlessCookiee/claude-skills
/plugin install start-here@fearlesscookiee-skills
```
Or copy the `start-here` folder into `~/.claude/skills/`, or zip it and upload in Settings → Capabilities → Skills. Then say: *"Start here."*

## What it runs and sends

Instructions and templates only. It installs nothing by itself: every folder, skill, package (Graphify via `uv`/`pip`, from PyPI `graphifyy`) and scheduled task is shown first and added only after your yes. It never asks for passwords or keys.

## Similar skills and credits

The bundled grill-me is based on Matt Pocock's grill-me idea (MIT). Graphify is a separate open-source project (github.com/Graphify-Labs/graphify, Apache-2.0); this skill only tells Claude how to install and use it.

## License

MIT. Author: FearlessCookiee.
