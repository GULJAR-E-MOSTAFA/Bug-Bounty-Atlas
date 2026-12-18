# Business Logic & Race Conditions
- [ ] Write the *intended* state machine, then try to skip, repeat, reorder, or parallelise steps.
- [ ] Limits and one-time actions (coupons, votes, invites, withdrawals, trials): send the same request concurrently and verify counters server-side.
- [ ] Numeric edges: negative, zero, huge, fractional, currency/unit mismatches, rounding.
- [ ] Trust boundaries: prices, totals, roles or plan IDs that the client supplies.
- [ ] Multi-tenant leaks: invites, shared links, exports, webhooks, notifications.
Reading: [Race](../categories/race-condition.md) · [Logic](../categories/business-logic.md) · [Payments](../categories/payments.md)
