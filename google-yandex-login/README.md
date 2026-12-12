# google-yandex-login

Add "Continue with Google" and "Continue with Yandex ID" sign-in to a website. The skill walks through creating the OAuth client in Google Cloud (Google Auth Platform) and the app on oauth.yandex.ru, saves the four keys into a .env file without ever showing them in chat or screenshots, hands the site's developer chat a ready prompt to wire it up, and lists the gotchas that usually cost hours.

## What it runs and sends

It works in your own browser and your own Google Cloud and Yandex accounts. It reads the downloaded client JSON and your clipboard only to write the keys into a local .env file, then deletes the JSON and clears the clipboard. It sends nothing to any other service.

## Install

Claude Code:
```
/plugin marketplace add FearlessCookiee/claude-skills
/plugin install google-yandex-login@fearlesscookiee-skills
```

Or copy this folder into `~/.claude/skills/`. The instructions are in [SKILL.md](./SKILL.md).

## License

MIT. Author: Yuliya Orlyanska.
