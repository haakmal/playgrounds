# Philosophical Atlas - Increment 13 (Wikimedia diagnostics and concept overviews)

Apply after Increment 12. Overlay only; Git history is preserved.

## Changes

- The Concept / Reference inspector shows a short plain-text Wikipedia introduction when available, identifying Wikipedia as the source and linking to the original article. It does not paraphrase or extract SEP.
- Selecting a new concept requests its overview (subject to the local daily limit); expanding still fetches its philosophy-filtered associations. Cached concepts are not queried again during the same server run.
- Source requests are broken into smaller batches to reduce the risk of overly long query URLs.
- The server now distinguishes HTTP rejections, network errors and timeouts instead of displaying the same generic message for every failure. Details also appear in the server terminal.
- Wikipedia descriptions are supplementary. If the summary request fails, philosophy-filtered links and existing references remain usable.
- No paid APIs; OpenAlex remains disabled.

## Apply and test

```sh
cd ~/Projects/philosophical-atlas
git status --short
tar -tzf ~/Downloads/philosophical-atlas-increment-13.tar.gz
tar -xzf ~/Downloads/philosophical-atlas-increment-13.tar.gz
git diff --check
python3 -m unittest -v test_server.py
node test_layout.js
node test_sources.js
python3 server.py
```

Open http://localhost:8000 and select **Autonomy**, then a recently discovered concept.
Check the inspector for **Wikipedia overview**, its attribution and a source link. Try **Feminist Philosophy** and **A. J. Ayer**.

If live discovery still fails:
1. Visit `http://localhost:8000/api/status` to verify the correct local Python server is running.
2. Visit `http://localhost:8000/api/concept?term=autonomy` and look at the JSON `error` and terminal message.
3. Test `https://en.wikipedia.org/w/api.php?action=query&meta=siteinfo&format=json` in your browser to check direct Wikimedia access.
4. If you see HTTP 403, Wikimedia may have refused the User-Agent or your connection. Set a descriptive contact-bearing value (your own website or contact address), for example:

   `ATLAS_USER_AGENT='PhilosophicalAtlas/0.5 (https://your-domain.example/contact)' python3 server.py`

   Replace the example address with a real contact URL you control. Do not commit private information into source code.
5. If you see a timeout or network error, check your connection, VPN and proxy configuration. The offline sample graph continues working.
6. Wikimedia access and third-party availability cannot be guaranteed by the patch; the precise JSON error should make diagnosis possible.

Note: Running `python3 -m http.server` instead of `python3 server.py` will not serve API routes.

## Commit

```sh
git add index.html server.py test_server.py INCREMENT.md
git commit -m "Data: diagnose Wikimedia failures and show sourced node overviews"
git tag v0.4.4
```

## Rollback

```sh
git revert HEAD
```

## Limits

No browser automation or successful live upstream response was available in the build environment. Offline unit tests and static JavaScript syntax tests passed. The overviews are Wikipedia content subject to their attribution and reuse terms; only a short excerpt is presented alongside a link.
