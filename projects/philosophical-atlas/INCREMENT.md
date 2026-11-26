# Philosophical Atlas — Increment 05

Requires the baseline and increments 01–04. This is an overlay, not a standalone application.

## Changes

- Consistent charcoal/black hover and keyboard-focus styling for ordinary buttons, panel controls, navigation and reference links.
- Node action hover colours shift to lighter semantic tints (blue for exploration, green for collection, red for removal, grey for return) without introducing black border hovers.
- Clicking the title/header area of each floating panel now toggles collapse. The icon buttons remain independent and do not toggle the header as a side effect.
- Collector displays deduplicated, known references from selected concepts exactly once, with concept provenance.
- Collector shows up to three collection-wide discovery destinations: SEP search, Wikipedia search and OpenAlex works search. No pair/triple permutation lists or duplicate source links.
- Empty collection states and help text updated.

## Data limitations

All concepts, descriptions and direct references are sample data inherited from earlier increments. The collector does not fetch or validate external results; links to research searches open the source websites. No OpenAlex API calls or charges are incurred by the local app.

## Apply

```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-05.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-05.tar.gz
git diff --check
python3 -m http.server 8000
```

Open http://localhost:8000. Test clicking panel headers and icon controls separately, collector deduplication, reference and toolbar hovers, and expand/collapse of the research workspace. End server with Ctrl+C.

## Commit

```bash
git add index.html INCREMENT.md
git commit -m "UI: unify hover states and focus collection on sources"
git tag v0.3.3
```

## Rollback

Before commit: `git restore index.html INCREMENT.md` (only if both files were tracked and there are no changes you want to keep). After commit: `git revert HEAD`.
