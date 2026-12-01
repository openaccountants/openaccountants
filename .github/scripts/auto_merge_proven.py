#!/usr/bin/env python3
"""Merge only current, proven, unheld Guide PRs. Loaded from trusted main."""
import json
import os
import re
import subprocess
import sys

from name_check_hold import require_clear

REPO, CREATOR = os.environ["REPO"], os.environ.get("CREATOR", "").strip()
MARKS = ("oa/ledger-empty", "oa/changed-lines")

def gh(*args, check=True):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(r.stderr.strip())
    return r.stdout

def api(path):
    return json.loads(gh("api", "-H", "Accept: application/vnd.github+json", path))

def pages(path, key=None):
    out, page = [], 1
    while True:
        sep = "&" if "?" in path else "?"
        d = api(f"{path}{sep}per_page=100&page={page}")
        items = d[key] if key else d
        out += items
        if len(items) < 100: return out
        page += 1

def approved(text):
    if text is None: return False
    head = text.split("\n---", 2)[0] if text.startswith("---") else ""
    return bool(re.search(r"^reviewed_by:\s*\S", head, re.M) or re.search(r"^tier:\s*1\b", head, re.M))

def file_at(path, ref, allow_absent=False):
    r = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw",
                        f"repos/{REPO}/contents/{path}?ref={ref}"], capture_output=True, text=True)
    if r.returncode == 0:
        return r.stdout
    if allow_absent and "(HTTP 404)" in r.stderr:
        return None  # Only an explicitly added file may be absent from main.
    raise RuntimeError(f"could not read file state for {path} at {ref}")

def why_not(pr):
    n, head = pr["number"], pr["head"]["sha"]
    require_clear(api(f"repos/{REPO}/pulls/{n}"), head)
    if pr["draft"]: return "draft"
    if pr["base"]["ref"] != "main": return "not into main"
    if (pr["head"].get("repo") or {}).get("full_name") != REPO: return "from a fork"
    files = pages(f"repos/{REPO}/pulls/{n}/files")
    if not files: return "no files"
    for f in files:
        if not re.fullmatch(r"skills/[A-Za-z0-9._/-]+\.md", f["filename"]) or ".." in f["filename"]:
            return f"changes a non-skill file: {f['filename']}"
        if f["status"] in ("removed", "renamed"): return f"{f['status']} {f['filename']}"
        if approved(file_at(f["filename"], "main", allow_absent=f["status"] == "added")) or approved(file_at(f["filename"], head)):
            return f"approved skill {f['filename']} (goes to its accountant)"
    statuses = pages(f"repos/{REPO}/commits/{head}/statuses")
    for m in MARKS:
        latest = next((s for s in statuses if s["context"] == m), None)
        if not latest or latest["state"] != "success": return f"{m} not green"
        if (latest.get("creator") or {}).get("login") != CREATOR: return f"{m} not posted by the claims check"
    runs = pages(f"repos/{REPO}/commits/{head}/check-runs", "check_runs")
    runs = [r for r in runs if r["name"] != "merge"]
    if not runs: return "no checks ran"
    guard = next((r for r in runs if r["name"] == "guard-derived-trees"), None)
    if not guard or guard["status"] != "completed" or guard["conclusion"] != "success":
        return "required merge/name guard is not green"
    for r in runs:
        if r["status"] != "completed": return f"check {r['name']} still running"
        if r["conclusion"] not in ("success", "skipped", "neutral"): return f"check {r['name']} {r['conclusion']}"
    others = [s for s in statuses if not s["context"].startswith("oa/")]
    seen = set()
    for s in others:
        if s["context"] in seen: continue
        seen.add(s["context"])
        if s["state"] != "success": return f"status {s['context']} {s['state']}"
    full = api(f"repos/{REPO}/pulls/{n}")
    require_clear(full, head)
    if full.get("mergeable") is not True: return "GitHub says it cannot merge yet"
    if full["head"]["sha"] != head: return "new commit arrived"
    return None

def main():
    if not CREATOR:
        print("PROOF_STATUS_CREATOR is not set: merging nothing."); sys.exit(0)

    merged = []
    for pr in pages(f"repos/{REPO}/pulls?state=open&base=main"):
        try:
            reason = why_not(pr)
        except Exception as e:
            reason = f"error: {e}"
        if reason:
            print(f"#{pr['number']} waits: {reason}"); continue
        n, head = pr["number"], pr["head"]["sha"]
        if os.environ.get("DRY_RUN") == "1":
            print(f"#{n} WOULD MERGE ({head[:12]})"); continue
        before = api(f"repos/{REPO}/branches/main")["commit"]["sha"]
        gh("pr", "review", str(n), "-R", REPO, "--approve", "-b",
           "Proven: claim ledger empty and every changed line checked against official sources (oa/ledger-empty, oa/changed-lines).")
        # Approval is a separate API operation. A hold/head change during it
        # must still stop the merge; never trust the earlier listing/event.
        try:
            require_clear(api(f"repos/{REPO}/pulls/{n}"), head)
        except Exception as error:
            print(f"#{n} waits after review: {error}")
            continue
        r = subprocess.run(["gh", "pr", "merge", str(n), "-R", REPO, "--squash", "--match-head-commit", head],
                           capture_output=True, text=True)
        if r.returncode:
            print(f"#{n} merge refused: {r.stderr.strip()}"); continue
        print(f"#{n} merged ({head[:12]})")
        merged.append(before)
    if merged:
        gh("workflow", "run", "ingest-to-platform.yml", "-R", REPO, "--ref", "main", "-f", f"since_sha={merged[0]}")
        print("Ingest to platform started from", merged[0][:12])


if __name__ == "__main__":
    main()
