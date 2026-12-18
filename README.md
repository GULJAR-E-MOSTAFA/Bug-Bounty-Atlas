<div align="center">

# 🛰️ Bug Bounty Atlas

**Searchable offline bug bounty atlas with curated write-ups, category guides, playbooks, and structured datasets.**

`1302` unique entries · `792` writeups · `468` programs · `22` platforms · `53` duplicates removed

[Search UI](site/index.html) · [Playbooks](docs/playbooks/00-methodology.md) · [Programs](docs/programs.md) · [Data](data/)

</div>

## What this is
  Inspired  and re-organised from:
- [devanshbatham/Awesome-Bugbounty-Writeups](https://github.com/devanshbatham/Awesome-Bugbounty-Writeups)
- [ngalongc/bug-bounty-reference](https://github.com/ngalongc/bug-bounty-reference)
- [djadmin/awesome-bug-bounty](https://github.com/djadmin/awesome-bug-bounty) (CC0)

Out of 1355 raw links, the pipeline normalises URLs (scheme, `www`, tracking params), removes duplicates, **re-classifies** each writeup into one unified taxonomy (upstream sections disagreed), extracts year / bounty amount / host / author, and flags entries cited by more than one upstream list (⭐).

## Why it's "boss level"
| Layer | What you get |
|---|---|
| **Data** | `data/entries.json`, `entries.csv`, `programs.json`, `stats.json` — machine-readable, stable IDs |
| **Taxonomy** | 30+ vulnerability classes grouped (`web`, `auth`, `injection`, `logic`, `recon`, `mobile`, `web3`…) |
| **Search UI** | Offline single-file app: full-text, category chips, sort by bounty/year/citations, 🎲 random writeup, shareable URL state |
| **Playbooks** | Methodology, recon-pipeline blueprint, per-class checklists, report template, severity guide |
| **Automation** | `make build` regenerates everything; weekly CI rebuilds and checks links |
| **Ethics** | Scope-first rules baked into every playbook |

## Categories (792 writeups)
| Category | Resources | Group |
|---|---|---|
| [Cross-Site Scripting (XSS)](docs/categories/xss.md) | 329 | web |
| [Remote Code Execution](docs/categories/rce.md) | 97 | injection |
| [Cross-Site Request Forgery (CSRF)](docs/categories/csrf.md) | 49 | web |
| [SQL / NoSQL Injection](docs/categories/sqli.md) | 39 | injection |
| [Server-Side Request Forgery](docs/categories/ssrf.md) | 35 | injection |
| [IDOR / Broken Access Control](docs/categories/idor.md) | 31 | auth |
| [Subdomain Takeover](docs/categories/subdomain-takeover.md) | 26 | recon |
| [OAuth & Token Theft](docs/categories/oauth-tokens.md) | 19 | auth |
| [Clickjacking / UI Redressing](docs/categories/clickjacking.md) | 17 | web |
| [Local File Inclusion / Path Traversal](docs/categories/lfi.md) | 17 | web |
| [Authentication Bypass](docs/categories/auth-bypass.md) | 16 | auth |
| [CORS Misconfiguration](docs/categories/cors.md) | 15 | web |
| [Race Conditions](docs/categories/race-condition.md) | 15 | logic |
| [Denial of Service](docs/categories/dos.md) | 11 | web |
| [2FA / MFA Issues](docs/categories/2fa.md) | 10 | auth |
| [Methodology, Cheatsheets & Getting Started](docs/categories/methodology.md) | 7 | learn |
| [Memory Corruption / Buffer Overflow](docs/categories/buffer-overflow.md) | 6 | binary |
| [Email-Related Issues](docs/categories/email.md) | 6 | web |
| [Miscellaneous Writeups](docs/categories/misc.md) | 6 | misc |
| [Brute Force / Rate Limiting](docs/categories/brute-force.md) | 5 | auth |
| [XXE / XML Attacks](docs/categories/xxe.md) | 5 | injection |
| [XSSI / Data Leakage](docs/categories/xssi.md) | 5 | web |
| [Deserialization](docs/categories/deserialization.md) | 4 | injection |
| [HTTP Header / CRLF / Host Injection](docs/categories/header-injection.md) | 4 | web |
| [SAML / SSO](docs/categories/saml-sso.md) | 4 | auth |
| [Business Logic Flaws](docs/categories/business-logic.md) | 3 | logic |
| [Browser / Client-Side / Electron](docs/categories/browser-client.md) | 3 | web |
| [Payments & Money Flaws](docs/categories/payments.md) | 2 | logic |
| [Android / Mobile](docs/categories/android.md) | 1 | mobile |
| [Unrestricted File Upload](docs/categories/file-upload.md) | 1 | web |
| [HTTP Request Smuggling / Cache Attacks](docs/categories/request-smuggling.md) | 1 | web |
| [Open Redirect](docs/categories/open-redirect.md) | 1 | web |
| [Information Disclosure / Secrets](docs/categories/info-disclosure.md) | 1 | recon |
| [Smart Contracts / Web3](docs/categories/smart-contracts.md) | 1 | web3 |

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

_Last built: 2026-12-18_
