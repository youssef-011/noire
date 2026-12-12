# NOIRÉ — Signature Collection product design system

**Status:** B02 approved and closed on 2026-12-12 after explicit owner approval of B02.2. The product definitions and bottle studies are fictional concepts, not production product specifications.

**Approval record:** The owner previously reported screenshot confirmation that the updated B02.1 review rendered, then explicitly approved B02.2 as the final NOIRÉ product design concept and authorized closure in chat on 2026-12-12. The twelve identities and editable bottle masters are preserved. This closes concept selection only; it does not imply production readiness or independent browser QA. Responsive, production, physical validation, and photorealistic rendering checks remain open.

## Source of truth

- [Signature Collection catalogue](../../data/catalogue/signature-collection.json) owns collection structure, product copy, notes, conceptual pyramids, unique IDs, slugs, and visual treatment references.
- [Collection review](../brand/collections/signature-collection-review.html) reads the JSON at runtime and uses the project-local Cormorant Garamond and Manrope files. Serve it from the NOIRE root; the local font files are intentionally not tracked.
- [Bottle-study generator](../../tools/render_signature_collection.mjs) uses Node built-ins only and writes twelve editable bottle concepts, twelve label detail crops, and one shared material-study sheet to [the concept assets](../../assets/brand/products/signature-collection/). Run it with `node tools/render_signature_collection.mjs` after editing the JSON. It uses Node built-ins only.

Product definitions are not maintained separately in the HTML. SVG label text is generated from the same catalogue, so regenerating the studies keeps spelling, notes, and names in sync. The generator does not access the network or load skill code.

## Collection structure

The twelve concepts are grouped into After Dark, Private Rituals, and Between Light & Silence. Each product has a stable NOIRE identifier and an ASCII URL slug. Scent pyramids reference IDs from each product's canonical `signatureNotes` list rather than repeating note definitions.

Families, personalities, moods, occasions, taglines, and descriptions are editorial proposals. They organize fictional content and are not claims about a finished fragrance or its performance.

## Shared bottle language

- One shared 400 × 620 SVG viewBox and common bottle geometry across all twelve studies.
- Thick rectangular glass, a broad label face, restrained chamfering, a short collar, and a matte black cylindrical cap.
- Premium ivory label with midnight ink, generous margins, Cormorant Garamond for NOIRÉ and fragrance names, and Manrope for the house descriptor, family, and note line.
- One narrow product accent rule and a low-opacity lower-glass tint provide individual color treatment. They do not replace or expand the approved six-color NOIRÉ identity palette.
- B02.2 retains nested edge paths and restrained bevels while softening bright outlines, muting liquid tones, raising the illustrative fill to approximately 85–90% of the drawn cavity, and strengthening the visible glass base. The SVG fill is a visual cue only; it does not state volume or capacity. SVG gradients and effects are restrained visual cues; the result is editable 2.5D artwork, not a physically accurate 3D model or final photography.
- The catalogue stores each product's clear/smoked glass treatment, tint, liquid tone, and illustrative level. Levels and colors do not imply a measured volume or formulation.
- The review presents a complete twelve-bottle lineup on light and dark studio grounds, individual bottle studies, enlarged label crops, and a shared material sheet.

The logo, monogram, typography, established palette, and tagline remain unchanged. The bottle drawings are original editable SVG concepts. Photorealistic rendering and an optional interactive Three.js product experience may be considered in a later approved phase; neither is part of B02.2 and no dependency is added. B03 packaging and B04 campaign photography remain separate phases.

## Content and commercial boundaries

Every product and scent concept is fictional. The catalogue intentionally contains no price, concentration, formulation, proportions, stock, availability, manufacturer, origin, safety claim, longevity claim, certification, or commercial performance statement. No trademark or product-name clearance is implied.

## Review and release gates

B02 is approved and closed for concept design. Outstanding responsive and production checks remain open; no independent browser QA or production readiness is claimed. The HTML includes responsive breakpoints and local font loading checks. Asset and reference validation is performed locally; the browser appearance has not been independently inspected for this refinement.

Outstanding B01 production checks remain open: mobile identity rendering, native favicon legibility, physical-size/print review, and outlined SVG exports. Preserve the editable logo masters. Address those checks in the phases listed in [PLAN.md](../../PLAN.md); do not mark the identity or collection production-ready from these concept studies.
