"""Site-wide settings for the Chat! website.

Change the values in SITE below. Every page reads them, so one change updates the whole site.
"""
import base64
import dataclasses
import hashlib
import os
import re
from urllib.parse import urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the repository folder
OUT = os.path.join(ROOT, "_site")  # the finished site; GitHub Actions publishes this folder

NAME = "Chat!"
LANGUAGES = 59  # ML Kit's on-device translation languages
LAUNCH = "Tuesday 23 March 2027"
LAUNCH_SHORT = "23 March 2027"
STAGES = ("waitlist", "preregister", "live")


@dataclasses.dataclass(frozen=True)
class Site:
    # Web address. Leave domain empty to use the github.io address.
    domain: str = ""  # "chatpurr.com" once it is bought and connected (see README)
    github_url: str = "https://slinkybat123-code.github.io/chat-website/"

    # What the top of the page asks people to do:
    #   "waitlist"     an email sign-up for the Android test and launch day
    #   "preregister"  a "Pre-register on Google Play" button (needs play_url)
    #   "live"         a "Get it on Google Play" button (needs play_url)
    stage: str = "waitlist"
    play_url: str = ""

    # Kit form numbers: the digits in the form's embed code, as in
    # https://app.kit.com/forms/1234567/subscriptions. Empty = the form shows "Sign-up opens soon".
    kit_android: str = ""
    kit_apple: str = ""
    kit_action: str = "https://app.kit.com/forms/{id}/subscriptions"

    # Email addresses are hello@, support@ and press@ this domain.
    mail_domain: str = "chatpurr.com"

    # Facts for the privacy policy and terms. An empty value shows as a marked blank.
    company: str = ""  # the company's legal name, for example "1234567 Canada Inc."
    address: str = ""  # its mailing address (also required in every marketing email)
    province: str = ""  # the province whose laws apply to the terms, for example "Ontario"
    privacy_person: str = ""  # name and title of the person in charge of privacy
    legal_updated: str = "27 November 2026"  # change when the privacy policy or terms change

    # Logo, mascot, video and pictures. See README, "Brand files".
    brand_dir: str = os.path.join(ROOT, "assets", "brand")

    @property
    def url(self):
        return f"https://{self.domain}/" if self.domain else self.github_url

    @property
    def root(self):
        """The site's path from the server root: "/chat-website/" now, "/" on its own domain."""
        return urlsplit(self.url).path

    def email(self, box):
        return f"{box}@{self.mail_domain}"

    def kit_url(self, form_id):
        return self.kit_action.format(id=form_id)

    def validate(self):
        if self.stage not in STAGES:
            raise SystemExit(f"stage must be one of {', '.join(STAGES)}, not {self.stage!r}")
        if self.stage != "waitlist" and not self.play_url.startswith("https://play.google.com/"):
            raise SystemExit(f'stage "{self.stage}" needs play_url: the Google Play listing address')
        for form_id in (self.kit_android, self.kit_apple):
            if form_id and not re.fullmatch(r"[0-9]+", form_id):
                raise SystemExit(f"Kit form numbers are digits only, not {form_id!r}")


SITE = Site()


def stamp(name):
    """Short fingerprint of an asset file, so browsers fetch the new copy after every change."""
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.sha1(f.read().replace(b"\r\n", b"\n")).hexdigest()[:8]


# The one inline script: marks the page as script-enabled before it paints, so the word-box
# demo does not flash its no-script version. The policy allows exactly this script by its hash.
HEAD_JS = "document.documentElement.classList.add('js')"
HEAD_JS_HASH = "sha256-" + base64.b64encode(hashlib.sha256(HEAD_JS.encode()).digest()).decode()


def csp(site):
    """Content Security Policy. GitHub Pages cannot send security headers, so every page sets it
    with a <meta> tag. Only this site's own files load. Forms may post only to this site and Kit.
    Browsers also check the redirects after a form post, so Kit may send people back to the site's
    github.io address and to its own domain (both, while one forwards to the other)."""
    kit = "https://" + urlsplit(site.kit_url(0)).netloc
    back = ["https://" + urlsplit(site.github_url).netloc] + ([f"https://{site.domain}"] if site.domain else [])
    return "; ".join([
        "default-src 'self'",
        f"script-src 'self' '{HEAD_JS_HASH}'",
        "style-src 'self'",
        "img-src 'self' data:",
        "font-src 'self'",
        "media-src 'self'",
        "connect-src 'none'",
        "frame-src 'none'",
        "object-src 'none'",
        "base-uri 'none'",
        f"form-action 'self' {kit} {' '.join(back)}",
        "upgrade-insecure-requests",
    ])
