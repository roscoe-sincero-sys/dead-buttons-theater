# Dead Buttons Theater

A widescreen workplace satire video showcase built with **HTML, CSS, HTMX, and Alpine.js**.

**Live Site:** [https://roscoe-sincero-sys.github.io/dead-buttons-theater/](https://roscoe-sincero-sys.github.io/dead-buttons-theater/)

Styled after the mid-century illustrated aesthetic of the series—featuring Brain, Pinky, Harry, Kumar, and Ruchie—Dead Buttons Theater pairs a cinematic 16:9 screening stage with dynamic HTMX partial swaps and Alpine.js interactivity.

## Cast & Characters

### Main Protagonists

- **Pinky** — The long-suffering, perpetually screen-sharing operator ("Brain's wireless mouse"). Tasked with clicking greyed-out buttons, absorbing every rerouted support call, and trying to take lunch at noon, he counters impossible instructions with deadpan practicality. Promoted to recovery lead *and* backup contact (*EP. 55: Primary Contact*), he is now the escalation path for himself and the only resource Jira can assign tickets to. When a migration has no real test yet, he is the one told to carry yesterday's green check forward with an asterisk: "Actual test pending" (*EP. 81: The Required Attendee*). Shown Brain's showcase build, he finds Log In, Sign In, Register, and Create an Account, and asks which one to click; by showtime he is getting a 503 and never finds out which Log In was the real one (*EP. 87: Holding the Bag Revised*). Back on minutes duty after the showcase, he asks whether absent should also become participated (*EP. 88: The Access Request*), finds that the self-service Request Access button only lights up once he no longer needs it, and asks whether Kumar's name goes under self or under service (*EP. 89: Manual Self Service*). When Brain's midnight link fix takes him back to slide one, he is told he is clicking it wrong and needs to click better (*EP. 92: Click Better*). At the Second Stop Books Portal launch, Sign In takes him to the sign-in page he was already on (*EP. 93: Pay Me*).
- **Harry** — The dry, unflappable meeting scribe and resident realist. Faithfully logs every absurd "proposed fix," coverage gap, and parking-lot item into the minutes—"Approver present. At the time of roll call."—while punctuating the chaos with understated one-liners. He takes attendance by paragraph (*EP. 81*), writes "Nothing broke" into the minutes in pencil (*EP. 82*, *EP. 83*), and offers Brain's help its own appendix (*EP. 84: The Help Has an Appendix*). At the credit postmortem, he is already done with the minutes: ten thousand credits, five breakthroughs, and the only button Brain ever got to work was Select All on the invoice (*EP. 86: The Free Credit Postmortem*). He tells Stevie he could have skipped building a working demo and just announced he was uniquely qualified to build one, then closes the showcase with the tally: seventy-four prototypes, ten thousand credits, four ways into the app, and a bag that was, at least, available (*EP. 87*). He notes that Stevie gets the deadline while Brain keeps the switch (*EP. 88*), compares the Request Access button to a doorbell installed inside the house (*EP. 89*), and calls Brain's ticket edit two successful deployments in one week: the first time she switched off the demo, this time she switched off the witness (*EP. 90: Clean Ticket*). He files Brain's official link as a training issue and puts Pinky down for remedial clicking (*EP. 92*). He tells Brain a customer would only introduce variables, notes the book will be out in paperback before the password reset runs, and logs Will's bookstore trip as an unapproved success (*EP. 93*).
- **Kumar** — The methodical engineer and voice of technical reason. Consistently raises the inconvenient production questions—about SSL certificates, Kubernetes logins, scheduled jobs, restart logs, and five-character FIPS codes—and volunteers to test broken flows firsthand. He designs the location-import rehearsal—three sample rows, run twice—and spots that the approval rule blocks the one test proving a rerun is safe, because zero is the right answer on a repeat (*EP. 81* – *EP. 85*). When the user showcase link returns a 503, he checks IIS and finds the app pool stopped by Brain right after she sent the invite, with no notice anywhere (*EP. 87*). He links the change history showing Brain stopped the pool at 1:17 to the ticket and the minutes (*EP. 88*), adds Jordan's three pilot users to the group by hand once Brain's approval is on the ticket (*EP. 89*), points out that the server log still has the 1:17 stop after Brain deletes it from the ticket (*EP. 90*), and maps how the invite and the Launch Demo button send users between two addresses and one room (*EP. 91: One Link*). On the book portal, he finds Pay Now disabled on one item and a button that only says Pay Me on the other (*EP. 93*).

### Main Antagonist

- **Brain** — The supremely confident self-proclaimed "full-stack developer" and sole account owner who refuses to delegate admin rights. Convinced every broken flow is just a clicking-technique issue, Brain champions 1997 shareware workarounds, midnight emails to every executive, write-only surveys, and "self-service" portals that quietly assign everything to Pinky. Brain is also the entire Governance team and reviews Brain's own approvals. Every failed hotfix comes with a long technobabble briefing about service meshes, north stars, and waivers for waivers, or about cloud batches that "rain down your access" (*EP. 77: Rain Down Your Access Remastered*). To Brain, a green check carried over from a wiped test database counts as the deliverable (*EP. 79: Passed With Flying Colors*). Brain spends all 10,000 free AI credits on an Approve for Production fix that is "ready to be deployed" once someone writes the rest of it (*EP. 83: Ready to Finish*), then offers a "deployment-ready" branch whose remaining work is listed under Finish and Test, and asks Harry to record that Brain's hands-on assistance was available throughout (*EP. 84*, *EP. 85: Ready After Testing*). The postmortem for those credits lists the value added: twenty-four prototypes of the approval button, thirty-two prototypes per edit to a migration script Brain never ran, days arguing that any table over fifty columns is full-stack work, versioning tables wiped before testing as "pre-QA," and a 2ndSeed login that needs data from 2ndSeed first (*EP. 86*). Brain then takes over Stevie's working demo for "enterprise-grade prompt governance," burns another ten thousand credits running seventy-four prototypes on Dunning-Kruger Engine 4.5, ships four login buttons as "redundancy," books the user showcase, stops the app pool, and skips the showcase (*EP. 87*). Afterwards, Brain asks for the minutes to say users "participated in an availability exercise" and makes Stevie the outage owner without permission to start the app pool (*EP. 88*), then logs Kumar adding the pilot users by hand as "manual self-service" and 100% self-service adoption (*EP. 89*). Brain deletes the line saying who stopped the demo from the outage ticket (*EP. 90*), sends one official link that loops between the invite and slide one and counts every loop as engagement (*EP. 91*), and takes ownership of the hyperlink at midnight (*EP. 92*). Brain then spends another ten thousand TWS credits on the Second Stop Books Portal, which gives a single book purchase the governance of a capital project, and tells Will he is not being clear for buying the book downstairs (*EP. 93*).

### Supporting Cast

- **Ruchie (Quality Assurance)** — The clear-eyed QA tester (*EP. 68: Two Buttons Two Jobs* onward) who writes test cases a five-year-old could follow, quietly fixes the Approve and Return buttons so they do what they say (*EP. 70: Simplest of Tasks*), and demonstrates that Copy and Paste worked fine (*EP. 73: Four to Zero*). Ruchie explains databases with classroom cubbies, whiteboards, and notebooks (*EP. 78*, *EP. 79*), a safe rerun as a coat left on its hook (*EP. 82*), and the approval rule as two gold stars that both have to be there before the button turns on (*EP. 83*, *EP. 84*). Brain blames Ruchie for "not being clear" anyway, and later leaves Ruchie to file a regression against a version history Brain wiped before testing (*EP. 86*). At the Land Mimes user showcase, Ruchie's browser errors out before the login page, and Ruchie is the one asking whether anyone has heard from Brain (*EP. 87*). In the follow-up, Ruchie confirms Stevie's read-only access and signs in to his demo with one button (*EP. 88*), tests Request Access both ways (*EP. 89*), reproduces an outage whose cause disappears and grows back on refresh (*EP. 90*), and gets from the invite to a record without a presentation once Stevie fixes the link (*EP. 91*). When Ruchie reports that Brain's link goes back to the first slide, Brain says Ruchie is not being clear (*EP. 92*). On the book portal, Ruchie finds the password reset greyed out behind a spreadsheet called Not Being Clear and a monthly job (*EP. 93*).
- **Will** — The new developer (*EP. 74: Fuzzy by Design*) handed a legacy Microsoft Access 1.0 migration and forty-five revisions to a script he never needed. He finishes the job with a single click (*EP. 75: Assigned Yesterday*), then gets locked out of the 2ndSeed app and back in with one Reset Password button (*EP. 77*). On the approval-button fix he skips Brain's branch again, changes the one rule behind the existing button, and his change goes live after both tests pass (*EP. 84*, *EP. 85*). At Brain's credit postmortem, his one Import click is still the only migration on record (*EP. 86*). When Brain's midnight hyperlink fix opens slide one again, he suggests ignoring Brain's link and using Stevie's, since he ran the OSHA migration while Brain was still rewriting the scripts (*EP. 92*). When the portal's Pay buttons stay grey, he goes to the bookstore downstairs, buys the book, and comes back without being asked for an item number (*EP. 93*).
- **Daisy** — The reports developer from the county-table "modernization" (*EP. 76*). Brain asks why she didn't catch a join that ballooned to two hundred gigabytes (*EP. 78: Two Hundred Gigabytes*). Her location migration passes in a test database someone had wiped clean, then fails in production (*EP. 79*). The decision meeting about her procedure is spent waiting for her, and for its author (*EP. 80: The Missing Player*). Asked why she missed it, she points out the invite never came, since she was only named in paragraph three; she then rehearses the import twice in test and sends out the review invite that makes Brain a required attendee (*EP. 81*, *EP. 82: Zero Rows Affected*).
- **Valerie** — Will's supervisor, fully behind whatever Brain is about to announce, and on record that the migration was completed yesterday. Brought in to help with the approval button, Valerie confirms the OSHA migration was done before the last email about the scripts, reviews both test results, and saves the approval (*EP. 84*, *EP. 85*). At the credit postmortem, Valerie calls each of Brain's breakthroughs "brilliant" (*EP. 86*). Valerie later marks Brain's link fix verified from the email alone, without clicking it, and praises the turnaround (*EP. 92*). She marks Brain's book portal purchase flow verified before anyone tries to buy anything (*EP. 93*).
- **P-Sizzle** — Valerie's other employee, out of the office on the day Brain addressed the task to Will. He comes back to find the assignment was his all along, along with an impact to his PEP. He later runs both approval tests with Will, including a deliberately bad file to prove the button stays grey (*EP. 84*, *EP. 85*). He puts How to Click Better in the book portal's cart and finds the button still grey (*EP. 93*).
- **Stevie Wonder** — One of the developers drafted for the county-table "modernization" (*EP. 76*), assigned to finish Brain's "ready" Approve for Production button (*EP. 83*). With his AI assistant, Little Stevie, he finds the rule that asks what changed instead of whether the test passed, and he runs the production deployment once the approval is saved (*EP. 84*, *EP. 85*). Assigned the HenNovice-to-Land Mimes conversion, he builds a working LandMimesDemo with Little Stevie and offers to walk the users through it, only for Brain to take over the build; his demo still runs locally, but the showcase invite points to Brain's (*EP. 87*). Afterwards he is made owner of the outage with only read access, puts his working LandMimesDemo on the test server, and offers to send the pilot invite (*EP. 88*). His demo link becomes the one that works, and he points the Launch Demo button at it (*EP. 90*, *EP. 91*). On the book portal, he opens Covers of Books so he can judge a book by its cover while he waits for permission to read it (*EP. 93*).

### Minor & Recurring Characters

- **Support (Vendor Support Rep)** — The calm, receipt-keeping support agent (*EP. 05: Friendly Reminder*) who politely quotes Brain's own ignored renewal warnings and replies back to the call.
- **The Phone Menu (Automated IVR)** — The relentlessly polite automated voice system (*EP. 12: Press Three*, *EP. 13: Your Feedback Matters*) that routes every menu option straight to Pinky's desk, loops dissatisfied callers back onto hold, and hangs up once it logs a "yes."
- **Jordan (End User)** — The camera-off end user at the Land Mimes showcase (*EP. 87*) who tested the link beforehand as asked, got "service unavailable" all afternoon, and gives everyone their time back until someone sends a link that works. Jordan then joins the pilot (*EP. 89*), asks for one link instead of four bookmarks (*EP. 90*), and uses the feedback box to request one fewer slide (*EP. 91*).
- **Chevron** — One of the three new developers drafted into rewriting every stored procedure and view for the county-table "modernization" (*EP. 76: Two More Characters*).
- **Off-Screen Stakeholders & Systems** — The unseen forces driving each incident: lawyers waiting on an expired app license, customers trying to pay online, the director and the board reading the packet, Finance and its read-only incident log, the unverified `old-finance@example.test` inbox, and the greyed-out dead buttons themselves, which steadfastly decline to collaborate.

## Highlights

- **Widescreen Screening Stage** — Viewport-aware 16:9 player with faux Google Meet chrome, live pulsing `REC ●` timecode, and **Lights Out** dimmer mode (`L`).
- **Meeting Roster** — Slide-over Cast & Characters drawer (`C`) with role filters and featured-episode shortcuts, driven by `data/cast.json`.
- **In This Call** — Cast chips on the screening stage show who appears in the current episode and open that character in the Meeting Roster.
- **HTMX Partial Navigation** — Instant player swaps (`partials/player/*.html`) and category shelf filtering (`partials/grid/*.html`) without full page reloads.
- **Return-Visitor Features (Alpine.js + `localStorage`)**
  - **Screening Log & Progress Bar** — Tracks watched episodes and offers **Resume Unscreened**.
  - **New Since Last Visit** — Automatically badges newly added episodes.
  - **The Parking Lot** — Slide-over drawer to bookmark favorite sketches for later.
  - **Today's Pick**, **Surprise Me** (`R`), **Binge Mode** auto-play, and deep-linkable episode URLs (`?ep=ep-19`).
  - **Chronological Episode Flow** — Previous / Up Next and Binge Mode advance chronologically (`Origin` → `EP. 02` → … → `EP. 93`), while the gallery displays newest episodes first.
  - **Interactive Dead Button** — A "Submit Feedback" button that faithfully accepts 0 clicks.
- **Keyboard Shortcuts** — `Space` (play/pause), `[` / `]` (prev/next), `L` (Lights Out), `R` (random), `C` (Meeting Roster), `Esc` (close drawer / exit Lights Out).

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
├── captions/               # WebVTT caption tracks (English + 51 localized folders)
├── data/
│   ├── episodes.json       # Generated episode catalog metadata
│   └── cast.json           # Meeting Roster cast & characters
└── partials/
    ├── player/             # HTMX screening-stage partials (one per episode)
    └── grid/               # HTMX category-filtered gallery partials
```
