# XSS Checklist
- [ ] Map **sinks**: HTML context, attribute, JS string, URL, `innerHTML`/`document.write`/`eval`/`postMessage` handlers, template engines (client-side template injection).
- [ ] Map **sources**: query, hash, referrer, `window.name`, stored fields, file names, JSON/API responses rendered later (blind: admin panels, support tools, logs, emails).
- [ ] Identify context before choosing a proof: a harmless `alert`/`console.log` marker is enough to prove execution.
- [ ] Check sanitizer and CSP behavior: allowed script gadgets, trusted domains, JSONP endpoints, `base` tag, dangling markup.
- [ ] Check non-obvious carriers: SVG/PNG content-type confusion, markdown, PDF/HTML previews, email rendering.
- [ ] Escalate honestly: self-XSS alone is low; XSS + login CSRF, cookie scope, or OAuth/token exposure raises it.
Reading: [XSS writeups](../categories/xss.md)
