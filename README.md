# Chat! website

The website for **Chat!**, the Android keyboard that teaches a language while you text.
Address now: https://slinkybat123-code.github.io/chat-website/ (later: https://chatpurr.com/)

A static site: 7 pages made by a small Python program (standard library only), published by
GitHub Actions to GitHub Pages. No cookies, no trackers, no outside scripts or fonts.

## Where things are

| Path | What it is |
|---|---|
| `sitegen/config.py` | **All settings** (`SITE`): address, stage, Kit forms, legal facts. Also the security policy. |
| `sitegen/pages/` | One file per page. The page text is here. |
| `sitegen/forms.py` | The two sign-up forms and the Google Play buttons. |
| `assets/site.css`, `assets/site.js` | Styles (colour tokens at the top) and the word-box demo. |
| `assets/brand/` | Logo, mascot, video, pictures. See `assets/brand/README.md`. |
| `DESIGN.md` | Colours, type, spacing and components. |
| `docs/legal-checklist.md` | What to check in the app and with a lawyer before launch. |
| `build.py`, `check.py`, `tests/` | Build, check, tests. |
| `.github/workflows/site.yml` | Test, build, check and publish on every push to `main`. |

## Change something

1. Edit the text in `sitegen/pages/` or a setting in `sitegen/config.py`.
2. Run `python build.py`, then `python check.py`. Run `python -m unittest` after a change to `sitegen/`.
3. To look at it: `python -m http.server 8000 --directory _site`, then open http://localhost:8000.
4. Commit and push to `main`. GitHub tests, builds, checks and publishes in about a minute.

Commit messages follow Conventional Commits (`feat: …`, `fix: …`, `docs: …`).

## Settings (`SITE` in `sitegen/config.py`)

| Setting | Now | Change it when |
|---|---|---|
| `domain` | empty (github.io address) | The domain is connected: `"chatpurr.com"` |
| `stage` | `"waitlist"` | Pre-registration opens on Google Play: `"preregister"`. Launch day: `"live"` |
| `play_url` | empty | The Play listing exists: `"https://play.google.com/store/apps/details?id=…"` |
| `kit_android`, `kit_apple` | empty: forms show "Sign-up opens soon" | The Kit forms exist (see below) |
| `company`, `address`, `province`, `privacy_person` | empty: marked blanks on the legal pages | You have the facts |
| `legal_updated` | 27 November 2026 | The privacy policy or terms change |

## Set up the waitlist in Kit (free plan)

Kit's free plan allows up to 10,000 subscribers and has no sending limit, so the launch-day email
can go to the whole list at once.

1. Make a free account at kit.com with a company address (for example hello@chatpurr.com).
2. Do Kit's steps to send from your own domain (it gives you DNS records to add).
3. Put the **company's** mailing address in Kit's email settings. Canada's anti-spam law (CASL)
   requires it in every marketing email. Do not use your home address.
4. Turn off Creator Network recommendations, so Kit does not show other newsletters to your subscribers.
5. Make a custom field named `platform` (for the iPhone and Mac form).
6. Make two **inline** forms: "Android waitlist" and "iPhone and Mac". In the settings of each one:
   - Turn on the confirmation (incentive) email: people must confirm (double opt-in).
   - After subscribing: redirect to `https://chatpurr.com/thanks.html`.
   - After confirming: redirect to `https://chatpurr.com/confirmed.html`.
   - Leave reCAPTCHA off. It needs Google's script, which the site's security policy blocks.
   (Until the domain is connected, use `https://slinkybat123-code.github.io/chat-website/` instead.)
7. For each form, open the embed code ("HTML"). Find `action="https://app.kit.com/forms/1234567/subscriptions"`.
   Copy the number into `kit_android` or `kit_apple`. If the address starts with a different host,
   change `kit_action` to match.
8. Push. Then test in Chrome on your phone: sign up with your own email on each form, confirm, and check that
   Kit lists you under the right form and that you land on the thanks pages. Kit's help pages do not
   say how a form without Kit's script redirects, so this test is required.

## Connect the domain

Recommended: **chatpurr.com** as the main address, plus **chatpurr.app** forwarding to it.
Cloudflare Registrar sells at cost (about USD 10.46 for .com; USD 8.20 for .app the first year,
then USD 14.20). Porkbun is also fine. Buy both in the same hour as the social handles.

1. **Verify the domain with GitHub first** (stops others from using it on GitHub): your GitHub
   profile → Settings → Pages → Add a domain → `chatpurr.com`. Add the TXT record it shows, then Verify.
2. **DNS for chatpurr.com** (in Cloudflare, set each record to "DNS only", the grey cloud):

   | Type | Name | Value |
   |---|---|---|
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | AAAA | @ | 2606:50c0:8000::153 |
   | AAAA | @ | 2606:50c0:8001::153 |
   | AAAA | @ | 2606:50c0:8002::153 |
   | AAAA | @ | 2606:50c0:8003::153 |
   | CNAME | www | slinkybat123-code.github.io |

3. In `sitegen/config.py`, set `domain = "chatpurr.com"` and push. The build writes the `CNAME` file.
4. Repository → Settings → Pages → Custom domain: `chatpurr.com` → Save. When the check passes,
   tick **Enforce HTTPS**. This can take up to 24 hours.
5. **chatpurr.app**: forward it to `https://chatpurr.com/` with a permanent (301) redirect. In
   Cloudflare, use a Redirect Rule; at Porkbun, use URL forwarding. A .app address works only over
   HTTPS, so open `https://chatpurr.app` to test it.
6. **Email** (hello@, support@, press@): Cloudflare Email Routing or Porkbun forwarding sends them
   to your inbox for free.
7. In Kit, change the two redirect addresses to the new domain.

## Brand files

Put the files from the mascot and video work into `assets/brand/` with the names in
`assets/brand/README.md`. The dashed placeholders disappear by themselves. To change the colours,
edit the tokens at the top of `assets/site.css` (light and dark) and update `DESIGN.md`.

## From waitlist to Google Play

- Pre-registration opens: set `stage = "preregister"` and `play_url`. Push. The top button becomes
  "Pre-register on Google Play". The iPhone and Mac form stays.
- Launch day: set `stage = "live"`. The button becomes "Get it on Google Play".

## Before launch

- Fill in the legal facts in `SITE`. Then `python check.py --strict` must pass (no placeholders, no blanks).
- Go through `docs/legal-checklist.md`, and have a lawyer read the privacy policy and the terms.
