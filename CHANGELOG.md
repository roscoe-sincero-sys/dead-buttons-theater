# Changelog

All notable changes to **Dead Buttons Theater** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **13 New Widescreen Episodes (EP. 20 – EP. 32)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 32 sketches, 32:30 total runtime):
  - EP. 20 *The Eight Minute Audit*, EP. 21 *The Customer Account*, EP. 22 *Please Disregard*, EP. 23 *Restore Monday*, EP. 24 *Eight Hundred Columns*, EP. 25 *Prod One*, EP. 26 *Sixteen Characters*, EP. 27 *Fifteen Minutes*, EP. 28 *Paid in Full*, EP. 29 *The Other Certificate*, EP. 30 *Day Thirty*, EP. 31 *One Seat*, and EP. 32 *The Test Email*.
- **GitHub Pages Deployment** (`.github/workflows/deploy-pages.yml` and `.nojekyll`) for automatic live publishing on every push to `main`.

## [1.0.0] - 2026-11-28

### Added
- **Dead Buttons Theater Web Showcase** built with HTML, CSS, HTMX 2.x, and Alpine.js 3.x.
- **19 Widescreen Sketches** indexed from `Assets/` (Origin Sketch *Debugging Theater* + Episodes 02–19) with extracted 960×540 16:9 poster frames in `posters/`.
- **Widescreen Screening Stage** (`#screening-stage`) swapped via HTMX with faux Google Meet chrome, live pulsing `REC ●` timecode, **Lights Out** cinema dimmer, **Binge Mode** auto-play, deep-linked **Share Incident** URLs, and chronological Previous / Up Next navigation.
- **Return-Visitor Features**: Screening Log progress tracker (`localStorage`), **New Since Last Visit** badges, **Today's Pick**, **Surprise Me** random unwatched selector, **The Parking Lot** slide-over bookmark drawer, live search, **Unscreened Only** toggle, and interactive "Submit Feedback" dead button gag.
- **Catalog Sync Pipeline** (`scripts/sync_catalog.py`) to scan `Assets/*.mp4`, extract posters with `ffmpeg`/`ffprobe`, and regenerate `data/episodes.json` and all HTMX partials.
- **Viewport-Aware Fit**: Sized `.theater-frame` and `.video-viewport` using `dvh` so full 16:9 playback and controls fit on `1366×768` screens without vertical scrolling.
