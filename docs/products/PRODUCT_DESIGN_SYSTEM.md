# NOIRÉ — Signature Collection product design system

**Status:** B02 collection design prepared for owner visual review. The product definitions and bottle studies are fictional concepts, not production product specifications.

## Source of truth

- [Signature Collection catalogue](../../data/catalogue/signature-collection.json) owns collection structure, product copy, notes, conceptual pyramids, unique IDs, slugs, and visual treatment references.
- [Collection review](../brand/collections/signature-collection-review.html) reads the JSON at runtime and uses the project-local Cormorant Garamond and Manrope files. Serve it from the NOIRE root; the local font files are intentionally not tracked.
- [Bottle-study generator](../../tools/render_signature_collection.mjs) uses Node built-ins only and writes the twelve editable SVGs to [the concept assets](../../assets/brand/products/signature-collection/). Run it with `node tools/render_signature_collection.mjs` after editing the JSON.

Product definitions are not maintained separately in the HTML. SVG label text is generated from the same catalogue, so regenerating the studies keeps spelling, notes, and names in sync. The generator does not access the network or load skill code.

## Collection structure

The twelve concepts are grouped into After Dark, Private Rituals, and Between Light & Silence. Each product has a stable NOIRE identifier and an ASCII URL slug. Scent pyramids reference IDs from each product's canonical `signatureNotes` list rather than repeating note definitions.

Families, personalities, moods, occasions, taglines, and descriptions are editorial proposals. They organize fictional content and are not claims about a finished fragrance or its performance.

## Shared bottle language

- One shared 400 × 620 SVG viewBox and common bottle geometry across all twelve studies.
- Thick rectangular glass, a broad label face, restrained chamfering, a short collar, and a matte black cylindrical cap.
- Premium ivory label with midnight ink, generous margins, Cormorant Garamond for NOIRÉ and fragrance names, and Manrope for the house descriptor, family, and note line.
- One narrow product accent rule and a low-opacity lower-glass tint provide individual color treatment. They do not replace or expand the approved six-color NOIRÉ identity palette.
- Color and material references describe visual studies only. They do not establish glass, paper, cap, or manufacturing specifications or origin.

The logo, monogram, typography, established palette, and tagline remain unchanged. The bottle drawings are original editable SVG concepts; B03 packaging and B04 campaign photography remain separate phases.

## Content and commercial boundaries

Every product and scent concept is fictional. The catalogue intentionally contains no price, concentration, formulation, proportions, stock, availability, manufacturer, origin, safety claim, longevity claim, certification, or commercial performance statement. No trademark or product-name clearance is implied.

## Review and release gates

B02 remains pending owner visual approval. The HTML includes responsive breakpoints, but browser rendering and responsive appearance have not been visually inspected.

Outstanding B01 production checks remain open: mobile identity rendering, native favicon legibility, physical-size/print review, and outlined SVG exports. Preserve the editable logo masters. Address those checks in the phases listed in [PLAN.md](../../PLAN.md); do not mark the identity or collection production-ready from these concept studies.
