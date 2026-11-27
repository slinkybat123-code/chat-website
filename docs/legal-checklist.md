# Legal checklist before launch

The privacy policy (`sitegen/pages/privacy.py`) must match the app exactly. It was written on
27 November 2026 from the launch plan and Google's ML Kit data disclosure, not from the app's code.
Check each line against the app. If a line is not true, change the app or change the policy.
Then have a lawyer read the privacy policy and the terms.

## The app

- [ ] The app sends no typed text anywhere: no server, no analytics library, no crash library
      (for example Firebase Analytics or Crashlytics).
- [ ] Translation uses only ML Kit on the phone. No online service (the Mac version used MyMemory;
      the Android app must not). **Check first:** a note from 27 November 2026 says the Mac app's
      README describes the Android app sending text to MyMemory for "online languages"
      (`OnlineLanguages.kt`). If that code is in the release build, the site's main claim is false:
      the home page privacy section, section 2 of the policy and the press kit must change.
- [ ] Password fields, and fields with Android's "no personalised learning" flag
      (`IME_FLAG_NO_PERSONALIZED_LEARNING`): no translation, nothing kept.
      **Not true yet:** test APK 0.10.0 ignores this flag. The field-privacy code in the release kit
      (FieldPolicy, TypedDataGuard) must be in the release build. If it is not, remove that sentence
      from section 2 of the policy.
- [ ] Only these stay on the phone: settings, languages, level, streak, stats, practice words.
- [ ] Android backup: by default (`android:allowBackup="true"`), Android can copy app data to the
      user's Google account backup. Turn backup off or exclude these files, or add a sentence about
      it to section 2 of the policy.
- [ ] The ML Kit list in section 2 still matches https://developers.google.com/ml-kit/android-data-disclosure
      (that page was last changed on 14 May 2025). Never call these statistics "anonymous":
      Google's page does not.
- [ ] Pro uses Google Play Billing only. If a server checks purchases, add it to section 2: it
      receives the purchase token.
- [ ] The In-App Review API is used (section 2 mentions reviews). If not, remove that paragraph.
- [ ] The app shows a clear notice inside the app, before the keyboard is turned on, that says what
      ML Kit downloads and sends (Google Play's prominent disclosure rule).
- [ ] The Google Play **Data safety** form matches the policy. Data that ML Kit collects counts as
      collected by the app (for example "App info and performance: diagnostics" and "Device or other IDs").

## The waitlists (Kit)

- [ ] Both forms use double opt-in. Creator Network recommendations are off.
- [ ] The company's mailing address is in Kit's email footer.
- [ ] Calendar reminder: delete the Android list six months after launch (23 September 2027).
- [ ] Email to support@ is deleted two years after the last message.

## Questions for the lawyer

1. Do we need a representative in the EU and in the UK (GDPR and UK GDPR, Article 27)?
2. Is "legitimate interests" the right legal basis for ML Kit's statistics? Is Google a separate
   controller for that data?
3. Quebec (Law 25): is a privacy impact assessment needed before data goes outside Quebec (Kit,
   GitHub and Google keep data in the USA)? The person in charge of privacy must be named on the site.
4. Age limits: the app is not for children under 13; the waitlists are for people aged 16 or older.
   Does this fit Google Play's target audience settings and the countries we launch in?
5. CASL: is the consent text under the forms enough, with the confirmation email?
6. The terms: the limit of liability, the governing province, and EU and UK consumer rights for
   subscriptions sold through Google Play.
