# Chat! website implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the Chat! website (home, privacy, terms, press kit, thanks, confirmed, 404) as a static site on GitHub Pages.

**Architecture:** `sitegen/` renders pages from one `Site` settings object (`sitegen/config.py`) into `_site/`. `check.py` checks the result; GitHub Actions runs the tests, the build and the check, then publishes.

**Tech Stack:** Python 3.12 standard library, plain CSS and JavaScript, GitHub Actions, Kit forms.

**Spec:** `docs/superpowers/specs/2026-11-27-chat-website-design.md`

## Global Constraints

- No third-party scripts, styles, fonts, frames or cookies. Content Security Policy in a `<meta>` tag on every page; `form-action` allows only `'self'` and the Kit host.
- No inline `style=`, `<style>`, event-handler attributes or inline scripts, except the one hashed head script.
- First load of the home page (HTML, CSS, JS, preloaded fonts) under 250 KB, video excluded.
- Text contrast at least 4.5:1; every control works with the keyboard; motion stops under `prefers-reduced-motion`.
- Language count is 59 (ML Kit). Launch date is Tuesday 23 March 2027.

## Review Focus

1. Kit form ID not set yet → the form must show as disabled "Sign-up opens soon", never post nowhere.
2. Stage "preregister" without a Play URL → the build must stop with a clear message.
3. Visitor with JavaScript off → the demo shows the finished sentence; forms still post.
4. Custom domain set → `CNAME` written, every address uses the new domain, the 404 page links from `/`.
5. A brand file added → its placeholder disappears and the checker stops listing it.

---

### Task 1: Generator core and checker

**Files:** `sitegen/config.py`, `sitegen/brand.py`, `sitegen/layout.py`, `sitegen/meta.py`, `sitegen/__init__.py`, `build.py`, `check.py`, `tests/test_site.py`

**Interfaces:**
- Produces: `Site` (frozen dataclass), `SITE`; `build_all(site: Site = SITE, out: str = OUT) -> list[str]`; `check.run(out: str, site: Site) -> dict[str, list[str]]`; `brand.find(site, slot) -> str | None`.

- [ ] Write tests for Review Focus 1, 2, 4, 5, the CSP `form-action`, and a checker test that flags an inline `style=`.
- [ ] Run `python -m unittest -v`: they fail.
- [ ] Implement the modules.
- [ ] Run the tests: they pass. Commit.

### Task 2: Home page, styles, font and demo

**Files:** `sitegen/pages/home.py`, `sitegen/forms.py`, `assets/site.css`, `assets/site.js`, `assets/fonts/`

- [ ] Test: the default build passes `check.run` with no problems; the home page has sections `#how`, `#levels`, `#privacy`, `#apple`, `#join`.
- [ ] Implement; build; screenshot at 390, 820 and 1280 px in light and dark. Commit.

### Task 3: Legal pages, press kit, thanks pages

**Files:** `sitegen/pages/privacy.py`, `terms.py`, `press.py`, `thanks.py`, `notfound.py`, `docs/legal-checklist.md`

- [ ] Test: the privacy page never contains "anonymous"; it names ML Kit, language packs, GitHub, Kit.
- [ ] Implement; build; check. Commit.

### Task 4: Publishing and setup guide

**Files:** `.github/workflows/site.yml`, `.github/dependabot.yml`, `README.md`, `SECURITY.md`

- [ ] Workflow: tests, build, check, publish; actions pinned to commits. README: Kit forms, domain, DNS, Pages. Commit.
