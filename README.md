# Dead Buttons Theater

A widescreen workplace satire video showcase built with **HTML, CSS, HTMX, and Alpine.js**.

**Live Site:** [https://roscoe-sincero-sys.github.io/dead-buttons-theater/](https://roscoe-sincero-sys.github.io/dead-buttons-theater/)

Styled after the mid-century illustrated aesthetic of the series—featuring Brain, Pinky, Harry, and Kumar—Dead Buttons Theater pairs a cinematic 16:9 screening stage with dynamic HTMX partial swaps and Alpine.js interactivity.

## Cast & Characters

### Main Protagonists

- **Pinky** — The long-suffering, perpetually screen-sharing operator ("Brain's wireless mouse"). Tasked with clicking greyed-out buttons, absorbing every rerouted support call, and trying to take lunch at noon, he counters impossible instructions with deadpan practicality.
- **Harry** — The dry, unflappable meeting scribe and resident realist. Faithfully logs every absurd "proposed fix," coverage gap, and parking-lot item into the minutes while punctuating the chaos with understated one-liners.
- **Kumar** — The methodical engineer and voice of technical reason. Consistently raises the inconvenient production questions—about SSL certificates, Kubernetes logins, scheduled jobs, and customer edge cases—and volunteers to test broken flows firsthand.

### Main Antagonist

- **Brain** — The supremely confident self-proclaimed "full-stack developer" and sole account owner who refuses to delegate admin rights. Convinced every broken flow is just a clicking-technique issue, Brain champions 1997 shareware workarounds, midnight emails, write-only surveys, and "self-service" portals that quietly assign everything to Pinky.

### Minor & Recurring Characters

- **Support (Vendor Support Rep)** — The calm, receipt-keeping support agent (*EP. 05: Friendly Reminder*) who politely quotes Brain's own ignored renewal warnings and replies back to the call.
- **The Phone Menu (Automated IVR)** — The relentlessly polite automated voice system (*EP. 12: Press Three*, *EP. 13: Your Feedback Matters*) that routes every menu option straight to Pinky's desk, loops dissatisfied callers back onto hold, and hangs up once it logs a "yes."
- **Off-Screen Stakeholders & Systems** — The unseen forces driving each incident: lawyers waiting on an expired app license, customers trying to pay online, the unverified `old-finance@example.test` inbox, and the greyed-out dead buttons themselves, which steadfastly decline to collaborate.

## Highlights

- **Widescreen Screening Stage** — Viewport-aware 16:9 player with faux Google Meet chrome, live pulsing `REC ●` timecode, and **Lights Out** dimmer mode (`L`).
- **HTMX Partial Navigation** — Instant player swaps (`partials/player/*.html`) and category shelf filtering (`partials/grid/*.html`) without full page reloads.
- **Return-Visitor Features (Alpine.js + `localStorage`)**
  - **Screening Log & Progress Bar** — Tracks watched episodes and offers **Resume Unscreened**.
  - **New Since Last Visit** — Automatically badges newly added episodes.
  - **The Parking Lot** — Slide-over drawer to bookmark favorite sketches for later.
  - **Today's Pick**, **Surprise Me** (`R`), **Binge Mode** auto-play, and deep-linkable episode URLs (`?ep=ep-19`).
  - **Chronological Episode Flow** — Previous / Up Next and Binge Mode advance chronologically (`Origin` → `EP. 02` → … → `EP. 19`), while the gallery displays newest episodes first.
  - **Interactive Dead Button** — A "Submit Feedback" button that faithfully accepts 0 clicks.
- **Keyboard Shortcuts** — `Space` (play/pause), `[` / `]` (prev/next), `L` (Lights Out), `R` (random), `Esc` (close drawer / exit Lights Out).

## Quick Start

HTMX loads HTML partials over HTTP, so serve the folder with any static file server:

```bash
python -m http.server 8000
```

Then open [http://localhost:8000](http://localhost:8000).

## Adding New Episodes

1. Drop new `.mp4` files into `Assets/` (e.g., `Dead_Buttons_20_Your_Title.mp4`).
2. Run the catalog generator (requires Python 3 and `ffmpeg`/`ffprobe`):

```bash
python scripts/sync_catalog.py
```

This automatically extracts 16:9 poster frames to `posters/`, reads durations and resolutions, updates `data/episodes.json`, and regenerates all HTMX player and category grid partials.

## Project Structure

```text
dead-buttons-theater/
├── index.html              # Main theater layout (HTMX + Alpine.js)
├── styles/theater.css      # Mid-century screening-room theme & responsive styles
├── scripts/
│   ├── theater.js          # Alpine.js state & HTMX coordinator
│   └── sync_catalog.py     # Video scanner, poster extractor & partial generator
├── Assets/                 # Widescreen .mp4 video collection
├── posters/                # Generated 16:9 JPG poster frames
├── data/episodes.json      # Generated episode catalog metadata
└── partials/
    ├── player/             # HTMX screening-stage partials (one per episode)
    └── grid/               # HTMX category-filtered gallery partials
```
