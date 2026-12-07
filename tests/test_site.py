"""Tests for the Chat! site generator and checker.

Run:  python -m unittest -v
Each test builds the site into a temporary folder, so _site/ is never touched.
"""
import dataclasses
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import check  # noqa: E402
from sitegen import build_all  # noqa: E402
from sitegen.config import HEAD_JS_HASH, SITE, csp  # noqa: E402

PLAY = "https://play.google.com/store/apps/details?id=com.example.chat"


class Built(unittest.TestCase):
    """Builds a site with the given settings into a temporary folder."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.out = os.path.join(self.tmp, "_site")
        self.brand = os.path.join(self.tmp, "brand")
        os.makedirs(self.brand)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def build(self, **changes):
        self.site = dataclasses.replace(SITE, brand_dir=self.brand, **changes)
        build_all(self.site, self.out)
        return self.site

    def page(self, name):
        with open(os.path.join(self.out, name), encoding="utf-8") as f:
            return f.read()


class Stages(Built):
    def test_waitlist_stage_posts_to_kit(self):
        self.build(kit_android="1234567")
        home = self.page("index.html")
        self.assertIn('action="https://app.kit.com/forms/1234567/subscriptions"', home)
        self.assertIn('name="email_address"', home)
        self.assertIn("Join the waitlist", home)

    def test_waitlist_without_form_id_is_a_disabled_placeholder(self):
        self.build(kit_android="", kit_apple="")
        home = self.page("index.html")
        self.assertNotIn("app.kit.com/forms/", home)
        self.assertIn('data-placeholder="form-android"', home)
        self.assertIn("Sign-up opens soon", home)
        self.assertRegex(home, r"<button[^>]*disabled")

    def test_preregister_stage_shows_the_play_button(self):
        self.build(stage="preregister", play_url=PLAY, kit_android="1234567", kit_apple="7654321")
        home = self.page("index.html")
        self.assertIn("Pre-register on Google Play", home)
        self.assertIn(f'href="{PLAY.replace("&", "&amp;")}"', home)
        self.assertNotIn("forms/1234567/", home)  # the Android waitlist form is gone
        self.assertIn("forms/7654321/", home)  # the iPhone and Mac form stays

    def test_live_stage_shows_get_it_on_google_play(self):
        self.build(stage="live", play_url=PLAY)
        self.assertIn("Get it on Google Play", self.page("index.html"))

    def test_preregister_without_play_url_stops_the_build(self):
        with self.assertRaises(SystemExit) as stop:
            self.build(stage="preregister", play_url="")
        self.assertIn("play_url", str(stop.exception))

    def test_unknown_stage_stops_the_build(self):
        with self.assertRaises(SystemExit):
            self.build(stage="soon")


class Policy(Built):
    def test_form_action_allows_only_self_and_kit(self):
        self.assertIn("form-action 'self' https://app.kit.com https://slinkybat123-code.github.io", csp(SITE))
        self.assertIn("script-src 'self' 'sha256-", csp(SITE))
        self.assertIn("connect-src 'none'", csp(SITE))

    def test_every_page_carries_the_policy(self):
        self.build()
        for name in os.listdir(self.out):
            if name.endswith(".html"):
                self.assertIn('http-equiv="Content-Security-Policy"', self.page(name), name)

    def test_default_build_passes_the_checker(self):
        self.build()
        problems = check.run(self.out, self.site)
        self.assertEqual({k: v for k, v in problems.items() if v}, {})

    def test_checker_flags_an_inline_style(self):
        self.build()
        path = os.path.join(self.out, "terms.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        with open(path, "w", encoding="utf-8") as f:
            f.write(html.replace("<main", '<main style="color:red"', 1))
        problems = check.run(self.out, self.site)
        self.assertTrue(any("inline style" in p for p in problems["security policy"]))

    def test_checker_flags_a_form_posting_elsewhere(self):
        self.build()
        path = os.path.join(self.out, "terms.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        with open(path, "w", encoding="utf-8") as f:
            f.write(html.replace("</main>", '<form action="https://evil.example/x" method="post"></form></main>', 1))
        problems = check.run(self.out, self.site)
        self.assertTrue(any("evil.example" in p for p in problems["security policy"]))


class Review(Built):
    """Faults found in the first review."""

    def inject(self, page, markup):
        path = os.path.join(self.out, page)
        with open(path, encoding="utf-8") as f:
            html = f.read()
        with open(path, "w", encoding="utf-8") as f:
            f.write(html.replace("</main>", markup + "</main>", 1))

    def test_policy_is_exactly_this(self):
        site = dataclasses.replace(SITE, domain="chatpurr.com")
        self.assertEqual(csp(site), "; ".join([
            "default-src 'self'", f"script-src 'self' '{HEAD_JS_HASH}'", "style-src 'self'", "img-src 'self' data:",
            "font-src 'self'", "media-src 'self'", "connect-src 'none'", "frame-src 'none'", "object-src 'none'",
            "base-uri 'none'",
            "form-action 'self' https://app.kit.com https://slinkybat123-code.github.io https://chatpurr.com",
            "upgrade-insecure-requests"]))

    def test_checker_flags_each_kind_of_unsafe_markup(self):
        self.build()
        bad = {
            "stylesheet": '<link rel="stylesheet" href="https://evil.example/a.css">',
            "srcset": '<img alt="" src="assets/img/icon.svg" srcset="https://evil.example/a.png 2x">',
            "refresh": '<meta http-equiv="refresh" content="0; url=https://evil.example/">',
            "formaction": '<button formaction="https://evil.example/x">x</button>',
            "plain http": '<form action="http://app.kit.com/forms/1/subscriptions" method="post"></form>',
            "single-quoted style": "<p style='color:red'>x</p>",
            "capital handler": '<p ONCLICK="x()">x</p>',
            "object": '<object data="https://evil.example/x"></object>',
        }
        for what, markup in bad.items():
            with self.subTest(what):
                build_all(self.site, self.out)
                self.inject("terms.html", markup)
                self.assertTrue(check.run(self.out, self.site)["security policy"], what)

    def test_brand_svg_with_a_script_fails_the_check(self):
        with open(os.path.join(self.brand, "mascot.svg"), "w", encoding="utf-8") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
        self.build()
        self.assertTrue(any("mascot.svg" in p for p in check.run(self.out, self.site)["security policy"]))

    def test_home_page_links_stay_on_the_page(self):
        self.build()
        home = self.page("index.html")
        self.assertIn('href="#how"', home)
        self.assertIn('href="#join"', home)
        self.assertNotIn('href="index.html#', home)
        self.assertIn('href="index.html#how"', self.page("privacy.html"))

    def test_switched_off_form_says_so_in_readable_text(self):
        self.build(kit_android="")
        self.assertRegex(self.page("index.html"), r'<p class="soon"[^>]*>Sign-up opens soon')

    def test_screenshots_sort_by_number(self):
        for n in (1, 2, 10):
            open(os.path.join(self.brand, f"screenshot-{n}.png"), "wb").close()
        from sitegen import brand
        self.assertEqual(brand.screenshots(dataclasses.replace(SITE, brand_dir=self.brand)),
                         ["assets/brand/screenshot-1.png", "assets/brand/screenshot-2.png", "assets/brand/screenshot-10.png"])

    def test_kit_form_number_must_be_plain_digits(self):
        with self.assertRaises(SystemExit):
            self.build(kit_android="\u00b2")

    def test_live_stage_no_longer_counts_down(self):
        self.build(stage="live", play_url=PLAY)
        self.assertNotIn("Launch day:", self.page("index.html"))
        self.assertNotIn("launch day", self.page("confirmed.html"))

    def test_keyboard_claims_are_scoped_to_the_keyboard(self):
        self.build()
        policy = self.page("privacy.html")
        self.assertNotIn("not intended to identify", policy)
        self.assertIn("not intended to uniquely identify", policy)


class Domain(Built):
    def test_custom_domain_writes_cname_and_uses_it_everywhere(self):
        self.build(domain="chatpurr.com")
        with open(os.path.join(self.out, "CNAME"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "chatpurr.com\n")
        home = self.page("index.html")
        self.assertIn('rel="canonical" href="https://chatpurr.com/"', home)
        self.assertNotIn("github.io", home.replace(csp(self.site), ""))  # only the policy may name it (Kit redirects)
        self.assertIn('href="/privacy.html"', self.page("404.html"))
        self.assertIn("https://chatpurr.com/sitemap.xml", self.page("robots.txt"))

    def test_github_address_has_no_cname_and_a_repository_root_for_404(self):
        self.build(domain="")
        self.assertFalse(os.path.exists(os.path.join(self.out, "CNAME")))
        self.assertIn('href="/chat-website/privacy.html"', self.page("404.html"))


class Brand(Built):
    def test_missing_files_show_labelled_placeholders(self):
        self.build()
        home = self.page("index.html")
        self.assertIn('data-placeholder="mascot"', home)
        self.assertIn("mascot", check.placeholders(self.out))
        from sitegen import brand
        self.assertIn("video", brand.missing(self.site))

    def test_demo_is_at_the_top_until_the_video_exists(self):
        self.build()
        home = self.page("index.html")
        self.assertLess(home.index('id="demo"'), home.index('id="how"'))
        self.assertNotIn("<video", home)
        with open(os.path.join(self.brand, "intro-4x5.mp4"), "wb") as f:
            f.write(b"\x00\x00\x00\x18ftypmp42")
        self.build()
        home = self.page("index.html")
        self.assertLess(home.index("<video"), home.index('id="how"'))
        self.assertGreater(home.index('id="demo"'), home.index('id="how"'))
        self.assertEqual(home.count('id="demo"'), 1)
        self.assertEqual(home.count('id="languages"'), 1)

    def test_brand_kit_files_show_the_cat_and_the_dark_logo(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle cx="5" cy="5" r="5"/></svg>'
        for name in ("logo.svg", "logo-dark.svg", "mascot.svg", "cat-waving.svg", "cat-streak.svg", "cat-shocked.svg"):
            with open(os.path.join(self.brand, name), "w", encoding="utf-8") as f:
                f.write(svg)
        self.build()
        home = self.page("index.html")
        self.assertIn('<source srcset="assets/brand/logo-dark.svg" media="(prefers-color-scheme: dark)">', home)
        self.assertIn('src="assets/brand/cat-streak.svg"', home)
        self.assertIn('class="demo-cat" src="assets/brand/cat-waving.svg"', home)
        self.assertIn("cat-shocked.svg", home)  # the demo cat's pose for a wrong box
        self.assertIn('src="assets/brand/mascot.svg"', home)  # a pose without its file falls back to the mascot
        self.assertNotIn("data-placeholder", home.replace('data-placeholder="form-', ""))
        self.assertIn('src="assets/brand/cat-shocked.svg"', self.page("404.html").replace("/chat-website/", ""))
        self.assertEqual(check.run(self.out, self.site)["missing files or anchors"], [])

    def test_languages_card_lists_every_ml_kit_language(self):
        from sitegen.config import LANGUAGES
        from sitegen.pages.home import ML_KIT_LANGUAGES
        self.assertEqual(len(set(ML_KIT_LANGUAGES)), LANGUAGES)
        self.build()
        card = self.page("index.html").split('class="lang-list">')[1].split("</ul>")[0]
        self.assertEqual(card.count("<li>"), LANGUAGES)

    def test_a_brand_file_replaces_its_placeholder(self):
        with open(os.path.join(self.brand, "mascot.svg"), "w", encoding="utf-8") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle cx="5" cy="5" r="5"/></svg>')
        with open(os.path.join(self.brand, "intro-4x5.mp4"), "wb") as f:
            f.write(b"\x00\x00\x00\x18ftypmp42")
        self.build()
        home = self.page("index.html")
        self.assertNotIn('data-placeholder="mascot"', home)
        self.assertIn('src="assets/brand/mascot.svg', home)
        self.assertIn('<video', home)
        self.assertNotIn("mascot", check.placeholders(self.out))
        self.assertTrue(os.path.exists(os.path.join(self.out, "assets", "brand", "mascot.svg")))
        self.assertEqual(check.run(self.out, self.site)["missing files or anchors"], [])

    def test_press_kit_zip_holds_the_brand_files(self):
        with open(os.path.join(self.brand, "logo.svg"), "w", encoding="utf-8") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"/>')
        self.build()
        import zipfile
        with zipfile.ZipFile(os.path.join(self.out, "chat-press-kit.zip")) as z:
            self.assertIn("logo.svg", z.namelist())
        self.assertIn('href="chat-press-kit.zip"', self.page("press.html"))


class Content(Built):
    def test_home_page_has_every_section(self):
        self.build()
        home = self.page("index.html")
        for section in ("join", "how", "demo", "levels", "privacy", "apple"):
            self.assertRegex(home, rf'id="{section}"')
        self.assertIn("Learn a language just by texting", home)
        self.assertIn("59 languages", home)

    def test_privacy_policy_matches_the_app(self):
        self.build()
        policy = self.page("privacy.html")
        self.assertNotIn("anonymous", policy.lower())  # Google's own page does not say so
        for words in ("ML Kit", "language pack", "phone model", "password", "GitHub", "Kit", "PIPEDA", "GDPR"):
            self.assertIn(words, policy)

    def test_blank_legal_facts_are_marked_and_filled_facts_are_not(self):
        self.build(company="")
        self.assertIn("data-todo", self.page("privacy.html"))
        self.build(company="1234567 Canada Inc.", address="1 Main St, Toronto ON", province="Ontario", privacy_person="Sam Lee, Director")
        policy = self.page("privacy.html")
        self.assertNotIn("data-todo", policy)
        self.assertIn("1234567 Canada Inc.", policy)

    def test_no_page_loads_anything_from_another_site(self):
        self.build(kit_android="1", kit_apple="2")
        for name in os.listdir(self.out):
            if name.endswith(".html"):
                html = self.page(name)
                for url in re.findall(r'\b(?:src|href)="(https?://[^"]+)"', html):
                    if re.search(r'\bsrc="' + re.escape(url), html):
                        self.fail(f"{name} loads {url}")


if __name__ == "__main__":
    unittest.main()
