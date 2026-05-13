# Contoso Warehouse

> Public sample repository for the **Contoso Sherpa** developer agent demo.

This repository contains:

1. **Public engineering documentation** at <https://marlenezw.github.io/contoso-warehouse/>
   — published with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
   and served as a GitHub Pages site.
2. **`inventory-api/`** — a small Flask app that simulates Contoso's flagship
   multi-tenant inventory API. Use it as the codebase the Sherpa agent reasons
   about.
3. **`seed/`** — JSON specs for sample issues and PRs plus a Python script that
   pushes them to a fresh GitHub repo via the REST API.

The companion private repo, **[contoso-sherpa](https://github.com/marlenezw/contoso-sherpa)**,
deploys the hosted LangChain agent to Microsoft Foundry and grounds answers in
the docs site published from this repo via **Bing Custom Grounding**.

## Pages site

The docs site is rebuilt and redeployed on every push to `main` by the
[deploy-docs.yml](.github/workflows/deploy-docs.yml) workflow.

Local preview:

```bash
uv sync
uv run mkdocs serve
```

## Sample repo flow (mirrors the original Sherpa demo)

```bash
# 1. Push the codebase
cd inventory-api
git init && git add . && git commit -m "Initial commit"
git branch -M main
git remote add origin git@github.com:<you>/contoso-inventory-api.git
git push -u origin main

# 2. Seed issues and PRs
cd ..
export GITHUB_PAT=ghp_...
export GITHUB_REPO=<you>/contoso-inventory-api
uv run python seed/seed_github_repo.py
```

The seed script is idempotent — re-running skips issues and PRs that already
exist (matched by title).
