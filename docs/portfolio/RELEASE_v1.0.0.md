# Proposed v1.0.0 local-demo release

Draft for approval. No tag or release has been created.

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
Owner approval, final release SHA and redistribution review for photography, screenshots and fonts. Source-only clones exclude local imagery, font binaries, credentials and databases. No open-source license is introduced.

## Production requirements
Local Windows demo only. Production needs deployment and database decisions, HTTPS, durable abuse protection, observability, tested backups, retention and legal policies. Real payments, taxes, shipping and customer communications are not integrated. SQLite write contention and process-local rate limiting constrain this topology.
