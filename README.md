<p align="center">
  <img src="assets/brand/logos/wordmark-dark.svg" width="320" alt="NOIRÉ — Maison de Parfum">
</p>

<h1 align="center">Commerce, beautifully operated.</h1>

<p align="center">An editorial storefront. A transactional commerce core. A configurable Studio.<br>A software engineering portfolio, expressed through a fictional fragrance house.</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.14-10191C?style=flat-square&amp;logo=python&amp;logoColor=EDE7DB" alt="Python 3.14"></a>
  <a href="https://www.djangoproject.com/"><img src="https://img.shields.io/badge/Django-5.2-10191C?style=flat-square&amp;logo=django&amp;logoColor=EDE7DB" alt="Django 5.2"></a>
  <a href="https://sqlite.org/"><img src="https://img.shields.io/badge/SQLite-local-10191C?style=flat-square&amp;logo=sqlite&amp;logoColor=EDE7DB" alt="SQLite local database"></a>
  <a href="https://github.com/youssef-011/noire/actions/workflows/portfolio-regression.yml"><img src="https://github.com/youssef-011/noire/actions/workflows/portfolio-regression.yml/badge.svg?branch=codex%2Fc01-portfolio-release" alt="Portfolio regression workflow status"></a>
</p>

![The running NOIRÉ storefront: cinematic hero, editorial collections and responsive commerce navigation](docs/portfolio/gallery/assets/01-home-desktop.jpg)

<p align="center"><a href="#the-storefront">Storefront</a> · <a href="#noiré-studio">Studio</a> · <a href="#one-platform-two-identities">White-label</a> · <a href="#engineered-for-consistency">Engineering</a> · <a href="#run-it-locally">Run locally</a></p>

| 12 fragrances | 24 variants | 3 collections | 41 regression tests |
|:---:|:---:|:---:|:---:|
| Approved demo catalogue | Independently priced and stocked | Distinct editorial campaigns | Verified in hosted CI |

**Portfolio Edition · local-only demo.** AI-generated fictional product imagery, synthetic records and simulated payments. No real orders, charges or shipments. Release preparation is approved; final README visual acceptance precedes merge and tagging.

## The storefront

Discovery with a point of view: searchable fragrance notes, accent-normalized queries, combined filters and direct product URLs. Two sizes, clear pricing and a persistent guest bag lead into a server-priced checkout.

![Nocturne product detail with fragrance storytelling, size selection, price and add-to-bag controls](docs/portfolio/gallery/assets/nocturne-detail-desktop.jpg)

| After Dark | Private Rituals | Between Light & Silence |
|---|---|---|
| ![AI-generated After Dark collection campaign](static/catalogue/collections/after-dark/chapter-480.jpg) | ![AI-generated Private Rituals collection campaign](static/catalogue/collections/private-rituals/chapter-480.jpg) | ![AI-generated Between Light and Silence collection campaign](static/catalogue/collections/between-light-and-silence/chapter-480.jpg) |

### Made for the smaller screen

<p align="center">
  <img src="docs/portfolio/gallery/assets/shop-page-1-mobile-390.jpg" width="240" alt="Mobile product discovery with collapsible filters, prices and a two-column catalogue">
</p>

<details>
<summary><strong>Watch the storefront walkthrough</strong> — five screenshots, not a live recording</summary>

![Storefront screenshot-sequence walkthrough: home, catalogue, product detail, bag and simulated checkout](docs/portfolio/gallery/storefront.gif)

Synthetic demonstration data. For controllable playback, open the [local gallery](docs/portfolio/gallery/index.html), which provides play and stop controls.

</details>

## NOIRÉ Studio

The business behind the storefront. A separate authenticated workspace manages products, variants, pricing, collections, stock adjustments and order progression. Inventory changes require a reason; stale edits are rejected and operator history is retained.

| Inventory operations | Order operations |
|---|---|
| ![Cropped inventory overview showing variant stock and adjustment actions](docs/portfolio/gallery/assets/studio-inventory-excerpt.jpg) | ![Synthetic order detail with line-item snapshots, status control and history](docs/portfolio/gallery/assets/studio-order-detail-desktop.jpg) |

*Inventory view is a cropped excerpt. The order uses a reserved fictional contact address.*

<details>
<summary><strong>Watch the Studio walkthrough</strong> — five screenshots, not a live recording</summary>

![Studio screenshot-sequence walkthrough: overview, products, inventory, orders and brand settings](docs/portfolio/gallery/studio.gif)

All records are illustrative. [Open the self-contained gallery](docs/portfolio/gallery/index.html) for full-size desktop/mobile captures and stoppable playback. GitHub displays its HTML source; open `index.html` locally after cloning.

</details>

## One platform, two identities

Brand name, semantic colors, supported typography, imagery, homepage copy, contact/policies, shipping and currency are configurable. Each installation serves one business; no tenant infrastructure or visual page builder is required.

![Side-by-side cropped application captures: NOIRÉ cinematic storefront and Aster House configured storefront](docs/portfolio/gallery/assets/brand-comparison.jpg)

NOIRÉ is shown throughout this README; Aster House is the same storefront in a separate disposable dataset, with alternate branding and no supplied photography. **Shared templates, catalogue and commerce rules.** Changing identity hides house-specific artwork; historical orders retain their original prices and currency.

## Engineered for consistency

One Django application, server-rendered HTML and small progressive JavaScript controls. SQLite keeps local development simple; short IMMEDIATE transactions serialize writes within the supported local topology.

```mermaid
flowchart TD
    A[Storefront · guest sessions] --> C[Catalogue and commerce services]
    B[Studio · administrator permissions] --> C
    B --> D[Brand configuration and validation]
    C --> E[(SQLite · one business)]
    D --> E
    C --> F[Signed prices · idempotent checkout · stock ledger]
```

| Decision | What it protects |
|---|---|
| Server-authoritative quotes and signed review | Client values cannot set prices; stale totals require review. |
| Atomic checkout and idempotency | Retries cannot create duplicate successful orders; failed writes roll back. |
| Conditional stock updates and an inventory ledger | Competing checkouts cannot oversell; cancellation restores recorded debits once. |
| Immutable order snapshots | Later price or currency changes do not rewrite purchase history. |

<details>
<summary><strong>Data model and order lifecycle</strong></summary>

```mermaid
erDiagram
    Collection ||--o{ Product : contains
    Product ||--o{ Variant : offers
    Order ||--|{ OrderLine : snapshots
    Variant ||--o{ OrderLine : references
    Variant ||--o{ StockAdjustment : ledger
    OrderLine o|--o{ StockAdjustment : sale_or_return
```

Successful checkout creates a **Confirmed** order. Studio advances it through **Processing → Shipped → Delivered**. Confirmed/Processing orders may be cancelled; Shipped orders may not. Cancellation and delivery are terminal. Declined payment simulations create no order.

[Complete ERD, customer journey and state diagram](docs/architecture/C01_SYSTEM_MAP.md) · [Architecture decisions](docs/architecture/A01_ARCHITECTURE.md)

</details>

### Evidence, not promises

**41 Django regressions** cover checkout, rollback, concurrent inventory changes, retries, order privacy, permission/CSRF boundaries, stale edits, cancellation and configuration. Hosted Windows CI checks the exact candidate SHA using disposable databases and synthetic test imagery, plus migrations, dependency consistency and domain types.

Studio uses Django sessions and administrator authorization, CSRF protection, validated local uploads and an enabled login throttle. Secrets and databases stay outside Git. These are tested local safeguards, not a production security certification.

[Hosted checks](https://github.com/youssef-011/noire/actions/workflows/portfolio-regression.yml) · [QA evidence](docs/qa/Q02_FINAL_ACCEPTANCE.md) · [CI design](docs/portfolio/CI_PROPOSAL.md)

## Run it locally

The verified baseline is **Windows · Python 3.14.7 x64 · a local D: drive**. Dependencies are hash-locked; approved photography is bundled. The intended font binaries remain optional local prerequisites with separate OFL notices.

1. Clone this repository and follow the [isolated setup guide](docs/portfolio/LOCAL_DEMO.md#first-run-on-a-disposable-database).
2. Create a disposable demo database, seed the catalogue and create your own administrator interactively.
3. Start the loopback server; explore the storefront and Studio with synthetic data only.

[Detailed setup and checks](docs/portfolio/LOCAL_DEMO.md) · [Font inventory](assets/brand/fonts/README.md) · [Portfolio release notes](docs/portfolio/RELEASE_v1.0.0.md)

## Honest boundaries

No real payment, tax, shipping or customer messaging integration; no public application deployment. Production requires deployment/database decisions, HTTPS, durable abuse protection, operational backups and privacy policies. Exact 320 px behavior, numeric CLS, native screen-reader use and broader performance/accessibility review remain open.

Photography is **AI-generated**, published with owner-attested ChatGPT Business provenance and authorization—not independent legal clearance. Bottle microtext may be inaccurate, and the 50 ml image is reused for the 100 ml demo variant. Trademark/domain and independent third-party rights verification remain unresolved. No blanket software or imagery license is granted. [Publication record](docs/portfolio/C04_PUBLICATION.md) · [Asset provenance](docs/design/ASSET_MANIFEST.md)

## Author

**[Youssef Zenhom](https://github.com/youssef-011)** — NOIRÉ design and engineering portfolio.

[Project roadmap](PLAN.md) · [Product strategy](docs/product/P01_PRODUCT_STRATEGY.md) · [Design direction](DESIGN.md)
