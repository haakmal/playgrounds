# Philosophical Atlas — Increment 03

Requires: baseline v0.1.0, Increment 01, and Increment 02 (v0.3.0).

## Corrective changes
- Fixed contextual SVG controls: prevent node pointer-up from consuming button activation and re-rendering before click.
- Explore/Collapse (blue square), Return (dark diamond) and Collect/Remove (ochre circle) use distinct shapes and colours.
- Collect now updates the collection, collected node marker and pair/triple pathways, and expands its panel.
- Return is visibly disabled until there is a preceding visited node.
- Relationship and concept count is now near the top centre.
- Help copy is hidden by default; `?` in Discover, Reference, Collection and Allowance toggles it.
- Changing a starting-point exploration retains the research collection; Reset remains a canvas reset but not a destructive collection clear.

## Install and test
From the project root with a clean Git worktree:

```bash
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-03.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-03.tar.gz
git diff --check
python3 -m http.server 8000
```

Open `http://localhost:8000` and test node controls. Stop the server with Ctrl+C.

### Manual verification
1. Select a different concept, then Return; it should navigate back.
2. Collect 3 nodes (e.g., free will, determinism, causation). The collection shows 3 chips, 3 pairs and 1 triple.
3. Remove a node with its ring action or the chip's × button. Combinations update.
4. Explore and collapse nodes. Drag the canvas and individual nodes without accidental actions.
5. Test each panel's `?` toggle, including when its panel is collapsed.
6. Verify counts at the top, including on narrower screens; inspect export JSON.

## Commit

```bash
git add index.html INCREMENT.md
git commit -m "Fix contextual node controls and collection interactions"
git tag v0.3.1
```

## Rollback
Before commit: `git restore index.html INCREMENT.md` (if INCREMENT.md is untracked, remove it instead).
After commit: `git revert HEAD` (preserves Git history).

## Limitations
Uses local demonstration data. Reference searches remain exploratory, not assertions of conceptual support. JavaScript syntax and HTML structure checked; full browser interaction QA should be completed locally.
