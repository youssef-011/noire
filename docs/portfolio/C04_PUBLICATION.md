# C04 â€” Visual portfolio publication

## Decision and scope â€” 2026-12-14

The owner explicitly requests publication of the existing hero, all twelve product photographs, three collection campaigns, approved C01.1 gallery, screenshot-sequence GIFs, NOIRÃ‰/Aster House comparison and revised social preview. They confirm personally generating the remaining imagery using ChatGPT Business, as the contracting Customer, from text prompts only, without uploaded references. The earlier hero attestation is preserved in [C02](C02_PUBLICATION_AUDIT.md). No personal account identifiers are included.

This resolves the project's publication gate on **owner-attested provenance and authorization**, not independently verified generation metadata or legal clearance. The [OpenAI Services Agreement](https://openai.com/policies/services-agreement/), effective January 1, 2026, was reviewed: section 4.1 assigns OpenAI's output rights to the Customer to the extent permitted by law; section 4.3 leaves input permissions and output-use evaluation with the Customer; section 4.4 cautions that output may be nonunique and excludes other users' output. These provisions do not prove origin or guarantee third-party rights. No blanket source or asset license is introduced.

## Exact publication inventory

[C04_MEDIA_INVENTORY.json](C04_MEDIA_INVENTORY.json) records relative paths, byte sizes, dimensions and SHA-256 hashes. Source/master provenance remains in the [asset manifest](../design/ASSET_MANIFEST.md).

- 1 unchanged hero JPEG, 2400 Ã— 1350.
- 72 existing product JPEG derivatives: six responsive square/portrait renditions for each of twelve products.
- 9 existing collection JPEG derivatives: three widths for each campaign.
- 15 integrity indexes used by the existing storefront registry.
- 6 curated desktop/mobile screenshots, 1 Aster House comparison screenshot, 1 social-preview PNG, 2 five-frame screenshot-sequence GIFs; gallery HTML and editable social SVG.
- Existing architecture/ERD/journey diagrams and original technology SVG remain linked in README; CI badge targets the candidate branch.

Existing optimized files are reused byte-for-byte without further lossy recompression. Original PNGs, normalized JPEG masters, all earlier review packages, font binaries, operational image uploads and databases remain local. Exact-file ignore exceptions prevent accidental inclusion of future images. No source/application behavior changes are included.

## Review and verification

All fifteen photographic subjects, selected gallery stills and all ten GIF frames were visually inspected. Screens show fictional catalogue/inventory data, synthetic order references, and the reserved `guest@example.invalid` demo contact, not customer records or credentials. AI-generated bottle lettering remains illustrative. Gallery copy discloses AI imagery, fictional businesses and simulated commerce; GIFs are labelled screenshot-sequence walkthroughs, not live recordings.

Local Chromium checks at 1440 and 390 px: all referenced images decode, no horizontal overflow or page errors, and both walkthrough play/stop controls work. The package uses relative media paths with no external image dependencies. All 41 Django regressions pass on a disposable database (24.806 seconds); system checks, migration drift, pip consistency and existing domain type checks pass. The original database and catalogue-image hashes are compared before/after. Hosted CI uses a runner-temporary synthetic JPEG by overriding only the photography test module's fixture reference; it never overwrites the published hero or uploads artifacts.

## Remaining gates

Verify hosted CI against the final candidate SHA before acceptance. Merge, tag, final release and deployment remain unapproved. Font installation remains a documented local prerequisite for intended typography; binaries and OFL notices are not newly bundled. Independent third-party rights, trademark/domain clearance, full accessibility review and production integrations remain unresolved. No specific third-party infringement was identified by this visual review; that is not a guarantee. Spend: $0.

## C05 presentation checkpoint

The owner approves full visual publication, squash merge and the v1.0.0 Portfolio Edition release, conditional on a final README visual review. Merge/tag remain paused at that checkpoint; deployment stays prohibited. C05 adds two unchanged approved FINAL captures (Nocturne detail and a synthetic order detail), a cropped inventory excerpt, and a proportional NOIRÉ/Aster House screenshot comparison. Original captures remain untouched. These derivatives inherit the C04 owner-attested publication basis. No new imagery is generated and no blanket license is introduced. The README technology badges are remotely rendered by Shields.io with labelled technology icons; they are not bundled dependencies.
