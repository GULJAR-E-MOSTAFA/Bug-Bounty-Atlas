# Recon Pipeline (blueprint)

Tool-agnostic design. Swap any stage for your preferred tool. Run only against in-scope assets.

```
 scope.txt ──► [1 enumerate] ──► [2 resolve] ──► [3 probe] ──► [4 fingerprint]
                                                                    │
   alerts ◄── [8 diff/notify] ◄── [7 store] ◄── [6 content] ◄── [5 crawl/JS]
```

| Stage | Goal | Typical inputs → outputs | Notes |
|---|---|---|---|
| 1 Enumerate | Find hostnames | root domains → names | CT logs, passive DNS, ASN/org lookups, permutations |
| 2 Resolve | Drop dead names | names → A/AAAA/CNAME | Flag dangling CNAMEs for [takeover](../categories/subdomain-takeover.md) review |
| 3 Probe | Find web services | hosts → URLs + status | Check all common ports, not just 80/443 |
| 4 Fingerprint | Identify stack | URLs → tech, headers, titles | Group by tech to reuse research |
| 5 Crawl / JS | Extract endpoints & secrets | URLs → paths, params, keys | Parse JS bundles and source maps |
| 6 Content | Hidden paths | URLs → extra routes | Low rate, respect program limits |
| 7 Store | Persist | all → SQLite/JSONL | Keep first-seen/last-seen timestamps |
| 8 Diff | Detect change | today vs yesterday → alerts | Highest ROI stage |

## Design principles
- **Idempotent stages** writing to a single datastore; any stage can be re-run.
- **Rate limits as config**, defaulting to program rules.
- **Scope filter at every stage**, not only at the start.
- **Everything timestamped** so new assets stand out.

## Minimal datastore schema
```sql
CREATE TABLE asset(id INTEGER PRIMARY KEY, kind TEXT, value TEXT UNIQUE,
  first_seen TEXT, last_seen TEXT, in_scope INTEGER, notes TEXT);
CREATE TABLE finding(id INTEGER PRIMARY KEY, asset_id INTEGER, category TEXT,
  status TEXT, evidence TEXT, created TEXT);
```
