# Dead Buttons Theater

A widescreen workplace satire video showcase built with **HTML, CSS, HTMX, and Alpine.js**.

**Live Site:** [https://roscoe-sincero-sys.github.io/dead-buttons-theater/](https://roscoe-sincero-sys.github.io/dead-buttons-theater/)

Styled after the mid-century illustrated aesthetic of the series—featuring Brain, Pinky, Harry, and Kumar—Dead Buttons Theater pairs a cinematic 16:9 screening stage with dynamic HTMX partial swaps and Alpine.js interactivity.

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
