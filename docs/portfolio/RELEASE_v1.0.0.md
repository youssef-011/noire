# NOIRÉ v1.0.0 — Portfolio Edition

Release candidate notes for tag `v1.0.0`. Owner-approved Portfolio Edition scope; publication remains subject to the [C02 audit](C02_PUBLICATION_AUDIT.md). No tag or public release has been created.

A Django storefront, guest commerce, protected Studio operations and configurable branding for one fictional business.

## Included
- Three collections, twelve products and twenty-four independently priced variants.
- Search, filters, pagination, size selection and a session bag.
- Server-authoritative checkout, simulated payments, idempotency and inventory transactions.
- Administrator catalogue, order and inventory operations with audit history.
- Configurable identity, content, shipping and currency with historical order snapshots.
- Responsive templates and validated local photograph imports.

## Evidence and installation
See [Q02](../qa/Q02_FINAL_ACCEPTANCE.md), [local setup](LOCAL_DEMO.md) and [C01 handoff](C01_HANDOFF.md).

## Release gates
Final publication approval, final release SHA and redistribution review for photography, screenshots and fonts. A legacy hero JPEG remains in existing Git history despite removal from the candidate index; its publication gate is resolved through C02.3 owner-attested provenance and contracting-Customer authorization. Other imagery and screenshot derivatives remain uncleared and excluded. Source-only clones exclude local imagery, font binaries, credentials and databases. No open-source license is introduced.

## Production requirements
Local Windows demo only. Production needs deployment and database decisions, HTTPS, durable abuse protection, observability, tested backups, retention and legal policies. Real payments, taxes, shipping and customer communications are not integrated. SQLite write contention and process-local rate limiting constrain this topology.

## Verified candidate
41 Django regressions passed on disposable data. System checks, migrations, migration drift, repeatable catalogue seeding, scoped domain type checks, pip consistency, five locked wheel hashes and 4,364 installed file hashes passed. Current local assets are optional for the storefront; existing image regression tests require a local JPEG fixture. CI is proposed, not enabled or reported green.
