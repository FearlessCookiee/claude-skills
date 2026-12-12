---
name: google-yandex-login
description: "Add \"Continue with Google\" and \"Continue with Yandex ID\" sign-in to a website. Creates the OAuth client in Google Cloud (Google Auth Platform) and the Yandex ID app, saves the 4 keys into a .env file without ever showing them in chat or screenshots, and hands the site's developer chat a ready prompt to wire it up. Use when the user says \"sign in with Google\", \"login with Yandex\", \"Google OAuth for my site\", \"one-click sign-up\", \"add Google and Yandex buttons\"."
---

# Sign in with Google and Yandex ID

Goal: the site has two buttons, "Continue with Google" and "Continue with Yandex ID", and they work for anyone, not only for the owner. This takes 2 OAuth clients (Google and Yandex) and 4 keys: an ID and a secret for each.

Principles:
- **Keys never go into chat, screenshots or logs.** No screenshot of any screen that shows a secret. Check the key file by variable names and value lengths, never by the values.
- **The user only does what nobody else may do for them:** accept terms, sign in, enter codes, and one click on "Copy" or on saving the JSON file. You do everything else in their browser.
- One step, one action from the user. Keep messages short.

## Step 0. Gather before you start (look things up yourself first)
- The site address.
- Privacy policy and terms pages that actually open (check them). Google won't let you publish without them.
- The two redirect URIs. The site's code defines them: ask the developer chat or read the code. Usually one path ending in oauth/google/callback and one ending in oauth/yandex/callback on the site.
- Which Google account and which Yandex account will own the clients.
- A square logo under 1 MB (Yandex only). The site's `/logo.png` or `apple-touch-icon` works.
- If the Google account already has other Cloud projects (ads, analytics), **don't touch them**: sign-in gets its own project.

## Step 1. Google (the Google Cloud console)
1. New project → "SITENAME Login". Note the project ID.
2. Google Auth Platform → **Get started**: App name, User support email → Audience **External** → contact email.
3. ✋ The "I agree to the Google API Services: User Data Policy" checkbox → Continue → Create is **the user's click**: you don't accept terms on their behalf. Tell them in one line where to click and wait.
4. **Branding**: Application home page, Privacy policy link, Terms of service link, Add domain → bare domain without the scheme → Save.
   ⚠️ **Don't upload a logo.** A logo sends the app into Google's verification review, which takes weeks.
5. **Data Access** → Add or remove scopes → only `openid`, `.../auth/userinfo.email`, `.../auth/userinfo.profile` → Update → **Save**. Extra scopes also trigger review.
6. **Audience** → **Publish app** → Confirm → status **In production**. In Testing, only listed test users can sign in.
7. **Clients** → Create client → **Web application**, name "SITENAME login" → Authorized redirect URIs → Add URI → the Google redirect URI → Create.
8. ⚠️ The secret is shown **once**. Keep the dialog open. The copy button, when clicked by a browser agent, often **doesn't reach** the system clipboard, so ask the user to click the button that saves the client as a **JSON file**. Then see Step 3.

## Step 2. Yandex (the Yandex OAuth apps site)
1. The user signs in with their Yandex ID (they enter any codes).
2. "Create app" → **"For user authorization"** → continue.
3. A popup asks to verify the account via the Russian government portal (Gosuslugi). It's optional: close it. Unverified apps show "Service not verified" on the consent screen, but sign-in works.
4. Step 1: name; the **icon is required** (otherwise "Required field"); the contact email is prefilled.
5. Step 2: **Web services** → Redirect URI; Suggest Hostname **with the https scheme in front** (without the scheme you get "Invalid value").
6. Step 3: only **"Access to email address"** (`login:email`).
7. Step 4: "Everything is correct, create app". Close the verification popup again if it appears.
8. The ClientID is in the app page URL (`/client/<ID>`); it isn't secret. For the **Client secret**, ask the user to click the "Copy" icon next to it: a real user click does reach the system clipboard.
9. Take no screenshots of this page.

## Step 3. Keys into a file without showing them
File: `<keys folder>/SITENAME_oauth_login.env`, exactly 4 lines, no quotes, no spaces around `=`:
```
GOOGLE_LOGIN_CLIENT_ID=...
GOOGLE_LOGIN_CLIENT_SECRET=...
YANDEX_LOGIN_CLIENT_ID=...
YANDEX_LOGIN_CLIENT_SECRET=...
```
How to assemble it (a shell script that prints nothing secret):
- **Google:** find the fresh `client_secret_*.json` file the user just saved, read `web.client_id` and `web.client_secret`, check the format (the ID ends with the Google user content suffix, secret starts with `GOCSPX-`), write the 2 lines to a temp file, then **delete the JSON**.
- **Yandex:** before asking for the click, start a background clipboard watcher: every 3 seconds read the clipboard, wait for a 32-character `[0-9a-f]` string that isn't the ClientID. When it arrives, append the 2 lines, delete the temp file and **clear the clipboard**.
- Verify by printing only names and lengths, e.g. `GOOGLE_LOGIN_CLIENT_ID=<72 chars>`.
- Close the browser tabs that show a secret.

## Step 4. Prompt for the site's developer chat
> The Google and Yandex ID sign-in keys are in `<path>/SITENAME_oauth_login.env` (4 lines). Move them into the server's environment variables without printing them anywhere (chat or logs). Wire up "Continue with Google" and "Continue with Yandex ID": state check, code-for-token exchange, email lookup (Google: userinfo; Yandex: the user info endpoint, field `default_email`). If the email already has an account, sign in to it, no duplicates. Redirect URIs: [the two URIs]. Ask me before restarting the live site. Test both sign-ins for real. `redirect_uri_mismatch` or returning with a sign-in error counts as a failure. Report in one line.

## Step 5. Check and record
- Google: Audience = **In production**; the client has the right redirect URI.
- Yandex: the app is listed under "Your apps" with email access only.
- On the live site, both buttons complete and return the user **already signed in**.
- Add a line to the user's access map or notes: where the clients live (Google project, Yandex app, accounts). No keys.

## Gotchas
| What happened | What to do |
|---|---|
| The agent can't tick "I agree" | The user does it; one line telling them where |
| The "Copy" button doesn't reach the clipboard | Google: save the client as a JSON file. Yandex: the user clicks "Copy" |
| Screenshots of Google Cloud time out | Read the page's text and find elements by text instead, and take screenshots only of screens with no secrets |
| Yandex: "Required field" on the icon | Upload the site's logo |
| Yandex: "Invalid value" on Hostname | Put the https scheme in front |
| `redirect_uri_mismatch` on the site | The URI in the console must match the code exactly (slash, http/https, path) |
| Only the owner can sign in | Google is still in Testing: Audience → Publish app |

## Don't touch
- Other Google Cloud projects.
- The logo in Google Branding.
- Scopes beyond `openid email profile` and `login:email`.
- **Back to testing** in Google Audience: it breaks sign-in for everyone.
