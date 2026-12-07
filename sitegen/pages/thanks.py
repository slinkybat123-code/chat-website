"""The pages Kit sends people to: after they sign up (thanks.html) and after they confirm (confirmed.html)."""
from .. import brand, layout
from ..config import LAUNCH_SHORT, NAME
from ..parts import eyebrow, icon


def picture(site, pose):
    """The cat in a pose that fits the page, or the mail icon until the cat's files exist."""
    found = brand.pose(site, pose)
    if found:
        return f'<img class="note-cat" src="{found}" alt="" width="200" height="200">'
    return icon("mail", "ico note-ico")


def small_page(site, pose, title, lead, more):
    return f"""<main id="main" class="note">
<div class="wrap note-in">
  {picture(site, pose)}
  {eyebrow(NAME)}
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
  {more}
  <p><a class="btn btn-quiet" href="index.html">Back to the home page</a></p>
</div>
</main>"""


def build_thanks(site, out):
    body = small_page(
        site, "typing", "Almost done: check your email",
        f"{NAME} sent you an email. Tap the link in it to confirm. Then you are on the list.",
        "<p>No email after five minutes? Look in your spam or promotions folder.</p>")
    return layout.page(site, out, "thanks.html", f"Check your email · {NAME}", "Confirm your email address.", body, noindex=True)


def build_confirmed(site, out):
    news = ("when your version is ready, and when there is big news" if site.stage == "live"
            else f"when there is news: the test, launch day on {LAUNCH_SHORT}, and your version")
    body = small_page(site, "happy", "You are on the list", f"Thank you. We email you {news}.", "")
    return layout.page(site, out, "confirmed.html", f"You are on the list · {NAME}", "Your email address is confirmed.", body, noindex=True)
