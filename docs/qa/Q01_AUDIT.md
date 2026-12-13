# Q01 · Local application audit

2026-12-13 · E05 baseline `ef7f7e8` · Django 5.2.20 · SQLite · Disposable data only

## Verified findings and fixes

| Severity | Reproduced impact | Correction and regression |
|---|---|---|
| Medium | A currency switch between reads displayed EUR 45.50 as USD 45.50 with the old USD 10 fee. Shop and detail could also mislabel prices. Checkout rechecked before purchase. | Read currency and applicable fee in the same SQL statement as each price. Two independent SQLite connections exercise the intervening commit in [checkout_races.py](../../tests/checkout_races.py). |
| Medium | An exclusive SQLite lock returned 500 on Shop, checkout and sign-in when even recovery pages could not load. | A database-independent, uncached 503 handles SQLite busy/locked errors with a two-second retry hint. Race tests verify recovery and preservation of the signed review on write contention. |
| Medium | Shop advertised a sold-out USD 125 size when only USD 185 was available. Product inputs allowed 120 units against a server limit of 99. | Offer the lowest in-stock price or show unavailable. Cap quantity by stock and the domain limit. See [discovery tests](../../tests/test_e02.py). |
| Medium | Enlarged text clipped product fallbacks and pushed navigation 67 px beyond a 320 px screen. Valid long names overflowed through checkout. | Allow wrapping and flexible fallback heights. [Chromium regressions](../../tests/q01_layout.cjs) cover resizing, long names, font swaps and accessible link names. |
| Low | Font loading moved the mobile header by 49 px. A product link announced Nocturne twice. | Stabilize narrow header spacing and label links from their headings. At 390 px observed homepage CLS fell from 0.205 to 0.010. |

## Verification

- 35 baseline and 36 final Django tests passed. Covered administrator permissions, CSRF, logout, session rotation, private receipts, validated PNG uploads, rollback, stale edits, replay, last-unit races, cancellation/restoration once, immutable history and repricing. Studio uses retirement for referenced records.
- A real five-failure window blocked correct credentials with HTTP 429. The same disposable account signed in after 302.8 seconds. No reset or throttle changes. Verified session cookie flags, frame denial, nosniff, same-origin referrer and private response caching.
- Chromium 160 passed 21 page states each at 1440, 768, 390 and 320 px, plus 200% root text at 768, 390 and 320. Checked navigation, keyboard focus, labels, overflow, console, one storefront notice, fonts and hero. Aster House also passed the mobile upload, EUR checkout and historical USD receipt journey. Default text contrast on ivory ranged from 6.67 to 14.48.
- Cold loopback contexts, no throttling, 390 × 844 mobile. Observed homepage LCP 216 ms. The two fonts transferred 1,342,048 body bytes versus 215,506 for the hero. Catalogue search scans the small fixture in memory. These are local observations only.
- Migrations repeat cleanly. Django local checks, scoped ty checks, pip check, five locked wheel hashes and 4,364 installed file hashes passed. Tracked-file screening found no credential patterns or private data files. Ten ignore checks passed.
- A separate 312 KiB synthetic restore matched its logical digest, counts, stock, order, PNG, eight history triggers, integrity and foreign keys. Live database SHA-256 `1e3d17375ecaf8ee16160b1ed46bc1ba544d439a929cacd6abf284a6d5bc6f9e` and hero `be39625ca5f5d9cf5a9e781ed809a11a9b8539a4e86314caec4babcdab595716` were unchanged, as were both fonts and E03–E05 review databases.

## Remaining gates

Local HTTP retains Django deployment warnings W004, W008, W012 and W016 for HSTS, HTTPS redirects and secure cookies. Throttling is process-local. Defer production hardening, retention, representative network performance, assistive technology and cross-browser checks. Three collection and twelve product photographs still use typographic fallbacks. Fonts are local and excluded from Git. E04 manual acceptance remains deferred.

Repeat with `manage.py test` in the approved environment. With the existing isolated Playwright tools available, run `node tests/q01_layout.cjs <port>` against a disposable seeded loopback store.
