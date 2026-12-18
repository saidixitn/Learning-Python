/* Learning Python: theme, menu, search, progress, chapter pill, glossary filter. */
(function () {
  "use strict";
  var base = document.body.dataset.base || "/";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  /* theme */
  $$("[data-theme-toggle]").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = t;
      try { localStorage.setItem("lp-theme", t); } catch (e) {}
    });
  });

  /* active nav */
  var page = document.body.dataset.page;
  var navKey = { playground: "playground", glossary: "glossary", people: "people" }[page];
  if (location.pathname.indexOf("/setup/") > -1) navKey = "setup";
  if (location.pathname.indexOf("/start/") > -1) navKey = "start";
  if (location.pathname.indexOf("/how-to-study/") > -1) navKey = "how-to-study";
  if (/lesson|practice|week/.test(page)) navKey = "course";
  if (document.body.dataset.track === "dsa") navKey = "dsa";
  if (navKey) { var a = $('[data-nav="' + navKey + '"]'); if (a) a.setAttribute("aria-current", "page"); }

  /* mobile menu */
  var menuBtn = $("[data-menu]"), nav = $("#nav");
  if (menuBtn) {
    var setMenu = function (open) {
      nav.classList.toggle("is-open", open);
      menuBtn.classList.toggle("is-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    };
    menuBtn.addEventListener("click", function (e) { e.stopPropagation(); setMenu(!nav.classList.contains("is-open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("click", function (e) { if (nav.classList.contains("is-open") && !nav.contains(e.target)) setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
    window.addEventListener("resize", function () { if (window.innerWidth > 1100) setMenu(false); });
  }

  /* progress */
  var ALL = []; for (var i = 1; i <= 29; i++) ALL.push("d" + (i < 10 ? "0" : "") + i);
  var DAY_PATHS = (window.LP_CFG && window.LP_CFG.days) || {};  // id -> page path, so "Continue" works on every page
  var done = store.get("lp-done", []);
  if (!Array.isArray(done)) done = [];
  // Ids: d01-d29 are course days, a01-a15 are DSA topics. Only days count toward "of 30 days".
  function dayCount(list) { return list.reduce(function (n, id) { return id[0] !== "d" ? n : n + (id === "d29" ? 2 : 1); }, 0); }
  function paintProgress() {
    $$("[data-day-row]").forEach(function (el) {
      var on = done.indexOf(el.dataset.dayRow) > -1;
      el.classList.toggle("is-done", on);
      var s = $("[data-day-status]", el);
      if (s) { s.className = "tag status " + (on ? "green" : "gray"); s.lastChild.textContent = on ? "Done" : "Not started"; }
    });
    var count = dayCount(done);
    $$("[data-progress-count]").forEach(function (el) { el.textContent = count; });
    $$("[data-progress-pill]").forEach(function (p) {
      var ring = $(".prog-ring", p);
      if (ring) ring.setAttribute("stroke-dasharray", Math.round(count / 30 * 100) + " 100");
      p.title = count + " of 30 days done. Open the course tracker";
    });
    var next = ALL.filter(function (id) { return done.indexOf(id) < 0; })[0];
    var link = next ? $('[data-day-row="' + next + '"] a') : null;
    $$("[data-continue]").forEach(function (b) {
      // Remember the markup's own label and link, so un-marking every day puts "Start Day 1" back.
      if (!b.dataset.startText) { b.dataset.startText = b.textContent; b.dataset.startHref = b.getAttribute("href"); }
      if (!count) { b.textContent = b.dataset.startText; b.href = b.dataset.startHref; return; }
      if (!next) { b.textContent = "Course complete"; b.href = base + "#tracker"; return; }
      var nextNum = parseInt(next.slice(1), 10);
      b.textContent = "Continue Day " + nextNum;
      b.href = link ? link.getAttribute("href") : (DAY_PATHS[next] || b.dataset.startHref);
    });
    $$("[data-done]").forEach(function (b) {
      var on = done.indexOf(b.dataset.done) > -1;
      b.classList.toggle("is-done", on);
      b.lastElementChild.textContent = on ? "Completed" : "Mark " + (b.dataset.unit || "day") + " complete";
      b.setAttribute("aria-pressed", String(on));
    });
  }
  $$("[data-done]").forEach(function (b) {
    b.addEventListener("click", function () {
      var id = b.dataset.done, at = done.indexOf(id);
      if (at > -1) done.splice(at, 1); else done.push(id);
      done.sort(); store.set("lp-done", done); paintProgress();
      document.dispatchEvent(new CustomEvent("lp:progress", { detail: done.slice() }));  // account.js saves it
    });
  });
  paintProgress();
  // Shared with account.js: read progress, or replace it with the copy saved in the learner's account.
  window.LP = {
    base: base,
    getDone: function () { return done.slice(); },
    setDone: function (list) { done = list.slice().sort(); store.set("lp-done", done); paintProgress(); },
    dayCount: dayCount
  };

  /* header border once scrolled */
  var hd = $(".hd");
  if (hd) {
    var onScroll = function () { hd.classList.toggle("is-scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }

  /* floating chapter pill: shows the section you are reading, opens a list of sections */
  var chip = $("[data-chip]"), pop = $("#chip-pop");
  if (chip && pop) {
    var label = $("[data-chip-label]"), start = label.textContent;
    var secLinks = $$("a[data-sec]", pop);
    var setPop = function (open) { pop.hidden = !open; chip.setAttribute("aria-expanded", String(open)); };
    chip.addEventListener("click", function (e) { e.stopPropagation(); setPop(pop.hidden); });
    pop.addEventListener("click", function (e) { if (e.target.closest("a")) setPop(false); });
    document.addEventListener("click", function (e) { if (!pop.hidden && !pop.contains(e.target)) setPop(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setPop(false); });
    if (secLinks.length && "IntersectionObserver" in window) {
      var byId = {}; secLinks.forEach(function (l) { byId[l.dataset.sec] = l; });
      var heads = secLinks.map(function (l) { return document.getElementById(l.dataset.sec); }).filter(Boolean);
      var io = new IntersectionObserver(function () {
        var cur = null;
        for (var i = 0; i < heads.length; i++) { if (heads[i].getBoundingClientRect().top < 140) cur = heads[i]; else break; }
        secLinks.forEach(function (l) { l.classList.remove("is-on"); });
        if (cur) { byId[cur.id].classList.add("is-on"); label.textContent = byId[cur.id].textContent; }
        else label.textContent = start;
      }, { rootMargin: "-100px 0px -60% 0px", threshold: [0, 1] });
      heads.forEach(function (h) { io.observe(h); });
    }
  }

  /* tick boxes in checklists: saved per page in this browser */
  var boxes = $$(".todo-box");
  if (boxes.length) {
    var tkey = "lp-todo:" + location.pathname, ticked = store.get(tkey, []);
    var paintBox = function (b) { b.closest("li").classList.toggle("is-checked", b.checked); };
    boxes.forEach(function (b, i) {
      if (ticked.indexOf(i) > -1) b.checked = true;
      paintBox(b);
      b.addEventListener("change", function () {
        paintBox(b);
        store.set(tkey, boxes.map(function (x, k) { return x.checked ? k : -1; }).filter(function (k) { return k > -1; }));
      });
    });
  }

  /* glossary filter */
  var gl = $("[data-gl-filter]");
  if (gl) {
    var rows = $$(".prose tbody tr"), cnt = $("[data-gl-count]");
    var texts = rows.map(function (r) { return r.textContent.toLowerCase(); });
    var run = function () {
      var q = gl.value.trim().toLowerCase(), shown = 0;
      rows.forEach(function (r, i) { var on = !q || texts[i].indexOf(q) > -1; r.hidden = !on; shown += on; });
      cnt.textContent = q ? shown + " match" + (shown === 1 ? "" : "es") : "";
    };
    gl.addEventListener("input", run);
  }

  /* search */
  var dlg = $("#search"), input = $("#search input"), res = $("#search .search-res");
  var index = null, sel = 0, items = [], lastFocus = null;
  function loadIndex() {
    if (index) return Promise.resolve(index);
    return fetch(base + "assets/search.json").then(function (r) { return r.json(); }).then(function (d) {
      index = d.map(function (x) { x.l = x.t.toLowerCase(); x.xl = (x.x || "").toLowerCase(); return x; });
      return index;
    });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function hl(t, q) {
    var i = t.toLowerCase().indexOf(q);
    return i < 0 ? esc(t) : esc(t.slice(0, i)) + "<mark>" + esc(t.slice(i, i + q.length)) + "</mark>" + esc(t.slice(i + q.length));
  }
  var KIND_RANK = { Lesson: 0, Week: 1, Term: 2, Practice: 3, Section: 4, Guide: 5, Reference: 5, Tool: 5 };
  function search(q) {
    q = q.trim().toLowerCase();
    if (!q) {
      items = index.filter(function (x) { return x.k === "Week" || x.k === "Tool" || x.k === "Guide"; });
    } else {
      var words = q.split(/\s+/);
      items = index.map(function (x) {
        var hay = x.l + " " + x.xl, s = 0;
        for (var w = 0; w < words.length; w++) { if (hay.indexOf(words[w]) < 0) return null; }
        if (x.l === q) s -= 100; else if (x.l.indexOf(q) === 0) s -= 50; else if (x.l.indexOf(q) > -1) s -= 20;
        return { x: x, s: s + (KIND_RANK[x.k] || 4) * 3 + x.t.length / 40 };
      }).filter(Boolean).sort(function (a, b) { return a.s - b.s; }).slice(0, 40).map(function (r) { return r.x; });
    }
    sel = 0;
    res.innerHTML = items.length ? items.map(function (x, i) {
      return '<a href="' + x.u + '" role="option" aria-selected="' + (i === 0) + '"><span class="st">' + hl(x.t, q) + '</span><span class="sk">' + x.k + "</span>" + (x.x ? '<span class="sx">' + esc(x.x) + "</span>" : "") + "</a>";
    }).join("") : '<p class="empty">No results for "' + esc(q) + '". Try a function name, such as <code>append</code> or <code>read_csv</code>.</p>';
  }
  function move(d) {
    var links = $$("a", res); if (!links.length) return;
    links[sel].setAttribute("aria-selected", "false");
    sel = (sel + d + links.length) % links.length;
    links[sel].setAttribute("aria-selected", "true");
    links[sel].scrollIntoView({ block: "nearest" });
  }
  function openSearch() {
    lastFocus = document.activeElement;
    dlg.hidden = false; document.body.style.overflow = "hidden";
    input.value = ""; input.focus();
    loadIndex().then(function () { search(""); });
  }
  function closeSearch() {
    dlg.hidden = true; document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }
  $$("[data-search-open]").forEach(function (b) { b.addEventListener("click", openSearch); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) closeSearch(); });
  input.addEventListener("input", function () { if (index) search(input.value); });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
    else if (e.key === "Enter") { var l = $$("a", res)[sel]; if (l) { closeSearch(); location.href = l.href; } }
  });
  res.addEventListener("click", function (e) { if (e.target.closest("a")) closeSearch(); });
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); dlg.hidden ? openSearch() : closeSearch(); }
    else if (e.key === "/" && dlg.hidden && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); openSearch(); }
    else if (e.key === "Escape" && !dlg.hidden) closeSearch();
  });

  /* hover explanations: dotted-underlined words show their glossary meaning.
     Mouse: hover or focus. Touch: the first tap explains, a second tap opens the glossary. */
  var termLinks = $$("a.term");
  if (termLinks.length) {
    var TERMS = null, tip = null, tipFor = null, hideTimer = null;
    var loadTerms = function () {
      if (TERMS) return Promise.resolve(TERMS);
      return fetch(base + "assets/terms.json").then(function (r) { return r.json(); }).then(function (d) { TERMS = d; return d; });
    };
    var fmt = function (s) { return esc(s || "").replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\[([^\]]+)\]\([^)]+\)/g, "$1"); };
    var makeTip = function () {
      tip = document.createElement("div"); tip.className = "tip"; tip.id = "term-tip"; tip.setAttribute("role", "tooltip"); tip.hidden = true;
      tip.addEventListener("mouseenter", function () { clearTimeout(hideTimer); });
      tip.addEventListener("mouseleave", function () { hideTip(150); });
      document.body.appendChild(tip);
    };
    var place = function (a) {
      var r = a.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, pad = 10;
      var left = Math.min(Math.max(pad, r.left + r.width / 2 - w / 2), window.innerWidth - w - pad);
      var below = r.bottom + 8 + h < window.innerHeight || r.top - 8 - h < 0;
      tip.style.left = left + window.scrollX + "px";
      tip.style.top = (below ? r.bottom + 8 : r.top - 8 - h) + window.scrollY + "px";
      tip.classList.toggle("is-above", !below);
    };
    var showTip = function (a) {
      clearTimeout(hideTimer);
      loadTerms().then(function (all) {
        var t = all[a.dataset.term]; if (!t) return;
        if (!tip) makeTip();
        var ex = t.e && t.e !== "-" ? '<p class="tip-ex"><span>Example</span> <code>' + esc(t.e.replace(/`/g, "")) + "</code></p>" : "";
        var learn = t.u ? '<a href="' + esc(t.u) + '">Learn it in ' + esc(t.d) + " &rarr;</a>" : "";
        tip.innerHTML = '<strong class="tip-t">' + esc(t.t) + '</strong><p class="tip-m">' + fmt(t.m) + "</p>" + ex +
          '<div class="tip-links">' + learn + '<a href="' + esc(a.getAttribute("href")) + '">Glossary</a></div>';
        tip.hidden = false; tipFor = a; a.setAttribute("aria-describedby", "term-tip");
        place(a);
      });
    };
    var hideTip = function (delay) {
      clearTimeout(hideTimer);
      hideTimer = setTimeout(function () { if (tip) tip.hidden = true; if (tipFor) tipFor.removeAttribute("aria-describedby"); tipFor = null; }, delay || 0);
    };
    var touch = window.matchMedia && window.matchMedia("(hover: none)").matches;
    termLinks.forEach(function (a) {
      a.addEventListener("mouseenter", function () { if (!touch) showTip(a); });
      a.addEventListener("mouseleave", function () { hideTip(200); });
      a.addEventListener("focus", function () { showTip(a); });
      a.addEventListener("blur", function () { hideTip(200); });
      a.addEventListener("click", function (e) {
        if (touch && tipFor !== a) { e.preventDefault(); showTip(a); }
      });
    });
    document.addEventListener("click", function (e) { if (tip && !tip.hidden && !e.target.closest("a.term, .tip")) hideTip(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") hideTip(); });
    window.addEventListener("scroll", function () { if (tipFor && !touch) hideTip(); }, { passive: true });
  }

  /* copy buttons (non-runnable blocks too) */
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".cb.copy"); if (!b) return;
    var box = b.closest(".code"), src = $("textarea.src", box);
    var text = src ? src.value : $("pre", box).innerText;
    navigator.clipboard.writeText(text).then(function () {
      b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy"; }, 1400);
    });
  });
})();
