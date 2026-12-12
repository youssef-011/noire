# NOIRÉ — identity specification (review draft)

**Identity status:** Selected direction approved for refinement. The approved font files and OFL notices are present locally but excluded from Git; font integrity/provenance checks and rendered visual QA remain pending. See [QA status and remaining steps](B01_3_VISUAL_QA.md).
**Creative direction:** The Midnight Maison. Internal working name only.  
**Primary wordmark:** Study I — The Private Inscription. **Monogram:** Study II — Folded Stroke. Study III is rejected.  
**Brand line:** “An invisible signature.”

## System

- **Wordmark:** `NOIRÉ`, exact acute accent on É. Cormorant Garamond, intended Regular/400 variable instance, with Study I's generous editorial tracking. Geometry and spacing are drafts until the font file is available and rendered.
- **Monogram:** Folded Stroke, preserved as editable vector paths from B01.1 with no construction change. The asymmetric serifed stems and bending diagonal carry the character; single-ink fills keep the mark practical.
- **Descriptor:** `MAISON DE PARFUM`, Manrope regular, uppercase with measured tracking. Tagline remains “An invisible signature.” in sentence case.
- **Palette:** Midnight Noir `#10191C`, Charcoal `#24231F`, Ivory `#EDE7DB`, Walnut `#68452F`, Antique Bronze `#B6A58E`, Muted Olive `#4B5143`. The core logo variants use Midnight Noir/Ivory. Bronze is a restrained rule/accent, never low-contrast small text on Ivory.

## Prepared variants

Editable SVGs in [`assets/brand/logos`](../../assets/brand/logos/): primary horizontal lockup, standalone wordmark, secondary lockup with descriptor and tagline, light/dark and one-color versions, plus transparent monogram source. Favicon files provide the Folded Stroke in light and dark grounds at 16, 24, 32, and 48 px. These are review drafts, not unconditional final releases. The wordmark is live text so lettering remains editable; no outlined logo is issued before font review.

## Clear space and minimum sizes — provisional recommendations

- Let **N** equal the monogram's full cap height. Keep at least **0.5N** clear around the combined horizontal lockup and standalone wordmark; keep the same distance between monogram and wordmark.
- Use the secondary lockup only when the complete lockup renders at **240 CSS px wide or more** so the descriptor/tagline remain legible.
- Provisional digital minima: primary combined lockup **200 px wide**; wordmark **140 px wide**; standalone monogram **24 px**. The 16 px favicon uses the same master geometry with a smaller intrinsic size; no optical reduction has been validated.
- These recommendations need font-loaded browser and physical-size review. No printed minimum, clear-space test, or browser pixel check has been performed.

## Contrast check

Local relative-luminance calculations for the logo pairings: Midnight Noir/Ivory **14.48:1**; Charcoal/Ivory **12.77:1**; Antique Bronze/Ivory **1.95:1**; Antique Bronze/Midnight Noir **7.44:1**. Bronze on Ivory is decorative only. Color calculations do not validate rendered type, resizing, focus states, or overall accessibility. Logo contrast rules do not replace interface text checks.

## Typography and release gate

Cormorant Garamond v4.002 is pinned to official upstream tag `v4.002` (commit `b149467f785bc38e5417b68faa2d32bac8d7db5f`), variable file `CormorantGaramond[wght].ttf`, SIL OFL 1.1. Manrope v4.504 is pinned to Google Fonts commit `8f9a401dbb3793e0d1264b15d96aa253f05280f5`, variable file `Manrope[wght].ttf`, SIL OFL 1.1; upstream source commit is recorded as `6f81ebecdf65e4463b798cc07b16a4f8d5216917`. See [project-local font acquisition notes](../../assets/brand/fonts/README.md). **Both files and their license notices are present locally and excluded from Git.**

The review HTML includes project-local font-face paths and a loading guard that hides brand previews until both intended font faces load. The guard has not been browser-tested. No visual font validation or logo outline conversion has occurred. Outline variants require the approved fonts, lettering review, and an approved safe local outlining tool.

## Not approved or verified

No unconditional final identity release, production font rendering, packaging design, product implementation, B02 work, public deployment, trademark clearance, or domain clearance. NOIRÉ and its catalogue remain fictional demonstration content; trademark and domain availability are unverified.
