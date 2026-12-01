# Haemun corporate site

Static six-page site for Haemun Pte. Ltd., in English and Korean. There is no build step. Vercel deploys every push to `main`.

## Files

- `index.html`: home page (`/`). Kept short: hero, what we do with links to the inner pages, three headline numbers, a note from the CEO, and a call to action.
- `approach.html`: Approach (`/approach`): why full price, case studies and statistics, the platform, and why Singapore.
- `services.html`: Services (`/services`): the five stages with their engagements, and the retailers we pitch to.
- `contact.html`: Contact (`/contact`). Every "Book a discovery meeting" button links here.
- `ko/`: the Korean version of all six pages (`/ko`, `/ko/approach`, …). Generated, do not edit by hand (see *Korean version*).
- `middleware.js`: Vercel Routing Middleware that sends first-time visitors from South Korea to `/ko`.
- `tools/i18n/`: Korean translations (`ko.py`) and the script that builds `ko/` (`build_ko.py`). Kept off the live site by `.vercelignore`.
- `about.html`: About Us (`/about`), adapted from the About page on haemun.com.
- `ceo-message.html`: CEO Message (`/ceo-message`; `/letter` redirects here). It starts on white with a solid header (`body.light-top`), no blue page header. The letter text is a placeholder and carries a "Draft for review" tag; replace both before launch.
- `assets/site.css`: shared styles for all three pages.
- `assets/jungwoo-song.jpg`: CEO portrait, shown in a circular crop.
- `assets/og.jpg`: link-preview image (1200x630), drawn from the same sea-gate motif. Its URL in `index.html` is absolute; update it when the custom domain is live.
- `assets/haemun-emblem.svg`: round emblem (nav, favicon).
- `assets/haemun-logo-full.svg`: emblem, wordmark and legal name (footer).
- `assets/haemun-logo-reversed.svg`: the same horizontal logo with a white wordmark and pale-blue legal name, cropped tight, for the dark hero.
- `vercel.json`: clean URLs and the `/letter` redirect. Assets use Vercel's default caching (browsers revalidate), and pages load `site.css?v=…`; change that version whenever the stylesheet changes.

## Sea-gate motif

The hero visual is an inline SVG in `index.html` (`svg.seagate`), drawn faintly in light blue so it reads as background like the waves. The gate is line art taken from the logo vector: the roof outline and the 해문 letters come straight from `assets/haemun-emblem.svg`, with a signboard and two pillars added. It stands in wave lines that glow brighter between the pillars. Behind and around the gate are more layers in the same line style: two ranges of distant mountains and a few gulls. Each layer is a `g.plx` with a `data-depth`; on desktop a small script eases each layer sideways (and slightly up and down) with the pointer, by its depth. There is no scroll parallax: scrolling moves the hero as one piece. The viewBox is 4000 units wide and the SVG is sized by height, so the whole gate always shows and the waves run past both edges. The contact section reuses the outer wave lines, and the inner-page headers use the same wave rows, through `<use href="#sg-lines">`. The illustrated artwork from the sales deck is not used on the website.

## Korean version

The Korean pages are built from the English ones. After changing an English page, run:

```bash
python3 tools/i18n/build_ko.py
```

The script copies each English page into `ko/`, replaces every visible string and the page metadata with its entry in `tools/i18n/ko.py`, points links and assets at the `/ko` pages and root `/assets`, and swaps the header switcher. Any new English sentence needs a matching entry in `ko.py`, or it stays in English on the Korean page. Jungwoo Song's name is written 송정우 in Korean; the handwritten signature stays in English.

**Language switcher.** The header has an EN / 한국어 switcher on every page that links to the same page in the other language. Clicking it stores a `lang` cookie for a year.

**Location.** `middleware.js` runs on the six English paths only. If the visitor has no `lang` cookie and Vercel reports the country as KR (`x-vercel-ip-country`), it redirects (307) to the same page under `/ko`. Visitors elsewhere, and anyone who has chosen a language with the switcher, are not redirected. Each page also lists both versions with `hreflang` links for search engines.

## Shared markup

There is no build step, so the header (`header.nav`), footer and closing script are repeated in every page. Change them in all six files together.

## Header logo

On the home page the horizontal logo sits large in the hero, so the header logo stays hidden until that logo has scrolled up behind the header (`.home .nav.past`). On the inner pages the header logo is always visible.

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

The hero animates on load (text rises, the gate fades up, the wave lines draw in). After that, the ongoing motion is a slow horizontal drift of the wave rows (22 to 34 seconds per cycle, alternating directions), gulls gliding and flapping slowly, and the pointer parallax of the hero layers on desktop. Both stop for visitors who have reduced motion turned on. Keep it that way: no scroll-triggered effects elsewhere.
