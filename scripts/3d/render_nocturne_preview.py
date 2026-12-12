"""Render one named Nocturne preview from the saved master scene."""

import json
import os
import sys
import time
from pathlib import Path

import bpy


ROOT = Path(os.environ.get("NOIRE_3D_ROOT", r"D:\NOIRE\production\3d"))
CAMERAS = {
    "front": ("Camera | Front", "nocturne-front"),
    "three_quarter": ("Camera | Three Quarter", "nocturne-three-quarter"),
    "detail": ("Camera | Label Detail", "nocturne-detail"),
}


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or args[0] not in CAMERAS:
        raise ValueError("Usage: --python render_nocturne_preview.py -- front|three_quarter|detail")
    key = args[0]
    camera_name, output_name = CAMERAS[key]
    camera = bpy.data.objects.get(camera_name)
    if camera is None or camera.type != "CAMERA":
        raise RuntimeError(f"Required preview camera missing from master: {camera_name}")

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces = 12
    scene.cycles.transmission_bounces = 8
    scene.cycles.glossy_bounces = 6
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 8
    scene.render.resolution_x = 768
    scene.render.resolution_y = 768
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True
    scene.view_settings.view_transform = "AgX"
    scene.camera = camera

    output_dir = ROOT / "renders" / "preview" / "nocturne"
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / output_name
    scene.render.filepath = str(output)
    started = time.perf_counter()
    result = bpy.ops.render.render(write_still=True)
    duration = time.perf_counter() - started
    actual_output = output.with_suffix(".png")
    if "FINISHED" not in result or not actual_output.is_file() or actual_output.stat().st_size == 0:
        raise RuntimeError("Preview render did not produce a non-empty PNG")
    print("NOIRE_RENDER_RESULT=PASS")
    print("NOIRE_RENDER_VERSION=" + bpy.app.version_string)
    print("NOIRE_RENDER_CAMERA=" + camera_name)
    print("NOIRE_RENDER_OUTPUT=" + str(actual_output))
    print("NOIRE_RENDER_SECONDS=" + str(round(duration, 3)))
    print("NOIRE_RENDER_BYTES=" + str(actual_output.stat().st_size))
    print("NOIRE_RENDER_SETTINGS=" + json.dumps({"engine": scene.render.engine,
          "device": scene.cycles.device, "samples": scene.cycles.samples,
          "resolution": [scene.render.resolution_x, scene.render.resolution_y],
          "denoiser": scene.cycles.denoiser}, sort_keys=True))


if __name__ == "__main__":
    main()
