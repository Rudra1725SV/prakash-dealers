# Implemented motion registry

Reference evidence and independent adaptation are distinguished below. Exact source durations/easing were not extracted.

| Effect | Evidence | Implementation |
| --- | --- | --- |
| Text entrance | Visible delayed reveals in reference | 700ms opacity/24px translate on intersection; cubic-bezier(.2,.65,.3,1). Implementation tuning, not measured source timing. |
| Statement image expansion | Enlarged inline image over pinned statement observed | 260vh desktop / 190vh mobile section; sticky viewport; normalized progress .15–.80 expands inset 44%/43% to zero, 60px rounding to zero. Reversible. |
| Staggered method imagery | Verified four descending columns | Static 0/70/140/210px offsets; two-column stagger on smaller screens. |
| Image hover | Property image interaction pattern | 1.035 scale / 700ms. Original timing unverified. |
| Living stage | Same reference room changes with time controls | Sticky narrative with explicitly illustrative photography; 300vh desktop / 220vh mobile; five synchronized controls. No real video or fabricated environmental measurements. |
| Chapter indication | Reference chapter and acoustic progression | Actual current chapter text only. No invented acoustic values. |

One requestAnimationFrame is scheduled on scroll/resize/input, not an endless animation loop. Section geometry is cached on load/resize/font completion. Scroll reads happen before style writes. Native scrolling is preserved. Reduced-motion and `?static` disable sticky narrative pacing and nonessential transforms. All primary content is visible before JavaScript executes.
