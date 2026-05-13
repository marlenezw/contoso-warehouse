"""Seed a fresh GitHub repo with sample issues and PRs for the Sherpa demo.

Usage:
    export GITHUB_PAT=ghp_...        # PAT with `repo` scope
    export GITHUB_REPO=<owner>/<repo-name>   # must already exist and be empty (or have a default branch)
    uv run python sample-repo/seed/seed_github_repo.py

Behaviour:
- Reads ``issues.json`` and ``prs.json`` from the same directory.
- Creates each issue with the listed title/body/labels (creating missing labels).
- Creates each PR by:
    * branching from the default branch,
    * writing/overwriting one file on the new branch,
    * opening a PR back to the default branch.
- Skips issues/PRs whose title already exists (idempotent re-runs).

This script is intentionally small — it uses the GitHub REST API via httpx so
it has no extra dependencies beyond what's already in this repo.
"""

from __future__ import annotations

import base64
import json
import os
import sys
from pathlib import Path

import httpx

API = "https://api.github.com"
SEED_DIR = Path(__file__).parent


def _client() -> httpx.Client:
    pat = os.environ.get("GITHUB_PAT")
    if not pat:
        sys.exit("Set GITHUB_PAT to a token with `repo` scope.")
    return httpx.Client(
        base_url=API,
        headers={
            "Authorization": f"Bearer {pat}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        timeout=30,
    )


def _repo() -> str:
    repo = os.environ.get("GITHUB_REPO")
    if not repo or "/" not in repo:
        sys.exit("Set GITHUB_REPO to '<owner>/<name>'.")
    return repo


def _ensure_labels(client: httpx.Client, repo: str, labels: set[str]) -> None:
    existing = {l["name"] for l in client.get(f"/repos/{repo}/labels?per_page=100").json()}
    for label in labels - existing:
        client.post(f"/repos/{repo}/labels", json={"name": label, "color": "ededed"})
        print(f"  created label: {label}")


def _existing_issue_titles(client: httpx.Client, repo: str) -> set[str]:
    titles: set[str] = set()
    page = 1
    while True:
        resp = client.get(f"/repos/{repo}/issues?state=all&per_page=100&page={page}")
        data = resp.json()
        if not data:
            break
        titles.update(item["title"] for item in data)
        page += 1
    return titles


def create_issues(client: httpx.Client, repo: str) -> None:
    issues = json.loads((SEED_DIR / "issues.json").read_text())
    all_labels: set[str] = set()
    for it in issues:
        all_labels.update(it.get("labels", []))
    _ensure_labels(client, repo, all_labels)

    existing = _existing_issue_titles(client, repo)
    for it in issues:
        if it["title"] in existing:
            print(f"  skip (exists): {it['title']}")
            continue
        resp = client.post(
            f"/repos/{repo}/issues",
            json={"title": it["title"], "body": it["body"], "labels": it.get("labels", [])},
        )
        resp.raise_for_status()
        print(f"  created issue: {it['title']}")


def _default_branch(client: httpx.Client, repo: str) -> str:
    return client.get(f"/repos/{repo}").json()["default_branch"]


def _branch_sha(client: httpx.Client, repo: str, branch: str) -> str:
    return client.get(f"/repos/{repo}/git/ref/heads/{branch}").json()["object"]["sha"]


def _branch_exists(client: httpx.Client, repo: str, branch: str) -> bool:
    return client.get(f"/repos/{repo}/git/ref/heads/{branch}").status_code == 200


def create_prs(client: httpx.Client, repo: str) -> None:
    prs = json.loads((SEED_DIR / "prs.json").read_text())
    default = _default_branch(client, repo)
    base_sha = _branch_sha(client, repo, default)
    existing = _existing_issue_titles(client, repo)  # issues + PRs share the namespace

    for pr in prs:
        if pr["title"] in existing:
            print(f"  skip (exists): {pr['title']}")
            continue

        branch = pr["branch"]
        if not _branch_exists(client, repo, branch):
            client.post(
                f"/repos/{repo}/git/refs",
                json={"ref": f"refs/heads/{branch}", "sha": base_sha},
            ).raise_for_status()

        # Get current file sha if it exists (so we can update rather than create).
        file_path = pr["file_path"]
        get_resp = client.get(f"/repos/{repo}/contents/{file_path}", params={"ref": branch})
        file_sha = get_resp.json().get("sha") if get_resp.status_code == 200 else None

        put_body = {
            "message": f"seed: {pr['title']}",
            "content": base64.b64encode(pr["file_content"].encode()).decode(),
            "branch": branch,
        }
        if file_sha:
            put_body["sha"] = file_sha
        client.put(f"/repos/{repo}/contents/{file_path}", json=put_body).raise_for_status()

        resp = client.post(
            f"/repos/{repo}/pulls",
            json={"title": pr["title"], "head": branch, "base": default, "body": pr["body"]},
        )
        if resp.status_code >= 300:
            print(f"  PR failed for {pr['title']}: {resp.status_code} {resp.text}")
            continue
        print(f"  created PR: {pr['title']}")


def main() -> None:
    repo = _repo()
    with _client() as client:
        print(f"Seeding {repo} ...")
        print("Issues:")
        create_issues(client, repo)
        print("PRs:")
        create_prs(client, repo)
        print("Done.")


if __name__ == "__main__":
    main()
