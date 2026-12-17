# Prakash Dealers

A cinematic, responsive real estate frontend prototype built as a fictional architectural portfolio. **The properties are illustrative and are not offered for sale.** The inquiry flow is a demonstration: it does not send, save, or book anything.

**Live demo:** [prakash-dealers.vercel.app](https://prakash-dealers.vercel.app)

## Features

- Editorial homepage and four property studies with responsive photography.
- Scroll-led chapters, subtle motion, and a reduced-motion/static mode (`?static`).
- Keyboard-accessible navigation, image gallery, and sample-only inquiry dialog.
- Self-hosted fonts and images; no analytics, tracking cookies, external scripts, or runtime packages.
- Vercel production build that publishes only an explicit allowlist of files, verifies asset hashes, and applies security headers.

## Technology

HTML, CSS, and browser JavaScript power the site. Python standard library scripts generate the source pages and provide a local preview. Node.js standard library scripts create and test the production `dist/` output. There is no framework, database, API, serverless function, or npm install step.

## Run locally

Prerequisites: Git, Python 3.9+, and Node.js 22+ for the production build. Keep the clone on drive D if following this project's local workspace convention.

```powershell
git clone https://github.com/Rudra1725SV/prakash-dealers.git
cd prakash-dealers
python -B tools/serve.py
```

Open [http://127.0.0.1:4173](http://127.0.0.1:4173). Press Ctrl+C to stop. The preview binds only to the local loopback address. `./start-preview.ps1` uses port 4174 instead. The checked-in `frontend/` files and optimized assets are ready to serve; no download or package installation is needed.

To regenerate pages after editing `tools/build.py` or `frontend/data/properties.json`, run `python -B tools/build.py`. To create and check the same static output used by Vercel:

```powershell
node security/build.mjs
node security/test.mjs
python -B tests/check_site.py
```

The production files appear in `dist/`, which is intentionally ignored by Git. `vercel.json` selects the build command and output directory. Do not add real customer data, payment handling, or submission endpoints to this demonstration without a separate security and privacy review.

## Project layout

| Path | Purpose |
| --- | --- |
| `frontend/` | Site pages, JavaScript, CSS, and optimized media |
| `tools/build.py` | Shared page templates and fictional property content |
| `source/asset-manifest.json` | Image provenance, variants, and usage notes |
| `source/asset-licenses.md` | Photo and font credits and license details |
| `security/` | Production build, security tests, audit records, and visual evidence |
| `reference/` and `reports/` | Design measurements and quality assurance notes |

## Assets and limitations

The photographs are credited on the site's Credits & Privacy page and in [`source/asset-licenses.md`](source/asset-licenses.md). They are used under the [Unsplash License](https://unsplash.com/license). Instrument Serif, Inter Tight, and Geist Mono are distributed with their SIL Open Font License notices. The original high-resolution masters are excluded from this repository.

Image licenses do not establish property ownership, releases, or commercial listing rights. The site labels the homes as fictional and makes no claim about addresses, prices, availability, or endorsement. Review [`security/audit.md`](security/audit.md) for the security assessment and its limits. Some audit documents record earlier predeployment states; the live demo is deployed separately from this Git repository.
