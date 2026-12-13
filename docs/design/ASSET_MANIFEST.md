# NOIRÉ · Django photography handoff

Put any subset of the 15 originals directly in `D:\NOIRE\incoming`. Use the exact lowercase names below. Supply upright sRGB JPEG files, up to 16 MiB each, without EXIF rotation. Keep unrelated files out of the folder. Retain your masters and usage permissions separately.

## Import from PowerShell

```powershell
Set-Location "$HOME\Projects\NOIRE"
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
$inbox = 'D:\NOIRE\incoming'
& $python -m storefront.import_photos $inbox --check
if ($LASTEXITCODE -eq 0) {
    & $python -m storefront.import_photos $inbox
}
```

Check mode decodes and resizes privately. The second command publishes validated derivatives locally. Refresh the page, then move imported originals out of the inbox. For an intentional replacement, put only the files to change in the inbox and run `& $python -m storefront.import_photos $inbox --replace`. Existing slots otherwise stay protected. No database, login or server restart is required.

## Fragrances · 1600 × 2000 px · 4:5

Keep the full cap, label and base within the central 76% of the height. The default square Shop crop removes 200 px at both top and bottom. Use consistent bottle scale, glass, label and soft studio lighting. The owner approves NOIRÉ lettering on the physical label only. No added text or graphics.

| Input file | Fragrance | Visual cue for the image description |
|---|---|---|
| `nocturne-4x5.jpg` | Nocturne | Amber glass, black cap and ivory label on dark stone |
| `obsidian-4x5.jpg` | Obsidian | Smoked glass and dark stone |
| `rouge-minuit-4x5.jpg` | Rouge Minuit | Muted garnet accent |
| `cafe-noir-4x5.jpg` | Café Noir | Warm umber and side light |
| `santal-prive-4x5.jpg` | Santal Privé | Ivory and muted olive |
| `ambre-eternel-4x5.jpg` | Ambre Éternel | Soft amber light and restrained bronze |
| `cuir-noble-4x5.jpg` | Cuir Noble | Smoked taupe and tactile shadow |
| `encens-4x5.jpg` | Encens | Dark resin tones |
| `laube-4x5.jpg` | L’Aube | Soft morning light |
| `bois-secret-4x5.jpg` | Bois Secret | Muted green and textured shade |
| `velours-4x5.jpg` | Velours | Violet-grey fabric |
| `riviera-4x5.jpg` | Riviera | Mineral blue-grey and clear daylight |

### Nocturne · V01.2

The owner supplied and approved the AI-generated master for the fictional demonstration. The original `nocturne.png.png` (1122 × 1402) includes OpenAI / ChatGPT generation metadata. Its SHA-256 is `ddf52ec5c4ed8382734f4094af4f9a03f9908aaf862a01bb5e55660b48918405`. The PNG remains intact outside the import folder. This approval covers the source image only. Public redistribution rights remain unverified.

The source had no embedded color profile. The local conversion treated it as sRGB, scaled it uniformly and trimmed one right-edge pixel after rounding. The resulting upright JPEG has an embedded sRGB profile. Product Details uses the full 1600 × 2000 portrait. Nocturne’s 1600 px Shop square starts 88 px from the top to leave space around the cap and base. Both placements await owner review.

## Homepage campaigns · 1800 × 2250 px · 4:5

Each chapter shows its four concepts. The existing tiles crop from the center. Keep the identifying detail in the middle horizontal band and the lower left quiet for live text. Check wide and phone crops.

| Input file | Composition |
|---|---|
| `after-dark-4x5.jpg` | Asymmetric still life in low, warm light |
| `private-rituals-4x5.jpg` | Quiet still life with textured ivory |
| `between-light-and-silence-4x5.jpg` | Still life in soft daylight and shade |

## Output and review

The [asset registry](../../storefront/photography.py) maps slugs to filenames, renditions and alt text. Confirm that each description matches the supplied image. Check spelling, provenance, rights, fictional disclosure and crops before approval. The importer checks files and dimensions only.

| Django static directory | JPEG derivatives |
|---|---|
| `static/catalogue/products/<slug>/` | `shop-{320,640,1200}.jpg` square and `detail-{480,960,1600}.jpg` at 4:5 |
| `static/catalogue/collections/<slug>/` | `chapter-{480,960,1800}.jpg` at 4:5 |

Numbers are widths in pixels. Each folder includes an integrity index. Move the entire slug folder outside `static/` to withdraw a slot and restore its fallback. Derivatives stay outside Git.

The approved decorative 2400 × 1350 (16:9) hero remains at `docs/design/prototype/images/home/noire-home-hero-16x9.jpg`, with the bottle on the right and clear space on the left. This importer never writes to that file or to Studio overrides.
