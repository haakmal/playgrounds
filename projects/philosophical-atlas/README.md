# Philosophical Atlas — Prototype 01

Static, offline-first UI exploration using illustrative philosophical data. No API credentials, external JavaScript libraries, or paid requests are required.

## Contents

- `index.html` — responsive, single-file prototype.
- `README.md` — local setup and incremental update workflow.

## Run

Open `index.html` in a browser, or from this folder run:

```sh
python3 -m http.server 8000
```

Then visit `http://localhost:8000`. Stop with `Ctrl+C`.

Try a suggested starting concept, drag nodes, pan empty canvas, scroll to zoom, expand/collapse concepts in the right panel, make user connections, inspect reference links, and export an exploration JSON file.

**Limitations:** content and relationships are demonstration-only. No persistent project storage, imported JSON, API connection, or verified source mappings. The budget is a visual placeholder, not a working limit.

## Establish version control

```sh
mkdir -p ~/Projects
cd ~/Projects
# Extract the downloaded archive here; this creates philosophical-atlas/
tar -xzf ~/Downloads/philosophical-atlas-v0.1.0.tar.gz
cd philosophical-atlas
git init
git add .
git commit -m "Baseline: Atlas UI prototype v0.1.0"
git tag v0.1.0
python3 -m http.server 8000
```

If Git asks for a name/email, set `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`, then commit again.

## Incremental updates — future deliveries

Every subsequent increment should ship as `philosophical-atlas-increment-XX.tar.gz` containing only changed files in a `philosophical-atlas/` directory, plus an `INCREMENT.md` explaining the changes.

Before applying a patch:

```sh
cd ~/Projects/philosophical-atlas
git status --short
# Commit or stash local changes before applying the increment.
git switch -c increment-XX
```

Preview before extracting:

```sh
tar -tzf ~/Downloads/philosophical-atlas-increment-XX.tar.gz
```

Extract from the parent directory so the archive overlays the existing folder:

```sh
cd ~/Projects
tar -xzf ~/Downloads/philosophical-atlas-increment-XX.tar.gz
cd philosophical-atlas
python3 -m http.server 8000
```

Test in your browser, then:

```sh
git diff --check
git diff
git add .
git commit -m "Atlas increment XX: description"
git tag increment-XX
```

Rollback before commit: `git restore .` (discards tracked working changes; be sure this is what you intend). If committed, use `git revert <commit-hash>` to retain history, or `git switch main` to return to the baseline branch. Do not use `git reset --hard` on unsaved work.

## Library convention

All release archives are intended for ChatGPT Library `/Philosophical Atlas`. TAR.GZ is preferred, with ZIP as a fallback. Full baselines and incremental overlays must have distinct filenames. Never overwrite an existing release in place.
