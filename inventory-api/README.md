# Contoso Inventory API (sample repo)

A small, intentionally simple Flask app that stands in for the real Contoso
Inventory API in the Sherpa demos. The point isn't the code — it's that this
repo has a believable shape (an `api/` package, an `sdk/` directory, a
`docs/` directory) so issues and PRs against it feel realistic.

## How to use this with Sherpa

1. **Create a new (private) GitHub repository** under your own account, e.g.
   `your-handle/contoso-inventory-api`.
2. **Push this directory** as the initial commit:

   ```bash
   cd sample-repo/contoso-inventory-api
   git init && git add . && git commit -m "Initial commit"
   git remote add origin git@github.com:<you>/contoso-inventory-api.git
   git push -u origin main
   ```

3. **Seed issues and PRs.** From the repo root:

   ```bash
   export GITHUB_PAT=ghp_...        # PAT with `repo` scope
   export GITHUB_REPO=<you>/contoso-inventory-api
   uv run python sample-repo/seed/seed_github_repo.py
   ```

   The seed script creates ~18 issues and ~6 PRs (against a `seed/*` branch
   so your `main` stays clean). All seed content is in
   [`seed/issues.json`](../seed/issues.json) and [`seed/prs.json`](../seed/prs.json).

4. **Point Sherpa at the repo** when you chat with the agent, e.g.
   "Triage `your-handle/contoso-inventory-api#5`" or
   "Group open issues in `your-handle/contoso-inventory-api` by area and chart it".

## What's in here

- `api/` — three Flask blueprints that mirror the real API surface (`stock`,
  `sync`, `reconcile`). Just enough code to make PRs touching them feel real.
- `sdk/python/` and `sdk/node/` — placeholder "hello world" SDK examples
  referenced by onboarding issues.
- `docs/` — minimal API reference and a quickstart skeleton.
- `openapi.yaml` — a stub OpenAPI spec.

None of this is meant to run as production code. The seed issues and PRs
reference real lines and filenames so Sherpa can ground triage in something
concrete.
