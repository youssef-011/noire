# A01 — Single-business commerce architecture

**Owner-approved for local development and fictional commercial demonstration.** Production deployment, real payments and client data require separate approval. Build one Django 5.2 LTS application with server-rendered templates, local CSS and small progressive JavaScript controls. Run one application process and one persistent SQLite database per business. Django supplies forms, parameterized queries, migrations, sessions, password hashing and a transaction-aware test runner. HTML links and forms keep discovery and checkout usable before JavaScript loads. Custom Studio views can share the same rules and transaction boundary as checkout.

## Development environment and pins

Observed on the owner's ZBook 15 G3: Windows 10 Pro build 19045, i7-6700HQ (8 logical processors), 15.9 GiB RAM, 7.8 GiB free on C and 41.2 GiB on D. Python 3.14.7 imports SQLite 3.50.4 and has pip 26.2.1. Node 26.15.0 and npm 11.21.3 are also present. The inspected Python environment has no Django installation.

| Layer | Exact development baseline |
|---|---|
| Interpreter, database, installer | Existing 64-bit CPython 3.14.7, bundled SQLite 3.50.4, pip 26.2.1 |
| Application | Django 5.2.20 with asgiref 3.13.0, sqlparse 0.6.1 and tzdata 2026.6 on Windows |
| Static checks | ty 1.4.0, development only. Typed dataclasses for money, quantities, cart quotes and order commands. Check service and adapter signatures in CI. Validate every untyped request and imported fixture at the boundary. |
| UI and tests | Django templates, CSS, browser JavaScript modules, standard unittest and Django TestCase/TransactionTestCase. No required frontend packages. |

Pins come from release metadata. Django supports Python 3.14 on the 5.2 maintenance line. The type checker publishes a Windows x64 wheel. Runtime installation and compatibility smoke tests are engineering gates. [Django support](https://www.djangoproject.com/download/) · [Python compatibility](https://docs.djangoproject.com/en/5.2/faq/install/) · [runtime dependencies](https://pypi.org/pypi/Django/5.2.20/json) · [checker distribution](https://pypi.org/project/ty/1.4.0/)

After approval, create a project-specific venv under D:/NOIRE/dev, place pip cache, SQLite data and backups on local D storage, and install the five pinned wheels from PyPI using a hash-locked requirements file. Use the venv interpreter for migrations, tests and the development server bound to 127.0.0.1. Budget estimates pending measurement: allow 1 GiB for environment/cache, 256 MiB for demo database plus backups, and 0.3–1 GiB RAM for server and tests excluding the browser. Photography storage scales with supplied assets. Local development requires no hosted service or recurring charge.

## Code and data ownership

| Proposed directory | Responsibility |
|---|---|
| config/ | Settings, URL routing, secret references, loopback development configuration |
| commerce/catalogue/ | Product, variant, collection and inventory models, search queries, stock adjustments |
| commerce/orders/ | Typed pricing and checkout services, cart, lifecycle, simulator and order queries |
| commerce/branding/ | One validated configuration for brand assets, colors, local fonts, hero, copy, contact, social links, policies, currency and flat shipping |
| storefront/ and studio/ | Separate views, forms and templates. Both invoke commerce services for mutations. Studio requires an authenticated administrator on every route. |
| static/ and tests/ | Scoped store themes, shared accessible controls, reviewed imagery and font notices. Cross-domain, transaction and journey tests. |

Use the [approved catalogue](../../data/catalogue/signature-collection.json) as an idempotent initial seed. After import the database owns operational edits. Preserve the [prototype](../design/prototype/index.html) as a visual and interaction baseline. Use real, reloadable product URLs and GET search/filter parameters. Normalize accented search terms and indexed search text consistently. Filter active products by collection and family and paginate with deterministic ordering. A database query is sufficient for twelve products.

Collection 1:N Product 1:N Variant. Unique product slug, SKU and product/size pair. One inventory balance per variant with a nonnegative integer constraint and an append-only adjustment ledger recording delta, reason, actor and business event. Cart 1:N CartLine with unique cart/variant pair and strictly positive bounded quantity. An opaque guest session owns each cart. Order 1:N OrderLine stores immutable names, SKU, size, quantity and unit price snapshots. Order stores currency, shipping, subtotal, total and a random public reference. Retire referenced variants instead of deleting order history. Link each checkout attempt to its cart, simulator result and resulting order. Keep an order transition history.

## Commerce contract

- Store USD amounts in integer cents. Seed fictional 50 ml and 100 ml prices and independent stock. Default flat shipping is 1000 cents per nonempty order. Clients submit selections and quantities. The server reads current settings, prices and availability, calculates the quote, and requires renewed confirmation if any reviewed value changed. Restrict currency changes until prices and shipping have been reconfigured together. Existing orders retain their currency.
- Cart additions reserve zero stock. On submission, bind a unique attempt key to the guest cart and a digest of the reviewed quote. Within a short immediate SQLite write transaction, re-read the quote, create Pending, simulate payment locally, and conditionally decrement each variant only where stock covers quantity. Confirm, append ledger entries, snapshot lines and close the cart in that transaction. Any insufficient line rolls back the whole success path. Decline records a cancelled attempt with no inventory movement and leaves the cart editable. A retry of a completed key returns the recorded result. Reject key reuse with different input. Enforce one confirmed purchase per cart even across distinct keys.
- Confirmed → Processing → Shipped → Delivered. Allow cancellation from Pending, Confirmed or Processing. Restore only previously debited lines, once, in the cancellation transaction. Delivered and Cancelled are terminal. Guard each change against its expected prior state and uniquely key each stock event per order line and event type. Record admin stock corrections in the same transaction as the balance update.
- SQLite serializes writes. Use file-backed storage, foreign keys, short transactions, bounded lock waits and a retryable busy response using the original attempt key. Keep external I/O outside transactions. Reassess the database before multiple application hosts or sustained write contention. Verify backups by restoring to a separate local database.

## Access, privacy and presentation

Use Django session authentication, one administrator permission group, CSRF-protected POST forms, login throttling, session rotation and server-side authorization for every Studio read/write. Scope guest confirmations to their session as well as their opaque reference. Validate quantities, prices, file types, asset paths and allowed theme values. Escape displayed content. Reject stale admin writes with a conflict and preserve form input. Log event IDs and outcomes. Exclude secrets, cookies and contact fields from logs. Collect only preset synthetic delivery/contact fixtures. Proposed demo retention is 24 hours for inactive carts and seven days for completed synthetic orders and linked events in disposable demo datasets. Provide a repeatable demo reset. Real client retention, tax, shipping, HTTPS, secure cookies, backup policy and deployment hardening require launch review.

Reserve image ratios, prioritize the hero, lazy-load lower images and cache versioned local assets. Keep branding in constrained semantic tokens and content slots. Each client receives its own database and settings. Remaining visual work includes hero cropping, missing collection and product photography, duplicate footer disclosure and final visual accessibility review.

## Implementation gates after approval

1. Boot on loopback from a clean venv, run migrations twice, type-check domain services and restore a backup. Seed exactly 3 collections, 12 products and 24 independently stocked variants without overwriting Studio edits on repeat.
2. Deliver accessible browsing and Studio sign-in. Search names/notes with French accents, combine both filters, clear zero results and reload a product directly. Anonymous Studio requests fail. A second fictional theme changes content and appearance through configuration alone.
3. Deliver guest cart and simulated checkout. Assert cent-exact totals, stale quote recovery, decline/retry, double submission and rollback of a multi-line cart. Race two independent connections for the final unit on a real SQLite file. Exactly one purchase succeeds, with zero negative balances.
4. Deliver order and inventory operations. Reject illegal transitions, duplicate restocks, unauthorized writes, missing CSRF tokens and cross-session order access. Verify resets and synthetic-data expiry. Repeat the P01 keyboard, 320 px, 200% zoom and contrast checks. Measure LCP ≤2.5 s and CLS ≤0.1 on a documented mobile profile before commercial presentation.
