"""The frame around every page: <head>, header and footer."""
import os
import re
from html import escape as esc

from . import brand, forms, meta
from .config import HEAD_JS, NAME, csp, stamp

FONT = "assets/fonts/nunito-latin-wght-normal.woff2"  # the face seen first; latin-ext loads only when needed


def wordmark(site):
    """The logo with the cat (brand kit v1): plum letters on light grounds, white letters in dark mode."""
    logo, dark = brand.find(site, "logo"), brand.find(site, "logo-dark")
    if logo:
        img = f'<img class="logo" src="{logo}" alt="{esc(NAME)}" width="114" height="40">'
        return f'<picture><source srcset="{dark}" media="(prefers-color-scheme: dark)">{img}</picture>' if dark else img
    return f'<span class="wordmark" data-placeholder="logo">{esc(NAME)}</span>'


def header(site, here):
    """here = "" on the home page (its links stay on the page), "index.html" on the other pages."""
    href, text = forms.cta(site, short=True, here=here)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html" aria-label="{esc(NAME)} home">{wordmark(site)}</a>
    <nav class="top-nav" aria-label="Main">
      <a href="{here}#how">How it works</a>
      <a href="{here}#privacy">Privacy</a>
      <a href="{here}#apple">iPhone &amp; Mac</a>
    </nav>
    <a class="btn btn-sm" href="{esc(href)}">{esc(text)}</a>
  </div>
</header>"""


def footer(site):
    owner = esc(site.company) if site.company else esc(NAME)
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <a class="brand" href="index.html" aria-label="{esc(NAME)} home">{wordmark(site)}</a>
      <p>A keyboard that teaches a language while you text. Made in Canada.</p>
    </div>
    <nav aria-label="Footer">
      <ul class="foot-links">
        <li><a href="privacy.html">Privacy policy</a></li>
        <li><a href="terms.html">Terms</a></li>
        <li><a href="press.html">Press kit</a></li>
        <li><a href="mailto:{esc(site.email("support"))}">{esc(site.email("support"))}</a></li>
      </ul>
    </nav>
    <p class="legal">© 2026 {owner} · Android and Google Play are trademarks of Google LLC.</p>
  </div>
</footer>
<script src="assets/site.js?v={stamp("site.js")}" defer></script>"""


def icons(site):
    """The browser-tab icon (assets/brand/icon.svg) and the home-screen icon (assets/brand/icon.png).
    Until they exist, stand-ins from assets/img/ are used, and check.py lists them as missing."""
    svg = brand.find(site, "icon") or "assets/img/icon.svg"
    png = brand.find(site, "touch-icon") or "assets/img/apple-touch-icon.png"
    return (f'<link rel="icon" href="{svg}" type="image/svg+xml">\n'
            f'<link rel="apple-touch-icon" href="{png}">')


def page(site, out, slug, title, desc, body, noindex=False):
    """Write one page into out/ and return its file name."""
    og = brand.find(site, "og") or "assets/img/og.png"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp(site)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#FFF8EE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#17112A" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(site.url + og)}">
{meta.head_extra(site, slug, title, desc, noindex)}
{icons(site)}
<link rel="preload" as="font" type="font/woff2" href="{FONT}" crossorigin>
<link rel="stylesheet" href="assets/site.css?v={stamp("site.css")}">
<script>{HEAD_JS}</script>
</head>
<body>
{header(site, "" if slug == "index.html" else "index.html")}
{body}
{footer(site)}
</body>
</html>
"""
    if slug == "404.html":
        html = rooted(site, html)
    with open(os.path.join(out, slug), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return slug


def rooted(site, html):
    """GitHub Pages shows 404.html at whatever address was missing, however deep, so its links and
    files must start from the site root instead of the current folder."""
    return re.sub(r'\b(href|src)="(?!https?:|mailto:|tel:|data:|#|/)', lambda m: f'{m.group(1)}="{site.root}', html)
