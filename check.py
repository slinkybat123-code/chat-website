"""Checks the built site in _site/ before it is published.

Run:  python build.py && python check.py
      python check.py --strict   also fail while placeholders or marked blanks are left (use before launch)

Fails (exit code 1) when:
  * a page breaks the security policy: a missing or changed policy tag, an inline style or script,
    an event-handler attribute, a file loaded from another site (src, srcset, poster, <link>),
    an <object>, <embed>, <iframe> or <base>, a refresh redirect, a formaction attribute, or a form
    that posts anywhere but this site or Kit over HTTPS
  * an SVG file in the site holds a script, an event handler or a javascript: address
  * the intro video is over 6 MB
  * an internal link, #anchor, picture, video, font or stylesheet file is missing
  * a page lacks its language, title, description, viewport or one <h1>, or a picture lacks alt text
  * the home page's first load (HTML, CSS, script, preloaded font) is over 250 KB
Lists, without failing: placeholders for brand files, and marked blanks in the legal pages.
"""
import glob
import os
import re
import sys
from html import unescape
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from sitegen import brand  # noqa: E402
from sitegen.config import HEAD_JS, OUT, SITE, csp  # noqa: E402

BUDGET_KB = 250
VIDEO_MB = 6
LOADED = {"stylesheet", "preload", "modulepreload", "icon", "apple-touch-icon", "manifest"}  # <link rel> that load a file
KINDS = ("security policy", "missing files or anchors", "page basics", "page weight")


def local(out, path):
    return os.path.join(out, *unquote(path.split("#")[0].split("?")[0]).split("/"))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def run(out, site):
    """Check every page in out/. Returns {kind: [problem, ...]} with the KINDS above."""
    problems = {kind: [] for kind in KINDS}
    pages = sorted(glob.glob(os.path.join(out, "*.html")))
    kit_host = urlsplit(site.kit_url(0)).netloc
    policy = csp(site)
    ids = {os.path.basename(p): set(re.findall(r'\bid="([^"]+)"', read(p))) for p in pages}

    for path in pages:
        name = os.path.basename(path)
        html = read(path)
        add = lambda kind, what: problems[kind].append(f"{name}: {what}")  # noqa: E731

        # security policy
        tag = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', html)
        if not tag:
            add("security policy", "no Content-Security-Policy tag")
        elif unescape(tag.group(1)) != policy:
            add("security policy", "the policy tag differs from sitegen/config.py")
        if re.search(r"\sstyle\s*=", html, re.I):
            add("security policy", "inline style attribute")
        if re.search(r"<style[\s>]", html, re.I):
            add("security policy", "inline <style> block")
        if re.search(r"\son[a-z]+\s*=", html, re.I):
            add("security policy", "event-handler attribute")
        for tag in re.findall(r"<(object|embed|iframe|frame|applet|base)\b", html, re.I):
            add("security policy", f"<{tag.lower()}> element")
        if re.search(r'http-equiv="?refresh', html, re.I):
            add("security policy", "refresh redirect")
        if re.search(r"\sformaction\s*=", html, re.I):
            add("security policy", "formaction attribute")
        for link in re.findall(r"<link\b[^>]*>", html, re.I):
            rel = re.search(r'\brel="([^"]+)"', link)
            href = re.search(r'\bhref="([^"]+)"', link)
            if rel and href and LOADED & set(rel.group(1).lower().split()) and re.match(r"(https?:)?//", href.group(1)):
                add("security policy", "file from another site: " + href.group(1))
        for srcset in re.findall(r'\bsrcset="([^"]+)"', html, re.I):
            for candidate in srcset.split(","):
                if re.match(r"\s*(https?:)?//", candidate):
                    add("security policy", "file from another site: " + candidate.strip())
                elif candidate.split() and not os.path.exists(local(out, candidate.split()[0])) and not name == "404.html":
                    add("missing files or anchors", "srcset " + candidate.strip())
        for attrs, script in re.findall(r"<script([^>]*)>(.*?)</script>", html, re.S):
            if "src=" in attrs or 'type="application/ld+json"' in attrs:
                continue
            if script != HEAD_JS:
                add("security policy", "inline script that the policy does not allow")
        for form in re.findall(r"<form\b[^>]*>", html, re.I):
            action = re.search(r'\baction="([^"]*)"', form)
            parts = urlsplit(unescape(action.group(1))) if action else None
            if parts and (parts.netloc not in ("", kit_host) or (parts.netloc and parts.scheme != "https")):
                add("security policy", "form posts to " + action.group(1))
        for a in re.findall(r"<a\s[^>]*target=\"_blank\"[^>]*>", html):
            if "noopener" not in a:
                add("security policy", "new-tab link without noopener: " + a[:80])

        # page basics
        if '<html lang="en">' not in html:
            add("page basics", "no lang attribute")
        if not re.search(r"<title>[^<]+</title>", html):
            add("page basics", "no title")
        if '<meta name="description" content="' not in html:
            add("page basics", "no description")
        if 'name="viewport"' not in html:
            add("page basics", "no viewport tag")
        if len(re.findall(r"<h1[\s>]", html)) != 1:
            add("page basics", "not exactly one <h1>")
        for img in re.findall(r"<img\b[^>]*>", html):
            if " alt=" not in img:
                add("page basics", "picture without alt text: " + img[:80])

        # every file and anchor the page points at
        for attr, url in re.findall(r'\b(href|src|poster)="([^"]+)"', html):
            url = unescape(url)
            if url.startswith(("mailto:", "tel:", "data:")):
                continue
            if url.startswith(site.url):  # this site's full address (canonical, sharing picture)
                url = url[len(site.url):] or "index.html"
            elif url.startswith(site.root):  # links from the site root, on the 404 page
                url = url[len(site.root):] or "index.html"
            if url.startswith(("http", "//")):
                if attr in ("src", "poster"):
                    add("security policy", "file from another site: " + url)
                continue
            target, _, frag = url.partition("#")
            target = target.split("?")[0]
            if target and not os.path.exists(local(out, target)):
                add("missing files or anchors", url)
                continue
            page = target or name
            if frag and page.endswith(".html") and frag not in ids.get(page, set()):
                add("missing files or anchors", url)
        for ref in re.findall(r'<meta property="og:image" content="([^"]+)"', html):
            if not os.path.exists(local(out, ref[len(site.url):] if ref.startswith(site.url) else ref)):
                add("missing files or anchors", "sharing picture " + ref)

    # files the stylesheet points at (fonts)
    css_path = os.path.join(out, "assets", "site.css")
    for ref in re.findall(r"url\(['\"]?([^'\")]+)['\"]?\)", read(css_path)):
        if not ref.startswith("data:") and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(css_path), ref))):
            problems["missing files or anchors"].append("site.css: " + ref)

    # SVG files are served as they are, outside the pages' policy: no scripts in them
    for path in glob.glob(os.path.join(out, "**", "*.svg"), recursive=True):
        svg = read(path)
        if re.search(r"<script|\son[a-z]+\s*=|javascript:|<foreignObject", svg, re.I):
            problems["security policy"].append(os.path.relpath(path, out).replace(os.sep, "/") + ": script or handler in an SVG file")

    # the intro video: it plays on phones, often on mobile data
    for path in glob.glob(os.path.join(out, "**", "*.mp4"), recursive=True):
        if os.path.getsize(path) > VIDEO_MB * 1024 * 1024:
            problems["page weight"].append(f"{os.path.basename(path)}: {os.path.getsize(path) / 1048576:.1f} MB, over {VIDEO_MB} MB")

    # weight of the home page's first load
    total = first_load(out)
    if total > BUDGET_KB * 1024:
        problems["page weight"].append(f"index.html: first load is {total / 1024:.0f} KB, over {BUDGET_KB} KB")
    return problems


def first_load(out):
    """Bytes of the home page plus the stylesheet, script and fonts it preloads."""
    path = os.path.join(out, "index.html")
    if not os.path.exists(path):
        return 0
    html = read(path)
    refs = re.findall(r'<link rel="(?:stylesheet|preload)"[^>]*href="([^"]+)"', html) + re.findall(r'<script src="([^"]+)"', html)
    return os.path.getsize(path) + sum(os.path.getsize(local(out, r)) for r in refs if os.path.exists(local(out, r)))


def placeholders(out):
    """Names of the brand placeholders still shown on the site, for example ["logo", "video"]."""
    found = set()
    for path in glob.glob(os.path.join(out, "*.html")):
        found.update(re.findall(r'data-placeholder="([^"]+)"', read(path)))
    return sorted(found)


def blanks(out):
    """Marked blanks for facts the owner still has to give, as "page: what"."""
    found = []
    for path in sorted(glob.glob(os.path.join(out, "*.html"))):
        for what in re.findall(r"<mark class=\"todo\" data-todo>\[([^\]]+)\]</mark>", read(path)):
            found.append(f"{os.path.basename(path)}: {unescape(what)}")
    return sorted(set(found))


def main():
    if not os.path.isdir(OUT):
        print("no _site/ folder: run python build.py first")
        return 1
    problems = run(OUT, SITE)
    pages = len(glob.glob(os.path.join(OUT, "*.html")))
    print(f"pages: {pages}   first load of the home page: {first_load(OUT) / 1024:.0f} KB (budget {BUDGET_KB} KB)")
    failed = False
    for kind, items in problems.items():
        print(f"{kind}: {len(items)}")
        for item in items[:25]:
            print("   ", item)
        failed = failed or bool(items)
    left, todo, files = placeholders(OUT), blanks(OUT), brand.missing(SITE)
    print(f"placeholders still on the site: {len(left)}" + (f" ({', '.join(left)})" if left else ""))
    print(f"brand files still missing in assets/brand/: {len(files)}" + (f" ({', '.join(files)})" if files else ""))
    print(f"marked blanks in the text: {len(todo)}")
    for item in todo:
        print("   ", item)
    if "--strict" in sys.argv and (left or todo or files):
        failed = True
    print("RESULT:", "FAILED" if failed else "OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
