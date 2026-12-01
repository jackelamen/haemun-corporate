# Haemun corporate site

Static one-page site for Haemun Pte. Ltd. There is no build step. Vercel deploys every push to `main`.

## Files

- `index.html`: the whole page (HTML, CSS and a few lines of JS for the nav).
- `assets/og.jpg`: link-preview image (1200x630), drawn from the same sea-gate motif. Its URL in `index.html` is absolute; update it when the custom domain is live.
- `assets/haemun-emblem.svg`: round emblem (nav, favicon).
- `assets/haemun-logo-full.svg`: emblem, wordmark and legal name (footer).
- `vercel.json`: clean URLs and long-term caching for `/assets`.

## Sea-gate motif

The hero visual is an inline SVG in `index.html` (`svg.seagate`), not an image: a tall arch, a soft light rising at the horizon, and wave lines that glow brighter inside the arch. The contact section reuses the outer wave lines through `<use href="#sg-lines">`. The illustrated gate artwork from the sales deck is not used on the website.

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

Only the hero animates on load (text rises, the arch and wave lines draw in, the light fades up). Keep it that way: no scroll-triggered effects elsewhere.
