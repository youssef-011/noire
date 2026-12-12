# Project-local font assets

**Status:** No font files are present yet. Nothing has been downloaded or installed. The review HTML and live-text SVGs explicitly identify their fallback previews; do not use them as final lettering until the fonts load and are reviewed.

## Approved, pinned files

| Family | Exact file | Version and source revision | License notice |
|---|---|---|---|
| Cormorant Garamond | `CormorantGaramond[wght].ttf` | v4.002, official `CatharsisFonts/Cormorant` tag `v4.002`, commit `b149467f785bc38e5417b68faa2d32bac8d7db5f`; file path `fonts/variable/CormorantGaramond[wght].ttf` | `Cormorant-OFL.txt` from the same pinned commit |
| Manrope | `Manrope[wght].ttf` | v4.504, official Google Fonts import commit `8f9a401dbb3793e0d1264b15d96aa253f05280f5`; file path `ofl/manrope/Manrope[wght].ttf`. Its metadata records source commit `6f81ebecdf65e4463b798cc07b16a4f8d5216917`. | `Manrope-OFL.txt` from the same pinned Google Fonts commit |

Both font packages specify SIL Open Font License 1.1. Keep the paired notices beside any redistributed font files. The license permits use and embedding subject to its terms; it does not grant trademark rights. The selected Cormorant file is a variable font (weight axis 300–700); the Manrope variable file covers weights 200–800.

## Manual PowerShell acquisition

Use this only if automatic network access remains unavailable and you choose to acquire the approved files. It downloads four files from pinned official raw GitHub revisions into this project folder; it does not install fonts system-wide or execute scripts.

```powershell
$NoireRoot = (Get-Location).Path # Run from the NOIRE project root
$NoireFontDir = Join-Path $NoireRoot 'assets\brand\fonts'
New-Item -ItemType Directory -Force -Path $NoireFontDir | Out-Null
$NoireDownloads = @(
    @{ Name = 'CormorantGaramond[wght].ttf'; Uri = 'https://raw.githubusercontent.com/CatharsisFonts/Cormorant/b149467f785bc38e5417b68faa2d32bac8d7db5f/fonts/variable/CormorantGaramond%5Bwght%5D.ttf' },
    @{ Name = 'Cormorant-OFL.txt'; Uri = 'https://raw.githubusercontent.com/CatharsisFonts/Cormorant/b149467f785bc38e5417b68faa2d32bac8d7db5f/OFL.txt' },
    @{ Name = 'Manrope[wght].ttf'; Uri = 'https://raw.githubusercontent.com/google/fonts/8f9a401dbb3793e0d1264b15d96aa253f05280f5/ofl/manrope/Manrope%5Bwght%5D.ttf' },
    @{ Name = 'Manrope-OFL.txt'; Uri = 'https://raw.githubusercontent.com/google/fonts/8f9a401dbb3793e0d1264b15d96aa253f05280f5/ofl/manrope/OFL.txt' }
)
foreach ($NoireItem in $NoireDownloads) {
    Invoke-WebRequest -Uri $NoireItem.Uri -OutFile (Join-Path $NoireFontDir $NoireItem.Name) -ErrorAction Stop
}
Get-ChildItem -LiteralPath $NoireFontDir -File | Get-FileHash -Algorithm SHA256
Select-String -Path (Join-Path $NoireFontDir 'Cormorant-OFL.txt'), (Join-Path $NoireFontDir 'Manrope-OFL.txt') -Pattern 'SIL Open Font License, Version 1.1'
```

After manual acquisition, record the local SHA-256 values and verify both license headers. The URLs are pinned to immutable source revisions. Then request font-loaded visual review before approving wordmark spacing or requesting outlined variants. Do not use system installation. No SVG outlining tool is approved or run in this phase.
