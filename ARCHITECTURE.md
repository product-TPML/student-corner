# Architecture

Static landing page for the **DH Premium journalism-student offer** (₹700 for one year of Deccan Herald Premium).

## Layout

| Path | Purpose |
|------|---------|
| `dist/index.html` | The whole site in one file: HTML, inline CSS, inline JS, and images embedded as base64 data URIs (5 WebP, 1 PNG, 3 JPEG). No build step and no source folder in this repo. |
| `.openai/hosting.json` | Hosting config: serves the `dist/` directory as a static site. |
| `Deccan Herald Students’ Corner Journey.png` | Reference artwork for the Students' Corner journey (not loaded by the page). |

## Page structure (`dist/index.html`)

1. Header and in-page nav. At 850px and below the header slides away on scroll down and returns on scroll up
2. Hero section: fills the first screen (`min-height: 100svh - header`) on desktop and mobile. The padding and headline size scale with screen height, so the headline, intro, Subscribe button and price note fit above the fold down to 1366x768 on desktop. The newspaper art (`.art`) is a DH front page drawn in HTML/CSS: masthead with the DH logo, a dateline showing today's date (set by the script, with "Today's edition" as the fallback), a headline, a halftone photo block, text columns, a second sheet behind it, and a gold Premium stamp. Everything inside it is sized in container units (`cqi`), so it scales as one piece. On desktop the art sits beside the text. At 850px and below it sits in the normal flow, pinned to the bottom-right corner and partly cropped by the hero edge, so it never covers the text. On short phones it drops below the fold.
3. "Meet Deccan Herald" intro, with a slideshow of three archive photos (`.legacy`) from printersmysore.com/Legacy.html, embedded as base64. They cross-fade every 4.5 s while on screen, with a slow zoom and progress bars and no controls; with reduced motion or without JS all three are simply stacked
4. Archive section (`#archive`): full editions, story history, interview prep. The script keeps the three stacked cards the same height
5. Background in practice (`#how`): one story (the delimitation bill) as a timeline of seven dated, hard-coded deccanherald.com links, from first report to passage. The script reads the `.timeline` list and shows it as a time-lapse (`.pager`): front pages laid out like the DH print front page drop onto a pile day by day, a large date in the teal masthead ticks forward (long gaps are sampled to 9 days). Days without a story show only placeholder space; story pages keep dummy text columns. There is no autoplay: the days run only when the reader moves between stories. Controls: Back, Next, arrow keys, swipe, and the clickable headline timeline (`.pager-dates`) underneath. Edit stories in the list only; the masthead word "Delimitation" is hard-coded in the script. The plain list shows without JS or with reduced motion. At 850px and below the Back and Next arrows sit beside the front page, with the timeline underneath as a compact bar (`.pager-bar`) stuck to the bottom of the screen: one dot per story, the selected headline and its "Read the story" link (which replaces the one on the page), with a Skip button floating above it that scrolls to the next section. Above 850px the section fills one screen in two equal columns: heading and headline timeline on the left, front page and controls on the right (`.pager` uses `display:contents`)
6. Benefits carousel (`.benefits-section`)
7. Students’ Corner (`#students-corner`): a teal section masthead (DH logo and "Students’ Corner"), then submit an article, editors review it, the student gets a byline
8. Subscribe section (`#subscribe`): how-to steps and the ₹700 offer card. It fills one screen on desktop and phones; at 850px and below the type and offer card are compact
9. Footer

## Branding

- The official DH logo SVG, copied from the deccanherald.com header, is defined once as `<symbol id="dh-logo">` right after `<body>`. The header, footer and newspaper masthead each show it with `<svg class="logo"><use href="#dh-logo"/></svg>`. The site draws it in white; here every fill is `currentColor`, so it takes the `.wordmark` colour (`--teal`) on the white header. Its `aria-label` is "Deccan Herald".
- The official 300x300 logo image is at `https://images.assettype.com/deccanherald/2026-05-20/02tntdtu/dhlogo300x300.png` (not used by the page).
- Colours and Premium styling come from the Nav-Bar-V2 prototype (product-TPML/Nav-Bar-V2, `styles.css`, `main` @ `3f8f99e`). All colour tokens are in a single `:root` block:
  - `--brand-50` … `--brand-950`: the DH blue scale (print-scan mode). The page's own tokens point at it: `--teal` = 600, `--bright` = 500, `--deep` = 900, `--mist` = 50, `--stroke` = 100. Other blues in the CSS use the scale too, not their own hex values.
  - Premium gold: `--gold*`, `--premium-*` (and `--yellow` = `--gold`).
- `.button` is the Nav-Bar-V2 Subscribe button: gold gradient, `--premium-border`, a 3D shadow, a hover lift, a press-down and a shine that sweeps across every 4.35 s. The page's global reduced-motion rule turns the shine off. Each button has the Premium icon (`.premium-icon`) before its label, which sits in a `<span>` so the shine passes under it.
- `.premium-icon` draws the Nav-Bar-V2 `premium-icon.svg` as a CSS mask, from a data URI in `--premium-icon`, so it takes the text colour. `.premium-badge` is the gold circular badge, used next to the offer card's eyebrow.

## Behaviour

- **Benefits carousel** (inline script): a looping stacked deck (front card with neighbours fanned behind, like the Karunadotsava carousel). The script sets `--offset`/`--distance` per card and CSS does the layout (`.slides.is-stacked`); without JS it stays a scroll-snap row. Cards are dark glass: the script puts a blurred copy of each card's drawing (`.benefit-glass`) behind it, under a dark overlay. Move by swipe, side arrows, arrow keys or tapping a side card. There is no play/pause button. Autoplay advances every 3.6 s while the deck is on screen and the tab is visible; any use of the deck (pointer, click, key, focus) holds it until 10 s pass without any. Autoplay is off when the user prefers reduced motion.
- **Reveal animations**: elements with `data-reveal` animate in as they scroll into view. In Students' Corner, each heading waits in grey and a colour copy wipes over it when its step is reached; each illustration waits faded and colours in once when half of it is on screen. Both are static with reduced motion or without JS.

- **Opening animation** (`.opening`, `#intro`): a user-driven, nine-page newspaper opening: eight pages showing the real Deccan Herald mastheads (1948, 1962, 1975, 1993, 2003, 2009, 2015, 2019) followed by a DH Premium closing page. It matches the hero's DH teal gradient, diagonal rules, gold accents and Playfair typography. Desktop pairs the paper with "History in print. Your story next."; phones stack the heading above the paper. Next/Back buttons, horizontal swipes on the paper and left/right arrow keys turn pages in 900ms; input during a turn is ignored. Each page waits indefinitely for input, with a page counter, reading progress and an accessible chapter announcement. The last Next button becomes "Explore DH Premium"; that button, "Skip to site" and Escape dismiss the opening. Masthead pages carry only the year and a neutral caption. The footer link "Watch the opening again" and, above 850px, the header button "Replay intro" (both `?intro`, hidden with reduced motion) replay it. It appears once per local calendar day in the same browser/origin, recorded on initialization in `localStorage['dh-intro-day']`. Clearing storage or changing browsers resets this. Reduced motion, Save-Data, section links and `?nointro` bypass it; `?intro` replays it but respects accessibility/data preferences. Background content is inert while open, Tab stays inside the controls, and focus returns to main on dismissal. A five-second initialization watchdog is cancelled once controls are ready; it does not limit reading time. No additional libraries. The masthead images are cropped from the design team's `Mastheads-Final.ai` into `dist/mastheads/<year>.webp` (1000px wide, about 30-50 KB each; the first loads eagerly, the rest lazily). To change one, re-crop it to the same filename. The overlay class is `.opening`, because `.intro` is the hero paragraph.

  The opening's paper treatment uses a small inline SVG grain texture, a subtle centre crease, thin offset sheets and soft shadows. Turning pages are split into 20 transform-only ribbons following a continuous curve, with angle-dependent shading and visible paper reverses. Ribbons are built lazily for the page being turned; Back reverses that same curve. Settled turns are rebuilt after viewport resizing. Turned pages remain on the opened side until dismissal. This replaces rigid rotation and animated outline/skew effects; it remains an approximation, not a physical paper simulation.

  Each masthead page has the masthead image flush at the top of the paper, then the year. The visible kicker and caption are visually hidden but kept for the screen-reader page announcement. Aging is per sheet: `--paper` tints the paper and `--sep` sets a sepia filter on the image (strong in 1948, none from 2015). The image uses `mix-blend-mode:multiply`, so its white takes the paper tint and the two always match. The closing page is the DH Premium call to action. No historical headlines, awards or launch dates are invented.

## External dependencies

- Google Fonts, matching deccanherald.com: Playfair Display for headings (DH `--primary-font`) and Roboto Slab for body text (DH `--secondary-font`).
- Razorpay hosted payment page (`pages.razorpay.com/pl_U2PGAqPqrtpDQ5/view`), opened from the subscribe button. The page only links to it; there is no Razorpay API integration. At checkout students enter their college email and mobile number. Activation takes up to 24 hours, and then a DH representative contacts them.
- A link to a Deccan Herald feature article (`deccanherald.com/features/dh-70-story-675206.html`).
- The seven article links in Background in practice.
- The Background in practice photos, hot-linked from the DH image CDN (`media.assettype.com/deccanherald/...`). Each `.timeline` item holds the photo URL, credit and alt text in `data-*` attributes and the byline in `.tl-by`. The 2 Dec editorial shares the 1 Dec photo. The mobile dot row assumes seven stories (`repeat(7,…)` in the 850px CSS).

## CSS structure

The single `<style>` block is ordered: tokens (`:root`), base, opening, header/footer, Premium button/icon/badge, hero, sections, archive stack, background in practice, benefits carousel, Students' Corner, subscribe, motion, then every media query at the end (850px, 560px, short screens, reduced motion).

- Each selector is defined once per context. To change a component, edit its existing rule; do not append an override further down. The only repeated selectors are shared group rules such as `h1,h2,h3{…}`, and they never conflict.
- `.stack` children alternate between `.stack-card` and spacer divs (`.stack-runway`/`.stack-tail`), so target cards with `:nth-of-type()`, not `:nth-child()`.

## Editing

Edit `dist/index.html` directly. Images are inlined as base64, so a replaced image must be re-encoded into its data URI.
