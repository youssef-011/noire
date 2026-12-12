# NOIRÉ — B01.1 Identity Refinement

**Working direction:** The Midnight Maison (internal working name only).  
**Status:** Three refinements for visual review. Identity is not approved; no final wordmark, monogram, palette, font, packaging, or brand guidelines are selected.

These studies combine Concept A's editorial serif poise and Concept B's private, cinematic tone. Each SVG is original and editable. Wordmark text uses local system serif fallbacks (`Georgia`, `Palatino Linotype`, or `Book Antiqua`); appearance is a **provisional system-font preview**. The named fonts were not locally installed, embedded, or visually validated. No external images or scripts are used.

## Three wordmark refinements

### I — The Private Inscription

High-contrast, open capitals with controlled tracking and a measured gap before É. Its secondary lockup sets the descriptor below, centered and quiet. Best first read at editorial display size; carefully rebalance tracking for smaller wordmarks.

### II — The Close Reading

A more intimate, narrower wordmark with restrained tracking and a tucked descriptor. The É accent sits optically close to the cap rather than floating as an ornament. Compactness makes this the strongest candidate for narrow labels, subject to font rendering tests.

### III — The Night Register

A two-part wordmark with a slight pause between `NOI` and `RÉ`, paired with a fine registration rule. The visual pause is a deliberate editorial cadence rather than a claim of a ligature. It is the most distinctive composition but risks making the name feel segmented.

All three use the exact spelling `NOIRÉ`; the acute accent is part of the E glyph. The SVGs remain live text for editability and are not outlined custom lettering. Tracking and spacing shown are starting studies, not final kerning values.

## Three N monogram alternatives

1. **The Incised Stem** — bracketed, tapering uprights and a curved diagonal with an offset incision. The cut is the recognition cue; it must survive reduction.
2. **The Folded Stroke** — one ribbon-like, slightly turning diagonal caught between unequal serifed stems. More intimate and gestural while remaining a capital N, not script.
3. **The Interrupted Register** — a double-cut diagonal and asymmetric terminals create a deliberate central pause. Most graphic and contemporary; watch that the gaps do not close at small sizes.

These are distinct hand-drawn SVG constructions rather than typeface initials or borrowed marks. Their tests show the native geometry at 16, 24, 32, and 48 CSS pixels. They have not been raster-inspected at physical device pixel ratios; the 16 px versions are structural previews only.

## Typography evaluation

| Role | Typeface and exact source/version reference | License | Assessment |
|---|---|---|---|
| Display / wordmark candidate | Cormorant Garamond, Christian Thalmann. Upstream project [CatharsisFonts/Cormorant](https://github.com/CatharsisFonts/Cormorant); latest upstream release observed: **v4.002**. Google Fonts metadata tracks its v4.001 variable-font onboarding and records the upstream source. | SIL Open Font License 1.1 (OFL); retain license/copyright notices when redistributing font files. | Strong editorial character and suitable display contrast; fine hairlines may weaken in small labels/UI. Check uppercase proportions, the É, spacing, and weight before selection. |
| Supporting text / UI candidate | Manrope, Mikhail Sharanda. Official Google Fonts family source [googlefonts/manrope](https://github.com/googlefonts/manrope); **v4.504** is the version identified in the Google Fonts update record. The current family metadata pins source commit `6f81ebecdf65e4463b798cc07b16a4f8d5216917`. | SIL Open Font License 1.1 (OFL); retain license/copyright notices when redistributing font files. | Clear, broad-weight sans for supporting content and commerce UI. Its geometric voice may feel cool beside the intimate serif, so keep it supporting rather than letting it dominate. |

Official metadata checked read-only: [Cormorant upstream releases](https://github.com/CatharsisFonts/Cormorant/releases), [Cormorant README and license](https://github.com/CatharsisFonts/Cormorant/blob/master/README.md), [Google Fonts Cormorant Garamond metadata](https://github.com/google/fonts/blob/main/ofl/cormorantgaramond/METADATA.pb), [Manrope Google Fonts metadata](https://github.com/google/fonts/blob/main/ofl/manrope/METADATA.pb), and [Manrope OFL text](https://github.com/google/fonts/blob/main/ofl/manrope/OFL.txt). No font files were downloaded or installed. Confirm selected file/version and license notice against the exact font package before any future redistribution. These licenses do not by themselves clear the NOIRÉ name or marks.

**No final typography validation:** no Cormorant Garamond or Manrope files are available locally. Every shown wordmark is a system-font preview. Typeface choice remains open.

## Applications and contrast

The HTML compares light, dark, and single-ink wordmark/monogram uses. Label and carton studies are flat, editable SVG illustrations showing placement only; they are not engineered packaging, a finished product render, or a manufacturing specification. No material, volume, price, formula, origin, or performance claim is represented.

Local sRGB luminance calculations using the WCAG contrast formula:

| Pair | Ratio | Treatment |
|---|---:|---|
| Midnight Noir `#10191C` / Ivory `#EDE7DB` | 14.48:1 | Passes 4.5:1 text reference |
| Charcoal `#24231F` / Ivory `#EDE7DB` | 12.77:1 | Passes 4.5:1 text reference |
| Antique Bronze `#B6A58E` / Ivory `#EDE7DB` | 1.95:1 | Decorative only; not text or meaningful UI marks |
| Antique Bronze `#B6A58E` / Midnight Noir `#10191C` | 7.44:1 | Numeric pass; accent use in studies |

Ratios do not validate font weight, image compositing, small-scale visibility, focus states, or full accessibility. Functional interface text needs its own state-by-state check; brand-mark exemptions do not apply when a mark functions as UI text or a control.

## Preview and limits

The local HTML is self-contained and uses inline SVG/CSS with no external fonts, image assets, scripts, or network references. Layouts are generated previews from source; no browser render, screenshot, in-browser accessibility audit, or visual inspection is claimed. SVG XML, file encoding, internal references, and contrast arithmetic are checked locally.

Review all three wordmark and monogram options. Decide whether one pairing should advance for font-loaded and size-specific visual review. Trademark and domain availability remain unverified. No B02 work is included.
