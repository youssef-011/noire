# NOIRÉ identity concepts — B01

**Status:** Exploration for review. No concept, logo, font, or palette is approved.  
**Scope:** Three original identity directions for the fictional NOIRÉ — Maison de Parfum. The brand line remains “An invisible signature.” Trademark and domain availability are unverified.

The concept marks are native, editable SVG. Lettering uses live SVG text with local system font stacks; it is a **provisional preview**, not final custom lettering. Cormorant Garamond and Manrope are proposed only; neither is embedded or downloaded. Monograms use native SVG paths/lines. No external logos, imagery, fonts, scripts, or network resources are used.

## A — The Editorial Maison

- **Rationale:** A composed European editorial voice: literary serif lettering, deliberate whitespace, and a quiet descriptor. It reads as established through proportion and restraint, not borrowed heritage cues.
- **Primary wordmark:** `NOIRÉ` in a refined, high-contrast serif; wide tracking and a clearly separated acute accent.
- **Secondary wordmark:** Centered two-line lockup, wordmark above widely tracked `MAISON DE PARFUM`.
- **Original N monogram:** Serif-inspired N built from two upright stems and a fine diagonal, with a short hairline notch suggesting an editorial cut. Not a font glyph or reference mark.
- **Typography hierarchy:** Provisional display serif for wordmark and editorial titles; neutral sans for descriptor, product details, and eventual commerce UI. The preview uses system serif/sans fallbacks.
- **Spacing / proportion:** Airy wordmark (tracking about 0.22em); secondary descriptor at about 0.24em; monogram near square with open counters.
- **Color / contrast:** Midnight Noir or Charcoal lettering on Ivory for light use; Ivory on Midnight Noir for dark use. Walnut can carry text on Ivory. Antique Bronze is a decorative accent only on Ivory.
- **Light / dark:** Ivory ground is the primary paper-like application; inverse Ivory lettering on Midnight Noir is the evening application.
- **Packaging suitability:** Conceptually suitable for restrained, flat label printing and blind/debossed monogram exploration; no packaging has been designed or production-tested.
- **Small scale / favicon:** The N can reduce to a simple, boldened stem/diagonal mark. Hairline cut may disappear below display sizes; simplify after size testing.
- **Potential weaknesses:** High-contrast serif details and generous tracking can lose legibility at small sizes; could feel conventionally “heritage” if the descriptor or material treatment becomes ornamental.

## B — The Midnight Signature

- **Rationale:** A more intimate and cinematic direction. A compact wordmark sits like a private inscription against dark ground, while one measured diagonal interrupts the monogram.
- **Primary wordmark:** Tightly composed serif `NOIRÉ`, medium-wide tracking (about 0.14em), with the É accent treated as a crisp independent stroke.
- **Secondary wordmark:** Horizontal lockup: compact wordmark followed by a fine rule and small tracked `MAISON DE PARFUM`.
- **Original N monogram:** Upright N with a deliberately offset diagonal that extends a little beyond the right stem, like a single ink stroke. Geometric, not cursive.
- **Typography hierarchy:** Characterful serif for display and mark; practical sans for supporting copy and interface. The preview uses system fallbacks, not selected or embedded typefaces.
- **Spacing / proportion:** Tighter wordmark than A; compact horizontal secondary lockup; monogram is tall and narrow with one controlled extension.
- **Color / contrast:** Midnight Noir ground with Ivory lettering; Antique Bronze may appear on Midnight Noir for non-text detail. Use Charcoal on Ivory for light use. Bronze on Ivory and Walnut/Olive on Midnight are not readable text pairings.
- **Light / dark:** Midnight Noir is the lead presentation; Ivory reverses the same structure. No glow, gradients, or texture effects.
- **Packaging suitability:** Conceptually suits a single-color dark label or foil-like accent study; no foil, substrate, or production effect is claimed.
- **Small scale / favicon:** Offset diagonal gives a recognizable silhouette, but its extension and acute accent need optical simplification at favicon scale.
- **Potential weaknesses:** Dark-first use can feel severe and reduce flexibility in bright contexts; the extended diagonal risks reading as a flourish if enlarged or repeated decoratively.

## C — The Contemporary Atelier

- **Rationale:** Contemporary classicism expressed through architectural alignment, measured spacing, and a rational sans-led mark. It is the most system-oriented and least nostalgic option.
- **Primary wordmark:** Upright sans `NOIRÉ`, moderate tracking (about 0.12em), with precise, open counters and a clean acute accent.
- **Secondary wordmark:** Left-aligned two-line lockup with `NOIRÉ` above compact `MAISON / DE PARFUM` on a narrow grid.
- **Original N monogram:** A square, open-grid N assembled from two verticals and a diagonal with a deliberate gap at one join. The negative space is the distinguishing feature.
- **Typography hierarchy:** Neutral sans for display and commerce information; optional restrained serif for occasional editorial titles, pending font and legibility review. Preview uses system sans/serif fallbacks.
- **Spacing / proportion:** Even, moderate wordmark spacing; monogram sits on a compact square; descriptor alignment follows the left edge, not a centered seal.
- **Color / contrast:** Charcoal or Midnight Noir on Ivory; Ivory on Charcoal or Midnight Noir. Muted Olive is suitable for non-text detail on Ivory, not text on Midnight Noir. Bronze remains a secondary accent.
- **Light / dark:** Ivory/Charcoal is the calm default; Midnight Noir with Ivory reverses the grid without changing geometry.
- **Packaging suitability:** Conceptually fits precise typographic labels and small production marks; material and print behavior remain untested.
- **Small scale / favicon:** Square construction gives the clearest reduction; the gap may close in low-resolution rendering and needs size-specific adjustment.
- **Potential weaknesses:** Sans-led construction may feel less sensorial or distinctive than the brief’s intimate fragrance character; the grid can become institutional if applied rigidly.

## Contrast check (local calculation)

Ratios below use the proposed sRGB hex colors and the WCAG relative-luminance contrast formula, calculated locally. No contrast tool or third-party code was run.

| Foreground / background | Ratio | Normal text target 4.5:1 | Use in this exploration |
|---|---:|---|---|
| Midnight Noir / Ivory | 14.48:1 | Pass | Text and marks |
| Charcoal / Ivory | 12.77:1 | Pass | Text and marks |
| Walnut / Ivory | 6.87:1 | Pass | Supporting text |
| Muted Olive / Ivory | 6.67:1 | Pass | Supporting text; still verify actual type/weight |
| Antique Bronze / Ivory | 1.95:1 | Fail | Decorative accent only; not text or meaningful UI boundaries |
| Ivory / Midnight Noir | 14.48:1 | Pass | Text and marks |
| Ivory / Charcoal | 12.77:1 | Pass | Text and marks |
| Antique Bronze / Midnight Noir | 7.44:1 | Pass | Numerically suitable for text; reserved here as a restrained accent |
| Antique Bronze / Charcoal | 6.56:1 | Pass | Numerically suitable for text; reserved here as a restrained accent |
| Walnut / Midnight Noir | 2.11:1 | Fail | Decorative only |
| Muted Olive / Midnight Noir | 2.17:1 | Fail | Decorative only |

These color-only calculations do not validate actual font rendering, weights, image overlays, focus states, component boundaries, or full WCAG conformance. Decorative logotypes have a distinct standard treatment; if a mark is used as functional UI text or control content, evaluate it in that role. For interface text, use the passing pairings and test all states; color must not be the only carrier of meaning.

## Review limits and decisions

- HTML is a source-reviewed, self-contained design-review artifact. No browser rendering, visual inspection, favicon rasterization, packaging test, or device check was performed.
- Choose whether any direction merits refinement; then separately approve final lettering, font licensing/availability, production palette and contrast states, responsive usage, and brand guidelines.
- No final identity is selected. No packaging, application, stack, trademark, or domain decision is made.
