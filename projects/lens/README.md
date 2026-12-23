# Lens / 0.3

A read-only, local-first data reader. Search, filters and lenses change the view, not the source spreadsheet.

## Update from 0.2

This is an overlay increment, not a new repository. It updates `index.html` and `README.md` and adds `tests/lenses.test.cjs`. Keep `tests/filtering.test.cjs` and the existing Git history. All archive paths are relative to the repository root; no `.git` directory is included.

1. Check `git status --short` in the existing Lens repository. Commit or stash any unrelated changes before applying the increment. Ensure the baseline is 0.2.
2. On your integration branch (normally `main`), create a branch: `git switch -c lens/0.3-representations`.
3. Use either `git apply --check /path/to/lens-0.3.patch` and `git apply /path/to/lens-0.3.patch`, or extract the overlay archive directly into the repository root. Do not use both. If the check fails, inspect local changes rather than overwriting blindly.
4. Review `git diff --stat`, `git diff --check`, and `git status --short`. Run `node --test tests/*.test.cjs` (Node 18+; not required to run Lens).
5. Open `index.html` and complete the browser checks below. Commit: `git add index.html README.md tests/lenses.test.cjs` and `git commit -m "Lens 0.3: distribution and matrix representations"`.
6. Integrate: `git switch main`, `git merge --ff-only lens/0.3-representations`, `git tag v0.3`. Push `main` and `v0.3` to your existing remote if desired.

Before committing, discard the increment only if you started from a clean baseline: `git restore --staged --worktree -- index.html README.md`, unstage `tests/lenses.test.cjs` if staged, then remove it if untracked. After committing, switch to another branch or use `git revert <increment-commit>` to reverse changes without rewriting history. `git switch --detach v0.2` is useful for temporarily testing the previous version; `git switch main` returns to the integration branch.

## What's new in 0.3

- Explore has three representations under **Observe as**: Groups, Distribution and Matrix. The Data view, startup screen, and existing search, facet and condition controls remain. No additional top-level navigation.
- Groups is the existing exact-value list. Distribution is available when an enabled numeric, year or date field exists; Matrix when at least two fields are enabled. When a selected field or mode becomes incompatible (e.g. via Fields), Lens chooses a compatible field/mode. Changing modes retains the current field when compatible. Opening a new dataset resets representations and filters as before.
- Distribution uses up to 5, 10 or 20 approximately equal-width intervals over the current filtered scope. Integer years and calendar dates use discrete inclusive intervals; continuous numeric intervals are lower-inclusive, upper-exclusive except the last interval. The label marks exclusive upper bounds with `<`. Constant data forms one interval. Empty and uninterpretable values have distinct buckets. If there are fewer distinct representable boundaries, fewer intervals are displayed. Counts are rows, not totals of numerical values. Bins are recomputed when scope changes; their boundaries are not fixed across filter changes.
- Matrix uses exact values of two different fields as rows and columns. Each cell counts matching source rows, including repeated records. Both axes sort by frequency or value; swap axes with the adjacent button. Axis pages contain at most 20 row values and 12 column values; totals and grayscale intensity refer to the entire current scope, not just the visible page. Zero intersections are shown as dashes and are not selectable. The matrix is computed sparsely, without allocating the Cartesian product.
- Select a nonempty interval or cell to inspect matching source rows in the existing detail drawer. **Filter current view** narrows the current Explore scope; **Show matching rows** applies the same filters and switches to Data. Both preserve the existing search, unrelated facets and applied Conditions. Matrix selections set exact include values on their two axes while preserving any numeric/date ranges. Distribution range selections intersect the current range, retaining existing value selections; missing/uninterpretable buckets use exact raw values present in the selected bucket. Those latter selections remain exact sets when other filters are subsequently removed.
- A chart-applied exclusive upper bound is shown in the filter chip and in the range editor. Manually applying a range in Values replaces it with an inclusive range. Removing the field chip clears its complete filter, as in 0.2. No filter history stack or separate visual-filter type has been introduced.
- Source rows remain immutable. No editing, exporting or saving changes to the file. All processing stays in the browser.

## Test in the browser (0.3)

1. Open Book collection, switch to Explore / Groups and select Author. Expect 13 records and 3 groups (6 Le Guin, 4 Asimov, 3 Herbert). Select Distribution and Year with 10 intervals. The interval 1951–1953 should contain 3 records; open it, inspect a source row, return via Back, and use Show matching rows. Expect 3 Data rows and a Year filter chip. Switch back to Explore and clear the filter.
2. Open Student records, Explore / Matrix. Select Student for Rows and Course for Columns. Expect 4 row values, 4 column values and total 12. Alex Morgan should total 4 and DDES2150 should total 4. Select Alex Morgan × DDES2150, expect 1 record, then Filter current view. Confirm the scope is 1 record and there are two active field filters. Switch to Data and inspect the row. Clear filters and swap axes; totals must transpose.
3. In Inventory, Explore / Distribution / Quantity, choose 5 intervals. All 8 source rows should be represented. Select an interval, compare its drawer count with Data after filtering, and inspect the exclusive upper bound note in Filters / Values (except for the final bin). Manually applying an inclusive range replaces the exclusive bound. Test Last checked date intervals too.
4. Apply a pre-existing condition and an unrelated facet before selecting a matrix cell or distribution interval. Confirm the selection only narrows the current scope and other constraints remain active.
5. Disable the selected lens or change its interpretation in Fields. Confirm Explore offers compatible modes and fields, without leaving invalid controls. Open a new dataset and confirm default Groups and reset scope.
6. Test a real CSV with more than 20 row categories and 12 column categories. Navigate both axis pagers, confirm row/column totals refer to all pages, swap axes, then search and confirm paging resets. Test narrow viewport and keyboard focus. Numeric/date distribution checks are particularly important for files with missing values or mixed types; force a type in Fields if needed.

## Run

Open `index.html` in a current desktop browser. No server, installation, account or external libraries are required. For local web development, optionally run `python3 -m http.server 8000` in this folder and open `http://localhost:8000`.

## Existing filtering behaviour (0.2)

- Filters has two modes: **Values** (facets) and **Conditions** (optional rule builder). No new permanent navigation or views.
- Value facets update immediately when selections or ranges are applied. Counts show matching rows after search, conditions and other field filters, ignoring the facet's own value and range restrictions. Zero-count values remain available, with selected values prioritised. Expand a field to load its values; search or show more to inspect high-cardinality fields.
- Include any selected value (OR within a field) or exclude every selected value. Filters across fields combine with AND. A numeric/date range and a value selection within one field also combine with AND. Empty cells are available as a separate value. Fields hidden in Data remain filterable.
- Conditions supports All (AND) or Any (OR), with operators suited to the selected field type. Apply commits the whole draft; Discard changes restores the currently applied set. Closing the panel discards unapplied edits. Conditions as a whole combine with search and value facets using AND. No nested rule groups in this increment.
- Exact text comparisons are case-sensitive, partial text comparisons are case-insensitive. Empty means the empty string, not spaces. Ordinary conditions, including negative comparisons, exclude empty cells; use explicit empty/not-empty conditions to query them. Numeric comparisons exclude unparseable values. Dates compare the calendar day written in the value (ISO date or timestamp), with inclusive range bounds. Numeric zero is not empty. Category and identifier equality uses the original strings.
- Active filter chips show inclusion/exclusion, ranges and the applied condition set. Clear filters retains the search; Clear search & filters clears both. Opening another file/worksheet resets both.
- Source rows remain immutable; selecting Show matching rows from a group preserves any range on its field and narrows the currently matching records. Changing a field's interpretation with active filters/conditions prompts before clearing rules for that field.

## Regression testing for filtering (0.2)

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
- Node syntax validation and 68 automated tests passed: 42 existing filtering checks and 26 new lens checks. No browser available for end-to-end visual or interaction testing in the build environment. XLSX parser unchanged and experimental.
- Timeline, aggregate filtering, distinct-count aggregation and record reading are planned for later increments. Distribution and Matrix count source rows only.
