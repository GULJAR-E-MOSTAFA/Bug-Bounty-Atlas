# Report Template

```
Title:        <Vuln class> in <feature> allows <attacker> to <impact>
Severity:     <CVSS vector + your rationale in one line>
Asset:        <exact URL / app / version>

## Summary
Two sentences: what is broken, who is harmed, how bad.

## Impact
Concrete attacker gains. Quantify (how many users/records/dollars). State preconditions honestly.

## Steps to reproduce
1. Create accounts A (attacker) and B (victim).
2. <exact request or UI action>
3. Observe <exact response / state change>.
(Include raw requests; redact tokens.)

## Proof
Screenshots / short video / response excerpts. One sample record only.

## Root cause (optional)
Why the server trusted X.

## Suggested fix
Concrete and minimal.
```

**Triage-friendly habits**
- One report per root cause. Chain only when the chain is the impact.
- Say what you did *not* do (no bulk access, no destructive actions).
- Reproduce on a fresh session before submitting; attach the exact timestamp.
- Be calm and factual on severity disputes: restate the impact path, don't argue adjectives.
