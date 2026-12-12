# B01.3 verification status

**2026-12-12 — Pending, not finalized.** The approved selection is unchanged.

## Font presence and integrity

The two local variable-font files and paired OFL notices are present and ignored by Git. SHA-256 of all four files exactly matched their pinned official source bytes. Both OFL notices state SIL OFL 1.1. Static TTF structure, name metadata, variable axes, and É cmap presence were inspected using local read-only tooling; skill fixture fonts were not substituted.

Cormorant matches the pinned v4.002 tag bytes, but its embedded name table reports Version 4.001; its wght axis is 300–700 (default 300). Manrope reports Version 4.504 and wght 200–800 (default 200). U+00C9 É is present in both cmap tables. See the font notes for hashes. The Cormorant version-label discrepancy remains unresolved.

## Integration and rendering

The review's relative font URLs correctly target the expected project-local filenames. A local, dependency-free loading guard now hides brand previews until both explicitly declared font faces load. Its source was checked; browser execution was not verified. System fonts remain only for review instructions while loading is blocked.

The page served from loopback and returned HTTP 200. Browser navigation to http://127.0.0.1:8765/docs/brand/identity-review.html was denied by the browser approval gate. No alternate browser route was attempted. Actual font loading and rendered visual QA remain incomplete. The server was stopped. No outlines were generated; no approved outlining tool was available.

## Remaining verification steps

1. Owner starts the loopback command in the font notes and opens http://127.0.0.1:8765/docs/brand/identity-review.html. Confirm the loading guard reports both fonts loaded and inspect rendered-font information. Keep all four ignored font files present; if loading fails, do not judge fallback lettering.
2. Inspect desktop and mobile layouts (1440, 768, and 390 CSS px), including É, tracking, baseline, optical alignment, tagline, clipping, light/dark, and monochrome variants.
3. Inspect Folded Stroke at 16, 24, 32, and 48 px, including inverse variants. Favicon files reuse master geometry and are not optically redrawn.
4. Review simple label/carton studies with the verified fonts.
5. Resolve the Cormorant tag versus embedded-version discrepancy with owner direction if necessary. Record results and request final visual approval. B01 remains pending; B02 is unstarted.

The prior color calculations remain unchanged: Midnight Noir/Ivory 14.48:1; Charcoal/Ivory 12.77:1; Bronze/Ivory 1.95:1 (decorative only); Bronze/Midnight Noir 7.44:1. Minimum sizes and clear space remain provisional. Spend: $0. Trademark and domain availability remain unverified.
