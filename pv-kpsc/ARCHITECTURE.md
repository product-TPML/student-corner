# pv-kpsc

Kannada landing page for Prajavani Premium exam aspirants (KPSC and similar). It is the v4 prototype (`prajavani-exam-advantage-v4.html`, kept outside this repo in `Student Package/`) plus two features ported from the DH students' page in this repo: the newspaper opening and the "Background in practice" timeline pager. More DH improvements are planned (see "Not yet ported").

## Files

| Path | Purpose |
|------|---------|
| `dist/index.html` | The whole page: HTML, inline CSS and JS. PV fonts come from the PV CDN; the PV logo is embedded once as base64. |
| `dist/frontpages/intro-<year>.webp` | Eight 1000x1400 front-page scans (1948, 1956, 1965, 1983, 1996, 2000, 2008, 2025) used by the opening. They are Deccan Herald archive scans, copied from `../dist/frontpages/`. Dates and captions are the verified English text from the DH page; do not translate or invent headlines. |

There is no build step. Serve `dist/` as a static site.

## Opening (`<div class="opening" id="intro">`, first child of `<body>`)

Ported from the DH site ("Opening animation" in the repo-root `ARCHITECTURE.md`; read its invariants before touching the engine).

- Nine pages: eight fronts and a Prajavani Premium closing page. Next/Back, left/right keys, horizontal swipe; 900ms turns built from 20 transform-only ribbons. The last button (`ಪ್ರಾರಂಭಿಸಿ`), `ಸೈಟ್‌ಗೆ ಹೋಗಿ` and Escape dismiss it.
- Gate (script right after `<body>`): shown once per local day, recorded in `localStorage['pv-intro-day']` when the engine initialises. Bypassed by reduced motion, Save-Data, a hash link and `?nointro`. `?intro` (footer link `ಪ್ರಾರಂಭವನ್ನು ಮತ್ತೆ ನೋಡಿ`) replays it. A 5s watchdog (`window.pvIntroFallback`) removes the overlay if the engine never starts.
- Background content (`.notice`, `header.top`, `main`, `footer`, `.sticky`) is `inert` while open. Focus returns to `<main id="main" tabindex="-1">`.
- CSS is in a second `<style>` block. DH `.intro-*` classes are renamed `.op-*` (ids `op-*`) because v4 already uses `.intro-grid` and `.intro-logo`. Theme variables (`--maroon`, `--deep`, `--yellow`) are defined on `.opening` only. `PERSPECTIVE`/`TILT` in the script must match `.op-stage` perspective and `.op-stack` rotateY.
- To change pages: each is an `<article class="op-sheet op-sheet--m<year>">` in `.op-stack` with a `data-caption`. Update `--i`, the `years` array in the script (same order), the `.op-sheet--m<year>` colour rule, the image in `dist/frontpages/` and the "1 / 9" initial counter text.

## Background in practice (`#story`)

Ported from the DH site's section of the same name. One story, the Bhadra Upper Bank (ಭದ್ರಾ ಮೇಲ್ದಂಡೆ) irrigation project, as seven dated Prajavani stories, shown as a time-lapse of front pages. It sits after "How it helps" and has a nav link `ಹಿನ್ನೆಲೆ ಓದು`.

- Stories are the `<ol class="timeline">` list. Each `<li>` carries `data-date` (ISO date, used by the script), `data-photo` (hero image from `images.assettype.com`) and `data-alt` (the headline). It holds a `.tl-meta` (Kannada label and date), an `a.story-link` to the prajavani.net story, and an author line. Only headline, date, label, author and link are shown; no summaries and no photo credits (credits are not known).
- The seven stories (26 Jun, 6 Sep, 10 Sep, 16 Sep, 24 Sep, 5 Nov, 3 Dec 2026) were chosen from the Also Read LAN data API by tag `upper-bhadra-project` and nearest neighbours of the 16 Sep ಆಳ–ಅಗಲ story. Edit stories in the list only; the masthead word `ಭದ್ರಾ ಮೇಲ್ದಂಡೆ` is hard-coded in the script. The mobile dot row assumes seven stories (`repeat(7,…)`).
- Behaviour matches the DH page: no autoplay, days advance only when the reader moves between stories (arrows, keys, swipe, clickable headline timeline), long gaps are sampled, and the plain list shows without JS or with reduced motion. At 850px and below a compact bar with one dot per story, the selected headline, a "read the story" link and a Skip button sits at the bottom of the screen above the page's sticky price bar.
- Classes are `.pager*` and `.tl-*`, scoped under `#story` where they could collide with v4.

## CSS

One `<style>` block in `<head>`, grouped by page section: fonts and base, header and hero, shared section/card styles, product intro and editorial photography, offer/steps/FAQ, footer and sticky bar, opening, and Background in practice. Every selector is defined once; later overrides are merged into that rule. All media queries sit at the end of the stylesheet in ascending order (`850`, `760`, `560`, `360`, `max-height:620`, `min-width:851`, reduced motion). Opening and pager rules stay scoped to `.opening`/`.op-*` and `#story`, so the v4 styles are not touched. The only inline styles left are the per-sheet `--i` custom properties in the opening.

## Known gaps

- The hero uses a hot-linked third-party stock photo (marked "replace before publication" in the file). The `.notice` prototype banner, the placeholder institute name, the ₹749 price and the empty payment link are still v4 placeholders (`CONFIG` in the script).
- Two timeline photos (6 Sep, 3 Dec) are generic collage images from the Prajavani CDN.
- Console shows one `ERR_NAME_NOT_RESOLVED` (the third-party hero photo when offline) and one favicon 404.

## Not yet ported from the DH page

Hero that fits the first screen with a fan of front pages, the branded gold Premium button, the stacked sticky-card section and benefits carousel, scroll-reveal animations, the mobile header that slides away, a one-screen subscribe section, and consolidating the appended CSS so each selector is defined once.
