# Philosophical Atlas — Increment 02

Requires: baseline v0.1.0 + Increment 01 (v0.2.0).

## Interface changes
- Explore/collapse, return, and collect controls are attached to the selected graph node.
- Removed the Pin position control. Node positions remain manually draggable.
- Replaced research-relationship drawing with a collapsible research collection.
- Collected concepts form pair and triple combinations for exploratory searches.
- SEP and Wikipedia search links are discovery queries, not corroboration.
- Direct reference links remain in the reference inspector.
- Research JSON export now includes collected concept IDs.

## Apply
From the existing project root, with a clean Git worktree:

```bash
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-02.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-02.tar.gz
git diff --check
python3 -m http.server 8000
```

Open http://localhost:8000 . Stop the server with Ctrl+C.

## Commit
```bash
git add index.html INCREMENT.md
git commit -m "UI: contextual node actions and research collector"
git tag v0.3.0
```

## Rollback
Before committing: `git restore index.html` and `rm -f INCREMENT.md` if it was newly added.
After committing: `git revert HEAD` (preserves history).

## Verification checklist
- Select a node: Explore, Return, and Collect buttons appear around it.
- Explore and collapse operate without inspector buttons.
- Selecting a second node and using Return revisits the previous selection.
- Collect free will, determinism, and causation; check the combinations and sources.
- Remove a collected concept and clear the collection.
- Export JSON and confirm `collection` is present.
- Drag nodes and pan/zoom canvas without triggering unintended actions.

No APIs are called; sample links and associations are illustrative.
