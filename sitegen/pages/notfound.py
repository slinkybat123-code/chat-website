"""The page GitHub Pages shows for an address that does not exist."""
from .. import layout
from ..config import NAME
from ..parts import eyebrow
from .thanks import picture


def build(site, out):
    body = f"""<main id="main" class="note">
<div class="wrap note-in">
  {picture(site, "shocked")}
  {eyebrow("Error 404")}
  <h1>This page does not exist</h1>
  <p class="lead">The address may be wrong, or the page moved.</p>
  <p><a class="btn" href="index.html">Go to the {NAME} home page</a></p>
  <p><a href="privacy.html">Privacy policy</a> · <a href="press.html">Press kit</a></p>
</div>
</main>"""
    return layout.page(site, out, "404.html", f"Page not found · {NAME}", "This page does not exist.", body, noindex=True)
