# Philosophical Atlas - Increment 06

Requires baseline v0.1.0 and increments 01-05. This is an overlay patch, not a standalone application.

## Changes

- Panel headings remain clickable, without the distracting dark hover. Header controls retain black hover styling.
- Node actions dismiss on clicking the blank canvas or pressing Escape. Hide removes a node from view without deleting it. Discover provides a list of hidden nodes to restore.
- Collected nodes are visibly green; user-added concepts appear as dashed-outline squares, not circular catalog nodes.
- User-added concepts can be linked to an existing node. Select a custom node, choose Link, then select its destination. The connection is marked as a provisional, user-constructed pathway, not a verified philosophical argument.
- Collector gains an overview of concept count, deduplicated known references and constructed pathways. The expanded view uses larger summary tiles.
- User-added concepts participate in collection-wide SEP/Wikipedia/OpenAlex research searches; a separate fallback search covers user terms without verified sample references.
- Collector expand/collapse uses consistent SVG icons rather than a font-specific glyph.

## Limits

All relationships, references and concept descriptions are demonstration data. A manually constructed pathway is not independently corroborated. There are no API requests, API keys or charges.

## Apply

```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-06.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-06.tar.gz
git diff --check
python3 -m http.server 8000
```

Open http://localhost:8000 and test: select/dismiss node actions, hide/restore, collect/uncollect, add a custom concept, link it to an existing concept, inspect constructed pathways, and maximise/restore the collector. Stop the server with Ctrl+C.

## Commit

```bash
git add index.html INCREMENT.md
git commit -m "UI: hide nodes and introduce collected research pathways"
git tag v0.3.4
```

## Rollback

Before commit: `git restore index.html INCREMENT.md` (only if you do not need to preserve uncommitted edits). After commit: `git revert HEAD`.
