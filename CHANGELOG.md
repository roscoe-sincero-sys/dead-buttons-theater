# Changelog

All notable changes to **Dead Buttons Theater** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **New Widescreen Episode (EP. 33 *Two Captions*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Releases & QA* (bringing the archive to 33 sketches, 33:02 total runtime).
- **52-Language Closed Captions for EP. 33**: English WebVTT track (`captions/ep-33.vtt`, transcribed with whisper.cpp and corrected against the on-screen dialogue) plus 51 localized tracks (`captions/{lang}/ep-33.vtt`).
- **6 New Widescreen Episodes (EP. 34 – EP. 39)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 39 sketches, 37:39 total runtime):
  - EP. 34 *Put It on My Tab*, EP. 35 *Every Five Minutes*, EP. 36 *Voice Control*, EP. 37 *Direct Link*, EP. 38 *One Click Closer*, and EP. 39 *Restart Complete*.
- **52-Language Closed Captions for EP. 34 – EP. 39**: English WebVTT tracks checked against the on-screen dialogue, with cue timings taken from whisper.cpp and the dialogue bar's on-screen changes, plus 51 localized tracks per episode.
- **11 New Widescreen Episodes (EP. 40 – EP. 50)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 50 sketches, 46:15 total runtime):
  - EP. 40 *Permanent Fix*, EP. 41 *Optional Attendee*, EP. 42 *Working as Designed*, EP. 43 *Time to Resolution*, EP. 44 *Lessons Learned*, EP. 45 *Expected Impact*, EP. 46 *Same as Production*, EP. 47 *Missing Values*, EP. 48 *Best Practice*, EP. 49 *Please Resubmit*, and EP. 50 *No Exceptions*.
- **52-Language Closed Captions for EP. 40 – EP. 50**: English WebVTT tracks checked against the on-screen dialogue, with cue timings from whisper.cpp and the dialogue bar's on-screen changes, plus 51 localized tracks per episode.
- **14 New Widescreen Episodes (EP. 51 – EP. 64)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 64 sketches, 55:57 total runtime):
  - EP. 51 *Source of Truth*, EP. 52 *Replace Page Two*, EP. 53 *Date Discovered*, EP. 54 *Incident Owner*, EP. 55 *Primary Contact*, EP. 56 *After Five*, EP. 57 *Retroactive Approval*, EP. 58 *Repeat Daily*, EP. 59 *Quorum*, EP. 60 *Temporary Access*, EP. 61 *Before and After*, EP. 62 *Independent Verification*, EP. 63 *Marked Duplicate*, and EP. 64 *Grounds for Appeal*.
- **52-Language Closed Captions for EP. 51 – EP. 64**: English WebVTT tracks checked against the on-screen dialogue, with cue timings from whisper.cpp and the dialogue bar's on-screen changes, plus 51 localized tracks per episode.
- **12 New Widescreen Episodes (EP. 65 – EP. 76)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 76 sketches, 77:13 total runtime):
  - EP. 65 *As Written*, EP. 66 *Governance Review*, EP. 67 *Ready for Rollout*, EP. 68 *Two Buttons Two Jobs*, EP. 69 *Not Being Clear*, EP. 70 *Simplest of Tasks*, EP. 71 *Leaves the Building*, EP. 72 *All Copy No Paste*, EP. 73 *Four to Zero*, EP. 74 *Fuzzy by Design*, EP. 75 *Assigned Yesterday*, and EP. 76 *Two More Characters*.
- **52-Language Closed Captions for EP. 65 – EP. 76**: English WebVTT tracks checked against the on-screen dialogue, with cue timings from the dialogue bar's on-screen changes, plus 51 localized tracks per episode.
- **4 New Widescreen Episodes (EP. 77 – EP. 80)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 80 sketches, 86:24 total runtime):
  - EP. 77 *Rain Down Your Access Remastered*, EP. 78 *Two Hundred Gigabytes*, EP. 79 *Passed With Flying Colors*, and EP. 80 *The Missing Player*.
- **52-Language Closed Captions for EP. 77 – EP. 80**: English WebVTT tracks checked against the on-screen dialogue, with cue timings from the dialogue bar's on-screen changes, plus 51 localized tracks per episode.
- **Cast & Characters** in `README.md` updated for EP. 77 – EP. 80, with Daisy moved to the supporting cast.
- **5 New Widescreen Episodes (EP. 81 – EP. 85)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 85 sketches, 96:47 total runtime):
  - EP. 81 *The Required Attendee*, EP. 82 *Zero Rows Affected*, EP. 83 *Ready to Finish*, EP. 84 *The Help Has an Appendix*, and EP. 85 *Ready After Testing*.
- **52-Language Closed Captions for EP. 81 – EP. 85**: English WebVTT tracks checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks per episode.
- **Cast & Characters** in `README.md` updated for EP. 81 – EP. 85, with Stevie Wonder moved to the supporting cast.
- **New Widescreen Episode (EP. 86 *The Free Credit Postmortem*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Meetings & Politics* (bringing the archive to 86 sketches, 99:38 total runtime).
- **52-Language Closed Captions for EP. 86**: English WebVTT track checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks.
- **Cast & Characters** in `README.md` updated for EP. 86.
- **New Widescreen Episode (EP. 87 *Holding the Bag Revised*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Releases & QA* (bringing the archive to 87 sketches, 102:38 total runtime).
- **52-Language Closed Captions for EP. 87**: English WebVTT track checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks.
- **Cast & Characters** in `README.md` updated for EP. 87, with Jordan (End User) added to the minor characters.
- **Meeting Roster (Cast & Characters Drawer)**: Slide-over drawer opened from the header **Cast** pill or the `C` shortcut, with Protagonists / Antagonist / Supporting / Minor & Recurring filters and featured-episode shortcuts that play straight from the roster. Backed by the new `data/cast.json`.
- **"In This Call" Cast Chips**: Each screening-stage partial lists the characters in that episode; clicking a chip opens the Meeting Roster and highlights that character. `scripts/sync_catalog.py` resolves each episode's cast from the core cast, curated per-episode extras, and names found in the English captions.
- **5 New Widescreen Episodes (EP. 88 – EP. 92)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 92 sketches, 112:59 total runtime):
  - EP. 88 *The Access Request* (Ops & Outages), EP. 89 *Manual Self Service* (Releases & QA), EP. 90 *Clean Ticket* (Meetings & Politics), EP. 91 *One Link* (Releases & QA), and EP. 92 *Click Better* (Releases & QA).
- **52-Language Closed Captions for EP. 88 – EP. 92**: English WebVTT tracks checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks per episode.
- **Cast & Characters** in `README.md` and the Meeting Roster (`data/cast.json`) updated for EP. 88 – EP. 92, with Jordan now recurring as a pilot user.
- **New Widescreen Episode (EP. 93 *Pay Me*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Releases & QA* (bringing the archive to 93 sketches, 115:21 total runtime).
- **52-Language Closed Captions for EP. 93**: English WebVTT track (36 cues) checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks.
- **Cast & Characters** in `README.md` and the Meeting Roster (`data/cast.json`) updated for EP. 93.
- **New Widescreen Episode (EP. 94 *Out All Day*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Meetings & Politics* (bringing the archive to 94 sketches, 117:19 total runtime).
- **52-Language Closed Captions for EP. 94**: English WebVTT track (30 cues) checked against the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks.
- **Cast & Characters** in `README.md` and the Meeting Roster (`data/cast.json`) updated for EP. 94.
- **2 New Widescreen Episodes (EP. 95 – EP. 96)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 96 sketches, 122:30 total runtime):
  - EP. 95 *Four Hours In One County* (Releases & QA) and EP. 96 *Thoroughly Copied* (Ops & Outages).
- **52-Language Closed Captions for EP. 95 – EP. 96**: English WebVTT tracks (26 and 58 cues) read from the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks per episode.
- **Cast & Characters** in `README.md` and the Meeting Roster (`data/cast.json`) updated for EP. 95 – EP. 96, with the SaaS Vendor (Spreadsheet as a Service) added to the minor characters.
- **New Widescreen Episode (EP. 97 *It's a Wonderful Management*)** synced to `data/episodes.json`, `posters/`, and `partials/` under *Meetings & Politics* (bringing the archive to 97 sketches, 134:27 total runtime). The Dead Buttons holiday special: on Christmas Eve, Harry Marley and three ghosts (Kumar, Ruchie, and Stevie) show Brain the consequences of her actions.
- **52-Language Closed Captions for EP. 97**: English WebVTT track (192 cues) read from the on-screen caption bar, with cue timings from the caption bar's on-screen changes, plus 51 localized tracks.
- **Optional `title` override** in `scripts/sync_catalog.py` curated metadata, so EP. 97 can show the apostrophe in *It's* that the video filename leaves out.
- **Cast & Characters** in `README.md` and the Meeting Roster (`data/cast.json`) updated for EP. 97.

### Changed
- **GitHub Pages Workflow on Node.js 24**: Bumped `actions/checkout` to v7, `actions/configure-pages` to v6, `actions/upload-pages-artifact` to v5, and `actions/deploy-pages` to v5 in `.github/workflows/deploy-pages.yml`, replacing the deprecated Node.js 20 action versions.

### Fixed
- **Blink Animation in EP. 77 – EP. 80**: Replaced the four videos with re-rendered versions whose closed-eye frames use skin-toned eyelids. This removes the dark eye sockets on Will, the striped patches on Daisy, the grey lids on Ruchie and Pinky, and the streaks behind Harry's glasses. Posters were regenerated; captions and timings are unchanged.

## [1.1.0] - 2026-11-29

### Added
- **13 New Widescreen Episodes (EP. 20 – EP. 32)** synced to `data/episodes.json`, `posters/`, and `partials/` (bringing the archive to 32 sketches, 32:09 total runtime):
  - EP. 20 *The Eight Minute Audit*, EP. 21 *The Customer Account*, EP. 22 *Please Disregard*, EP. 23 *Restore Monday*, EP. 24 *Eight Hundred Columns*, EP. 25 *Prod One*, EP. 26 *Sixteen Characters*, EP. 27 *Fifteen Minutes*, EP. 28 *Paid in Full*, EP. 29 *The Other Certificate*, EP. 30 *Day Thirty*, EP. 31 *One Seat*, and EP. 32 *The Test Email*.
- **52-Language Closed Captions (WebVTT)**: Added English captions plus 51 localized WebVTT caption tracks across all 32 episodes (`captions/`), automatically wired into `data/episodes.json` and player `<track>` elements by `scripts/sync_catalog.py`.
- **Editable Episode Source Project** (`Dead_Buttons_Theater_Project/`): Added editable source builds for episodes 2–32 (including dialogue scripts, recorded voice takes, WAV mixes, caption timings, artwork, animation code, fonts, reference materials, and offline Windows Python 3.12 wheels), excluded from GitHub Pages deployment artifacts.
- **GitHub Pages Deployment** (`.github/workflows/deploy-pages.yml` and `.nojekyll`) with split `build` and `deploy` jobs for reliable automatic publishing on pushes to `main`.
- **Cast & Characters Guide** in `README.md` profiling the main protagonists (Pinky, Harry, Kumar), main antagonist (Brain), and minor/recurring characters.

### Changed
- **Origin Sketch Upgraded to EP. 01 (*Click Better Illustrated*)**: Replaced `Assets/Dead_Buttons_Debugging_Theater.mp4` (`pilot-debugging-theater`) with 1080p `Assets/Dead_Buttons_01_Click_Better_Illustrated.mp4` (`ep-01`), regenerated its poster (`posters/ep-01.jpg`), and added all 52 synchronized WebVTT caption tracks.
- **First-Time Visitor Experience**: Updated `scripts/theater.js` so first-time visitors start on `ep-01` (*Click Better Illustrated*) instead of the latest episode, while returning visitors continue landing on the newest episode and `?ep=...` deep links remain respected.

### Fixed
- **Accessibility & WAVE Compliance (#1)**: Resolved accessibility violations, contrast errors (including `.meet-divider`), and suspicious link text alerts across the theater UI.

### Co-Authors
- **ChatGPT 6.2 Sol**
- **Google Gemini 4 Neon**

## [1.0.0] - 2026-11-28

### Added
- **Dead Buttons Theater Web Showcase** built with HTML, CSS, HTMX 2.x, and Alpine.js 3.x.
- **19 Widescreen Sketches** indexed from `Assets/` (Origin Sketch *Debugging Theater* + Episodes 02–19) with extracted 960×540 16:9 poster frames in `posters/`.
- **Widescreen Screening Stage** (`#screening-stage`) swapped via HTMX with faux Google Meet chrome, live pulsing `REC ●` timecode, **Lights Out** cinema dimmer, **Binge Mode** auto-play, deep-linked **Share Incident** URLs, and chronological Previous / Up Next navigation.
- **Return-Visitor Features**: Screening Log progress tracker (`localStorage`), **New Since Last Visit** badges, **Today's Pick**, **Surprise Me** random unwatched selector, **The Parking Lot** slide-over bookmark drawer, live search, **Unscreened Only** toggle, and interactive "Submit Feedback" dead button gag.
- **Catalog Sync Pipeline** (`scripts/sync_catalog.py`) to scan `Assets/*.mp4`, extract posters with `ffmpeg`/`ffprobe`, and regenerate `data/episodes.json` and all HTMX partials.
- **Viewport-Aware Fit**: Sized `.theater-frame` and `.video-viewport` using `dvh` so full 16:9 playback and controls fit on `1366×768` screens without vertical scrolling.
