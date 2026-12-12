# D01 — Design and content foundations

**Status:** UX proposal, pending owner review. Use the approved [identity](../brand/IDENTITY_SPEC.md), [DESIGN.md](../../DESIGN.md), and [P01 scope](../product/P01_PRODUCT_STRATEGY.md). No high-fidelity art, generated imagery, code, or stack is selected here.

## Two modes, one system

Storefront is editorial and image-led: generous negative space, clear product information, deliberate asymmetry, one primary action per view. Studio is operational: dense enough to scan, predictable lists/forms, visible save/status feedback, no decorative dashboard. The same semantic color, type, spacing, control, feedback, and focus rules serve both. Use Cormorant Garamond for display and Manrope for body/UI; do not use a display face for small operational text. Retain the six-color palette and approved marks. Treat visual variance 8, motion 4, density 3 as direction, subject to usability checks.

Define reusable tokens for surface, text, subdued text, accent, border, focus, success, warning, and error; space and type scales; image ratios; and responsive layout widths. Their actual values require contrast and rendered testing. Product cards are restrained image/title/notes/price/availability blocks, not rounded decorative tiles. Shared components: header/footer, search/filter, product list, product detail controls, cart line, total summary, forms, inline errors, notices, dialogs, empty states, Studio table/list and status badge. Contrast targets: at least 4.5:1 normal text and 3:1 large text and critical control boundaries; never rely on color alone.

## Bounded white-label configuration

| Configurable field | First-release boundary |
|---|---|
| Brand name, logo, favicon | One set per deployment; preview mobile and small-size use before publication |
| Colors and typography | Named semantic roles and approved font choices; block inaccessible combinations and missing assets |
| Homepage content and hero image | Structured text/image slots and crop preview; no freeform page builder |
| Catalogue | Product/collection content and approved image references through Studio, preserving unique IDs and rules |
| Contact details and social links | Optional validated display fields; hide absent links |
| Currency | USD initial default, configurable per deployment; no exchange-rate conversion promise |
| Shipping | Configurable flat rate with explicit demo calculation |
| Store policies | Structured approved demo text; distinguish from real legal policies |

Changing brand settings must not change cart/order arithmetic. No multi-tenant switcher, custom CSS editor, arbitrary layout engine, or integration marketplace in the first release.

## Responsive behavior

| Width context | Storefront | Studio |
|---|---|---|
| Desktop | Editorial split layouts where content permits; visible primary nav; consistent image crops | Persistent task nav, scannable tables, side-by-side editing when space allows |
| Tablet | Reflow split layouts, reduce columns, retain explicit search/cart | Compact nav; forms one/two columns as readable; tables can become labeled rows |
| Mobile, including 320px | Single column, stable image aspect ratios, menu/search/cart reachable, sticky purchase action only if it does not obscure content | Single-column labeled records/forms; no horizontal page overflow; actions remain reachable with keyboard and zoom |

At every width: preserve reading order, visible prices/totals, touch targets, menu state and focus; support 200% zoom. Do not hide essential product or order information behind hover. Verify the approved wordmark/monogram at actual mobile sizes during high-fidelity/implementation review.

## Interaction states and accessibility

| State | Required behavior |
|---|---|
| Loading | Reserve layout space; show meaningful status; avoid layout shift and endless spinner |
| Empty | Explain zero search/cart/order results and offer a clear next action |
| Error | State the failed action, keep user input where safe, offer retry; conceal internal details and other orders |
| Success | Confirm add/save/order once with persistent, readable feedback and unique reference where relevant |
| Disabled/unavailable | Explain why action cannot run; never use disabled styling as the only explanation |
| Validation/conflict | Label exact field or changed value; preserve entries; focus error summary then fields; refresh cart/stock/price before final order |

Use semantic headings/landmarks, labeled controls, keyboard-operable navigation/dialogs, visible focus, correct focus return, screen-reader status announcements without repetition, and logical tab order. Images need meaningful alt text; purely atmospheric imagery is decorative. Motion is restrained and functional, never required to understand state; honor reduced-motion preference and avoid autoplay. Test screen reader, keyboard, touch, 320px and 200% zoom during later QA. These are requirements, not claimed test results.

## Twelve-product demo image brief

Create **one coherent master image per approved fragrance**, with the same bottle silhouette, approved label/wordmark, perspective family, and lighting logic. Vary controlled liquid tone/backdrop/material cues by the [catalogue](../../data/catalogue/signature-collection.json), without changing approved names, notes, or collection. Curated AI-generated images are fictional demonstration assets; the rejected Nocturne 3D render and SVG concept masters are references, not final storefront photography. Image generation awaits separate authorization.

Each product needs a portrait **4:5** product hero with safe margins for mobile; derive a **1:1** listing crop from its approved master. Homepage/collection compositions may reuse these 12 images; a wide **16:9** hero is optional only if crop quality holds. Supply responsive source sizes/formats when implementation is authorized, without embedding text in the image. Keep labels legible in the source, but let UI text carry essential product facts. Alt text template: “NOIRÉ [product name] fictional fragrance bottle, [distinguishing visible appearance]”; decorative duplicate crops use empty alt. Record generator/source, prompt or art-direction brief, date, rights/usage terms, edits, and approval per asset; review for lettering errors, brand consistency, artifacts, bias, and false physical claims. Place “Fictional brand and products — demonstration only” near commerce entry and checkout/confirmation, not only in the footer.

## Decisions before high-fidelity or engineering

Approve fictional price/stock fixtures, variant policy (none are defined in the B02 catalogue), flat shipping amount and any region limits; decide exact minimum synthetic checkout fields and retention/reset behavior; define permitted order states/cancellation semantics; supply approved contact/policy copy and social links or hide them; approve the image brief and later generated assets. Validate mobile identity/favicons, actual UI contrast, fonts and crops on rendered screens. Architecture, persistence mechanism, and implementation tests belong to A01/E/Q after this UX gate.
