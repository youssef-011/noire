# NOIRÉ — Nocturne Master 3D Study

**Status:** Technically functional but visually rejected proof of concept. The owner rejected the B03.3 renders for glass, liquid, label, typography, cap, and lighting quality. B03.3.1 recovery and further 3D production are suspended. Preserve this master, scripts, and renders; do not use the images as approved storefront assets. B03 remains open.

## Source of truth

The scene reads the Nocturne product ID, name, collection, notes, tagline, and Walnut treatment from the [Signature Collection catalogue](../../data/catalogue/signature-collection.json). The approved identity and bottle language follow [IDENTITY_SPEC.md](../brand/IDENTITY_SPEC.md), [PRODUCT_DESIGN_SYSTEM.md](../products/PRODUCT_DESIGN_SYSTEM.md), and [PACKAGING_SPEC.md](../brand/packaging/PACKAGING_SPEC.md). No catalogue, logo, palette, or packaging file was changed.

## Editable files

- Master scene: `D:\NOIRE\production\3d\source\products\nocturne\NOIRE-Nocturne-Master.blend`
- Front preview: `D:\NOIRE\production\3d\renders\preview\nocturne\nocturne-front.png`
- Three-quarter preview: `D:\NOIRE\production\3d\renders\preview\nocturne\nocturne-three-quarter.png`
- Label detail preview: `D:\NOIRE\production\3d\renders\preview\nocturne\nocturne-detail.png`
- Deterministic builder: [build_nocturne_master.py](../../scripts/3d/build_nocturne_master.py)
- Per-camera renderer: [render_nocturne_preview.py](../../scripts/3d/render_nocturne_preview.py)

The master opens in Blender 4.5.17 LTS and contains 20 scene objects, three cameras, separate bottle body, neck, liquid, cap, label, label rule, and editable text objects. Both font files are packed into the `.blend`; matching font files and OFL 1.1 notices are also retained at `D:\NOIRE\production\3d\fonts\`. No external image assets are used.

## Geometry and material study

Every coordinate below is a dimensionless modeling unit, not a physical dimension or capacity.

| Component | Conceptual geometry | Preliminary material |
|---|---|---|
| Glass body | 2.50 × 1.06 wide/deep; body from z 0.18–3.62; rounded rectangular profile. Internal cavity 2.22 × 0.74, with a 0.36-unit heavy base and about 0.14–0.16-unit side/front walls. | Clear glass shader, roughness 0.025, transmission 1.0, IOR 1.46; low smoked-walnut volume absorption. |
| Glass neck | Separate annular mesh; 0.70 outer diameter, 0.51 bore, z 3.62–3.96. | Shared glass material. |
| Nocturne liquid | Separate rounded volume, 2.12 × 0.64 footprint; vertical level set to 87% of the conceptual cavity height. No liquid volume is represented. | Catalogue tobacco amber `#8A6846`, transmission 0.90, roughness 0.09, IOR 1.36; subtle absorption. |
| Cap | Independent hollow cylinder; 0.88 outer / 0.75 inner diameter, matte profile, z 3.83–4.49. | Matte black `#101110`, roughness 0.72, metallic 0.035. |
| Label | Separate rounded ivory plaque, 2.06 × 1.32; adhered to the front face with a small intentional overlap. The Walnut accent sits at the left edge. | Ivory `#EDE7DB`, roughness 0.82, subtle procedural paper grain; Midnight Noir ink and catalogue Walnut accent. |

Glass/liquid and neck/cap intersections are checked using Blender BVH overlap tests. The body/neck assembly is welded in a temporary validation mesh and has zero boundary and non-manifold edges. Mesh faces, normals, polygon counts, fill ratio, label placement, and material assignments are checked by the builder. Liquid-to-cavity and cap-to-neck clearances are positive. Label-to-glass contact is intentional. Geometry totals remain low (the modeled mesh components are at most 514 polygons each). These are geometry checks, not a manufacturing simulation.

Material parameters are preliminary render controls only; they do not state a real glass grade, liquid composition, formula, concentration, or product property. Notes are stored as `Tobacco · Vanilla · Amber` from the catalogue; the label keeps the approved wordmark/house/name/tagline hierarchy.

## Typography limitation

The approved local variable TTF files were hash-checked against the existing font record, copied to D: with their matching OFL notices, and packed into the `.blend`. Blender 4.5.17 resolves their default variable instances as **Cormorant Garamond Light** and **Manrope ExtraLight** (the files' default axis values), rather than the intended 400-weight identity settings. No system-font fallback was used. The rendered lettering is therefore a font-family preview, not final typography validation; the owner should review its weight and label readability. The approved wordmark remains editable text and the official SVG masters remain untouched.

## Render settings and measurements

Cycles CPU, OpenImageDenoise, 8 threads, AgX, 768 × 768 px, 32 samples. Each render ran in a separate Blender process with a hard 600-second process timeout.

| View | Render time | Whole process | Peak working set | PNG size |
|---|---:|---:|---:|---:|
| Front | 32.73 s | 33.71 s | 716.1 MiB | 608,055 bytes |
| Three-quarter | 33.61 s | 34.70 s | 716.3 MiB | 617,843 bytes |
| Label detail | 61.90 s | 63.15 s | 715.6 MiB | 698,983 bytes |

All three completed below the 10-minute limit. The PNG headers and 768 × 768 dimensions were verified and images were opened for visual inspection. They are preliminary concept renders; the warm strip reflections and font weight still need owner direction. They are not final storefront photography.

## Rebuild commands

Run in PowerShell from the repository root. The Blender executable, preferences, temp files, staged fonts, `.blend`, and renders stay on D:. The environment variables are process-local.

```powershell
$env:TEMP = 'D:\NOIRE\production\3d\temp'
$env:TMP = $env:TEMP
$blender = 'D:\NOIRE\tools\blender\4.5.17\app\blender-4.5.17-windows-x64\blender.exe'
& $blender --background --factory-startup --python (Join-Path $PWD 'scripts\3d\build_nocturne_master.py')
& $blender --background 'D:\NOIRE\production\3d\source\products\nocturne\NOIRE-Nocturne-Master.blend' --python (Join-Path $PWD 'scripts\3d\render_nocturne_preview.py') -- front
```

Use `three_quarter` or `detail` as the final renderer argument for the other cameras. The current build was performed with a per-process 600-second monitor for each view.

## Storage and boundaries

At this task's start, the Blender and production tree used about 1.38 GiB, including the prior setup's retained download staging files. The measured B03.3 completion footprint is **936,091,179 bytes (0.872 GiB)**: Blender tools 932,000,179 bytes and 3D production workspace 4,091,000 bytes. Both downloaded ZIPs were absent at final measurement; the 880-byte official checksum manifest remains. The project repository stores only reproducible scripts, this specification, and phase status; `.blend`, fonts, renders, caches, and temporary logs remain outside Git on D:. No Blender binaries, renders, or caches were written to C:.

| Drive | Free before B03.3 | Free after B03.3 |
|---|---:|---:|
| C: | 8,338,423,808 bytes | 8,319,197,184 bytes |
| D: | 43,716,673,536 bytes | 44,263,407,616 bytes |

Viewport/OpenGL compatibility remains unverified. Windows 10 security support is unresolved. No additional fragrance, packaging production, GLB, application code, or B04 assets were created. Further Blender work is deferred by the owner's strategic scope correction; this rejected master is retained as a proof of concept.
