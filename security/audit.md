# Hardened project reverification

## Recommendation
Local checks support a user-authorized protected preview. Public release remains conditional on actual Vercel HTTPS, header, routing and account-setting verification. No deployment occurred. This is a scoped review, not a guarantee of security or ASVS certification.

## Scope and preserved fixes
Input: D:/testsitesec/prakash-dealers-hardened.zip. Work copy: D:/testsitesec/hardened-verification/prakash-dealers. The supplied audit was security/INDEPENDENT-AUDIT.md, not a root audit.md. Its statements were treated as claims to verify, not operational instructions.

Independently inspected build allowlist, file/realpath validation, 43 SHA-256 asset pins, Vercel headers, ignore rules, local-only debug, sample-only form, reset clearing and actual browser sinks. Existing fixes were retained. Static HTML/CSS/ES modules, no production package dependencies, API, database, payment or external form service. Scripts and fonts are same-origin. Credit hyperlinks are intentional external navigation. Query/hash input does not enter HTML; review strings use textContent. Native dialogs handle modal focus/Escape. Gallery sources are authored local asset paths. No storage or request API in production JavaScript.

## Additional findings and fixes
1. **Low, conditional build-time HTML injection / unsafe file path:** tools/build.py interpolated several property JSON text fields without escaping and accepted arbitrary IDs. This is not a remotely reachable input today; exploitation requires changing trusted build data. Applied HTML escaping to property text and validated IDs as lowercase filename slugs. Supplementary tests inject markup into text fields and reject a traversal ID. No CSS, font, animation or asset changes.
2. **Medium, packaging regression risk:** tools/package.py omitted security/, vercel.json and ignore files, so its exported project lost the hardened build/deployment controls. Included those files and added independent extracted Node build/security checks. Package extraction and tests passed.
3. **Test infrastructure only:** independent_test.py imported Playwright before non-browser checks, preventing dependency-free use. Added explicit --http-only mode and truthful incomplete browser status. Original browser branch retained; equivalent browser flows and separate CSP probes were executed through the supported browser surface instead.

## Completed and passing
- Production build: 52 allowlisted files; all 43 pinned assets verified.
- Existing security/test.mjs: 160 static assertions. These are not 160 exploit tests.
- Existing tests/check_site.py: six HTML pages, zero internal-link/asset errors.
- node --check frontend/scripts/main.js: pass.
- Existing independent_test.py --http-only: 20 checks; three exclusion canaries, asset tamper rejection, three header comparisons, twelve excluded-route responses and POST rejection. Loopback static server emulates configured headers, not Vercel routing.
- security/verification_test.py: 48 supplementary checks covering content encoding, unsafe ID rejection, asset hashes and output exclusion of audit fixtures/backends.
- Browser CSP fixture: seven positive enforcement checks: inline script, inline event handler, eval, external script, same-origin fetch, form submit and base URI blocked. securitypolicyviolation events recorded. Fixture includes deliberately hostile code; never published by the allowlist. External script assertion is supported by distinct script-src-elem violations for the inline and external attempts; no external service data was submitted.
- Real review renderer with escaped malicious default name: literal <img ... onerror=...> appeared as text, zero image elements in review. Fixture modifies only the initial name value in served HTML; actual production main.js handles it. This tests the sink, not a remote exploit path.
- Desktop email and mobile phone demo: reached completion, review text cleared, readonly personal-data controls verified; mobile menu and apartment next-image gallery worked.
- Static mode: statement becomes relative; living control selects 22:00/bath image.
- Scroll animation: clip-path changed from 44%/43% and opacity 0 to approximately 11.85%/11.58% and opacity 1, then reversed. Current-page console inspection returned no errors.
- All six pages at 1440x900, 768x1024 and 390x844: fonts loaded, no document horizontal overflow, no visible heading overflow. Screen-reader-only clipped headings excluded appropriately.
- Visual regression: desktop and mobile hero captures exactly match the existing local frontend baseline (zero pixel differences). Actual screenshot raster sizes were 1425x891 and 375x811; requested browser viewports differ due capture scaling. No pixel-perfect claim for every section/state. All six HTML files remain equivalent to supplied HTML after entity decoding/newline normalization; CSS and all assets unchanged.
- Credential pattern scan: 73 text files at scan time, zero selected token/private-key pattern matches. Binary files, archives and caches excluded. No Git directory/history supplied. This does not establish absence of every possible secret.
- Exported ZIP extracted on D:; regenerated HTML and production build, links and static security assertions passed.

Evidence: results.json, independent-results.json, verification-results.json, browser-csp-results.json, xss-results.json, responsive-results.json, browser-console.json, visual-results.json, markup-equivalence.json, source-comparison.json, reverification-secret-scan.json and PNG captures in this directory.

## Failed attempts and limits
Initial HTTP harness attempt was denied by local sandbox socket permissions; rerun with authorized loopback access passed 20/20. Initial browser navigation timed out, but the loaded page was recovered and probe results read. No unresolved executed application acceptance-test failure remains. These infrastructure failures are not counted as successful first attempts.

Unexecuted: actual Vercel build/schema validation by the platform; deployed TLS/redirects/HSTS and headers; account protection eligibility; remote CDN routing/error caching; frame-ancestor embedding attack; automated nosniff MIME-confusion probe; OS reduced-motion emulation; exhaustive screen-reader/keyboard and all-animation-state pixel regression; full network HAR or long-duration memory profiling; Git-history scanning. The prior Playwright browser branch was not launched in this run; supported browser checks replace its stated scenarios. No third-party CVE scanner was run: there are no production npm/Python dependencies; optional Pillow/Playwright authoring/test environments are outside the production build and need normal patch maintenance.

## Residual risks and deployment checklist
- Only reviewed static output may be hosted. Do not serve the project root or the audit server publicly. Audit-only __audit, __xss and __baseline paths do not exist in dist.
- Hash pins detect unintended asset changes, not a compromised maintainer who updates both files and manifest. Repository/build-account compromise remains a trust boundary. No uploaded or remote property data is supported.
- Same-origin script CSP intentionally permits the one authored module. Reassess if uploads, external scripts or APIs are introduced. CSSOM property updates support motion under current CSP; no unsafe-inline was added.
- Use project root, Framework Other, build node security/build.mjs, output dist, install echo No dependencies required; compatible supported Node 22+ (local tests used Node 25.4.0). No environment variables/secrets needed. No backend/functions.
- Keep source/log protection, MFA and fork protection enabled; use available protected preview settings and confirm account/plan eligibility without enabling paid features. Disable optional injected analytics/toolbar until separately tested. Confirm commercial hosting eligibility.
- After authorization, verify domain HTTPS/certificate and HTTP redirect, all configured headers on homepage/detail/404, exclusion routes and no submissions in browser network. Public release waits for this evidence.
- HSTS is one year, without preload/includeSubDomains; add broader scope only after domain/subdomain ownership review.

## Repeat
node security/build.mjs
node security/test.mjs
python -B tests/check_site.py
python -B security/verification_test.py
python -B security/independent_test.py --http-only
python -B security/browser_server.py

Open localhost:4180/__audit/probes.html for CSP results; /__xss.html exercises hostile default text through the actual inquiry. Use normal / and property routes for UI. Stop server afterwards. Browser fixture results must be checked, not inferred from HTTP success. Run python -B tools/package.py to export and independently validate a reusable project ZIP.

## Guidance consulted
https://vercel.com/docs/project-configuration/vercel-json
https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
The review applies frontend injection, configuration, supply-chain and data-exposure controls proportionate to this static architecture. It does not claim complete OWASP coverage.

## Final local preflight — 2026-11-30

Rebuilt production output and reran 160 static assertions, 48 supplementary assertions, six-page link/asset validation, JavaScript syntax and 20 loopback HTTP/build checks: all passed. Repeated browser checks for all six pages at 1440, 768 and 390 CSS-pixel viewport widths: fonts loaded, no visible heading/document overflow or completed broken images. Desktop email/mobile phone demonstration, consent blocking, review clearing, menu navigation, gallery Next/Escape and living control passed. Seven CSP probes blocked again. Console check before hostile probes returned no errors. Browser navigation timeouts recovered with readable page state; no failing application result. Evidence: final-preflight.json. Local preview left running at http://127.0.0.1:4180/ at user request. Hosted release gates above remain unchanged; no deployment occurred.
