# Security

This is a static website: plain HTML, one stylesheet and one script, served by GitHub Pages.
There is no server code, database, login or admin panel. The two sign-up forms post straight to
Kit, the email service; the site itself stores nothing.

What protects it:

- **Content Security Policy** on every page (`sitegen/config.py`). Browsers refuse any script,
  style, font, picture, video or frame that does not come from this site. Forms may post only to
  this site and to Kit. The one inline script is allowed by its hash.
- **No outside code.** Fonts, pictures and the video are stored in this repository. No analytics,
  trackers, cookies or third-party scripts.
- **Checked before publishing.** GitHub Actions runs the tests, builds the site and runs
  `check.py` on every push. A page that breaks the policy, a missing file or a form that posts
  elsewhere stops the publish.
- **Locked-down workflow.** The workflow can only read the repository; only the publish job may
  write to GitHub Pages. Each action is pinned to an exact commit, and Dependabot proposes updates.

Recommended repository settings: protect `main` against deletion and force-pushes, and verify
the custom domain in your GitHub account settings (see README).

## Reporting a problem

Email support@chatpurr.com, or use **Report a vulnerability** on the repository's Security tab.
Please do not open a public issue for a security problem.
