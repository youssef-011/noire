# V02 visual review · owner decision pending

V01.3 passed technical review; its full-collection visual approval remains with the owner. V02 has passed the executable local checks below. Owner visual approval remains pending.

## Changes under review

- Narrow navigation uses a dedicated row so Shop, Collections and Bag stay within the observed mobile viewport.
- Shop filters collapse on mobile after JavaScript loads; the native disclosure remains keyboard operable, and the no-script fallback leaves the form open.
- Product card spacing, hover restraint, campaign visibility, detail hierarchy and footer spacing received focused CSS adjustments. Sources and JPEG derivatives were not modified.
- A three-column campaign layout overflowed at the observed 761 CSS px tablet width. Two columns with a full-width third campaign removed that confirmed defect.

## Evidence and limits

- Django: 41 of 41 tests passed; system and pricing-domain type checks passed.
- A 44-route browser matrix covered the homepage, both Shop pages, all three collection-filter views, two representative details, empty bag and checkout, and Studio sign-in across observed viewport widths of approximately 1432, 761, 391, and 335 CSS px. It found no horizontal overflow or broken loaded images. Navigation links remained within the viewport at those widths.
- A disposable-session Riviera add-to-bag action reached a populated bag and checkout; no demo order was placed. Studio sign-in rendered, and the existing regression suite covers protected operations. Authenticated Studio visual review remains manual.
- The mobile filter disclosure opened with keyboard Enter, retained a visible focus outline, and exposed its form controls. The skip link also showed a visible keyboard outline. No browser console errors were observed on the checked paths.
- The in-app browser's viewport control imposed a floor of approximately 335 CSS px. A separate Edge headless `--window-size=320,800` command produced a 320-pixel image but rendered a wider CSS layout and clipped it. That image is **not** evidence of an exact 320 CSS px pass. Exact-width verification remains blocked.
- The available browser's read-only evaluation scope does not provide `PerformanceObserver`, so numeric CLS was not measured. Browser image dimensions and aspect-ratio reservations were checked; measured CLS remains a manual acceptance item.
- Actual browser captures are stored outside Git: `D:\NOIRE\dev\review-v02\home-desktop-1440.png` and `D:\NOIRE\dev\review-v02\shop-mobile-500.png`. The mobile capture uses an actual 500 CSS px browser layout. `shop-320.png` is a rejected clipped capture, not 320 CSS px evidence.
- The original SQLite database retained its 303104-byte size and 2026-12-13 03:56:32 last-write timestamp. Original Nocturne PNG SHA-256 `ddf52ec5c4ed8382734f4094af4f9a03f9908aaf862a01bb5e55660b48918405`, Nocturne JPEG master `26284c26929575e3fffcf3ccd2460bfbe93110f9b26125431374ecb9f2b45f4b`, and hero `be39625ca5f5d9cf5a9e781ed809a11a9b8539a4e86314caec4babcdab595716` were verified. No sources were replaced.
- The AI-generated photographs depict 50 ml labels even when a 100 ml variant is selected. Label lettering and microtext remain source-art review items; no artwork was retouched.

## Q02 authenticated Studio follow-up

The owner created and used a `zenhome` administrator on the disposable review database. The authenticated browser walkthrough covered Overview, Products, Collections, Inventory, Orders, Brand & Store settings and their management forms. It processed and cancelled the disposable order, verified one stock return, and made a reversible +1/−1 inventory adjustment. Desktop and mobile evidence is in `D:\NOIRE\reviews\FINAL`, with details in the [Q02 acceptance audit](../qa/Q02_FINAL_ACCEPTANCE.md). Owner visual approval remains pending.

Do not claim exact 320 CSS px, measured CLS, native assistive-technology acceptance, or full-collection owner approval. These remain manual acceptance items before any portfolio presentation that makes those claims.
