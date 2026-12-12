# google-yandex-login

Add "Continue with Google" and "Continue with Yandex ID" sign-in to a website. The skill walks through creating the OAuth client in Google Cloud (Google Auth Platform) and the Yandex ID app, saves the four keys into a .env file without ever showing them in chat or screenshots, hands the site's developer chat a ready prompt to wire it up, and lists the gotchas that usually cost hours.

## What it runs and sends

It works in your own browser and your own Google Cloud and Yandex accounts. It reads the client JSON file you saved and your clipboard only to write the keys into a local .env file, then deletes the JSON and clears the clipboard. It sends nothing to any other service.

## How to get it

Find it in the Claude plugin directory, or see the main README of this repository. The full instructions for Claude are in the SKILL.md file in this folder.

## License

MIT. Author: Yuliya Orlyanska.
