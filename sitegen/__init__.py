"""Generator for the Chat! website.

    config.py   settings (SITE), security policy, launch facts
    brand.py    logo, mascot, video and pictures, and their placeholders
    parts.py    small building blocks (icons, marked blanks, section titles)
    forms.py    the two Kit sign-up forms and the Google Play buttons
    layout.py   the frame around every page (<head>, header, footer)
    meta.py     search and sharing tags, sitemap.xml, robots.txt, CNAME
    pages/      one module per page
"""
import os
import shutil
import zipfile

from . import brand, meta
from .config import OUT, ROOT, SITE

KIT_ZIP = "chat-press-kit.zip"


def build_all(site=SITE, out=OUT):
    """Build the whole site into out/ (normally _site/) from scratch. Returns the page names."""
    from .pages import ALL

    site.validate()
    if os.path.basename(out) != "_site":  # never wipe anything but an output folder
        raise SystemExit("unexpected output folder: " + out)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(out, "assets"), ignore=shutil.ignore_patterns("brand"))
    brand_out = os.path.join(out, "assets", "brand")
    os.makedirs(brand_out)
    for name, path in brand.files(site):
        shutil.copy2(path, os.path.join(brand_out, name))
    press_kit_zip(site, out)
    built = [build(site, out) for build in ALL]
    meta.finish(site, out, built)
    return built


def press_kit_zip(site, out):
    """One download with every brand file, for journalists. Only made when there are files."""
    found = brand.files(site)
    if not found:
        return None
    path = os.path.join(out, KIT_ZIP)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, src in found:
            z.write(src, name)
    return path
