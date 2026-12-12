# NOIRÉ 3D Environment — B03.2

Status: setup and technical smoke test complete; B03 remains open. No product or packaging model has been started.

## Verified machine and installation

- HP ZBook 15 G3; Windows 10 Pro 22H2, build 19045.
- Intel Core i7-6700HQ (4 cores / 8 threads), 15.88 GB RAM.
- AMD FirePro W5170M (2 GB; driver 27.20.20904.1004) and Intel HD Graphics 530 (driver 31.0.101.2111).
- Blender 4.5.17 LTS, portable Windows x64 ZIP; executable: `D:\NOIRE\tools\blender\4.5.17\app\blender-4.5.17-windows-x64\blender.exe`.
- Selected because Blender's official 4.5 requirements include AMD GCN 1st generation+ and Intel Broadwell+; see [official requirements](https://www.blender.org/download/requirements/) and [4.5 LTS release notes](https://www.blender.org/releases/4-5/).
- Official archive: `https://download.blender.org/release/Blender4.5/blender-4.5.17-windows-x64.zip` (398,351,060 bytes).
- Official SHA-256 manifest: `https://download.blender.org/release/Blender4.5/blender-4.5.17.sha256`.
- Verified archive SHA-256: `282b9bfc14065d6341c0d70d83992f80bde09d99e0099bff260c94bbec93803d`.
- Extracted application footprint: 931,447,430 bytes. Portable configuration is confirmed at `...\portable\config`; portable scripts at `...\portable\scripts`.
- Blender and the production workspace are on D:. The D: smoke output is not tracked in Git. At the B03.2 measurement the two downloaded ZIPs remained because the execution approval layer rejected cleanup; a B03.3 recheck found both ZIPs removed and the 880-byte official checksum manifest retained in `D:\NOIRE\tools\blender\4.5.17\download\`. No C: download or Blender installation was used.

## Storage record

| Measurement | Before | After setup and smoke test |
|---|---:|---:|
| C: free | 8,375,201,792 bytes | 8,338,423,808 bytes |
| D: free | 45,210,329,088 bytes | 43,716,673,536 bytes |

Measured D: application directory: 931,447,430 bytes. Measured D: production workspace: 309,963 bytes, including the 304,284-byte PNG and small temporary logs. Current Blender-plus-production-plus-download-staging footprint is approximately 1.38 GiB, below the 6 GiB cap. The downloaded ZIPs have not yet been removed because the execution approval layer rejected the explicit file-removal command; their exact sizes are 398,351,060 bytes and 152,760,320 bytes. The 880-byte checksum manifest is retained.

## Runtime and smoke test

Headless startup passed and reported `4.5.17 LTS`. Blender reported Cycles engine and CPU device. With process-local `TEMP` and `TMP` set to `D:\NOIRE\production\3d\temp`, Python reported portable config/scripts under the D: application folder and the temp directory on D:.

Reproducible PowerShell command, run from the repository root:

```powershell
$env:TEMP = 'D:\NOIRE\production\3d\temp'
$env:TMP = $env:TEMP
& 'D:\NOIRE\tools\blender\4.5.17\app\blender-4.5.17-windows-x64\blender.exe' `
  --background --factory-startup --python (Join-Path $PWD 'scripts\3d\smoke_render.py')
```

The project-owned script creates only a disposable technical scene: transmissive glass block, amber liquid block, matte black cap, three area lights, neutral ground and camera. It renders with Cycles CPU at 512×512, 32 samples, OpenImageDenoise, eight threads, and a 600-second external limit.

- Result: passed; process exit code 0; PNG signature and non-empty output verified.
- Blender render time: 9.76 seconds; full process: 12.17 seconds.
- Peak process working set: 415.8 MiB (Windows process metric); Blender's render log reported a 50.32 MiB peak for its measured render allocation.
- Output: `D:\NOIRE\production\3d\renders\preview\blender-smoke.png` (304,284 bytes).
- The image was opened for a basic output inspection. This was a technical smoke scene, not a product visual review.

## Production settings and limitations

Use Cycles CPU as the baseline: the W5170M is older GCN and does not meet Blender 4.5's HIP minimum; this Intel HD 530 is not an Intel oneAPI device. The smoke test confirms CPU rendering works, not GPU rendering.

For initial scene work, use 32 samples for look-development, 64 for review, and 128–256 with denoising for final trials. Begin at 512–1024 px; increase resolution, samples, texture size and geometry only after measuring memory/time on the actual scene. The small test's 9.76-second render does not predict final glass/product-scene performance. Keep one product/camera active at a time and prefer procedural details and shared materials.

GUI viewport/OpenGL behavior was not tested; only headless rendering was used. Do not infer GPU viewport compatibility from DirectX/API reports. Windows 10 support ended on 2025-10-14; resolve the operating-system security-support path before production use. No driver or global settings were changed.

## D: production layout

```text
D:\NOIRE\production\3d\
├── source\shared\
├── source\products\nocturne\
├── scripts\
├── textures\
├── renders\preview\
├── renders\final\
├── exports\glb\
├── cache\
└── temp\
```

The layout is present. At B03.2 completion, only the disposable smoke PNG and temporary logs occupied the production workspace. The separately recorded [B03.3 Nocturne master](NOCTURNE_MASTER_SPEC.md) now contains the first approved-scope 3D product study. Keep scripts and documentation in the repository and large source files, caches, renders and exports on D:. Preserve existing SVG bottle and packaging assets as concept references.

## Next gate

The B03.2 environment setup was accepted before B03.3. The [Nocturne master and renders](NOCTURNE_MASTER_SPEC.md) passed technical checks but failed owner visual review. B03.3.1 recovery and further Blender work are suspended; product batch generation, production renders, GLB export, B03 closure, and B04 remain unstarted.
