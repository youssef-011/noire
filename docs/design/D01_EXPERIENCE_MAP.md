# D01 — Experience map

**Status:** Proposed for owner UX review. This describes first-release screens and flows, not final UI or application architecture. [P01](../product/P01_PRODUCT_STRATEGY.md) is the approved scope; the [catalogue](../../data/catalogue/signature-collection.json) supplies twelve fictional products in three collections. Route examples are navigation labels, not an implementation contract.

## Information architecture and sitemap

**Storefront navigation:** NOIRÉ wordmark → home; Shop; Collections (After Dark, Private Rituals, Between Light & Silence); Search; Cart with item count. No account or wishlist controls. Footer: fictional-demo disclosure, contact, social links, and store policies once approved. Search opens the catalogue with its query preserved. Product discovery uses the approved collection and scent-family vocabulary; no invented product claims.

**NOIRÉ Studio navigation:** Products, Collections, Inventory, Orders, Brand & Store; persistent sign-out. The initial landing view is a task list, not an analytics dashboard. Only an authenticated administrator enters Studio. Studio and Storefront use clearly different visual hierarchies.

| Area | First-release screen / conceptual path | Hierarchy |
|---|---|---|
| Storefront | Home `/` | Collection entry points → selected products → shop action; fictional disclosure |
| Storefront | Shop `/shop` | Search, collection/family filters → 12-product grid → product |
| Storefront | Collection `/collections/{slug}` | Chapter story → products → shop action; 3 approved chapters |
| Storefront | Product `/products/{slug}` | Image, name, notes, description → configured price/availability/variant → add to cart |
| Storefront | Cart `/cart` | Items/quantities → totals → checkout |
| Storefront | Guest checkout `/checkout` | Demo notice → minimal demo contact/delivery input → review → simulated outcome |
| Storefront | Confirmation `/orders/confirmation/{opaque-reference}` | Demo order reference and summary; no public order lookup |
| Storefront | Contact/policies `/information/{page}` | Configured, explicitly demo-only text; no unsupported legal promise |
| Studio | Sign-in `/studio/sign-in` | Access to administrator only |
| Studio | Products `/studio/products`, product editor | Search/list → edit identity, listing, configured variants and prices |
| Studio | Collections `/studio/collections`, editor | Three chapters, membership/order and editable presentation fields |
| Studio | Inventory `/studio/inventory` | Availability, stock adjustment with reason/history |
| Studio | Orders `/studio/orders`, order detail | Status/exception list → detail → permitted transition |
| Studio | Brand & Store `/studio/settings` | Brand, storefront content, contact, policy, currency, shipping configuration |
| Shared | Forbidden, not found, unavailable | Recovery path appropriate to role; no private data leak |

Search/filter is a state of Shop, not a separate destination. Checkout steps may share one screen. Dashboard, standalone editorial pages, order-status lookup, accounts, discounts, and customer management remain outside first release per P01.

## Critical journeys

1. **Discover (M1–M2):** Home/collection/Shop → search or filter → product → review notes, price and availability. Query/filter state is visible and resettable; no results suggests reset and collection browsing.
2. **Guest demo purchase (M3, M7–M8):** Product → cart → checkout → confirm fictional values → simulated success or decline. Recheck price, shipping and stock before confirmation; changes return to review. Success shows one reference; decline keeps cart editable and does not imply a charge. No card entry or real payment call.
3. **Maintain catalogue (M4, M9):** Admin sign-in → locate product/collection → edit supported fields → validate/save → confirm storefront change. Invalid or stale edits retain entered work and show field-level recovery.
4. **Operate orders (M5, M9):** Admin opens order list → detail → valid status change with confirmation/audit trail. Duplicate or invalid transitions are blocked. Exact statuses need approval before UI finalization.
5. **Rebrand a deployment (M6):** Admin reviews current brand settings → changes bounded identity/content/business fields → previews storefront contrast/crops → saves. Commerce calculations remain the same; this is a separate single-business deployment, not tenant switching.

## Required page specifications

| Screen | Purpose and main sections | Primary actions/components |
|---|---|---|
| Home | Editorial brand introduction, collection chapters, selected product entry, demo disclosure | Shop/collection links; image-led hero, simple navigation |
| Shop | Scan the full catalogue and narrow choices | Search, collection/family filters, result count, clear filters, product list |
| Collection | Explain one approved chapter and browse its four products | Chapter intro, 4-product list, links to details |
| Product | Compare scent concept and purchase options without unsupported claims | Image/crops, name, notes, family, description, configured variant/price/availability, quantity, add to cart |
| Cart | Review intended items and calculated estimate | Editable quantities/removal, item/shipping/total summary, checkout; stale/unavailable recovery |
| Checkout | Complete a transparent fictional transaction | Demo notice, minimal synthetic contact/delivery fields, validation, reviewed total, simulated success/decline control |
| Confirmation | Make the result unmistakable without public tracking | Unique reference, item/total summary, demo status, return to shop |
| Information | Show approved contact and policy copy | Configured content, clear demo caveat, back/shop links |
| Studio sign-in | Restrict business actions | Credential fields, validation, generic failure, recovery guidance without revealing account presence |
| Studio products/editor | Maintain listings, variants and configured prices | Search/list, edit form, save/cancel, validation and unsaved-change warning |
| Studio collections/editor | Maintain chapter presentation and membership | List, member order, edit/save; protect catalogue consistency |
| Studio inventory | Keep simulated availability coherent | Stock list, adjustment form/reason, history, conflict message |
| Studio orders/detail | Process simulated orders | Status filters, detail, permitted transitions, recorded action; no unsupported fulfillment promise |
| Studio Brand & Store | Configure one business deployment | Brand identity, homepage content/hero, catalogue reference, contact/social, USD default, flat shipping, demo policies, preview/save |
| Shared errors | Recover safely | 404, unavailable, forbidden, expired order reference, retry/back path; do not expose private order data |

The page/flow map must pass P01 A1–A7 before implementation. Production policy copy, actual demo values, and exact admin status vocabulary remain pending.
