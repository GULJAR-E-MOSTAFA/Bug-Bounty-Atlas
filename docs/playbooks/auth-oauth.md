# Auth, Session & OAuth Checklist
- [ ] Registration/login/reset: account enumeration, token entropy, token reuse, expiry, host-header trust in reset links.
- [ ] Sessions: fixation, logout invalidation, concurrent sessions, JWT `alg`/key confusion/`kid` handling, claims trusted from the client.
- [ ] OAuth: strict `redirect_uri` matching, `state` binding, PKCE, code reuse, token leakage via referrer/fragments, implicit-flow downgrade, account linking by unverified email.
- [ ] SAML/SSO: signature validation scope, XML wrapping, audience/recipient checks, comment-injection in NameID.
- [ ] 2FA: rate limits on codes, backup-code handling, step-skipping (direct request to post-2FA endpoint), remember-me scope.
Reading: [OAuth](../categories/oauth-tokens.md) · [SAML](../categories/saml-sso.md) · [2FA](../categories/2fa.md) · [Auth bypass](../categories/auth-bypass.md)
