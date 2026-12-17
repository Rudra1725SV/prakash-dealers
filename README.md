# Prakash Dealers

Reference-led, fictional architectural property portfolio. Static frontend with no runtime packages or paid services.

## Run on drive D

From this project directory on drive D:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:TEMP=(Join-Path (Get-Location) '.tmp')
$env:TMP=$env:TEMP
New-Item -ItemType Directory -Force $env:TEMP | Out-Null
python tools/build.py
python tools/serve.py
```

Open http://127.0.0.1:4173. Stop with Ctrl+C. The server binds only to loopback. `?static` disables narrative animation; `?debug` shows chapter/progress/loading information. Source files are served directly; no bundler needed.

For the same port used during browser QA, run `./start-preview.ps1`, then open http://127.0.0.1:4174. All necessary assets are already downloaded; no installation is required.

## Edit

- `tools/build.py`: homepage and shared page templates.
- `frontend/data/properties.json`: fictional property records.
- `frontend/styles/main.css`: tokens, layout and responsive styling.
- `frontend/scripts/main.js`: navigation, gallery, demo inquiry and motion.
- `source/asset-manifest.json` and `source/asset-licenses.md`: image/font provenance.
- `reference/`: measured audit, screenshots and limits.
- `reports/`: QA and backend integration documentation.

Run the build after changing templates or property data. All four detail pages are generated from one template and remain readable without JavaScript. Navigation and page content work without animation; the demo inquiry dialog and image enlargement require JavaScript, with a readable fallback inquiry notice.

No availability, ownership, address, pricing or regulatory claims are made. Stock photography illustrates fictional design narratives. No inquiry is sent or booked; form data is cleared after completion/close and never persisted. Replace fictional records and illustrative assets with authorized verified listing data before commercial use.

## Dependencies

Runtime: browser platform only; self-hosted fonts under OFL. Tooling: Python standard library for build/server/checks; Pillow for asset conversion and contact sheets (tooling only, not shipped to visitors). No GSAP, Three.js, Lenis, external image CDN, maps, analytics or AI runtime. Exact asset licenses are recorded separately.

The site is live at https://prakash-dealers.vercel.app. Review `reports/acceptance.md` and `security/audit.md` for verification coverage and limitations.

## Security and deployment

Build with `node security/build.mjs`, verify with `node security/test.mjs` and `python -B tests/check_site.py`. This repository excludes original high-resolution masters; retain your original ZIP for those. The security reports record which local and deployed checks were completed, along with their limits.
