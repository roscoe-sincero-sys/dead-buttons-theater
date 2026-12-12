#!/usr/bin/env python3
"""
Dead Buttons Theater — Catalog & HTMX Partial Generator
Scans Assets/*.mp4, extracts 16:9 poster frames via ffmpeg, reads metadata via ffprobe,
and generates data/episodes.json plus HTMX HTML partials in partials/.

Run whenever new videos are added to Assets/:
    python scripts/sync_catalog.py
    python scripts/sync_catalog.py --force-posters
"""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "Assets"
POSTERS_DIR = ROOT / "posters"
CAPTIONS_DIR = ROOT / "captions"
DATA_DIR = ROOT / "data"
CAST_FILE = DATA_DIR / "cast.json"
PARTIALS_DIR = ROOT / "partials"
PLAYER_PARTIALS_DIR = PARTIALS_DIR / "player"
GRID_PARTIALS_DIR = PARTIALS_DIR / "grid"

CORE_CAST_IDS = ["pinky", "harry", "kumar", "brain"]

# Curated supporting & minor cast appearances by episode code
EPISODE_EXTRA_CAST: dict[str, list[str]] = {
    "05": ["support"],
    "12": ["phone-menu"],
    "13": ["phone-menu"],
    "74": ["will", "valerie", "p-sizzle"],
    "75": ["will", "valerie", "p-sizzle"],
    "76": ["daisy", "stevie-wonder", "chevron"],
    "77": ["will"],
    "78": ["daisy"],
    "79": ["daisy"],
    "80": ["daisy"],
    "81": ["daisy"],
    "82": ["daisy"],
    "83": ["stevie-wonder"],
    "84": ["will", "valerie", "p-sizzle", "stevie-wonder"],
    "85": ["will", "valerie", "p-sizzle", "stevie-wonder"],
    "86": ["will", "valerie"],
    "87": ["stevie-wonder", "jordan"],
    "88": ["stevie-wonder", "jordan"],
    "89": ["stevie-wonder", "jordan"],
    "90": ["stevie-wonder", "jordan"],
    "91": ["stevie-wonder", "jordan"],
    "92": ["will", "valerie"],
    "93": ["will", "valerie", "p-sizzle", "stevie-wonder"],
    "94": ["ruchie", "will", "valerie", "p-sizzle", "stevie-wonder", "daisy"],
    "95": ["will"],
    "96": ["will", "p-sizzle", "stevie-wonder", "saas-vendor"],
    "97": ["ruchie", "will", "stevie-wonder", "daisy", "valerie", "p-sizzle"],
}

AUTO_CAST_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("ruchie", re.compile(r"\bruchie\b", re.IGNORECASE)),
    ("daisy", re.compile(r"\bdaisy\b", re.IGNORECASE)),
    ("valerie", re.compile(r"\bvalerie\b", re.IGNORECASE)),
    ("p-sizzle", re.compile(r"\bp[- ]?sizzle\b", re.IGNORECASE)),
    ("stevie-wonder", re.compile(r"\bstevie\b", re.IGNORECASE)),
    ("jordan", re.compile(r"\bjordan\b", re.IGNORECASE)),
    ("chevron", re.compile(r"\bchevron\b", re.IGNORECASE)),
]

# Curated editorial metadata for known episodes (new videos get automatic defaults)
CURATED = {
    "01": {
        "category": "pilot",
        "room": "License recovery",
        "tagline": "The original illustrated sketch: rolling the system clock back to fix an expired app license.",
        "status": "Click better",
    },
    "02": {
        "category": "meetings",
        "room": "License review",
        "tagline": "A license review that invokes 1997 thirty-day shareware logic.",
        "status": "Clicks accepted: 0",
    },
    "03": {
        "category": "meetings",
        "room": "Alignment sync",
        "tagline": "Unanimous consensus, provided nobody checks what they voted for.",
        "status": "Motion carried",
    },
    "04": {
        "category": "meetings",
        "room": "Quarterly deck",
        "tagline": "Everyone has a note on the deck. Nobody has reached slide three.",
        "status": "Still on slide 2",
    },
    "05": {
        "category": "meetings",
        "room": "Follow-up thread",
        "tagline": "Circling back with warm regards and escalating urgency.",
        "status": "Per my last email",
    },
    "06": {
        "category": "releases",
        "room": "Bug triage",
        "tagline": "The oldest closing statement in software engineering.",
        "status": "Cannot reproduce",
    },
    "07": {
        "category": "releases",
        "room": "Form validation",
        "tagline": "One red asterisk with the power to halt an entire enterprise.",
        "status": "Field required*",
    },
    "08": {
        "category": "releases",
        "room": "Checkout review",
        "tagline": "A solemn request no user has ever honored.",
        "status": "Processing…",
    },
    "09": {
        "category": "meetings",
        "room": "Quick sidebar",
        "tagline": "Said while the red recording indicator is visibly blinking.",
        "status": "REC ● Active",
    },
    "10": {
        "category": "releases",
        "room": "Release readiness",
        "tagline": "Green across the board—just right before the last button change.",
        "status": "100% passing",
    },
    "11": {
        "category": "ops",
        "room": "Support portal",
        "tagline": "Empowering customers to reach the exact same dead end independently.",
        "status": "Ticket closed",
    },
    "12": {
        "category": "ops",
        "room": "Phone tree",
        "tagline": "Our menu options have recently changed. Please listen carefully.",
        "status": "Hold music active",
    },
    "13": {
        "category": "ops",
        "room": "Customer pulse",
        "tagline": "Submitted directly into a write-only database.",
        "status": "Thank you!",
    },
    "14": {
        "category": "releases",
        "room": "Mobile checkout",
        "tagline": "Frictionless QR payments, minus the payment.",
        "status": "QR expired",
    },
    "15": {
        "category": "ops",
        "room": "Incident bridge",
        "tagline": "All systems operational, according to the only system still up.",
        "status": "99.99% nominal",
    },
    "16": {
        "category": "ops",
        "room": "Change window",
        "tagline": "Unplanned outages, retroactively scheduled for your convenience.",
        "status": "Window extended",
    },
    "17": {
        "category": "meetings",
        "room": "Knowledge transfer",
        "tagline": "A smooth transition where every critical detail stays in someone's head.",
        "status": "See wiki (404)",
    },
    "18": {
        "category": "releases",
        "room": "Post-mortem",
        "tagline": "Nothing was touched between Friday afternoon and Monday's incident.",
        "status": "Diff: 0 files",
    },
    "19": {
        "category": "meetings",
        "room": "Network test",
        "tagline": "Where great questions go to await a follow-up that never arrives.",
        "status": "Tabled indefinitely",
    },
    "20": {
        "category": "ops",
        "room": "Sign-in audit",
        "tagline": "100% successful sign-ins—as long as 'Include Failed Attempts' stays locked.",
        "status": "100% success*",
    },
    "21": {
        "category": "releases",
        "room": "Customer account",
        "tagline": "Customers can pay online—right after they enter their employee number.",
        "status": "Staff required",
    },
    "22": {
        "category": "ops",
        "room": "Overdue notices",
        "tagline": "The 2:00 AM overdue-notice job already ran while payments were unavailable.",
        "status": "Sent at 2:00 AM",
    },
    "23": {
        "category": "ops",
        "room": "Backup review",
        "tagline": "Monday's clean backup is one click away—behind an approval lock.",
        "status": "Approval required",
    },
    "24": {
        "category": "meetings",
        "room": "Tuesday payments",
        "tagline": "A read-only payments export with 800 columns, starting with 'Exported By'.",
        "status": "Cols 1–4 of 800",
    },
    "25": {
        "category": "releases",
        "room": "Deployment target",
        "tagline": "Choose your production server carefully: prod1, prodl, or prodI.",
        "status": "prod1 / prodl / prodI",
    },
    "26": {
        "category": "releases",
        "room": "Password reset",
        "tagline": "A test password reset where sixteen characters is one character too many.",
        "status": "Max 15 chars",
    },
    "27": {
        "category": "meetings",
        "room": "Daily standup",
        "tagline": "A quick fifteen-minute standup where nobody remembered to tell support.",
        "status": "Daily standup",
    },
    "28": {
        "category": "ops",
        "room": "License renewal",
        "tagline": "The activation key went to old-finance@example.test—verify it to change it.",
        "status": "Verify old inbox",
    },
    "29": {
        "category": "ops",
        "room": "Certificate renewal",
        "tagline": "Same 'Your connection is not private' warning. Brand-new timestamp.",
        "status": "Cert expired",
    },
    "30": {
        "category": "ops",
        "room": "License tracker",
        "tagline": "The thirty-day trial for the license expiration tracker just expired.",
        "status": "Trial expired",
    },
    "31": {
        "category": "releases",
        "room": "Customer payment test",
        "tagline": "License active: 1 seat total, 0 seats available.",
        "status": "0 seats left",
    },
    "32": {
        "category": "releases",
        "room": "Mail delivery test",
        "tagline": "Testing customer email delivery on a form restricted to staff addresses only.",
        "status": "Staff only",
    },
    "33": {
        "category": "releases",
        "room": "Payment demo captions",
        "tagline": "A new caption track lands right on top of the one baked into the picture.",
        "status": "Both English",
    },
    "34": {
        "category": "releases",
        "room": "Keyboard accessibility test",
        "tagline": "Keyboard navigation passes: every active control visited twice. Pay Now was never one of them.",
        "status": "On my tab",
    },
    "35": {
        "category": "ops",
        "room": "Test scheduler",
        "tagline": "A seven-minute payment test scheduled every five minutes, then every minute to catch up.",
        "status": "Seventh in line",
    },
    "36": {
        "category": "meetings",
        "room": "Screen share",
        "tagline": "Brain takes remote control of a view-only screen share. By voice.",
        "status": "View only",
    },
    "37": {
        "category": "releases",
        "room": "Invoice reminder",
        "tagline": "The direct link to the invoice survives sign-in and arrives at Home.",
        "status": "Return to sender",
    },
    "38": {
        "category": "releases",
        "room": "Parcel map",
        "tagline": "Every zoom toward the parcel number lands on a sign-in box.",
        "status": "Approximate",
    },
    "39": {
        "category": "ops",
        "room": "Server reboot",
        "tagline": "Two successful reboots, one database service that stayed stopped.",
        "status": "Available for reboots",
    },
    "40": {
        "category": "ops",
        "room": "Incident close-out",
        "tagline": "The fix is permanent until the next scheduled restart, so the fix meeting repeats every Monday.",
        "status": "Every Monday",
    },
    "41": {
        "category": "meetings",
        "room": "Monday follow-up",
        "tagline": "The only person who can change the policy declines the meeting to protect her focus time.",
        "status": "Declined",
    },
    "42": {
        "category": "ops",
        "room": "Access request",
        "tagline": "The requester and the approver are now the same person, so Approve is grey. The controls are working.",
        "status": "Working as designed",
    },
    "43": {
        "category": "ops",
        "room": "Policy console",
        "tagline": "Eight days since the first outage. Thirty-eight seconds since Brain shared her screen.",
        "status": "38 seconds",
    },
    "44": {
        "category": "meetings",
        "room": "Recovery review",
        "tagline": "A week without an outage leaves the trend chart one point short.",
        "status": "Drill in production",
    },
    "45": {
        "category": "releases",
        "room": "Change request",
        "tagline": "The change form asks what a production drill will cost customers. The drill moves to staging, and so does the chart.",
        "status": "Moved to staging",
    },
    "46": {
        "category": "releases",
        "room": "Staging drill",
        "tagline": "Making staging match production breaks it exactly the way production broke.",
        "status": "That was setup",
    },
    "47": {
        "category": "meetings",
        "room": "Weekly report",
        "tagline": "No outage means no recovery time, so the chart gets a zero and a footnote that only shows on hover.",
        "status": "Zero seconds",
    },
    "48": {
        "category": "meetings",
        "room": "Runbook request",
        "tagline": "The procedure behind a zero-second recovery: put a zero in an empty cell.",
        "status": "Blank template",
    },
    "49": {
        "category": "meetings",
        "room": "Department dashboard",
        "tagline": "Finance is the only department that missed the target, because it is the only one that reported.",
        "status": "Please resubmit",
    },
    "50": {
        "category": "meetings",
        "room": "Export settings",
        "tagline": "Every department is at zero. Include source records stays grey.",
        "status": "No exceptions",
    },
    "51": {
        "category": "meetings",
        "room": "Incident log",
        "tagline": "The director has Finance's log with a six-minute recovery. It is read only, and the dashboard has already been printed.",
        "status": "Read only",
    },
    "52": {
        "category": "meetings",
        "room": "Board packet",
        "tagline": "The correction replaces page two and refers to a corrected summary that goes out next month.",
        "status": "See next month",
    },
    "53": {
        "category": "meetings",
        "room": "Correction date",
        "tagline": "Last month is locked, so the outage is dated the day the board found out. Time to resolution: zero.",
        "status": "Date discovered",
    },
    "54": {
        "category": "ops",
        "room": "Incident ticket",
        "tagline": "The dashboard opened the ticket, but the owner has to be a person. Pinky resolves the required field.",
        "status": "Resolved by Pinky",
    },
    "55": {
        "category": "ops",
        "room": "On-call roster",
        "tagline": "Pinky becomes recovery lead and backup contact, so an unanswered page escalates to Pinky.",
        "status": "Both roles covered",
    },
    "56": {
        "category": "ops",
        "room": "Payment outage",
        "tagline": "Payments go down at 5:01. The approver mutes notifications after five but takes a quick-question invite.",
        "status": "Tomorrow's agenda",
    },
    "57": {
        "category": "ops",
        "room": "Restart approval",
        "tagline": "The recovery job fixed payments at 5:18 with no one's approval, so the restart gets approved after the fact.",
        "status": "Approved retroactively",
    },
    "58": {
        "category": "meetings",
        "room": "Recurring invite",
        "tagline": "The meeting has to come before the next outage, so it repeats every day at 4:55.",
        "status": "Repeats daily",
    },
    "59": {
        "category": "meetings",
        "room": "Approval meeting",
        "tagline": "There's no incident number until 5:01, and by then the approver has left the call.",
        "status": "Quorum lost",
    },
    "60": {
        "category": "ops",
        "room": "Access request",
        "tagline": "Pinky gets restart access for one minute and spends it on four pages of conditions.",
        "status": "Access expired",
    },
    "61": {
        "category": "releases",
        "room": "Restart checklist",
        "tagline": "The checklist wants before and after screenshots. The same one goes in twice.",
        "status": "Zero elapsed",
    },
    "62": {
        "category": "releases",
        "room": "Verification box",
        "tagline": "The log shows no restart, but the verifier only confirms that two attachments arrived.",
        "status": "Independently verified",
    },
    "63": {
        "category": "ops",
        "room": "Correction ticket",
        "tagline": "The correction is closed as a duplicate of the record it corrects, and the dashboard counts it as closed.",
        "status": "Marked duplicate",
    },
    "64": {
        "category": "meetings",
        "room": "Appeal form",
        "tagline": "The appeal form needs an unsuccessful ticket, and the duplicate closure counts as a success.",
        "status": "No eligible complaints",
    },
    "65": {
        "category": "meetings",
        "room": "Draft minutes",
        "tagline": "The objection goes in the draft, which the board can't see, and the approved minutes leave it out.",
        "status": "Approved as written",
    },
    "66": {
        "category": "meetings",
        "room": "Minutes approval",
        "tagline": "The approver redacts her own name, then routes the review of her approval to herself.",
        "status": "Governance review pending",
    },
    "67": {
        "category": "releases",
        "room": "Approval screen",
        "tagline": "The rewritten process has the same two buttons. Neither one does anything, and it ships as ready.",
        "status": "Ready for rollout",
    },
    "68": {
        "category": "releases",
        "room": "QA review",
        "tagline": "QA writes down what each button should do: approve, or send it back to Harry.",
        "status": "Hotfix requested",
    },
    "69": {
        "category": "releases",
        "room": "Midnight hotfix",
        "tagline": "The hotfix announced to every executive didn't work, and forty lines of jargon later it's Ruchie's fault.",
        "status": "Not being clear",
    },
    "70": {
        "category": "releases",
        "room": "Button review",
        "tagline": "Ruchie makes both buttons do what they say, and Brain explains the serverless quorum that's supposed to be behind them.",
        "status": "Simplest of tasks",
    },
    "71": {
        "category": "ops",
        "room": "File Explorer policy",
        "tagline": "Copy and Paste is disabled, because training creates curiosity and curiosity is how data leaves the building.",
        "status": "Copy disabled",
    },
    "72": {
        "category": "releases",
        "room": "Duplication request",
        "tagline": "Initiate Duplication Request goes straight to production, and Submit for Placement Review stays grey.",
        "status": "No paste",
    },
    "73": {
        "category": "meetings",
        "room": "User poll",
        "tagline": "The old way copies the file. The new way opens a Jira ticket and assigns it to Pinky.",
        "status": "Four to zero",
    },
    "74": {
        "category": "meetings",
        "room": "Migration kickoff",
        "tagline": "Will gets two days to move OSHA data out of Access 1.0, and forty-five revisions before he writes a line.",
        "status": "Fuzzy by design",
    },
    "75": {
        "category": "meetings",
        "room": "Task assignment",
        "tagline": "Brain assigned the migration to Will by email, so P-Sizzle is told it was his.",
        "status": "Assigned yesterday",
    },
    "76": {
        "category": "ops",
        "room": "County table",
        "tagline": "The three-character key runs out of room, so the county code gets split across two fields and copied into a third.",
        "status": "Two more characters",
    },
    "77": {
        "category": "ops",
        "room": "Password reset",
        "tagline": "Ruchie walks Will through the Reset Password button while Brain prescribes a cloud batch that rains down access.",
        "status": "Still in the forecast",
    },
    "78": {
        "category": "ops",
        "room": "County work table",
        "tagline": "A join on county number alone turns a few thousand rows into two hundred gigabytes, and Daisy is asked why she missed it.",
        "status": "Two hundred gigabytes",
    },
    "79": {
        "category": "releases",
        "room": "Location migration",
        "tagline": "Daisy's procedure passes in a wiped test database, then hits a primary key violation in production.",
        "status": "Green check carried forward",
    },
    "80": {
        "category": "meetings",
        "room": "Decision meeting",
        "tagline": "Four people read Brain's meeting invite for fifty-five minutes while waiting for its author to join.",
        "status": "Firm deadline",
    },
    "81": {
        "category": "meetings",
        "room": "Location migration review",
        "tagline": "Daisy was named in paragraph three of the meeting email, so the decision on the duplicate location was deferred along with everything except lunch.",
        "status": "Actual test pending",
    },
    "82": {
        "category": "releases",
        "room": "Production approval",
        "tagline": "The rerun changes zero rows, which proves it is safe, and Approve for Production stays grey for exactly that reason.",
        "status": "Nothing broke",
    },
    "83": {
        "category": "releases",
        "room": "Approval hotfix",
        "tagline": "Brain spends 10,000 AI credits on a button that is ready to deploy, and Stevie Wonder is asked to write the rest of it.",
        "status": "Ready to be finished",
    },
    "84": {
        "category": "meetings",
        "room": "Change review",
        "tagline": "Valerie and Will join, Ruchie explains the two checks, and Brain's deployment-ready branch stays where it is.",
        "status": "Help in the appendix",
    },
    "85": {
        "category": "releases",
        "room": "Release handoff",
        "tagline": "Will's one-rule fix passes the good file twice, blocks the bad one, and goes live without Brain's branch.",
        "status": "No rollback plan",
    },
    "86": {
        "category": "meetings",
        "room": "Credit usage postmortem",
        "tagline": "Brain walks through ten thousand spent credits: twenty-four approval buttons, a fifty-column full-stack rule, and a login that needs itself to log in.",
        "status": "Balance: zero",
    },
    "87": {
        "category": "releases",
        "room": "Land Mimes user showcase",
        "tagline": "Brain takes over Stevie's working demo, spends ten thousand credits on four login buttons, then stops the app pool before her own showcase.",
        "status": "503 Service Unavailable",
    },
    "88": {
        "category": "ops",
        "room": "Showcase follow-up",
        "tagline": "Brain renames the failed showcase an availability exercise and makes Stevie own an outage he only has read access to fix.",
        "status": "Start app pool: locked",
    },
    "89": {
        "category": "releases",
        "room": "Pilot enrollment",
        "tagline": "The self-service Request Access button only lights up for people already in the pilot, so Kumar adds the three users by hand.",
        "status": "Request Access greyed out",
    },
    "90": {
        "category": "meetings",
        "room": "Progress review",
        "tagline": "Brain edits the app-pool stop out of the outage ticket, and the ticket history puts it right back.",
        "status": "Cause: —",
    },
    "91": {
        "category": "releases",
        "room": "The official link",
        "tagline": "Brain's one official link opens a presentation whose Launch Demo button opens the presentation again.",
        "status": "Launch clicks: 6",
    },
    "92": {
        "category": "releases",
        "room": "Pilot link review",
        "tagline": "Brain takes over the hyperlink at midnight, Valerie verifies it without clicking, and Pinky is told to click better.",
        "status": "Verified (0 clicks)",
    },
    "93": {
        "category": "releases",
        "room": "Launch review",
        "tagline": "Brain spends another ten thousand credits on a bookstore portal that Valerie verifies before anyone buys anything, and Will gets his book from the shop downstairs.",
        "status": "Portal purchases: 0",
    },
    "94": {
        "category": "meetings",
        "room": "Daily stand-up",
        "tagline": "Brain is out of office for the 8 A.M. stand-up, calls her own at 3:52 to an empty room, and reports that there is no update.",
        "status": "Meetings held: 2",
    },
    "95": {
        "category": "releases",
        "room": "County update",
        "tagline": "Brain unveils the County Modernization Initiative, Pinky spends four hours on two dead buttons, and Ruchie shows what they were supposed to do.",
        "status": "Counties picked: 0",
    },
    "96": {
        "category": "ops",
        "room": "Server migration",
        "tagline": "Brain brings in the Spreadsheet as a Service vendor to ask why four folders were never copied, while the copies sit on screen.",
        "status": "Copied (84 of 84 files)",
    },
    "97": {
        "title": "It's a Wonderful Management",
        "category": "meetings",
        "room": "Christmas Eve meeting",
        "tagline": "Three ghosts show Brain her team finishing Land Mimes the moment she leaves, and she wakes on Christmas morning resolved to put everyone on a performance plan.",
        "status": "Everyone on a PIP",
    },
    "pilot": {
        "category": "pilot",
        "room": "License recovery",
        "tagline": "The original animated sketch: rolling the system clock back thirty days.",
        "status": "Clock rolled back",
    },
}

CATEGORY_LABELS = {
    "all": "All Incidents",
    "meetings": "Meetings & Politics",
    "releases": "Releases & QA",
    "ops": "Ops & Outages",
    "pilot": "Origin Sketch",
}

# Ordered list of (BCP-47 srclang, display label) for WebVTT closed caption tracks.
# English ("en") lives at captions/{slug}.vtt; all other languages live at captions/{code}/{slug}.vtt.
CAPTION_LANGUAGES: list[tuple[str, str]] = [
    ("en", "English"),
    ("hi", "Hindi (Devanagari)"),
    ("hi-Latn", "Hindi (Roman)"),
    ("ceb", "Cebuano (Binisaya)"),
    ("nb", "Norsk (bokmål)"),
    ("nn", "Norsk (nynorsk)"),
    ("de", "Deutsch"),
    ("es", "Español"),
    ("pl", "Polski"),
    ("nl", "Nederlands"),
    ("ru", "Русский"),
    ("yue-Hant", "粵語（繁體）"),
    ("zh-Hans", "普通话（简体）"),
    ("te", "తెలుగు"),
    ("ta", "தமிழ்"),
    ("ja", "日本語"),
    ("ko", "한국어"),
    ("th", "ไทย"),
    ("ms", "Bahasa Melayu"),
    ("en-SG", "English (Singapore)"),
    ("gd", "Gàidhlig"),
    ("fr", "Français"),
    ("it", "Italiano"),
    ("en-GB-scotland", "English (Scotland)"),
    ("en-IE", "English (Ireland)"),
    ("ga", "Gaeilge"),
    ("sco", "Scots"),
    ("mi", "Te Reo Māori"),
    ("en-NZ", "English (New Zealand)"),
    ("en-AU", "English (Australia)"),
    ("bn", "বাংলা"),
    ("mr", "मराठी"),
    ("gu", "ગુજરાતી"),
    ("sk", "Slovenčina"),
    ("ro", "Română"),
    ("el", "Ελληνικά"),
    ("tr", "Türkçe"),
    ("ar", "العربية"),
    ("fa", "فارسی"),
    ("en-ZA", "English (South Africa)"),
    ("af", "Afrikaans"),
    ("arz", "عربي مصري"),
    ("en-NG", "English (Nigeria)"),
    ("pcm", "Nigerian Pidgin"),
    ("sw", "Kiswahili"),
    ("en-KE", "English (Kenya)"),
    ("am", "አማርኛ"),
    ("so", "Soomaali"),
    ("he", "עברית"),
    ("fi", "Suomi"),
    ("sv-FI", "Svenska (Finland)"),
    ("uk", "Українська"),
]


def probe_video(path: Path) -> tuple[float, int, int]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height",
        "-show_entries",
        "format=duration",
        "-of",
        "json",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(res.stdout)
    stream = data["streams"][0]
    duration = float(data["format"]["duration"])
    return duration, int(stream["width"]), int(stream["height"])


def format_duration(seconds: float) -> str:
    total = max(0, int(round(seconds)))
    m, s = divmod(total, 60)
    return f"{m}:{s:02d}"


def extract_poster(video_path: Path, poster_path: Path, duration: float, force: bool) -> None:
    if poster_path.exists() and not force:
        return
    # Pick a representative frame ~28% into the clip (clear illustrated characters + gag)
    ts = min(max(duration * 0.28, 6.0), max(duration - 4.0, 2.0))
    cmd = [
        "ffmpeg",
        "-y",
        "-v",
        "error",
        "-ss",
        f"{ts:.2f}",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        "-vf",
        "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2:color=#162221",
        "-q:v",
        "3",
        str(poster_path),
    ]
    subprocess.run(cmd, check=True)


def ffmpeg_escape_path(path: Path) -> str:
    return path.resolve().as_posix().replace(":", r"\:").replace("'", r"\'")


def parse_timestamp_ms(ts: str) -> int:
    h, m, rest = ts.split(":")
    s, ms = rest.replace(",", ".").split(".")
    return ((int(h) * 3600 + int(m) * 60 + int(s)) * 1000) + int(ms)


def format_vtt_timestamp(ms: int) -> str:
    ms = max(0, ms)
    s, rem_ms = divmod(ms, 1000)
    m, rem_s = divmod(s, 60)
    h, rem_m = divmod(m, 60)
    return f"{h:02d}:{rem_m:02d}:{rem_s:02d}.{rem_ms:03d}"


def srt_to_vtt(srt_text: str) -> str:
    blocks = re.split(r"\r?\n\r?\n+", srt_text.strip())
    cues: list[str] = []
    prev_end_ms = 0

    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if len(lines) < 2:
            continue
        ts_idx = 1 if "-->" in lines[1] else (0 if "-->" in lines[0] else -1)
        if ts_idx < 0:
            continue
        m = re.match(
            r"(\d{2}:\d{2}:\d{2}[,.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,.]\d{3})",
            lines[ts_idx],
        )
        if not m:
            continue
        text_lines = [ln for ln in lines[ts_idx + 1 :] if ln]
        if not text_lines:
            continue
        start_ms = max(parse_timestamp_ms(m.group(1)), prev_end_ms)
        end_ms = max(parse_timestamp_ms(m.group(2)), start_ms + 200)
        prev_end_ms = end_ms
        cues.append(
            f"{format_vtt_timestamp(start_ms)} --> {format_vtt_timestamp(end_ms)}\n"
            + "\n".join(text_lines)
        )

    return "WEBVTT\n\n" + "\n\n".join(cues) + "\n"


def generate_captions(
    video_path: Path, vtt_path: Path, model_path: Path, force: bool
) -> None:
    if vtt_path.exists() and not force:
        return
    with tempfile.TemporaryDirectory() as tmpdir:
        srt_path = Path(tmpdir) / f"{vtt_path.stem}.srt"
        af = (
            f"whisper=model='{ffmpeg_escape_path(model_path)}'"
            f":language=en:format=srt:queue=30"
            f":destination='{ffmpeg_escape_path(srt_path)}'"
        )
        cmd = [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vn",
            "-af",
            af,
            "-f",
            "null",
            "-",
        ]
        subprocess.run(cmd, check=True)
        srt_text = srt_path.read_text(encoding="utf-8", errors="replace") if srt_path.exists() else ""
        vtt_path.write_text(srt_to_vtt(srt_text), encoding="utf-8")


def collect_caption_tracks(slug: str) -> list[dict[str, str]]:
    tracks: list[dict[str, str]] = []
    for code, label in CAPTION_LANGUAGES:
        rel = f"captions/{slug}.vtt" if code == "en" else f"captions/{code}/{slug}.vtt"
        if (ROOT / rel).exists():
            tracks.append({"lang": code, "label": label, "src": rel})
    return tracks


def load_cast_roster() -> tuple[list[str], dict[str, dict]]:
    if not CAST_FILE.exists():
        return [], {}
    data = json.loads(CAST_FILE.read_text(encoding="utf-8"))
    cast_list = data.get("cast", [])
    order = [person["id"] for person in cast_list if "id" in person]
    by_id = {person["id"]: person for person in cast_list if "id" in person}
    return order, by_id


def resolve_episode_cast(
    code: str,
    num: int,
    slug: str,
    tagline: str,
    cast_order: list[str],
    cast_by_id: dict[str, dict],
) -> list[str]:
    present: set[str] = set(CORE_CAST_IDS)
    if num >= 68:
        present.add("ruchie")
    present.update(EPISODE_EXTRA_CAST.get(code, []))

    # Auto-detect named characters in tagline and English captions for future episodes
    searchable = tagline
    vtt_path = CAPTIONS_DIR / f"{slug}.vtt"
    if vtt_path.exists():
        searchable += "\n" + vtt_path.read_text(encoding="utf-8", errors="ignore")
    for cast_id, pattern in AUTO_CAST_PATTERNS:
        if pattern.search(searchable):
            present.add(cast_id)

    if cast_order:
        return [cid for cid in cast_order if cid in present and cid in cast_by_id]
    return sorted(present)


def parse_episode(path: Path, cast_order: list[str], cast_by_id: dict[str, dict]) -> dict:
    stem = path.stem
    m = re.match(r"^Dead_Buttons_(\d+)_(.+)$", stem, re.IGNORECASE)
    if m:
        num = int(m.group(1))
        code = f"{num:02d}"
        raw_title = m.group(2).replace("_", " ").strip()
        slug = f"ep-{code}"
        is_pilot = False
    else:
        num = 0
        code = "pilot"
        raw_title = re.sub(r"^Dead_Buttons_", "", stem, flags=re.IGNORECASE).replace("_", " ").strip()
        slug = "pilot-debugging-theater"
        is_pilot = True

    meta = CURATED.get(
        code,
        {
            "category": "meetings",
            "room": "Incident review",
            "tagline": "Another completely preventable workplace triumph.",
            "status": "Under investigation",
        },
    )

    duration, width, height = probe_video(path)
    poster_rel = f"posters/{slug}.jpg"
    captions_rel = f"captions/{slug}.vtt"
    caption_tracks = collect_caption_tracks(slug)
    video_rel = f"Assets/{path.name}"
    cast_ids = resolve_episode_cast(code, num, slug, meta["tagline"], cast_order, cast_by_id)

    return {
        "id": slug,
        "code": code,
        "number": num,
        "isPilot": is_pilot,
        "badge": "ORIGIN" if is_pilot else f"EP. {code}",
        "title": meta.get("title", raw_title),
        "room": meta["room"],
        "tagline": meta["tagline"],
        "status": meta["status"],
        "category": meta["category"],
        "categoryLabel": CATEGORY_LABELS.get(meta["category"], "Incident"),
        "cast": cast_ids,
        "durationSeconds": round(duration, 2),
        "duration": format_duration(duration),
        "resolution": f"{width}×{height}",
        "video": video_rel,
        "poster": poster_rel,
        "captions": captions_rel if (ROOT / captions_rel).exists() else None,
        "captionTracks": caption_tracks,
        "sizeMB": round(path.stat().st_size / (1024 * 1024), 1),
    }


def render_player_partial(
    ep: dict,
    prev_ep: dict | None,
    next_ep: dict | None,
    cast_by_id: dict[str, dict],
) -> str:
    e_id = html.escape(ep["id"])
    e_title = html.escape(ep["title"])
    e_badge = html.escape(ep["badge"])
    e_room = html.escape(ep["room"])
    e_tagline = html.escape(ep["tagline"])
    e_status = html.escape(ep["status"])
    e_cat = html.escape(ep["categoryLabel"])
    e_video = html.escape(ep["video"])
    e_poster = html.escape(ep["poster"])
    e_dur = html.escape(ep["duration"])
    e_res = html.escape(ep["resolution"])

    tracks = ep.get("captionTracks") or []
    captions_track = "".join(
        f'\n      <track kind="captions" src="{html.escape(t["src"])}" srclang="{html.escape(t["lang"])}" label="{html.escape(t["label"])}" />'
        for t in tracks
    )

    cast_chips = []
    for cast_id in ep.get("cast") or []:
        person = cast_by_id.get(cast_id)
        if not person:
            continue
        c_id = html.escape(person["id"])
        c_name = html.escape(person["name"])
        c_role = html.escape(person.get("roleGroup", "minor"))
        c_role_label = html.escape(person.get("roleLabel", ""))
        c_title = html.escape(person.get("title", ""))
        tooltip = f"{c_name} — {c_role_label} · {c_title}" if c_title else f"{c_name} — {c_role_label}"
        cast_chips.append(
            f"""        <button
          type="button"
          class="stage-cast-chip"
          data-role="{c_role}"
          @click="focusCastMember('{c_id}')"
          title="{tooltip}"
        >
          <span class="stage-cast-dot" aria-hidden="true"></span>
          <span>{c_name}</span>
        </button>"""
        )

    cast_row_html = ""
    if cast_chips:
        cast_row_html = (
            '\n      <div class="stage-cast-row" aria-label="In this call">\n'
            '        <span class="stage-cast-label">In this call</span>\n'
            + "\n".join(cast_chips)
            + "\n      </div>"
        )

    prev_btn = ""
    if prev_ep:
        prev_btn = f"""
        <button
          type="button"
          class="stage-nav-btn"
          hx-get="partials/player/{html.escape(prev_ep['id'])}.html"
          hx-target="#screening-stage"
          hx-swap="innerHTML transition:true"
          @click="selectEpisode('{html.escape(prev_ep['id'])}')"
          title="Previous: {html.escape(prev_ep['title'])} (Shortcut: [)"
        >
          <span class="nav-arrow" aria-hidden="true">←</span>
          <span class="nav-meta">
            <small>Previous</small>
            <strong>{html.escape(prev_ep['badge'])} · {html.escape(prev_ep['title'])}</strong>
          </span>
        </button>"""
    else:
        prev_btn = '<div class="stage-nav-spacer"></div>'

    next_btn = ""
    if next_ep:
        next_btn = f"""
        <button
          type="button"
          class="stage-nav-btn stage-nav-next"
          hx-get="partials/player/{html.escape(next_ep['id'])}.html"
          hx-target="#screening-stage"
          hx-swap="innerHTML transition:true"
          @click="selectEpisode('{html.escape(next_ep['id'])}')"
          title="Next: {html.escape(next_ep['title'])} (Shortcut: ])"
        >
          <span class="nav-meta">
            <small>Up Next</small>
            <strong>{html.escape(next_ep['badge'])} · {html.escape(next_ep['title'])}</strong>
          </span>
          <span class="nav-arrow" aria-hidden="true">→</span>
        </button>"""
    else:
        next_btn = '<div class="stage-nav-spacer"></div>'

    return f"""<!-- HTMX Partial: Screening Stage for {e_id} -->
<article
  class="theater-frame"
  data-episode-id="{e_id}"
  x-init="onStageLoaded('{e_id}')"
>
  <div class="meet-chrome-bar">
    <div class="meet-chrome-left">
      <span class="meet-cam-icon" aria-hidden="true">
        <svg viewBox="0 0 24 16" width="18" height="12" fill="none">
          <rect x="1" y="1" width="14" height="14" rx="2.5" fill="currentColor"/>
          <path d="M16 5.5L22.5 2v12L16 10.5V5.5Z" fill="currentColor"/>
        </svg>
      </span>
      <span class="meet-brand">Dead Buttons Theater</span>
      <span class="meet-divider" aria-hidden="true">|</span>
      <span class="meet-room">{e_room}</span>
    </div>
    <div class="meet-chrome-right">
      <span class="rec-indicator" :class="{{ 'is-playing': isPlaying }}">
        <span class="rec-dot"></span>
        <span class="rec-label">REC</span>
        <span class="rec-clock" x-text="currentTimeFormatted">00:00</span>
      </span>
      <span class="res-pill">{e_res}</span>
      <button
        type="button"
        class="chrome-btn"
        :class="{{ 'is-active': lightsOut }}"
        :aria-pressed="lightsOut ? 'true' : 'false'"
        @click="lightsOut = !lightsOut"
        title="Toggle Lights Out mode (L)"
      >
        <span aria-hidden="true" x-text="lightsOut ? '☀' : '◐'">◐</span>
        <span x-text="lightsOut ? 'Lights On' : 'Lights Out'">Lights Out</span>
      </button>
    </div>
  </div>

  <div class="video-viewport">
    <video
      id="main-player"
      class="widescreen-video"
      controls
      playsinline
      preload="metadata"
      poster="{e_poster}"
      @play="isPlaying = true"
      @pause="isPlaying = false"
      @timeupdate="onTimeUpdate($event)"
      @ended="onVideoEnded('{e_id}')"
    >
      <source src="{e_video}" type="video/mp4" />{captions_track}
      Your browser does not support HTML5 video.
    </video>
  </div>

  <div class="stage-caption-panel">
    <div class="stage-caption-main">
      <div class="stage-badges">
        <span class="badge-ep">{e_badge}</span>
        <span class="badge-cat">{e_cat}</span>
        <span class="badge-status">{e_status}</span>
        <span class="badge-watched" x-show="isWatched('{e_id}')" x-cloak>✓ Screened</span>
      </div>
      <h2 class="stage-title">{e_title}</h2>
      <p class="stage-tagline">{e_tagline}</p>{cast_row_html}
    </div>

    <div class="stage-actions">
      <button
        type="button"
        class="action-pill"
        :class="{{ 'is-saved': isSaved('{e_id}') }}"
        :aria-pressed="isSaved('{e_id}') ? 'true' : 'false'"
        @click="toggleSaved('{e_id}')"
      >
        <span aria-hidden="true" x-text="isSaved('{e_id}') ? '★' : '☆'">☆</span>
        <span x-text="isSaved('{e_id}') ? 'In Parking Lot' : 'Parking Lot'">Parking Lot</span>
      </button>

      <button
        type="button"
        class="action-pill"
        @click="copyShareLink('{e_id}')"
      >
        <span aria-hidden="true">↗</span>
        <span x-text="copiedId === '{e_id}' ? 'Link Copied!' : 'Share Incident'">Share Incident</span>
      </button>

      <button
        type="button"
        class="action-pill"
        :class="{{ 'is-active': autoPlayNext }}"
        :aria-pressed="autoPlayNext ? 'true' : 'false'"
        @click="toggleAutoPlay()"
        title="Automatically play the next episode when this one finishes"
      >
        <span aria-hidden="true">⟳</span>
        <span x-text="autoPlayNext ? 'Binge: ON' : 'Binge: OFF'">Binge: ON</span>
      </button>

      <span class="duration-chip">{e_dur}</span>
    </div>
  </div>

  <div class="stage-nav-bar">
    {prev_btn}
    {next_btn}
  </div>
</article>
"""


def render_card(ep: dict) -> str:
    e_id = html.escape(ep["id"])
    e_title = html.escape(ep["title"])
    e_badge = html.escape(ep["badge"])
    e_room = html.escape(ep["room"])
    e_tagline = html.escape(ep["tagline"])
    e_poster = html.escape(ep["poster"])
    e_dur = html.escape(ep["duration"])
    e_cat = html.escape(ep["categoryLabel"])
    num = ep["number"]

    return f"""  <article
    class="episode-card"
    data-ep-id="{e_id}"
    data-ep-num="{num}"
    data-title="{e_title.lower()}"
    data-room="{e_room.lower()}"
    data-tagline="{e_tagline.lower()}"
    :class="{{
      'is-current': currentId === '{e_id}',
      'is-watched': isWatched('{e_id}')
    }}"
    x-show="matchesFilters('{e_id}', `{e_title.lower()}`, `{e_room.lower()}`, `{e_tagline.lower()}`)"
  >
    <div class="poster-wrap">
      <button
        type="button"
        class="card-poster-btn"
        hx-get="partials/player/{e_id}.html"
        hx-target="#screening-stage"
        hx-swap="innerHTML transition:true"
        @click="selectEpisode('{e_id}', true)"
        aria-label="Play {e_badge}: {e_title} ({e_dur})"
      >
        <img
          src="{e_poster}"
          alt=""
          loading="lazy"
          decoding="async"
          width="960"
          height="540"
        />
        <span class="poster-scrim" aria-hidden="true"></span>
        <span class="card-play-orb" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true">
            <path d="M8 5v14l11-7z"/>
          </svg>
        </span>
      </button>
      <span class="card-ep-chip" aria-hidden="true">{e_badge}</span>
      <span class="card-new-chip" x-show="isNewSinceLastVisit({num})" x-cloak>NEW</span>
      <span class="card-duration-chip" aria-hidden="true">{e_dur}</span>
      <span class="card-playing-chip" x-show="currentId === '{e_id}'" x-cloak>● NOW SCREENING</span>
    </div>

    <div class="card-body">
      <div class="card-meta-row">
        <span class="card-room">{e_room}</span>
        <span class="card-cat">{e_cat}</span>
      </div>
      <h3 class="card-title">
        <button
          type="button"
          class="card-title-btn"
          hx-get="partials/player/{e_id}.html"
          hx-target="#screening-stage"
          hx-swap="innerHTML transition:true"
          @click="selectEpisode('{e_id}', true)"
        >{e_title}</button>
      </h3>
      <p class="card-tagline">{e_tagline}</p>
      <div class="card-footer">
        <span class="watched-stamp" x-show="isWatched('{e_id}')" x-cloak>✓ Screened</span>
        <span class="unwatched-dot" x-show="!isWatched('{e_id}')">Unscreened</span>
        <button
          type="button"
          class="card-save-btn"
          :class="{{ 'is-saved': isSaved('{e_id}') }}"
          :aria-pressed="isSaved('{e_id}') ? 'true' : 'false'"
          @click.stop="toggleSaved('{e_id}')"
          :title="isSaved('{e_id}') ? 'Remove from Parking Lot' : 'Save to Parking Lot'"
        >
          <span aria-hidden="true" x-text="isSaved('{e_id}') ? '★' : '☆'">☆</span>
          <span x-text="isSaved('{e_id}') ? 'Saved' : 'Save'">Save</span>
        </button>
      </div>
    </div>
  </article>"""


def render_grid_partial(category: str, episodes: list[dict]) -> str:
    cards = "\n".join(render_card(ep) for ep in episodes)
    label = html.escape(CATEGORY_LABELS.get(category, "Episodes"))
    count = len(episodes)
    next_ep_num = max((ep["number"] for ep in episodes if not ep["isPilot"]), default=19) + 1

    coming_soon = ""
    if category == "all":
        coming_soon = f"""
  <article class="episode-card coming-soon-card" x-show="!searchQuery && !unwatchedOnly">
    <div class="coming-soon-inner">
      <div class="coming-soon-top">
        <span class="card-ep-chip">EP. {next_ep_num:02d}</span>
        <span class="pending-pill">PENDING APPROVAL</span>
      </div>
      <div class="coming-soon-icon" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M5 3h14M5 21h14M7 3v4.5a5 5 0 0 0 2.2 4.1L12 13.5l2.8-1.9A5 5 0 0 0 17 7.5V3M7 21v-4.5a5 5 0 0 1 2.2-4.1L12 10.5l2.8 1.9A5 5 0 0 1 17 16.5V21"/>
        </svg>
      </div>
      <h3 class="coming-soon-title">Next Incident in Production</h3>
      <p class="coming-soon-copy">
        Brain, Pinky, Harry &amp; Kumar are already on another call. Bookmark this theater and check back for Episode {next_ep_num:02d}.
      </p>
      <button
        type="button"
        class="coming-soon-btn"
        @click="triggerDeadButton('notify')"
      >
        Notify Me When Ready
      </button>
    </div>
  </article>"""

    return f"""<!-- HTMX Partial: Episode Grid ({category}) -->
<div class="shelf-meta-bar">
  <h2 class="shelf-label">{label}</h2>
  <span class="shelf-count">{count} widescreen {"sketch" if count == 1 else "sketches"}</span>
</div>
<div class="episode-grid" data-category="{html.escape(category)}">
{cards}{coming_soon}
</div>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Dead Buttons Theater catalog and HTMX partials.")
    parser.add_argument("--force-posters", action="store_true", help="Regenerate all poster frames.")
    parser.add_argument(
        "--whisper-model",
        type=Path,
        default=None,
        help="Path to a whisper.cpp GGML model file to generate missing WebVTT captions via FFmpeg.",
    )
    parser.add_argument(
        "--force-captions",
        action="store_true",
        help="Regenerate all WebVTT captions (requires --whisper-model).",
    )
    args = parser.parse_args()

    if not ASSETS_DIR.exists():
        print(f"Error: Assets directory not found at {ASSETS_DIR}", file=sys.stderr)
        return 1

    if args.whisper_model and not args.whisper_model.exists():
        print(f"Error: Whisper model not found at {args.whisper_model}", file=sys.stderr)
        return 1

    POSTERS_DIR.mkdir(parents=True, exist_ok=True)
    CAPTIONS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PLAYER_PARTIALS_DIR.mkdir(parents=True, exist_ok=True)
    GRID_PARTIALS_DIR.mkdir(parents=True, exist_ok=True)

    mp4_files = sorted(ASSETS_DIR.glob("*.mp4"))
    if not mp4_files:
        print("No .mp4 files found in Assets/.", file=sys.stderr)
        return 1

    cast_order, cast_by_id = load_cast_roster()

    episodes: list[dict] = []
    for mp4 in mp4_files:
        ep = parse_episode(mp4, cast_order, cast_by_id)
        extract_poster(mp4, ROOT / ep["poster"], ep["durationSeconds"], args.force_posters)
        if args.whisper_model:
            vtt_rel = f"captions/{ep['id']}.vtt"
            generate_captions(mp4, ROOT / vtt_rel, args.whisper_model, args.force_captions)
            ep["captions"] = vtt_rel
            ep["captionTracks"] = collect_caption_tracks(ep["id"])
        episodes.append(ep)

    # Sort newest numbered episode first for display, with pilot/origin sketch at the end
    episodes.sort(key=lambda e: (e["isPilot"], -e["number"], e["title"]))

    # Compute chronological prev/next order: Origin (pilot) -> EP. 02 -> EP. 03 -> ... -> Latest
    chrono = sorted(episodes, key=lambda e: (not e["isPilot"], e["number"], e["title"]))
    by_id = {ep["id"]: ep for ep in episodes}
    for idx, ep in enumerate(chrono):
        ep["prevId"] = chrono[idx - 1]["id"] if idx > 0 else None
        ep["nextId"] = chrono[idx + 1]["id"] if idx + 1 < len(chrono) else None

    # Write data/episodes.json
    total_seconds = sum(ep["durationSeconds"] for ep in episodes)
    catalog = {
        "title": "Dead Buttons Theater",
        "subtitle": "Short widescreen workplace satire sketches",
        "episodeCount": len(episodes),
        "latestEpisodeNumber": max((ep["number"] for ep in episodes if not ep["isPilot"]), default=0),
        "totalRuntime": format_duration(total_seconds),
        "categories": [
            {
                "id": cat,
                "label": label,
                "count": len(episodes) if cat == "all" else sum(1 for e in episodes if e["category"] == cat),
            }
            for cat, label in CATEGORY_LABELS.items()
        ],
        "episodes": episodes,
    }
    (DATA_DIR / "episodes.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

    # Write HTMX player partials (prev/next follow chronological episode order)
    for ep in episodes:
        prev_ep = by_id.get(ep["prevId"]) if ep["prevId"] else None
        next_ep = by_id.get(ep["nextId"]) if ep["nextId"] else None
        partial_html = render_player_partial(ep, prev_ep, next_ep, cast_by_id)
        (PLAYER_PARTIALS_DIR / f"{ep['id']}.html").write_text(partial_html, encoding="utf-8")

    # Write HTMX grid partials by category
    for cat in CATEGORY_LABELS:
        filtered = episodes if cat == "all" else [e for e in episodes if e["category"] == cat]
        (GRID_PARTIALS_DIR / f"{cat}.html").write_text(render_grid_partial(cat, filtered), encoding="utf-8")

    print(f"Synced {len(episodes)} videos -> data/episodes.json, posters/, and partials/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
