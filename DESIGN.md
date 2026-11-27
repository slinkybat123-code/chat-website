# Chat! design system

Bold, round and friendly, for language learners on phones. Big heavy headings, chunky buttons
with a solid bottom edge, white word boxes like the ones in the keyboard. The colours are
**placeholders** until the "Chat! mascot and logo" work sets the real ones (due 18 December).
To change them, edit the tokens at the top of `assets/site.css` only. Pages use the token
names, never raw values.

This direction comes from the brief (a cat mascot in a bold friendly style, the intro video's
orange-yellow and blue-purple backgrounds) and the rules below. It is not based on a study of
other websites.

## Colour

| Token | Light | Dark | Role |
|---|---|---|---|
| `--bg` | `#FFF8F0` | `#15122A` | Page background (warm cream / deep night) |
| `--surface` | `#FFFFFF` | `#211C3D` | Cards, word boxes, inputs |
| `--tint` | `#F1EDFF` | `#2A2450` | Second section background, chat bubbles from friends |
| `--ink` | `#221B3A` | `#F4F1FF` | Headings and body text (15.5:1 / 16.4:1) |
| `--muted` | `#5C5675` | `#B9B2D9` | Secondary text, captions (6.5:1 / 9.1:1) |
| `--line` | `#E6DCCF` | `#3A3363` | Borders, dividers (decoration only) |
| `--field` | `#857D9F` | `#8A81BA` | Borders of inputs and choice pills (3.9:1 / 4.6:1, WCAG 1.4.11) |
| `--primary` | `#5B3FD9` | `#9D8DFF` | Buttons, links, focus ring (6.3:1 / 6.7:1) |
| `--primary-edge` | `#3F2AA3` | `#6B58E0` | The solid bottom edge of primary buttons |
| `--on-primary` | `#FFFFFF` | `#15122A` | Text on primary buttons (6.7:1 both) |
| `--accent` | `#FF8A1F` | `#FF9F45` | Streak flame, highlights. Never for body text |
| `--accent-ink` | `#A84F00` | `#FFB26B` | Orange text when needed (5.3:1 / 10.3:1) |
| `--good` | `#18794A` | `#4CC985` | Right word box |
| `--bad` | `#D12F2F` | `#FF7272` | Wrong word box (white text on it: 5.1:1) |
| `--band` | `#221B3A` | `#0D0B1C` | The dark privacy band |

Dark mode follows the phone's setting (`prefers-color-scheme`). There is no switch.

## Typography

One family: **Nunito** (variable, weights 400 to 900, SIL Open Font Licence), self-hosted in
`assets/fonts/`. Latin and Latin Extended files only; other scripts fall back to system fonts.

| Step | Size | Line height | Weight | Use |
|---|---|---|---|---|
| Display | 40 → 72 px (`clamp`) | 1.02 | 900 | The one H1 |
| H2 | 32 → 48 px | 1.08 | 900 | Section titles |
| H3 | 22 px | 1.25 | 800 | Step and card titles |
| Lead | 20 px | 1.5 | 500 | First paragraph under a title |
| Body | 18 px | 1.6 | 400 | Text. Lines of 60 to 70 characters (`--measure: 38rem`) |
| Small | 15 px | 1.5 | 500 | Fine print under forms, captions |
| Label | 14 px | 1.2 | 800, capitals, 0.06em | Eyebrows above titles |

## Spacing and layout

- Scale (4-based): 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 px (`--s1` … `--s10`).
- Section padding: 64 px on phones to 128 px on desktops.
- Content width: 1120 px, with a 16 px gutter on phones and 24 px from tablets up.
- Phones first: one column below 860 px; two columns above it. Sections alternate left and
  right; nothing is centred by habit.

## Shape and depth

- Radius: 10 px (small), 16 px (buttons, word boxes, inputs), 28 px (cards, phone frame),
  999 px (pills).
- Depth 1, **edge**: `0 4px 0` in a darker shade of the element. Buttons and word boxes only.
  Pressed: move down 2 px and halve the edge.
- Depth 2, **lift**: `0 18px 40px -24px` ink at 35 %. Cards and the phone frame only.

## Components

- **Primary button**: `--primary` fill, `--on-primary` text, 800 weight, 16 px radius,
  edge shadow, at least 48 px tall. Hover: brighter by 6 %. Focus: 3 px `--primary` ring with a
  3 px gap. Disabled: 50 % opacity, no edge, `not-allowed` cursor.
- **Secondary button**: `--surface` fill, `--ink` text, 2 px `--line` border, edge in `--line`.
- **Quiet link**: `--primary`, underlined, 2 px offset.
- **Input**: 52 px tall, `--surface`, 2 px `--field` border, 16 px radius; focus ring as above.
  The label is always visible above the field; the placeholder is only an example.
- **Word box**: like a secondary button, 56 px tall. Right: `--good` fill, white text. Wrong:
  `--bad` fill, white text, a 300 ms shake (no shake when the visitor asks for reduced
  motion: the colour and the "Try again" message stay).
- **Card**: `--surface`, 28 px radius, lift shadow, 24 to 32 px padding.
- **Navigation**: the wordmark on the left, two text links from tablet width up, one primary
  button on the right. Not sticky.
- **Footer**: wordmark and one line, then links: privacy, terms, press kit, support email.
- **Placeholder**: 2 px dashed `--muted` border, a soft striped fill and a label that names the
  file to add (for example `assets/brand/mascot.svg`). It disappears when the file exists.

## Imagery and icons

- The mascot (a cat, drawn in the separate mascot work) is the only illustration. Drop the
  files into `assets/brand/` with the names in `README.md`.
- The intro video is a self-hosted MP4 (4:5, 30 s, muted, loops) with a poster frame.
- Icons: a small set of simple inline SVG shapes drawn for this site (flame, lock, phone,
  check). Stroke 2.5 px, round caps. No emoji as icons, no icon font.
- Avoid: gradient text, glass effects, purple-to-blue gradients, three identical feature cards.
