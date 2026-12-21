# pv-kpsc

Kannada landing page for Prajavani Premium exam aspirants (KPSC and similar). It is the v4 prototype (`prajavani-exam-advantage-v4.html`, kept outside this repo in `Student Package/`) plus the DH students' page's paper opening, "Background in practice" timeline pager, gold Premium button, one-screen hero with a front-page fan, mobile slide-away header, sticky stacked "How it helps" cards, benefits carousel, scroll reveals and one-screen subscribe section. The interaction styling follows the DH gold Premium system on the PV maroon palette.

## Files

| Path | Purpose |
|------|---------|
| `dist/index.html` | The whole page: HTML, inline CSS and JS. PV fonts come from the PV CDN; the PV header logo is embedded as base64; the footer uses `brand/pv-masthead.svg`. |
| `dist/frontpages/intro-<year>.webp` | **Removed 21 Dec 2026** (user decision): these scans had no watermark, so they were deleted from the repo and from its git history. The page's `src` links still point here, so the opening and the hero fan show broken images until watermarked pages are added at these paths. Eight 1000x1400 front-page scans (1948, 1956, 1965, 1983, 1996, 2000, 2008, 2025) used by the opening. They were Deccan Herald archive scans, copied from `../dist/frontpages/`. Dates and captions are the verified English text from the DH page; do not translate or invent headlines. |
| `dist/epaper/epaper-tablet.webp`, `dist/epaper/epaper-phone.webp` | Screenshots of the live PV e-paper reader (epaper.prajavani.net, Bengaluru edition, 7 Dec 2026, signed out) at 820x1110 and 390x780 CSS px, used in the product-intro device mock. Retake them for a newer issue by opening the reader with a mobile viewport of those sizes, and update the caption date. |
| `dist/brand/pv-masthead.svg` | The white Prajavani wordmark and tagline without the Premium badge, cut from the header logo SVG (badge rects and its dark paths removed, viewBox cropped to `0 0 88 20`). Used as the masthead of the timeline front pages. |
| `dist/frontpages/hero-<year>.webp` | Removed 21 Dec 2026 with the intro pages (see above). Three 800x1159 front-page scans (1948, 1956, 2025) for the hero fan. The watermarked versions are in `../dist/frontpages/` and can be copied back here as they are. |

There is no build step. Serve `dist/` as a static site.

## Header, Premium button and hero

- The header (`.top`) is sticky. At 850px and below it slides out on scroll down and returns on scroll up (`.is-away`, `html.header-away`); the shared script measures `--header-height`, keeps it visible while it holds focus, and disables the slide with reduced motion. Above 850px it always stays.
- Desktop nav links (`.section-nav`, hidden at 760px and below) are bold white PV headline type (15px; 13px between 761 and 1080px so all five fit beside the logo and button). Hover tints the text pale gold and springs a gold underline out from the centre. Links: about, how, exams, story, benefits. A scroll spy (in the shared script) marks the section crossing the line 24px below the header with `aria-current="location"` (gold text plus the same underline); no link is marked before the first section or after the last nav section. Anchor jumps land 12px below the header: `html{scroll-padding-top}` is the only offset, so do not add `scroll-margin-top` to sections.
- `.btn` is the DH Premium button adapted to PV: gold gradient, `--premium-*` tokens, 3D shadow, hover lift, press and a shine every 4.35 s (off with reduced motion). The crown is `.premium-icon` (a CSS mask from `--premium-icon`, so it takes the label colour); `.premium-badge` is the round badge in the offer card. Every label sits in a `<span>` so the shine passes under it.
- On desktop the `.first-fold` wrapper shares the first screen between the hero and the stats strip: it is a flex column filling `100svh` minus the header, the hero flexes, and the stats sit at the bottom of the screen. The wrapper carries the maroon background, diagonal rules and gold accents (its own `::before`); the hero's background and `::before` are disabled inside it, so the hero and stats read as one dark block. The stats panel is dark glass with gold numbers and light labels. `.hero-art` is a fan of three real Deccan Herald front pages — 22 May 2025 on top, 22 October 1956 (`.hero-paper--mid`) and the 17 June 1948 first edition (`.hero-paper--back`) behind — plus a gold Premium stamp, and is `aria-hidden`. Offsets are in container units (`cqi`), so the fan scales as one piece. At 850px and below it sits bottom-right and is partly cropped by the hero edge; on short phones it drops below the fold.
- The first fold applies at 851px and wider and 560px and taller. The stats get compact desktop padding/type; the hero grid is `1.15fr / .85fr`, the headline keeps each line whole (`white-space:nowrap` on the second line, size capped by `3.7vw`/`7svh`), the hero fan is capped at `50svh` (`47svh` at 780px tall or less, `44svh` at 700px or less), and the stats bar spans the full content width. Below either threshold the stats stay under the hero on the same dark background (`.first-fold` is always `--deep`), so they read as part of the hero. At 760px and below they become a 2x2 grid of separate dark-glass tiles: left-aligned gold numbers, a short gold tab on each tile's top edge.

## One screen per section (desktop)

At 851px and wider and 560px and taller every section fills exactly one screen below the header: the first fold, `#story` and `#offer` have their own rules, and `#about`, `#exams`, `#benefits` and `#habit` share one rule (flex column, content centred vertically, `min-height: 100svh - header`, padding `clamp(20px,4svh,56px)`). The device mock in `#about` is capped at `64svh` wide so the section fits at 1280x720. "How it helps" is the exception: its heading and each sticky card fill a screen, and the deck scrolls through three. Checked at 1440x900, 1366x768 and 1280x720; if you add content to a section, recheck it at 1280x720.

## Opening (`<div class="opening" id="intro">`, first child of `<body>`)

Ported from the DH site ("Opening animation" in the repo-root `ARCHITECTURE.md`; read its invariants before touching the engine).

- Nine pages: eight fronts and a Prajavani Premium closing page. Next/Back, left/right keys, horizontal swipe; 900ms turns built from 20 transform-only ribbons. The last button (`ಪ್ರಾರಂಭಿಸಿ`), `ಸೈಟ್‌ಗೆ ಹೋಗಿ` and Escape dismiss it.
- Gate (script right after `<body>`): shown once per local day, recorded in `localStorage['pv-intro-day']` when the engine initialises. Bypassed by reduced motion, Save-Data, a hash link and `?nointro`. `?intro` (footer link `ಪ್ರಾರಂಭವನ್ನು ಮತ್ತೆ ನೋಡಿ`) replays it. A 5s watchdog (`window.pvIntroFallback`) removes the overlay if the engine never starts.
- Background content (`header.top`, `main`, `footer`) is `inert` while open. Focus returns to `<main id="main" tabindex="-1">`.
- CSS is in a second `<style>` block. DH `.intro-*` classes are renamed `.op-*` (ids `op-*`) because v4 already uses `.intro-grid` and `.intro-logo`. Theme variables (`--maroon`, `--deep`, `--yellow`) are defined on `.opening` only. `PERSPECTIVE`/`TILT` in the script must match `.op-stage` perspective and `.op-stack` rotateY.
- To change pages: each is an `<article class="op-sheet op-sheet--m<year>">` in `.op-stack` with a `data-caption`. Update `--i`, the `years` array in the script (same order), the `.op-sheet--m<year>` colour rule, the image in `dist/frontpages/` and the "1 / 9" initial counter text.

## Background in practice (`#story`)

Ported from the DH site's section of the same name. One story, the Bhadra Upper Bank (ಭದ್ರಾ ಮೇಲ್ದಂಡೆ) irrigation project, as seven dated Prajavani stories, shown as a time-lapse of front pages. It sits after "How it helps" and has a nav link `ಹಿನ್ನೆಲೆ ಓದು`.

- Stories are the `<ol class="timeline">` list. Each `<li>` carries `data-date` (ISO date, used by the script), `data-photo` (hero image from `images.assettype.com`) and `data-alt` (the headline). It holds a `.tl-meta` (Kannada label and date), an `a.story-link` to the prajavani.net story, and an author line. Only headline, date, label, author and link are shown; no summaries and no photo credits (credits are not known).
- The seven stories (26 Jun, 6 Sep, 10 Sep, 16 Sep, 24 Sep, 5 Nov, 3 Dec 2026) were chosen from the Also Read LAN data API by tag `upper-bhadra-project` and nearest neighbours of the 16 Sep ಆಳ–ಅಗಲ story. Edit stories in the list only; the masthead word `ಭದ್ರಾ ಮೇಲ್ದಂಡೆ` is hard-coded in the script. The mobile dot row assumes seven stories (`repeat(7,…)`).
- Behaviour matches the DH page: no autoplay, days advance only when the reader moves between stories (arrows, keys, swipe, clickable headline timeline), long gaps are sampled, and the plain list shows without JS or with reduced motion. At 850px and below a compact bar with one dot per story, the selected headline, a "read the story" link and a Skip button sticks to the bottom of the screen. At 851px and up the section fills one screen, and the pager stack is sized from that visible height (`100svh - header - 32..56px` at the 5:8 page ratio, capped at 460px wide), with the arrows tucked into its sides.
- Each generated front page mimics the printed Prajavani: a full-width maroon masthead band (`.pager-mast`, bleeding to the page edges) with the white wordmark from `brand/pv-masthead.svg`, then a two-column dateline (`.pager-dateline`): the big day number with month/year and weekday on the left, the topic and part (`ಭದ್ರಾ ಮೇಲ್ದಂಡೆ · ಭಾಗ n / 7`) and `www.prajavani.net` on the right, closed by a double maroon rule.
- Classes are `.pager*` and `.tl-*`, scoped under `#story` where they could collide with v4.

## How it helps (`#how`)

Sticky heading plus three stacked cards, ported from the DH archive section. The heading sits in `.how-rail`, which is absolutely positioned above the deck, and `.js #how .section-head` sticks at `--stick-top` (below the header). Each `.stack-card` sticks in turn with a 14px/28px step and takes the height that fits one screen; the shared script makes all cards as tall as the longest and sets `--how-head`/`--how-card`. `.stack-runway` and `.stack-tail` are spacers, so target cards with `:nth-of-type()`. Nothing sticks at `max-height:520px` or with reduced motion. The section background is a fixed repeating-line gradient, and the heading repeats it so the lines line up.

- Each card is `.sc-copy` (numbered kicker, heading, text, three topic tags `.sc-tags`) beside an image placeholder `figure.ph`: a taped, tilted print with a dashed, hatched `.ph-frame` showing an icon, `ಚಿತ್ರ ಇಲ್ಲಿ` and a Kannada hint for the intended photo (an HTML comment before each says the same in English). To fill one, put an `<img>` inside `.ph-frame` (it is styled to cover) and drop the icon and labels; the figure is `aria-hidden` while it is a placeholder, so remove that and add alt text with the photo. The card grid uses one `minmax(0,1fr)` row so the placeholder can take `height:min(100%,420px)` of the fixed-height sticky card. The big outline numeral `.stack-note` sits behind the copy. At 560px and below the card is one column with the placeholder first (`order:-1`, a 16:7 band capped at `22svh`), the cards take their content height (still equalised), the heading's paragraph is hidden so the sticky heading stays short, and the numeral is hidden. The heading rail is inset by the page padding (24px, 18px at 760px and below) so it lines up with the cards.

## Product intro (`#about`)

The heading (`.intro-head`), the device mock (`.intro-visual`, `aria-hidden`) and the paragraphs (`.intro-copy`) are siblings placed with grid areas: on desktop the mock spans the left column and the heading/paragraphs stack on the right, meeting at the middle; at 850px and below the order is heading, mock, paragraphs. The mock is a tablet and a phone (CSS frames) showing real screenshots of the e-paper reader from `dist/epaper/`; the phone floats gently (off with reduced motion), a dark `5 AM` chip sits on the tablet, and the caption names the edition and date. Sizes inside `.iv-stage` use `cqi`, so the mock scales as one piece; the stage's own padding is in % because `cqi` cannot refer to itself. It stacks at 850px and below. At 560px and below the section is one screen: the mock is sized by screen height (`40svh` wide, `36svh` under 700px tall), the caption is hidden and the copy is 15px (14px on short screens). Checked at 390x844 and 375x667.

## Exams (`#exams`)

Its own dark section after "How it helps", with a nav link `ಪರೀಕ್ಷೆಗಳು`: the heading `ದಿನದ ಸುದ್ದಿಯಿಂದ ಪರೀಕ್ಷೆಯ ಸಿದ್ಧತೆಯವರೆಗೆ` and its line on top, then `.exam-list` (no photo), a ruled 4x2 table (2 columns at 850px and below) of exam abbreviations in gold with their Kannada full names. The items are plain text, styled not to look clickable. The "not a full coaching service" note follows.

## Daily reading habit (`#habit`)

Hook `ಚಹಾ ತಣ್ಣಗಾಗುವ ಮುನ್ನ ದಿನದ ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನ ಮುಗಿಸಿ.` tied to the 5 AM e-paper, a `120+` hours-a-year figure (20 min x 365 days = 121.7 h, shown with the sum), and a decorative week row (`.habit-week`). The right card has a conic-gradient dial split 5/10/5 minutes (it sweeps in when the card reveals) and the three steps as an ordered list whose dots match the dial segments. At 560px and below the section is one screen (`min-height: 100svh - header`, content centred): tighter type, a 104px dial beside the steps, and the step descriptions hidden. Checked at 390x844 and 375x667.

## Benefits carousel (`#benefits`)

Ported from the DH page. Without JS `.slides` stays a scroll-snap row; the script adds `.is-stacked` and a blurred `.benefit-glass` clone behind each card. The deck loops, advances every 3.6 s while at least 45% of it is on screen and the tab is visible, and holds for 10 s after any pointer, click, key or focus. Arrows, swipe, arrow keys and tapping a side card move it; reduced motion disables autoplay.

## Subscribe (`#offer`)

One screen (`min-height: calc(100svh - header)`) with a two-column `.subscribe-grid`: activation steps on the left, the offer card on the right. At 850px and below it stacks. At 560px and below it stays one screen: the four steps become a numbered row joined by a line (titles only), and on screens under 700px tall the second line of copy is hidden and the price shrinks. Checked at 390x844 and 375x667.

## Pricing

`CONFIG.regularPrice` is 1999: the offer card shows ₹1,999 struck through with the saving (`₹1,250 ಉಳಿತಾಯ`) above the ₹749 price. Set it to `null` to hide the line.

## Footer

Three parts in `.footer-grid`: the white masthead with the tagline, a nav repeating the section links plus `#offer`, and a base row (copyright, prajavani.net, and the intro replay link when available). On phones the nav is two columns. The old duplicate "ಹೆಚ್ಚು ಓದಿ. ಹೆಚ್ಚು ತಿಳಿಯಿರಿ." line was dropped.

## CSS

One `<style>` block in `<head>`, grouped by page section: fonts/tokens and base, header + Premium button + hero, stats and first fold, shared section/card styles, one-screen subscribe, footer, editorial photography, product intro device mock, exams, daily habit, How it helps stack, benefits carousel, opening, and Background in practice. Every selector is defined once; later overrides are merged into that rule. All media queries sit at the end of the stylesheet: `850`, the `761–1080` nav size, `760`, `560`, `360`, `max-height:620`, `max-height:520`, `min-width:851`, the three desktop first-fold height queries, then reduced motion. Opening and pager rules stay scoped to `.opening`/`.op-*` and `#story`, so the v4 styles are not touched. The only inline styles left are the per-sheet `--i` custom properties in the opening.

## Known gaps

- The three "How it helps" cards show image placeholders until first-party photos are supplied. The placeholder institute name (`ನಿಮ್ಮ ಸಂಸ್ಥೆಯ`), the ₹749 price and the empty payment link are still v4 placeholders (`CONFIG` in the script).
- Two timeline photos (6 Sep, 3 Dec) are generic collage images from the Prajavani CDN.
- Console shows one favicon 404.

## Not ported from the DH page

The "Meet Deccan Herald" archive-photo slideshow, the DH archive section and the Students' Corner submission flow; the PV page keeps its own v4 sections (stats, product intro, daily routine). The v4 USP grid ("what makes us different") and FAQ were removed because they repeated the stats, About, How it helps, the offer card and the exams note; the archive is stated as one year everywhere (hero stamp, stats, benefits card, offer list). The v4 sticky price bar at the bottom of the screen was removed; the header and hero buttons lead to the offer.

## Header

Matches the DH page's structure: a maroon bar with a 5px gold top stripe, the logo on the left, and the section links (`.section-nav`, `margin-left:auto`) grouped on the right next to the yellow `ಪರೀಕ್ಷಾ ಕೊಡುಗೆ` button, which shows at every width. CTA wording follows the DH page's pattern but is framed around exams: header and footer `ಪರೀಕ್ಷಾ ಕೊಡುಗೆ` (Exam offer), hero `ಸಿದ್ಧತೆ ಈಗಲೇ ಆರಂಭಿಸಿ` (Start preparing now), and a hero note with the price and, when `CONFIG.regularPrice` is set, the struck regular price (`[data-regular]`). The current section's link is gold and underlined (scroll spy in the main script).
