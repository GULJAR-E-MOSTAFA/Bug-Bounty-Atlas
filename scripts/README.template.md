<div align="center">

# 🛰️ Bug Bounty Atlas

**Searchable offline bug bounty atlas with curated write-ups, category guides, playbooks, and structured datasets.**

`{{TOTAL}}` unique entries · `{{WRITEUPS}}` writeups · `{{PROGRAMS}}` programs · `{{PLATFORMS}}` platforms · `{{DUPES}}` duplicates removed

[Search UI](site/index.html) · [Playbooks](docs/playbooks/00-methodology.md) · [Programs](docs/programs.md) · [Data](data/)

</div>

## What this is
Merged and re-organised from:
- [devanshbatham/Awesome-Bugbounty-Writeups](https://github.com/devanshbatham/Awesome-Bugbounty-Writeups)
- [ngalongc/bug-bounty-reference](https://github.com/ngalongc/bug-bounty-reference)
- [djadmin/awesome-bug-bounty](https://github.com/djadmin/awesome-bug-bounty) (CC0)

Out of {{RAW}} raw links, the pipeline normalises URLs (scheme, `www`, tracking params), removes duplicates, **re-classifies** each writeup into one unified taxonomy (upstream sections disagreed), extracts year / bounty amount / host / author, and flags entries cited by more than one upstream list (⭐).

## Why it's "boss level"
| Layer | What you get |
|---|---|
| **Data** | `data/entries.json`, `entries.csv`, `programs.json`, `stats.json` — machine-readable, stable IDs |
| **Taxonomy** | 30+ vulnerability classes grouped (`web`, `auth`, `injection`, `logic`, `recon`, `mobile`, `web3`…) |
| **Search UI** | Offline single-file app: full-text, category chips, sort by bounty/year/citations, 🎲 random writeup, shareable URL state |
| **Playbooks** | Methodology, recon-pipeline blueprint, per-class checklists, report template, severity guide |
| **Automation** | `make build` regenerates everything; weekly CI rebuilds and checks links |
| **Ethics** | Scope-first rules baked into every playbook |

## Categories ({{WRITEUPS}} writeups)
| Category | Resources | Group |
|---|---|---|
{{TABLE}}

## Quick start
```bash
make build        # regenerate data, docs, README and site from sources/
make linkcheck    # find dead links (writes data/dead_links.json)
make serve        # open the search UI at http://localhost:8000/site/
```

## Suggested learning path
1. [Methodology](docs/playbooks/00-methodology.md) → 2. [IDOR](docs/playbooks/idor.md) & [auth](docs/playbooks/auth-oauth.md) → 3. [XSS](docs/playbooks/xss.md) → 4. [SSRF](docs/playbooks/ssrf.md) → 5. [Injection](docs/playbooks/injection-rce-sqli.md) → 6. [Logic/Race](docs/playbooks/business-logic-race.md) → 7. [Report well](docs/playbooks/report-template.md).
For each class: read the playbook, then the ⭐ and highest-bounty entries in its category page.

## Responsible use
Only test assets you are explicitly authorised to test. Follow each program's scope and rate limits. Writeups here are for learning patterns, not for targeting third parties.

## Contributing & licensing
See [CONTRIBUTING.md](CONTRIBUTING.md) and [NOTICE.md](NOTICE.md). Code: MIT. Upstream attribution is preserved in `sources/` and in each entry's `sources` field.

_Last built: {{BUILT}}_
