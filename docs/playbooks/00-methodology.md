# Master Methodology

A repeatable loop beats random poking. Every engagement runs through these six phases.

| # | Phase | Output |
|---|-------|--------|
| 0 | **Scope & rules** | Written list of in-scope assets, banned techniques, rate limits, safe-harbor text |
| 1 | **Recon** | Asset inventory: domains, IPs, apps, APIs, mobile apps, repos, cloud buckets |
| 2 | **Mapping** | Per-app map: roles, endpoints, parameters, auth flows, tech stack, trust boundaries |
| 3 | **Hypothesis** | Ranked list: "if X is true here, impact is Y" |
| 4 | **Verification** | Minimal, non-destructive proof of concept |
| 5 | **Report** | Clear, reproducible, impact-first write-up |

## Phase 0 — Scope & legal hygiene
- Read the policy twice. Test only listed assets, only with your own accounts and data.
- Stop at proof: no data exfiltration beyond one sample record, no persistence, no pivoting past the first confirmation, no DoS.
- Keep a timestamped log of every request class you send (helps triage and protects you).

## Phase 1 — Recon (breadth)
- Passive first: certificate transparency, DNS history, search engines, code hosting, archived pages, JS bundles.
- Then light active: resolve, probe HTTP(S), fingerprint tech, screenshot, diff against yesterday.
- Track **change**, not just state. New subdomain, new endpoint, new JS file = fresh attack surface.

## Phase 2 — Mapping (depth)
- Create two or more accounts per role. Most serious bugs are *cross-account* or *cross-role*.
- Record every state-changing request. Note IDs, tokens, signatures, callbacks, file handlers, URL fetchers.
- Read the front-end JS: hidden routes, feature flags, API versions, old endpoints.

## Phase 3 — Hypothesis ranking
Score each lead: `impact × likelihood ÷ effort`. Prefer:
1. Authorization gaps on object-level actions (IDOR/BOLA)
2. Auth/session/OAuth flow flaws
3. Server-side fetchers (SSRF), file processing, template and deserialization sinks
4. Business-logic and race conditions on money/limits/invites
5. Client-side (XSS) where it chains to account takeover

## Phase 4 — Verification
Smallest request that proves the claim. Re-test twice, on a clean session. Write down what would *disprove* it.

## Phase 5 — Reporting
See [report-template.md](report-template.md). Lead with impact, not technique.

## Mindset rules
- Depth on one target beats shallow scans on fifty.
- Re-read old writeups for *patterns*, not payloads: the [category index](../categories/) is organised for that.
- If a bug needs five unlikely conditions, it is a finding for the notes, not for the report.
