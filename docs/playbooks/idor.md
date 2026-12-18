# IDOR / Access-Control Checklist
- [ ] Two accounts per role, plus one unauthenticated session. Replay each request across all three.
- [ ] Vary identifiers everywhere: path, query, body, headers, GraphQL variables, WebSocket frames, signed URLs.
- [ ] Test every verb and API version (`GET` allowed, `PUT/DELETE` forgotten; `/v1` guarded, `/v2` not).
- [ ] "Unguessable" IDs leak elsewhere (emails, exports, referrers, search, error messages).
- [ ] Function-level checks: can a low role call admin endpoints directly?
- [ ] Mass assignment: add `role`, `isAdmin`, `owner_id`, `price` to writes.
Reading: [IDOR writeups](../categories/idor.md)
