#!/usr/bin/env python3
"""Concurrent link checker. Polite: per-host cap, HEAD->GET fallback. Writes data/dead_links.json."""
import json, sys, time, pathlib, concurrent.futures as cf, urllib.request, urllib.error, collections, threading
ROOT = pathlib.Path(__file__).resolve().parent.parent
entries = [e for e in json.load(open(ROOT/"data/entries.json")) if e["url"].startswith("http")]
limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(entries)
sem = collections.defaultdict(lambda: threading.Semaphore(2))
def check(e):
    with sem[e["host"]]:
        for method in ("HEAD", "GET"):
            try:
                r = urllib.request.urlopen(urllib.request.Request(e["url"], method=method, headers={"User-Agent": "bb-atlas-linkcheck/1.0"}), timeout=12)
                return e["id"], r.status, None
            except urllib.error.HTTPError as ex:
                if ex.code in (403, 429, 999): return e["id"], ex.code, "blocked-or-ratelimited"
                if method == "GET": return e["id"], ex.code, str(ex.reason)
            except Exception as ex:
                if method == "GET": return e["id"], 0, type(ex).__name__
        time.sleep(.1)
dead = []
with cf.ThreadPoolExecutor(24) as ex:
    byid = {e["id"]: e for e in entries}
    for i, (eid, code, err) in enumerate(ex.map(check, entries[:limit])):
        if code == 0 or code >= 400 and err != "blocked-or-ratelimited":
            dead.append({"id": eid, "url": byid[eid]["url"], "status": code, "error": err})
json.dump(dead, open(ROOT/"data/dead_links.json", "w"), indent=1)
print(f"checked {min(limit,len(entries))}, dead {len(dead)}")
