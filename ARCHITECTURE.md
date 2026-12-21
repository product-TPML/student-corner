# Architecture

Static landing page for the **DH Premium journalism-student offer** (₹749 for one year of Deccan Herald Premium).

## Layout

| Path | Purpose |
|------|---------|
| `index.html` | Plain repo-root index (noindex) linking to the two landing pages: `dist/index.html` (DH journalism students) and `pv-kpsc/dist/index.html` (Prajavani KPSC). |
| `dist/index.html` | The whole site in one file: HTML, inline CSS and inline JS. Images are separate files next to it (relative paths), and fonts come from Google Fonts. The only inline images are the DH logo SVG symbol and the Premium icon (a data URI in CSS). No build step for the site itself and no source folder in this repo. |
| `cms/index.html` | The same page as one file to paste into a CMS, built by `tools/make_cms_page.py`. It is `dist/index.html` with every relative image and favicon path turned into a full GitHub Pages URL (`https://product-tpml.github.io/student-corner/dist/...`), so its only outside files are those images, the Background research photos on DH's image CDN and Google Fonts. Do not edit it: edit `dist/index.html`, run `python -I tools/make_cms_page.py`, and paste the new file. The script fails if any relative path is left. Pass a different base URL as its argument if the images move. Images added to `dist/` only load in the CMS copy once they are pushed to GitHub Pages. |
| `tools/make_cms_page.py` | Builds `cms/index.html` from `dist/index.html` (see above). Standard library only. |
| `dist/legacy/` | The three "Meet Deccan Herald" photos (`guruswamy.jpg`, `newspaper-boy-1959.jpg`, `election-results-1965.jpg`), the original JPEG bytes that were embedded in the page as base64 until 21 Dec 2026. |
| `dist/frontpages/` | The hero fan's archive front pages, `hero-<year>.webp` (800x1159). They are the design team's watermarked versions (zip "Front-page-watermarked", 18 Dec 2026: `Untitled design (25).png` is 1948, `Untitled design (26).png` is 1956, `9.png` is 2025), converted to WebP at quality 65. The opening's `intro-<year>.webp` pages and the old hero pages had no watermark. On 21 Dec 2026 they were deleted and removed from the whole git history with git-filter-repo (`--strip-blobs-with-ids`), along with the Prajavani page's identical copies, and every branch was force-pushed. |
| `tools/make_frontpages.py` | Rebuilds `dist/frontpages/` from the design team's archive scans (the Drive download of TIFF/JPEG/PDF pages, not kept in this repo): `python -I tools/make_frontpages.py <scan folder> dist/frontpages`. Needs Pillow and PyMuPDF. It normalises contrast, tints the older pages to their paper colour, and crops or pads to size. The source file for each image is listed in the script. Its output has no watermark: running it would overwrite the watermarked hero pages, so use it only to make new pages for the design team to watermark. |
| `dist/benefits/` | Benefits carousel photos, one per card (`trusted-newsroom`, `go-deeper`, `research`, `access-newsroom`, `submit-article`), 680x453 WebP made from the design team's 1536x1024 PNGs (zip "Untitled design (1)", 18 Dec 2026). |
| `dist/corner/` | Students' Corner step photos (`write`, `review`, `publish`), 640x640 WebP: the square photo cropped out of the design team's 1536x1024 PNGs (transparent side margins removed; zip "journalism website images", 18 Dec 2026). |
| `dist/favicon.svg`, `dist/favicon-32.png`, `dist/apple-touch-icon.png` | Favicon: the page's own DH logo symbol in teal on a white rounded square. The PNGs (32px and 180px) are rendered from the SVG with ImageMagick (`magick -background none -density 600 favicon.svg -resize 180x180 -depth 8 apple-touch-icon.png`). |
| `dist/mastheads/` | Masthead crops used by the earlier version of the opening. No longer loaded by the page. |
| `pv-kpsc/` | A separate Kannada landing page for Prajavani Premium exam (KPSC) aspirants, with its own `dist/` and `ARCHITECTURE.md`. It reuses the opening animation this page had until 21 Dec 2026, the timeline pager, gold Premium button, one-screen hero fan, slide-away mobile header, sticky card stack and benefits carousel, and links to its own copies of the DH front pages (intro and hero) in `pv-kpsc/dist/frontpages/`. Those copies had no watermark and were deleted from the repo and its git history on 21 Dec 2026, so that page shows broken front-page images until watermarked ones are added. Not served by the hosting config below. |
| `.openai/hosting.json` | Hosting config: serves the `dist/` directory as a static site. |
| `Deccan Herald Students’ Corner Journey.png` | Reference artwork for the Students' Corner journey (not loaded by the page). |

## Page structure (`dist/index.html`)

1. Header and in-page nav. At 850px and below the header slides away on scroll down and returns on scroll up
2. Hero section: fills the first screen (`min-height: 100svh - header`) on desktop and mobile. The padding and headline size scale with screen height, so the headline, intro, Subscribe button and price note fit above the fold down to 1366x768 on desktop. The newspaper art (`.art`) is a fan of three real archive front pages (`.paper` images from `dist/frontpages/`): the modern 22 May 2025 front page on top, with 22 October 1956 ("Nijalingappa to lead enlarged Mysore", `.paper--mid`) and the 17 June 1948 inaugural supplement (`.paper--back`) rotated behind it, plus the gold Premium stamp. Offsets are in container units (`cqi`), so it scales as one piece. On desktop the art sits beside the text. At 850px and below it sits in the normal flow, pinned to the bottom-right corner and partly cropped by the hero edge, so it never covers the text. On short phones it drops below the fold.
3. "Meet Deccan Herald" intro, with a slideshow of three archive photos (`.legacy`) from printersmysore.com/Legacy.html, in `dist/legacy/`. They cross-fade every 4.5 s while on screen, with a slow zoom and progress bars and no controls; with reduced motion or without JS all three are simply stacked
4. Research (`#how`, eyebrow "Background research", heading "Research on how a story takes shape."): one story (the delimitation bill) as a timeline of seven dated, hard-coded deccanherald.com links, from first report to passage. The script reads the `.timeline` list and shows it as a time-lapse (`.pager`): front pages laid out like the DH print front page drop onto a pile day by day, a large date in the teal masthead ticks forward (long gaps are sampled to 9 days). Days without a story show only placeholder space; story pages keep dummy text columns. There is no autoplay: the days run only when the reader moves between stories. Controls: Back, Next, arrow keys, swipe, and the clickable headline timeline (`.pager-dates`) underneath. Edit stories in the list only; the masthead word "Delimitation" is hard-coded in the script. The plain list shows without JS or with reduced motion. At 850px and below the Back and Next arrows sit beside the front page, with the timeline underneath as a compact bar (`.pager-bar`) stuck to the bottom of the screen: one dot per story, the selected headline and its "Read the story" link (which replaces the one on the page), with a Skip button floating above it that scrolls to the next section. Above 850px the section fills one screen in two equal columns: heading and headline timeline on the left, front page and controls on the right (`.pager` uses `display:contents`)
5. Benefits carousel (`.benefits-section`), headed "From classroom to the newsroom."
6. Students’ Corner (`#students-corner`): a teal section masthead (DH logo and "Students’ Corner"), then submit an article, editors review it, the student gets a byline
7. Subscribe section (`#subscribe`): how-to steps and the ₹749 offer card. It fills one screen on desktop, less the offer bar's height; at 850px and below it is only as tall as its content (2rem padding above, 2.5rem below), and the type and offer card are compact
8. Footer
9. Sticky offer bar (`.buybar`, an `<aside>` between `</main>` and the footer): a slim bar with the struck-through ₹1,999, ₹749 / year and a Subscribe now button to the Razorpay page. It is `position:sticky; bottom:0`, so it sits at the bottom of the screen while scrolling and, at the end of the page, docks in its own place under the last section (Subscribe), above the footer, without covering either. It stays on screen through the Subscribe section (user decision, 21 Dec 2026). It needs JS: the script at the end of `<body>` adds `html.buybar-js` (which displays it), sets `--buybar-h` to its height, and shows it (`.is-shown`) as soon as the page is scrolled (more than 10px), except at 850px and below while the `#how` timeline's own `.pager-bar` is stuck to the bottom of the screen (checked on scroll: its bottom edge at the bottom of the screen). The offer bar comes back as soon as the pager bar lets go at the end of the section. Sections that fill one screen while the bar shows leave room for it with `var(--buybar-h,0px)`: `#how` on desktop (bottom padding and the front page size), `.benefits-section` on desktop, and `#subscribe` (its `min-height`, so Subscribe and the docked bar together fill one screen). Without JS the bar is not shown.

## Branding

- The official DH logo SVG, copied from the deccanherald.com header, is defined once as `<symbol id="dh-logo">` right after `<body>`. The header, footer and newspaper masthead each show it with `<svg class="logo"><use href="#dh-logo"/></svg>`. The site draws it in white; here every fill is `currentColor`, so it takes the `.wordmark` colour (`--teal`) on the white header. Its `aria-label` is "Deccan Herald".
- Header logo: a DH Premium lockup matching the Prajavani page's header logo: the DH logo with a small gold "Premium" badge (`.wordmark small`, with the Premium icon) centred under it. `.wordmark` stacks its children in a column; the footer's wordmark holds only the logo.
- The official 300x300 logo image is at `https://images.assettype.com/deccanherald/2026-05-20/02tntdtu/dhlogo300x300.png` (not used by the page).
- Colours and Premium styling come from the Nav-Bar-V2 prototype (product-TPML/Nav-Bar-V2, `styles.css`, `main` @ `3f8f99e`). All colour tokens are in a single `:root` block:
  - `--brand-50` … `--brand-950`: the DH blue scale (print-scan mode). The page's own tokens point at it: `--teal` = 600, `--bright` = 500, `--deep` = 900, `--mist` = 50, `--stroke` = 100. Other blues in the CSS use the scale too, not their own hex values.
  - Premium gold: `--gold*`, `--premium-*` (and `--yellow` = `--gold`).
- `.button` is the Nav-Bar-V2 Subscribe button: gold gradient, `--premium-border`, a 3D shadow, a hover lift, a press-down and a shine that sweeps across every 4.35 s. The page's global reduced-motion rule turns the shine off. Each button has the Premium icon (`.premium-icon`) before its label, which sits in a `<span>` so the shine passes under it.
- `.premium-icon` draws the Nav-Bar-V2 `premium-icon.svg` as a CSS mask, from a data URI in `--premium-icon`, so it takes the text colour. `.premium-badge` is the gold circular badge, used next to the offer card's eyebrow.

## Behaviour

- **Benefits carousel** (inline script): a looping stacked deck (front card with neighbours fanned behind, like the Karunadotsava carousel). The script sets `--offset`/`--distance` per card and CSS does the layout (`.slides.is-stacked`); without JS it stays a scroll-snap row. Cards are dark glass: the script puts a blurred copy of each card's photo (`.benefit-glass`) behind it, under a dark overlay. Move by swipe, side arrows, arrow keys or tapping a side card. There is no play/pause button. Autoplay advances every 3.6 s while the deck is on screen and the tab is visible; any use of the deck (pointer, click, key, focus) holds it until 10 s pass without any. Autoplay is off when the user prefers reduced motion.
- **Reveal animations**: elements with `data-reveal` animate in as they scroll into view. In Students' Corner, each heading waits in grey and a colour copy wipes over it when its step is reached; each step photo (`.press-art`, a background image set per step with `--photo`) waits faded and grey and colours in once when half of it is on screen. Both are static with reduced motion or without JS.

- **Opening animation**: removed from this page on 21 Dec 2026 (parked for now), with its CSS, scripts, footer replay link (`?intro`) and the `dist/frontpages/intro-<year>.webp` pages. The opening's code and description are still in the commits before "Drop the opening, keep the offer bar to the end, use watermarked hero pages" (commit hashes changed when the history was rewritten), but its front-page images are not. The Prajavani page (`pv-kpsc/`) still has its own copy.

## External dependencies

- Google Fonts, matching deccanherald.com: Playfair Display for headings (DH `--primary-font`) and Roboto Slab for body text (DH `--secondary-font`).
- Razorpay hosted payment page (`rzp.io/rzp/dupDtuml`), opened from the subscribe button. The page only links to it; there is no Razorpay API integration. At checkout students enter their college email and mobile number. Activation takes up to 24 hours, and then a DH representative contacts them.
- A link to a Deccan Herald feature article (`deccanherald.com/features/dh-70-story-675206.html`).
- The seven article links in the Research section.
- The Research section photos, hot-linked from the DH image CDN (`media.assettype.com/deccanherald/...`). Each `.timeline` item holds the photo URL, credit and alt text in `data-*` attributes and the byline in `.tl-by`. The 2 Dec editorial shares the 1 Dec photo. The mobile dot row assumes seven stories (`repeat(7,…)` in the 850px CSS).

## CSS structure

The single `<style>` block is ordered: tokens (`:root`), base, header/footer, Premium button/icon/badge, hero, sections, research (`#how`), benefits carousel, Students' Corner, subscribe, motion, then every media query at the end (850px, 560px, short screens, reduced motion).

- Each selector is defined once per context. To change a component, edit its existing rule; do not append an override further down. The only repeated selectors are shared group rules such as `h1,h2,h3{…}`, and they never conflict.
- 
## Editing

Edit `dist/index.html` directly, then rebuild the CMS copy with `python -I tools/make_cms_page.py`. Images are files in `dist/`, referenced by relative path. The hero's archive front pages are files in `dist/frontpages/`. Replace them only with watermarked files from the design team, not with `tools/make_frontpages.py` output.

## Pricing

The offer card shows the regular price ₹1,999 struck through (`.price-was`) before the ₹749 student price, and the hero note and the sticky offer bar mention it too. The offer button label also shows ₹749. All are static HTML in `dist/index.html`.

## Header

Same structure as the Prajavani page: a link for each section (`#about` About DH, `#how` Research, `#premium-benefits` Benefits, `#students-corner`) and the Student offer button. Links get a gold hover underline; a small scroll-spy script at the end of `<body>` marks the section under the header with `aria-current="location"` (teal, underlined). Links are smaller at 851-1080px and hidden at 850px and below, leaving the button. The header has no replay button.
