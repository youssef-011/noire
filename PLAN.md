# NOIRÉ phase plan

Phases are checkpoints, not authorization to begin implementation. Define task-level work when a phase is approved.

**G00 / G00.1 — Version control:** Repository youssef-011/noire on main; G00 baseline and subsequent approved progress are pushed and remote-verified. See [setup record](docs/research/G00_GIT_SETUP.md).

**Current gate — V01.2 Nocturne owner review.** Q01 passed local technical review. E05 passed technical review. E04 manual acceptance remains deferred. E03 was approved after the owner completed checkout and verified the order in Studio. D02 remains the visual baseline. [A01](docs/architecture/A01_ARCHITECTURE.md) is approved for local development and fictional demonstration. B03 remains open.

**E02.1 review.** The owner signed in to live Studio and verified 12 products, 24 variants, 144 inventory units and zero orders. Carry forward hero crop review, missing collection and product photography, the duplicate-disclosure check, and final visual accessibility review.

**Owner decision, 2026-12-13:** Custom 3D did not meet the visual bar and is not needed to validate the reusable commerce platform. Preserve it as a rejected proof while directing effort to the storefront, commerce operations, and consistent fictional demo imagery.

| Phase | Purpose | Status |
|---|---|---|
| **S — Skills Setup** | Establish the available, safe design guidance. | **S00 accepted; S00.1 complete.** Global skills remain advisory. Brand Identity was reviewed and copied from the approved local commit; its scripts and network-dependent behavior remain disabled. See [audit](docs/research/SKILLS_SETUP.md). |
| **F — Foundation** | Record project scope, working rules, creative brief, and brand premise. | **F00 accepted and closed.** |
| **B — Branding** | Resolve the identity system and its customer-facing expression. | **B01 approved and closed; B02 approved and closed; B03 open.** Twelve fictional products, the catalogue, editable SVG concepts, packaging concepts, and the rejected Nocturne 3D proof are preserved. Further 3D and packaging visualization are deferred. B01/B02 production checks remain open. |
| **P — Product Strategy** | Define the reusable platform, audiences, business workflows, demo content, and boundaries without unsupported claims. | **P01 first-release scope owner-approved for D01.** MoSCoW scope, journeys, rules, acceptance criteria, and commercial gaps are in [P01](docs/product/P01_PRODUCT_STRATEGY.md). Exact demo values and policies remain open. |
| **D — UX/UI Design** | Storefront and Studio experience. | D01 approved. D02 accepted as the implementation baseline. Hero cropping, collection and product photography, duplicate footer disclosure and final visual accessibility review remain open. |
| **A — Architecture** | Choose platform architecture from the approved product and UX requirements. | A01 approved for local development and fictional demonstration. |
| **E — Engineering** | Implement the approved commerce platform in incremental milestones. | E01 through E03 accepted. E04 and E05 passed technical review. E04 manual acceptance is deferred. |
| **Q — Quality Assurance** | Verify accessibility, behavior, security, performance, and presentation. | [Q01 audit](docs/qa/Q01_AUDIT.md) passed local technical review. Verified five-minute Studio recovery with throttling enabled. Native favicon, cross-browser, assistive technology and production checks remain open. |
| **C — Commercial Presentation** | Prepare the fictional demonstration for review without public deployment or paid resources. | Planned; use curated, consistent AI-generated demo product imagery only after review. Retain fictional disclosure; physical packaging, print, and production photography are not required for the platform demonstration. |

## Shortest path to implementation

1. **P01 — Product Strategy:** first-release scope, roles, and workflow boundaries approved; fixture values and policy details remain open.
2. **D02 — Prototype:** accepted as the engineering baseline.
3. **A01 — Architecture:** Django LTS and single-business SQLite architecture approved for the local demo.
4. **E01 — Engineering:** Verified hash-locked installation, loopback startup, migrations, repeatable 3/12/24 seed, constraint tests, domain type checks and an independent database restore. Owner accepted E01. Synthetic retention applies only to disposable demo data. Automatic cleanup remains deferred.
5. **E02 — Discovery and Studio.** Owner accepted database-backed discovery and protected Studio access.
6. **E03 — Guest commerce.** Verified bag edits, server pricing, decline and retry, session-bound receipts and Studio visibility on disposable data. Tested rollback, stale reviews, replay, SQLite contention and last-unit competition. Chromium covered 1440, 768 and 390 px.
7. **E04 — Studio operations.** Administrator forms manage products, sizes, prices and collection ordering. Inventory corrections require a reason. Order changes record the operator and previous status. Cancellation restores recorded debits once in the same transaction. Isolated tests covered permissions, CSRF, validation, rollback and concurrent edits and cancellations. Chromium verified the workflows at 1440, 768 and 390 px. See [Studio operations](README.md#studio-operations).
8. **E05 — Brand and store settings.** [Settings](README.md#brand-and-store-settings) control identity, homepage, information, shipping and currency. On disposable databases, Aster House exercised both local fonts, image uploads, policy links and a complete EUR repricing. A new checkout showed EUR 131.45 while the earlier receipt retained USD 135.00. Chromium covered 1440, 768 and 390 px. The original database and photography were preserved.
9. **Q01 — Local quality and security audit.** Fixed inconsistent displayed currency, unavailable offers, quantity limits, lock handling, responsive overflow, repeated link names and mobile layout shift. Verified 36 automated tests, Chromium journeys, dependency integrity and independent SQLite restoration on disposable data.
10. **V01.1 — Production asset integration foundation.** Django uses a shared registry and [local import workflow](docs/design/ASSET_MANIFEST.md) for 12 fragrance and three campaign slots. Verified empty, imported and withdrawn states at 1440, 768, 390 and 320 px with disposable copies of the existing photograph.
11. **V01.2 — Nocturne photography.** Imported the owner-approved AI-generated master locally. Verified the square Shop crop and full Product Details portrait in Chromium at 1440, 768, 390 and 320 px. All 41 Django tests passed. Awaiting owner review of both placements before processing any other fragrance.

Remaining brand work includes mobile logo, favicon and contrast checks, production font review, eleven product images and three campaigns with provenance, crop, alt-text and disclosure review. No 3D or physical packaging deliverable is a prerequisite.
