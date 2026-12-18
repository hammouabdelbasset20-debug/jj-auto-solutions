(() => {
  "use strict";
  const root = document.documentElement;
  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Mobile navigation panel
  const toggle = document.querySelector(".NavToggle");
  const nav = document.getElementById("site-nav");
  const inertTargets = [document.getElementById("main"), document.querySelector(".SiteFooter")].filter(Boolean);
  if (toggle && nav) {
    const setOpen = (open) => {
      root.classList.toggle("is-menu-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      inertTargets.forEach((el) => el.toggleAttribute("inert", open));
      if (open) {
        const first = nav.querySelector("a");
        if (first) first.focus();
      }
    };
    toggle.addEventListener("click", () => setOpen(!root.classList.contains("is-menu-open")));
    document.addEventListener("keydown", (event) => {
      if (!root.classList.contains("is-menu-open")) return;
      if (event.key === "Escape") {
        setOpen(false);
        toggle.focus();
      } else if (event.key === "Tab") {
        const links = Array.from(nav.querySelectorAll("a"));
        const last = links[links.length - 1];
        if (event.shiftKey && document.activeElement === links[0]) {
          event.preventDefault();
          toggle.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          toggle.focus();
        }
      }
    });
    nav.addEventListener("click", (event) => {
      if (event.target.closest("a") && root.classList.contains("is-menu-open")) setOpen(false);
    });
  }

  // Mobile call and directions bar, shown after a short scroll
  const bar = document.querySelector(".MobileBar");
  if (bar) {
    const syncBar = () => bar.classList.toggle("is-on", window.scrollY > 260);
    syncBar();
    window.addEventListener("scroll", syncBar, { passive: true });
  }

  // Open / closed status in the shop's own timezone
  const hours = { 0: null, 1: [9, 20], 2: [9, 20], 3: [9, 20], 4: [9, 20], 5: [9, 20.5], 6: [9, 20.5] };
  const dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  const shortDays = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  function nowInShop() {
    try {
      const parts = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).formatToParts(new Date());
      const get = (type) => (parts.find((p) => p.type === type) || {}).value;
      const dayIdx = shortDays.indexOf(get("weekday"));
      const hour = Number(get("hour")) % 24;
      const minute = Number(get("minute"));
      if (dayIdx < 0 || Number.isNaN(hour) || Number.isNaN(minute)) return null;
      return { dayIdx, minutes: hour * 60 + minute };
    } catch (error) {
      return null;
    }
  }
  const fmtHour = (hour) => { const h = Math.floor(hour) % 12 || 12; const m = Math.round((hour - Math.floor(hour)) * 60); return h + (m ? ":" + String(m).padStart(2, "0") : "") + " " + (hour < 12 ? "AM" : "PM"); };
  function statusText(now) {
    const today = hours[now.dayIdx];
    if (today && now.minutes >= today[0] * 60 && now.minutes < today[1] * 60) return "Open now, closes at " + fmtHour(today[1]);
    for (let i = 0; i < 8; i++) {
      const d = (now.dayIdx + i) % 7;
      const span = hours[d];
      if (!span) continue;
      if (i === 0 && now.minutes >= span[0] * 60) continue;
      const dayLabel = i === 0 ? "today" : i === 1 ? "tomorrow" : dayNames[d];
      return "Closed now, opens " + dayLabel + " at " + fmtHour(span[0]);
    }
    return null;
  }
  const now = nowInShop();
  if (now) {
    const text = statusText(now);
    if (text) {
      document.querySelectorAll("[data-open-status]").forEach((node) => { node.textContent = text; });
      const isOpen = /^Open/.test(text);
      document.querySelectorAll("[data-open-badge]").forEach((badge) => {
        badge.textContent = text;
        badge.classList.toggle("is-open", isOpen);
        badge.classList.toggle("is-closed", !isOpen);
      });
    }
    document.querySelectorAll("[data-day]").forEach((row) => {
      row.classList.toggle("is-today", Number(row.getAttribute("data-day")) === now.dayIdx);
    });
  }

  // Services filter, search, section counts, URL hash state and category tiles
  const toolbar = document.querySelector("[data-menu-toolbar]");
  if (toolbar) {
    const chips = Array.from(toolbar.querySelectorAll("[data-filter]"));
    const tiles = Array.from(document.querySelectorAll(".CatTile[data-filter]"));
    const search = document.getElementById("menu-search");
    const count = document.querySelector("[data-menu-count]");
    const empty = document.querySelector("[data-menu-empty]");
    const clearButtons = Array.from(document.querySelectorAll("[data-menu-clear]"));
    const sections = Array.from(document.querySelectorAll("[data-section]"));
    const items = Array.from(document.querySelectorAll("[data-menu-item]"));
    const total = items.length;
    const state = { cat: "all", q: "" };
    const norm = (value) => value.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    const sectionIds = sections.map((s) => s.getAttribute("data-section"));
    const hashCat = () => {
      let id = "";
      try { id = decodeURIComponent(location.hash.slice(1)).toLowerCase(); } catch (e) { id = ""; }
      return sectionIds.includes(id) ? id : "all";
    };
    if (hashCat() !== "all") state.cat = hashCat();
    items.forEach((item) => { item.dataset.search = norm(item.textContent); });
    function apply() {
      let shown = 0;
      sections.forEach((section) => {
        const sectionCat = section.getAttribute("data-section");
        const catMatch = state.cat === "all" || state.cat === sectionCat;
        let visibleInSection = 0;
        const sectionItems = section.querySelectorAll("[data-menu-item]");
        sectionItems.forEach((item) => {
          const textMatch = !state.q || item.dataset.search.includes(state.q);
          const show = catMatch && textMatch;
          item.hidden = !show;
          if (show) visibleInSection += 1;
        });
        section.hidden = visibleInSection === 0;
        const sectionTotal = sectionItems.length;
        const counter = section.querySelector("[data-section-count]");
        if (counter) {
          counter.textContent = state.q || state.cat !== "all"
            ? "Showing " + visibleInSection + " of " + sectionTotal + " services"
            : sectionTotal + (sectionTotal === 1 ? " service" : " services");
        }
        shown += visibleInSection;
      });
      if (count) count.textContent = "Showing " + shown + " of " + total + " services";
      if (empty) empty.hidden = shown !== 0;
      chips.forEach((chip) => chip.setAttribute("aria-pressed", String(chip.getAttribute("data-filter") === state.cat)));
      tiles.forEach((tile) => tile.setAttribute("aria-current", String(tile.getAttribute("data-filter") === state.cat)));
    }
    function syncHash(value) {
      if (!window.history || !history.replaceState) return;
      try { history.replaceState(null, "", value === "all" ? location.pathname + location.search : "#" + value); } catch (e) {}
    }
    function setCat(value) {
      state.cat = value;
      apply();
      syncHash(value);
    }
    chips.forEach((chip) => chip.addEventListener("click", () => {
      setCat(chip.getAttribute("data-filter"));
      const list = document.getElementById("menu-list");
      if (list) list.scrollIntoView({ block: "start" });
    }));
    tiles.forEach((tile) => tile.addEventListener("click", (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const value = tile.getAttribute("data-filter");
      if (value === state.cat && state.cat !== "all") {
        setCat("all");
        return;
      }
      const list = document.getElementById("menu-list");
      const sectionHead = document.querySelector('[data-section="' + CSS.escape(value) + '"] .MenuHead');
      const go = () => {
        setCat(value);
        if (list) list.scrollIntoView({ block: "start", behavior: "instant" });
      };
      if (document.startViewTransition && sectionHead && !reduceMotion()) {
        tile.style.viewTransitionName = "cat-morph";
        const vt = document.startViewTransition(() => {
          tile.style.viewTransitionName = "";
          sectionHead.style.viewTransitionName = "cat-morph";
          go();
        });
        const done = () => { sectionHead.style.viewTransitionName = ""; tile.style.viewTransitionName = ""; };
        vt.finished.then(done, done);
      } else {
        go();
      }
    }));
    if (search) {
      search.addEventListener("input", () => {
        state.q = norm(search.value.trim());
        apply();
      });
    }
    clearButtons.forEach((button) => button.addEventListener("click", () => {
      state.cat = "all";
      state.q = "";
      if (search) search.value = "";
      apply();
      syncHash("all");
      if (search) search.focus();
    }));
    window.addEventListener("hashchange", () => {
      const next = hashCat();
      if (next !== state.cat) {
        state.cat = next;
        apply();
      }
    });
    apply();
  }

  // Pointer tilt on category tiles (hover-capable devices only; the tilt is a bonus on top of the CSS animation)
  if (!reduceMotion() && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".CatTile").forEach((tile) => {
      tile.addEventListener("pointermove", (event) => {
        const rect = tile.getBoundingClientRect();
        const x = (event.clientX - rect.left) / rect.width - 0.5;
        const y = (event.clientY - rect.top) / rect.height - 0.5;
        tile.style.setProperty("--ry", (x * 14).toFixed(2) + "deg");
        tile.style.setProperty("--rx", (-y * 12).toFixed(2) + "deg");
      });
      tile.addEventListener("pointerleave", () => {
        tile.style.removeProperty("--ry");
        tile.style.removeProperty("--rx");
      });
    });
  }

  // Pointer spotlight on cards (hover-capable devices only): the pointer position feeds --mx and --my
  if (!reduceMotion() && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".CaseCard, .Card, .CatCard, .Quote, .Accordion, .InfoTile__face, .CatTile, .TrustBar__item").forEach((el) => {
      el.addEventListener("pointermove", (event) => {
        const rect = el.getBoundingClientRect();
        el.style.setProperty("--mx", (((event.clientX - rect.left) / rect.width) * 100).toFixed(1) + "%");
        el.style.setProperty("--my", (((event.clientY - rect.top) / rect.height) * 100).toFixed(1) + "%");
      });
      el.addEventListener("pointerleave", () => {
        el.style.removeProperty("--mx");
        el.style.removeProperty("--my");
      });
    });
  }

  // Vivid motion layer, 18 December 2026: reading bar, word-by-word titles, photo sheen, counting figures
  const readingBar = document.createElement("div");
  readingBar.className = "ReadBar";
  readingBar.setAttribute("aria-hidden", "true");
  readingBar.appendChild(document.createElement("i"));
  document.body.prepend(readingBar);
  const readingFill = readingBar.firstChild;
  const syncReading = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    readingFill.style.transform = "scaleX(" + p.toFixed(4) + ")";
  };
  syncReading();
  window.addEventListener("scroll", syncReading, { passive: true });
  window.addEventListener("resize", syncReading, { passive: true });

  if (!reduceMotion()) {
    // Wrap each word of every h1 so it can rise in one by one
    document.querySelectorAll("h1").forEach((heading) => {
      let i = 0;
      const walk = (node) => {
        Array.from(node.childNodes).forEach((child) => {
          if (child.nodeType === 3) {
            const frag = document.createDocumentFragment();
            child.textContent.split(/(\s+)/).forEach((part) => {
              if (!part) return;
              if (/^\s+$/.test(part)) {
                frag.appendChild(document.createTextNode(" "));
                return;
              }
              const word = document.createElement("span");
              word.className = "W";
              word.style.setProperty("--i", String(i++));
              word.textContent = part;
              frag.appendChild(word);
            });
            child.replaceWith(frag);
          } else if (child.nodeType === 1) {
            walk(child);
          }
        });
      };
      walk(heading);
      heading.classList.add("w-split");
    });

    // A light sweep over the round photo frames
    document.querySelectorAll(".Hero__art, .CaseCard__media, .PageHead__media, .GalleryItem__frame").forEach((frame) => {
      const shine = document.createElement("span");
      shine.className = "Shine";
      shine.setAttribute("aria-hidden", "true");
      frame.appendChild(shine);
    });

    // Figures count up when they come into view
    const counters = [];
    document.querySelectorAll(".TrustBar__value, .RatingMeter__score, .InfoTile__value").forEach((el) => {
      if (el.querySelector("a, span")) return;
      const match = el.textContent.trim().match(/^(\d+(?:\.\d+)?)(.*)$/);
      if (!match) return;
      const target = parseFloat(match[1]);
      if (!isFinite(target) || target <= 0) return;
      const decimals = match[1].indexOf(".") >= 0 ? match[1].split(".")[1].length : 0;
      counters.push({ el, target, decimals, suffix: match[2], final: el.textContent });
      el.textContent = (0).toFixed(decimals) + match[2];
    });
    const runCounter = (c) => {
      const start = performance.now();
      const duration = 1100;
      const tick = (now) => {
        const k = Math.min(1, (now - start) / duration);
        const eased = 1 - Math.pow(1 - k, 3);
        c.el.textContent = (c.target * eased).toFixed(c.decimals) + c.suffix;
        if (k < 1) requestAnimationFrame(tick);
        else c.el.textContent = c.final;
      };
      requestAnimationFrame(tick);
    };
    if (counters.length && "IntersectionObserver" in window) {
      const seen = new Set();
      const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting || seen.has(entry.target)) return;
          seen.add(entry.target);
          const c = counters.find((item) => item.el === entry.target);
          if (c) runCounter(c);
          observer.unobserve(entry.target);
        });
      }, { threshold: 0.3 });
      counters.forEach((c) => observer.observe(c.el));
    } else {
      counters.forEach(runCounter);
    }
  }
})();
