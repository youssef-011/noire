# NOIRÉ · Django photography handoff

The validated importer accepts any subset of the 15 registered upright sRGB JPEG masters, up to 16 MiB each. Keep unrelated files out of its input folder. Product and campaign masters have different dimensions, as listed below. Retain the original PNGs and usage permissions separately.

## Import from PowerShell

```powershell
Set-Location "$HOME\Projects\NOIRE"
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
$inbox = 'D:\NOIRE\dev\v013-inbox'
& $python -m storefront.import_photos $inbox --check
if ($LASTEXITCODE -eq 0) {
    & $python -m storefront.import_photos $inbox
}
```

Check mode decodes and resizes privately. The second command publishes validated derivatives locally. Refresh the page. Preserve the source PNGs and normalized JPEG masters outside the importer inbox. For an intentional replacement, put only the files to change in the inbox and run `& $python -m storefront.import_photos $inbox --replace`. Existing slots otherwise stay protected. No database, login or server restart is required.

## Fragrances · 1600 × 2000 px · 4:5

Keep the full cap, label and base within the central 76% of the height. The default square Shop crop removes 200 px at both top and bottom. Use consistent bottle scale, glass, label and soft studio lighting. The owner approves NOIRÉ lettering on the physical label only. No added text or graphics.

| Input file | Fragrance | Visual cue for the image description |
|---|---|---|
| `nocturne-4x5.jpg` | Nocturne | Amber glass, black cap and ivory label on dark stone |
| `obsidian-4x5.jpg` | Obsidian | Smoked glass and dark stone |
| `rouge-minuit-4x5.jpg` | Rouge Minuit | Muted garnet accent |
| `cafe-noir-4x5.jpg` | Café Noir | Warm umber and side light |
| `santal-prive-4x5.jpg` | Santal Privé | Warm amber light and textured wood |
| `ambre-eternel-4x5.jpg` | Ambre Éternel | Soft amber light and restrained bronze |
| `cuir-noble-4x5.jpg` | Cuir Noble | Smoked taupe and tactile shadow |
| `encens-4x5.jpg` | Encens | Dark resin tones |
| `laube-4x5.jpg` | L’Aube | Soft morning light |
| `bois-secret-4x5.jpg` | Bois Secret | Muted green and textured shade |
| `velours-4x5.jpg` | Velours | Burgundy fabric |
| `riviera-4x5.jpg` | Riviera | Mineral blue-grey and clear daylight |

### Nocturne · V01.2

The owner supplied and approved the AI-generated master for the fictional demonstration. The original `nocturne.png.png` (1122 × 1402) includes OpenAI / ChatGPT generation metadata. Its SHA-256 is `ddf52ec5c4ed8382734f4094af4f9a03f9908aaf862a01bb5e55660b48918405`. The PNG remains intact outside the import folder. This approval covers the source image only. Public redistribution rights remain unverified.

The source had no embedded color profile. The local conversion treated it as sRGB, scaled it uniformly and trimmed one right-edge pixel after rounding. The resulting upright JPEG has an embedded sRGB profile. Product Details uses the full 1600 × 2000 portrait. Nocturne’s 1600 px Shop square starts 88 px from the top to leave space around the cap and base. Both Nocturne placements were approved in V01.2 and remain unchanged in V01.3.

## Homepage campaigns · 1800 × 1013 px · landscape

The three owner-supplied sources are landscape still lifes. Their full horizontal composition is retained in 1800 × 1013 JPEG masters; only fractional edge pixels are trimmed to reach a common ratio. The chapter tile uses a matching 16:9 layout, with 480, 960 and 1800 px derivatives. Check that overlaid text remains legible without obscuring the bottles.

| Input file | Composition |
|---|---|
| `after-dark-16x9.jpg` | Asymmetric still life in low, warm light |
| `private-rituals-16x9.jpg` | Quiet still life in warm shadow |
| `between-light-and-silence-16x9.jpg` | Still life in soft daylight and shade |

## Output and review

The [asset registry](../../storefront/photography.py) maps slugs to filenames, renditions and alt text. Confirm that each description matches the supplied image. Check spelling, provenance, rights, fictional disclosure and crops before approval. The importer checks files and dimensions only.

| Django static directory | JPEG derivatives |
|---|---|
| `static/catalogue/products/<slug>/` | `shop-{320,640,1200}.jpg` square and `detail-{480,960,1600}.jpg` at 4:5 |
| `static/catalogue/collections/<slug>/` | `chapter-{480,960,1800}.jpg` at approximately 16:9 |

Numbers are widths in pixels. Each folder includes an integrity index. Move the entire slug folder outside `static/` to withdraw a slot and restore its fallback. C04 permits only the reviewed derivative inventory in Git; original masters remain local.

The approved decorative 2400 × 1350 (16:9) hero remains at `docs/design/prototype/images/home/noire-home-hero-16x9.jpg`, with the bottle on the right and clear space on the left. This importer never writes to that file or to Studio overrides.

## V01.3 source provenance and visual review

The owner supplied these 14 AI-generated PNGs for fictional demonstration use. They were found in `C:\Users\yousi\Projects\NOIRE\incoming` on 2026-12-13; the requested `D:\NOIRE\incoming` was empty. The original PNGs remain untouched there. Normalized JPEG masters are stored in `D:\NOIRE\production\photography`, and the importer read only the JPEG copies in `D:\NOIRE\dev\v013-inbox`. These locations are local and excluded from Git. The existing Nocturne source and master were not replaced. No external download or paid service was used.

The PNGs carried no embedded ICC profile. Conversion assumed sRGB, embedded an sRGB ICC profile, uniformly scaled each image with a centered subpixel edge trim, and did not retouch labels, bottles or backgrounds. Source and master SHA-256 hashes identify the exact reviewed files.

| Original PNG | SHA-256 | JPEG master | SHA-256 |
|---|---|---|---|
| `obsidian.png` | `c0822e50e0674258a0f32e12ae55eacd670b6dcefad52e0fa4dd9564688fd007` | `obsidian-4x5.jpg` | `d2a001e3892db410d90a46e49f3d08009f4bb05a0728dde3340c37a0183fdfc8` |
| `rouge-minuit.png` | `a7570ba458e3b0211e5aa6097b5151dc90dc167ec0eec2717bf90017d5dc6806` | `rouge-minuit-4x5.jpg` | `b3b1ee9df1fe3a0961414213e222df1dd8c599bb6a90bd1ee8767508fc0c930f` |
| `cafe-noir.png` | `27c8f04921406753d0997d989d8fce2d5ce0ff63dfae6c8c37414973164990b9` | `cafe-noir-4x5.jpg` | `01e359b339a9f67e7df2427c2610fa48d09faf01426641112e931dfd551c9344` |
| `santal-prive.png` | `53c0eda3b3669ddec89c3af57801bb0ce8d5eda1039b1e5778b45b8005622ef3` | `santal-prive-4x5.jpg` | `f3bb6a7d16f253dbf3413854fa9e20ae60b08af779b388a7e7f1d2a2ad81cf58` |
| `ambre-eternel.png` | `56b60476d845d27c67a7573884d210d969c7a87f8867e01dd894b03149cfb8be` | `ambre-eternel-4x5.jpg` | `56ffe17545f31dd1d9aefa28267668b3661c1f67860b153cc3c99739504e83cb` |
| `cuir-noble.png` | `a3277bd3b210f48cba499391b6223c4ef55b5c6c1ba9289155e86f324221b232` | `cuir-noble-4x5.jpg` | `1a4b7a74f986612bbed63242fc20b77644ac1160b23a19f5a2e8e010761878cb` |
| `encens.png` | `f1a62aee363872afcb54eb641d7573b9b0d0a8fe0d911cedd3a661169d0f4d0e` | `encens-4x5.jpg` | `a523e0ff109065bbff1f83f8c988313a95b8e2b954242d2c5da4e059893accd2` |
| `laube.png` | `fdd16a1c03294118e703f90440f126a161f7c40eed434cea9ac1b5fb61740208` | `laube-4x5.jpg` | `1ee47a45e8a2f3ef64de686bc46d381042b0b7a664b1da6cdbb4dae479a694d5` |
| `bois-secret.png` | `505ad49cdc2385a7e678ec06dabbf99d8434512b54ec1344c86a0b5d100ea684` | `bois-secret-4x5.jpg` | `2bf86ad49dc3545e7b3363a7d494a65cf2eb438c79d19f83e1719a4b43e002b9` |
| `velours.png` | `3287a38692ac172ace3b05d3c209a3fdd531030ee450c8a66128eec6d33795de` | `velours-4x5.jpg` | `2db1f1506af5f465794194cf1f52d99618879c58ea896307d4e927416de06c1e` |
| `riviera.png` | `37b831cc27e39a632093df53d9a425175403cafeb69b0ae42de233ec4b07ba8d` | `riviera-4x5.jpg` | `40c51fcfbba68cbddac4a295821e7693188ff5bcdc5ae4be1b9d1d556491c6e1` |
| `after-dark.png` | `ee969fed195161aaaa1b742798907f5faba974c750a4a5b2404002d6bbf59937` | `after-dark-16x9.jpg` | `d134820b728aa0956fe8e7d47f7d48f1dc4611e5f48971e08d1b16bdcd7182f2` |
| `private-rituals.png` | `bedc5520270ef58badbf1dea49393089cfe4ae08a6fd4fb613f029a0435de002` | `private-rituals-16x9.jpg` | `fa995a5f8138d2c16754d4fae120a5abae961a29ce017d839d10750378d2dbe6` |
| `between-light-and-silence.png` | `974a8ff9c8449e292071184ff125d9866042e434a076232f9cdfc1c8c6f03e55` | `between-light-and-silence-16x9.jpg` | `3fe18c73e2fdf5f35153b5e93ac7cc212773b24d850aacd13db10ae8deebcb39` |

C04 authorizes repository publication of the inventoried imagery on owner attestations; third-party rights have not been independently verified. Source artwork may contain AI-generated lettering inaccuracies; do not treat microtext on bottles as verified product information. Detailed visual findings remain in PLAN.md for owner review.

## Historical homepage hero — C02.3 attestation

Path: docs/design/prototype/images/home/noire-home-hero-16x9.jpg. JPEG SHA-256: be39625ca5f5d9cf5a9e781ed809a11a9b8539a4e86314caec4babcdab595716. Introduced in a90d909; removed from the candidate tree in b20f83b, preserved locally and in history.

The owner attests to ChatGPT Business generation from text only, without uploaded reference images, and a personal visual review finding no apparent third-party similarities. Generation metadata was not independently verified. The owner confirms they are the contracting ChatGPT Business Customer and authorizes public publication. The historical hero publication gate is resolved on that attestation basis; this is not verified generation metadata or a guarantee of third-party rights. See the [publication audit](../portfolio/C02_PUBLICATION_AUDIT.md) for the applicable agreement and current decision. This attestation applies only to the historical hero; it does not clear other photography or screenshot derivatives.

## C04 publication authorization — 2026-12-14

The owner confirms personally generating all twelve product images and three collection campaigns using ChatGPT Business, as the contracting Customer, from text prompts only and without uploaded references. They explicitly authorize the complete visual portfolio publication, including screenshots and walkthrough derivatives. The earlier hero attestation remains applicable. This is owner-attested provenance, not independently verified generation metadata or legal clearance. No private account identifiers are recorded.

The [C04 record](../portfolio/C04_PUBLICATION.md) and [exact media inventory](../portfolio/C04_MEDIA_INVENTORY.json) define the publication scope. The original 2400 × 1350 hero is restored to the candidate tree unchanged; 81 existing optimized JPEG derivatives cover all 15 catalogue slots. Local PNG/JPEG masters, operational uploads and databases remain excluded. AI-generated bottle text is illustrative, not verified product information. No blanket asset or software license is granted.
