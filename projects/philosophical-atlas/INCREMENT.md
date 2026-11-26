# Philosophical Atlas — Increment 11: philosophy-filtered discovery

Apply after Increment 10. This is an overlay, not a complete baseline.

## Changes

- Wikipedia outbound links no longer enter the concept graph indiscriminately.
- Server retrieves Wikipedia categories for candidates in batches of up to 50 and accepts only links with explicit philosophy-related category signals.
- Unclassified and non-philosophy articles are excluded; an unavailable category endpoint fails closed instead of displaying arbitrary links.
- Graph and inspector retain the existing source-provenance UI.
- Discovery status now reports the number of accepted links.
- Server retains Wikimedia-only access with no paid APIs.

## Limitations

This is a conservative **category-based discovery filter**, not a semantic philosophy classifier. Wikipedia category coverage is incomplete, so legitimate concepts may be missed, and a category match is not proof that a conceptual relationship is philosophically valid. Source-driven discovery can still differ in quality from the curated demonstration graph. The local daily counter counts concept requests, not each Wikimedia upstream call; upstream category checks add network traffic but no OpenAlex charges.

## Installation

```sh
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-11.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-11.tar.gz
python3 -m unittest -v test_server.py
python3 server.py
```

Open http://localhost:8000. Stop server with Ctrl+C.

## Test

1. Disable Sample data from Viewport > Sources and reset the starting concept to Autonomy.
2. Expand Autonomy and other discovered nodes; check that geography, sports and arbitrary article hyperlinks are no longer rendered as connected philosophical nodes.
3. Inspect the Concept / Reference panel and status message. Check manual nodes, collecting, linking, hiding and source toggles still work.
4. Test an interdisciplinary or unfamiliar query: it may yield no expansions when its outgoing pages lack philosophy category metadata.
5. Run the offline tests; they explicitly reject the Aeolian Islands / baseball examples.

## Commit and rollback

```sh
git add index.html server.py test_server.py INCREMENT.md
git diff --cached --check
git commit -m "Data: filter live discovery to philosophy categories"
git tag v0.4.2
```

To reverse committed changes without rewriting Git history: `git revert HEAD`.
