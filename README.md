# NOIRÉ

![NOIRÉ identity](assets/brand/logos/wordmark-dark.svg)

![Technology foundations](docs/portfolio/technology.svg)

**A reusable, single-business commerce platform, demonstrated as a fictional fragrance house.**

NOIRÉ pairs an editorial storefront with the operational tools a small merchant needs: catalogue management, inventory, order processing, and controlled brand customization. The implementation is a **local-only demonstration**. Its products, prices, stock, contact choices, and payment outcomes are fictional; no money is collected and no shipment is created.

> **Presentation status:** This README is a C01 draft for owner review. The application is not publicly deployed or production-ready. Product and campaign photography, screenshots, fonts, databases, and credentials are excluded from Git. Public use of the AI-generated imagery awaits a separate rights and visual decision.

## Explore the project

[Architecture and ERD](docs/architecture/C01_SYSTEM_MAP.md) · [Local demo](docs/portfolio/LOCAL_DEMO.md) · [Release candidate](docs/portfolio/RELEASE_v1.0.0.md) · [Social preview](docs/portfolio/social-preview.svg) · [Media handoff](docs/portfolio/C01_HANDOFF.md)

The desktop and phone gallery, two demonstration GIFs and proposed social preview are prepared locally pending image redistribution approval.

## What is implemented

| Surface | Capabilities in the running application |
|---|---|
| **Storefront** | Home and three collection chapters; a 12-fragrance catalogue with name/note search, collection and family filters, eight-item pagination, product details, 50/100 ml variants, availability, and a guest bag. |
| **Simulated commerce** | Server-calculated prices and flat shipping, a signed checkout review, preset fictional contact/delivery choices, approve/decline simulation, session-bound confirmation, stock decrement on success, and retry protection. There is no payment provider. |
| **Studio** | Session-authenticated administrator workspace for products, collections, variants, prices, stock adjustments with reasons, order transitions and cancellation, and Brand & Store settings. Unauthorized access and state-changing requests are checked server-side. |
| **White-label configuration** | One business per installation can edit its name, palette, local font pairing, homepage content, approved image slots, contact/policy copy, flat shipping fee, and USD/EUR/GBP pricing. A second fictional identity, Aster House, was exercised in isolated tests without changing commerce rules or historical order amounts. This is **not** a multi-tenant service. |

The catalogue and editorial descriptions are concept material, not claims about manufactured fragrances. The 50 ml photograph remains visible when a shopper selects the 100 ml demo variant; generated bottle microtext may differ from the written catalogue.

### Studio operations

An active superuser or staff member explicitly assigned to the Studio administrators group can create and edit catalogue records. Inventory corrections require a signed quantity change and reason; the ledger records sales, returns, and operators. Orders follow guarded transitions from Confirmed through Processing, Shipped, and Delivered. Eligible orders can be Cancelled, restoring each recorded stock debit once. Delivered and Cancelled orders are final. The local sign-in throttle allows five attempts per peer address in a five-minute window in the single process.

### Brand and store settings

Studio provides separate Identity, Homepage, Contact & policies, Shipping, and Currency panels. Settings validate color contrast, image formats, and changed prices; stale saves require reconciliation. A currency switch supplies new prices and shipping rather than silently converting them. Existing order snapshots retain their recorded currency and amounts. Image overrides remain local; changing the house name hides bundled NOIRÉ-specific artwork until suitable brand assets are supplied.

## Architecture

One Django 5.2 application serves HTML templates and small progressive JavaScript controls. Storefront and Studio views call shared catalogue, order, and branding code. A single SQLite database holds each local business's operational state; short transactions protect checkout and stock changes. The development server is restricted to `127.0.0.1` or `::1`.

The [architecture map](docs/architecture/C01_SYSTEM_MAP.md) shows request flow, transaction ownership, and data boundaries. [A01](docs/architecture/A01_ARCHITECTURE.md) records the original design decisions. The source layout is:

```text
config/              Django settings, routing, and database-busy handling
commerce/catalogue/  Collections, products, variants, and seed command
commerce/orders/     Bag, quote, checkout, orders, and stock history
commerce/branding/   Validated store settings and brand image handling
storefront/           Public views, templates, and local photo importer
studio/               Protected administration views, forms, and templates
static/               CSS, small JavaScript controls, and local asset slots
tests/                Django regression and file-backed concurrency checks
```

## Run the local demo

The verified development baseline is **Windows, 64-bit Python 3.14.7, and a local `D:` drive**. The project pins Django 5.2.20 and its development dependencies by hash in [`requirements-dev.lock`](requirements-dev.lock). The approved Cormorant Garamond and Manrope font binaries are local prerequisites for the intended typography; see the [font inventory](assets/brand/fonts/README.md). They are not in this repository. The storefront can render its fallback presentation without imported photographs.

From a **fresh checkout with no existing local database**, run in PowerShell:

```powershell
Set-Location "$HOME\Projects\NOIRE"
py -3.14 -m venv D:\NOIRE\dev\venv
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
& $python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.lock
New-Item -ItemType Directory -Force 'D:\NOIRE\dev\data' | Out-Null
$env:NOIRE_SECRET_KEY = (& $python -c "import secrets; print(secrets.token_urlsafe(48))")
& $python manage.py migrate
& $python manage.py seed_catalogue
& $python manage.py runserver 127.0.0.1:8000
```

Open [the local storefront](http://127.0.0.1:8000/) and [Studio](http://127.0.0.1:8000/studio/). Keep the secret in the process environment; do not paste it into chat or commit it. A new secret invalidates existing signed sessions. The setup block creates or updates local data, so use a disposable database for hands-on order and Studio demonstrations. Stop the server with **Ctrl+C**.

The [local demo guide](docs/portfolio/LOCAL_DEMO.md) covers prerequisites, a complete shopper-to-Studio walkthrough, a safe disposable-data approach, repeated starts, checks, and the optional offline [photography import workflow](docs/design/ASSET_MANIFEST.md). Imported images are not required to exercise commerce behavior.

## Verification and limits

At the Q02 local audit, **41 Django regression tests passed**, including guest checkout, concurrency and rollback, administrator permissions, CSRF, inventory/order history, settings, and photography import validation. Q02 also verified a disposable customer order, authenticated Studio processing and single stock restoration, an isolated Aster House rebrand, a database restore, and local image integrity. See the [Q02 evidence and open gates](docs/qa/Q02_FINAL_ACCEPTANCE.md); these are local results, not hosted-service or production claims.

Before any public operation, the platform needs a deployment architecture, HTTPS and secure-cookie configuration, distributed login abuse protection, operational data and backup policies, representative load and accessibility review, and a real payment/fulfilment design. Exact **320 CSS px** behavior, numeric **CLS**, native screen-reader use, full-collection visual approval, commercial image rights, and trademark/domain clearance remain unverified. The current repository has no approved redistribution license; the separate font notices do not license the NOIRÉ brand or photography.

A proposed screenshot gallery exists **only in local owner-review storage**. No AI-generated product images or captures containing them are included or linked as repository assets pending redistribution approval. Commercial/Portfolio Release and public deployment have not begun. Budget to date for the local demonstration: **$0**.

## Project records

- [Phase plan and approval gates](PLAN.md)
- [Product strategy](docs/product/P01_PRODUCT_STRATEGY.md)
- [Design direction](DESIGN.md)
- [Photography provenance and import contract](docs/design/ASSET_MANIFEST.md)
- [Q01 audit](docs/qa/Q01_AUDIT.md) and [Q02 final local audit](docs/qa/Q02_FINAL_ACCEPTANCE.md)
