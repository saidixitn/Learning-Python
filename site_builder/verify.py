"""Check that every lesson's examples still print what the page says they print.

    python -m site_builder verify [PAGE.md ...]

Each page's ```python blocks run in order in one shared namespace (as on the site, where blocks
on a page share variables), in a fresh process with a temporary working folder. The output of
each block is compared with the Output block that follows it.

Not compared (the block still runs, so later blocks get its variables):
- blocks whose output the page calls a sample, or says will differ (timings, random values);
- blocks that read input() or use the network;
- blocks marked with <!-- verify: skip --> on the line before the ```python fence.
A page stops at its first block that needs a library that is not installed; the rest of the
page is reported as skipped. Tracebacks are compared on their last line only.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(
    r"(?P<pre>(?:[^\n]*\n){0,4})```python\n(?P<code>.*?)```\n(?:\s*\n)*"
    r"(?:(?P<label>[^\n]*[Oo]utput[^\n]*)\n\s*\n```[a-z]*\n(?P<out>.*?)```)?",
    re.S,
)
VARIES = re.compile(r"sample|will differ|may differ|differ on|vary|varies|your times|your numbers|different on your", re.I)
SKIP_CODE = re.compile(r"\binput\(|requests\.|httpx\.|urlopen|TestClient|uvicorn|pdb\.|breakpoint\(")

RUNNER = r'''
import contextlib, io, json, sys, traceback, os
blocks = json.loads(sys.stdin.read())
os.chdir(sys.argv[1])
ns = {"__name__": "__main__", "__file__": sys.argv[2]}
for i, code in enumerate(blocks):
    buf = io.StringIO(); err = None; missing = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "script.py", "exec"), ns)
        except ModuleNotFoundError as e:
            missing = e.name
        except BaseException as e:
            lines = traceback.format_exception_only(type(e), e)
            err = lines[-1].strip() if lines else type(e).__name__
    print(json.dumps({"out": buf.getvalue(), "err": err, "missing": missing}), file=sys.__stdout__, flush=True)
    if missing:
        break
'''


def normalise(text: str) -> str:
    text = re.sub(r"0x[0-9a-fA-F]+", "0x…", text)
    return "\n".join(line.rstrip() for line in text.strip("\n").split("\n"))


def last_line(text: str) -> str:
    lines = [l for l in text.strip().split("\n") if l.strip()]
    return re.sub(r" \(script\.py, line \d+\)$", "", lines[-1].strip()) if lines else ""


def check_page(page: Path) -> tuple[int, int, list[str]]:
    md = page.read_text(encoding="utf-8")
    items = []
    for m in BLOCK.finditer(md):
        code, out = m.group("code"), m.group("out")
        context = (m.group("pre") or "") + (m.group("label") or "")
        compare = (
            out is not None
            and "<!-- verify: skip -->" not in (m.group("pre") or "")
            and not VARIES.search(context)
            and not SKIP_CODE.search(code)
        )
        items.append((code, out if compare else None, md[: m.start("code")].count("\n") + 1))
    if not items:
        return 0, 0, []
    rel = page.parent.relative_to(ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / rel / "my-code"
        work.mkdir(parents=True)
        (Path(tmp) / "datasets").symlink_to(ROOT / "datasets")
        import json
        proc = subprocess.run(
            [sys.executable, "-c", RUNNER, str(work), str(work / "script.py")],
            input=json.dumps([c for c, _, _ in items]), capture_output=True, text=True, timeout=900,
            env={"MPLBACKEND": "Agg", "PYTHONHASHSEED": "0", "PATH": "/usr/bin:/bin", "HOME": tmp},
        )
    results = [json.loads(l) for l in proc.stdout.splitlines() if l.startswith("{")]
    problems, checked = [], 0
    for (code, expected, line), res in zip(items, results):
        if res["missing"]:
            problems.append(f"  skipped from line {line}: needs {res['missing']}")
            break
        if expected is None:
            continue
        checked += 1
        if "Traceback" in expected or (res["err"] and not res["out"]):
            if not res["err"] or last_line(res["err"]) != last_line(expected):
                problems.append(f"  line {line}: expected error {last_line(expected)!r}, got {res['err']!r}")
            continue
        if res["err"]:
            problems.append(f"  line {line}: raised {res['err']}")
        elif normalise(res["out"]) != normalise(expected):
            got, exp = normalise(res["out"]).split("\n"), normalise(expected).split("\n")
            diff = next((i for i, (a, b) in enumerate(zip(got, exp)) if a != b), min(len(got), len(exp)))
            problems.append(f"  line {line}: output differs at output line {diff + 1}: "
                            f"expected {exp[diff] if diff < len(exp) else '(end)'!r}, got {got[diff] if diff < len(got) else '(end)'!r}")
    if proc.returncode and not results:
        problems.append(f"  runner failed: {proc.stderr.strip()[-300:]}")
    failed = sum(1 for p in problems if not p.startswith("  skipped"))
    return checked, failed, problems


def main(argv: list[str]) -> int:
    pages = [Path(a).resolve() for a in argv] or sorted(
        [ROOT / "start-here" / "lesson.md", *ROOT.glob("week-*/day-*/lesson.md"), *ROOT.glob("dsa/topic-*/lesson.md")])
    total = failed = 0
    for page in pages:
        checked, bad, problems = check_page(page)
        total += checked
        failed += bad
        if problems:
            print(page.relative_to(ROOT))
            print("\n".join(problems))
    print(f"Verified {total} example outputs on {len(pages)} pages: {failed} differ")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
