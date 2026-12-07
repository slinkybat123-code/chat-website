"""Brand files: logo, mascot, video and pictures.

Put a file with one of the names below into assets/brand/ and rebuild. The page then shows the
file instead of its labelled placeholder. Nothing else needs to change.
"""
import glob
import os
import re
from html import escape as esc

# slot: (file names tried in order, what the file is). The box shapes are in assets/site.css (.ph-*).
SLOTS = {
    "logo": (("logo.svg", "logo.png"), "Logo with the cat, for light grounds, SVG"),
    "logo-dark": (("logo-dark.svg", "logo-dark.png"), "Logo with the cat, for dark grounds, SVG"),
    "icon": (("icon.svg",), "Browser-tab icon, SVG"),
    "touch-icon": (("icon.png",), "Home-screen icon, 512 × 512 PNG"),
    "mascot": (("mascot.svg", "mascot.webp", "mascot.png"), "Mascot (the cat, neutral pose), square, SVG"),
    "video": (("intro-4x5.mp4",), "Intro video, 4:5, 30 s, MP4 (H.264), about 3 MB"),
    "poster": (("intro-4x5.webp", "intro-4x5.jpg", "intro-4x5.png"), "First frame of the video, 810 × 1080"),
    "og": (("og.png", "og.jpg"), "Sharing picture, 1200 × 630"),
}
SHOTS = ("screenshot-*.png", "screenshot-*.jpg", "screenshot-*.webp")
# The cat's poses from brand kit v1 (cat-<pose>.svg). A missing pose falls back to mascot.svg.
POSES = ("waving", "happy", "thinking", "shocked", "streak", "sleeping", "typing")
WEB = "assets/brand/"


def find(site, slot):
    """Web path of the slot's file ("assets/brand/mascot.svg"), or None if there is none yet."""
    for name in SLOTS[slot][0]:
        if os.path.isfile(os.path.join(site.brand_dir, name)):
            return WEB + name
    return None


def pose(site, name):
    """Web path of the cat in one pose ("assets/brand/cat-waving.svg"), else the neutral mascot, else None."""
    if name in POSES and os.path.isfile(os.path.join(site.brand_dir, f"cat-{name}.svg")):
        return f"{WEB}cat-{name}.svg"
    return find(site, "mascot")


def screenshots(site):
    """Web paths of the store screenshots, in name order (screenshot-1.png, screenshot-2.png …)."""
    found = set()
    for pattern in SHOTS:
        found.update(os.path.basename(p) for p in glob.glob(os.path.join(site.brand_dir, pattern)))
    number = lambda name: int(re.search(r"\d+", name).group()) if re.search(r"\d+", name) else 0  # noqa: E731
    return [WEB + name for name in sorted(found, key=lambda n: (number(n), n))]


def files(site):
    """Every brand file there is, as (file name, full path), for the press-kit download."""
    out = []
    for name in sorted(os.listdir(site.brand_dir)) if os.path.isdir(site.brand_dir) else []:
        path = os.path.join(site.brand_dir, name)
        if os.path.isfile(path) and not name.startswith(".") and name != "README.md":
            out.append((name, path))
    return out


def missing(site):
    """The brand files not added yet, as slot names. check.py prints them."""
    return [slot for slot in SLOTS if not find(site, slot)] + ([] if screenshots(site) else ["screenshots"])


def placeholder(slot, extra_class="", label=None):
    """A dashed box that names the file to add. check.py lists every one still on the site."""
    names, what = SLOTS[slot] if slot in SLOTS else ((f"{slot}.png",), label or slot)
    return (f'<div class="ph ph-{slot.split("-")[0]} {extra_class}" data-placeholder="{esc(slot)}" role="img" '
            f'aria-label="{esc(label or what)}: coming soon">'
            f'<span class="ph-what">{esc(label or what)}</span>'
            f'<code class="ph-file">{WEB}{esc(names[0])}</code></div>')
