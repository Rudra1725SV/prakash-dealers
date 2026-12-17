# Prakash Dealers â€” Independent pre-deployment audit

## Verdict
Conditional go for a protected Vercel preview; public release pending real browser regression under deployed headers and live HTTPS/routing verification. No backend, database, runtime packages, payment integration or external form processing is needed. No public deployment was performed. This is not a penetration-test certification.

## Findings and fixes
| Finding | Risk | Status |
|---|---|---|
| Recursive copy of assets/scripts/styles/properties can publish unexpected files | Medium, conditional on future file placement | Fixed with explicit file allowlist, path checks and SHA-256 checks for 43 assets. Three planted canaries were excluded; tampered asset rejected. |
| Deprecated `public` field in vercel.json | Deployment blocker | Removed. Vercel current docs explicitly say this field is unsupported and causes validation failure. |
| Existing gitignore lacks common secret patterns | Medium preventive issue | Added environment files, keys, local Vercel state and generated output exclusions. No actual secret found. |
| Hidden inquiry review retained sample text after reset | Low | Cleared on completion and close/reset. Browser verification pending. |
| CSP/HSTS/frame protection configured but not independently browser-verified | Release gate | Retained existing headers; local HTTP harness serves them successfully. Real Vercel delivery and CSP enforcement pending. |

No actual exposed credentials, database or unauthorized admin endpoint were found in the supplied static site. The design, CSS, imagery and page structure have not been modified. Existing asset hashes match their original manifest. Hash pins protect against unintended changes, not an attacker who can modify both source and manifest. All assets remain fictional/illustrative with existing credits. Independent legal clearance of every image was outside this audit.

## Executed checks
- `node security/build.mjs`: pass; 52 public files, 43 assets verified.
- `node security/test.mjs`: 160 static assertions passed (existing Codex suite rerun, not 160 individual exploits).
- `python -B tests/check_site.py`: 6 pages, no broken internal references found.
- `node --check frontend/scripts/main.js`: pass.
- Independent harness: 20 checks passed before browser restriction: 3 exclusion canaries, 1 asset tampering test, 3 local header checks, 12 local non-public route checks, 1 local POST rejection. HTTP handler simulates the intended static output and configured headers; not a test of Vercel itself.
- Pattern-based secret scan: 110 text files including nested original ZIP contents; no matches in selected credential patterns, no suspicious key/environment filenames. Binary content and Git history not scanned; archive contains no .git directory.
- Chromium started but navigation was blocked by administrator policy (`ERR_BLOCKED_BY_ADMINISTRATOR`). Browser regression, XSS execution probes, actual CSP enforcement, and visual comparison could not be completed. Test script retained for a supported local environment. No claim these tests passed.

## Deployment instructions
1. Use the hardened project root, not frontend/ or dist/ as the Vercel root. Keep a private repository if using Git. No environment variables required. Use Node 22 or a compatible supported Node release. The app has no runtime npm dependencies.
2. Import to Vercel; Framework Preset: Other; Build Command: `node security/build.mjs`; Output Directory: `dist`; Install Command: `echo No dependencies required`. The included vercel.json sets these. Do not set an API or serverless backend.
3. Start with Vercel Authentication / All Deployments protection. Vercel's September 9, 2026 announcement states it is available without extra charge on all plans. Actual eligibility and settings must be checked in the account. For public viewing, intentionally change protection after verification. Keep account MFA and fork protection enabled. Disable optional injected toolbar/analytics until CSP compatibility is tested.
4. After deployment check HTTPS redirects, certificate, actual response headers on homepage/detail/404, unknown paths, excluded paths, inquiry, gallery, scroll and mobile. Use browser DevTools console/network. Do not consider local test server proof of real CDN behavior. Only test domains you own or have permission to test.
5. Hobby plan limited to personal/non-commercial use; for commercial portfolio/client sales check eligibility or choose another appropriate host. No new subscriptions were used in this audit.

## Files
`security/independent-results.json`, `security/independent-secret-scan.json`, `security/independent_test.py`, `security/results.json` and `security/asset-sha256.json`. To run browser harness, install free Playwright and Chromium locally if not already installed, then use `python -B security/independent_test.py` (set CHROMIUM_PATH if needed). It is test-only. When changing approved assets, explicitly review and regenerate their hashes and allowlist. Original unoptimized assets/reference screenshot archive remain in user's original ZIP; deployment package omits these, existing nested ZIP and generated dist (recreated by build). Source templates and optimized assets retained.

Official references: https://vercel.com/docs/project-configuration/vercel-json#public ; https://vercel.com/changelog/protect-production-deployments-for-free-on-every-plan ; https://vercel.com/docs/plans/hobby
