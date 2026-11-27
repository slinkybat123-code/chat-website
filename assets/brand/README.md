# Brand files

Put the finished files here with these exact names, then run `python build.py`.
Each file replaces its dashed placeholder on the site. `python check.py` lists the ones still missing.

| File | What it is | Where it shows |
|---|---|---|
| `logo.svg` (or `logo.png`) | The wordmark, about 4:1 | Header and footer |
| `icon.svg` (or `icon.png`, 512 × 512) | The app icon | Browser tab, phone home screen |
| `mascot.svg` (or `.webp`, `.png`, 800 × 800) | The cat, square | Levels section, iPhone and Mac section |
| `intro-4x5.mp4` | The intro video: 810 × 1080, 30 s, H.264, no sound, under 8 MB | Top of the home page |
| `intro-4x5.webp` (or `.jpg`) | The first frame of the video, 810 × 1080 | Shown while the video loads |
| `og.png` | Sharing picture, 1200 × 630 | Previews in chats and social posts |
| `screenshot-1.png`, `screenshot-2.png` … | Store screenshots, 1080 × 1920 | Press kit |

Every file in this folder also goes into the press-kit download (`chat-press-kit.zip`).
Remove camera data (EXIF) from photos before you add them.
