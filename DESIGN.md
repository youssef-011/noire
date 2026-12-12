# NOIRÉ design direction

**Status:** Identity direction and displayed desktop variants were approved by the owner on 2026-12-12. The Midnight Maison selection is closed; production asset checks remain open. See [B01.3 verification status](docs/brand/B01_3_VISUAL_QA.md).

## Direction

- **Creative direction:** Quiet Luxury; European Editorial Design; Cinematic Art Direction; Swiss Typography; Contemporary Classicism.
- **Personality:** Intimate, mysterious, timeless, refined, unisex.
- **Brand line:** “An invisible signature.” — selected tagline.
- **Identity direction:** The Midnight Maison (working creative direction, not a new brand name).
- **Selected studies:** Study I — The Private Inscription wordmark; Study II — Folded Stroke monogram. Study III — The Night Register is rejected.
- **Experience:** Editorial composition, intentional asymmetry, negative space, considered typography, and cinematic product imagery. Commerce tasks should remain clear, accessible, and easy to complete.

## Established palette

The six-color palette is preserved. Logo variants use Midnight Noir and Ivory as their primary dark/light pairing; bronze remains a restrained decorative accent.

| Name | Value | Intended role |
|---|---|---|
| Midnight Noir | `#10191C` | Deep neutral |
| Charcoal | `#24231F` | Secondary dark neutral |
| Ivory | `#EDE7DB` | Light ground |
| Walnut | `#68452F` | Warm supporting tone |
| Antique Bronze | `#B6A58E` | Restrained accent |
| Muted Olive | `#4B5143` | Supporting accent |

Selected logo contrast calculations are recorded in [the identity specification](docs/brand/IDENTITY_SPEC.md). UI contrast and interaction states remain to be validated; color must not be the sole carrier of meaning.

## Selected typography

- **Display / wordmark:** Cormorant Garamond from pinned upstream release/tag v4.002; embedded name-table Version 4.001; verified binary provenance; intended weight 400.
- **Text and interface:** Manrope, v4.504, project-local variable font.
- Both are verified at official sources as SIL Open Font License 1.1. Exact file paths, revisions, license files, and manual acquisition commands are in [the font notes](assets/brand/fonts/README.md).
- **Actual status:** Owner reports font-loaded desktop review passed for the displayed variants. Font hashes, static metadata, axes, É coverage, and OFL notices are verified. Mobile, physical packaging, native favicon sizes, and outlined exports remain unverified; editable SVG masters are preserved.

## Initial design parameters

| Parameter | Proposed value | Status |
|---|---:|---|
| `DESIGN_VARIANCE` | 8 | Initial; validate against brand consistency |
| `MOTION_INTENSITY` | 4 | Initial; validate restraint, performance, and reduced-motion behavior |
| `VISUAL_DENSITY` | 3 | Initial; validate readability and commerce needs |

## Principles and constraints

- Favor editorial hierarchy, cinematic art direction, precise typography, meaningful asymmetry, and generous negative space.
- Avoid generic AI aesthetics, excessive rounded cards, gradients, glassmorphism, decorative clutter, and unnecessary animation.
- Make the product and buying path legible without sacrificing the quiet visual tone.
- Design for readable contrast, keyboard use, visible focus, reduced motion, responsive layouts, and fast loading.
- Use licensed imagery only. Asset sources and any generated or placeholder imagery require later review and clear fictional labeling where needed.
- Never turn the proposed fragrance notes into claims about finished formulas, origin, performance, safety, or availability.

## Current approval status

The Midnight Maison direction, Study I wordmark, Study II monogram, palette, typography, and tagline are approved by the owner for the displayed desktop identity. Identity selection is closed. Responsive/mobile, physical packaging, native favicon, and outlined production checks remain open and are carried into later phases. Trademark and domain availability remain unverified.


## B02 — The Signature Collection

The owner-approved Midnight Maison identity is carried through a shared bottle system for twelve fictional fragrance concepts in three collection chapters. B02.2 refines the editable 2.5D SVG concepts with softened glass edges, muted illustrative liquid tones at approximately 85–90% of the drawn cavity, a stronger visible base, dimensional matte caps, and ivory labels. All twelve retain one shared geometry and derive treatment and label content from the [JSON catalogue](data/catalogue/signature-collection.json). The [local review](docs/brand/collections/signature-collection-review.html) includes both studio grounds, collection lineups, individual studies, label details, and enlarged material studies. These are not physically accurate models or final photography. The owner explicitly approved B02.2 and closed B02 on 2026-12-12. Responsive, production, and photorealistic rendering checks remain open; no independent browser QA or production readiness is claimed. Photorealistic renders and an optional interactive Three.js experience are later-phase considerations only.

## B03 — Packaging and product imagery status

Packaging concept assets follow the approved Midnight Maison identity and catalogue. See [the packaging specification](docs/brand/packaging/PACKAGING_SPEC.md) and [local review](docs/brand/packaging/packaging-review.html). Further packaging visualization is deferred. The [Nocturne 3D master](docs/3d/NOCTURNE_MASTER_SPEC.md) is a technically functional but visually rejected proof of concept; B03.3.1 recovery was suspended by the owner. Preserve its source, scripts, and renders as references, without using them as storefront imagery.

The storefront should use curated, consistent AI-generated imagery for the twelve fictional products. Establish one recognizable bottle, label, lighting, and crop system across the set; keep the approved identity and catalogue unchanged. Review each image for brand consistency, legibility, rights/provenance, responsive crops, alt text, and clear fictional disclosure before use. The minimum demo set is one usable hero image per fragrance; homepage and collection compositions may reuse approved images. Image generation and selection require a later authorized task. Physical packaging, print suitability, and full production photography remain unverified.

The owner-approved P01 release scope is translated into a proposed [D01 experience map](docs/design/D01_EXPERIENCE_MAP.md) and [design foundations](docs/design/D01_FOUNDATIONS.md), pending UX review. The storefront uses editorial product discovery with clear cart and guest demo checkout; Studio uses task-focused product, inventory, order, and brand settings. The twelve-image brief preserves approved identity and catalogue. High-fidelity UI, image generation, and application implementation are not approved by this documentation.
