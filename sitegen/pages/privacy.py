"""The privacy policy, in plain words, for Canada (PIPEDA, Quebec) and the EU and UK (GDPR, UK GDPR).

Every statement about the app must match the app. docs/legal-checklist.md lists each one to check
before launch. Have a lawyer read the whole page before launch.
"""
from .. import layout
from ..config import LANGUAGES, NAME
from ..parts import eyebrow, fact, mailto

TITLE = f"Privacy policy · {NAME}"
DESC = f"How {NAME} handles your data: the keyboard translates on your phone, the website has no trackers, and the waitlist is opt-in."

ML_KIT_DISCLOSURE = "https://developers.google.com/ml-kit/android-data-disclosure"
GITHUB_PAGES = "https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages#data-collection"
GITHUB_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
GOOGLE_PRIVACY = "https://policies.google.com/privacy"
KIT_PRIVACY = "https://kit.com/privacy"
KIT_DPA = "https://kit.com/dpa"
OPC = "https://www.priv.gc.ca/en/report-a-concern/"
CAI = "https://www.cai.gouv.qc.ca/"
EDPB = "https://www.edpb.europa.eu/about-edpb/about-edpb/members_en"
ICO = "https://ico.org.uk/make-a-complaint/"


def link(href, text):
    return f'<a href="{href}" rel="noopener">{text}</a>'


def body(site):
    support = mailto(site.email("support"))
    company = fact(site.company, "company legal name")
    return f"""<main id="main" class="doc">
<div class="wrap doc-in">
  <header class="doc-head">
    {eyebrow("Legal")}
    <h1>Privacy policy</h1>
    <p class="doc-date">Last updated: {site.legal_updated}</p>
  </header>

  <aside class="short" aria-labelledby="short-title">
    <h2 id="short-title">The short version</h2>
    <ul>
      <li>The {NAME} keyboard translates on your phone. It does not send what you type to us, to Google or to anyone else. (Your chat app still sends the messages you choose to send.)</li>
      <li>Google ML Kit, the part that translates, downloads language packs and sends Google usage statistics. These statistics do not contain what you type.</li>
      <li>This website has no cookies, no analytics and no trackers.</li>
      <li>If you join a waitlist, we keep your email address only to send you news about {NAME} and its launch. You can leave at any time.</li>
    </ul>
  </aside>

  <nav class="toc" aria-label="On this page">
    <ol>
      <li><a href="#who">Who we are</a></li>
      <li><a href="#app">The {NAME} keyboard</a></li>
      <li><a href="#website">This website</a></li>
      <li><a href="#waitlist">The waitlists</a></li>
      <li><a href="#sharing">Who else gets data</a></li>
      <li><a href="#rights">Your rights</a></li>
      <li><a href="#children">Children</a></li>
      <li><a href="#changes">Changes and contact</a></li>
    </ol>
  </nav>

  <section id="who">
    <h2>1. Who we are</h2>
    <p>{NAME} is made by {company}, a company in {fact(site.province, "province")}, Canada ("we", "us"). We decide how your data is used, and we are responsible for it.</p>
    <p>Write to us at {support} or by post to {fact(site.address, "mailing address")}.</p>
    <p>The person in charge of privacy is {fact(site.privacy_person, "name and title")}. You can reach this person at the same email address.</p>
  </section>

  <section id="app">
    <h2>2. The {NAME} keyboard</h2>
    <h3>What you type</h3>
    <p>A keyboard must read what you type to show letters, words and translations. {NAME} does all of this on your phone. Translation runs on your phone with Google ML Kit. The keyboard does not send what you type to us, to Google or to any other company. We cannot see it. Your chat app, not {NAME}, sends the messages you choose to send.</p>
    <h3>Password and private fields</h3>
    <p>The keyboard does not translate or keep anything you type in password fields. It also does not translate or keep text in fields where an app asks keyboards not to learn from what you type (Android's "no personalised learning" setting).</p>
    <h3>Android's warning</h3>
    <p>When you turn on any keyboard, Android warns that the keyboard may be able to collect all the text you type. Android shows this warning for every keyboard. {NAME} does not collect your text.</p>
    <h3>What stays on your phone</h3>
    <p>The app keeps your settings, your languages, your level, your streak, your stats and the words you practise on your phone only. We do not get a copy. When you remove the app or clear its data, Android deletes them.</p>
    <h3>Google ML Kit</h3>
    <p><strong>Language packs.</strong> When you choose a language, the app downloads its language pack from Google. One pack is about 30 MB. After the download, translation works offline. Like any download, Google receives the internet (IP) address of your phone to send the file.</p>
    <p><strong>Usage statistics.</strong> ML Kit sends Google details about how it runs. Google says it uses them for diagnostics and usage analytics. They include:</p>
    <ul>
      <li>the phone maker, model, Android version and build, and the phone's hardware for machine learning;</li>
      <li>the app's name and version;</li>
      <li>an ID for this installation, which Google says is not intended to uniquely identify you or your phone;</li>
      <li>the ML Kit feature, its version and settings, and the type of event (for example, a language-pack download);</li>
      <li>how fast translation runs, and error codes;</li>
      <li>the two languages you translate between, and the size of the text (how long it is, never the text).</li>
    </ul>
    <p>Google says that ML Kit encrypts these details in transit and does not transfer them to third parties. The full list is in {link(ML_KIT_DISCLOSURE, "Google's ML Kit data disclosure")}. For how Google handles data in general, see the {link(GOOGLE_PRIVACY, "Google Privacy Policy")}. Under the GDPR and UK GDPR, our legal basis is our legitimate interest in a translation feature that works.</p>
    <h3>Pro, through Google Play</h3>
    <p>Google Play sells {NAME} Pro and handles the payment. We never see your card. Google Play gives us an order record: the order number, the product, the price, the date and your country or region. We use it to switch on Pro, to give refunds, and for our accounts and taxes. Canadian tax law makes us keep these records for six years. Legal basis: the contract with you, and our legal duties.</p>
    <h3>Crash reports and reviews</h3>
    <p>If you let your phone share usage and diagnostics with Google, Google Play gives us crash reports and performance numbers for the app ("Android vitals"). They show the phone model, the Android version and what went wrong, not who you are. We use them only to fix bugs.</p>
    <p>If you rate the app inside the app, Google Play handles the review. Google Play shows your public reviews with your Google Play name.</p>
  </section>

  <section id="website">
    <h2>3. This website</h2>
    <p>This website has no cookies, no analytics, no ads and no trackers. Its fonts, pictures, video and code all come from this website. No other company's code runs on it.</p>
    <p>GitHub, Inc. (USA) hosts the website with GitHub Pages. GitHub says: "When a GitHub Pages site is visited, the visitor's IP address is logged and stored for security purposes" (see {link(GITHUB_PAGES, "GitHub Pages")} and the {link(GITHUB_PRIVACY, "GitHub Privacy Statement")}). We do not get these logs.</p>
    <p>If you email us, we use your message and your email address only to answer you. We delete them two years after our last message, unless the law makes us keep them longer.</p>
  </section>

  <section id="waitlist">
    <h2>4. The waitlists</h2>
    <p>There are two waitlists: one for the Android app, and one for people with an iPhone or a Mac.</p>
    <h3>What we keep</h3>
    <ul>
      <li>your email address;</li>
      <li>which list you joined and, for the iPhone and Mac list, which device you chose;</li>
      <li>when you joined and when you confirmed. Our email service also records technical details of the sign-up, such as your internet (IP) address, as proof of your consent.</li>
    </ul>
    <h3>Why</h3>
    <p>To email you about {NAME}: the invitation to the test, launch day, your version for iPhone or Mac, and big news. We do not sell your email address. We do not give it to anyone else to use for their own purposes.</p>
    <h3>Your consent</h3>
    <p>You join only when you give us your email address and then tap the link in our confirmation email. Under the GDPR and UK GDPR, our legal basis is your consent. In Canada, it is your express consent under Canada's anti-spam law (CASL) and PIPEDA. Every email has a one-tap unsubscribe link, and you can also write to {support}. You must be 16 or older to join.</p>
    <h3>Email statistics</h3>
    <p>Our emails can record whether an email was opened and which links in it were clicked. We look at these numbers only as totals, to know whether our emails are useful. If you turn off pictures in your email app, opens are not recorded; clicks on links still are.</p>
    <h3>Our email service</h3>
    <p>Kit (ConvertKit LLC, USA) keeps the lists and sends the emails for us. Kit may use this data only to give us its service, under a data processing agreement. See the {link(KIT_PRIVACY, "Kit privacy policy")} and the {link(KIT_DPA, "Kit data processing agreement")}.</p>
    <h3>How long</h3>
    <p>We delete the Android list six months after the Android launch. We delete the iPhone and Mac list six months after we tell you that your version is ready, and no later than three years after you joined. When you unsubscribe, Kit marks you as unsubscribed and we never email you again. To have your details deleted completely, write to {support}.</p>
  </section>

  <section id="sharing">
    <h2>5. Who else gets data</h2>
    <ul>
      <li><strong>Google</strong> (ML Kit and Google Play), as described in section 2.</li>
      <li><strong>GitHub</strong>, which hosts this website (section 3).</li>
      <li><strong>Kit</strong>, which sends our emails (section 4).</li>
      <li>Our email provider and our domain provider, which carry the emails you send us.</li>
      <li>Authorities, but only when the law makes us give them data.</li>
    </ul>
    <p>These companies keep data in the USA and in other countries. Data in another country can be seen by its courts and its authorities under that country's laws. For people in the EU and the UK, the transfers to the USA are protected by the EU-US Data Privacy Framework and its UK extension, or by the standard contractual clauses that the European Commission and the UK approved.</p>
  </section>

  <section id="rights">
    <h2>6. Your rights</h2>
    <p>You can ask us to show you the data we keep about you, to correct it or to delete it. You can withdraw your consent at any time; this does not change what we did before. Write to {support}. We answer within 30 days. We may ask you to write from the email address you signed up with, so that we know the request comes from you.</p>
    <p><strong>In Canada</strong>, PIPEDA gives you these rights. If you are not happy with our answer, you can complain to the {link(OPC, "Office of the Privacy Commissioner of Canada")}. In Quebec, you can also ask for your data in a common format, and you can complain to the {link(CAI, "Commission d'accès à l'information")}.</p>
    <p><strong>In the EU and the UK</strong>, the GDPR and UK GDPR also let you limit or object to how we use your data, and get your data in a common format. You can complain to the data protection authority in your country ({link(EDPB, "list of EU authorities")}) or, in the UK, to the {link(ICO, "Information Commissioner's Office")}.</p>
  </section>

  <section id="children">
    <h2>7. Children</h2>
    <p>{NAME} is not made for children under 13, and the waitlists are for people aged 16 or older. If we learn that a child gave us their email address, we delete it.</p>
  </section>

  <section id="changes">
    <h2>8. Changes and contact</h2>
    <p>When this policy changes, we put the new version on this page with a new date. If a change is important, we also email the people on the waitlists.</p>
    <p>Questions: {support}. {NAME} translates in {LANGUAGES} languages, but this policy is in English only for now.</p>
  </section>
</div>
</main>"""


def build(site, out):
    return layout.page(site, out, "privacy.html", TITLE, DESC, body(site))
