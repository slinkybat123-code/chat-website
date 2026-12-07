# Brand files

The files from brand kit v1 (7 December 2026) are here now. To update one, replace it with a file of the
same name, then run `python build.py`.
Each file replaces its dashed placeholder on the site. `python check.py` lists the ones still missing.

| File | What it is | Where it shows |
|---|---|---|
| `logo.svg` | The logo with the cat, plum letters (brand kit v1) | Header and footer, light mode |
| `logo-dark.svg` | The same logo, white letters | Header and footer, dark mode |
| `logo-stacked.svg` | The stacked logo: the version to register as a trademark | Press kit download only |
| `icon.svg` | The app icon, square, SVG | Browser tab |
| `icon.png` | The app icon, 512 × 512 PNG | Phone home screen |
| `mascot.svg` | The cat, neutral pose | The demo cat at rest; stands in for any missing pose |
| `cat-waving.svg`, `cat-happy.svg`, `cat-shocked.svg`, `cat-thinking.svg`, `cat-streak.svg`, `cat-typing.svg`, `cat-sleeping.svg` | The cat's poses | Demo (waving, happy, shocked), levels (streak), iPhone and Mac (thinking), languages and thanks page (typing), confirmed page (happy), 404 page (shocked) |
| `intro-4x5.mp4` | The intro video: 810 × 1080, 30 s, H.264, no sound. Aim for 3 MB; `check.py` fails above 6 MB | Top of the home page |
| `intro-4x5.webp` (or `.jpg`) | The first frame of the video, 810 × 1080 | Shown while the video loads |
| `og.png` | Sharing picture, 1200 × 630 | Previews in chats and social posts |
| `screenshot-1.png`, `screenshot-2.png` … | Store screenshots, 1080 × 1920 | Press kit |

Every file in this folder also goes into the press-kit download (`chat-press-kit.zip`).
Remove camera data (EXIF) from photos before you add them.
