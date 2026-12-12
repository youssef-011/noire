# NOIRÉ packaging concept system

**Status:** B03 concept design preserved; further packaging visualization is deferred by the owner's strategic scope correction. These concepts have not received final visual or production approval. All package forms, measurements, material treatments, and assembly steps are fictional visual studies, not manufacturing specifications.

## Approval and phase handoff

**B02 approval record — 2026-12-12:** The owner explicitly approved B02.2 as NOIRÉ's final product design concept and authorized B02 to close. The twelve fragrance identities and editable bottle masters remain preserved. This approval closes concept selection only; it does not certify production readiness or independent browser QA.

Outstanding B02 checks remain open: responsive review, production asset/physical validation, and future photorealistic rendering. Optional interactive 3D remains a later-phase consideration. B03 is packaging design only; B04 campaign photography and any physical production remain separate.

## Design direction

The Midnight Maison: European quiet luxury, intimate editorial restraint, tactile ivory, Midnight Noir and Charcoal structure, and Antique Bronze used sparingly. The approved Study I wordmark, Study II Folded Stroke monogram, Cormorant Garamond, Manrope, tagline, and six-color identity palette are reused without redesign. Product treatment colors appear only as small catalogue-derived carton accents.

## Packaging family

| Concept | Contents / source | Visual intent |
|---|---|---|
| Signature fragrance carton | One output for each catalogue product | Textured-ivory face, dark side plane, approved monogram and wordmark, fragrance name, narrow product accent |
| Premium rigid presentation box | Selection concept | Dark outer wrap, ivory interior, hinged-open study, four-position insert concept |
| Gift edition | Selection concept | Dark presentation box with restrained ribbon, monogram seal, and message card |
| After Dark discovery set | `after-dark` collection reference | Four catalogue-linked fragrance cartons |
| Private Rituals discovery set | `private-rituals` collection reference | Four catalogue-linked fragrance cartons |
| Between Light & Silence discovery set | `between-light-and-silence` reference | Four catalogue-linked fragrance cartons |
| Complete discovery set | All catalogue products | Twelve names arranged in the three established collections |
| Unboxing details | Shared | Monogram tissue repeat, charcoal ribbon, seal, thank-you card |
| Shopping bag | Shared | Ivory body, charcoal gussets, cord-handle concept |
| Unboxing sequence | Four editorial steps | Carry, reveal, keepsake, signature |

## Source and editable masters

- [Packaging data](../../../data/packaging/packaging-system.json) contains concept intent and references collection IDs; it does not duplicate product definitions.
- [Signature Collection catalogue](../../../data/catalogue/signature-collection.json) remains the single source for product names, IDs, collection membership, taglines, and treatment accents.
- [Native SVG generator](../../../tools/render_packaging_concepts.mjs) uses Node built-ins only and reads the project-owned approved monogram paths without altering their geometry.
- [Editable SVG concept masters](../../../assets/brand/packaging/) include twelve catalogue-driven individual cartons and the rigid box, gift edition, four discovery set, accessories, shopping bag, and unboxing studies.
- [Responsive local review](packaging-review.html) loads the catalogue and packaging data locally and uses the existing project-local fonts. Fonts remain excluded from Git according to the project audit.

## Concept and production limits

Proportions shown are composition aids only. No dimensions, dielines, tolerances, stock grades, weights, barrier properties, print setup, color-management data, manufacturing methods, vendors, sourcing, cost, shipping, or regulatory labeling are specified. Finishes such as texture, blind emboss, deboss, and bronze foil/ink are visual treatment concepts only. No claims about sustainability, recyclability, provenance, or performance are made. No physical prototype or print test was produced.

B03 remains open with further packaging visualization deferred. No B04 work has started. Total spend: $0.

