"""The press kit: a short description, facts, the story, files to download, and the press contact."""
import os
from html import escape as esc

from .. import KIT_ZIP, brand, layout
from ..config import LANGUAGES, LAUNCH, LAUNCH_SHORT, NAME
from ..parts import eyebrow, icon, mailto, todo

TITLE = f"Press kit · {NAME}"
DESC = f"Facts, story, logo, screenshots and video for {NAME}, the Android keyboard that teaches a language while you text."

ABOUT = (f"{NAME} is an Android keyboard that teaches a language while you text. You type a message in your "
         "own language and tap the language key. Then you build the translation one word at a time: the keyboard "
         "shows two to four word boxes, and you tap the right one. A wrong box turns red and shakes. Five levels, "
         f"a daily streak and stats keep learners going. Translation runs on the phone with Google ML Kit "
         f"in {LANGUAGES} languages, so the keyboard sends nothing you type off the phone. {NAME} is made by a solo developer in "
         f"Canada and launches worldwide on Google Play on {LAUNCH_SHORT}.")

FILES = [  # (slot, what it is)
    ("logo", "Logo, for light backgrounds"),
    ("logo-dark", "Logo, for dark backgrounds"),
    ("touch-icon", "App icon, 512 × 512"),
    ("mascot", "Mascot"),
    ("video", "Intro video, 4:5"),
    ("og", "Sharing picture, 1200 × 630"),
]


def size(site, web_path):
    kb = os.path.getsize(os.path.join(site.brand_dir, os.path.basename(web_path))) / 1024
    return f"{kb / 1024:.1f} MB" if kb >= 1024 else f"{kb:.0f} KB"


def downloads(site):
    rows = []
    for slot, what in FILES:
        found = brand.find(site, slot)
        if found:
            rows.append(f'<li><a class="dl" href="{found}" download>{icon("download")}<span>{esc(what)}</span>'
                        f'<small>{os.path.basename(found)} · {size(site, found)}</small></a></li>')
        else:
            rows.append(f'<li>{brand.placeholder(slot, "ph-row", what)}</li>')
    zipped = ""
    if brand.files(site):
        zipped = f'<p><a class="btn" href="{KIT_ZIP}" download>{icon("download")} Download everything (ZIP)</a></p>'
    return f'{zipped}<ul class="dl-list">{"".join(rows)}</ul>'


def shots(site):
    found = brand.screenshots(site)
    if found:
        return "".join(f'<li><a href="{p}" download><img src="{p}" alt="{esc(NAME)} screenshot {i}" width="270" height="480" loading="lazy"></a></li>'
                       for i, p in enumerate(found, 1))
    return "".join(f"<li>{brand.placeholder(f'screenshot-{i}', '', f'Screenshot {i}, 1080 × 1920')}</li>" for i in (1, 2, 3))


def body(site):
    return f"""<main id="main" class="doc press">
<div class="wrap doc-in">
  <header class="doc-head">
    {eyebrow("Press kit")}
    <h1>{esc(NAME)} for the press</h1>
    <p class="lead">Everything you need to write about {esc(NAME)} is on this page. Questions and interviews: {mailto(site.email("press"))}.</p>
  </header>

  <section id="about">
    <h2>In about 100 words</h2>
    <p class="about-text">{esc(ABOUT)}</p>
  </section>

  <section id="facts">
    <h2>Facts</h2>
    <dl class="facts-table">
      <div><dt>Name</dt><dd>{esc(NAME)}</dd></div>
      <div><dt>What it is</dt><dd>A keyboard for Android that teaches a language while you text</dd></div>
      <div><dt>Launch</dt><dd>{LAUNCH}, worldwide, on Google Play</dd></div>
      <div><dt>Price</dt><dd>Free to download, with an optional paid Pro plan</dd></div>
      <div><dt>Languages</dt><dd>{LANGUAGES}, translated on the phone with Google ML Kit</dd></div>
      <div><dt>Privacy</dt><dd>The keyboard translates on the phone and sends nothing you type anywhere</dd></div>
      <div><dt>Made by</dt><dd>A solo developer in Canada</dd></div>
      <div><dt>Next</dt><dd>iPhone and Mac versions, after the Android launch</dd></div>
    </dl>
  </section>

  <section id="name">
    <h2>Why a cat?</h2>
    <p>In French, "chat" means "cat". So the mascot of {esc(NAME)} is a cat.</p>
  </section>

  <section id="story">
    <h2>The story</h2>
    <p>{todo("Your story, in 3 to 5 sentences: who you are, why you made Chat!, and the moment that started it.")}</p>
  </section>

  <section id="files">
    <h2>Logo, video and pictures</h2>
    <p>You may use these files in articles, videos and posts about {esc(NAME)} Please do not change the logo or the mascot.</p>
    {downloads(site)}
    <h3>Screenshots</h3>
    <ul class="shots">{shots(site)}</ul>
  </section>

  <section id="contact">
    <h2>Contact</h2>
    <p>{mailto(site.email("press"))}. We answer within one working day.</p>
  </section>
</div>
</main>"""


def build(site, out):
    return layout.page(site, out, "press.html", TITLE, DESC, body(site))
