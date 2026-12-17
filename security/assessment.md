# Security assessment — in progress

Deployment is NOT yet recommended pending browser regression, HTTP header verification and completion of the review. No deployment authorized or performed.

## Architecture and threat model
Static HTML/CSS/JavaScript with local images/fonts. Python authors generated HTML; dependency-free Node copies an allowlisted production tree. No API, authentication, database, payment provider or customer-data transport. Trust boundaries: maintainer to build environment, source assets to browser, Vercel edge to visitor. Principal threats: compromised source/build account, unexpected file publication, script injection, framing, form misuse and malicious asset replacement. Authentication/SQL/session controls are inapplicable to the present architecture, not certified passes.

## Findings and remediation
- Medium: deployment headers absent. vercel.json adds CSP, HSTS, frame denial, nosniff, referrer and permissions restrictions. Remote enforcement remains untested.
- Medium: deployment output unspecified, risking development-file publication. security/build.mjs copies only public pages, styles, scripts and assets to dist; excludes tooling, briefs, reports and property JSON.
- Low: demonstration accepted real personal details. tools/build.py now renders readonly sample identity fields and readonly free text; frontend/scripts/main.js uses reserved example email and fictional phone. No submission transport. Browser regression pending.
- Low: debug overlay accessible on any host. Restricted to localhost/127.0.0.1. Overlay contained layout metrics, not secrets.
- No unsafe HTML insertion or network transport found in main.js. Gallery URLs derive from authored data; review output uses textContent. This is scoped source evidence, not proof against every injection route.

## Actual results
node security/build.mjs succeeded. node security/test.mjs: 160 checks passed across source and production artifacts. python tests/check_site.py: six pages, zero errors. No Git repository was available, so history scanning could not run. Credential-pattern checks currently cover frontend/dist only; entire repository secret scanning remains outstanding. No runtime package manifests/dependencies found; optional Pillow tooling vulnerability/version assessment remains outstanding. Vercel cloud build, TLS, HTTP headers and deployed routes have not been tested.

## Dashboard and deployment checklist
Do not deploy until the assessment is complete and user authorizes it. Use project root prakash-dealers, framework Other, build node security/build.mjs, output dist, no install dependencies. Keep logs/source protection and Git fork protection enabled. No environment secrets are needed. Disable injected analytics/toolbar scripts unless separately reviewed against CSP. Use available free preview protection; do not enable paid services. Confirm HTTPS redirects and certificate on the actual domain. HSTS intentionally omits includeSubDomains/preload until all domain ownership and subdomains are reviewed. Confirm all response statuses receive headers, unknown paths return 404, and source/reports/.git/.env are inaccessible. No SPA catch-all rewrite.

## References
https://github.com/OWASP/ASVS/blob/master/5.0/en/0x12-V3-Web-Frontend-Security.md
https://vercel.com/docs/project-configuration/vercel-json
https://vercel.com/docs/project-configuration/security-settings

## Repeatable checks
Run node security/build.mjs, node security/test.mjs and python -B tests/check_site.py. Review security/results.json. These tests are static acceptance checks, not browser exploit tests or an OWASP certification.
