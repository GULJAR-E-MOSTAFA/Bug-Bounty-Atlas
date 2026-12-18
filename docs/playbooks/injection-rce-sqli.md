# Injection Checklist (SQLi / Command / Template / Deserialization)
- [ ] Identify interpreters behind inputs: database, shell, template engine, XML parser, serializer, image/document converters.
- [ ] Detect with **benign differential probes** (syntax errors, timing deltas on a tiny value, arithmetic that changes output). No destructive payloads.
- [ ] Fingerprint the engine, then research that engine's behavior.
- [ ] For NoSQL/JSON APIs: test operator injection and type confusion.
- [ ] File processors (images, PDFs, archives, office docs) are classic RCE/SSRF/XXE carriers.
- [ ] Prove with the smallest safe artifact (e.g. version string, harmless command output); stop there.
Reading: [SQLi](../categories/sqli.md) · [RCE](../categories/rce.md) · [Deserialization](../categories/deserialization.md) · [XXE](../categories/xxe.md)
