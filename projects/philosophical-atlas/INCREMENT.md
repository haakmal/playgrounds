# Philosophical Atlas - Increment 04

Requires Increment 03 (v0.3.1) applied to the baseline project.

## Changes
- Right-hand floating workspace stacks Concept / Reference above Collection. Each panel opens/collapses independently.
- Collector uses available rail height with internal scroll and can be maximised over the canvas; close by toggle, backdrop, or Escape.
- Node action controls reduced from ~32-34px to ~22px. Controls: blue explore/collapse, charcoal return, green collect, red remove. Labels appear on hover/focus and SVG titles are available.
- Viewport toolbar includes labelled hover/focus hints and monochrome hover feedback.
- Existing example concepts, reference links, export, pan/zoom, node dragging and collection combinations preserved.

## Apply
```sh
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-04.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-04.tar.gz
git diff --check
python3 -m http.server 8000
```
Visit http://localhost:8000. Confirm the collector scrolls with several collected concepts; maximise/minimise it; close via Escape or backdrop; collapse and reopen each panel separately; test all node controls and toolbar hover hints. Stop the server with Ctrl+C.

## Commit
```sh
git add index.html INCREMENT.md
git commit -m "UI: stack research panels and compact node actions"
git tag v0.3.2
```

## Rollback
After committing, use `git revert HEAD` to undo the increment without discarding history. Before committing, use `git restore index.html INCREMENT.md` for tracked files (note: untracked INCREMENT.md may need to be deleted manually). Check `git status` before applying a later patch.

## Validation
Static HTML and JavaScript syntax were checked; no browser automation was available in this runtime. No APIs or external libraries are used.
