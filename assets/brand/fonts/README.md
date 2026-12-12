# Project-local font assets

**Status:** Both approved font binaries and their OFL notices are present locally and excluded from Git. All four files match pinned official source bytes by SHA-256. Cormorant upstream release/tag is v4.002 and embedded name-table Version is 4.001; Manrope is v4.504. Owner-approved font-loaded desktop previews are recorded in the QA document. Mobile and production asset review remain open.

## Approved, pinned files

| Family | Exact file | Version and source revision | License notice |
|---|---|---|---|
| Cormorant Garamond | CormorantGaramond[wght].ttf | Upstream release/tag v4.002, official commit b149467f785bc38e5417b68faa2d32bac8d7db5f; embedded Version 4.001; file path fonts/variable/CormorantGaramond[wght].ttf | Cormorant-OFL.txt from the same pinned commit |
| Manrope | `Manrope[wght].ttf` | v4.504, official Google Fonts import commit `8f9a401dbb3793e0d1264b15d96aa253f05280f5`; file path `ofl/manrope/Manrope[wght].ttf`. Its metadata records source commit `6f81ebecdf65e4463b798cc07b16a4f8d5216917`. | `Manrope-OFL.txt` from the same pinned Google Fonts commit |

Both font packages specify SIL Open Font License 1.1. Keep the paired notices beside any redistributed font files. The license permits use and embedding subject to its terms; it does not grant trademark rights. The selected Cormorant file is a variable font (weight axis 300–700); the Manrope variable file covers weights 200–800.

## Manual PowerShell acquisition

Manual acquisition commands (historical fallback): these fetch the four approved files from pinned official raw GitHub revisions into this project folder. They do not install fonts system-wide or execute scripts. Do not rerun when the files are already present.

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

## Local verification (2026-12-12)

| File | SHA-256 |
|---|---|
| CormorantGaramond[wght].ttf | 9737ba131f55e218632dd517f60e86d63d69c7c7ac31e8c182896d310c165d80 |
| Cormorant-OFL.txt | 60700d351cac4650c51f3f9db318d2a420f8b45052dba2715eb5fec41f0f6956 |
| Manrope[wght].ttf | d0639be45d0af36e798172419d7bd173c4bd4f29e2b76cbb69db1d11bf8b0a40 |
| Manrope-OFL.txt | e01b637272e0cbdfb240184dd98ea5cc671556d9894dae2668d92ab2c906787c |

Both TTFs have TrueType signature 0x00010000 and 20 in-range table records. Cormorant name metadata reports Version 4.001, with wght 300–700 (default 300); Manrope reports Version 4.504, with wght 200–800 (default 200). Both cmap tables contain U+00C9 É (glyph 52 in Cormorant; 36 in Manrope). Cormorant release/tag v4.002 and embedded Version 4.001 are separate labels; binary provenance is verified against the pinned v4.002 bytes.

Both OFL notices and pinned upstream counterparts state SIL Open Font License 1.1. The CSS paths in docs/brand/identity-review.html resolve to these local files and declare matching variable weight ranges. Font binaries and notices remain untracked.

The review returned HTTP 200 from http://127.0.0.1:8765/docs/brand/identity-review.html. The temporary loopback server was stopped. Browser navigation was denied by the browser approval gate; do not retry through another route. Owner-side review may run: py -3.14 -m http.server 8765 --bind 127.0.0.1 --directory C:\Users\yousi\Projects\NOIRE, then open the URL. No approved SVG outlining tool was available or run.
