# TYSHA reference audit — in progress

Reference: https://tyshahello.win/
Inspection date: 2026-11-29. Method: interactive browser, screenshots and read-only computed styles.

## Verified observations

The reference renders interactively. Initial viewport was 718 × 626; a subsequent viewport measurement confirmed 1440 × 900. Screenshots have been inspected in the conversation but not yet exported into screenshots/.

- Display typography: Instrument Serif; body: Inter Tight; navigation and captions: Geist Mono.
- Backgrounds: rgb(234,230,222), rgb(220,213,201), rgb(17,17,16).
- Main light-section text: rgb(46,45,43); reversed text: rgb(234,230,222); muted method copy: rgb(201,195,184).
- At 718px viewport: hero heading 34px/34px, tracking -0.68px; section headings 40px/40px, tracking -0.8px. Statement 44px/46.64px. Body introduction 16px/23.2px; section body 18px/26.1px. Mono navigation 12px with 0.48px tracking.
- At 1440 × 900: hero heading 56px/54.88px. Hero height 900px. Main section gutters 20px; standard lower section padding often 120px.
- Hero: full-bleed low horizontal stone residence with trees, water and warm interior illumination; editorial serif headline, supporting copy, underlined actions, enormous geometric brand lettering at bottom.
- Desktop header has brand, location metadata, navigation, changing acoustic metadata and sound toggle. Compact header has brand, sound toggle and menu.
- Statement section contains large serif copy with inline rounded images. During scrolling, an architectural image enlarges over the statement while the composition remains in view.

## Remaining inspection

This is not a completed fidelity audit. Still required: all six requested viewports, each major section and intermediate animation state, reverse scrolling, mobile menu, project detail pages, contact interaction, actual screenshot exports, continuous recording if supported, exact timing/easing and full responsive geometry.

No reference assets have been acquired for reuse.

## Further interactive inspection

Hero screenshots captured at the six requested dimensions (1440/390 named desktop/mobile). Measurements for additional sizes are in viewport-measurements.json. Desktop section screenshots, a mobile menu, inquiry and detail page states are saved in screenshots/.

Verified: four method columns descend in a staggered staircase; collection uses a large left image and smaller, vertically offset right image; location is a two-column text/list composition above a wide landscape. Living stage retains a consistent room while time-of-day imagery changes. Its five buttons expose pressed state. The contact button opens a three-stage dialog with location, project preferences, then contact details. Mobile menu is full-screen charcoal with serif links and hairline dividers. Lull House detail has full-bleed opening, large bottom-left serif title, bottom metadata strip, brief, site, form, plan, materials, measured outcome and next-property navigation.

Verified responsive measurements: at 1920px h1 67.625px / h2 86.96px; at 1366px h1 56px / h2 72px; at 1024 and 768px both 56px; at 390px both 40px. All measured hero heights equal viewport height.

Audit presented in chat before implementation. Coverage limitation: not every scroll/interaction state at every size was captured; Pine Court detail, exact animation easing/durations, slow-network behavior and continuous video recording remain unverified. Browser surface does not expose recording. The implementation is a reference-led adaptation, not a claim of pixel-equivalence.
