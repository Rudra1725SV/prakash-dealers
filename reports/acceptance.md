# Acceptance report — 2026-11-29

## Delivered

Ten-chapter homepage, four statically generated property detail pages, coherent three-image apartment gallery, single-image galleries for other properties, full-screen mobile navigation, three-step local-only inquiry, native scroll-driven statement/living stages, static and debug modes, local WebP assets/mobile crops, self-hosted fonts, license records and backend boundary documentation.

This is a working reference-led frontend adaptation. It is **not** certified as an exact reproduction or as satisfying every visual-fidelity acceptance criterion in the master brief. No publication, commit, purchase or generation-credit spending occurred.

## Executed checks

| Check | Result and scope |
| --- | --- |
| Static build | Pass — homepage and four property pages generated from shared templates/data. Credits page generated separately. |
| Internal links/assets/fragments | Pass — all six HTML pages; tests/check_site.py reports zero errors. |
| JavaScript syntax | Pass — node --check frontend/scripts/main.js. |
| Desktop/tablet/mobile resizing | Pass — 1920×1080, 1440×900, 1366×768, 1024×768, 768×1024, 390×844 and 844×390. Document scrollWidth equals clientWidth at each tested size. |
| Image loading | Pass in traversed homepage — no completed broken images. Mobile hero currentSrc confirmed art-directed mobile WebP. |
| Homepage navigation | Pass — Explore Properties and contact links reach correct sections. |
| All four property pages | Pass — collection entry and next-property chain open correct pages. |
| Apartment gallery | Pass — opens and Next selects kitchen image from same documented shoot; close works. |
| Mobile menu | Pass — full-screen layout, close control and working navigation. |
| Inquiry | Pass — desktop email path and mobile phone path. Empty required fields blocked; malformed phone blocked; valid sample data progresses; property interest preselected from detail page. |
| Completion honesty/privacy | Pass — explicit demonstration result; name cleared; Next/Back hidden after completion; no transport implemented. |
| Keyboard | Partial pass — Tab focus advances to brand; Escape closes dialog. Native dialog focus trapping used; exhaustive screen-reader/focus-order testing not performed. |
| Static mode | Pass — sticky stages become relative, pending entrance states removed, content remains visible. Living buttons continue to work. |
| Debug mode | Pass — mode, chapter, scroll/progress and loaded-image counters shown only with query flag. |
| Downward scrolling | Pass — reached exact page bottom; images available. Long automation batch timed out after traversal; bottom state independently confirmed. |
| Rapid reverse scrolling | Pass — returned from bottom to scrollY 0 without horizontal overflow. |
| Console | Pass for observed flows — browser captured zero error entries. |
| Frontend security review | No fetch, browser storage, cookie writes, unsafe innerHTML insertion, credentials or third-party scripts. CSP blocks connect-src/form-action. See backend-integration.md. |

## Fixed during browser QA

- Desktop menu button incorrectly inherited the generic pill display value.
- Hidden form controls incorrectly remained visible because CSS overrode the hidden attribute.
- Narrow evaluation grid caused mobile horizontal overflow; grid children now shrink and images have explicit sizing.
- Mobile hero title wrapped to three lines; corrected to intended two-line composition.

## Unexecuted / limited checks

- No-script response tested at 390x844: zero script elements, relative narrative stages, visible mobile navigation, no overflow and working fallback inquiry anchor. Uses server script removal, not browser JavaScript-disable settings.
- Missing-image fault injection tested: HTTP 404 responses receive accessible fallback descriptions; hero remains readable and inquiry opens.
- Two-second image/font response delay tested: hero recovers with no horizontal overflow. This is response-delay simulation, not bandwidth throttling.
- OS reduced-motion emulation and genuine bandwidth throttling remain unexecuted; reduced-motion implementation reviewed only.
- Long-duration memory profiling, precise CLS measurement, network HAR inspection and automated contrast audit not performed. Browser read-only evaluation did not expose the performance API.
- No continuous reference video recording capability was available. Not every reference section/animation state was captured at every viewport; exact source easing and timing, Pine Court detail and every hover state remain unverified.
- Reference and implementation use different photographs and original identities. Comparison sheets assess proportions and composition; no pixel-equivalence score is claimed.
- No matching free footage was acquired. Motion uses photographs and browser transforms, not genuine video. Apartment times are explicitly imagined narrative moments, not capture timestamps.
- Three other properties deliberately use smaller single-photo galleries instead of unrelated rooms. No floor plans, addresses, prices, verified specifications or availability were fabricated.

## Visual review

Saved desktop/mobile/collection comparisons in visual-comparison/. Shared characteristics: serif/mono hierarchy, restrained paper/stone/charcoal palette, 20px desktop gutters, full-height photo arrival, split editorial compositions, staggered method/collection images and large concluding wordmark. Differences: original wordmark uses bold system sans rather than the proprietary reference mark; real stock photography changes mood and material continuity. These are explicitly documented adaptations.

## Package verification

The ZIP preserves frontend/, tools/, tests/, source metadata, reference audit and reports. CRC check passed. An independent extraction on D: rebuilt all generated pages and passed the six-page internal-link/asset check. Original high-resolution downloads and caches are excluded; optimized runtime assets are included. Optional asset-regeneration scripts require reacquiring originals. The temporary normal-preview server had stopped by the final handoff; use start-preview.ps1 to run the delivered site.
