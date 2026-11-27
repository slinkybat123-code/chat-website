"""Builds the Chat! website into the _site/ folder.

Run:  python build.py     (then python check.py)

Settings live in sitegen/config.py (SITE), the page text in sitegen/pages/, styles and script in
assets/, brand files in assets/brand/. GitHub Actions runs this on every push to main.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sitegen import build_all  # noqa: E402

if __name__ == "__main__":
    built = build_all()
    print("built", len(built), "pages into _site/:", ", ".join(built))
