/* Learning Python: runs Python in the browser with Pyodide.
   - Lesson blocks on one page share variables, like a notebook (Reset clears them).
   - Practice editors and the Playground run each program fresh and save code locally.
   - Data files from the course are fetched only when the code mentions them. */
(function () {
  "use strict";
  var PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";
  var ROOT = "/home/pyodide/course";
  var base = document.body.dataset.base || "/";
  var cwd = (document.body.dataset.cwd || "").replace(/\/$/, "");
  var VER = ((document.currentScript && document.currentScript.src.match(/v=(\w+)/)) || [0, "1"])[1];
  var editorLib = null;
  function loadEditor() {
    if (!editorLib) editorLib = import(base + "assets/editor.js?v=" + VER).catch(function (e) { editorLib = null; throw e; });
    return editorLib;
  }
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var HELPER = [
    "import ast, builtins, io, os, sys, time, base64, linecache, traceback, warnings",
    "warnings.filterwarnings('ignore', message='.*non-interactive.*')",
    "warnings.filterwarnings('ignore', message='The x parameter as float')",
    "os.environ['MPLBACKEND'] = 'AGG'",
    "_lp_spaces = {}",
    "_lp_state = {'t0': 0.0, 'n': 0}",
    "_lp_emitted = set()",
    "_LP_LIMIT = 10.0",
    "def __lp_tick__():",
    "    s = _lp_state",
    "    s['n'] += 1",
    "    if s['n'] % 2000 == 0 and time.monotonic() - s['t0'] > _LP_LIMIT:",
    "        raise TimeoutError('the program ran for 10 seconds and was stopped')",
    "class _LPTick(ast.NodeTransformer):",
    "    def _loop(self, node):",
    "        self.generic_visit(node)",
    "        node.body.insert(0, ast.Expr(ast.Call(ast.Name('__lp_tick__', ast.Load()), [], [])))",
    "        return node",
    "    visit_For = visit_While = visit_AsyncFor = _loop",
    "_lp_orig_input = builtins.input",
    "def _lp_input(prompt=''):",
    "    try:",
    "        return _lp_orig_input(prompt)",
    "    finally:",
    "        _lp_state['t0'] = time.monotonic()",
    "builtins.input = _lp_input",
    "def _lp_emit(fig):",
    "    sys.stdout.flush()",
    "    buf = io.BytesIO()",
    "    with warnings.catch_warnings():",
    "        warnings.simplefilter('ignore')",
    "        _lp_savefig(fig, buf, format='png', dpi=100, bbox_inches='tight')",
    "    _lp_js_img(base64.b64encode(buf.getvalue()).decode())",
    "    _lp_emitted.add(id(fig))",
    "_lp_savefig = None",
    "def _lp_patch_mpl():",
    "    global _lp_savefig",
    "    if _lp_savefig is not None:",
    "        return",
    "    import matplotlib.figure as mf, matplotlib.pyplot as plt",
    "    _lp_savefig = mf.Figure.savefig",
    "    def savefig(self, fname, *a, **k):",
    "        r = _lp_savefig(self, fname, *a, **k)",
    "        if isinstance(fname, (str, os.PathLike)):",
    "            _lp_emit(self)",
    "        return r",
    "    mf.Figure.savefig = savefig",
    "    plt.show = lambda *a, **k: _lp_figs()",
    "def _lp_figs():",
    "    plt = sys.modules.get('matplotlib.pyplot')",
    "    if plt is None:",
    "        return",
    "    for num in plt.get_fignums():",
    "        fig = plt.figure(num)",
    "        if id(fig) not in _lp_emitted:",
    "            _lp_emit(fig)",
    "    plt.close('all')",
    "    _lp_emitted.clear()",
    "import json as _lp_json, re as _lp_re, types as _lp_types",
"_LP_SIMPLE = (int, float, bool, type(None), complex)",
"_LP_TIMING = _lp_re.compile(r'perf_counter|timeit|time\\.time|process_time|monotonic')",
"_LP_HEAVY = ('pandas', 'numpy', 'matplotlib', 'sklearn', 'seaborn', 'requests', 'fastapi', 'pydantic', 'scipy')",
"_lp_state['codes'] = frozenset()",
"def _lp_val(v):",
"    t = type(v)",
"    if t in _LP_SIMPLE:",
"        r = repr(v)",
"        return r if len(r) <= 40 else r[:37] + '...'",
"    if t is str:",
"        return repr(v) if len(v) <= 40 else repr(v[:37]) + '...'",
"    if t in (list, tuple, set, frozenset, dict):",
"        n = len(v)",
"        if n <= 8:",
"            flat = [x for kv in v.items() for x in kv] if t is dict else list(v)",
"            if all(type(x) in _LP_SIMPLE or (type(x) is str and len(x) <= 24) for x in flat):",
"                r = repr(v)",
"                if len(r) <= 70:",
"                    return r",
"        return f'{t.__name__} of {n} item' + ('' if n == 1 else 's')",
"    if isinstance(v, (_lp_types.ModuleType, _lp_types.FunctionType, _lp_types.BuiltinFunctionType, _lp_types.MethodType, type)):",
"        return None",
"    shape = getattr(v, 'shape', None)",
"    if shape == () and hasattr(v, 'item'):",
"        return repr(v.item())",
"    if isinstance(shape, tuple):",
"        return f'{t.__name__} of shape {shape}'",
"    if (t.__module__ or '').split('.')[0] in _LP_HEAVY:",
"        return f'{t.__name__} object'",
"    try:",
"        r = repr(v)",
"    except Exception:",
"        return f'{t.__name__} object'",
"    return r if len(r) <= 70 else r[:67] + '...'",
"def _lp_take(ns, keys, scope, hist):",
"    for k in keys:",
"        if k.startswith('_') or k == 'self':",
"            continue",
"        try:",
"            r = _lp_val(ns[k])",
"        except Exception:",
"            continue",
"        if r is None:",
"            continue",
"        h = hist.setdefault(k, {}).setdefault(scope, [[], 0])",
"        if not h[0] or h[0][-1] != r:",
"            h[1] += 1",
"            if len(h[0]) < 40:",
"                h[0].append(r)",
"            else:",
"                h[0][-1] = r",
"def _lp_snap(frame, names, hist):",
"    c = frame.f_code",
"    if c.co_name == '<module>':",
"        g = frame.f_globals",
"        _lp_take(g, [n for n in names if n in g], '', hist)",
"    elif not c.co_name.startswith('<'):",
"        loc = frame.f_locals",
"        _lp_take(loc, list(loc.keys()), c.co_qualname, hist)",
"class _LPOut(io.TextIOBase):",
"    encoding = 'utf-8'",
"    errors = 'strict'",
"    def writable(self):",
"        return True",
"    def isatty(self):",
"        return False",
"    def write(self, s):",
"        if not isinstance(s, str):",
"            raise TypeError(f'write() argument must be str, not {type(s).__name__}')",
"        line, f, codes = 0, sys._getframe(1), _lp_state['codes']",
"        while f is not None:",
"            if f.f_code in codes:",
"                line = f.f_lineno or 0",
"                break",
"            f = f.f_back",
"        _lp_js_out(s, line)",
"        return len(s)",
"_lp_out = _LPOut()",
"_lp_last_vars = '{}'",
    "def _lp_run(code, key, folder, fresh, mpl):",
    "    os.makedirs(folder, exist_ok=True)",
    "    os.chdir(folder)",
    "    if mpl:",
    "        _lp_patch_mpl()",
    "    if fresh or key not in _lp_spaces:",
    "        _lp_spaces[key] = {'__name__': '__main__', '__builtins__': builtins}",
    "    g = _lp_spaces[key]",
    "    g['__file__'] = os.path.join(folder, 'script.py')",
    "    g['__lp_tick__'] = __lp_tick__",
    "    linecache.cache['script.py'] = (len(code), None, code.splitlines(True), 'script.py')",
    "    _lp_state['t0'] = time.monotonic()",
    "    _lp_state['n'] = 0",
    "    hint = ''",
"    global _lp_last_vars",
"    hist, tool, mon, names = {}, None, getattr(sys, 'monitoring', None), set()",
"    real_out = sys.stdout",
"    try:",
"        tree = ast.fix_missing_locations(_LPTick().visit(ast.parse(code, 'script.py')))",
"        compiled = compile(tree, 'script.py', 'exec')",
"        codes, todo = [], [compiled]",
"        while todo:",
"            c = todo.pop()",
"            codes.append(c)",
"            todo.extend(k for k in c.co_consts if isinstance(k, _lp_types.CodeType))",
"        _lp_state['codes'] = frozenset(codes)",
"        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}",
"        if mon is not None and not _LP_TIMING.search(code):",
"            tool = next((i for i in (3, 4, 5) if mon.get_tool(i) is None), None)",
"        if tool is not None:",
"            mon.use_tool_id(tool, 'lp-values')",
"            budget = [4000]",
"            def on_line(c, line):",
"                budget[0] -= 1",
"                if budget[0] < 0:",
"                    return mon.DISABLE",
"                _lp_snap(sys._getframe(1), names, hist)",
"            def on_ret(c, off, val):",
"                if budget[0] < 0:",
"                    return mon.DISABLE",
"                _lp_snap(sys._getframe(1), names, hist)",
"            mon.register_callback(tool, mon.events.LINE, on_line)",
"            mon.register_callback(tool, mon.events.PY_RETURN, on_ret)",
"            for c in codes:",
"                mon.set_local_events(tool, c, mon.events.LINE | mon.events.PY_RETURN)",
"        sys.stdout = _lp_out",
"        exec(compiled, g)",
    "    except SystemExit:",
    "        pass",
    "    except BaseException as e:",
    "        sys.stdout.flush()",
    "        te = traceback.TracebackException(type(e), e, e.__traceback__)",
    "        te.stack = traceback.StackSummary.from_list([f for f in te.stack if f.filename == 'script.py'])",
    "        print(''.join(te.format()), file=sys.stderr, end='')",
    "        if isinstance(e, ModuleNotFoundError):",
    "            hint = f\"Check the spelling of '{e.name}'. If the spelling is right, it may be your own file or a library the browser cannot load: run this example on your computer (Day 12 setup).\"",
    "        elif isinstance(e, NameError) and not fresh:",
    "            hint = 'Check the spelling of the name, and that it is created or imported before this line. If an earlier example on this page creates it, run that one first.'",
    "        elif isinstance(e, EOFError):",
    "            hint = 'Input was cancelled.'",
    "        elif isinstance(e, TimeoutError) and 'was stopped' in str(e):",
    "            hint = 'A loop may never end. Check that its condition eventually becomes False, or that it reaches a break.'",
    "        elif isinstance(e, FileNotFoundError):",
    "            hint = 'Files you create here last until the page reloads. Course datasets load automatically when the code names them.'",
"    finally:",
"        sys.stdout = real_out",
"        if tool is not None:",
"            try:",
"                _lp_take(g, [n for n in names if n in g], '', hist)",
"            except Exception:",
"                pass",
"            for c in _lp_state['codes']:",
"                mon.set_local_events(tool, c, 0)",
"            mon.register_callback(tool, mon.events.LINE, None)",
"            mon.register_callback(tool, mon.events.PY_RETURN, None)",
"            mon.free_tool_id(tool)",
"        try:",
"            _lp_last_vars = _lp_json.dumps(hist)",
"        except Exception:",
"            _lp_last_vars = '{}'",
"        sys.stdout.flush()",
"        sys.stderr.flush()",
    "        try:",
    "            _lp_figs()",
    "        except Exception as e:",
    "            print('Could not draw the chart:', e, file=sys.stderr)",
    "    return hint"
  ].join("\n");

  var py = null, loading = null, busy = false, out = null, lastLine = "", outSize = 0;
  var decoder = new TextDecoder(), errDecoder = new TextDecoder();
  var files = null, written = {};
  var MAX_OUT = 200000;

  function write(text, cls, line) {
    if (!out || !text) return;
    lastLine = (lastLine + text).split("\n").pop();
    outSize += text.length;
    if (outSize > MAX_OUT && !cls) {
      if (outSize - text.length <= MAX_OUT) append("\n[Output cut off after 200,000 characters]\n", "hint");
      return;
    }
    append(text, cls, line);
  }
  function append(text, cls, line) {
    var last = out.lastChild;
    if (line) {
      // Output tagged with the code line that printed it: hovering it highlights that line.
      if (!cls && last && last.nodeType === 1 && last.dataset.l === String(line) && !last.className) { last.firstChild.data += text; return; }
      var t = document.createElement("span"); t.dataset.l = line; if (cls) t.className = cls; t.textContent = text; out.appendChild(t);
      return;
    }
    if (!cls && last && last.nodeType === 3) { last.data += text; return; }
    if (cls) { var s = document.createElement("span"); s.className = cls; s.textContent = text; out.appendChild(s); }
    else out.appendChild(document.createTextNode(text));
  }
  function status(text) { if (out) out.dataset.label = text; }
  function tick() { return new Promise(function (r) { requestAnimationFrame(function () { setTimeout(r, 0); }); }); }

  function loadScript(src) {
    return new Promise(function (res, rej) {
      var s = document.createElement("script"); s.src = src; s.onload = res;
      s.onerror = function () { rej(new Error("Could not download Python. Check your internet connection and try again.")); };
      document.head.appendChild(s);
    });
  }

  function boot() {
    if (loading) return loading;
    loading = loadScript(PYODIDE + "pyodide.js").then(function () {
      return window.loadPyodide({ indexURL: PYODIDE });
    }).then(function (p) {
      py = p;
      p.setStdout({ write: function (b) { write(decoder.decode(b, { stream: true })); return b.length; } });
      p.setStderr({ write: function (b) { write(errDecoder.decode(b, { stream: true }), "err"); return b.length; } });
      p.setStdin({ stdin: function () {
        var v = window.prompt(lastLine.trim() || "Your program is asking for input:");
        if (v === null) return null;
        write(v + "\n", "inp");
        return v + "\n";
      } });
      p.globals.set("_lp_js_out", function (text, line) { write(text, null, line); });
      p.globals.set("_lp_js_img", function (b64) {
        if (!out) return;
        var img = new Image(); img.alt = "Chart created by the code above"; img.src = "data:image/png;base64," + b64;
        out.appendChild(img); out.appendChild(document.createTextNode(""));
      });
      p.FS.mkdirTree(ROOT);
      p.runPython(HELPER);
      return p;
    }).catch(function (e) { loading = null; throw e; });
    return loading;
  }

  function dataFiles() {
    if (files) return Promise.resolve(files);
    return fetch(base + "assets/data-files.json").then(function (r) { return r.json(); }).then(function (d) { files = d; return d; });
  }

  function stageFiles(code, folder) {
    return dataFiles().then(function (list) {
      var jobs = Object.keys(list).filter(function (rel) {
        var name = rel.split("/").pop();
        return code.indexOf(name) > -1;
      }).map(function (rel) {
        var name = rel.split("/").pop();
        var done = written[rel] ? Promise.resolve(written[rel]) : fetch(base + rel).then(function (r) {
          if (!r.ok) throw new Error("Could not load " + rel);
          return r.arrayBuffer();
        }).then(function (buf) {
          var bytes = new Uint8Array(buf), path = ROOT + "/" + rel;
          py.FS.mkdirTree(path.slice(0, path.lastIndexOf("/")));
          py.FS.writeFile(path, bytes);
          written[rel] = bytes;
          return bytes;
        });
        return done.then(function (bytes) {
          // Also place the file next to the script when the code names it directly, e.g. open("orders.csv").
          if (new RegExp("[\"']" + name.replace(".", "\\.") + "[\"']").test(code)) {
            py.FS.mkdirTree(folder);
            py.FS.writeFile(folder + "/" + name, bytes);
          }
        });
      });
      return Promise.all(jobs);
    });
  }

  function needs(code) {
    var imp = function (m) { return new RegExp("^\\s*(?:import|from)\\s+" + m + "\\b", "m").test(code); };
    return {
      seaborn: imp("seaborn"),
      requests: imp("requests"),
      mpl: imp("matplotlib") || imp("seaborn") || /\.(plot|hist|boxplot)\s*\(/.test(code)
    };
  }

  function run(box) {
    if (busy) return;
    var btn = $(".cb.run", box), src = $("textarea.src", box);
    var code = src.value;
    var fresh = !!box.closest(".try") || box.hasAttribute("data-playground");
    var key = box.hasAttribute("data-playground") ? "playground" : fresh ? "try" : "page";
    var folder = ROOT + (cwd ? "/" + cwd : "");
    out = box.querySelector(".run-out");
    if (!out) { out = document.createElement("div"); out.className = "run-out"; out.setAttribute("aria-live", "polite"); box.appendChild(out); }
    out.textContent = ""; lastLine = ""; outSize = 0;
    busy = true; btn.disabled = true; btn.textContent = "Running";
    var n = needs(code);
    status(py ? "Preparing" : "Loading Python (first run only, about 10 MB)");
    boot().then(function () {
      status("Loading libraries");
      return py.loadPackagesFromImports(code, { messageCallback: function () {} });
    }).then(function () {
      var extra = [];
      if (n.mpl) extra.push("matplotlib");
      if (n.requests) extra.push("pyodide-http");
      if (n.seaborn) extra.push("micropip");
      return extra.length ? py.loadPackage(extra, { messageCallback: function () {} }) : null;
    }).then(function () {
      if (n.seaborn) return py.runPythonAsync("import micropip\nawait micropip.install('seaborn==0.13.2')");
    }).then(function () {
      if (n.requests) py.runPython("import pyodide_http\npyodide_http.patch_all()");
      return stageFiles(code, folder);
    }).then(function () {
      status("Running");
      return tick();
    }).then(function () {
      var t0 = performance.now();
      var hint = py.globals.get("_lp_run")(code, key, folder, fresh, n.mpl);
      write(decoder.decode());
      if (hint) write("\n" + hint + "\n", "hint");
      status("Output · " + Math.max(1, Math.round(performance.now() - t0)) + " ms");
      try { box._vars = JSON.parse(py.globals.get("_lp_last_vars")); } catch (e) { box._vars = null; }
      box._ranCode = code;
    }).catch(function (e) {
      write(String(e && e.message || e) + "\n", "err");
      status("Error");
    }).then(function () {
      busy = false; btn.disabled = false; btn.textContent = "Run";
      var ranOut = out; out = null;
      box.dispatchEvent(new CustomEvent("lp:ran", { bubbles: true, detail: { out: ranOut } }));
    });
  }

  /* editing */
  function autosize(t) { t.style.height = "auto"; t.style.height = Math.min(t.scrollHeight + 4, 640) + "px"; }
  function save(saveKey, value) {
    if (!saveKey) return;
    clearTimeout(save.timers[saveKey]);
    save.timers[saveKey] = setTimeout(function () { try { localStorage.setItem(saveKey, value); } catch (e) {} }, 300);
  }
  save.timers = {};
  /* Swap the plain textarea for a CodeMirror editor. The textarea stays the source of truth for Run and Copy. */
  function mountEditor(box, saveKey, minHeight) {
    if (box._ed) return Promise.resolve(box._ed);
    var t = $("textarea.src", box);
    return loadEditor().then(function (lib) {
      if (box._ed) return box._ed;
      var host = document.createElement("div"); host.className = "cm-host";
      t.before(host);
      box._ed = lib.createEditor(host, t.value, {
        minHeight: minHeight,
        onChange: function (v) { t.value = v; save(saveKey, v); },
        onRun: function () { run(box); }
      });
      t.hidden = true;
      box.classList.add("has-cm");
      return box._ed;
    });
  }
  function startEdit(box) {
    var t = $("textarea.src", box), e = $(".cb.edit", box);
    if (box.classList.contains("is-editing")) {
      // Second press: put the lesson's original example back.
      if (box._orig != null) { t.value = box._orig; if (box._ed) box._ed.value = box._orig; }
      if (e) { e.textContent = "Restored"; setTimeout(function () { e.textContent = "Restore"; }, 1200); }
      return;
    }
    if (box._orig == null) box._orig = t.value;
    box.classList.add("is-editing");
    if (e) { e.textContent = "Restore"; e.title = "Put the original example back"; }
    mountEditor(box, null).then(function (ed) { ed.focus(); }, function () { t.hidden = false; autosize(t); t.focus(); });
  }
  function bindEditor(t, saveKey) {
    t.addEventListener("keydown", function (e) {
      if (e.key === "Tab" && !e.shiftKey) {
        e.preventDefault();
        var s = t.selectionStart, end = t.selectionEnd;
        t.value = t.value.slice(0, s) + "    " + t.value.slice(end);
        t.selectionStart = t.selectionEnd = s + 4;
      } else if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
        e.preventDefault(); run(t.closest(".code"));
      }
    });
    var timer;
    t.addEventListener("input", function () {
      if (!t.closest(".playground")) autosize(t);
      if (saveKey) { clearTimeout(timer); timer = setTimeout(function () { try { localStorage.setItem(saveKey, t.value); } catch (e) {} }, 300); }
    });
  }

  /* practice: an editor under each exercise and the project */
  function addPracticeEditors() {
    if (document.body.dataset.kind !== "practice") return;
    var prose = $(".prose"); if (!prose) return;
    var heads = $$("h3, h2", prose);
    heads.forEach(function (h, i) {
      var title = h.textContent.trim();
      var isEx = h.tagName === "H3" && /^Exercise\s+\d+/i.test(title);
      var isProj = h.tagName === "H2" && /^Project/i.test(title);
      if (!isEx && !isProj) return;
      var end = h.nextElementSibling;
      while (end && end.nextElementSibling && !/^H[23]$/.test(end.nextElementSibling.tagName)) end = end.nextElementSibling;
      var keyName = "lp-code:" + location.pathname + ":" + (isProj ? "project" : title.match(/\d+/)[0]);
      var saved = null; try { saved = localStorage.getItem(keyName); } catch (e) {}
      var wrap = document.createElement("div"); wrap.className = "try";
      wrap.innerHTML = '<div class="code py runnable is-editing"><div class="code-bar"><span class="lang">' + (isProj ? "project.py" : "solution.py") +
        '</span><button class="cb copy" type="button">Copy</button><button class="cb run" type="button">Run</button></div><textarea class="src" spellcheck="false" aria-label="Your code for ' +
        title.replace(/"/g, "&quot;") + '"></textarea></div>';
      var t = $("textarea", wrap);
      t.value = saved !== null ? saved : "# " + title + "\n# Write your solution here, then press Run (or Ctrl+Enter).\n";
      (end || h).after(wrap);
      bindEditor(t, keyName); autosize(t);
      mountEditor($(".code", wrap), keyName).catch(function () {});
    });
  }

  /* playground */
  function setupPlayground() {
    var box = $("[data-playground]"); if (!box) return;
    var t = $("textarea.src", box), keyName = "lp-code:playground";
    var saved = null; try { saved = localStorage.getItem(keyName); } catch (e) {}
    t.value = saved !== null ? saved : [
      "import pandas as pd",
      "",
      "houses = pd.read_csv(\"datasets/house_prices.csv\")",
      "print(houses.shape)",
      "print(houses.head())",
      "",
      "# Your own code goes here. Press Run or Ctrl+Enter."
    ].join("\n");
    bindEditor(t, keyName);
    mountEditor(box, keyName, "420px").then(function (ed) { ed.focus(); }).catch(function () {});
    var EXAMPLES = {
      hello: 'name = "Asha"\ncity = "Pune"\nage = 24\n\nprint(f"{name} is {age} and lives in {city}.")\nprint(f"In five years, {name} will be {age + 5}.")',
      loops: 'prices = [120, 450, 80, 310, 99]\n\ntotal = 0\nfor price in prices:\n    if price > 100:\n        print(f"Rs. {price}: above Rs. 100")\n    total += price\n\nprint(f"Total: Rs. {total}")',
      dicts: 'stock = {"rice": 40, "dal": 12, "oil": 5}\nstock["sugar"] = 18\n\nfor item, qty in sorted(stock.items()):\n    status = "reorder" if qty < 10 else "ok"\n    print(f"{item:<6} {qty:>3}  {status}")',
      input: 'name = input("What is your name? ")\nage = int(input("How old are you? "))\n\nprint(f"Hello, {name}. Next year you will be {age + 1}.")',
      pandas: 'import pandas as pd\n\nhouses = pd.read_csv("datasets/house_prices.csv")\nprint(houses.shape)\nprint(houses.head())\nprint(houses.describe().round(1))',
      chart: 'import matplotlib.pyplot as plt\n\nepochs = [1, 2, 3, 4, 5, 6, 7, 8]\nloss = [0.92, 0.71, 0.55, 0.44, 0.36, 0.30, 0.25, 0.21]\n\nfig, ax = plt.subplots(figsize=(7, 4))\nax.plot(epochs, loss, marker="o")\nax.set_title("Training loss")\nax.set_xlabel("Epoch")\nax.set_ylabel("Loss")\nplt.show()',
      ml: 'import pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import mean_absolute_error\n\nhouses = pd.read_csv("datasets/house_prices.csv").dropna()\nfeatures = ["area_sqft", "bedrooms", "bathrooms", "age_years"]\n\nX = houses[features]\ny = houses["price_lakh"]\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\nmodel = LinearRegression().fit(X_train, y_train)\nerror = mean_absolute_error(y_test, model.predict(X_test))\nprint(f"Average error: Rs. {error:.1f} lakh")'
    };
    var pick = $("[data-pg-example]", box);
    pick.addEventListener("change", function () {
      var code = EXAMPLES[pick.value]; if (!code) return;
      t.value = code; save(keyName, code);
      if (box._ed) { box._ed.value = code; box._ed.focus(); }
      pick.value = "";
    });
    var clear = $("[data-pg-clear]", box);
    var undoText = null, undoTimer = null;
    clear.addEventListener("click", function () {
      if (undoText !== null) {
        // "Undo" was showing: bring the cleared code back.
        t.value = undoText; save(keyName, undoText);
        if (box._ed) box._ed.value = undoText;
        undoText = null; clearTimeout(undoTimer); clear.textContent = "Clear";
        return;
      }
      if (!t.value.trim()) return;
      undoText = t.value;
      t.value = ""; try { localStorage.setItem(keyName, ""); } catch (e) {}
      if (box._ed) { box._ed.value = ""; box._ed.focus(); } else t.focus();
      clear.textContent = "Undo";
      undoTimer = setTimeout(function () { undoText = null; clear.textContent = "Clear"; }, 6000);
    });
  }

  addPracticeEditors();
  setupPlayground();
  $$(".code.runnable textarea.src").forEach(function (t) { if (!t.closest(".try") && !t.closest(".playground")) bindEditor(t, null); });

  document.addEventListener("click", function (e) {
    var b = e.target.closest(".cb");
    if (!b) return;
    var box = b.closest(".code");
    if (b.classList.contains("run")) run(box);
    else if (b.classList.contains("edit")) startEdit(box);
  });
  var reset = $("[data-reset]");
  if (reset) reset.addEventListener("click", function () {
    if (py) py.runPython("_lp_spaces.pop('page', None)");
    $$(".prose .run-out").forEach(function (o) { o.remove(); });
    reset.textContent = "Cleared"; setTimeout(function () { reset.textContent = "Reset"; }, 1200);
  });
})();
