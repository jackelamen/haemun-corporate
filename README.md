# Haemun corporate site

Static one-page site for Haemun Pte. Ltd. There is no build step. Vercel deploys every push to `main`.

## Files

- `index.html`: the whole page (HTML, CSS and a few lines of JS for the nav).
- `assets/hero.jpg`: cover artwork, shown through the gate-shaped arch at the bottom of the hero and reused in grayscale in the contact section. Never put text on top of it.
- `assets/og.jpg`: link-preview image. Its URL in `index.html` is absolute; update it when the custom domain is live.
- `assets/haemun-emblem.svg`: round emblem (nav, favicon).
- `assets/haemun-logo-full.svg`: emblem, wordmark and legal name (footer).
- `vercel.json`: clean URLs and long-term caching for `/assets`.

## Type

IBM Plex Sans (300, 400, 500, 600) with IBM Plex Sans KR for Hangul, from Google Fonts. Headings use weight 300 with -0.02em tracking. Labels are 14px weight 500, sentence case.

## Colour roles

| Token | Hex | Job |
| --- | --- | --- |
| `--sea` | #1f2d78 | Primary. Identity, charts, labels, contact section. |
| `--ink` | #121521 | Secondary. Dark sections and body text. |
| `--deep` | #111a48 | Hero background (a darker shade of the primary). |
| `--seal` | #d22a20 | Accent. The "at full price." seal in the hero, calls to action below the hero, and the final stage marker. Hero buttons are white so the seal stays the one red on the first screen. |
| `--paper` | #f2f3f5 | Neutral. Alternate section background, case cards. |
| `--line` | #dfe1e6 | Neutral. Dividers. |
| `--muted` | #6b7080 | Neutral. Captions and sources. |

Do not add a colour without giving it one of these jobs.

## Motion

Only the hero animates on load (text rises, the artwork settles inside the arch). Keep it that way: no scroll-triggered effects elsewhere.
