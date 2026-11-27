"""Terms of use for the app and this website, in plain words. Have a lawyer read it before launch."""
from .. import layout
from ..config import NAME
from ..parts import eyebrow, fact, mailto

TITLE = f"Terms · {NAME}"
DESC = f"The terms for the {NAME} keyboard app, {NAME} Pro and this website."

PLAY_REFUNDS = "https://support.google.com/googleplay/answer/2479637"
PLAY_CANCEL = "https://support.google.com/googleplay/answer/7018481"


def body(site):
    support = mailto(site.email("support"))
    company = fact(site.company, "company legal name")
    province = fact(site.province, "province")
    return f"""<main id="main" class="doc">
<div class="wrap doc-in">
  <header class="doc-head">
    {eyebrow("Legal")}
    <h1>Terms</h1>
    <p class="doc-date">Last updated: {site.legal_updated}</p>
  </header>

  <section id="agreement">
    <h2>1. These terms</h2>
    <p>These terms are an agreement between you and {company} ("we", "us"). They apply to the {NAME} app, {NAME} Pro and this website. When you use them, you agree to these terms. Our <a href="privacy.html">privacy policy</a> tells you how we handle your data.</p>
  </section>

  <section id="app">
    <h2>2. The app</h2>
    <p>You can download {NAME} free from Google Play. We give you a personal licence to use it on your own devices. You may not sell the app, copy it for others or change it, except where the law allows you to.</p>
  </section>

  <section id="pro">
    <h2>3. {NAME} Pro</h2>
    <ul>
      <li>{NAME} Pro is a paid subscription. Google Play sells it and takes the payment. Google Play shows you the price and the length of any free trial before you buy.</li>
      <li>The subscription renews automatically until you cancel it. You can cancel at any time in Google Play: see {f'<a href="{PLAY_CANCEL}" rel="noopener">how to cancel</a>'}. Pro then stays on until the end of the period you paid for.</li>
      <li>Refunds follow {f'<a href="{PLAY_REFUNDS}" rel="noopener">Google Play\'s refund rules</a>'}. If something went wrong, also write to {support}; we can give refunds ourselves.</li>
      <li>We can change what Pro includes or what it costs. Google Play tells you before a price change applies to you.</li>
    </ul>
  </section>

  <section id="translations">
    <h2>4. Translations can be wrong</h2>
    <p>Software makes the translations on your phone. They are made for short, simple chat messages, and they can be wrong. Read important messages again before you send them. Do not use {NAME} for medical, legal, money, safety or other messages where a wrong word can cause harm. You are responsible for the messages you send.</p>
  </section>

  <section id="use">
    <h2>5. Fair use</h2>
    <p>Do not use {NAME} to break the law, to harm other people, or to attack or overload the app or this website. Do not try to get around the limits of the free version.</p>
  </section>

  <section id="ours">
    <h2>6. Our name and our work</h2>
    <p>The name {NAME}, the cat, the logo, the app, the videos and this website belong to us. Journalists and creators may use the files in our <a href="press.html">press kit</a> when they write or talk about {NAME}</p>
  </section>

  <section id="waitlist">
    <h2>7. The waitlists</h2>
    <p>The waitlists are free. Joining a waitlist does not give you a place in a test or any other right. You can leave at any time with the unsubscribe link in our emails.</p>
  </section>

  <section id="warranty">
    <h2>8. No promises beyond the law</h2>
    <p>We work hard to make {NAME} good, but we give it to you as it is. As far as the law allows, we do not promise that it is free of errors or always available. As far as the law allows, our total responsibility to you is limited to what you paid us for {NAME} Pro in the 12 months before the claim. These limits do not take away rights that consumer law gives you and that cannot be removed by an agreement.</p>
  </section>

  <section id="changes">
    <h2>9. Changes</h2>
    <p>We can change the app, this website and these terms. When the terms change, we put the new version here with a new date. If you keep using {NAME} after a change, the new terms apply.</p>
  </section>

  <section id="law">
    <h2>10. Law</h2>
    <p>The laws of {province} and the federal laws of Canada apply to these terms. If you live in the EU or the UK, you also keep the protection of the consumer laws of your country, and you can go to the courts of your country.</p>
  </section>

  <section id="contact">
    <h2>11. Contact</h2>
    <p>{company}, {fact(site.address, "mailing address")}. Email: {support}.</p>
  </section>
</div>
</main>"""


def build(site, out):
    return layout.page(site, out, "terms.html", TITLE, DESC, body(site))
