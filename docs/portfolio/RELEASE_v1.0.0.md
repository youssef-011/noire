# NOIRÃ‰ v1.0.0 â€” Portfolio Edition

Release candidate notes for tag `v1.0.0`. Owner-approved Portfolio Edition release and squash merge, pending the final C05 README visual review and exact-head CI. Publication basis: [C04](C04_PUBLICATION.md). No tag or public release has been created.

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
Final merge/tag/release approval and exact-head hosted CI remain required. C04 records owner-authorized image publication, with owner-attested ChatGPT Business provenance and text-only inputs. Original masters, font binaries, credentials and databases remain excluded; the candidate includes approved optimized derivatives and presentation media. No open-source license is introduced.

## Production requirements
Local Windows demo only. Production needs deployment and database decisions, HTTPS, durable abuse protection, observability, tested backups, retention and legal policies. Real payments, taxes, shipping and customer communications are not integrated. SQLite write contention and process-local rate limiting constrain this topology.

## Verified candidate
41 Django regressions passed on disposable data. System checks, migrations, migration drift, repeatable catalogue seeding, scoped domain type checks, pip consistency, five locked wheel hashes and 4,364 installed file hashes passed. Current local assets are optional for the storefront; existing image regression tests require a local JPEG fixture. C03 hosted CI passed all 41 tests; C04 exact-head hosted verification remains required. See [CI evidence](CI_PROPOSAL.md).

## C04 visual candidate
The owner requests full visual publication and attests personally generating the imagery. The owner confirms contracting-Customer authority and text-only generation without reference uploads; [C04](C04_PUBLICATION.md) records the publication basis and precise media inventory. This supersedes the earlier source-only presentation plan, not the release/merge approval gate.
