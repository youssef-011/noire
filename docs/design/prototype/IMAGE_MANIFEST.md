# Prototype image placement

The canonical 16-image source list, dimensions, photography brief, alt text, and owner-approved label branding are maintained in [ASSET_MANIFEST.md](../ASSET_MANIFEST.md). This file records how the prototype consumes those slots; it is not a second asset inventory.

| Screen slot | Asset path pattern | Display behavior |
|---|---|---|
| Homepage hero | `images/home/noire-home-hero-16x9.jpg` | Full-bleed cover background; subject on right, left side reserved for live HTML copy. Dark overlay preserves text contrast. |
| Homepage collection tiles | `images/collections/{collection-slug}-4x5.jpg` | Three equal landscape crops using `background-size: cover`; color-matched flat ground and live collection label remain when missing. |
| Shop listing | `images/products/{product-slug}-4x5.jpg` | 4:5 image, cover crop; neutral image ground and product name fallback. Loaded photography hides the fallback label. |
| Product detail | `images/products/{product-slug}-4x5.jpg` | 4:5 master image; descriptive alt text, neutral ground and product name fallback. |

The product slug is the stable filename key. Shop and detail data come from the same in-page product records; adding or changing a product image does not require structural layout changes. Keep all labels and product facts as HTML. The approved wordmark may appear on fictional bottle labels as recorded in the canonical manifest.
