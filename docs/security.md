# Security Rules

Mapped to [OWASP Top 10:2025](https://owasp.org/Top10/). ✅ met · 🟡 partial · ⬜ not yet

| ID | Rule | OWASP | Where | Proof | Status |
| --- | --- | --- | --- | --- | --- |
| S1 | No secrets in code or git | A07 | all | PCAT action in CI, GitHub push protection | ✅ |
| S2 | Never log secrets or tokens | A09 | F1 | log-capture test | ⬜ |
| S3 | Parameterized SQL only | A05 | F1 | ruff S608 | 🟡 |
| S4 | Validate OpenSky data before storing | A05 | F1 | callsign BVA TC1, TC2, TC12 (positions still to do) | 🟡 |
| S5 | Render OpenSky text as text, not HTML | A05 | F2, F3 | `<script>` callsign test | ⬜ |
| S6 | API returns only needed fields | A01 | F2 | response keys test | ⬜ |
| S7 | Serve only `static/` | A02 | F2 | `/.env`, `/.git` → 404 test | ⬜ |
| S8 | Pin third-party scripts with SRI | A03 | F2 | `integrity` attr test | ⬜ |
| S9 | No CORS headers | A02 | F2 | header test | ⬜ |
| S10 | Security headers on every response | A02 | F2 | header test | ⬜ |
| S11 | HTTPS only + HSTS | A04 | online | Fly config, header test | ⬜ |
| S12 | No debug mode or stack traces | A10 | online | forced-500 test | ⬜ |
| S13 | Rate limit the API | A06 | online | 429 test | ⬜ |
| S14 | Pinned deps, vuln-scanned | A03 | all | exact pins, Dependabot alerts | ✅ |
| S15 | Hardened CI | A03 | CI | read-only token, GitHub-owned actions plus our own PCAT action only, Dependabot bumps | ✅ |
| S16 | Database never exposed | A01 | online | Fly config | ⬜ |
| S17 | Spend caps (Fly, OpenSky credits) | A06 | F1, online | billing alert, F1.7 | ⬜ |
| S18 | Never fetch visitor-supplied URLs or paths | A01 | all | no such input | ✅ |

## When user accounts are added

- Auth checked on the server for every protected route (A01)
- Users can only read and change their own records (A01)
- Passwords hashed with Argon2 or bcrypt, never stored or logged (A04)
- Session cookies are `HttpOnly`, `Secure`, `SameSite` (A07)
- CSRF protection on every form (A01)
- Login rate limited, against credential stuffing (A07)
- Same error for "wrong email" and "wrong password", against user enumeration (A07)
- Reset links built from a fixed site URL, never the request's host header (A07)
- Email verified before an account is usable, against pre-hijacking (A07)
- Uploads checked for type and size, stored outside `static/` (A06)
