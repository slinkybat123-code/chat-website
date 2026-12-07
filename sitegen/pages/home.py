"""The landing page."""
import json
from html import escape as esc

from .. import brand, forms, layout
from ..config import LANGUAGES, LAUNCH_SHORT, NAME
from ..parts import eyebrow, icon

TITLE = f"{NAME}: learn a language just by texting"
DESC = (f"{NAME} is an Android keyboard for language learners. Type in your language, then build the message "
        f"in the language you learn, one word at a time. {LANGUAGES} languages, translated on your phone.")

# The word-box demo. Each step: the English words it translates, then the boxes in the order shown.
# The first box in "right" is the correct one. Two to four boxes per step, as in the keyboard.
DEMO_THEM = "¿Vienes a la fiesta el sábado?"
DEMO_THEM_EN = "Are you coming to the party on Saturday?"
DEMO_REPLY = "¡Genial!"
DEMO_STEPS = [
    {"en": "Yes,", "right": "Sí,", "boxes": ["No,", "Sí,", "Hola,"]},
    {"en": "I'll bring", "right": "llevo", "boxes": ["llevo", "duermo", "canto"]},
    {"en": "the", "right": "el", "boxes": ["la", "el"]},
    {"en": "cake!", "right": "pastel!", "boxes": ["perro!", "zapato!", "pastel!", "gato!"]},
]
DEMO_DONE = "¡Sí, llevo el pastel!"

# Google ML Kit's on-device translation languages, as Google names them, read on 7 December 2026 from
# https://developers.google.com/ml-kit/language/translation/translation-language-support (59 rows).
ML_KIT_LANGUAGES = (
    "Afrikaans", "Albanian", "Arabic", "Belarusian", "Bengali", "Bulgarian", "Catalan", "Chinese", "Croatian",
    "Czech", "Danish", "Dutch", "English", "Esperanto", "Estonian", "Finnish", "French", "Galician", "Georgian",
    "German", "Greek", "Gujarati", "Haitian", "Hebrew", "Hindi", "Hungarian", "Icelandic", "Indonesian", "Irish",
    "Italian", "Japanese", "Kannada", "Korean", "Latvian", "Lithuanian", "Macedonian", "Malay", "Maltese",
    "Marathi", "Norwegian", "Persian", "Polish", "Portuguese", "Romanian", "Russian", "Slovak", "Slovenian",
    "Spanish", "Swahili", "Swedish", "Tagalog", "Tamil", "Telugu", "Thai", "Turkish", "Ukrainian", "Urdu",
    "Vietnamese", "Welsh",
)


def media(site):
    """The top of the page: the intro video once assets/brand/intro-4x5.mp4 exists, until then the demo."""
    video, poster = brand.find(site, "video"), brand.find(site, "poster")
    if not video:
        return demo(site)
    poster_attr = f' poster="{poster}"' if poster else ""
    return f"""<div class="frame">
  <video class="intro" autoplay muted loop playsinline controls preload="metadata"{poster_attr} width="810" height="1080"
    aria-label="{esc(NAME)} at work: a friend writes in Spanish, the user picks the right Spanish words, and the message is sent.">
    <source src="{video}" type="video/mp4">
  </video>
  <button class="btn btn-quiet vid-toggle" type="button" hidden>Pause</button>
</div>"""


def cat(site, pose, cls, placeholder=True):
    """The cat in one pose (decorative: the text around it says the same), or the mascot placeholder."""
    found = brand.pose(site, pose)
    if found:
        return f'<img class="mascot {cls}" src="{found}" alt="" width="400" height="400" loading="lazy">'
    return brand.placeholder("mascot", cls) if placeholder else ""


def demo_cat(site):
    """The cat beside the demo phone. It waves, then reacts like the app: shocked at a wrong box, happy at a
    right one. Without the cat's files there is no cat here (a dashed box over the phone would hide it)."""
    poses = {key: brand.pose(site, name) for key, name in
             (("wave", "waving"), ("rest", "neutral"), ("happy", "happy"), ("oops", "shocked"))}
    if not poses["wave"]:
        return ""
    data = esc(json.dumps(poses, separators=(",", ":")))
    return f'<img class="demo-cat" src="{poses["wave"]}" alt="" width="132" height="132" data-poses="{data}">'


def languages(site):
    names = "".join(f"<li>{esc(name)}</li>" for name in ML_KIT_LANGUAGES)
    return f"""<div class="langs" id="languages">
  {cat(site, "typing", "langs-cat", placeholder=False)}
  <h3>{len(ML_KIT_LANGUAGES)} languages</h3>
  <p>Pick your language and the one you learn. Each language pack downloads once, about 30 MB.</p>
  <ul class="lang-list">{names}</ul>
  <p class="fine">Translation by Google ML Kit, on your phone.</p>
</div>"""


def demo(site):
    english = " ".join(f'<span class="en" data-en="{i}">{esc(s["en"])}</span>' for i, s in enumerate(DEMO_STEPS))
    steps = esc(json.dumps(DEMO_STEPS, ensure_ascii=False, separators=(",", ":")))
    return f"""<figure class="demo" id="demo" aria-labelledby="demo-title" data-steps="{steps}" data-done="{esc(DEMO_DONE)}">
  <figcaption class="demo-cap">
    <div>
      <p class="demo-title" id="demo-title">Try it</p>
      <p>Your friend writes in Spanish. You write back in English.<span class="if-js"> Now tap the right Spanish word for each part.</span><span class="if-nojs"> The keyboard helps you build the Spanish message, one word box at a time.</span></p>
    </div>
    {demo_cat(site)}
  </figcaption>
  <div class="phone">
    <div class="chat">
      <p class="bubble them" lang="es">{esc(DEMO_THEM)}<span class="sr"> ({esc(DEMO_THEM_EN)})</span></p>
      <p class="bubble me draft"><span class="sr">You typed: </span>{english}</p>
      <p class="bubble me sent" lang="es" hidden></p>
      <p class="bubble them reply" lang="es" hidden>{esc(DEMO_REPLY)}</p>
    </div>
    <div class="bar">
      <span class="sr">Your message:</span>
      <p class="bar-text" lang="es">{esc(DEMO_DONE)}</p>
      <button class="send" type="button" disabled>Send</button>
    </div>
    <div class="boxes" role="group" aria-label="Word boxes"></div>
    <p class="demo-status" role="status" aria-live="polite"></p>
    <p class="streak-pop" hidden>{icon("flame")} Streak: 1 day</p>
    <button class="btn btn-quiet again" type="button" hidden>Play again</button>
  </div>
</figure>"""


def launch_strip(site):
    href, text = forms.cta(site, here="")
    if site.stage == "live":
        title, line = "Out now, worldwide", "On Google Play. Free to download."
    else:
        title, line = f"Launch day: {LAUNCH_SHORT}", "Worldwide, on Google Play. Free to download."
    return f"""<section class="launch" aria-labelledby="launch-title">
  <div class="wrap launch-in">
    <div>
      <h2 id="launch-title">{esc(title)}</h2>
      <p>{esc(line)}</p>
    </div>
    <a class="btn btn-lg" href="{esc(href)}">{esc(text)}</a>
  </div>
</section>"""


def body(site):
    return f"""<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-in">
    <div class="hero-copy">
      {eyebrow(f"A keyboard for Android · {LANGUAGES} languages")}
      <h1 id="hero-title">Learn a language just by texting</h1>
      <p class="lead">{esc(NAME)} turns every message into a short lesson. Type in your own language. Then build the message in the language you learn, one word at a time.</p>
      <div class="join" id="join">
        {forms.hero_action(site)}
      </div>
    </div>
    <div class="hero-media">
      {media(site)}
    </div>
  </div>
</section>

<section class="how" id="how" aria-labelledby="how-title">
  <div class="wrap how-in">
    <div class="how-copy">
      {eyebrow("How it works")}
      <h2 id="how-title">Type it. Pick the words. Send it.</h2>
      <ol class="steps">
        <li>
          <span class="step-n" aria-hidden="true">1</span>
          <h3>Type in your language</h3>
          <p>Write your message as you always do, in any chat app.</p>
        </li>
        <li>
          <span class="step-n" aria-hidden="true">2</span>
          <h3>Tap the language key</h3>
          <p>Two to four word boxes appear above the keys. Tap the right word, then the next one. A wrong box turns red and shakes.</p>
        </li>
        <li>
          <span class="step-n" aria-hidden="true">3</span>
          <h3>Send it in the language you learn</h3>
          <p>Your message goes out in Spanish, French, Japanese or one of {LANGUAGES} languages. You chose every word in it.</p>
        </li>
      </ol>
      {languages(site) if brand.find(site, "video") else ""}
    </div>
    {demo(site) if brand.find(site, "video") else languages(site)}
  </div>
</section>

<section class="levels" id="levels" aria-labelledby="levels-title">
  <div class="wrap levels-in">
    <div class="levels-art">
      {cat(site, "streak", "mascot-levels")}
      <div class="card streak-card" role="img" aria-label="Example: a 7-day streak at Level 3 of 5">
        <p class="streak-num">{icon("flame", "ico flame")}<span>7</span></p>
        <p class="streak-label">day streak</p>
        <ol class="level-track" aria-hidden="true">
          <li class="on">1</li><li class="on">2</li><li class="on now">3</li><li>4</li><li>5</li>
        </ol>
        <p class="streak-label">Level 3</p>
      </div>
    </div>
    <div class="levels-copy">
      {eyebrow("Levels and streaks")}
      <h2 id="levels-title">Five levels. One streak. A little every day.</h2>
      <p class="lead">Start at Level 1. Move up to Level 5 as you get better.</p>
      <ul class="ticks">
        <li>{icon("check")}<span><strong>Levels 1 to 5.</strong> Each level asks a little more of you.</span></li>
        <li>{icon("check")}<span><strong>A daily streak.</strong> Send one message in your new language every day to keep it going.</span></li>
        <li>{icon("check")}<span><strong>Your stats.</strong> See what you learned today and how long your streak is.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="privacy" id="privacy" aria-labelledby="privacy-title">
  <div class="wrap privacy-in">
    <div class="privacy-copy">
      {eyebrow("Privacy")}
      <h2 id="privacy-title">What you type never leaves your phone</h2>
      <p class="lead">{esc(NAME)} translates on your phone with Google ML Kit. The keyboard does not send what you type to us, to Google or to anyone else. Only your chat app sends the messages you choose to send.</p>
      <p><a class="on-band" href="privacy.html">Read the privacy policy</a></p>
    </div>
    <ul class="facts">
      <li>{icon("phone")}<div><h3>Translation on the phone</h3><p>Each language pack downloads once, about 30 MB. After that, translation also works offline.</p></div></li>
      <li>{icon("lock")}<div><h3>Not in password fields</h3><p>The keyboard does not translate or keep what you type in password fields.</p></div></li>
      <li>{icon("noad")}<div><h3>No ads, no trackers</h3><p>The app shows no ads. This website has no cookies and no trackers.</p></div></li>
      <li>{icon("chart")}<div><h3>What Google gets</h3><p>ML Kit sends Google usage statistics, such as the phone model and the two languages. Never your text.</p></div></li>
    </ul>
  </div>
</section>

<section class="apple" id="apple" aria-labelledby="apple-title">
  <div class="wrap apple-in">
    <div class="apple-copy">
      {eyebrow("iPhone and Mac")}
      <h2 id="apple-title">On an iPhone or a Mac?</h2>
      <p class="lead">{esc(NAME)} starts on Android. Tell us what you use, and we email you when your version is ready.</p>
      {forms.signup(site, "apple")}
    </div>
    <div class="apple-art">
      {cat(site, "thinking", "mascot-apple")}
    </div>
  </div>
</section>

{launch_strip(site)}
</main>"""


def build(site, out):
    return layout.page(site, out, "index.html", TITLE, DESC, body(site))
