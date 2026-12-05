#!/usr/bin/env python3
"""Compact Gitea context: open issues, open PRs and recent commits.

Prints a small table instead of a full API response. Use a read-only token for
this script; keep the write token for the release workflow. The token is read
from ``~/agents/token-gitea.md`` and never printed.

Usage:
  python3 tools/dev/gitea/context.py
  python3 tools/dev/gitea/context.py --limit 5
  python3 tools/dev/gitea/context.py --since 2026-12-01T00:00:00Z
  python3 tools/dev/gitea/context.py --json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_BASE = "http://localhost:3000/api/v1"
DEFAULT_REPO = "marc/flove"
TOKEN_FILE = Path.home() / "agents" / "token-gitea.md"


def read_token() -> str | None:
    """Return the first Gitea-looking token, or None. Never print it."""
    try:
        text = TOKEN_FILE.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None
    match = re.search(r"\b[0-9a-f]{40}\b", text)
    if match:
        return match.group(0)
    match = re.search(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]+\b", text)
    return match.group(0) if match else None


def get_json(url: str, token: str | None) -> object:
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/json")
    if token:
        req.add_header("Authorization", "token " + token)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compact_issues(items: list[dict]) -> list[dict]:
    out = []
    for item in items:
        out.append({
            "number": item.get("number"),
            "state": item.get("state"),
            "title": item.get("title", ""),
            "updated": (item.get("updated_at") or "")[:10],
        })
    return out


def compact_commits(items: list[dict]) -> list[dict]:
    out = []
    for item in items:
        message = ((item.get("commit") or {}).get("message") or "").splitlines()
        out.append({
            "sha": (item.get("sha") or "")[:7],
            "subject": message[0] if message else "",
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", default=DEFAULT_BASE)
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--since", help="ISO date/time for issues and PRs")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    token = read_token()
    base = args.base.rstrip("/")
    repo = urllib.parse.quote(args.repo, safe="/")
    query = {"state": "open", "limit": str(args.limit)}
    if args.since:
        query["since"] = args.since

    result: dict[str, object] = {"repo": args.repo}
    try:
        for kind, api_type in (("issues", "issues"), ("pulls", "pulls")):
            q = dict(query, type=api_type)
            url = f"{base}/repos/{repo}/issues?{urllib.parse.urlencode(q)}"
            result[kind] = compact_issues(get_json(url, token))
        url = f"{base}/repos/{repo}/commits?{urllib.parse.urlencode({'limit': args.limit, 'stat': 'false'})}"
        result["commits"] = compact_commits(get_json(url, token))
    except urllib.error.HTTPError as exc:
        print(f"gitea: HTTP {exc.code} for {exc.url.split('?')[0]}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"gitea: unreachable: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    for label, key in (("OPEN ISSUES", "issues"), ("OPEN PRS", "pulls")):
        items = result[key]
        print(f"{label} ({len(items)})")
        for item in items:
            print(f"  #{item['number']:<4} {item['state']:<6} {item['title']}  [{item['updated']}]")
    print(f"RECENT COMMITS ({len(result['commits'])})")
    for item in result["commits"]:
        print(f"  {item['sha']} {item['subject']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
