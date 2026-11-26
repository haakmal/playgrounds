# Philosophical Atlas — Increment 07

Requires Increment 06. Apply over the existing Git working tree.

## Changes

- Node-based unlink action (select a linked node, click Unlink, then click the connected node). Clicking a user-created edge also provides Unlink concepts in the inspector.
- Contextual explore and collapse controls now appear only when a change is possible.
- Hidden concepts are counted in Discover and can be restored individually. Expansion can redisplay connected hidden nodes.
- Square nodes receive square selection outlines. Context actions are laid out dynamically.
- Improved starting-point list and chip-remove button spacing; centred action glyphs.
- Data allowance collapses whenever the collector opens, including maximised mode.

No live API calls.

## Apply and test

```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-07.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-07.tar.gz
git diff --check
python3 -m http.server 8000
```

In the browser test: link two nodes, select their connection and unlink; link again and use the node Unlink action; hide a node and restore from Discover; expand/collapse from an existing node; select a square node; collect multiple concepts; open collector while allowance is expanded.

Stop the server with Ctrl+C.

```bash
git add index.html INCREMENT.md
git commit -m "Fix node linking, contextual actions and panel coordination"
git tag v0.3.5
```

Rollback committed changes via `git revert HEAD`. To discard only uncommitted changes after reviewing `git diff`, use `git restore index.html INCREMENT.md`.
