# Philosophical Atlas — Increment 12

Applies after Increment 11. Overlay only; preserves Git history.

## Changes
- Node labels use title case for all words, including dotted initials (A. J. Ayer).
- Connected nodes dynamically reflow as new nodes appear; force relaxation stops after a bounded number of frames.
- Moving a node reflows its neighbors when released while preserving the moved position.
- Viewport toolbar includes an Arrange control for manual decluttering.
- Discover Hidden now lists only nodes deliberately hidden by the researcher, not items hidden by branch collapse or source filters.
- Philosophy category filter from Increment 11 remains unchanged; ordinary Wikipedia links still cannot enter the graph without passing it.

## Install
```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-12.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-12.tar.gz
git diff --check
node test_sources.js
python3 -m unittest -v test_server.py
python3 server.py
```
Open http://localhost:8000 and try Autonomy > successive expansions, then dragging nodes close together.
Try A. j. ayer; toggle sources, collapse a branch, manually hide a node and check Discover.

## Commit
```bash
git add index.html INCREMENT.md
git commit -m "UI: reflow concept graph and distinguish manual hiding"
git tag v0.4.3
```

## Rollback
```bash
git revert HEAD
```
