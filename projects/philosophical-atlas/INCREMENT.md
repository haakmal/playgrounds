# Philosophical Atlas — Increment 08

Requires baseline and Increments 01–07. This is an overlay patch, not a fresh install.

## Changes
- Collapsed Discover header shows `N hidden` when any concepts are hidden; the header status disappears when expanded.
- Concept/Reference panel dims and becomes non-interactive while the Collector is maximised.
- Maximised Collector elevates Constructed Pathways directly beneath the summary tiles with a larger, card-based layout.
- Google Scholar added as a collection-wide search destination and for each user-constructed pathway.
- No APIs, external dependencies or billing functionality added. External search destinations open in new tabs.

## Apply and test
```sh
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-08.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-08.tar.gz
git diff --check
python3 -m http.server 8000
```

Check in your browser:
1. Hide two nodes and collapse Discover: its title reports `2 hidden` (updated count); expand it to restore a node.
2. Maximise Collector: Concept/Reference should visually dim and no longer receive pointer events.
3. Create a link between two nodes (and collect at least one endpoint), then maximise Collector: Constructed Pathways appears prominently after the summary tiles.
4. Collect keywords and open Google Scholar in Search Points; check constructed pathway Scholar links.
5. Restore the Collector from maximised view and confirm the inspector works again.

Stop the server with Ctrl+C. Commit:
```sh
git add index.html INCREMENT.md
git commit -m "UI: clarify hidden status and prioritize constructed pathways"
git tag v0.3.6
```
Rollback the committed increment with `git revert HEAD`, or before committing with `git restore index.html INCREMENT.md` (only if you have no unrelated edits in these files).
