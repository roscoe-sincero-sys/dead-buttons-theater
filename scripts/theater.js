/* ==========================================================================
   Dead Buttons Theater — Alpine.js State & HTMX Coordinator
   ========================================================================== */

const STORAGE_KEYS = {
  watched: "dbt_watched_v1",
  saved: "dbt_parking_lot_v1",
  autoPlay: "dbt_autoplay_v1",
  lastSeenEp: "dbt_last_seen_ep_v1",
  deadClicks: "dbt_dead_clicks_v1",
};

const DEAD_BUTTON_QUIPS = [
  { code: "CLICKS ACCEPTED: 0", msg: "Your click has been received and routed directly to the parking lot." },
  { code: "WORKS FOR ME", msg: "Unable to reproduce. Have you tried clicking once, politely?" },
  { code: "REQUIRED FIELD*", msg: "Please complete the invisible required field before continuing." },
  { code: "ALL TESTS PASSED", msg: "The button test suite is 100% green. The button itself was changed at 9:11." },
  { code: "STATUS: OPERATIONAL", msg: "Our status page confirms this button is functioning at 99.99% uptime." },
  { code: "PLANNED MAINTENANCE", msg: "This button is undergoing retroactively scheduled maintenance." },
  { code: "FRIENDLY REMINDER", msg: "Per our last click, please refrain from submitting feedback twice." },
  { code: "OFF THE RECORD", msg: "No one has wired this button up since the 1997 shareware build." },
];

function safeReadJSON(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function theaterApp() {
  return {
    episodes: [],
    categories: [],
    cast: [],
    castGroups: [],
    totalRuntime: "0:00",
    latestEpisodeNumber: 0,
    previousVisitMaxEp: 999,

    currentId: "",
    activeCategory: "all",
    activeCastGroup: "all",
    searchQuery: "",
    unwatchedOnly: false,

    watched: safeReadJSON(STORAGE_KEYS.watched, []),
    saved: safeReadJSON(STORAGE_KEYS.saved, []),
    autoPlayNext: safeReadJSON(STORAGE_KEYS.autoPlay, true),

    lightsOut: false,
    isPlaying: false,
    currentTimeFormatted: "00:00",
    drawerOpen: false,
    castDrawerOpen: false,
    highlightedCastId: "",
    highlightCastTimer: null,
    copiedId: "",
    pendingAutoPlay: false,

    deadClickCount: Number(localStorage.getItem(STORAGE_KEYS.deadClicks) || 0),
    toast: null,
    toastTimer: null,

    async init() {
      // Load catalog metadata
      try {
        const res = await fetch("data/episodes.json");
        const data = await res.json();
        this.episodes = data.episodes || [];
        this.categories = data.categories || [];
        this.totalRuntime = data.totalRuntime || "0:00";
        this.latestEpisodeNumber = data.latestEpisodeNumber || 0;

        // Track "New Since Last Visit"
        let storedMax = null;
        try {
          storedMax = localStorage.getItem(STORAGE_KEYS.lastSeenEp);
        } catch {
          storedMax = null;
        }
        const isFirstVisit = storedMax === null;
        if (!isFirstVisit) {
          this.previousVisitMaxEp = Number(storedMax);
        } else {
          // First visit: mark the newest 2 episodes as NEW to catch the eye
          this.previousVisitMaxEp = Math.max(0, this.latestEpisodeNumber - 2);
        }
        try {
          localStorage.setItem(STORAGE_KEYS.lastSeenEp, String(this.latestEpisodeNumber));
        } catch {
          // Ignore storage restrictions
        }

        // Determine initial episode from URL ?ep=... or first episode (first visit) / latest (returning)
        const params = new URLSearchParams(window.location.search);
        const requested = params.get("ep");
        const firstEpisode =
          this.episodes.find((e) => !e.prevId) || this.episodes[this.episodes.length - 1];
        const defaultEpisode = isFirstVisit ? firstEpisode : this.episodes[0];
        const initial =
          this.episodes.find((e) => e.id === requested) || defaultEpisode;

        if (initial) {
          this.currentId = initial.id;
          this.loadStageViaHtmx(initial.id, false);
        }
      } catch (err) {
        console.error("Failed to load Dead Buttons catalog:", err);
      }

      // Load cast roster metadata
      try {
        const castRes = await fetch("data/cast.json");
        const castData = await castRes.json();
        this.cast = castData.cast || [];
        this.castGroups = castData.groups || [];
      } catch (err) {
        console.error("Failed to load cast roster:", err);
      }

      // Sync body class for Lights Out mode
      this.$watch("lightsOut", (val) => {
        document.body.classList.toggle("lights-out-active", val);
      });

      // Listen for HTMX swaps to trigger autoplay when requested
      document.body.addEventListener("htmx:afterSwap", (evt) => {
        if (evt.detail.target && evt.detail.target.id === "screening-stage") {
          this.isPlaying = false;
          this.currentTimeFormatted = "00:00";
          if (this.pendingAutoPlay) {
            this.pendingAutoPlay = false;
            this.$nextTick(() => {
              const video = document.getElementById("main-player");
              if (video) {
                video.play().catch(() => {});
              }
            });
          }
        }
      });

      // Global keyboard shortcuts
      window.addEventListener("keydown", (e) => this.handleKeydown(e));
    },

    loadStageViaHtmx(epId, shouldPlay = false) {
      this.currentId = epId;
      this.pendingAutoPlay = shouldPlay;
      this.updateUrlParam(epId);
      if (window.htmx) {
        window.htmx.ajax("GET", `partials/player/${epId}.html`, {
          target: "#screening-stage",
          swap: "innerHTML transition:true",
        });
      }
    },

    selectEpisode(epId, scrollToStage = false) {
      this.currentId = epId;
      this.pendingAutoPlay = true;
      this.updateUrlParam(epId);
      if (scrollToStage) {
        const el = document.getElementById("screening-stage");
        if (el) {
          el.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }
    },

    onStageLoaded(epId) {
      this.currentId = epId;
    },

    updateUrlParam(epId) {
      try {
        const url = new URL(window.location.href);
        url.searchParams.set("ep", epId);
        window.history.replaceState({}, "", url.toString());
      } catch {
        // Ignore on restricted origins
      }
    },

    onTimeUpdate(event) {
      const video = event.target;
      const secs = Math.floor(video.currentTime || 0);
      const m = String(Math.floor(secs / 60)).padStart(2, "0");
      const s = String(secs % 60).padStart(2, "0");
      this.currentTimeFormatted = `${m}:${s}`;

      // Mark as watched once 70% through
      if (video.duration && video.currentTime / video.duration >= 0.7) {
        this.markWatched(this.currentId);
      }
    },

    onVideoEnded(epId) {
      this.isPlaying = false;
      this.markWatched(epId);

      if (this.autoPlayNext) {
        const current = this.episodes.find((e) => e.id === epId);
        const next = current && current.nextId
          ? this.episodes.find((e) => e.id === current.nextId)
          : null;
        if (next) {
          this.showToast("BINGE MODE", `Up next: ${next.badge} — ${next.title}`);
          setTimeout(() => this.loadStageViaHtmx(next.id, true), 1200);
        }
      }
    },

    markWatched(epId) {
      if (!epId || this.watched.includes(epId)) return;
      this.watched = [...this.watched, epId];
      localStorage.setItem(STORAGE_KEYS.watched, JSON.stringify(this.watched));
    },

    isWatched(epId) {
      return this.watched.includes(epId);
    },

    toggleSaved(epId) {
      if (this.saved.includes(epId)) {
        this.saved = this.saved.filter((id) => id !== epId);
      } else {
        this.saved = [...this.saved, epId];
        this.showToast("PARKING LOT", "Incident saved to your Parking Lot for later review.");
      }
      localStorage.setItem(STORAGE_KEYS.saved, JSON.stringify(this.saved));
    },

    isSaved(epId) {
      return this.saved.includes(epId);
    },

    get savedEpisodes() {
      return this.saved
        .map((id) => this.episodes.find((e) => e.id === id))
        .filter(Boolean);
    },

    get filteredCast() {
      if (this.activeCastGroup === "all") return this.cast;
      return this.cast.filter((person) => person.roleGroup === this.activeCastGroup);
    },

    castGroupCount(groupId) {
      if (groupId === "all") return this.cast.length;
      return this.cast.filter((person) => person.roleGroup === groupId).length;
    },

    openCastDrawer() {
      this.drawerOpen = false;
      this.castDrawerOpen = true;
    },

    focusCastMember(castId) {
      this.activeCastGroup = "all";
      this.highlightedCastId = castId;
      this.openCastDrawer();

      clearTimeout(this.highlightCastTimer);
      this.highlightCastTimer = setTimeout(() => {
        if (this.highlightedCastId === castId) {
          this.highlightedCastId = "";
        }
      }, 2600);

      this.$nextTick(() => {
        const card = document.getElementById(`cast-card-${castId}`);
        if (card) {
          card.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      });
    },

    openParkingLot() {
      this.castDrawerOpen = false;
      this.drawerOpen = true;
    },

    playFromCast(epId) {
      this.castDrawerOpen = false;
      this.loadStageViaHtmx(epId, true);
      document.getElementById("screening-stage")?.scrollIntoView({ behavior: "smooth" });
    },

    get watchedCount() {
      return this.watched.filter((id) => this.episodes.some((e) => e.id === id)).length;
    },

    get watchedPercent() {
      if (!this.episodes.length) return 0;
      return Math.round((this.watchedCount / this.episodes.length) * 100);
    },

    toggleAutoPlay() {
      this.autoPlayNext = !this.autoPlayNext;
      localStorage.setItem(STORAGE_KEYS.autoPlay, JSON.stringify(this.autoPlayNext));
    },

    isNewSinceLastVisit(epNum) {
      return epNum > 0 && epNum > this.previousVisitMaxEp;
    },

    matchesFilters(epId, titleLower, roomLower, taglineLower) {
      if (this.unwatchedOnly && this.isWatched(epId)) {
        return false;
      }
      const q = this.searchQuery.trim().toLowerCase();
      if (!q) return true;
      return (
        titleLower.includes(q) ||
        roomLower.includes(q) ||
        taglineLower.includes(q) ||
        epId.toLowerCase().includes(q)
      );
    },

    playNextUnwatched() {
      const next = this.episodes.find((e) => !this.isWatched(e.id)) || this.episodes[0];
      if (!next) return;
      this.loadStageViaHtmx(next.id, true);
      document.getElementById("screening-stage")?.scrollIntoView({ behavior: "smooth" });
    },

    playRandom() {
      if (!this.episodes.length) return;
      const unwatched = this.episodes.filter((e) => !this.isWatched(e.id) && e.id !== this.currentId);
      const pool = unwatched.length ? unwatched : this.episodes.filter((e) => e.id !== this.currentId);
      const pick = pool[Math.floor(Math.random() * pool.length)] || this.episodes[0];
      this.loadStageViaHtmx(pick.id, true);
      this.showToast("INCIDENT WHEEL", `Now screening ${pick.badge}: ${pick.title}`);
      document.getElementById("screening-stage")?.scrollIntoView({ behavior: "smooth" });
    },

    playDailyPick() {
      if (!this.episodes.length) return;
      const today = new Date().toISOString().slice(0, 10);
      let hash = 0;
      for (let i = 0; i < today.length; i++) {
        hash = (hash * 31 + today.charCodeAt(i)) >>> 0;
      }
      const pick = this.episodes[hash % this.episodes.length];
      this.loadStageViaHtmx(pick.id, true);
      this.showToast("TODAY'S STANDUP PICK", `${pick.badge}: ${pick.title}`);
      document.getElementById("screening-stage")?.scrollIntoView({ behavior: "smooth" });
    },

    async copyShareLink(epId) {
      const url = new URL(window.location.href);
      url.searchParams.set("ep", epId);
      try {
        await navigator.clipboard.writeText(url.toString());
        this.copiedId = epId;
        this.showToast("LINK COPIED", "Ready to drop into Slack or your next standup.");
        setTimeout(() => {
          if (this.copiedId === epId) this.copiedId = "";
        }, 2200);
      } catch {
        this.showToast("SHARE LINK", url.toString());
      }
    },

    triggerDeadButton(context = "header") {
      this.deadClickCount += 1;
      localStorage.setItem(STORAGE_KEYS.deadClicks, String(this.deadClickCount));
      if (context === "notify") {
        this.showToast(
          `NOTIFICATION QUEUED (ATTEMPT #${this.deadClickCount})`,
          "We've logged your request in a write-only database. Bookmark this page for Episode 20!"
        );
        return;
      }
      const quip = DEAD_BUTTON_QUIPS[(this.deadClickCount - 1) % DEAD_BUTTON_QUIPS.length];
      this.showToast(`${quip.code} · #${this.deadClickCount}`, quip.msg);
    },

    showToast(code, msg) {
      this.toast = { code, msg };
      clearTimeout(this.toastTimer);
      this.toastTimer = setTimeout(() => {
        this.toast = null;
      }, 4500);
    },

    handleKeydown(e) {
      const tag = (e.target && e.target.tagName) || "";
      if (tag === "INPUT" || tag === "TEXTAREA") return;

      if (e.key === "Escape") {
        this.drawerOpen = false;
        this.castDrawerOpen = false;
        this.lightsOut = false;
      } else if (e.key.toLowerCase() === "c") {
        if (this.castDrawerOpen) {
          this.castDrawerOpen = false;
        } else {
          this.openCastDrawer();
        }
      } else if (e.key.toLowerCase() === "l") {
        this.lightsOut = !this.lightsOut;
      } else if (e.key.toLowerCase() === "r") {
        this.playRandom();
      } else if (e.key === "[") {
        const cur = this.episodes.find((ep) => ep.id === this.currentId);
        if (cur && cur.prevId) this.loadStageViaHtmx(cur.prevId, true);
      } else if (e.key === "]") {
        const cur = this.episodes.find((ep) => ep.id === this.currentId);
        if (cur && cur.nextId) this.loadStageViaHtmx(cur.nextId, true);
      } else if (e.code === "Space") {
        const video = document.getElementById("main-player");
        if (video && document.activeElement !== video) {
          e.preventDefault();
          video.paused ? video.play() : video.pause();
        }
      }
    },
  };
}
