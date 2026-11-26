# Philosophical Atlas — Data Integration 01 / Increment 09

## Contents

- `index.html`: preserves the established canvas and collection, adds node hover/target indicators and async live discovery.
- `server.py`: Python standard-library local server, forwarding read-only lookups to Wikipedia and optionally Wikidata.
- `test_server.py`: offline tests using mocked API responses. No internet needed.

## Design intent

Searches and starting-point concepts can obtain live Wikipedia links and associated concepts. Clicking an unknown concept and choosing **Discover** looks it up. An outbound Wikipedia link only demonstrates article navigation and must not be interpreted as a valid philosophical assertion. Existing hand-curated demonstration concepts remain as a fallback if the network is unavailable.

- On ordinary node hover, the node outline and label highlight.
- During Link / Unlink selection, hovering over a potential target produces a stronger highlight and contextual hint.
- Live results are shown in the existing inspector and collector reference list.
- Known SEP references from the existing demonstration catalogue remain available, but the server does **not** scrape SEP.

## API / zero-spend policy

- **No OpenAlex integration or key in this increment**; OpenAlex is deliberately disabled until a separate server-enforced daily credit policy is implemented and tested.
- Wikimedia read-only endpoints do not incur OpenAlex charges. `server.py` enforces a conservative local limit of **120 concept lookups per UTC day** and holds up to 250 concept results in memory.
- The local lookup counter is not a monetary budget and resets if the server is restarted. This is suitable for local evaluation, not a production security control.
- The server binds to **127.0.0.1** only. Do not expose it publicly without adding authentication, persistent limits, and upstream request controls.
- The browser must use `python3 server.py`, **not** `python3 -m http.server`, to enable the live API endpoints.

## Install

From the Git project root (after Increments 01–08):

```bash
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-09.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-09.tar.gz
python3 -m unittest -v test_server.py
git diff --check
python3 server.py
```

Visit `http://localhost:8000`.

## Functional checks

1. Hover over a normal node: see a distinct outline and bold label.
2. Start **Link** from a user-added node: hovering another node displays target feedback; clicking it creates a dashed connection.
3. Search a keyword absent from the demonstration catalogue. A successful live lookup changes it into an indexed node and enables outgoing article-link exploration.
4. Collect the new concept. Wikipedia/Wikidata references appear once in the collector.
5. Disconnect internet or use a nonexistent keyword: the canvas remains usable and the inspector explains the missing lookup.
6. Open Data allowance to view Wikimedia lookup counts. The display must say `$0.00 paid`.
7. Test hiding, restoring, unlinking, export, panel collapse and expanded collection as regression checks.

External API requests could not be exercised in this build environment; these checks should be performed on your machine.

## Commit

```bash
git add index.html server.py test_server.py INCREMENT.md
git commit -m "Data: integrate Wikimedia discovery and node hover feedback"
git tag v0.4.0
```

## Roll back

```bash
git revert HEAD
```

If the new local server fails, run `python3 -m http.server 8000` for **offline sample mode only** (live lookups will return 404). To change the listening port, run `ATLAS_PORT=8001 python3 server.py`.
