# NOIRÉ v1.0.0 — Portfolio Edition

The owner-approved local-only portfolio release: an editorial Django storefront, transactional guest commerce, protected Studio operations and configurable branding for one fictional business. C05 presentation review is complete; PR #1 was squash-merged while preserving its feature branch and earlier history.

## Included

- Three collections, twelve products and twenty-four independently priced variants.
- Search, combined filters, pagination, size selection and a persistent guest bag.
- Server-authoritative checkout, simulated payments, idempotency and transactional inventory.
- Administrator catalogue, order and inventory operations with audit history and exactly-once cancellation restoration.
- Configurable identity, content, shipping and currency with historical order snapshots.
- Approved photographic derivatives, a self-contained gallery, screenshot-sequence walkthroughs, architecture/ERD and setup documentation.

## Verification and installation

The 41-test regression suite runs on disposable data. Hosted Windows CI checks system configuration, migrations, repeated seeding, dependency consistency and scoped domain types using synthetic test imagery. The release tag identifies the exact commit; its successful manual main-branch workflow is linked in the GitHub Release.

See [local setup](LOCAL_DEMO.md), [QA evidence and limitations](../qa/Q02_FINAL_ACCEPTANCE.md), [CI design](CI_PROPOSAL.md) and the [gallery](gallery/index.html). The verified baseline is Windows, Python 3.14.7 x64 and a local D: drive. Font binaries remain separately documented local prerequisites.

## Fictional demonstration and publication basis

Commerce is simulated: no real payment credentials, charges, shipments or customer records. Product and campaign imagery is AI-generated fictional content, published on owner-attested ChatGPT Business provenance, contracting-Customer authorization and text-only inputs without uploaded references. This is not independent verification of generation metadata or legal clearance. See [the publication record](C04_PUBLICATION.md).

Original masters, font binaries, credentials and operational databases are excluded. Walkthrough GIFs sequence screenshots rather than live recordings. Generated label microtext may be inaccurate; the same 50 ml photograph is used for the 100 ml demo variant. No blanket software or imagery license is introduced.

## Production boundaries

This is a local-only Portfolio Edition, not a production deployment. Real payments, taxation, shipping and customer communications are not integrated. Production requires deployment/database decisions, HTTPS, durable abuse protection, observability, tested operational backups, retention and legal policies. SQLite write contention and process-local rate limiting constrain this topology.

Exact 320 px behavior, numeric CLS, native screen-reader use, broader accessibility/performance review, trademark/domain clearance and independent third-party rights verification remain open. No paid services or public application deployment are introduced. Spend: $0.
