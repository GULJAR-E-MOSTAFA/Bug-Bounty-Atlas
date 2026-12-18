# Contributing
1. Add new links to a file in `sources/` (or a new `sources/*.md`, then register it in `scripts/build.py`) using `- [Title](URL) by Author`, under a heading that matches an upstream-style section.
2. Run `make build`. The classifier places it; if it lands in `misc`, add a keyword rule in `KEYWORDS`.
3. Do **not** edit generated files (`README.md`, `docs/categories/*`, `data/*`, `site/index.html`) by hand.
4. Playbooks (`docs/playbooks/`) are hand-written: keep them tool-agnostic, scope-first, and non-destructive.
5. No working exploit code against named live targets; link to disclosed reports instead.
