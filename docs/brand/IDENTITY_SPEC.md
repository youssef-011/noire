# NOIRÉ — identity specification

**Identity status:** The owner approved The Midnight Maison identity direction after reviewing font-loaded desktop previews on 2026-12-12. Displayed desktop variants pass per owner-provided evidence. Mobile, physical packaging, native favicon sizes, and outlined production exports remain unverified; this is not a production asset release.
**Creative direction:** The Midnight Maison. Internal working name only.  
**Primary wordmark:** Study I — The Private Inscription. **Monogram:** Study II — Folded Stroke. Study III is rejected.  
**Brand line:** “An invisible signature.”

## System

- **Wordmark:** NOIRÉ, exact acute accent on É. Cormorant Garamond at intended Regular/400 with Study I generous editorial tracking. Owner approved the rendered desktop preview; mobile rendering and production export checks remain open.
- **Monogram:** Folded Stroke, preserved as editable vector paths from B01.1 with no construction change. The asymmetric serifed stems and bending diagonal carry the character; single-ink fills keep the mark practical.
- **Descriptor:** `MAISON DE PARFUM`, Manrope regular, uppercase with measured tracking. Tagline remains “An invisible signature.” in sentence case.
- **Palette:** Midnight Noir `#10191C`, Charcoal `#24231F`, Ivory `#EDE7DB`, Walnut `#68452F`, Antique Bronze `#B6A58E`, Muted Olive `#4B5143`. The core logo variants use Midnight Noir/Ivory. Bronze is a restrained rule/accent, never low-contrast small text on Ivory.

## Prepared variants

Editable SVG masters in [assets/brand/logos](../../assets/brand/logos/): primary horizontal lockup, standalone wordmark, secondary lockup, light/dark and one-color versions, plus transparent monogram source. Favicon variants exist at 16, 24, 32, and 48 px but native small-size legibility is not verified. These are editable masters, not unconditional production releases; no outlined logo is issued.

## Clear space and minimum sizes — provisional recommendations

- Let **N** equal the monogram's full cap height. Keep at least **0.5N** clear around the combined horizontal lockup and standalone wordmark; keep the same distance between monogram and wordmark.
- Use the secondary lockup only when the complete lockup renders at **240 CSS px wide or more** so the descriptor/tagline remain legible.
- Provisional digital minima: primary combined lockup **200 px wide**; wordmark **140 px wide**; standalone monogram **24 px**. The 16 px favicon uses the same master geometry with a smaller intrinsic size; no optical reduction has been validated.
- These recommendations need font-loaded browser and physical-size review. No printed minimum, clear-space test, or browser pixel check has been performed.

## Contrast check

Local relative-luminance calculations for the logo pairings: Midnight Noir/Ivory **14.48:1**; Charcoal/Ivory **12.77:1**; Antique Bronze/Ivory **1.95:1**; Antique Bronze/Midnight Noir **7.44:1**. Bronze on Ivory is decorative only. Color calculations do not validate rendered type, resizing, focus states, or overall accessibility. Logo contrast rules do not replace interface text checks.

## Typography and release gate

Cormorant Garamond upstream release/tag v4.002 (commit b149467f785bc38e5417b68faa2d32bac8d7db5f) has verified pinned binary provenance; its embedded name-table version is 4.001. Manrope is v4.504. Both contain U+00C9 É, variable axes are verified, and both notices are SIL OFL 1.1. See [font verification details](../../assets/brand/fonts/README.md). Font binaries and notices remain local and excluded from Git.

The review HTML uses project-local font-face paths and a loading guard. The owner reports that both fonts loaded in the reviewed desktop preview; Codex could not independently inspect the browser. Mobile rendering and font-specific production checks remain open. No logo outline conversion has occurred.

## Not approved or verified

The identity direction is approved, but production asset readiness is not. Mobile rendering, native favicon testing, physical packaging, and outlined exports remain unverified. No product implementation, B02 work, public application deployment, trademark clearance, or domain clearance is approved or claimed.
