/* Learning Python: hover explanations beyond the glossary.
   1. Code: hover a built-in, method, keyword, module, operator, error name, slice, colon
      or f-string format code inside any Python example (or editor) to see what it does.
   2. Output: error names in output explain themselves; hovering a line of output lights up
      the code line that printed it, and hovering a code line lights up its output.
   3. Values: after Run, hovering a variable shows its value and the values it took.
   4. References: hovering a link to another day or section previews it.
   5. Diagrams: hovering a part of a diagram highlights the matching code nearby, and the
      reverse. Data: assets/pyref.json and assets/previews.json, fetched on first use. */
(function () {
  "use strict";
  var base = document.body.dataset.base || "/";
  var DAYS = (window.LP_CFG && window.LP_CFG.days) || {};
  var touch = window.matchMedia && window.matchMedia("(hover: none)").matches;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var fmt = function (s) { return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>"); };
  var HL = window.CSS && CSS.highlights && window.Highlight;

  /* ---------- data ---------- */
  var cache = {};
  function load(name) {
    if (!cache[name]) cache[name] = fetch(base + "assets/" + name).then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; });
    return cache[name];
  }
  var REF = null;
  load("pyref.json").then(function (d) { REF = d; });

  /* ---------- one tooltip for everything here ---------- */
  var tip = null, hideTimer = null, tipKey = null;
  function makeTip() {
    tip = document.createElement("div"); tip.className = "tip xtip"; tip.id = "x-tip"; tip.setAttribute("role", "tooltip"); tip.hidden = true;
    tip.addEventListener("mouseenter", function () { clearTimeout(hideTimer); });
    tip.addEventListener("mouseleave", function () { hide(150); });
    document.body.appendChild(tip);
  }
  function show(key, html, rect) {
    clearTimeout(hideTimer);
    if (!tip) makeTip();
    if (tipKey !== key) { tip.innerHTML = html; tipKey = key; }
    tip.hidden = false;
    var w = tip.offsetWidth, h = tip.offsetHeight, pad = 10;
    var left = Math.min(Math.max(pad, rect.left + rect.width / 2 - w / 2), window.innerWidth - w - pad);
    var below = rect.bottom + 8 + h < window.innerHeight || rect.top - 8 - h < 0;
    tip.style.left = left + window.scrollX + "px";
    tip.style.top = (below ? rect.bottom + 8 : rect.top - 8 - h) + window.scrollY + "px";
  }
  function hide(delay) {
    clearTimeout(hideTimer);
    hideTimer = setTimeout(function () { if (tip) tip.hidden = true; tipKey = null; }, delay || 0);
  }
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") hide(); });
  window.addEventListener("scroll", function () { if (!touch && tip && !tip.hidden) hide(); }, { passive: true });

  function card(title, kind, body, example, learn) {
    var ex = example ? '<p class="tip-ex"><span>Example</span> <code>' + esc(String(example).replace(/`/g, "")) + "</code></p>" : "";
    var links = learn && learn[1] ? '<div class="tip-links"><a href="' + esc(learn[1]) + '">Learn it in ' + esc(learn[0]) + " &rarr;</a></div>" : "";
    return '<strong class="tip-t">' + title + (kind ? '<span class="tip-k">' + esc(kind) + "</span>" : "") + "</strong>" + body + ex + links;
  }
  var p = function (s) { return '<p class="tip-m">' + fmt(s) + "</p>"; };
  function dayLink(id, hash, label) { return DAYS[id] ? [label, DAYS[id] + (hash || "")] : null; }

  /* ---------- a small Python tokenizer, one line at a time ---------- */
  var OPS = ["**=", "//=", ">>=", "<<=", "...", "->", ":=", "==", "!=", "<=", ">=", "**", "//", "+=", "-=", "*=", "/=", "%=", "&=", "|=", "^=", "@=",
    "<<", ">>", "+", "-", "*", "/", "%", "@", "<", ">", "=", "&", "|", "^", "~", "."];
  function tokenize(line) {
    var toks = [], i = 0, n = line.length, m;
    while (i < n) {
      var c = line[i], rest = line.slice(i);
      if (c === " " || c === "\t") { i++; continue; }
      if (c === "#") { toks.push({ t: "com", s: rest, a: i, b: n }); break; }
      if ((m = /^([rRbBuUfF]{0,2})("""|'''|"|')/.exec(rest))) {
        var pre = m[1], q = m[2], j = i + m[0].length, end = -1;
        while (j < n) {
          if (line[j] === "\\" && !/r/i.test(pre)) { j += 2; continue; }
          if (line.substr(j, q.length) === q) { end = j + q.length; break; }
          j++;
        }
        if (end < 0) end = n;
        toks.push({ t: "str", s: line.slice(i, end), a: i, b: end, f: /f/i.test(pre), body: i + m[0].length });
        i = end; continue;
      }
      if ((m = /^[A-Za-z_\u00c0-\uffff][\w\u00c0-\uffff]*/.exec(rest))) { toks.push({ t: "name", s: m[0], a: i, b: i + m[0].length }); i += m[0].length; continue; }
      if ((m = /^(?:0[xXoObB][\w]+|\d[\d_]*\.?[\d_]*(?:[eE][+-]?\d+)?j?|\.\d[\d_]*(?:[eE][+-]?\d+)?)/.exec(rest))) { toks.push({ t: "num", s: m[0], a: i, b: i + m[0].length }); i += m[0].length; continue; }
      var op = null;
      for (var k = 0; k < OPS.length; k++) if (rest.lastIndexOf(OPS[k], 0) === 0) { op = OPS[k]; break; }
      if (op) { toks.push({ t: "op", s: op, a: i, b: i + op.length }); i += op.length; continue; }
      toks.push({ t: "punct", s: c, a: i, b: i + 1 }); i++;
    }
    return toks;
  }
  // Placeholders inside a string: f-string {expr!r:spec}, .format() {0:>8}, or %-style %5.2f.
  function placeholders(tok) {
    var s = tok.s, out = [], i = tok.body - tok.a, depth = 0, start = -1;
    for (; i < s.length; i++) {
      var c = s[i];
      if (c === "{") {
        if (s[i + 1] === "{" && depth === 0) { i++; continue; }
        if (depth === 0) start = i;
        depth++;
      } else if (c === "}" && depth > 0) {
        depth--;
        if (depth === 0) out.push(parsePlace(s.slice(start, i + 1), tok.a + start));
      }
    }
    if (!out.length && !tok.f) {
      var re = /%(\(\w+\))?([-+ #0]*)(\d+)?(?:\.(\d+))?([diouxXeEfFgGcrsa%])/g, m;
      while ((m = re.exec(s))) if (m[5] !== "%") out.push({ a: tok.a + m.index, b: tok.a + m.index + m[0].length, pct: m, ea: -1, eb: -1, sa: tok.a + m.index, text: m[0] });
    }
    return out;
  }
  function parsePlace(text, at) {
    // Split "{expr!r:spec}" at the first ! or : that is not inside brackets or quotes.
    var depth = 0, q = null, cut = -1, conv = "", spec = null, eq = false;
    for (var i = 1; i < text.length - 1; i++) {
      var c = text[i];
      if (q) { if (c === q) q = null; continue; }
      if (c === "'" || c === '"') { q = c; continue; }
      if ("([{".indexOf(c) > -1) depth++;
      else if (")]}".indexOf(c) > -1) depth--;
      else if (depth === 0 && (c === ":" || (c === "!" && text[i + 1] !== "="))) { cut = i; break; }
    }
    var expr = text.slice(1, cut < 0 ? -1 : cut), rest = cut < 0 ? "" : text.slice(cut, -1);
    if (/=\s*$/.test(expr) && !/[=!<>]=\s*$/.test(expr)) eq = true;
    var m = /^!([rsa])/.exec(rest);
    if (m) { conv = m[1]; rest = rest.slice(2); }
    if (rest[0] === ":") spec = rest.slice(1);
    return { a: at, b: at + text.length, ea: at + 1, eb: at + 1 + expr.length, expr: expr, conv: conv, spec: spec, eq: eq, text: text };
  }

  /* ---------- explanations ---------- */
  var ALIGN = { "<": "left-aligned", ">": "right-aligned", "^": "centred", "=": "padding goes after the sign" };
  var TYPES = { f: "a number with a fixed number of decimal places", F: "a number with fixed decimal places", d: "a whole number", e: "scientific notation (like 1.5e+03)",
    E: "scientific notation", g: "a number in the shortest sensible form", G: "a number in the shortest sensible form", "%": "a percentage (multiplied by 100, with a % sign)",
    s: "text", x: "hexadecimal (base 16)", X: "hexadecimal in capitals", b: "binary (base 2)", o: "octal (base 8)", c: "the character with that code", n: "a number using local separators" };
  function specParts(spec) {
    var m = /^(?:(.)?([<>=^]))?([+\- ])?(z)?(#)?(0)?(\d+)?([,_])?(?:\.(\d+))?([bcdeEfFgGnosxX%])?$/.exec(spec);
    if (!m) return null;
    var parts = [];
    if (m[2]) parts.push(ALIGN[m[2]] + (m[1] && m[1] !== " " ? ", empty space filled with " + m[1] : ""));
    if (m[3] === "+") parts.push("always show a + or - sign");
    if (m[3] === " ") parts.push("a space in front of positive numbers");
    if (m[6]) parts.push("padded with zeros");
    if (m[7]) parts.push("at least " + m[7] + " characters wide" + (m[2] ? "" : " (numbers line up on the right, text on the left)"));
    if (m[8]) parts.push((m[8] === "," ? "commas" : "underscores") + " between thousands");
    if (m[9]) parts.push(/[eEfF%]/.test(m[10] || "") ? m[9] + " decimal place" + (m[9] === "1" ? "" : "s")
      : /[gG]/.test(m[10] || "") ? m[9] + " significant digits" : m[9] + " decimal places for a number, or at most " + m[9] + " characters for text");
    if (m[10]) parts.unshift("shown as " + TYPES[m[10]]);
    return parts;
  }
  function explainPlace(ph) {
    var learn = dayLink("d02", "#format-specifiers", "Day 2");
    if (ph.pct) {
      var m = ph.pct, parts = [];
      parts.push("shown as " + (m[5] === "s" || m[5] === "r" ? "text" : TYPES[m[5]] || m[5]));
      if (m[3]) parts.push("at least " + m[3] + " characters wide");
      if (m[4]) parts.push(m[4] + " decimal places");
      if (m[2] && m[2].indexOf("-") > -1) parts.push("left-aligned");
      if (m[2] && m[2].indexOf("0") > -1) parts.push("padded with zeros");
      return card("<code>" + esc(ph.text) + "</code>", "old-style placeholder", p("The `%` operator after the string puts a value here: " + parts.join(", ") + ".") +
        p("Modern code uses f-strings instead: `f\"{value:.2f}\"`."), null, learn);
    }
    var body = "";
    if (ph.eq) body += p("The `=` after the name prints the code and its value together, like `total=450`. Handy for debugging.");
    if (ph.conv) body += p({ r: "`!r` uses `repr()`: text keeps its quotes, so you can see spaces and the exact value.", s: "`!s` uses `str()`, the normal readable form.", a: "`!a` uses `ascii()`." }[ph.conv]);
    if (ph.spec) {
      var parts = specParts(ph.spec);
      body += parts ? p("After the colon, `" + ph.spec + "` means: " + parts.join("; ") + ".") : p("After the colon comes the format: `" + ph.spec + "`.");
    }
    if (!body) body = p(ph.expr ? "The value of `" + ph.expr.trim() + "` is placed in the text here." : "The next argument of `.format()` is placed here.");
    var sample = ph.spec && /\.\d+f$/.test(ph.spec) ? "f\"{3.14159:" + ph.spec.replace(/^.*?(\.\d+f)$/, "$1") + "}\"" : null;
    return card("<code>" + esc(ph.text) + "</code>", "format code", body, sample, learn);
  }
  function ordinal(n) { n = +n; return n + (n % 10 === 1 && n % 100 !== 11 ? "st" : n % 10 === 2 && n % 100 !== 12 ? "nd" : n % 10 === 3 && n % 100 !== 13 ? "rd" : "th"); }
  function explainSlice(inner, text) {
    var parts = inner.split(":").map(function (s) { return s.trim(); });
    var st = parts[0], sp = parts[1], step = parts.length > 2 ? parts[2] : "";
    var back = /^-/.test(step), msg;
    if (!st && !sp && step === "-1") msg = "The whole sequence, reversed: a copy that starts at the last item and ends at the first.";
    else if (!st && !sp && !step) msg = "A copy of the whole sequence.";
    else {
      var pos = function (v, stop) {
        if (/^-\d+$/.test(v)) return (stop ? "the " : "the ") + (v === "-1" ? "last item" : ordinal(v.slice(1)) + " item from the end");
        return /^\d+$/.test(v) ? "index " + v : "`" + v + "`";
      };
      var from = st ? pos(st) : back ? "the last item" : "the start";
      var to = sp ? pos(sp, true) + " (not included)" : back ? "the first item (included)" : "the end";
      var by = !step || step === "1" ? "" : step === "-1" ? ", going backwards" : back ? ", going backwards and taking every " + ordinal(step.slice(1)) + " item" : ", taking every " + ordinal(step) + " item";
      msg = "Takes the items from " + from + " up to " + to + by + ".";
    }
    return card("<code>" + esc(text) + "</code>", "slice", p(msg) + p("Remember: the start is included, the stop is not. A missing number means \"from the beginning\" or \"to the end\"."), null, dayLink("d05", "#3-slicing", "Day 5"));
  }
  function explainIndex(inner, text) {
    var v = inner.trim(), msg;
    if (/^-\d+$/.test(v)) msg = v === "-1" ? "The last item. Negative indexes count from the end." : "The " + ordinal(v.slice(1)) + " item from the end. Negative indexes count from the end.";
    else if (/^\d+$/.test(v)) msg = "The item at index " + v + ". Counting starts at 0, so this is the " + ordinal(+v + 1) + " item.";
    else if (/^["']/.test(v)) msg = "Looks up the key " + v + ": in a dictionary this gives its value, in a DataFrame the column with that name.";
    else return null;
    return card("<code>" + esc(text) + "</code>", "index", p(msg), null, dayLink("d05", "", "Day 5"));
  }
  // marks[1:3, 0:2] or df.loc[rows, cols]: one part for rows, one for columns (NumPy, pandas).
  function part2d(v) {
    v = v.trim();
    if (v === ":") return "all of them";
    if (/:/.test(v)) {
      var q = v.split(":"), a = q[0].trim(), b = q[1].trim();
      return (a ? "from " + a : "from the start") + " up to " + (b ? b + " (not included)" : "the end");
    }
    if (/^-?\d+$/.test(v)) return v === "-1" ? "only the last one" : "only number " + v + " (counting from 0)";
    if (/^\[/.test(v)) return "the ones listed in `" + v + "`";
    if (/[<>=!]=?|\s[&|]\s|^~/.test(v)) return "the ones where `" + v + "` is True";
    if (/^["']/.test(v)) return "the one named " + v;
    return "the ones chosen by `" + v + "`";
  }
  function explain2d(inner, text) {
    var parts = [], depth = 0, q = null, start = 0, msg;
    for (var i = 0; i < inner.length; i++) {
      var c = inner[i];
      if (q) { if (c === q) q = null; continue; }
      if (c === "'" || c === '"') q = c;
      else if ("([{".indexOf(c) > -1) depth++;
      else if (")]}".indexOf(c) > -1) depth--;
      else if (c === "," && depth === 0) { parts.push(inner.slice(start, i)); start = i + 1; }
    }
    parts.push(inner.slice(start));
    if (parts.length !== 2) return null;
    msg = "Rows: " + part2d(parts[0]) + ". Columns: " + part2d(parts[1]) + ".";
    return card("<code>" + esc(text) + "</code>", "rows, columns", p(msg) + p("The part before the comma picks rows, the part after it picks columns."), null, dayLink("d18", "", "Day 18"));
  }
  var COLON = {
    block: "A colon ends a line that starts a block (`if`, `for`, `def`, `class`...). The indented lines below it belong to that block.",
    dict: "Inside `{ }`, a colon separates a key from its value.",
    hint: "In a definition, `name: type` is a type hint: it tells readers and tools what kind of value to pass. Python does not check it.",
    lambda: "In a `lambda`, the colon separates the parameters from the expression that is returned."
  };
  function colonCard(kind) {
    var learn = { block: dayLink("d03", "", "Day 3"), dict: dayLink("d06", "", "Day 6"), hint: dayLink("d16", "", "Day 16"), lambda: dayLink("d05", "", "Day 5") }[kind];
    return card("<code>:</code>", "colon", p(COLON[kind]), null, learn);
  }

  function refCard(kind, key, rec, label) {
    // rec: [meaning, example, dayLabel, url] (errors: [meaning, fix, example, dayLabel, url])
    if (kind === "e") return card("<code>" + esc(key) + "</code>", "error", p(rec[0]) + '<p class="tip-m"><b>Usual fix:</b> ' + fmt(rec[1]) + "</p>", rec[2], rec[3] ? [rec[3], rec[4]] : null);
    return card("<code>" + esc(label || key) + "</code>", { b: "built-in", mod: "module", k: "keyword", o: "operator", i: "imported name" }[kind], p(rec[0]), rec[1], rec[2] ? [rec[2], rec[3]] : null);
  }
  function methodCard(name, senses) {
    var body = senses.length === 1 ? p(senses[0][1]) :
      '<ul class="tip-senses">' + senses.map(function (s) { return "<li><b>" + esc(s[0]) + ":</b> " + fmt(s[1]) + "</li>"; }).join("") + "</ul>";
    var first = senses[0];
    return card("<code>." + esc(name) + "()</code>", senses.length === 1 ? "method · " + first[0] : "method", body, first[2], first[3] ? [first[3], first[4]] : null);
  }
  function valuesCard(name, info, stale) {
    var scopes = Object.keys(info).sort(function (a, b) { return a === "" ? -1 : b === "" ? 1 : 0; });
    var body = scopes.map(function (sc) {
      var vals = info[sc][0], count = info[sc][1], shown = vals;
      if (vals.length > 8) shown = vals.slice(0, 4).concat(["…"], vals.slice(-3));
      else if (count > vals.length) shown = vals.slice(0, -1).concat(["…", vals[vals.length - 1]]);
      var where = sc ? "Inside <code>" + esc(sc) + "()</code>: " : "";
      if (count === 1) return '<p class="tip-m">' + where + "<code>" + esc(name) + " = " + esc(vals[0]) + "</code></p>";
      return '<p class="tip-m">' + where + "it took " + count + " values:</p><p class=\"tip-vals\">" +
        shown.map(function (v) { return v === "…" ? "<span>…</span>" : "<code>" + esc(v) + "</code>"; }).join(" <span>&rarr;</span> ") + "</p>";
    }).join("");
    return card("<code>" + esc(name) + "</code>", stale ? "value at your last run" : "value after the run", body, null, null);
  }

  var KW = /^(False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield)$/;
  // Returns {key, html, a, b} for the token at column col of a line, or null.
  function explain(line, col, box, cls) {
    var toks = tokenize(line), idx = -1;
    for (var i = 0; i < toks.length; i++) if (toks[i].a <= col && col < toks[i].b) { idx = i; break; }
    if (idx < 0) return null;
    var t = toks[idx], prev = toks[idx - 1], next = toks[idx + 1];
    if (t.t === "com" || cls === "comment") return null;
    if (t.t === "str") {
      var ph = placeholders(t).filter(function (x) { return x.a <= col && col < x.b; })[0];
      if (!ph) return null;
      if (!ph.pct && col >= ph.ea && col < ph.eb) {
        // Inside the {expression}: explain the name there, as in normal code.
        var inner = explain(ph.expr, col - ph.ea, box, "");
        if (inner) { inner.a += ph.ea; inner.b += ph.ea; }
        return inner;
      }
      return { key: "ph" + ph.a, html: explainPlace(ph), a: ph.a, b: ph.b };
    }
    if (cls === "string") return null;
    var R = REF || {};
    if (t.t === "name") {
      var vars = box && box._vars, s = t.s;
      if (prev && prev.s === "." && prev.t === "op") {
        // Names the course's own classes define (self.head in a linked list) are not library methods.
        var owner = toks[idx - 2];
        if ((owner && owner.s === "self") || userNames()[s]) return null;
        var senses = R.m && R.m[s];
        return senses ? { key: "m" + s, html: methodCard(s, senses), a: t.a, b: t.b } : null;
      }
      if (vars && vars[s] && !KW.test(s)) return { key: "v" + s + JSON.stringify(vars[s]).length, html: valuesCard(s, vars[s], box._ranCode !== currentCode(box)), a: t.a, b: t.b };
      if ((s === "match" || s === "case") && idx === 0 && /:\s*(#.*)?$/.test(line) && R.k && R.k[s]) return { key: "k" + s, html: refCard("k", s, R.k[s]), a: t.a, b: t.b };
      if (KW.test(s) && R.k && R.k[s]) return { key: "k" + s, html: refCard("k", s, R.k[s]), a: t.a, b: t.b };
      if (R.e && R.e[s]) return { key: "e" + s, html: refCard("e", s, R.e[s]), a: t.a, b: t.b };
      var isImport = toks[0] && /^(import|from)$/.test(toks[0].s);
      if (isImport && R.mod && R.mod[s]) return { key: "mod" + s, html: refCard("mod", s, R.mod[s]), a: t.a, b: t.b };
      if (R.b && R.b[s] && !(next && next.s === "=" && next.t === "op")) return { key: "b" + s, html: refCard("b", s, R.b[s], s + (next && next.s === "(" ? "()" : "")), a: t.a, b: t.b };
      if (R.mod && R.mod[s] && next && next.s === ".") return { key: "mod" + s, html: refCard("mod", s, R.mod[s]), a: t.a, b: t.b };
      if (R.i && R.i[s] && !userNames()[s]) return { key: "i" + s, html: refCard("i", s, R.i[s], s), a: t.a, b: t.b };
      if (s === "self" && R.k && R.k.self) return { key: "kself", html: refCard("k", s, R.k.self), a: t.a, b: t.b };
      return null;
    }
    if (t.t === "num") {
      if (/_/.test(t.s)) return { key: "n_", html: card("<code>" + esc(t.s) + "</code>", "number", p("Underscores make long numbers easier to read. Python ignores them: `" + t.s + "` is `" + t.s.replace(/_/g, "") + "`.")), a: t.a, b: t.b };
      if (/e/i.test(t.s) && !/^0x/i.test(t.s)) return { key: "ne" + t.s, html: card("<code>" + esc(t.s) + "</code>", "number", p("Scientific notation: `e` means \"times ten to the power of\". `" + t.s + "` is " + Number(t.s.replace(/_/g, "")).toLocaleString("en-IN") + ".")), a: t.a, b: t.b };
      return null;
    }
    if (t.t === "op") {
      if (t.s === ".") return null;
      var depth = 0;
      for (var j = idx - 1; j >= 0; j--) { if (")]}".indexOf(toks[j].s) > -1) depth--; else if ("([{".indexOf(toks[j].s) > -1) depth++; }
      if (t.s === "=" && depth > 0) return { key: "kwarg", html: card("<code>=</code>", "keyword argument", p("Inside the brackets of a call, `name=value` passes a value by name. In a `def` line it sets a default value, used when the caller leaves it out.")), a: t.a, b: t.b };
      var rec = R.o && R.o[t.s];
      return rec ? { key: "o" + t.s, html: refCard("o", t.s, rec), a: t.a, b: t.b } : null;
    }
    if (t.t === "punct") {
      var open = null, oi = -1, d = 0;
      for (var k = (t.s === "[" ? idx : idx - 1); k >= 0; k--) {
        var c = toks[k].s;
        if (k !== idx && (c === ")" || c === "]" || c === "}")) d++;
        else if (c === "(" || c === "[" || c === "{") { if (d === 0) { open = c; oi = k; break; } d--; }
      }
      if (t.s === "]") {
        // find the matching [
        var dd = 0;
        for (var q = idx; q >= 0; q--) { var cq = toks[q].s; if (cq === "]") dd++; else if (cq === "[" && --dd === 0) { open = "["; oi = q; break; } }
      }
      if (t.s === ":" || t.s === "[" || t.s === "]") {
        if (open === "[" && oi > 0 && /^(name|str|punct)$/.test(toks[oi - 1].t) && toks[oi - 1].s !== "," && toks[oi - 1].s !== "(" && toks[oi - 1].s !== "[" && toks[oi - 1].s !== "=") {
          var end = oi, dep = 0;
          for (var z = oi; z < toks.length; z++) { if ("([{".indexOf(toks[z].s) > -1) dep++; else if (")]}".indexOf(toks[z].s) > -1 && --dep === 0) { end = z; break; } }
          var innerTxt = line.slice(toks[oi].b, toks[end].a), text = line.slice(toks[oi].a, toks[end].b);
          var top = 0, hasColon = false;
          for (var y = oi + 1; y < end; y++) { if ("([{".indexOf(toks[y].s) > -1) top++; else if (")]}".indexOf(toks[y].s) > -1) top--; else if (toks[y].s === ":" && top === 0) hasColon = true; }
          var html = /,/.test(innerTxt) ? explain2d(innerTxt, text) : hasColon ? explainSlice(innerTxt, text) : explainIndex(innerTxt, text);
          return html ? { key: "sl" + toks[oi].a, html: html, a: toks[oi].a, b: toks[end].b } : null;
        }
        if (t.s !== ":") return null;
        if (open === "{") return { key: "cd", html: colonCard("dict"), a: t.a, b: t.b };
        if (toks.some(function (x, n) { return n < idx && x.s === "lambda"; }) && !toks.slice(0, idx).some(function (x) { return x.s === ":"; })) return { key: "cl", html: colonCard("lambda"), a: t.a, b: t.b };
        if (open === "(" && toks[0] && toks[0].s === "def") return { key: "ch", html: colonCard("hint"), a: t.a, b: t.b };
        if (!open && idx === toks.length - 1 || (!open && toks[idx + 1] && toks[idx + 1].t === "com")) return { key: "cb", html: colonCard("block"), a: t.a, b: t.b };
        if (!open && idx === 1 && toks[0].t === "name") return { key: "ch", html: colonCard("hint"), a: t.a, b: t.b };
      }
      return null;
    }
    return null;
  }
  window.LPX = { explain: explain, tokenize: tokenize }; // for checking from the console
  // Every name the page's own code defines (def name, class Name, self.name = ...).
  var USER = null;
  function userNames() {
    if (USER) return USER;
    USER = {};
    $$(".code.py pre, .code.py textarea.src").forEach(function (el) {
      var src = el.value != null ? el.value : el.textContent, m, re = /\b(?:def|class)\s+(\w+)|self\.(\w+)\s*(?::[^=\n]*)?=(?!=)/g;
      while ((m = re.exec(src))) USER[m[1] || m[2]] = 1;
    });
    return USER;
  }
  function currentCode(box) { var t = box && box.querySelector("textarea.src"); return t ? t.value : ""; }

  /* ---------- where is the pointer? (static code or the editor) ---------- */
  function caretAt(x, y) {
    if (document.caretPositionFromPoint) { var c = document.caretPositionFromPoint(x, y); return c && { node: c.offsetNode, off: c.offset }; }
    if (document.caretRangeFromPoint) { var r = document.caretRangeFromPoint(x, y); return r && { node: r.startContainer, off: r.startOffset }; }
    return null;
  }
  function textNodes(el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), out = [], n;
    while ((n = w.nextNode())) out.push(n);
    return out;
  }
  function rangeFor(el, a, b) {
    var nodes = textNodes(el), pos = 0, r = document.createRange(), started = false;
    for (var i = 0; i < nodes.length; i++) {
      var len = nodes[i].data.length;
      if (!started && a <= pos + len) { r.setStart(nodes[i], a - pos); started = true; }
      if (started && b <= pos + len) { r.setEnd(nodes[i], b - pos); return r; }
      pos += len;
    }
    return null;
  }
  function inside(rect, x, y, pad) { pad = pad || 2; return x >= rect.left - pad && x <= rect.right + pad && y >= rect.top - pad && y <= rect.bottom + pad; }
  // -> {box, line (1-based), text, col, rectFor(a,b), cls, lineEl}
  function locate(e) {
    var t = e.target;
    if (!t || !t.closest) return null;
    var cm = t.closest(".cm-content");
    if (cm) {
      var box = cm.closest(".code"), ed = box && box._ed;
      if (!ed || !ed.view) return null;
      var view = ed.view, pos = view.posAtCoords({ x: e.clientX, y: e.clientY });
      if (pos == null) return null;
      var ln = view.state.doc.lineAt(pos);
      return { box: box, line: ln.number, text: ln.text, col: pos - ln.from, cls: "",
        rectFor: function (a, b) {
          var s = view.coordsAtPos(ln.from + a, 1), f = view.coordsAtPos(ln.from + b, -1);
          return s && f ? { left: s.left, right: f.right, top: Math.min(s.top, f.top), bottom: Math.max(s.bottom, f.bottom), width: f.right - s.left, height: s.bottom - s.top } : null;
        } };
    }
    var lineEl = t.closest(".code.py pre .ln");
    if (!lineEl) return null;
    var c = caretAt(e.clientX, e.clientY);
    if (!c || !lineEl.contains(c.node)) return null;
    var col = 0, nodes = textNodes(lineEl);
    for (var i = 0; i < nodes.length && nodes[i] !== c.node; i++) col += nodes[i].data.length;
    col += c.node.nodeType === 3 ? c.off : 0;
    var span = (c.node.nodeType === 3 ? c.node.parentElement : c.node);
    var k = (span && span.className) || "";
    // Pygments classes: c* are comments, s* strings (si is the {..} of an f-string, sa its f prefix).
    var cls = /^c/.test(k) ? "comment" : /^(s|s[bcdehrx12]|dl)$/.test(k) ? "string" : "";
    return { box: lineEl.closest(".code"), line: +lineEl.dataset.l, text: lineEl.textContent, col: col, cls: cls, lineEl: lineEl,
      rectFor: function (a, b) { var r = rangeFor(lineEl, a, b); return r && r.getBoundingClientRect(); } };
  }

  /* ---------- code hover ---------- */
  var pending = null, moveFrame = 0, lastEvent = null, restTimer = null;
  function onMove(e) {
    lastEvent = e;
    if (moveFrame) return;
    moveFrame = requestAnimationFrame(function () { moveFrame = 0; handleMove(lastEvent); });
  }
  function handleMove(e) {
    var loc = locate(e);
    if (!loc) { linkLine(null, 0); hotDiagram(null, null); if (tipKey && tipKey.charAt(0) !== "@") hide(250); return; }
    linkLine(loc.box, loc.line);
    var cols = [loc.col, loc.col - 1], hit = null;
    for (var i = 0; i < cols.length && !hit; i++) {
      if (cols[i] < 0) continue;
      var ex = explain(loc.text, cols[i], loc.box, loc.cls);
      if (!ex) continue;
      var rect = loc.rectFor(ex.a, ex.b);
      if (rect && inside(rect, e.clientX, e.clientY)) hit = { ex: ex, rect: rect };
    }
    var word = null;
    if (!hit) {
      var toks = tokenize(loc.text);
      for (var j = 0; j < toks.length; j++) if (toks[j].a <= loc.col && loc.col < toks[j].b && /^(name|num)$/.test(toks[j].t)) word = toks[j].s;
    }
    hotDiagram(loc.box, hit ? loc.text.slice(hit.ex.a, hit.ex.b) : word);
    if (!hit) { if (tipKey && tipKey.charAt(0) !== "@") hide(250); return; }
    var key = loc.line + ":" + hit.ex.key;
    if (tipKey === key) { clearTimeout(hideTimer); return; }
    clearTimeout(restTimer);
    restTimer = setTimeout(function () { show(key, hit.ex.html, hit.rect); }, tipKey ? 60 : 180);
  }
  if (!touch) document.addEventListener("mousemove", onMove, { passive: true });
  else document.addEventListener("click", function (e) {
    if (e.target.closest(".cm-content") || !e.target.closest(".code.py pre")) return;
    var loc = locate(e); if (!loc) return;
    var ex = explain(loc.text, loc.col, loc.box, loc.cls);
    if (ex) { var r = loc.rectFor(ex.a, ex.b); if (r) show(loc.line + ":" + ex.key, ex.html, r); }
    else hide();
  });
  document.addEventListener("click", function (e) { if (tip && !tip.hidden && !e.target.closest(".tip, .code.py pre, .xerr, a")) hide(); });

  /* ---------- output <-> code lines ---------- */
  var lit = [];
  function clearLit() { lit.forEach(function (el) { el.classList.remove("is-lit"); }); lit = []; }
  function codeLineEl(box, n) {
    if (box._ed && box.classList.contains("has-cm") && box.querySelector(".cm-content")) {
      var view = box._ed.view;
      if (n < 1 || n > view.state.doc.lines) return null;
      var dom = view.domAtPos(view.state.doc.line(n).from).node;
      dom = dom.nodeType === 3 ? dom.parentElement : dom;
      return dom && dom.closest(".cm-line");
    }
    return box.querySelector("pre .ln[data-l=\"" + n + "\"]");
  }
  var litKey = "";
  function linkLine(box, n, fromOut) {
    var key = box ? (box.id || (box.id = "cb" + Math.random().toString(36).slice(2, 8))) + ":" + n + (fromOut ? "o" : "") : "";
    if (key === litKey) return;
    litKey = key; clearLit();
    if (!box || !n || !box._ranCode || box._ranCode !== currentCode(box)) return;
    var outs = $$(".run-out [data-l=\"" + n + "\"]", box);
    if (!outs.length && !fromOut) return;
    var el = codeLineEl(box, n);
    if (el) outs.push(el);
    outs.forEach(function (o) { o.classList.add("is-lit"); lit.push(o); });
  }
  document.addEventListener("mouseover", function (e) {
    var o = e.target.closest && e.target.closest(".run-out [data-l]");
    if (o) linkLine(o.closest(".code"), +o.dataset.l, true);
    else if (litKey && litKey.slice(-1) === "o") linkLine(null, 0);
  });

  /* ---------- error names in output ---------- */
  var ERR = /\b([A-Z][A-Za-z]*(?:Error|Exception|Warning)|KeyboardInterrupt|StopIteration|SystemExit)\b/g;
  function markErrors(root) {
    textNodes(root).forEach(function (n) {
      if (n.parentElement.closest(".xerr")) return;
      var s = n.data, m, last = 0, frag = null;
      ERR.lastIndex = 0;
      while ((m = ERR.exec(s))) {
        frag = frag || document.createDocumentFragment();
        frag.appendChild(document.createTextNode(s.slice(last, m.index)));
        var sp = document.createElement("span"); sp.className = "xerr"; sp.dataset.e = m[1]; sp.textContent = m[1]; sp.tabIndex = 0;
        frag.appendChild(sp); last = m.index + m[0].length;
      }
      if (frag) { frag.appendChild(document.createTextNode(s.slice(last))); n.parentNode.replaceChild(frag, n); }
    });
  }
  function markTraceLines(out) {
    // 'File "script.py", line 3' -> hovering "line 3" lights up that line of code.
    $$(".err", out).forEach(function (el) {
      textNodes(el).forEach(function (n) {
        var re = /(File "script\.py", )(line (\d+))/g, s = n.data, m, last = 0, frag = null;
        while ((m = re.exec(s))) {
          frag = frag || document.createDocumentFragment();
          frag.appendChild(document.createTextNode(s.slice(last, m.index + m[1].length)));
          var sp = document.createElement("span"); sp.dataset.l = m[3]; sp.className = "tb-line"; sp.textContent = m[2];
          frag.appendChild(sp); last = m.index + m[0].length;
        }
        if (frag) { frag.appendChild(document.createTextNode(s.slice(last))); n.parentNode.replaceChild(frag, n); }
      });
    });
  }
  $$(".code.out pre, .code.plain pre").forEach(markErrors);
  document.addEventListener("lp:ran", function (e) {
    var out = e.detail && e.detail.out;
    if (out) { markTraceLines(out); markErrors(out); }
    litKey = "";
  });
  function errTip(el) {
    load("pyref.json").then(function (R) {
      var rec = R.e && R.e[el.dataset.e];
      var html = rec ? refCard("e", el.dataset.e, rec) : card("<code>" + esc(el.dataset.e) + "</code>", "error", p("The name of the error Python raised. The text after the colon says what went wrong; the traceback above shows where."), null, dayLink("d07", "", "Day 7"));
      show("@e" + el.dataset.e, html, el.getBoundingClientRect());
    });
  }
  document.addEventListener("mouseover", function (e) {
    var el = e.target.closest && e.target.closest(".xerr");
    if (el && !touch) errTip(el);
    else if (el === null && tipKey && tipKey.indexOf("@e") === 0 && !(e.target.closest && e.target.closest(".tip"))) hide(250);
  });
  document.addEventListener("focusin", function (e) { if (e.target.classList && e.target.classList.contains("xerr")) errTip(e.target); });
  document.addEventListener("click", function (e) { var el = e.target.closest && e.target.closest(".xerr"); if (el && touch) errTip(el); });

  /* ---------- previews of other days and sections ---------- */
  var prevTimer = null;
  function previewFor(a) {
    var href = a.getAttribute("href");
    if (!href || a.classList.contains("term") || /^(mailto:|javascript:)/i.test(href)) return null;
    var url;
    try { url = new URL(href, location.href); } catch (e) { return null; }
    if (url.origin !== location.origin || url.pathname.indexOf(base) !== 0) return null;
    return url;
  }
  document.addEventListener("mouseover", function (e) {
    if (touch) return;
    var a = e.target.closest && e.target.closest(".prose a[href], .tip-links a[href]");
    if (!a || a.closest(".tip")) { clearTimeout(prevTimer); return; }
    var url = previewFor(a);
    if (!url) return;
    clearTimeout(prevTimer);
    prevTimer = setTimeout(function () {
      load("previews.json").then(function (P) {
        var page = P[url.pathname]; if (!page) return;
        var id = decodeURIComponent(url.hash.slice(1)), sec = id && page.h[id];
        if (url.pathname === location.pathname && !sec) return;
        var html = '<strong class="tip-t">' + esc(page.t) + (sec ? '<span class="tip-sec">' + esc(sec[0]) + "</span>" : "") + "</strong>" +
          p((sec && sec[1]) || page.s || "") + '<div class="tip-links"><a href="' + esc(a.getAttribute("href")) + '">' + (url.pathname === location.pathname ? "Go to section" : "Open") + " &rarr;</a></div>";
        show("@p" + url.pathname + url.hash, html, a.getBoundingClientRect());
      });
    }, 280);
    a.addEventListener("mouseleave", function leave() { clearTimeout(prevTimer); if (tipKey && tipKey.indexOf("@p") === 0) hide(200); a.removeEventListener("mouseleave", leave); });
  });

  /* ---------- diagrams <-> code ---------- */
  function sectionOf(el) {
    // The elements between the h2 before el and the next h2 (same lesson section).
    var prose = el.closest(".prose"); if (!prose) return [];
    var top = el; while (top.parentElement !== prose) top = top.parentElement;
    var out = [top], s = top.previousElementSibling;
    while (s && s.tagName !== "H2") { out.unshift(s); s = s.previousElementSibling; }
    s = top.nextElementSibling;
    while (s && s.tagName !== "H2") { out.push(s); s = s.nextElementSibling; }
    return out;
  }
  var hotEls = [];
  function clearHot() { hotEls.forEach(function (el) { el.classList.remove("is-hot"); }); hotEls = []; if (HL) CSS.highlights.delete("lp-dg"); }
  var isWord = function (s) { return /^[\w.]+$/.test(s); };
  function codeStrings(textEls) {
    var out = [];
    textEls.forEach(function (t) { $$("tspan.dg-m", t).forEach(function (s) { var v = s.textContent.trim(); if (v && out.indexOf(v) < 0) out.push(v); }); });
    return out;
  }
  function highlightCode(blocks, strings) {
    if (!HL || !strings.length) return;
    var ranges = [];
    blocks.forEach(function (pre) {
      var nodes = textNodes(pre), text = "", starts = [];
      nodes.forEach(function (n) { starts.push(text.length); text += n.data; });
      strings.forEach(function (s) {
        var re = new RegExp((isWord(s) ? "(?<![\\w.])" : "") + s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + (isWord(s) ? "(?![\\w])" : ""), "g"), m;
        while ((m = re.exec(text)) && ranges.length < 200) {
          var a = m.index, b = a + m[0].length, r = document.createRange(), i = 0;
          while (i + 1 < starts.length && starts[i + 1] <= a) i++;
          r.setStart(nodes[i], a - starts[i]);
          var k = i; while (k + 1 < starts.length && starts[k + 1] < b) k++;
          r.setEnd(nodes[k], b - starts[k]);
          ranges.push(r);
        }
      });
    });
    if (!ranges.length) return;
    var h = new Highlight();
    ranges.forEach(function (r) { h.add(r); });
    CSS.highlights.set("lp-dg", h);
  }
  function textsUnder(svg, shape) {
    var bb;
    try { bb = shape.getBBox(); } catch (e) { return []; }
    var vb = svg.viewBox && svg.viewBox.baseVal;
    if (!bb.width || !bb.height || (vb && bb.width * bb.height > vb.width * vb.height * 0.4)) return [];
    return $$("text", svg).filter(function (t) {
      var b = t.getBBox(), cx = b.x + b.width / 2, cy = b.y + b.height / 2;
      return cx >= bb.x && cx <= bb.x + bb.width && cy >= bb.y && cy <= bb.y + bb.height;
    });
  }
  document.addEventListener("mouseover", function (e) {
    var fig = e.target.closest && e.target.closest("figure.dg");
    if (!fig) return;
    var svg = fig.querySelector("svg"), t = e.target.closest("text");
    var texts = t ? [t] : /^(rect|path|ellipse|circle|polygon)$/.test(e.target.tagName) ? textsUnder(svg, e.target) : [];
    clearHot();
    var strings = codeStrings(texts);
    if (!strings.length) return;
    texts.forEach(function (x) { x.classList.add("is-hot"); hotEls.push(x); });
    var blocks = [];
    sectionOf(fig).forEach(function (el) { $$(".code pre", el).forEach(function (pre) { blocks.push(pre); }); if (el.matches && el.matches(".code")) blocks.push(el.querySelector("pre")); });
    highlightCode(blocks.filter(Boolean), strings);
  });
  document.addEventListener("mouseout", function (e) {
    var fig = e.target.closest && e.target.closest("figure.dg");
    if (fig && !(e.relatedTarget && fig.contains(e.relatedTarget))) clearHot();
  });
  var hotFrom = "";
  function hotDiagram(box, word) {
    var key = box && word ? (box.id || "") + word : "";
    if (key === hotFrom) return;
    hotFrom = key;
    if (!key) { if (hotEls.length && !document.querySelector("figure.dg:hover")) clearHot(); return; }
    clearHot();
    var figs = [];
    sectionOf(box).forEach(function (el) { if (el.matches("figure.dg")) figs.push(el); $$("figure.dg", el).forEach(function (f) { figs.push(f); }); });
    var re = new RegExp("(^|[^\\w.])" + word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "($|[^\\w])");
    figs.forEach(function (f) {
      $$("text", f).forEach(function (t) {
        if ($$("tspan.dg-m", t).some(function (s) { return re.test(s.textContent); })) { t.classList.add("is-hot"); hotEls.push(t); }
      });
    });
  }
})();
