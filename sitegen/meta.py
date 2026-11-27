"""Search-engine and sharing tags, structured data, sitemap.xml, robots.txt and CNAME."""
import json
import os
from html import escape as esc

from .config import LANGUAGES, NAME

SUMMARY = (f"{NAME} is an Android keyboard for language learners. Type in your language, then build the "
           f"translation word by word. On-device translation in {LANGUAGES} languages.")

PAGES = {  # page: (name in search breadcrumbs, structured-data type)
    "index.html": ("Home", "WebPage"),
    "privacy.html": ("Privacy policy", "WebPage"),
    "terms.html": ("Terms", "WebPage"),
    "press.html": ("Press kit", "AboutPage"),
}


def url_of(site, slug):
    return site.url + ("" if slug == "index.html" else slug)


def structured_data(site, slug, title, desc):
    org = {"@type": "Organization", "@id": site.url + "#org", "name": site.company or NAME, "url": site.url,
           "email": site.email("hello")}
    if slug == "index.html":
        graph = [
            {"@type": "WebSite", "@id": site.url + "#site", "url": site.url, "name": NAME, "description": desc,
             "publisher": {"@id": org["@id"]}},
            org,
            {"@type": "SoftwareApplication", "name": NAME, "operatingSystem": "Android",
             "applicationCategory": "EducationalApplication", "description": SUMMARY,
             "publisher": {"@id": org["@id"]}},
        ]
    else:
        graph = [
            {"@type": PAGES[slug][1], "url": url_of(site, slug), "name": title, "description": desc,
             "isPartOf": {"@id": site.url + "#site"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": site.url},
                {"@type": "ListItem", "position": 2, "name": PAGES[slug][0], "item": url_of(site, slug)},
            ]},
        ]
    return {"@context": "https://schema.org", "@graph": graph}


def head_extra(site, slug, title, desc, noindex):
    if noindex or slug not in PAGES:
        return '<meta name="robots" content="noindex">'
    data = json.dumps(structured_data(site, slug, title, desc), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return "\n".join([
        f'<link rel="canonical" href="{esc(url_of(site, slug))}">',
        f'<meta property="og:url" content="{esc(url_of(site, slug))}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(NAME)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<script type="application/ld+json">{data}</script>',
    ])


def finish(site, out, built):
    """Write sitemap.xml, robots.txt and, on a custom domain, the CNAME file GitHub Pages reads."""
    pages = [s for s in built if s in PAGES]
    urls = "\n".join(f"  <url><loc>{esc(url_of(site, s))}</loc></url>" for s in pages)
    write(out, "sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    write(out, "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {site.url}sitemap.xml\n")
    if site.domain:
        write(out, "CNAME", site.domain + "\n")
    write(out, ".nojekyll", "")  # publish files as they are; no Jekyll step on GitHub's side
    return len(pages)


def write(out, name, text):
    with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
