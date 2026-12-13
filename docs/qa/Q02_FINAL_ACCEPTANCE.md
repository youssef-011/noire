# Q02 · Final local demo acceptance audit

2026-12-13 · baseline `877abeb9b40d4aa2380ca05f6c9e013199b6e013` · fictional, loopback-only Django demonstration · **technical audit complete; owner acceptance pending**

This is evidence for a private local demonstration, not approval to operate or publish a commercial store. All mutating checks used Django test databases or the disposable `D:\NOIRE\dev\review-v013-live\review.sqlite3`; the original database, administrator credentials, source photography, and historical orders were preserved. No purchase, payment, shipment, or paid service was used.

## Evidence and results

| Area | Result | Evidence and boundary |
|---|---|---|
| Customer journey | Pass on disposable data | In the running storefront, Home → Shop → Nocturne detail → Add to bag → Bag → simulated Checkout → Confirmation. The bag showed USD 125 plus USD 10 shipping, and the private receipt showed USD 135 and explicitly stated that no payment or shipment would occur. No browser console error was observed on the checked journey. |
| Studio operations | Authenticated browser and automated checks passed; owner visual decision pending | After the owner privately created `zenhome` in the disposable review database and signed in, the browser rendered Overview, Products, Collections, Inventory, Orders, all Brand & Store settings panels, and product, variant, collection, stock and order forms. The disposable order moved Confirmed → Processing → Cancelled; one unit was returned exactly once, restoring Nocturne 50 ml stock from 7 to 8. A separate +1/−1 reasoned correction returned it to 8 and left both audit entries. The 41-test suite additionally covers permissions, CSRF, management mutations, stale edits and rollback. |
| White-label workflow | Pass in isolated Django database | `tests.test_settings.SettingsTests.test_rebrand_without_changing_prices_or_order_data` applies Aster House identity, fonts, colors, currency and homepage settings, then verifies the earlier order snapshot and prices are preserved. Settings tests also cover upload validation, conflicts and private access. |
| Regression and configuration | Pass with production warnings | `manage.py test`: **41/41 passed** in the initial audit (18.485 seconds), final repeat (21.086 seconds), and post-Studio follow-up (24.395 seconds). `manage.py check`: zero issues. `ty.exe check commerce/orders/domain.py`: passed. `python -m pip check`: no broken requirements. `manage.py check --deploy`: W004, W008, W012 and W016 for HSTS, HTTPS redirect and secure session/CSRF cookies. These are unresolved public-deployment requirements. |
| Dependency integrity | Pass for local locked set | `requirements-dev.lock` pins five packages with SHA-256 hashes; all five local wheel bytes matched those hashes. `pip check` passed. No packages were installed for Q02. |
| Database integrity and restore | Pass | SQLite read-only online backup from `D:\NOIRE\dev\data\noire.sqlite3` to `D:\NOIRE\dev\review-q02-backup.sqlite3`; `PRAGMA integrity_check=ok`, `PRAGMA foreign_key_check` returned no rows, and counts matched across 20 tables. Original database SHA-256 remained `1e3d17375ecaf8ee16160b1ed46bc1ba544d439a929cacd6abf284a6d5bc6f9e`. |
| Photography | Technical pass; visual approval pending | All 14 V01.3 PNG/JPEG master pairs exist and match [the recorded SHA-256 values](../design/ASSET_MANIFEST.md). The Nocturne source/master and approved homepage hero retained their recorded hashes. All 15 local photography slots have integrity-verified responsive derivatives (81 files). Both Shop pages and all 12 product detail pages were checked in the browser; lazy images loaded after scrolling. Campaigns, wordmark and favicon were checked in the existing V02 visual review. AI-generated label spelling, microtext and image rights require owner review. |
| Accessibility and layout | Partial technical pass | The browser exposed semantic headings, links, labeled form controls and a single fictional-store notice. V02 verified visible keyboard focus on the skip link and mobile filter disclosure, no overflow or broken loaded images across 44 route/width states at observed 1432, 761, 391 and 335 CSS px, and no console errors. In the authenticated Q02 follow-up, Studio's mobile skip link received a visible solid focus outline; 12 storefront and Studio routes at `window.innerWidth=390` showed no document overflow, and no console errors were observed. The only image with no source was a hidden, zero-size Studio logo preview; no visible image was broken. Q01 measured default text contrast on ivory from 6.67 to 14.48 and tested 200% root text; these are prior baselines, not a fresh comprehensive Q02 contrast audit. Native assistive technology and physical-device zoom remain manual. |
| Exact 320 CSS px and CLS | **Unavailable, not passed** | The permitted in-app browser imposed an effective floor near 335 CSS px in V02 and measured 358 CSS px in a Q02 follow-up attempt. A 320-pixel Edge screenshot rendered a wider CSS page and was rejected. The available read-only browser API did not expose `PerformanceObserver`, so numeric CLS could not be measured. See [V02 evidence](../design/V02_VISUAL_REVIEW.md). |

The private receipt URL is session-bound and is deliberately omitted from review links. The live disposable database contains the Q02 simulated order; the original database does not.

The Q02 follow-up's SQLite read-only check found one active `zenhome` superuser in the disposable review database, one cancelled demonstration order, Nocturne 50 ml stock of 8, exactly one return event for that variant, `integrity_check=ok`, and no foreign-key violations. The original database hash remained unchanged. Two proposed password strings were mistakenly sent in chat before the owner used the private terminal; they must not be used. The owner was instructed to choose a different password. No password or hash is stored in this report.

One intermediate repeat of `manage.py test` and `manage.py check` stopped at Django startup because that PowerShell process had no `NOIRE_SECRET_KEY`. The configured minimum-length guard worked as intended. A fresh, unprinted in-memory test key was supplied and the complete repeat passed; no key was written to disk. The type and package checks in the initial command also passed.

## Findings by acceptance category

| Category | Finding and disposition |
|---|---|
| **BLOCKER** | No confirmed blocker to an honest **private local** demonstration in the executable checks. This does not waive the owner's visual decision or unavailable checks. |
| **FIX BEFORE PORTFOLIO** | Owner must approve the V01.3 full collection and V02 storefront/Studio presentation, and confirm the privately entered Studio password differs from both strings previously sent in chat; if unsure, rotate it privately. An exact 320 CSS px check, numeric CLS measurement, and native screen-reader/zoom review remain open if the portfolio is to claim those qualities. Do not describe them as passed. |
| **DEFERRED PRODUCTION** | HTTPS/HSTS and secure cookie configuration; process-local Studio login throttle; broader security, retention, concurrency, cross-browser and representative network/performance verification; real payment/fulfillment; trademark/domain and commercial image redistribution rights. The SQLite single-business local setup is not a production deployment plan. |
| **DOCUMENTED DEMO LIMITATION** | Fictional catalogue, checkout and shipping; AI-generated photography may contain inaccurate label microtext or diacritics; the image shows a 50 ml bottle label even when the 100 ml variant is selected. Product and campaign derivatives are local, excluded from Git, and must be provided separately for the owner’s local review. |

## Review URLs and local captures

Start the disposable local server using the documented [local setup](../../README.md). Exact loopback review paths:

- Home: <http://127.0.0.1:8000/>
- Shop, pages one and two: <http://127.0.0.1:8000/shop/> and <http://127.0.0.1:8000/shop/?page=2>
- Representative detail: <http://127.0.0.1:8000/fragrances/nocturne/>
- Bag and simulated checkout: <http://127.0.0.1:8000/bag/> and <http://127.0.0.1:8000/checkout/>
- Studio sign-in: <http://127.0.0.1:8000/studio/login/>; authenticated overview, products, collections, inventory, orders and settings are under `/studio/`.

Home, Shop, Studio sign-in and the SVG favicon returned HTTP 200 from the running disposable server during Q02. These URLs require that local server to remain running.

The Q02 follow-up gallery is `D:\NOIRE\reviews\FINAL`: **72 valid JPEGs, 5,588,401 bytes**, all outside Git. It includes desktop and mobile Home, both Shop pages, three collection filters, all 12 details, populated Bag, Checkout, private confirmation, Studio overview and management sections, settings, order processing/cancellation, restored inventory history and mobile keyboard focus. Representative filenames are `01-home-desktop.jpg`, `home-mobile-390.jpg`, `02-shop-page-1-desktop.jpg`, `shop-page-1-mobile-390.jpg`, `studio-overview-desktop.jpg`, `studio-overview-mobile-390.jpg`, `studio-order-cancelled-desktop.jpg`, `studio-inventory-adjustment-desktop.jpg`, and `studio-keyboard-focus-mobile-390.jpg`. The mobile gallery used `window.innerWidth=390`; the desktop CSS width was approximately 1441. No screenshots show a password.

Earlier V02 captures remain outside Git at `D:\NOIRE\dev\review-v02\home-desktop-1440.png` and `D:\NOIRE\dev\review-v02\shop-mobile-500.png`. `shop-320.png` is a rejected clipped capture and must not be presented as exact-320 evidence.

## Minimum owner acceptance actions

1. Open Home, both Shop pages, a product, Bag and simulated Checkout. Confirm the imagery, bottle labels, square crops, disclosure and final receipt are acceptable for a fictional demo.
2. Review the authenticated Studio screenshots and, if desired, repeat the demonstrated product, collection, inventory, order and Brand & Store journey on the disposable review database. The Q02 browser check already verified cancellation and single stock restoration. Do not use the original operational database for mutating review.
3. Review Aster House on the isolated test workflow, or a disposable copy, to confirm the rebrand without altering previous order snapshots.
4. On a legitimate browser at `window.innerWidth === 320`, inspect navigation, Shop filters and checkout; record the actual CSS width. Inspect layout shift with a supported browser API and perform native screen-reader and zoom checks if those qualities will be claimed.
5. Explicitly decide whether V01.3 imagery and V02 presentation are approved, and verify rights before any external use. Keep the demo on loopback.

The [V02 visual review](../design/V02_VISUAL_REVIEW.md), [asset manifest](../design/ASSET_MANIFEST.md) and [Q01 audit](Q01_AUDIT.md) retain the underlying prior evidence and limitations.
