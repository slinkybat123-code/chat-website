# Chat! website: design

Approved by the owner on 27 November 2026.

## Intent

Chat! (working name "Charla") is an Android keyboard for language learners. The site gets
people onto a waitlist before the worldwide Google Play launch on Tuesday 23 March 2027, then
sends them to pre-register on Google Play. Privacy is a main selling point: what you type never
leaves the phone.

## Goals

- One landing page: video, "Learn a language just by texting", waitlist sign-up; then how it
  works in three steps, levels and streaks, privacy; an iPhone and Mac sign-up; a footer with
  privacy policy, terms, support email and press kit.
- A setting changes the top button to "Pre-register on Google Play" (and later to "Get it on
  Google Play").
- Privacy policy that matches the app exactly, in plain words, for Canada (PIPEDA) and the EU
  and UK. The owner has it checked before launch.
- Phones first, fast, no trackers. Free hosting on GitHub Pages.

## Non-goals

- No blog, no accounts, no prices (the price is set after the closed test).
- No other languages for the site yet. The copy uses short, simple sentences so it is easy to
  read for non-native readers and easy to translate later.

## Anti-goals

- Any third-party script, font, frame or cookie on the site.
- Wording that promises more privacy than the app gives (for example calling ML Kit's usage
  statistics "anonymous": Google's own page does not).

## Approaches considered

1. **Python generator, as in the Viktor Mitic site (chosen).** Standard library only, a strict
   Content Security Policy, a checker that must pass before GitHub Actions publishes.
2. Hand-written HTML. No build step, but six pages would repeat the head, the policy and the
   footer, and they drift apart.
3. A Node or Go site generator. Adds a toolchain and does not reuse the owner's approach.

## Decisions

- **Email service: Kit, free plan** (up to 10,000 subscribers, no sending limit, unlimited
  forms). Two forms: "Android waitlist" and "iPhone and Mac". Plain HTML forms post to Kit; no
  Kit script loads. Double opt-in on. After sign-up, Kit sends the visitor to `thanks.html`;
  after confirming, to `confirmed.html`.
- **Domain: chatpurr.com**, with chatpurr.app forwarding to it.
- **Placeholders** for logo, mascot, video, screenshots and sharing picture. Each disappears when
  its file is put in `assets/brand/`. The checker lists the ones left.
- **Interactive word-box demo** on the home page (own script, no libraries).

## Left to the builder

Exact copy, the demo sentence, layout details within `DESIGN.md`.
