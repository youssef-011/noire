# NOIRÉ — P01 Product Strategy

**Status:** First-release scope owner-approved for D01 on 2026-12-13. This document defines product scope, not an architecture or implementation. NOIRÉ is a commercially reusable commerce platform demonstrated with twelve fictional fragrances in three approved collections. The approved [catalogue](../../data/catalogue/signature-collection.json) has no final prices, inventory quantities, or variants.

## Vision, positioning, and evidence

**Vision:** Give a premium independent brand an expressive storefront and a dependable way to operate its catalogue, stock, and orders. Offer the same platform to another client through controlled brand and business configuration.

| Product area | Responsibility |
|---|---|
| **NOIRÉ Storefront** | Responsive discovery, product detail, cart, simulated checkout, and clear order confirmation. |
| **NOIRÉ Studio** | Authenticated business workspace for catalogue, stock, orders, and brand settings. |
| **Reusable Commerce Core** | Shared product/variant, price, stock, cart, order, payment-interface, shipping-rule, and validation behavior. These are product capabilities, not prescribed services. |

**Known project facts:** B01 identity and B02's twelve fictional products/three collections are approved. Nocturne 3D visuals were rejected; future 3D and packaging visualization are deferred. The catalogue contains editorial scent descriptions but no real offer data. No customer, merchant, or competitor research has been performed.

**Target-market hypotheses:** Small premium direct-to-consumer brands may value a distinctive storefront with a manageable operations tool; shoppers may value concise discovery and a trustworthy checkout. These are assumptions to test with prospective users or clients. The proposed differentiation is editorial presentation plus reusable business workflows and bounded white-label configuration; no competitive superiority is claimed. Initial commercial model: one separately configured business deployment per client, with direct customization and support. Pricing, sales model, and demand are unvalidated.

**Primary users:** (1) exploring shopper choosing by collection, notes, and mood; (2) decisive shopper completing a guest purchase; (3) merchant owner maintaining products, stock, orders, and brand; (4) future staff operator with narrower permissions. Initial release targets the first three; multi-role staff access is deferred.

| Problem hypothesis | Proposed response | Evidence needed |
|---|---|---|
| Premium brands struggle to pair distinctive presentation with usable buying flows. | Editorial storefront with clear product information and accessible cart/checkout. | Shopper task review. |
| Small teams need a simple source of truth for products, stock, and orders. | Studio workflows backed by validated commerce rules. | Merchant workflow review. |
| Rebuilding each client shop from scratch is costly. | Reusable core plus safe brand/content configuration for one business per deployment. | Second-brand configuration exercise. |

## First-release scope (MoSCoW)

`M` items form the approved first-release scope; `S` and `C` wait for later approval. The NOIRÉ catalogue is the demo fixture; configurable demo price, stock, currency, and shipping values need an approved policy before an executable checkout can be built.

| ID | Area | Capability | Priority | Boundary |
|---|---|---|---|---|
| M1 | Storefront | Homepage, three collection pages, catalogue, product detail | Must | All 12 approved concepts; responsive, accessible, fictional disclosure. |
| M2 | Storefront | Name/notes search and collection/family filtering | Must | Clear empty and reset states; no recommendation engine. |
| M3 | Storefront | Product selection, cart, guest checkout, order confirmation | Must | Configured demo prices/stock; simulated approved/declined payment; no card entry. |
| M4 | Studio | Authenticated product, collection, variant, price, and stock management | Must | No invented real quantities or prices; changes validated. |
| M5 | Studio | Order list, detail, and permitted status changes | Must | Order/customer contact only as required to operate a demo order. |
| M6 | Studio | Brand configuration | Must | Approved fields for logo, palette, typography, and key copy; one business per deployment. |
| M7 | Core | Product/variant, price, stock, cart, order, and simple shipping rules | Must | Shared validation and one consistent calculation path. |
| M8 | Core | Payment abstraction and demo simulator | Must | Explicit success/failure paths; no real processor or sensitive payment data. |
| M9 | Cross-cutting | Admin access control, data integrity, privacy and accessibility baseline | Must | One administrator role initially; record stock/order changes. |
| S1 | Storefront | Order-status lookup, editorial pages, richer fragrance discovery | Should | Private lookup token; curated content only. |
| S2 | Studio | Dashboard summaries, basic analytics, content slots, staff roles | Should | Operational summaries; no advanced reporting or CMS. |
| S3 | Core | More shipping and price-rule options | Should | No carrier or tax integrations. |
| C1 | Storefront | Wishlist and side-by-side comparison | Could | Add only if discovery testing supports them. |
| C2 | Studio | Discounts/promotions and separate customer management | Could | Requires abuse and privacy rules. |
| W1 | Cross-cutting | Customer accounts, real payments, tax/carrier integrations, multi-tenant SaaS, advanced analytics, AI personalization, interactive 3D | Won't in first release | Require separate commercial, legal, security, and product approval. |

## Core journeys and rules

1. **Discover (M1–M2):** shopper opens a collection, searches or filters, views a product and its conceptual notes, then selects an available configured variant if one exists. Empty results and unavailable variants are explicit.
2. **Buy in demo (M3, M7–M8):** shopper edits cart quantities, enters only synthetic contact/delivery fields required by the configured demo flow, reviews item/shipping/total, and chooses simulated payment. A confirmed order receives a unique reference. Decline leaves the cart editable and creates no confirmed order.
3. **Operate (M4–M5, M9):** administrator signs in, edits a product/variant, adjusts stock with a recorded reason, reviews an order, and moves it through allowed statuses. Unauthorized or invalid changes are rejected.
4. **Reuse (M6–M7):** administrator changes supported brand/content settings for a second fictional single-business configuration without editing commerce rules; product/order data and validation behavior remain intact.

**Business rules:** One sellable variant has one configured price, currency, availability, and nonnegative stock policy. Cart totals use server-authoritative configured values; a stale price or unavailable item requires review before order confirmation. Checkout rechecks stock and price, creates at most one confirmed order per submission, and decrements stock exactly once only after simulated payment success. A decline does not change stock. Cancellation may restore stock once; allowed order transitions and fulfillment semantics must be defined before engineering. No real payment details are collected. Order references and admin actions must not expose customer data to other shoppers. All demo values and imagery must be labelled fictional.

**Critical edge cases/dependencies:** concurrent last-item checkouts, double-submit/retry, cart quantity changes, removed products, unavailable variants, changed price/currency/shipping, simulator failure, cancelled order/restock, missing or malformed contact data, admin authorization failure, stale admin edits, and missing product imagery. A checkout implementation depends on approved fictional price/stock/currency/shipping fixtures and a decision on data persistence.

## Testable release criteria

| Ref | Acceptance condition |
|---|---|
| A1 — M1/M2 | All 12 catalogue products appear under the correct three collections; product IDs/slugs stay unique. Search/filter works, resets, and reports zero results clearly. |
| A2 — M3/M7 | Cart and checkout show the same configured item, shipping, and total values; unavailable quantity or a changed price blocks confirmation with a recoverable message. |
| A3 — M3/M8 | Demo success creates one order and one stock decrement even after repeated submission; demo decline creates no confirmed order or decrement. No card field or real payment call exists. |
| A4 — M4/M5/M9 | Unauthenticated users cannot reach Studio; valid admin edits appear in Storefront; invalid stock/price/state changes are rejected and recorded. |
| A5 — M6 | A second fictional single-business theme can change supported brand fields without code edits or changes to commerce calculations. |
| A6 — UX | Must-have journeys work with keyboard and visible focus, readable errors, 200% zoom, and 320 px viewport without horizontal overflow. Normal text targets at least 4.5:1 contrast; large text and critical control boundaries at least 3:1. |
| A7 — Security/privacy | Input and authorization checks cover all write operations; secrets stay outside Git; public views expose no other customer's order/contact data; only necessary demo contact data is retained. |
| A8 — Performance/quality | On a documented reference mobile profile and network, homepage, collection, and product views target ≤2.5 s largest-content display and ≤0.1 layout shift. Automated checks cover critical business rules; manual checkout and admin journeys pass. These are targets, not measured results. |
| A9 — Maintainability | Product, price, stock, order, and brand rules each have one documented authority and repeatable checks; a second brand configuration uses supported settings rather than source edits. |

Success is a complete, usable M1–M9 path, zero duplicate confirmed orders in retry/concurrency checks, and a documented second-brand configuration exercise. Merchant/shopping usability and performance remain hypotheses until tested.

## Commercial readiness and decisions

The first release is a **fictional, local demonstration**, not a sellable production deployment. A client launch would additionally require real payment-provider selection and compliance, tax and shipping rules/integrations, legal policies, privacy/retention review, operational security, backups, monitoring, support terms, and deployment review. Trademark/domain clearance and commercial licensing/pricing are unverified. No open-source license has been approved.

**Owner decisions recorded for D01:** M/S/C/W boundary approved. English-first international demo; USD initial configurable currency; fictional premium prices and simulated stock; guest checkout; simulated payments only; configurable flat-rate shipping; one authenticated administrator role; one business per deployment. Customer accounts, wishlist, comparison, advanced analytics, real payments, and multi-tenant SaaS remain deferred. Do not collect real payment information or unnecessary personal data. The [D01 experience plan](../design/D01_EXPERIENCE_MAP.md) defines UX proposals. Exact fictional values, variants, synthetic contact/retention policy, order states, policy copy, and image approval remain open before executable checkout. Architecture/stack selection remains for A01. B03 stays open with further 3D and packaging visualization deferred.
