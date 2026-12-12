---
name: free-google-photos
description: "Free up Google storage (the shared 15 GB for Drive, Gmail and Photos) by moving photos and videos out of Google Photos: export everything with Google Takeout, download it to your own disk, sort it by year, verify nothing is missing, and only then delete from Google Photos with a browser script for the years or dates you choose. Use when someone says \"Google storage is full\", \"move my Google Photos to my computer\", \"download all my Google Photos\", \"delete old photos from Google Photos\" or mentions Takeout."
---

# Free Google storage from photos and videos

Goal: photos and videos live on your own disk, sorted by year, and Google keeps only what you decided to keep. The main rule: **two verified copies first, deletion last.**

Talk plainly, the user is usually not technical. One step = one action from them. Anything a script can do, do it yourself.

## Step 0. Size and space
- Check usage at one.google.com/storage (Photos, Drive and Gmail separately).
- You need about **2× the Photos size** of free disk space (archives + sorted copy). Archives can be removed after verification.
- Pick a large non-system disk, e.g. `<DISK>/Photos/archives` for the zips and `<DISK>/Photos/By year` for the result.

## Step 1. Order the export (Google Takeout)
1. takeout.google.com → "Deselect all" → tick only **Google Photos**.
2. Format **.zip**, part size **50 GB** (fewer parts, less hassle).
3. Delivery: "Send download link via email", export once.
4. Wait for the email: hours to a couple of days. Links live **7 days**, each part can be downloaded **5 times** at most.

Meanwhile: on the phone, **turn off Google Photos backup**, or at least note the export date. Anything taken after it is not in the archive.

## Step 2. Download
- Download straight into the archives folder and confirm the browser writes there, not to the system disk.
- Compare each part's size with what Takeout shows.
- Check each zip is intact (a script opens it and lists the files; an error means download that part again).

## Step 3. Sort by year (script)
Takeout dates are tricky: file dates equal the export day. The real capture date is in the `.json` next to each photo (`photoTakenTime`). Date priority:
1. `photoTakenTime` from the json;
2. EXIF `DateTimeOriginal`;
3. a date in the file name (`IMG_20190714_...`, `VID-20200101-...`);
4. otherwise a `no_date` folder (never guess).

The script (Python, reads straight from the zips):
- matches photos to their json, allowing for Google's quirks: names cut to 46–47 characters, `(1)` suffixes, `-edited` copies;
- writes to `By year/<YYYY>/` and sets the correct file date;
- skips duplicates (same size + hash);
- keeps Live Photo pairs (.heic/.jpg + .mp4) together;
- writes a **manifest** CSV: source path in zip, new path, year, size, hash, where the date came from;
- album folders in Takeout are copies of the same photos: record the album in the manifest instead of copying again.

## Step 4. Verify (no deletion without it)
Show the user a short table:
- media files in the zips / sorted / duplicates / `no_date`: the numbers must add up;
- a per-year breakdown (count and GB);
- 10 random files from different years opened by eye (image opens, video plays, year is right).

Then a **second copy**: copy `By year` to an external drive or another cloud. One copy on one disk is not a backup.

Only after "yes, everything is there" move on to deletion.

## Step 5. Delete from Google Photos (browser script, by date)
Know before you start:
- Deleting from Google Photos also deletes from **the phone** if sync is on. Warn the user.
- Google Photos has no API for deleting, so it is done in the browser. This skill ships `scripts/gphotos_bulk_delete.py` (Python + Playwright): it opens Chrome with its own profile (the user signs in once), finds the date boundary in the timeline, selects the range with Shift+click and moves it to Trash. Dry run by default; it deletes only with `--yes` plus typing `DELETE`.
  - `python gphotos_bulk_delete.py --before 2016-01-01` (dry run: count everything older than 2016)
  - `python gphotos_bulk_delete.py --from 2015-01-01 --before 2016-01-01 --yes` (one year)
  - `python gphotos_bulk_delete.py --before 2016-01-01 --yes --batch 1000 --expect -1` (large libraries: about 1,000 items per batch, unattended, stops when fewer than 50 are left)
  - `--expect N` = delete only if the selection matches the dry-run count N (small tolerance).
  - Needs `pip install playwright` and Google Chrome. Keep the `.profile` folder private: it holds the Google sign-in.
- **Never trust "done" without checking.** The script clicks Google's confirmation buttons and then waits for the selection bar to disappear; if it doesn't, it stops and says the delete was NOT confirmed. After each batch, also check by eye: the photos are gone from the timeline and present in Trash. An earlier version reported success without confirming, so verifying is part of the job.
- Deleted items stay in **Trash for 60 days**; space is freed only after Trash is emptied. Empty it last, after one more check.

How to run it:
1. The user picks a period: years or "from–to" dates. Default: **oldest first, leave the current year alone**.
2. **Dry run**: the script only selects and counts, deletes nothing. Compare the count with the manifest for the same period (a few off is normal; a big gap means stop and investigate).
3. First real deletion: a small batch (one old month). Check Trash.
4. Then batches by year; after each, tick it off in the manifest and add a log line.
5. Don't touch: shared albums, partner-shared photos, anything newer than the export date.
6. If Google shows a captcha, an error or "too many actions", stop. The user handles captchas themselves.

## Step 6. Wrap-up
- How much space was freed (before / after on one.google.com/storage).
- Where the photos, the second copy and the manifest are.
- What stays in Google and why.
- What to do with new photos (repeat every six months, or back up to your own disk).

## Safety rules
- Never delete without the user's explicit "yes" for that specific period.
- Never empty Trash without a separate "yes".
- Never ask for or store passwords or codes: the user signs in to Google themselves.
- Don't run the delete script while another Google Photos tab is open.

## Later
The same path works for all of Google: Drive files and Gmail attachments. Takeout exports them too, but deleting works differently there. That's a separate skill.
