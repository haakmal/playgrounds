# Lens / 0.2

A read-only, local-first data reader. Search, filters and lenses change the view, not the source spreadsheet.

## Update from 0.1.1

This is an overlay increment, not a new repository. It changes `index.html`, updates `README.md`, and adds `tests/filtering.test.cjs`. The archive contains paths relative to your existing Lens repository root. It does not contain `.git`.

1. Check `git status --short`. Commit or stash any unrelated local changes before updating.
2. Ensure the repository contains the 0.1.1 version. If you have never used Git for Lens, run `git init`, `git add index.html README.md`, `git commit -m "Lens 0.1.1 baseline"`, and `git tag v0.1.1` in the existing project before applying the update. If using an existing repository, do not reinitialise it.
3. Create a branch: `git switch -c lens/0.2-filtering`.
4. Extract the overlay archive into the repository root, allowing it to replace the two existing files. Alternatively, use the separately supplied Git patch: `git apply --check /path/to/lens-0.2.patch` followed by `git apply /path/to/lens-0.2.patch`. Use one method, not both. If the patch check fails, inspect the local changes; do not overwrite them blindly.
5. Run `git diff --stat`, `git diff --check`, and `git status --short`. Run `node --test tests/filtering.test.cjs` (Node 18+ is optional for tests only).
6. Open `index.html`, test the interactions below, then `git add index.html README.md tests/filtering.test.cjs` and `git commit -m "Lens 0.2: live facets and conditional filtering"`.
7. Merge into your normal integration branch after testing. Tag the merged commit `v0.2` if desired. If you already have a remote, push normally; no remote or account is needed to run Lens.

To discard an uncommitted overlay on a clean baseline, restore only the changed tracked files with `git restore -- index.html README.md` and remove the newly added `tests/filtering.test.cjs` if untracked. If staged, use `git restore --staged --worktree -- index.html README.md` and unstage the test before removing it. After committing, switch back to the previous branch or revert the increment with `git revert <increment-commit>`. Do not reset or force-push shared history.

## Run

Open `index.html` in a current desktop browser. No server, installation, account or external libraries are required. For local web development, optionally run `python3 -m http.server 8000` in this folder and open `http://localhost:8000`.

## What's new

- Filters has two modes: **Values** (facets) and **Conditions** (optional rule builder). No new permanent navigation or views.
- Value facets update immediately when selections or ranges are applied. Counts show matching rows after search, conditions and other field filters, ignoring the facet's own value and range restrictions. Zero-count values remain available, with selected values prioritised. Expand a field to load its values; search or show more to inspect high-cardinality fields.
- Include any selected value (OR within a field) or exclude every selected value. Filters across fields combine with AND. A numeric/date range and a value selection within one field also combine with AND. Empty cells are available as a separate value. Fields hidden in Data remain filterable.
- Conditions supports All (AND) or Any (OR), with operators suited to the selected field type. Apply commits the whole draft; Discard changes restores the currently applied set. Closing the panel discards unapplied edits. Conditions as a whole combine with search and value facets using AND. No nested rule groups in this increment.
- Exact text comparisons are case-sensitive, partial text comparisons are case-insensitive. Empty means the empty string, not spaces. Ordinary conditions, including negative comparisons, exclude empty cells; use explicit empty/not-empty conditions to query them. Numeric comparisons exclude unparseable values. Dates compare the calendar day written in the value (ISO date or timestamp), with inclusive range bounds. Numeric zero is not empty. Category and identifier equality uses the original strings.
- Active filter chips show inclusion/exclusion, ranges and the applied condition set. Clear filters retains the search; Clear search & filters clears both. Opening another file/worksheet resets both.
- Source rows remain immutable; selecting Show matching rows from a group preserves any range on its field and narrows the currently matching records. Changing a field's interpretation with active filters/conditions prompts before clearing rules for that field.

## Test in the browser

1. Open Book collection. Open Filters / Values and expand Author and Series. Select Frank Herbert. Series should show Dune = 3 and other series = 0. Switch Author to Exclude selected; Dune should become 0, and 10 rows should remain. Clear filters.
2. Open Conditions. Set Year is greater than 1970 and Series is not empty. Match All and apply: 4 records (Children of Dune, The Tombs of Atuan, The Farthest Shore, The Dispossessed). Switch to Any and apply: 12 records. Discard a new draft and check the committed count is unchanged.
3. Clear filters. In Student records, set Year between 2025 and 2026 and Grade is not empty. Match All and apply: 7 records. Switch to Explore and group by Course; counts must sum to 7. Filter by an additional value, then inspect source rows and leading-zero IDs.
4. In Inventory, apply Quantity 2–9 and Last checked on or after 2026-10-01 (Conditions). Expect 5 records. Verify inclusive endpoints, missing values and both views. Change a field type with a filter active and verify the confirmation.
5. Try a zero-result condition, removing a chip, closing an unapplied draft, switching datasets, and opening a large facet. Use keyboard navigation and a narrow viewport. Test real CSV/TSV or XLSX data; verify counts against the source.

## Scope and limitations

- One active file/worksheet. No writing, file export, joining, saved workspaces, or persistent storage. Opening a new dataset or switching worksheet resets the view.
- CSV: first nonempty row is the header; trailing blank records omitted. Comma, semicolon, tab and pipe delimiters detected; quotes and multiline fields supported. Exact values are grouped, without merging spelling or case variants. CSV source row numbers count parsed records rather than physical lines.
- XLSX: experimental native OOXML reader; reads cell values and available cached formula results, not formulas or styles. Basic date conversion only. Custom number formatting (including displayed leading zeros) may not be preserved for numeric Excel cells. Encrypted, ZIP64, legacy XLS and nonstandard workbooks are not supported. Save a copy as UTF-8 CSV if needed. Browser must support DecompressionStream with deflate-raw.
- Type inference is heuristic. Inspect Fields to override it. Each group counts source rows, not unique people/items unless the source has that grain. Group associations use the current search/filter scope; following an association opens that value's profile in the current overall scope, not an inferred database relationship.
- File limit 60 MB; 500 columns; 150 MB expanded workbook XML. Large-file performance has not been benchmarked; live facets scan the data for each expanded field, so opening many high-cardinality facets may be slower. No external requests or local storage are made by the application. Local processing alone does not establish compliance with institutional data policies.
- Node syntax validation and 42 automated tests passed for filtering, rule validation, facet counts, source immutability and CSV parsing. No browser available for end-to-end visual or interaction testing in the build environment. XLSX parser unchanged and experimental.
- Distribution, matrix, timeline and aggregate filtering are planned for later increments. This increment intentionally focuses on the shared filtering architecture.
