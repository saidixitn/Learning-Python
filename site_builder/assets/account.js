/* Learning Python: accounts (Supabase email + password), saved progress, and the People board.
   - Visitors without an account never download the Supabase library: it loads only when a saved
     session exists, or on the Sign in and People pages.
   - Progress still lives in localStorage ("lp-done") so the site works signed out. When signed in,
     the same list is saved in public.profiles.done and the page you are reading in last_path. */
(function () {
  "use strict";
  var cfg = window.LP_CFG || {};
  var base = document.body.dataset.base || "/";
  var page = document.body.dataset.page;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var SDK = "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js";
  var PENDING = "lp-sync-pending";  // set while a progress change has not reached the server yet

  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function flag(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function hasStoredSession() {
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (/^sb-.+-auth-token$/.test(k)) return true; } } catch (e) {}
    return false;
  }

  var acct = $("[data-acct]");
  if (!cfg.url || !cfg.key) {
    // Accounts are not set up for this build: explain on the pages that need them, change nothing else.
    $$("[data-auth-off]").forEach(function (el) { el.hidden = false; });
    $$("[data-auth-on]").forEach(function (el) { el.hidden = true; });
    return;
  }

  var needsSdk = page === "login" || page === "people" || hasStoredSession() || /[#&?](access_token|code|error)=/.test(location.href);
  var db = null, user = null, profile = null;

  /* ---------- header: Sign in button, or the account menu ---------- */
  function paintHeader() {
    if (!acct) return;
    acct.hidden = false;
    if (!user) {
      if (page === "login") { acct.innerHTML = ""; return; }
      acct.innerHTML = '<a class="btn btn-sec btn-sm acct-in" href="' + base + 'login/?next=' + encodeURIComponent(location.pathname) + '">Sign in</a>';
      return;
    }
    var name = (profile && profile.display_name) || (user.user_metadata && user.user_metadata.display_name) || user.email.split("@")[0];
    acct.innerHTML =
      '<button class="avatar" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="acct-pop" title="' + esc(name) + '" data-acct-btn>' + esc(name.trim().charAt(0).toUpperCase() || "?") + "</button>" +
      '<div class="acct-pop" id="acct-pop" role="menu" hidden>' +
      '<div class="acct-who"><strong>' + esc(name) + '</strong><span>' + esc(user.email) + "</span></div>" +
      '<a role="menuitem" href="' + base + 'people/">People board</a>' +
      '<a role="menuitem" href="' + base + 'people/#me">My progress</a>' +
      '<button role="menuitem" type="button" data-signout>Sign out</button></div>';
    var btn = $("[data-acct-btn]", acct), pop = $("#acct-pop", acct);
    var setPop = function (open) { pop.hidden = !open; btn.setAttribute("aria-expanded", String(open)); };
    btn.addEventListener("click", function (e) { e.stopPropagation(); setPop(pop.hidden); });
    document.addEventListener("click", function (e) { if (!pop.hidden && !acct.contains(e.target)) setPop(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setPop(false); });
  }
  // Before the library loads, show a placeholder of the right size so the header does not jump.
  if (acct) {
    acct.hidden = false;
    acct.innerHTML = needsSdk && hasStoredSession() ? '<span class="avatar is-loading" aria-hidden="true"></span>'
      : page === "login" ? ""
      : '<a class="btn btn-sec btn-sm acct-in" href="' + base + 'login/?next=' + encodeURIComponent(location.pathname) + '">Sign in</a>';
  }
  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-signout]")) return;
    signOut();
  });

  function signOut() {
    if (!db) return;
    db.auth.signOut().finally(function () {
      // Progress is safe in the account; clear this browser so the next person starts clean.
      flag("lp-done", null); flag(PENDING, null);
      location.href = base;
    });
  }

  /* ---------- progress sync ---------- */
  function same(a, b) { return a.length === b.length && a.every(function (x, i) { return x === b[i]; }); }
  function union(a, b) { var s = {}; a.concat(b).forEach(function (x) { s[x] = 1; }); return Object.keys(s).sort(); }
  function here() {
    // Lesson and practice pages say where the learner is; other pages only refresh "last active".
    if (!document.body.dataset.day) return {};
    return { last_path: location.pathname.slice(0, 200), last_title: document.title.split(" | ")[0].slice(0, 200) };
  }

  function loadProfile(mergeLocal) {
    return db.from("profiles").select("id, display_name, done, last_path").eq("id", user.id).maybeSingle().then(function (r) {
      if (r.error) throw r.error;
      var local = window.LP ? window.LP.getDone() : [];
      var remote = (r.data && r.data.done || []).slice().sort();
      // Just signed in, or changes made here never reached the server: keep both. Otherwise the account wins.
      var merged = mergeLocal || flag(PENDING) ? union(local, remote) : remote;
      var patch = Object.assign({ last_seen: new Date().toISOString() }, here());
      if (!same(merged, remote)) patch.done = merged;
      if (window.LP && !same(merged, local.slice().sort())) window.LP.setDone(merged);
      if (!r.data) {
        var name = (user.user_metadata && user.user_metadata.display_name) || user.email.split("@")[0];
        patch.id = user.id; patch.display_name = name.slice(0, 40); patch.done = merged;
        return db.from("profiles").insert(patch).select("id, display_name, done").single();
      }
      return db.from("profiles").update(patch).eq("id", user.id).select("id, display_name, done").single();
    }).then(function (r) {
      if (r.error) throw r.error;
      profile = r.data; flag(PENDING, null);
      paintHeader();
      return profile;
    });
  }

  var saveTimer = null;
  document.addEventListener("lp:progress", function (e) {
    flag(PENDING, "1");
    if (!user) return;
    clearTimeout(saveTimer);
    var list = e.detail;
    saveTimer = setTimeout(function () {
      db.from("profiles").update({ done: list, last_seen: new Date().toISOString() }).eq("id", user.id).then(function (r) {
        if (!r.error) flag(PENDING, null);
        toast(r.error ? "Could not save progress. It will retry next time." : "Progress saved to your account");
      });
    }, 400);
  });

  function toast(text) {
    var t = $(".toast") || document.body.appendChild(Object.assign(document.createElement("div"), { className: "toast", role: "status" }));
    t.textContent = text; t.classList.add("is-on");
    clearTimeout(toast.timer); toast.timer = setTimeout(function () { t.classList.remove("is-on"); }, 2200);
  }

  /* ---------- boot ---------- */
  function loadSdk() {
    if (window.supabase && window.supabase.createClient) return Promise.resolve();
    return new Promise(function (ok, fail) {
      var s = document.createElement("script"); s.src = SDK; s.onload = ok; s.onerror = function () { fail(new Error("Could not load the sign-in library. Check your connection.")); };
      document.head.appendChild(s);
    });
  }

  if (!needsSdk) return;
  loadSdk().then(function () {
    db = window.supabase.createClient(cfg.url, cfg.key, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true } });
    db.auth.onAuthStateChange(function (event, session) {
      if (event === "PASSWORD_RECOVERY") showResetForm();
      if (event === "SIGNED_OUT") { user = null; profile = null; paintHeader(); }
    });
    return db.auth.getSession();
  }).then(function (r) {
    user = r.data.session ? r.data.session.user : null;
    paintHeader();
    var ready = user ? loadProfile(false).catch(function (e) { console.warn("profile sync:", e.message || e); }) : Promise.resolve();
    return ready.then(function () {
      if (page === "login") loginPage();
      if (page === "people") peoplePage();
    });
  }).catch(function (e) {
    var loading = $("[data-people-loading]");
    if (loading) { loading.hidden = false; loading.textContent = e.message || String(e); }
    var m = $("[data-auth-msg]");
    if (m) { m.hidden = false; m.className = "auth-msg err"; m.textContent = e.message || String(e); }
    if (acct) acct.innerHTML = "";
  });

  /* ---------- Sign in / Create account page ---------- */
  function nextUrl() {
    var n = new URLSearchParams(location.search).get("next") || "";
    // Only ever go back to a page of this site.
    return n.indexOf(base) === 0 && n.indexOf("//") < 0 && n.indexOf(base + "login") !== 0 ? n : base + "people/";
  }
  function friendly(err) {
    var m = (err && err.message) || String(err);
    if (/invalid login credentials/i.test(m)) return "That email and password do not match an account. Check them, or create an account.";
    if (/email not confirmed/i.test(m)) return "Confirm your email first: open the link we sent you, then sign in.";
    if (/already registered|already exists/i.test(m)) return "An account with this email already exists. Sign in instead.";
    if (/rate limit|too many/i.test(m)) return "Too many attempts. Wait a minute and try again.";
    if (/password should be at least|weak/i.test(m)) return "Use a longer password: at least 8 characters.";
    return m;
  }
  function msg(text, kind) {
    var m = $("[data-auth-msg]"); if (!m) return;
    m.hidden = !text; m.className = "auth-msg " + (kind || ""); m.textContent = text || "";
  }
  function busy(form, on, label) {
    var b = $("button[type=submit]", form);
    if (on) { b.dataset.label = b.textContent; b.textContent = label; } else if (b.dataset.label) b.textContent = b.dataset.label;
    b.disabled = on; $$("input", form).forEach(function (i) { i.disabled = on; });
  }
  function showTab(name) {
    $$("[data-auth-tab]").forEach(function (t) { t.setAttribute("aria-selected", String(t.dataset.authTab === name)); });
    $$("[data-auth-panel]").forEach(function (p) { p.hidden = p.dataset.authPanel !== name; });
    var f = $('[data-auth-panel="' + name + '"] input'); if (f) f.focus();
  }
  function showResetForm() {
    if (page !== "login") return;
    $$("[data-auth-tabs]").forEach(function (t) { t.hidden = true; });
    showTab("reset");
    msg("Choose a new password for your account.", "ok");
  }

  function loginPage() {
    var root = $("[data-login]"); if (!root) return;
    if (user && !/type=recovery/.test(location.hash)) {
      $("[data-auth-forms]").hidden = true;
      var done = $("[data-auth-done]"); done.hidden = false;
      $("[data-auth-name]", done).textContent = (profile && profile.display_name) || user.email;
      $("[data-auth-next]", done).href = nextUrl();
      return;
    }
    $$("[data-auth-tab]").forEach(function (t) { t.addEventListener("click", function () { msg(""); showTab(t.dataset.authTab); }); });
    if (location.hash === "#create") showTab("signup");

    $("#signin-form").addEventListener("submit", function (e) {
      e.preventDefault(); var f = e.target; msg(""); busy(f, true, "Signing in");
      db.auth.signInWithPassword({ email: f.email.value.trim(), password: f.password.value }).then(function (r) {
        if (r.error) throw r.error;
        user = r.data.user;
        return loadProfile(true);
      }).then(function () { location.href = nextUrl(); }).catch(function (err) { busy(f, false); msg(friendly(err), "err"); });
    });

    $("#signup-form").addEventListener("submit", function (e) {
      e.preventDefault(); var f = e.target; msg("");
      var name = f.display_name.value.trim();
      if (f.password.value !== f.password2.value) { msg("The two passwords are different. Type the same password twice.", "err"); return; }
      busy(f, true, "Creating account");
      db.auth.signUp({ email: f.email.value.trim(), password: f.password.value, options: { data: { display_name: name }, emailRedirectTo: location.origin + base + "login/" } }).then(function (r) {
        if (r.error) throw r.error;
        if (!r.data.session) {
          // Email confirmation is on: nothing to do until they click the link.
          busy(f, false); f.reset(); showTab("signin");
          msg("Almost done. We sent a confirmation link to your email. Open it, then sign in here.", "ok");
          return;
        }
        user = r.data.user;
        return loadProfile(true).then(function () { location.href = nextUrl(); });
      }).catch(function (err) { busy(f, false); msg(friendly(err), "err"); });
    });

    $("[data-forgot]").addEventListener("click", function () {
      var email = $("#signin-form").email.value.trim();
      if (!email) { msg("Type your email above first, then press \"Forgot password?\" again.", "err"); $("#signin-form").email.focus(); return; }
      db.auth.resetPasswordForEmail(email, { redirectTo: location.origin + base + "login/" }).then(function (r) {
        if (r.error) throw r.error;
        msg("If an account uses " + email + ", a link to choose a new password is on its way.", "ok");
      }).catch(function (err) { msg(friendly(err), "err"); });
    });

    $("#reset-form").addEventListener("submit", function (e) {
      e.preventDefault(); var f = e.target;
      if (f.password.value !== f.password2.value) { msg("The two passwords are different.", "err"); return; }
      busy(f, true, "Saving");
      db.auth.updateUser({ password: f.password.value }).then(function (r) {
        if (r.error) throw r.error;
        msg("Password changed. Taking you to the People board.", "ok");
        setTimeout(function () { location.href = base + "people/"; }, 900);
      }).catch(function (err) { busy(f, false); msg(friendly(err), "err"); });
    });
    if (/type=recovery/.test(location.hash)) showResetForm();
  }

  /* ---------- People board: everyone, and where they are now ---------- */
  function units() { try { return JSON.parse($("#lp-units").textContent); } catch (e) { return {}; } }
  function ago(iso) {
    var s = Math.max(0, (Date.now() - new Date(iso).getTime()) / 1000);
    if (s < 300) return "Active now";
    if (s < 3600) return Math.round(s / 60) + " min ago";
    if (s < 86400) return Math.round(s / 3600) + " h ago";
    if (s < 86400 * 30) return Math.round(s / 86400) + " d ago";
    return new Date(iso).toLocaleDateString();
  }
  function safePath(p) { return typeof p === "string" && p.indexOf(base) === 0 && p.indexOf("//") < 0 ? p : null; }

  function peoplePage() {
    var root = $("[data-people]"); if (!root) return;
    var loading = $("[data-people-loading]"); if (loading) loading.hidden = true;
    if (!user) { $("[data-people-out]").hidden = false; $("[data-people-in]").hidden = true; return; }
    $("[data-people-out]").hidden = true; $("[data-people-in]").hidden = false;
    var U = units(), rows = [], sortBy = "progress", q = "";
    var dayIds = Object.keys(U).filter(function (k) { return k[0] === "d"; }).sort();
    var dsaTotal = Object.keys(U).filter(function (k) { return k[0] === "a"; }).length;
    var count = window.LP ? window.LP.dayCount : function (l) { return l.filter(function (x) { return x[0] === "d"; }).length; };

    function shape(p) {
      var done = p.done || [];
      var days = count(done), dsa = done.filter(function (x) { return x[0] === "a"; }).length;
      var next = dayIds.filter(function (id) { return done.indexOf(id) < 0; })[0];
      return { p: p, days: days, dsa: dsa, next: next, pct: Math.round(days / 30 * 100), seen: new Date(p.last_seen).getTime(), me: p.id === user.id };
    }
    function paintStats() {
      var now = Date.now(), dayMs = 86400000;
      var stats = [
        [rows.length, rows.length === 1 ? "learner" : "learners"],
        [rows.filter(function (r) { return now - r.seen < dayMs; }).length, "active today"],
        [rows.filter(function (r) { return now - r.seen < 7 * dayMs; }).length, "active this week"],
        [rows.filter(function (r) { return r.days >= 30; }).length, "finished the course"]
      ];
      $("[data-people-stats]").innerHTML = stats.map(function (s) { return "<div><strong>" + s[0] + "</strong><span>" + s[1] + "</span></div>"; }).join("");
    }
    function paintMe() {
      var me = rows.filter(function (r) { return r.me; })[0], box = $("[data-people-me]");
      if (!me) { box.hidden = true; return; }
      box.hidden = false;
      var nextU = me.next && U[me.next];
      var go = nextU ? '<a class="btn btn-pri btn-sm" href="' + esc(base + nextU.path) + '">' + (me.days ? "Continue " : "Start ") + esc(nextU.label) + "</a>"
        : '<span class="tag green">Course complete</span>';
      var rank = rows.slice().sort(byProgress).indexOf(me) + 1;
      box.innerHTML =
        '<div class="me-txt"><span class="lbl">You</span><strong>' + esc(me.p.display_name) + "</strong>" +
        "<p>" + me.days + " of 30 days done &middot; " + me.dsa + " of " + dsaTotal + " DSA topics &middot; #" + rank + " of " + rows.length + "</p>" +
        '<div class="bar" aria-hidden="true"><i style="width:' + me.pct + '%"></i></div></div>' + go;
    }
    function byProgress(a, b) { return b.days - a.days || b.dsa - a.dsa || b.seen - a.seen; }
    function paintTable() {
      var list = rows.filter(function (r) { return !q || r.p.display_name.toLowerCase().indexOf(q) > -1; });
      list.sort(sortBy === "recent" ? function (a, b) { return b.seen - a.seen; }
        : sortBy === "name" ? function (a, b) { return a.p.display_name.localeCompare(b.p.display_name); } : byProgress);
      var ranked = rows.slice().sort(byProgress);
      $("[data-people-count]").textContent = list.length + (list.length === 1 ? " person" : " people");
      $("[data-people-body]").innerHTML = list.length ? list.map(function (r) {
        var p = r.p, path = safePath(p.last_path);
        var where = path ? '<a href="' + esc(path) + '">' + esc(p.last_title || path) + "</a>" : '<span class="muted">Not started yet</span>';
        var nextU = r.next && U[r.next];
        var active = Date.now() - r.seen < 300000;
        return '<tr' + (r.me ? ' class="is-me" id="me"' : "") + ">" +
          '<td class="t-rank">' + (ranked.indexOf(r) + 1) + "</td>" +
          '<td class="t-name"><span class="avatar sm" aria-hidden="true">' + esc(p.display_name.charAt(0).toUpperCase()) + "</span>" + esc(p.display_name) + (r.me ? ' <span class="tag blue">You</span>' : "") + "</td>" +
          '<td class="t-where">' + where + "</td>" +
          '<td class="t-prog"><div class="bar" title="' + r.pct + '%"><i style="width:' + r.pct + '%"></i></div><span>' + r.days + "/30</span>" +
          (nextU ? '<span class="muted small">Next: ' + esc(nextU.label) + "</span>" : '<span class="tag green">Done</span>') + "</td>" +
          '<td class="t-dsa">' + r.dsa + "/" + dsaTotal + "</td>" +
          '<td class="t-seen"><span class="tag ' + (active ? "green" : "gray") + ' status"><span class="dot"></span>' + esc(ago(p.last_seen)) + "</span></td></tr>";
      }).join("") : '<tr><td colspan="6" class="muted empty">' + (q ? "No one matches \u201c" + esc(q) + "\u201d." : "No learners yet.") + "</td></tr>";
      if (location.hash === "#me" && !paintTable.scrolled) { paintTable.scrolled = true; var me = $("#me"); if (me) me.scrollIntoView({ block: "center" }); }
    }
    function fetchAll() {
      var btn = $("[data-people-refresh]"); btn.disabled = true;
      return db.from("profiles").select("id, display_name, done, last_path, last_title, last_seen").order("last_seen", { ascending: false }).limit(2000).then(function (r) {
        btn.disabled = false;
        if (r.error) throw r.error;
        rows = r.data.map(shape);
        $("[data-people-err]").hidden = true;
        $("[data-people-updated]").textContent = "Updated " + new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
        paintStats(); paintMe(); paintTable();
      }).catch(function (e) {
        btn.disabled = false;
        var el = $("[data-people-err]"); el.hidden = false; el.textContent = "Could not load the board: " + (e.message || e);
      });
    }
    $("[data-people-filter]").addEventListener("input", function (e) { q = e.target.value.trim().toLowerCase(); paintTable(); });
    $("[data-people-sort]").addEventListener("change", function (e) { sortBy = e.target.value; paintTable(); });
    $("[data-people-refresh]").addEventListener("click", fetchAll);
    fetchAll();
    // Keep "where are they now" fresh while the board is open.
    setInterval(function () { if (!document.hidden) fetchAll(); }, 60000);
  }
})();
