/* Learning Python: theme, menu, search, progress, table of contents, glossary filter. */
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
  var navKey = { playground: "playground", glossary: "glossary" }[page];
  if (location.pathname.indexOf("/setup/") > -1) navKey = "setup";
  if (location.pathname.indexOf("/how-to-study/") > -1) navKey = "how-to-study";
  if (/lesson|practice|week/.test(page)) navKey = "course";
  if (navKey) { var a = $('[data-nav="' + navKey + '"]'); if (a) a.setAttribute("aria-current", "page"); }

  /* mobile menu */
  var menuBtn = $("[data-menu]"), nav = $("#nav");
  if (menuBtn) {
    var setMenu = function (open) {
      nav.classList.toggle("is-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    };
    menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("is-open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
  }

  /* progress */
  var ALL = []; for (var i = 1; i <= 29; i++) ALL.push("d" + (i < 10 ? "0" : "") + i);
  var done = store.get("lp-done", []);
  var DAYS_PER_WEEK = { 1: ["d01", "d07"], 2: ["d08", "d14"], 3: ["d15", "d21"], 4: ["d22", "d29"] };
  function dayCount(list) { return list.reduce(function (n, id) { return n + (id === "d29" ? 2 : 1); }, 0); }
  function paintProgress() {
    $$("[data-day-row]").forEach(function (el) {
      var on = done.indexOf(el.dataset.dayRow) > -1;
      el.classList.toggle("is-done", on);
      var s = $("[data-day-status]", el); if (s) s.textContent = on ? "Done" : "Not started";
    });
    $$("[data-week-progress]").forEach(function (el) {
      var r = DAYS_PER_WEEK[el.dataset.weekProgress];
      var n = done.filter(function (id) { return id >= r[0] && id <= r[1]; });
      el.textContent = n.length ? dayCount(n) + " done" : "";
    });
    var count = dayCount(done);
    var band = $("#progress-band");
    if (band) {
      band.hidden = !count;
      $("[data-progress-count]").textContent = count;
      $("[data-progress-bar]").style.width = (count / 30 * 100) + "%";
    }
    var next = ALL.filter(function (id) { return done.indexOf(id) < 0; })[0];
    var link = next ? $('[data-day-row="' + next + '"] a, a[data-day-row="' + next + '"]') : null;
    $$("[data-continue]").forEach(function (b) {
      if (!count) return;
      if (!next) { b.textContent = "Course complete"; b.href = base + "#weeks"; return; }
      b.textContent = "Continue Day " + parseInt(next.slice(1), 10);
      if (link) b.href = link.getAttribute("href");
      else b.href = base + "#weeks";
    });
    $$("[data-done]").forEach(function (b) {
      var on = done.indexOf(b.dataset.done) > -1;
      b.classList.toggle("is-done", on);
      b.lastElementChild.textContent = on ? "Completed" : "Mark day complete";
      b.setAttribute("aria-pressed", String(on));
    });
  }
  $$("[data-done]").forEach(function (b) {
    b.addEventListener("click", function () {
      var id = b.dataset.done, at = done.indexOf(id);
      if (at > -1) done.splice(at, 1); else done.push(id);
      done.sort(); store.set("lp-done", done); paintProgress();
    });
  });
  paintProgress();

  /* table of contents highlight */
  var tocLinks = $$(".toc a");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (l) { map[decodeURIComponent(l.hash.slice(1))] = l; });
    var heads = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var current;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) current = en.target.id; });
      if (current) { tocLinks.forEach(function (l) { l.classList.remove("is-on"); }); map[current].classList.add("is-on"); }
    }, { rootMargin: "-80px 0px -70% 0px" });
    heads.forEach(function (h) { io.observe(h); });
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
