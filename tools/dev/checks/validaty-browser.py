#!/usr/bin/env python3
"""validaty-browser.py — real browser audits per app (Chrome headless).

One runner for the two browser-based accessibility passes that used to live in
separate scripts:

  --axe       axe-core 4.10.2 violations, with optional Markdown/JSON report
              (A11Y02; the cheap static gate stays ``validaty-static.py``)
  --keyboard  delegated-control keyboard walk-through (Enter/Space -> click)

Both passes use the same harness loader, routing catalog, Chrome invocation and
remote-asset neutralisation; only the harness and the result shape differ. The
harness HTML files stay separate.

Usage:
    python3 tools/dev/checks/validaty-browser.py --axe
    python3 tools/dev/checks/validaty-browser.py --axe --app goddy
    python3 tools/dev/checks/validaty-browser.py --axe --md report.md
    python3 tools/dev/checks/validaty-browser.py --keyboard --app wisy
    python3 tools/dev/checks/validaty-browser.py --keyboard --json out.json
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "apps" / "v1"))
from routing_paths import routing_path

HARNESSES = {
    "axe": ROOT / "tools/dev/checks/a11y-harness.html",
    "keyboard": ROOT / "tools/dev/checks/keyboard-harness.html",
}
PREFIXES = {"axe": ".__a11y-", "keyboard": ".__kb-"}
CHROME_CANDIDATES = ("google-chrome", "google-chrome-stable", "chromium",
                     "chromium-browser")
CHROME = None  # resolved in main() from --chrome or PATH
RESULT_RE = re.compile(r'<pre id="result">(.*?)</pre>', re.S)

REMOTE = re.compile(r'https?://')
LINK_REMOTE = re.compile(r'<link\b[^>]*href="https?://[^"]*"[^>]*>', re.I)
SRC_REMOTE = re.compile(r'(\bsrc=")https?://[^"]*(")', re.I)
POSTER_REMOTE = re.compile(r'(\bposter=")https?://[^"]*(")', re.I)
CSS_REMOTE = re.compile(r"url\(['\"]?https?://[^)]*\)", re.I)
ANY_REMOTE = re.compile(r'https?://(?!www\.w3\.org/)[^\s"\'<>)]+')


def routing_data() -> dict:
    return json.loads(routing_path(Path(__file__)).read_text(encoding="utf-8"))


def apps(only: str | None) -> list[tuple[str, Path]]:
    routing = routing_data()
    out = []
    for app in routing.get("apps", []):
        if only and app.get("id") != only:
            continue
        if not app.get("url", "").startswith("apps/"):
            continue          # flove apps only; project sites are out of scope
        path = ROOT / app["url"]
        if path.is_file():
            out.append((app["id"], path))
    return out


def local_copy(path: Path, mode: str) -> tuple[Path, Path | None]:
    """Pages that pull remote assets keep `load` pending offline, so the
    harness never injects its audit script. Audit a sibling copy with those
    requests neutralised; local assets and all markup stay as they are."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    if not REMOTE.search(text):
        return path, None
    cooked = LINK_REMOTE.sub("", text)
    cooked = SRC_REMOTE.sub(r"\1data:,\2", cooked)
    cooked = POSTER_REMOTE.sub(r"\1\2", cooked)
    cooked = CSS_REMOTE.sub("url(data:)", cooked)
    cooked = ANY_REMOTE.sub("data:,", cooked)
    fd, name = tempfile.mkstemp(prefix=PREFIXES[mode], suffix=path.suffix,
                                dir=path.parent)
    tmp = Path(name)
    if (ROOT / "apps") not in tmp.resolve().parents:
        os.close(fd)
        tmp.unlink(missing_ok=True)
        raise ValueError("temp copy escaped apps/: %s" % tmp)
    try:
        fh = os.fdopen(fd, "w", encoding="utf-8")
    except Exception:
        os.close(fd)
        tmp.unlink(missing_ok=True)
        raise
    try:
        with fh:
            fh.write(cooked)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
    return tmp, tmp


def _harness_result(mode: str, path: Path, budget: int, pending: tuple[str, ...]):
    profile = tempfile.mkdtemp()
    try:
        proc = subprocess.run(
            [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
             "--allow-file-access-from-files", "--disable-web-security",
             f"--user-data-dir={profile}", f"--virtual-time-budget={budget}",
             "--dump-dom",
             f"{HARNESSES[mode].as_uri()}?target={path.as_uri()}"],
            capture_output=True, text=True, timeout=120,
        )
    except subprocess.TimeoutExpired:
        return None, "timeout"
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    match = RESULT_RE.search(proc.stdout)
    if not match:
        return None, "no harness output"
    raw = html.unescape(match.group(1)).strip()
    if raw in pending or raw.startswith("ERR"):
        return None, raw
    try:
        return json.loads(raw), None
    except json.JSONDecodeError:
        return None, "unreadable harness output"


def run_axe(path: Path) -> tuple[list[dict], str | None]:
    data, error = _harness_result("axe", path, 15000, ("pending",))
    if error:
        return [], error
    return data if isinstance(data, list) else [], None


def run_keyboard(path: Path) -> tuple[dict | None, str | None]:
    data, error = _harness_result("keyboard", path, 12000, ("pending", "loaded"))
    if error:
        return None, error
    return data if isinstance(data, dict) else None, None


def audit(mode: str, app_id: str, path: Path):
    audit_path, cleanup = local_copy(path, mode)
    try:
        return (run_axe(audit_path) if mode == "axe"
                else run_keyboard(audit_path))
    finally:
        if cleanup is not None:
            cleanup.unlink(missing_ok=True)


def write_report(results: list[dict], total: int, skipped: list[str], out: str) -> None:
    counts: dict[str, dict] = {}
    for row in results:
        for violation in row["violations"]:
            key = violation["id"]
            count = counts.setdefault(key, {"rule": key, "impact": violation["impact"],
                                            "help": violation["help"], "nodes": 0,
                                            "apps": set()})
            count["nodes"] += violation["nodes"]
            count["apps"].add(row["app"])
    lines = [f"# Accessibility — axe-core audit ({len(results)} apps)", "",
             "Regenerate: `python3 tools/dev/checks/validaty-browser.py --axe --md "
             "development/tasks/a11y-report.md`. Chrome headless + axe 4.10.2; "
             "the static gate stays `tools/dev/checks/validaty-static.py`.", "",
             f"{total} violation nodes across {len(counts)} rules."
             + (f" Skipped (timeout): {', '.join(skipped)}." if skipped else "")]
    if counts:
        lines += ["", "| rule | impact | nodes | apps | help |", "|---|---|---:|---:|---|"]
        for count in sorted(counts.values(), key=lambda c: -c["nodes"]):
            lines.append(f"| `{count['rule']}` | {count['impact']} | {count['nodes']} | "
                         f"{len(count['apps'])} | {count['help']} |")
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"report → {out}", file=sys.stderr)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--axe", action="store_true", help="axe-core audit")
    ap.add_argument("--keyboard", action="store_true", help="keyboard walk-through")
    ap.add_argument("--app", help="audit one app id")
    ap.add_argument("--chrome", help="Chrome/Chromium binary (default: auto-detect on PATH)")
    ap.add_argument("--md", help="axe only: write a Markdown report")
    ap.add_argument("--json", help="write the raw results as JSON")
    args = ap.parse_args()
    if args.axe == args.keyboard:
        ap.error("choose exactly one of --axe / --keyboard")
    if args.md and not args.axe:
        ap.error("--md is only valid with --axe")
    mode = "axe" if args.axe else "keyboard"

    global CHROME
    if args.chrome:
        CHROME = shutil.which(args.chrome)
        if not CHROME:
            ap.error("--chrome %r not found or not executable" % args.chrome)
    else:
        CHROME = next((name for name in CHROME_CANDIDATES if shutil.which(name)), None)
        if not CHROME:
            ap.error("no Chrome/Chromium found on PATH; install one or pass --chrome")
    if args.app and args.app not in {a.get("id") for a in routing_data().get("apps", [])}:
        ap.error("unknown --app %r — not in tools/apps/routing.json" % args.app)

    results: list[dict] = []
    for app_id, path in apps(args.app):
        data, error = audit(mode, app_id, path)
        if mode == "axe":
            violations = data or []
            row = {"app": app_id, "violations": violations, "error": error,
                   "nodes": sum(v["nodes"] for v in violations)}
            flag = error or f"{len(violations)} rules / {row['nodes']} nodes"
        else:
            row = {"app": app_id, "error": error, "total": 0, "ok": 0, "fail": []}
            if data:
                row.update(data)
            flag = error or ("ok" if not row["fail"] else f"{len(row['fail'])} fail")
        results.append(row)
        if mode == "keyboard" and not error:
            flag = f"{row['ok']}/{row['total']} {flag}"
        print(f"{app_id:14s} {flag}", file=sys.stderr)

    if args.json:
        Path(args.json).write_text(json.dumps(results, indent=2), encoding="utf-8")

    if mode == "axe":
        ok = [r for r in results if not r.get("error")]
        skipped = [r["app"] for r in results if r.get("error")]
        total = sum(r["nodes"] for r in ok)
        print(f"\n{len(ok)} apps · {total} violation nodes"
              + (f" · skipped: {', '.join(skipped)}" if skipped else ""), file=sys.stderr)
        if args.md:
            write_report(ok, total, skipped, args.md)
        return 0

    failures = sum(len(r["fail"]) for r in results)
    print(f"\n{len(results)} apps · {failures} keyboard failure(s)", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
