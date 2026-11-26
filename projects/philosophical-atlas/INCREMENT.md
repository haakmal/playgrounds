# Philosophical Atlas — Increment 01

## Changes
- Full-viewport graph replaces three-column application layout.
- Independent floating, collapsible discovery, references, and budget panels.
- Compact floating canvas actions; reduced graph node footprint.
- Compact node dots with unobtrusive labels; connections remain interactive.
- Existing mock sources, graph navigation, JSON export, and interaction controls retained.

## Apply
From the existing `philosophical-atlas` Git working directory:

```sh
git status --short
# Ensure working tree is clean before applying.
tar -xzf ~/Downloads/philosophical-atlas-increment-01.tar.gz
git diff --check
python3 -m http.server 8000
```

Open http://localhost:8000, test drag, zoom, select, expand, collapse, connect, search, panel toggles, and export. Stop server with Ctrl+C.

Then commit:

```sh
git add index.html INCREMENT.md
git commit -m "UI: full-canvas floating panels and compact nodes"
git tag v0.2.0
```

## Roll back
Before commit, use `git restore index.html` and `rm INCREMENT.md`. After commit, inspect `git log --oneline`, then use `git revert HEAD` to undo while preserving history. Avoid `git reset --hard` when local work is present.

## Notes
This prototype is offline and uses illustrative concept relationships. Usage cost remains a mock display.
