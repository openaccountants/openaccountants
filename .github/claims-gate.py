#!/usr/bin/env python3
"""Claims gate: one required check that enforces "claims first" only where it applies.

Michael, 8 Dec 2026 ("fix"): no skill PR merges unless claims/<slug>.md is in
openaccountants/oa-claims and both oa/ledger-empty and oa/changed-lines are green
on the PR head. Michael, 11 Dec 2026 ("lock it"): make GitHub enforce it.

The two oa/ marks are posted only on skill PRs, so they cannot be required for
every PR directly. This script posts one commit status, oa/claims-gate, on a PR head:
  success  - the PR changes no skill text (derived rebuilds, workflows, tools,
             dependency bumps, pack READMEs, deletions), or both oa/ marks are green
  pending  - the PR changes skill text and the oa/ marks are missing or not green
For multiple Guides, both marks must also point to the same passing receipt
for each changed Guide on that head. A passing sibling cannot clear a hold.
It reads the GitHub API only; it never checks out or runs code from the PR.

Usage: claims-gate.py --pr N | --sha SHA | --all-open
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "openaccountants/openaccountants")
TOKEN = os.environ["GITHUB_TOKEN"]
CONTEXT = "oa/claims-gate"
MARKS = ("oa/ledger-empty", "oa/changed-lines")
# Only the claims check's own account counts (repository variable PROOF_STATUS_CREATOR,
# as in auto-merge-proven.yml). Anyone with write access can post a status with any name.
CREATOR = os.environ.get("PROOF_STATUS_CREATOR", "").strip()
SKILL_RE = re.compile(r"^skills/.+\.md$")
NOT_SKILLS = {"README.md", "COUNTRIES.md"}


def api(path, method="GET", body=None):
    url = path if path.startswith("https://") else f"https://api.github.com/{path.lstrip('/')}"
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"null"), r.headers
    except urllib.error.HTTPError as e:
        # A new Guide can be absent on the base. Missing API listings and
        # failed status writes must surface as errors in the reporting job.
        if e.code == 404 and method == "GET" and "/contents/" in path:
            return None, None
        raise


def paged(path):
    out, url = [], f"{path}{'&' if '?' in path else '?'}per_page=100"
    while url:
        data, headers = api(url)
        out += data
        nxt = re.search(r'<([^>]+)>;\s*rel="next"', (headers or {}).get("Link", "") or "")
        url = nxt.group(1) if nxt else None
    return out


def changed_skill_files(pr):
    """Skill files whose content at the PR head differs from the base branch now."""
    base = pr["base"]["ref"]
    changed = []
    for f in paged(f"repos/{REPO}/pulls/{pr['number']}/files"):
        path = f["filename"]
        if not SKILL_RE.match(path) or path.rsplit("/", 1)[-1] in NOT_SKILLS:
            continue
        if f["status"] == "removed":
            continue
        on_base, _ = api(f"repos/{REPO}/contents/{urllib.parse.quote(path)}?ref={urllib.parse.quote(base)}")
        if on_base and on_base.get("sha") == f.get("sha"):
            continue  # same bytes as the base branch: a rebuild carrying already-merged work
        changed.append(path)
    return changed


RECEIPT = re.compile(
    r"https://github\.com/openaccountants/oa-claims/blob/[0-9a-f]{40}/checks/([^/]+)\.json"
)


def proof_status(files, statuses):
    """Statuses are newest first on a single PR head. Keep both marks per Guide."""
    if not CREATOR:
        return "pending", "Needs claims: no trusted creator configured"
    latest, by_slug = {}, {}
    for status in statuses:
        mark = status.get("context")
        if mark not in MARKS or (status.get("creator") or {}).get("login") != CREATOR:
            continue
        latest.setdefault(mark, status["state"])
        match = RECEIPT.fullmatch(status.get("target_url") or "")
        if match:
            by_slug.setdefault(match[1], {}).setdefault(mark, status)
        elif len(files) > 1:
            # An unidentifiable retry might supersede any older Guide result.
            # Only complete pairs posted after it can count.
            break

    # Keep the existing head-wide requirement, including for single-Guide PRs.
    if any(latest.get(mark) != "success" for mark in MARKS):
        return "pending", "Needs claims: " + ", ".join(
            f"{mark.split('/')[1]}={latest.get(mark, 'missing')}" for mark in MARKS
        )
    if len(files) > 1:
        slugs = {path.rsplit("/", 1)[-1][:-3] for path in files}
        if len(slugs) != len(files):
            return "pending", "Needs claims: ambiguous duplicate Guide slug"
        for slug in sorted(slugs):
            results = by_slug.get(slug, {})
            for mark in MARKS:
                state = results.get(mark, {}).get("state", "missing")
                if state != "success":
                    return "pending", f"Needs claims: {slug} {mark}={state}"
            if len({results[m]["target_url"] for m in MARKS}) != 1:
                return "pending", f"Needs claims: {slug} checks refer to different receipts"
    return "success", f"Both claims checks green ({len(files)} skill file(s))"


def evaluate(pr):
    head = pr["head"]["sha"]
    files = changed_skill_files(pr)
    if not files:
        state, desc = "success", "No skill text changed; claims not needed"
    else:
        statuses = paged(f"repos/{REPO}/commits/{head}/statuses")
        state, desc = proof_status(files, statuses)
    api(f"repos/{REPO}/statuses/{head}", "POST",
        {"state": state, "context": CONTEXT, "description": desc[:140],
         "target_url": "https://github.com/openaccountants/oa-claims/blob/main/RUNBOOK.md"})
    print(json.dumps({"pr": pr["number"], "head": head, "state": state, "skill_files": files, "description": desc}))


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pr", type=int)
    g.add_argument("--sha")
    g.add_argument("--all-open", action="store_true")
    a = ap.parse_args()
    if a.pr:
        pr, _ = api(f"repos/{REPO}/pulls/{a.pr}")
        prs = [pr] if pr and pr["state"] == "open" else []
    else:
        # The commit-to-PR endpoint can omit fork contributions. Match the
        # current head in the open PR list, including pages after the first.
        prs = paged(f"repos/{REPO}/pulls?state=open")
        if a.sha is not None:
            prs = [p for p in prs if p["head"]["sha"] == a.sha]
    failures = 0
    for pr in prs:
        try:
            evaluate(pr)
        except Exception as e:  # one bad PR must not stop the rest
            failures += 1
            print(json.dumps({"pr": pr.get("number"), "error": str(e)}), file=sys.stderr)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
