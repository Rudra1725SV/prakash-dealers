# Public repository review — 2026-12-17

## Scope and decision

Reviewed the static frontend, build scripts, tests, documentation, optimized assets, Git configuration, and the single reachable Git commit before this documentation update. No blocking credential disclosure or asset license issue was found for this **fictional demonstration**. This is a scoped source review, not a guarantee of security or a legal clearance of depicted properties.

## Repository and secret checks

- Git history contained one commit (`bc88ecd`) and 112 unique blobs. A pattern scan decoded 70 UTF-8 text blobs and found no selected private-key, AWS, GitHub, Vercel, Stripe, Google API key, JWT, or credential-assignment patterns. It cannot detect every possible secret or prove a token was never present elsewhere.
- No environment file, Vercel local state, generated `dist/`, original high-resolution image, dependency directory, or ZIP package was tracked. `git check-ignore` confirmed the local `.env.local`, `.vercel/`, `dist/`, archives, and tool caches remain excluded.
- There are no production package manifests or runtime dependencies. The site has no database, authentication, payment handling, API, or customer-data transport.
- Source review found no unsafe HTML insertion, dynamic code execution, browser storage, third-party script, or user-controlled network sink in production JavaScript. The sample-only inquiry prevents native submission and production CSP sets `form-action 'none'` and `connect-src 'none'`.

## Asset review

- All nine documented photo source pages displayed a free Unsplash License designation on review. The [Unsplash License](https://unsplash.com/license) permits copyright use and distribution, including commercial use. The material texture creator display name was corrected to Ingmar (@visualsbying) in the manifest and credits.
- The 36 distributed WebP files contained no EXIF, XMP, or ICC metadata detected by Pillow. The build verified hashes for 43 allowlisted assets. Font license notices for Instrument Serif, Inter Tight, and Geist Mono are distributed with the WOFF2 files under SIL OFL 1.1. The favicon is a simple project-authored SVG.
- Unsplash copyright permission does not document property releases, trademark rights, or endorsement. The site presents the homes as fictional, illustrative studies. Obtain verified rights and listing facts before using these photographs to market actual properties.

## Executed validation

| Check | Result |
| --- | --- |
| `node --check frontend/scripts/main.js` | Passed |
| `node security/build.mjs` | Passed; 52 public files, 43 asset hashes |
| `node security/test.mjs` | Passed; 160 static assertions |
| `python -B tests/check_site.py` | Passed; 6 pages, 0 errors |
| `python -B security/verification_test.py` | Passed; 48 supplementary checks |
| `python -B security/independent_test.py --http-only` | Passed; 20 HTTP/build checks; browser portion skipped by flag |
| Python AST parse | Passed; 12 Python files |
| `git diff --check` | Passed |

No dedicated lint configuration exists. The Playwright browser suite was not run in this checkout because Playwright is not installed. Earlier browser evidence is retained in this directory, but it is not represented as a new pass. No production deployment was changed during this review.
