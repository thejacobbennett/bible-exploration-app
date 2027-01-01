# Explore Your Bible

**A free, interactive guide that helps newcomers see the Bible as one story, and lets curious readers compare how Christian traditions read it.**

[**Live site → exploreyourbible.com**](https://exploreyourbible.com) · Mobile-first · No sign-up · No tracking cookies

![Explore Your Bible home page during Advent: the Road to Christmas calendar, nine story movements and Genesis book panel](https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/home.png)

## Why it exists

Most Bible apps assume you already know your way around. People who are new to the Bible, or coming back to it, usually get stuck on the same questions: How do these 66 books fit together? What happens in what order? Why do churches disagree? Explore Your Bible answers those questions visually and in plain language, then hands you the actual text to read for yourself.

## What it does

| Area | What you can do |
| --- | --- |
| **Guided paths** | Step-by-step journeys (*The Bible in One Story*, *Jesus Through the Whole Bible*, *Why the Prophets Matter* and more) and a 365-day chronological reading plan. Core guided paths connect individual sentences to supporting Bible passages. |
| **Where to Turn** | Seventeen topic-based guided paths for seasons of life, including grief, anxiety, work and leadership. |
| **Advent** | *The Road to Christmas*, a 25-day December reading plan covering hope, peace, joy and love, with a calendar and saved progress. The seasonal banner appears from November 15 through January 6. |
| **Story & timeline** | Nine movements across eleven eras, illustrated maps with a narrated "Follow along" route, and a zoomable timeline whose strands work as cross-filters. |
| **Books** | Every book with summary, key figures, era, themes and map, arranged by type or as the Jewish, Catholic or Orthodox canon. |
| **Themes** | Trace nine unifying ideas from Genesis to Revelation, see how they connect the Old and New Testaments, and highlight where they appear across the 66 books. |
| **Traditions** | Beliefs, frameworks, practices and history compared across 15 Christian traditions (Venn diagram, side by side, by tradition), with comparison CSV export and an opt-in view of 4 groups outside historic Christianity. |
| **Which tradition fits me?** | Two neutral-wording quizzes (19 belief questions, 14 framework questions) with ranked matches, a "why this came out on top" explanation, per-question agreement breakdowns, share by email/text, and answers saved on the device. |
| **Read & search** | The full Berean Standard Bible and King James Version, plus Catholic and Orthodox books, with chapter outlines, people, places, read-aloud and full-text search. |
| **Kids** | Two age-specific versions at [/child](https://exploreyourbible.com/child/): *My First Big Story* (ages 0–5) and *Bible Explorers* (ages 6–10), with a 25-door Advent calendar for ages 0–5 and a daily Advent Quest to collect ornaments for ages 6–10. |
| **Print** | A 346-page printable primer with clickable contents, built from the same data as the site. |

## App preview

<table>
<tr>
<td width="33%"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/mobile-path.png" alt="A guided path on a phone: progress rail, colored header and links to supporting passages"></td>
<td width="33%"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/mobile-little.png" alt="My First Big Story for ages 0–5: colorful Advent calendar doors"></td>
<td width="33%"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/mobile-kids.png" alt="Bible Explorers for ages 6–10: Advent Quest ornament tree and day grid"></td>
</tr>
<tr>
<td colspan="3"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/path-step.png" alt="Desktop path step: step rail, What happened, Why it matters, When/Where/Who and an era map"></td>
</tr>
<tr>
<td colspan="3"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/themes.png" alt="Themes: Covenant links the Old and New Testaments with a visualization of the 66 books"></td>
</tr>
<tr>
<td colspan="3"><img src="https://raw.githubusercontent.com/thejacobbennett/bible-exploration-app/main/docs/screenshots/traditions.png" alt="Traditions: select traditions for comparison or take the beliefs quiz"></td>
</tr>
</table>

More: [Guided paths on a phone](docs/screenshots/mobile-paths.png) · [Reader](docs/screenshots/reader.png) · [Storyline](docs/screenshots/story.png) · [Advent reading](docs/screenshots/advent.png)

*Screenshots captured from the current app on December 21, 2026, in desktop and mobile browser viewports. Advent content is seasonal.*

## How it's built

A deliberately simple stack: **static files, no server, no database, no runtime build step.** It is hosted on GitHub Pages and loads fast on a phone.

- **UI:** [Preact](https://preactjs.com) with [htm](https://github.com/developit/htm) tagged templates, served locally as ES modules. The main application views live in `app.js`; children's experiences have their own pages.
- **State in the URL:** every screen is addressable (`?tab=plan&pathId=story&pathStep=3`), so any view can be shared, bookmarked or opened from a social post, and the browser Back button works everywhere.
- **Data-driven content:** books, eras, themes, paths, traditions, quiz questions and topics are plain data arrays; the UI renders from them. Adding a guided path means adding data, not code.
- **Lazy-loaded text:** Bible translations load as JSON only when needed, so the first page stays light.
- **On-device memory:** path progress, the year plan, quiz answers and kids' badges are kept in `localStorage`. No accounts.
- **Read-aloud:** the Web Speech API, with a reading order that follows what is on screen and skips verse numbers, menus and other interface text.
- **Maps:** hand-built SVG with numbered stops, routes and a narrated walkthrough.
- **Analytics:** [GoatCounter](https://www.goatcounter.com), privacy-friendly and cookie-free, recording one virtual page view per section and path step.

### Quality practices

- **Responsive browser checks:** the current portfolio capture ran in headless Chromium at phone (390 px) and desktop (1440 px) widths, checking selected screens for script errors and reviewing the resulting screenshots.
- **Citations are data:** about 840 sentence-to-passage references are checked by a script so every reference points to a real verse, and every quotation matches the translation shown.
- **Accessible by default:** 44 px touch targets, real buttons with `aria-pressed`, `aria-expanded` and `aria-current`, hover effects only on devices that hover, and color never used as the only signal.
- **Small, descriptive commits** deployed through the `main` branch, with cache-busting on `app.js` so visitors get updates immediately. See [CHANGELOG.md](CHANGELOG.md).

### Sources and reproducibility

Scripture links point to the actual passages in the included translations; use those passages to evaluate the guided-path explanations. The comparisons and quiz matches are editorial summaries, not a definitive measure of a tradition or a reader's beliefs. Interpretive choices and translation distinctions matter. The public repository can reproduce the browser views and screenshot checks (`docs/preview/capture.py`), but the full content-generation and citation-audit pipeline is not yet published; historical checks are not independently rerunnable from this copy.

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
| `site.webmanifest`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Home Screen metadata and icons |
| `preact.module.js`, `htm.module.js` | Locally served UI dependencies |
| `docs/screenshots/` | Images used in this README |
| `docs/preview/capture.py` | Reproducible browser capture script for the screenshot gallery |
| `.github/workflows/docs-screenshot-capture.yml` | Read-only screenshot capture workflow |
| `classic/` | The first version of the site, kept for reference |

## Run it locally

The site loads modules and JSON over HTTP, so open it through a local server rather than from disk:

```bash
git clone https://github.com/thejacobbennett/bible-exploration-app.git
cd bible-exploration-app
python3 -m http.server 8000
# then open http://localhost:8000
```

## Add to your Home Screen

Open [exploreyourbible.com](https://exploreyourbible.com) in your phone’s browser and use its Add to Home Screen option. The web app includes a manifest and icons for iPhone and Android. It currently opens in a browser and needs an internet connection; standalone and offline support are future improvements. Reading progress is saved on the current device, not synced to an account.

## Deploy

GitHub Pages publishes the `main` branch root to the custom domain in `CNAME`. A push to `main` goes live in a minute or two.

## Development milestones

The project evolved through focused iterations, from the first public version through the current learning experience. The milestones below summarize the original development dates; the full [changelog](CHANGELOG.md) and [commit history](https://github.com/thejacobbennett/bible-exploration-app/commits/main/) preserve the individual changes.

| Period (2026) | Milestone | Highlights |
| --- | --- | --- |
| Nov 18–19 | Initial public launch | Published the site; responsive navigation, Bible reading and search, and custom domain. [Launch-era commit](https://github.com/thejacobbennett/bible-exploration-app/commit/02ff3301ba555a583c2bdfa0c1bf3d497490c075) |
| Nov 20–23 | Guided learning and exploration | Added narrated maps, timeline descriptions, year-long reading plan and guided study paths. [Guided path commit](https://github.com/thejacobbennett/bible-exploration-app/commit/7fe00ad0b46a137791bbd8d189525af035a4d587) |
| Nov 24–28 | Traditions and specialized learning | Expanded traditions comparisons, quizzes, children's experiences and Where to Turn pathways; linked guided sentences to supporting passages. [Topic paths commit](https://github.com/thejacobbennett/bible-exploration-app/commit/5932630bc78af2a92a6f22dff095d4bbbb180fd0) |
| Nov 29–Dec 3 | Seasonal and family experiences | Introduced Advent readings, enhanced read-aloud and two children's Advent experiences. [Children’s Advent commit](https://github.com/thejacobbennett/bible-exploration-app/commit/967a47660733f75f277aa46dc72ff469574253ce) |
| Dec 13 | Home Screen access | Added mobile icons and web manifest. [Home Screen commit](https://github.com/thejacobbennett/bible-exploration-app/commit/3640c6ff98f354fe55cfb580357bf69b2e77f0c5) |
| Dec 21 | Portfolio documentation and reproducibility | Updated README, visual gallery and changelog; added a reusable browser screenshot workflow. [Documentation PR](https://github.com/thejacobbennett/bible-exploration-app/pull/1) · [Capture tooling PR](https://github.com/thejacobbennett/bible-exploration-app/pull/2) |

## Roadmap

- Open-source the build pipeline and template source alongside the built `app.js`
- Offline reading (service worker) and standalone app display
- Verse pop-ups on the Where to Turn paths
- More seasonal paths (Lent and Easter)

## Credits and licenses

- **Design, content and development:** [Jacob Bennett](https://github.com/thejacobbennett), with [Claude](https://claude.ai) (Anthropic) as a coding assistant.
- **Berean Standard Bible:** public domain.
- **King James Version:** public domain in the United States.
- **Matthew Henry's Concise Commentary** (chapter outlines): public domain.
- **Preact:** MIT License, see [`preact.LICENSE`](preact.LICENSE). **htm:** Apache License 2.0, see [`htm.LICENSE`](htm.LICENSE).

© 2026 Jacob Bennett.
