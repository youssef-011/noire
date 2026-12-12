"""Render a disposable Cycles CPU smoke test for the NOIRE Blender setup.

Run with Blender 4.5.17 in background mode. Output is intentionally written
outside the repository to the D: production workspace.
"""

import os
import sys

import bpy
from mathutils import Vector


def make_material(name, color, *, roughness=0.4, metallic=0.0,
                  transmission=0.0, ior=1.45):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Transmission Weight"].default_value = transmission
    bsdf.inputs["IOR"].default_value = ior
    return mat


def rounded_block(name, location, dimensions, material, bevel):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    mod = obj.modifiers.new("Soft manufactured edges", "BEVEL")
    mod.width = bevel
    mod.segments = 4
    obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def main():
    output = os.environ.get(
        "NOIRE_SMOKE_OUTPUT",
        r"D:\NOIRE\production\3d\renders\preview\blender-smoke.png",
    )
    os.makedirs(os.path.dirname(output), exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 8
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = output
    scene.render.film_transparent = False
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.view_transform = "AgX"
    scene.cycles.max_bounces = 8
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False

    glass = make_material("Smoke test | clear glass", (0.83, 0.90, 0.88),
                          roughness=0.035, transmission=1.0, ior=1.46)
    amber = make_material("Smoke test | amber liquid", (0.48, 0.16, 0.035),
                          roughness=0.12, transmission=0.15, ior=1.36)
    black = make_material("Smoke test | matte black", (0.018, 0.02, 0.019),
                          roughness=0.72)
    ivory = make_material("Smoke test | ivory ground", (0.68, 0.64, 0.56),
                          roughness=0.82)

    # Simple refractive shell and contained liquid; dimensions are test geometry.
    rounded_block("Glass test bottle", (0, 0, 1.55), (1.45, 0.7, 2.1), glass, 0.12)
    rounded_block("Amber test liquid", (0, 0, 1.47), (1.18, 0.48, 1.52), amber, 0.07)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.34, depth=0.62,
                                       location=(0, 0, 2.98))
    cap = bpy.context.object
    cap.name = "Matte black cylindrical cap"
    cap.data.materials.append(black)
    bevel = cap.modifiers.new("Cap edge softness", "BEVEL")
    bevel.width = 0.025
    bevel.segments = 3
    cap.modifiers.new("Cap normals", "WEIGHTED_NORMAL")

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0.42))
    bpy.context.object.name = "Neutral studio ground"
    bpy.context.object.data.materials.append(ivory)

    world = bpy.data.worlds.new("Neutral studio world")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.12, 0.13, 0.14, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.22
    scene.world = world

    def area_light(name, location, power, color, size, target=(0, 0, 1.6)):
        bpy.ops.object.light_add(type="AREA", location=location)
        light = bpy.context.object
        light.name = name
        light.data.energy = power
        light.data.color = color
        light.data.shape = "DISK"
        light.data.size = size
        aim(light, target)

    area_light("Large soft key", (3.8, -4.0, 5.2), 520, (1.0, 0.88, 0.72), 3.2)
    area_light("Cool glass edge", (-3.0, 0.5, 3.5), 400, (0.72, 0.84, 1.0), 2.5)
    area_light("Warm top rim", (0.2, 2.4, 4.5), 600, (1.0, 0.78, 0.55), 2.0)

    bpy.ops.object.camera_add(location=(3.6, -5.6, 3.15))
    camera = bpy.context.object
    camera.name = "Smoke test camera"
    aim(camera, (0, 0, 1.75))
    camera.data.lens = 62
    scene.camera = camera

    bpy.context.scene.render.filepath = output
    print("NOIRE_SMOKE_VERSION=" + bpy.app.version_string)
    print("NOIRE_SMOKE_ENGINE=" + scene.render.engine)
    print("NOIRE_SMOKE_DEVICE=" + scene.cycles.device)
    print("NOIRE_SMOKE_CONFIG=" + str(bpy.utils.user_resource("CONFIG")))
    print("NOIRE_SMOKE_SCRIPTS=" + str(bpy.utils.user_resource("SCRIPTS")))
    print("NOIRE_SMOKE_OUTPUT=" + output)
    result = bpy.ops.render.render(write_still=True)
    if "FINISHED" not in result or not os.path.isfile(output) or os.path.getsize(output) == 0:
        raise RuntimeError("Render did not produce a non-empty output PNG")
    print("NOIRE_SMOKE_RESULT=PASS")
    print("NOIRE_SMOKE_OUTPUT_BYTES=" + str(os.path.getsize(output)))


if __name__ == "__main__":
    main()
