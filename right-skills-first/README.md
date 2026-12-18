# right-skills-first

Claude usually starts a task with whatever it has at hand. This skill makes it stop for a minute first: what does this task need (knowledge, data, access, skills), what is already there, and what is missing. It says "to do this properly I need…", searches catalogs for good skills (Claude directory, skills.sh, GitHub), reads every file of a candidate skill and checks its source and license before suggesting it, and installs only after your yes. Works for any task, not only code: marketing, writing, design, applications, research.

Pairs well with [project-hub](../project-hub) and [supervisor](../supervisor).

## What it runs and sends

It is instructions only. It runs no scripts of its own and sends nothing anywhere. When it searches for skills it reads catalog websites and GitHub search results, and it never installs anything without your explicit yes.

## License

MIT. Author: FearlessCookiee.
