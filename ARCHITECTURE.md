# Architecture

Static landing page for the **DH Premium journalism-student offer** (₹700 for one year of Deccan Herald Premium).

## Layout

| Path | Purpose |
|------|---------|
| `dist/index.html` | The whole site in one file: HTML, inline CSS, inline JS, and images embedded as base64 data URIs (5 WebP, 1 PNG). No build step and no source folder in this repo. |
| `.openai/hosting.json` | Hosting config: serves the `dist/` directory as a static site. |
| `Deccan Herald Students’ Corner Journey.png` | Reference artwork for the Students' Corner journey (not loaded by the page). |

## Page structure (`dist/index.html`)

1. Header and in-page nav
2. Hero section
3. "A newsroom to learn from" intro
4. Archive section (`#archive`): full editions, story history, interview prep
5. Benefits carousel (`.benefits-section`)
6. Students' Corner (`#students-corner`): submit an article, editors review it, the student gets a byline
7. Subscribe section (`#subscribe`): how-to steps and the ₹700 offer card
8. Footer

## Behaviour

- **Benefits carousel** (inline script): scroll-snap slides with previous/next buttons and a play/pause toggle. Autoplay advances every 3.6 s and pauses when the carousel is off-screen, the tab is hidden, a mouse is over it, or focus is inside it. Autoplay is off when the user prefers reduced motion. After the last slide it wraps back to the first.
- **Reveal animations**: elements with `data-reveal` animate in as they scroll into view.

## External dependencies

- Google Fonts: Playfair Display and Roboto.
- Razorpay hosted payment page (`pages.razorpay.com/pl_U2PGAqPqrtpDQ5/view`), opened from the subscribe button. The page only links to it; there is no Razorpay API integration. At checkout students enter their college email and mobile number. Activation takes up to 24 hours, and then a DH representative contacts them.
- A link to a Deccan Herald feature article (`deccanherald.com/features/dh-70-story-675206.html`).

## Editing

Edit `dist/index.html` directly. Images are inlined as base64, so a replaced image must be re-encoded into its data URI.
