# Severity Quick Reference (CVSS v3.1 mindset)
| Question | Raises severity | Lowers severity |
|---|---|---|
| Attack Vector | Network, no user action | Local / physical |
| Privileges Required | None | Admin needed |
| User Interaction | None | Victim must do something unusual |
| Scope | Crosses tenant/security boundary | Stays in own account |
| C / I / A | Bulk PII, account takeover, funds, code exec | Single non-sensitive field |

Rules of thumb: self-inflicted ≠ vulnerability; cross-tenant data access ≈ High+; unauthenticated RCE/ATO ≈ Critical; always justify with a concrete attacker story.
