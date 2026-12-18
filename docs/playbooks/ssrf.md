# SSRF Checklist
- [ ] Find every feature where the server fetches a URL: webhooks, importers, previews, PDF/image renderers, avatar-by-URL, SSO metadata, integrations.
- [ ] Prove reachability with an out-of-band callback host you control before anything internal.
- [ ] Test parser differentials: redirects, alternate IP encodings, DNS rebinding, scheme handling, URL parser confusion.
- [ ] Cloud context: check whether metadata services are reachable and whether v2/token protections are enforced. **Stop at proof**; never pull real credentials into your notes.
- [ ] Blind SSRF still has impact when it reaches internal HTTP admin panels or triggers state changes; document the evidence you can safely show.
Reading: [SSRF writeups](../categories/ssrf.md)
