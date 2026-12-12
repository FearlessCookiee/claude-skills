# free-google-photos

Free up the shared 15 GB of Google storage by moving photos and videos out of Google Photos safely: export everything with Google Takeout, download it to your own disk, sort it by year, verify that nothing is missing, and only then delete the years or dates you choose. Deletion is always the last step, after two checked copies exist.

## What it runs and sends

What it runs: the optional script scripts/gphotos_bulk_delete.py drives your own Chrome window with Playwright on photos.google.com, signed in as you, and moves items in the date range you give to Google's trash (kept by Google for up to 60 days). It is a dry run by default and deletes only with --yes and a typed confirmation. It sends no data anywhere else and needs Python with the playwright package installed by you.

## Install

Claude Code:
```
/plugin marketplace add FearlessCookiee/claude-skills
/plugin install free-google-photos@fearlesscookiee-skills
```

Or copy this folder into `~/.claude/skills/`. The instructions are in [SKILL.md](./SKILL.md).

## License

MIT. Author: Yuliya Orlyanska.
