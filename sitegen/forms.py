"""The two Kit sign-up forms and the Google Play buttons.

Each form is a plain HTML form that posts straight to Kit. No Kit script loads on the page. Kit then
sends the visitor to thanks.html (set in each form's settings in Kit, see README).
"""
from html import escape as esc

from .config import LAUNCH_SHORT, NAME

FINE = {
    "android": (f"We email you about {NAME} only: the test invitation, launch day and big news. "
                "Every email has a one-tap unsubscribe link."),
    "apple": (f"We email you when {NAME} is ready for your device, and about big news. "
              "Every email has a one-tap unsubscribe link."),
}
BUTTON = {"android": "Join the waitlist", "apple": "Tell me when it is ready"}
PLATFORMS = (("iphone", "iPhone"), ("mac", "Mac"), ("both", "Both"))


def cta(site, short=False, here="index.html"):
    """(address, text) for the page's main action at the current stage. here = "" on the home page."""
    if site.stage == "preregister":
        return site.play_url, "Pre-register" if short else "Pre-register on Google Play"
    if site.stage == "live":
        return site.play_url, "Get the app" if short else "Get it on Google Play"
    return f"{here}#join", "Join the waitlist"


def hero_action(site):
    """The block under the main title: the Android waitlist now, a Google Play button later."""
    if site.stage == "waitlist":
        return signup(site, "android")
    href, text = cta(site)
    note = (f"Free. Google Play tells you on launch day, {LAUNCH_SHORT}." if site.stage == "preregister"
            else "Free on Google Play.")
    return f"""<div class="cta-block">
  <a class="btn btn-lg" href="{esc(href)}">{esc(text)}</a>
  <p class="fine">{esc(note)}</p>
</div>"""


def signup(site, which):
    """The Android ("android") or iPhone and Mac ("apple") form. Without a Kit form number it is shown
    switched off under a readable "Sign-up opens soon" note, and check.py lists it as a placeholder."""
    form_id = site.kit_android if which == "android" else site.kit_apple
    off = "" if form_id else " disabled"
    where = f' action="{esc(site.kit_url(form_id))}" method="post" accept-charset="UTF-8"' if form_id else f' data-placeholder="form-{which}"'
    button = BUTTON[which]
    soon = "" if form_id else '<p class="soon">Sign-up opens soon.</p>\n  '
    choose = ""
    if which == "apple":
        radios = "".join(
            f'<label class="pick"><input type="radio" name="fields[platform]" value="{v}"'
            f'{" required" if i == 0 else ""}{off}><span>{t}</span></label>'
            for i, (v, t) in enumerate(PLATFORMS))
        choose = f'<fieldset class="picks"><legend>I use</legend>{radios}</fieldset>'
    return f"""<form class="signup signup-{which}"{where}>
  {soon}{choose}<label class="signup-label" for="email-{which}">Your email</label>
  <div class="signup-row">
    <input id="email-{which}" name="email_address" type="email" autocomplete="email" required placeholder="you@example.com" aria-describedby="fine-{which}"{off}>
    <button class="btn" type="submit"{off}>{esc(button)}</button>
  </div>
  <p class="fine" id="fine-{which}">{esc(FINE[which])} <a href="privacy.html#waitlist">How we use your email</a></p>
</form>"""
