# NOIRÉ phase plan

Phases are checkpoints, not authorization to begin implementation. Define task-level work when a phase is approved.

**G00 / G00.1 — Version control:** Repository youssef-011/noire on main; G00 baseline and subsequent approved progress are pushed and remote-verified. See [setup record](docs/research/G00_GIT_SETUP.md).

**Current gate — strategic scope correction:** NOIRÉ is a reusable commerce platform demonstrated by a fictional luxury fragrance brand. B01 identity and B02 product concepts are approved and closed. B03 packaging concepts are preserved but further visualization is deferred. B03.2 Blender setup passed technical checks; B03.3's Nocturne master is technically functional but failed owner visual review; B03.3.1 recovery is suspended. B03 remains open. The next proposed task is **P01 — Product Strategy**, pending owner approval. See the [Nocturne record](docs/3d/NOCTURNE_MASTER_SPEC.md) and [design direction](DESIGN.md).

**Owner decision, 2026-12-13:** Custom 3D did not meet the visual bar and is not needed to validate the reusable commerce platform. Preserve it as a rejected proof while directing effort to the storefront, commerce operations, and consistent fictional demo imagery.

| Phase | Purpose | Status |
|---|---|---|
| **S — Skills Setup** | Establish the available, safe design guidance. | **S00 accepted; S00.1 complete.** Global skills remain advisory. Brand Identity was reviewed and copied from the approved local commit; its scripts and network-dependent behavior remain disabled. See [audit](docs/research/SKILLS_SETUP.md). |
| **F — Foundation** | Record project scope, working rules, creative brief, and brand premise. | **F00 accepted and closed.** |
| **B — Branding** | Resolve the identity system and its customer-facing expression. | **B01 approved and closed; B02 approved and closed; B03 open.** Twelve fictional products, the catalogue, editable SVG concepts, packaging concepts, and the rejected Nocturne 3D proof are preserved. Further 3D and packaging visualization are deferred. B01/B02 production checks remain open. |
| **P — Product Strategy** | Define the reusable platform, audiences, business workflows, demo content, and boundaries without unsupported claims. | **Next proposed gate: P01.** Define storefront and admin roles, product/inventory/cart/checkout/order workflows, white-label scope, fictional data rules, and a smallest useful release. No stack choice. |
| **D — UX/UI Design** | Shape accessible, responsive storefront and admin journeys. | Planned after P01; resolve mobile identity, product discovery, product page, cart/checkout, administration, and demo imagery usage. |
| **A — Architecture** | Choose platform architecture from the approved product and UX requirements. | Planned after product and UX decisions; no stack selected. |
| **E — Engineering** | Implement the approved commerce platform in incremental milestones. | Planned after architecture approval; prioritize a usable storefront and admin workflow, then quality and customization. Preserve editable design sources. 3D and packaging visualization are optional, deferred enhancements. |
| **Q — Quality Assurance** | Verify accessibility, behavior, security, performance, and presentation. | Planned; verify native favicon sizes, mobile rendering, font loading, and production exports. |
| **C — Commercial Presentation** | Prepare the fictional demonstration for review without public deployment or paid resources. | Planned; use curated, consistent AI-generated demo product imagery only after review. Retain fictional disclosure; physical packaging, print, and production photography are not required for the platform demonstration. |

## Shortest path to implementation

1. **P01 — Product Strategy:** approve a scoped commerce release, roles, workflows, domain rules, and demo-data policy.
2. **D01 — UX/UI:** design the minimum storefront and admin journeys, responsive identity use, and an image specification for twelve consistent fictional product heroes. Reuse approved imagery for homepage and collection crops.
3. **A01 — Architecture:** choose a maintainable stack and data/integration boundaries from the approved requirements; define security and test gates.
4. **E01 — Engineering:** implement the smallest end-to-end product discovery, cart, simulated checkout without real payments, order, and admin path; expand white-label controls and quality checks in later approved tasks.

Minimum remaining brand work: mobile logo/favicon and contrast checks for actual UI use, font licensing and load verification in the chosen implementation, and twelve consistent fictional product images with provenance, crop, alt-text, and disclosure review. No 3D or physical packaging deliverable is a prerequisite.
