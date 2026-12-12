# free-google-photos

Free up the shared 15 GB of Google storage by moving photos and videos out of Google Photos safely: export everything with Google Takeout, download it to your own disk, sort it by year, verify that nothing is missing, and only then delete the years or dates you choose. Deletion is always the last step, after two checked copies exist.

## What it runs and sends

What it runs: the optional script scripts/gphotos_bulk_delete.py drives your own Chrome window with Playwright on photos.google.com, signed in as you, and moves items in the date range you give to Google's trash (kept by Google for up to 60 days). It is a dry run by default and deletes only with --yes and a typed confirmation. It sends no data anywhere else and needs Python with the playwright package installed by you.

## How to get it

Find it in the Claude plugin directory, or see the main README of this repository. The full instructions for Claude are in the SKILL.md file in this folder.

## License

MIT. Author: Yuliya Orlyanska.
