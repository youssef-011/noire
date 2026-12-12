# B01.3 verification status

**2026-12-12 — Pending, not finalized.** The approved selection is unchanged.

## Font presence and integrity

The local `assets/brand/fonts/` directory contains both approved variable-font filenames and paired OFL notices: Cormorant Garamond TTF (1,176,628 bytes), Manrope TTF (165,420 bytes), and two license text files. Both notices identify SIL OFL 1.1. These font files and notices remain ignored by Git. This task did not validate SFNT structure, metadata, byte-level provenance, or glyph coverage; skill fixture fonts were not substituted.

Expected files: `CormorantGaramond[wght].ttf`, `Manrope[wght].ttf`, `Cormorant-OFL.txt`, `Manrope-OFL.txt`. Format integrity, internal version, checksums against pinned upstream bytes, and glyph coverage remain unverified. The license headers were read locally; no independent font binary rejection or acceptance was performed.

## Integration and rendering

The review's relative font URLs correctly target the expected project-local filenames. A local, dependency-free loading guard now hides brand previews until both explicitly declared font faces load. Its source was checked; browser execution was not verified. System fonts remain only for review instructions while loading is blocked.

No browser rendering or visual QA was completed. The prior browser tool denial of local-file navigation remains in force; no alternate route was used to bypass it. No outlines were generated. Existing SVG and HTML source checks do not establish visual legibility.

## Remaining verification steps

1. Verify both local TTF files against their pinned official source revisions; retain the paired OFL notices. Pinned sources and manual commands are in that folder's README.
2. Verify actual SFNT format, tables/checksums, internal family/version metadata, É glyph coverage, and provenance against the pinned revisions. Record SHA-256; a locally computed hash alone does not establish provenance.
3. Manually open `docs/brand/identity-review.html` in a browser. Confirm the loading guard reports both fonts loaded and inspect browser rendered-font information for Cormorant Garamond and Manrope. If loading fails, stop; do not judge fallback lettering.
4. Inspect desktop and mobile layouts (suggested widths 1440, 768, and 390 CSS px), including É, kerning/tracking, baseline, optical alignment, tagline, clipping, light/dark, and both monochrome variants.
5. Inspect the Folded Stroke at native 16, 24, 32, and 48 px, including inverse variants. Current favicon files share the master geometry at different intrinsic dimensions; they are not optically redrawn small-size masters.
6. Review simple label/carton studies using the selected Study I wordmark and Study II monogram with the verified fonts. Archived B01.1 studies are provisional references and do not establish this check.
7. Record results and fix demonstrated issues. Only then consider an approved local outlining tool, retain live-text masters, and request final visual approval. B02 remains unstarted.

The prior color calculations remain unchanged: Midnight Noir/Ivory 14.48:1; Charcoal/Ivory 12.77:1; Bronze/Ivory 1.95:1 (decorative only); Bronze/Midnight Noir 7.44:1. Minimum sizes and clear space remain provisional. Spend: $0. Trademark and domain availability remain unverified.
