# Philosophical Atlas — Increment 10

**Milestone:** Data Integration 02 — source provenance and visibility.
**Base:** Increment 09 (v0.4.0).

## Changes

- Added a **Sources** popover to the bottom-left viewport controls. Its compact button displays active source marks: `S` sample, `W` Wikipedia, `D` Wikidata, and `+` introduced by the researcher.
- The checkboxes filter the **visible graph**, without deleting graph nodes, manual hide state, research collection, connections, or provenance metadata.
- Concept markers now include a small source glyph. Introduced concepts remain square, discovered concepts circular; node tooltips and the reference panel show multiple source attributions where applicable.
- Wikipedia outgoing link nodes are recorded as **discovered** rather than as user-introduced. Concepts with multiple origins retain each source.
- Source tagging now extends to graph edges. Overlapping associations from sample data and Wikipedia preserve both tags.
- Exported JSON includes active source filters and per-node/per-edge provenance.
- Wikimedia proxy and its daily limit are unchanged. No paid API requests.

**Important distinctions:** A Wikipedia outgoing link is an *encyclopedia navigation association*, not evidence of a philosophical relationship. A Wikidata mark means the lookup returned a matched Wikidata entity, not that Wikidata validates adjacent edges. `S` denotes offline demonstration data, not an academic source.

## Installation

From a clean git working tree at Increment 09:

```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-10.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-10.tar.gz
git diff --check
node --check test_sources.js
node test_sources.js
python3 -m unittest -v test_server.py
python3 server.py
```

Open `http://localhost:8000` (not a static file server).

## Manual acceptance checks

1. Open the source selector in the viewport toolbar. Marks and checkbox states should correspond.
2. Disable **Sample data**. Demonstration-only nodes and relationships disappear, but their state is not deleted. Enable it again and verify they return.
3. Discover an unfamiliar term using the live API. Its linked concepts should be circular with a `W` mark, not square user-introduced nodes.
4. Manually introduce a term not present in the sample data. It starts with a dashed square and `+`. A successful live match adds a Wikipedia provenance tag while preserving its introduced status.
5. Verify a Wikipedia/Wikidata matched concept lists both sources in the reference inspector; `D` applies only when there was an actual matched Wikidata entity.
6. Hide and collect a concept; toggle filters. Confirm that hidden count and collection are preserved.
7. Export JSON and inspect `activeSources`, node `sources` and edge `sources` properties.
8. Confirm pan/zoom, contextual menu actions, constructed pathways, and modal Collection remain functional.

## Commit

```bash
# Stop server with Ctrl+C first.
git add index.html INCREMENT.md test_sources.js
git commit -m "Data: identify and filter graph source provenance"
git tag v0.4.1
```

## Rollback

After committing:

```bash
git revert HEAD
```

Before committing, if only the increment's files have changed and you intend to discard all those changes:

```bash
git restore index.html INCREMENT.md
rm -f test_sources.js
```

## Limitations

- This is a source **visibility** filter. It does not prevent future API requests, nor alter the Python server's usage allowance.
- Browser-level visual and pointer interaction checks need to be performed locally. JavaScript syntax, source logic and mocked Wikimedia tests were verified during packaging.
- No automatic reconnection to upstream sources is performed on filter changes. Reenable a source to reveal already fetched nodes; use a node's Discover action to fetch more.
