# Explore Your Bible

**A free, interactive guide that helps newcomers see the Bible as one story, and lets curious readers compare how Christian traditions read it.**

[**Live site → exploreyourbible.com**](https://exploreyourbible.com) · Mobile-first · No sign-up · No tracking cookies

![Explore Your Bible home page: the Bible in One Story, nine colored story steps, and the Genesis book panel](docs/screenshots/home.png)

## Why it exists

Most Bible apps assume you already know your way around. People who are new to the Bible, or coming back to it, usually get stuck on the same questions: How do these 66 books fit together? What happens in what order? Why do churches disagree? Explore Your Bible answers those questions visually and in plain language, then hands you the actual text to read for yourself.

## What it does

| Area | What you can do |
| --- | --- |
| **Guided paths** | Step-by-step journeys (*The Bible in One Story*, *Jesus Through the Whole Bible*, *Why the Prophets Matter* and more), a 365-day chronological plan, 17 short paths for seasons of life (grief, anxiety, work, leadership…) and a seasonal Advent path. Every sentence can be tapped to show the passages behind it. |
| **Story & timeline** | Nine movements across eleven eras, illustrated maps with a narrated "Follow along" route, and a zoomable timeline whose strands work as cross-filters. |
| **Library** | Every book with summary, key figures, era, themes and map, arranged by type or as the Jewish, Catholic or Orthodox canon. |
| **Traditions** | Beliefs, frameworks, practices and history compared across 15 Christian traditions (Venn diagram, side by side, by tradition), with an opt-in view of 4 groups outside historic Christianity. |
| **Which tradition fits me?** | Two neutral-wording quizzes (19 belief questions, 14 framework questions) with ranked matches, a "why this came out on top" explanation, per-question agreement breakdowns, share by email/text, and answers saved on the device. |
| **Read & search** | The full Berean Standard Bible and King James Version, plus Catholic and Orthodox books, with chapter outlines, people, places, read-aloud and full-text search. |
| **Kids** | Two age-specific versions at [/child](https://exploreyourbible.com/child/): *My First Big Story* (ages 0–5) and *Bible Explorers* (ages 6–10), each with its own Advent calendar. |
| **Print** | A 346-page printable primer with clickable contents, built from the same data as the site. |

<table>
<tr>
<td width="33%"><img src="docs/screenshots/mobile-path.png" alt="A guided path step on a phone: step rail, colored header and Why it helps callout"></td>
<td width="33%"><img src="docs/screenshots/mobile-paths.png" alt="The Paths page on a phone"></td>
<td width="33%"><img src="docs/screenshots/mobile-kids.png" alt="Bible Explorers for ages 6–10: the Advent Quest day grid"></td>
</tr>
<tr>
<td colspan="3"><img src="docs/screenshots/traditions.png" alt="Traditions: compare where Christian traditions agree and differ, with a quiz call to action"></td>
</tr>
<tr>
<td colspan="3"><img src="docs/screenshots/path-step.png" alt="Desktop path step: step rail, What happened, Why it matters, When/Where/Who and an era map"></td>
</tr>
</table>

More: [Reader](docs/screenshots/reader.png) · [Storyline](docs/screenshots/story.png)

## How it's built

A deliberately simple stack: **static files, no server, no database, no runtime build step.** It is hosted on GitHub Pages and loads fast on a phone.

- **UI:** [Preact](https://preactjs.com) with [htm](https://github.com/developit/htm) tagged templates, loaded as ES modules. All views live in `app.js`.
- **State in the URL:** every screen is addressable (`?tab=plan&pathId=story&pathStep=3`), so any view can be shared, bookmarked or opened from a social post, and the browser Back button works everywhere.
- **Data-driven content:** books, eras, themes, paths, traditions, quiz questions and topics are plain data arrays; the UI renders from them. Adding a guided path means adding data, not code.
- **Lazy-loaded text:** Bible translations load as JSON only when needed, so the first page stays light.
- **On-device memory:** path progress, the year plan, quiz answers and kids' badges are kept in `localStorage`. No accounts.
- **Read-aloud:** the Web Speech API, with a reading order that follows what is on screen and skips verse numbers, menus and other interface text.
- **Maps:** hand-built SVG with numbered stops, routes and a narrated walkthrough.
- **Analytics:** [GoatCounter](https://www.goatcounter.com), privacy-friendly and cookie-free, recording one virtual page view per section and path step.

### Quality practices

- **Tested on every change** in headless Chrome at phone (390 px), tablet (1024 px) and desktop (1440 px) widths, checking for script errors and reviewing screenshots before each deploy.
- **Citations are data:** about 840 sentence-to-passage references are checked by a script so every reference points to a real verse, and every quotation matches the translation shown.
- **Accessible by default:** 44 px touch targets, real buttons with `aria-pressed`, `aria-expanded` and `aria-current`, hover effects only on devices that hover, and color never used as the only signal.
- **Small, descriptive commits** deployed straight to production, with cache-busting on `app.js` so visitors get updates immediately. See [CHANGELOG.md](CHANGELOG.md).

### Content principles

Neutral and fair: traditions are described in their own terms, and quiz questions are worded without naming a camp; names appear only in the results. Pastoral topics point to real-world help (counselors, doctors, recovery groups) where it fits.

## Project structure

| Path | What it is |
| --- | --- |
| `index.html` | Page shell, fonts, base styles, analytics |
| `app.js` | The application: all views, content data and logic |
| `bsb.json`, `kjv.json`, `apoc.json` | Bible text (books → chapters → verses) |
| `chapters.json`, `henry.json` | Per-chapter events, people, places and outlines |
| `maps/`, `basemap.svg` | Era maps and the base map |
| `child/` | The two children's versions and the age chooser |
| `ExploreYourBible.pdf` | The printable primer |
| `docs/screenshots/` | Images used in this README |
| `classic/` | The first version of the site, kept for reference |

## Run it locally

The site loads modules and JSON over HTTP, so open it through a local server rather than from disk:

```bash
git clone https://github.com/thejacobbennett/bible-exploration-app.git
cd bible-exploration-app
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy

GitHub Pages publishes the `main` branch root to the custom domain in `CNAME`. A push to `main` goes live in a minute or two.

## How it was made

Designed, written and directed by [Jacob Bennett](https://github.com/thejacobbennett), and built with [Claude](https://claude.ai) (Anthropic) as an AI pair programmer, which is why most commits are co-authored. Product decisions, content direction and every round of feedback came from real use on a phone.

## Roadmap

- Open-source the build pipeline and template source alongside the built `app.js`
- Offline support (service worker) and an installable web app
- Verse pop-ups on the Where to Turn paths
- More seasonal paths (Lent and Easter)

## Credits and licenses

- **Berean Standard Bible:** public domain.
- **King James Version:** public domain in the United States.
- **Matthew Henry's Concise Commentary** (chapter outlines): public domain.
- **Preact:** MIT License, see [`preact.LICENSE`](preact.LICENSE). **htm:** Apache License 2.0, see [`htm.LICENSE`](htm.LICENSE).

© 2026 Jacob Bennett.
