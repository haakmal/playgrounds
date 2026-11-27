#!/usr/bin/env python3
"""Local, read-only Wikimedia proxy for Philosophical Atlas.

No API keys, OpenAlex requests, payments, or content scraping. Standard library only.
"""
from __future__ import annotations

from collections import OrderedDict
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse, quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import socket
import re
import json
import os
import threading
import time

ROOT = Path(__file__).resolve().parent
CACHE = OrderedDict()
LOCK = threading.Lock()
DAILY_LIMIT = 120  # Wikimedia lookups; NOT a monetary allowance
MAX_CACHE = 250
REQUESTS = {"day": "", "count": 0}
UA = os.environ.get("ATLAS_USER_AGENT", "PhilosophicalAtlas/0.5 (local educational research prototype; https://www.mediawiki.org/wiki/API:Main_page)")


def upstream(host, params):
    url = f"https://{host}/w/api.php?" + urlencode(params)
    req = Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urlopen(req, timeout=12) as response:
        return json.load(response)


# A deliberately conservative philosophical relevance gate. These are Wikipedia
# category signals, not philosophical truth claims or verified semantic relations.
# An unclassified article is not automatically admitted to the graph.
PHILOSOPHY_CATEGORY_TERMS = (
    "philosoph", "metaphysic", "epistemolog", "ontolog", "ethic",
    "moral philosoph", "moral theor", "logic", "philosophical",
    "phenomenolog", "existentialis", "determinism", "free will",
    "aesthetic", "critical theor", "political theor", "social theor",
    "feminist theor", "personhood", "consciousness studies",
    "philosophy of mind", "philosophy of science", "philosophy of technology",
)
EXCLUDE_CATEGORY_TERMS = ("disambiguation pages", "articles with", "all articles", "wikipedia", "cs1", "webarchive", "use dmy", "use mdy")


def philosophy_categories(categories):
    names = [c.get("title", "").removeprefix("Category:").casefold() for c in categories]
    return [name for name in names
            if not any(skip in name for skip in EXCLUDE_CATEGORY_TERMS)
            and any(term in name for term in PHILOSOPHY_CATEGORY_TERMS)]


def classify_article_titles(titles):
    """Batch category checks so generic wiki outbound links cannot spread indefinitely."""
    qualified = {}
    for pos in range(0, len(titles), 15):
        batch = titles[pos:pos + 15]
        data = upstream("en.wikipedia.org", {
            "action": "query", "prop": "categories", "titles": "|".join(batch),
            "cllimit": "max", "format": "json", "redirects": "1",
        })
        pages = data.get("query", {}).get("pages", {})
        for page in pages.values():
            category_hits = philosophy_categories(page.get("categories", []))
            if category_hits:
                qualified[page.get("title", "").casefold()] = category_hits[:3]
        # This is intentionally a strict filter; partial category results are
        # not used to infer relevance beyond what Wikimedia explicitly returns.
    return qualified


def article_summary(title):
    """Small, optional plain-text intro supplied by the Wikipedia TextExtracts API.

    Separate from discovery: an unavailable intro must not discard useful links.
    """
    try:
        data = upstream("en.wikipedia.org", {
            "action": "query", "prop": "extracts", "titles": title,
            "exintro": "1", "explaintext": "1", "exsentences": "2",
            "redirects": "1", "format": "json",
        })
        page = next(iter(data.get("query", {}).get("pages", {}).values()), {})
        text = re.sub(r"\s+", " ", page.get("extract", "")).strip()
        return text[:650].rstrip() + ("…" if len(text) > 650 else "")
    except Exception:
        return ""


def upstream_diagnostic(exc):
    if isinstance(exc, HTTPError):
        return ("Wikimedia returned HTTP " + str(exc.code) +
                (" (access may be blocked: verify User-Agent and connection)." if exc.code == 403 else
                 " (try again later)." if exc.code in (429, 500, 502, 503, 504) else "."))
    if isinstance(exc, (TimeoutError, socket.timeout)):
        return "The Wikimedia request timed out. Check your connection and retry."
    if isinstance(exc, URLError):
        return "Cannot reach Wikimedia: " + str(exc.reason)[:130]
    return "Wikimedia request could not be completed (" + type(exc).__name__ + ")."


def concept_lookup(term):
    search = upstream("en.wikipedia.org", {
        "action": "query", "list": "search", "srsearch": term,
        "srnamespace": "0", "srlimit": "5", "format": "json",
    })
    hits = search.get("query", {}).get("search", [])
    if not hits:
        return {"query": term, "matched": False, "links": [], "references": [],
                "source": "Wikipedia / Wikidata", "filter": "philosophy_categories_v1"}
    chosen = next((h for h in hits if h.get("title", "").casefold() == term.casefold()), hits[0])
    title = chosen["title"]
    page = upstream("en.wikipedia.org", {
        "action": "query", "prop": "links|info|categories", "titles": title,
        "plnamespace": "0", "pllimit": "max", "cllimit": "max",
        "inprop": "url", "format": "json",
    })
    record = next(iter(page.get("query", {}).get("pages", {}).values()), {})
    outbound = [item["title"] for item in record.get("links", []) if item.get("ns") == 0]
    outbound = list(dict.fromkeys(t for t in outbound if len(t) < 75 and not t.startswith("List of ")))
    # Only known philosophical candidates may enter the graph. General search
    # terms themselves can still be explored as manually introduced concepts.
    try:
        relevance = classify_article_titles(outbound[:60])
    except Exception:
        relevance = {}  # Fail closed; never display unfiltered Wikipedia links.
    related = [t for t in outbound if t.casefold() in relevance and t.casefold() != title.casefold()][:10]
    refs = [{"title": title, "publisher": "Wikipedia", "url": record.get("fullurl", "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_")))}]
    wikidata_id = None
    try:
        entities = upstream("www.wikidata.org", {
            "action": "wbsearchentities", "search": term, "language": "en",
            "type": "item", "limit": "5", "format": "json",
        }).get("search", [])
        exact = next((e for e in entities if e.get("label", "").casefold() == title.casefold()), None)
        candidate = exact or next((e for e in entities if e.get("label", "").casefold() == term.casefold()), None)
        if candidate:
            wikidata_id = candidate["id"]
            refs.append({"title": candidate.get("label", title), "publisher": "Wikidata", "url": "https://www.wikidata.org/wiki/" + wikidata_id})
    except Exception:
        pass
    summary = article_summary(title)
    return {"query": term, "matched": True, "title": title, "links": related,
            "summary": summary, "summary_source": "Wikipedia" if summary else None,
            "references": refs, "wikidata_id": wikidata_id,
            "filter": "philosophy_categories_v1", "candidates_checked": min(len(outbound), 60),
            "candidates_accepted": len(related),
            "source": "Wikipedia articles passing philosophy-category filter (research associations only)"}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_json(self, code, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path)
        if path.path == "/api/status":
            today = datetime.now(timezone.utc).date().isoformat()
            with LOCK:
                count = REQUESTS["count"] if REQUESTS["day"] == today else 0
                entries = len(CACHE)
            return self.send_json(200, {"mode": "Wikimedia only", "paid_usd": 0,
                "openalex_enabled": False, "lookups_today": count,
                "daily_lookup_limit": DAILY_LIMIT, "cache_entries": entries})
        if path.path == "/api/concept":
            term = parse_qs(path.query).get("term", [""])[0].strip()
            if not term or len(term) > 90 or any(ord(c) < 32 for c in term):
                return self.send_json(400, {"error": "Enter a keyword of 1–90 characters."})
            k = term.casefold()
            today = datetime.now(timezone.utc).date().isoformat()
            with LOCK:
                if REQUESTS["day"] != today:
                    REQUESTS.update(day=today, count=0)
                if k in CACHE:
                    cached = CACHE[k]
                    CACHE.move_to_end(k)
                    return self.send_json(200, {**cached, "cached": True})
                if REQUESTS["count"] >= DAILY_LIMIT:
                    return self.send_json(429, {"error": "Local daily lookup limit reached. Cached and sample concepts remain usable."})
                REQUESTS["count"] += 1
            try:
                result = concept_lookup(term)
            except Exception as exc:
                print(f"Wikimedia lookup failed for {term!r}: {type(exc).__name__}: {exc}", flush=True)
                return self.send_json(503, {"error": upstream_diagnostic(exc),
                                            "detail": type(exc).__name__,
                                            "sample_available": True})
            with LOCK:
                CACHE[k] = result
                while len(CACHE) > MAX_CACHE:
                    CACHE.popitem(last=False)
            return self.send_json(200, {**result, "cached": False})
        return super().do_GET()


if __name__ == "__main__":
    port = int(os.environ.get("ATLAS_PORT", "8000"))
    print(f"Atlas running at http://localhost:{port} (Wikimedia only; no paid APIs)")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
