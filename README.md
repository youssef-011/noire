# NOIRÉ — Portfolio Edition

![NOIRÉ identity](assets/brand/logos/wordmark-dark.svg)

![Technology foundations](docs/portfolio/technology.svg)

[![Portfolio regression](https://github.com/youssef-011/noire/actions/workflows/portfolio-regression.yml/badge.svg?branch=codex%2Fc01-portfolio-release)](https://github.com/youssef-011/noire/actions/workflows/portfolio-regression.yml)

**A reusable, single-business commerce platform, demonstrated as a fictional fragrance house.**

NOIRÉ pairs an editorial storefront with the operational tools a small merchant needs: catalogue management, inventory, order processing, and controlled brand customization. The implementation is a **local-only demonstration**. Its products, prices, stock, contact choices, and payment outcomes are fictional; no money is collected and no shipment is created.


> **Portfolio Edition:** Owner-approved local demonstration; simulated commerce, fictional businesses and AI-generated product imagery. No public application deployment, tag or release. C04 imagery publication is authorized on documented owner attestations. It does not imply legal clearance or production readiness.

![NOIRÉ editorial storefront on desktop](docs/portfolio/gallery/assets/01-home-desktop.jpg)

## Explore the platform

[Complete gallery and screenshot walkthroughs](docs/portfolio/gallery/index.html) · [Architecture, ERD and journeys](docs/architecture/C01_SYSTEM_MAP.md) · [Run locally](docs/portfolio/LOCAL_DEMO.md) · [Release candidate](docs/portfolio/RELEASE_v1.0.0.md)

The gallery is a self-contained local HTML presentation: open its `index.html` after cloning. GitHub displays the source rather than running it. No website deployment is required.

| Product discovery | Studio inventory operations |
|---|---|
| ![Searchable fragrance catalogue](docs/portfolio/gallery/assets/02-shop-page-1-desktop.jpg) | ![Fictional inventory and stock adjustment controls](docs/portfolio/gallery/assets/studio-inventory-desktop.jpg) |

<details>
<summary>Mobile experience</summary>

<img src="docs/portfolio/gallery/assets/home-mobile-390.jpg" width="260" alt="NOIRÉ mobile homepage with responsive navigation and collection chapters">
<img src="docs/portfolio/gallery/assets/shop-page-1-mobile-390.jpg" width="260" alt="Mobile fragrance discovery and visible fictional prices">

</details>

### One platform, two identities

| NOIRÉ — original configuration | Aster House — alternate configuration |
|---|---|
| ![NOIRÉ fictional fragrance identity](docs/portfolio/gallery/assets/01-home-desktop.jpg) | ![Aster House configured storefront with intentional image fallbacks](docs/portfolio/gallery/aster-1440.png) |

Separate disposable datasets demonstrate the same templates and commerce rules with different branding. Aster House uses image fallbacks because no alternate photography was supplied.

[Storefront screenshot-sequence walkthrough](docs/portfolio/gallery/storefront.gif) · [Studio screenshot-sequence walkthrough](docs/portfolio/gallery/studio.gif) · [Software-focused social preview](docs/portfolio/gallery/social-preview.png)

These GIFs sequence five existing screenshots each; they are **not live recordings**. Gallery playback is opt-in and stoppable. All displayed records are synthetic.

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

Follow the [first-run local demo guide](docs/portfolio/LOCAL_DEMO.md#first-run-on-a-disposable-database) to create an isolated database under D:\NOIRE\dev\portfolio-demo. Its commands stop if that database already exists and never point at an existing operational database.

The [local demo guide](docs/portfolio/LOCAL_DEMO.md) covers prerequisites, a complete shopper-to-Studio walkthrough, a safe disposable-data approach, repeated starts, checks, and the optional offline [photography import workflow](docs/design/ASSET_MANIFEST.md). Imported images are not required to exercise commerce behavior.

## Verification and limits

At the Q02 local audit, **41 Django regression tests passed**, including guest checkout, concurrency and rollback, administrator permissions, CSRF, inventory/order history, settings, and photography import validation. Q02 also verified a disposable customer order, authenticated Studio processing and single stock restoration, an isolated Aster House rebrand, a database restore, and local image integrity. See the [Q02 evidence and open gates](docs/qa/Q02_FINAL_ACCEPTANCE.md); these are local results, not hosted-service or production claims.

Before any public operation, the platform needs a deployment architecture, HTTPS and secure-cookie configuration, distributed login abuse protection, operational data and backup policies, representative load and accessibility review, and a real payment/fulfilment design. Exact **320 CSS px** behavior, numeric **CLS**, native screen-reader use, full-collection visual approval, independent third-party rights verification and trademark/domain clearance remain unresolved. The current repository has no approved redistribution license; the separate font notices do not license the NOIRÉ brand or photography.

C04 prepares a curated visual gallery and responsive product/campaign JPEG derivatives while preserving original masters locally. The publication basis and limitations are documented in the [rights record](docs/portfolio/C04_PUBLICATION.md); no blanket source or asset license is introduced. Budget: **$0**.

## Project records

- [Phase plan and approval gates](PLAN.md)
- [Product strategy](docs/product/P01_PRODUCT_STRATEGY.md)
- [Design direction](DESIGN.md)
- [Photography provenance and import contract](docs/design/ASSET_MANIFEST.md)
- [Q01 audit](docs/qa/Q01_AUDIT.md) and [Q02 final local audit](docs/qa/Q02_FINAL_ACCEPTANCE.md)
