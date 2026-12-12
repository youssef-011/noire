"""Build the editable NOIRÉ Nocturne bottle master in Blender 4.5.17.

All model coordinates are conceptual scene units, never manufacturing dimensions.
The catalogue remains the sole product-content source.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PRODUCTION_ROOT = Path(os.environ.get("NOIRE_3D_ROOT", r"D:\NOIRE\production\3d"))
PRODUCT_ROOT = PRODUCTION_ROOT / "source" / "products" / "nocturne"
PREVIEW_ROOT = PRODUCTION_ROOT / "renders" / "preview" / "nocturne"
FONT_ROOT = PRODUCTION_ROOT / "fonts"
MASTER_PATH = PRODUCT_ROOT / "NOIRE-Nocturne-Master.blend"
CATALOGUE_PATH = PROJECT_ROOT / "data" / "catalogue" / "signature-collection.json"

FONT_FILES = {
    "CormorantGaramond[wght].ttf": "9737ba131f55e218632dd517f60e86d63d69c7c7ac31e8c182896d310c165d80",
    "Cormorant-OFL.txt": "60700d351cac4650c51f3f9db318d2a420f8b45052dba2715eb5fec41f0f6956",
    "Manrope[wght].ttf": "d0639be45d0af36e798172419d7bd173c4bd4f29e2b76cbb69db1d11bf8b0a40",
    "Manrope-OFL.txt": "e01b637272e0cbdfb240184dd98ea5cc671556d9894dae2668d92ab2c906787c",
}
VERTEX_COUNT = 64


def verify_and_stage_fonts():
    FONT_ROOT.mkdir(parents=True, exist_ok=True)
    source_root = PROJECT_ROOT / "assets" / "brand" / "fonts"
    staged = {}
    for filename, expected_hash in FONT_FILES.items():
        source = source_root / filename
        if not source.is_file():
            raise FileNotFoundError(f"Approved local font/license is missing: {source}")
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        if digest != expected_hash:
            raise ValueError(f"Pinned font/license hash mismatch: {filename}")
        destination = FONT_ROOT / filename
        if destination.exists() and hashlib.sha256(destination.read_bytes()).hexdigest() != expected_hash:
            raise ValueError(f"D: font/license exists with unexpected bytes: {destination}")
        if not destination.exists():
            shutil.copy2(source, destination)
        staged[filename] = destination
    return staged


def sRGB_channel_to_linear(value):
    value /= 255.0
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4


def color_from_hex(value):
    raw = value.lstrip("#")
    return tuple(sRGB_channel_to_linear(int(raw[i:i + 2], 16)) for i in (0, 2, 4))


def rounded_rectangle(width, depth, radius, z, count=VERTEX_COUNT):
    radius = min(radius, width * 0.5 - 1e-5, depth * 0.5 - 1e-5)
    core_x = width * 0.5 - radius
    core_y = depth * 0.5 - radius
    points = []
    for index in range(count):
        angle = 2.0 * math.pi * index / count
        cosine, sine = math.cos(angle), math.sin(angle)
        tx = core_x / abs(cosine) if abs(cosine) > 1e-9 else float("inf")
        ty = core_y / abs(sine) if abs(sine) > 1e-9 else float("inf")
        distance = min(tx, ty) + radius
        points.append((distance * cosine, distance * sine, z))
    return points


def circle_loop(radius, z, count=VERTEX_COUNT):
    return [(radius * math.cos(2 * math.pi * i / count),
             radius * math.sin(2 * math.pi * i / count), z)
            for i in range(count)]


def add_loop(vertices, points):
    start = len(vertices)
    vertices.extend(points)
    return list(range(start, start + len(points)))


def bridge(faces, first, second, count=VERTEX_COUNT):
    for i in range(count):
        j = (i + 1) % count
        faces.append((first[i], first[j], second[j], second[i]))


def recalc_mesh(mesh):
    if mesh.validate(clean_customdata=False):
        raise RuntimeError(f"Blender repaired invalid source mesh data: {mesh.name}")
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def mesh_object(name, vertices, faces, collection, material, component):
    mesh = bpy.data.meshes.new(name + " | mesh")
    mesh.from_pydata(vertices, [], faces)
    recalc_mesh(mesh)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    if material:
        mesh.materials.append(material)
    obj["component"] = component
    return obj


def make_material(name, hex_color, roughness, *, metallic=0.0,
                  transmission=0.0, ior=1.45, absorption=None,
                  absorption_density=0.0, paper_grain=False):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color_from_hex(hex_color), 1.0)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color_from_hex(hex_color), 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Transmission Weight"].default_value = transmission
    bsdf.inputs["IOR"].default_value = ior
    if absorption:
        volume = nodes.new("ShaderNodeVolumeAbsorption")
        volume.inputs["Color"].default_value = (*color_from_hex(absorption), 1.0)
        volume.inputs["Density"].default_value = absorption_density
        links.new(volume.outputs["Volume"], nodes.get("Material Output").inputs["Volume"])
    if paper_grain:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 190.0
        noise.inputs["Detail"].default_value = 2.0
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.13
        bump.inputs["Distance"].default_value = 0.0018
        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return material


def build_body_shell(collection, glass_material):
    vertices, faces = [], []
    outer = [
        add_loop(vertices, rounded_rectangle(2.34, 0.90, 0.18, 0.18)),
        add_loop(vertices, rounded_rectangle(2.48, 1.04, 0.21, 0.26)),
        add_loop(vertices, rounded_rectangle(2.50, 1.06, 0.22, 0.34)),
        add_loop(vertices, rounded_rectangle(2.50, 1.06, 0.22, 3.50)),
        add_loop(vertices, rounded_rectangle(2.48, 1.04, 0.21, 3.62)),
    ]
    for a, b in zip(outer, outer[1:]):
        bridge(faces, a, b)
    faces.append(tuple(reversed(outer[0])))

    neck_outer_base = add_loop(vertices, circle_loop(0.35, 3.62))
    bridge(faces, outer[-1], neck_outer_base)

    inner_upper = add_loop(vertices, rounded_rectangle(2.22, 0.74, 0.14, 3.40))
    neck_inner_base = add_loop(vertices, circle_loop(0.255, 3.62))
    bridge(faces, neck_inner_base, inner_upper)
    inner_loops = [
        inner_upper,
        add_loop(vertices, rounded_rectangle(2.22, 0.74, 0.14, 3.20)),
        add_loop(vertices, rounded_rectangle(2.22, 0.74, 0.14, 0.54)),
    ]
    for a, b in zip(inner_loops, inner_loops[1:]):
        bridge(faces, a, b)
    faces.append(tuple(inner_loops[-1]))
    body = mesh_object("Glass Bottle Body | Hollow", vertices, faces,
                       collection, glass_material, "thick glass body with internal cavity")
    body["conceptual_base_thickness"] = 0.36
    body["conceptual_wall_thickness"] = 0.14
    return body, (neck_outer_base, neck_inner_base)


def build_glass_neck(collection, glass_material):
    vertices, faces = [], []
    outer_bottom = add_loop(vertices, circle_loop(0.35, 3.62))
    outer_top = add_loop(vertices, circle_loop(0.35, 3.96))
    inner_top = add_loop(vertices, circle_loop(0.255, 3.96))
    inner_bottom = add_loop(vertices, circle_loop(0.255, 3.62))
    bridge(faces, outer_bottom, outer_top)
    bridge(faces, outer_top, inner_top)
    bridge(faces, inner_top, inner_bottom)
    neck = mesh_object("Glass Bottle Neck | Open Bore", vertices, faces,
                       collection, glass_material, "independent glass neck")
    neck["conceptual_bore_diameter"] = 0.51
    return neck


def build_liquid(collection, material, level=0.87):
    floor_z, cavity_top_z = 0.54, 3.40
    top_z = floor_z + level * (cavity_top_z - floor_z)
    bottom_z = floor_z + 0.006
    vertices, faces = [], []
    bottom = add_loop(vertices, rounded_rectangle(2.12, 0.64, 0.12, bottom_z))
    top = add_loop(vertices, rounded_rectangle(2.12, 0.64, 0.12, top_z))
    bridge(faces, bottom, top)
    faces.append(tuple(reversed(bottom)))
    faces.append(tuple(top))
    liquid = mesh_object("Nocturne Liquid | Tobacco Amber Concept", vertices, faces,
                         collection, material, "independent fictional liquid geometry")
    liquid["conceptual_fill_ratio"] = level
    liquid["conceptual_level_only"] = True
    liquid["fill_height_ratio"] = (top_z - floor_z) / (cavity_top_z - floor_z)
    return liquid


def build_open_cap(collection, material):
    vertices, faces = [], []
    outer_bottom = add_loop(vertices, circle_loop(0.425, 3.83))
    outer_wall_low = add_loop(vertices, circle_loop(0.44, 3.88))
    outer_wall_high = add_loop(vertices, circle_loop(0.44, 4.46))
    top_inner = add_loop(vertices, circle_loop(0.405, 4.49))
    inner_wall_high = add_loop(vertices, circle_loop(0.375, 4.45))
    inner_wall_low = add_loop(vertices, circle_loop(0.375, 3.90))
    bridge(faces, outer_bottom, outer_wall_low)
    bridge(faces, outer_wall_low, outer_wall_high)
    bridge(faces, outer_wall_high, top_inner)
    faces.append(tuple(top_inner))
    bridge(faces, top_inner, inner_wall_high)
    bridge(faces, inner_wall_high, inner_wall_low)
    cap = mesh_object("Matte Black Cylindrical Cap | Hollow", vertices, faces,
                      collection, material, "independent hollow matte cap")
    cap["conceptual_outer_diameter"] = 0.88
    cap["conceptual_inner_diameter"] = 0.75
    return cap


def rounded_slab(name, width, height, radius, y_front, thickness, center_z,
                 collection, material, component, center_x=0.0):
    vertices, faces = [], []
    front_loop, back_loop = [], []
    for x, y, _ in rounded_rectangle(width, height, radius, 0.0):
        front_loop.append(len(vertices))
        vertices.append((x + center_x, y_front, center_z + y))
    for x, y, _ in rounded_rectangle(width, height, radius, 0.0):
        back_loop.append(len(vertices))
        vertices.append((x + center_x, y_front + thickness, center_z + y))
    bridge(faces, front_loop, back_loop)
    faces.append(tuple(reversed(front_loop)))
    faces.append(tuple(back_loop))
    return mesh_object(name, vertices, faces, collection, material, component)


def build_cyclorama(collection, material):
    profile = [(-40.0, 0.17), (2.5, 0.17)]
    radius = 3.0
    for index in range(1, 17):
        angle = (math.pi * 0.5) * index / 16
        profile.append((2.5 + radius * math.sin(angle),
                        0.17 + radius * (1.0 - math.cos(angle))))
    profile.extend(((5.5, 18.0), (5.5, 40.0)))
    count = len(profile)
    vertices = [(-30.0, y, z) for y, z in profile]
    vertices.extend((30.0, y, z) for y, z in profile)
    faces = [(i, i + 1, count + i + 1, count + i) for i in range(count - 1)]
    return mesh_object("Charcoal Seamless Studio Cyclorama", vertices, faces,
                       collection, material, "continuous curved studio floor and backdrop")


def add_text(name, content, font, size, tracking, location, collection, material):
    curve = bpy.data.curves.new(name + " | editable text", type="FONT")
    curve.body = content
    curve.font = font
    curve.size = size
    curve.space_character = tracking
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.extrude = 0.0006
    curve.bevel_depth = 0.00025
    curve.bevel_resolution = 2
    obj = bpy.data.objects.new(name, curve)
    collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (math.pi / 2.0, 0, 0)
    curve.materials.append(material)
    obj["editable_text"] = content
    return obj


def add_area_light(collection, name, location, target, power, color,
                   width, height):
    light_data = bpy.data.lights.new(name, type="AREA")
    light_data.energy = power
    light_data.color = color_from_hex(color)
    light_data.shape = "RECTANGLE"
    light_data.size = width
    light_data.size_y = height
    obj = bpy.data.objects.new(name, light_data)
    collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def add_camera(collection, name, location, target, lens):
    camera_data = bpy.data.cameras.new(name + " | lens")
    camera_data.lens = lens
    camera_data.dof.use_dof = False
    obj = bpy.data.objects.new(name, camera_data)
    collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def check_mesh(obj, max_polygons=5000):
    if not obj.data or not obj.data.polygons:
        raise RuntimeError(f"Mesh has no faces: {obj.name}")
    if len(obj.data.polygons) > max_polygons:
        raise RuntimeError(f"Unexpectedly dense mesh: {obj.name} ({len(obj.data.polygons)})")
    if not obj.data.materials:
        raise RuntimeError(f"Missing material assignment: {obj.name}")
    recalc_mesh(obj.data)
    for polygon in obj.data.polygons:
        if polygon.area <= 1e-12 or polygon.normal.length < 0.99:
            raise RuntimeError(f"Degenerate face or normal: {obj.name} / {polygon.index}")
    return len(obj.data.polygons)


def check_body_neck_manifold(body, neck):
    bm = bmesh.new()
    for obj in (body, neck):
        local_to_world = obj.matrix_world
        verts = [bm.verts.new(local_to_world @ vertex.co) for vertex in obj.data.vertices]
        for polygon in obj.data.polygons:
            bm.faces.new([verts[index] for index in polygon.vertices])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    boundary = sum(1 for edge in bm.edges if edge.is_boundary)
    non_manifold = sum(1 for edge in bm.edges if not edge.is_manifold)
    bm.free()
    if boundary or non_manifold:
        raise RuntimeError(f"Body/neck assembly not manifold: boundary={boundary}, non_manifold={non_manifold}")
    return boundary, non_manifold


def check_surface_intersections(objects):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    from mathutils.bvhtree import BVHTree
    trees = {obj.name: BVHTree.FromObject(obj, depsgraph, epsilon=0.0) for obj in objects}
    pairs = (("Glass Bottle Body | Hollow", "Nocturne Liquid | Tobacco Amber Concept"),
             ("Glass Bottle Neck | Open Bore", "Matte Black Cylindrical Cap | Hollow"))
    results = {}
    for first, second in pairs:
        overlaps = trees[first].overlap(trees[second])
        if overlaps:
            raise RuntimeError(f"Unintended surface overlap: {first} / {second} ({len(overlaps)} triangle pairs)")
        results[f"{first} :: {second}"] = 0
    return results


def load_catalogue():
    catalogue = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
    products = [product for product in catalogue["products"] if product["slug"] == "nocturne"]
    if len(products) != 1:
        raise ValueError("Expected exactly one Nocturne product in the source catalogue")
    product = products[0]
    treatment = catalogue["treatments"][product["treatmentId"]]
    if product["id"] != "NOI-AD-001" or product["name"] != "Nocturne":
        raise ValueError("Nocturne catalogue identity differs from the approved product")
    return catalogue, product, treatment


def main():
    PRODUCTION_ROOT.mkdir(parents=True, exist_ok=True)
    PRODUCT_ROOT.mkdir(parents=True, exist_ok=True)
    PREVIEW_ROOT.mkdir(parents=True, exist_ok=True)
    catalogue, product, treatment = load_catalogue()
    staged_fonts = verify_and_stage_fonts()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "NONE"
    scene["product_id"] = product["id"]
    scene["product_slug"] = product["slug"]
    scene["fragrance_notes"] = " · ".join(note["name"] for note in product["signatureNotes"])
    scene["fictional_disclosure"] = catalogue["disclosure"]
    scene["conceptual_liquid_fill"] = 0.87
    scene["measurement_notice"] = "All model coordinates are conceptual units; no physical dimensions, capacity or formula are specified."

    root = scene.collection
    bottle_collection = bpy.data.collections.new("NOIRÉ | Nocturne Bottle")
    label_collection = bpy.data.collections.new("NOIRÉ | Label Components")
    studio_collection = bpy.data.collections.new("NOIRÉ | Studio")
    root.children.link(bottle_collection)
    root.children.link(label_collection)
    root.children.link(studio_collection)

    glass = make_material("NOIRÉ | Thick Clear Glass", "#EDE7DB", 0.025,
                          transmission=1.0, ior=1.46,
                          absorption=treatment["glass"]["tintHex"], absorption_density=0.006)
    liquid = make_material("Nocturne | Tobacco Amber Liquid (Concept)",
                           treatment["liquid"]["hex"], 0.09,
                           transmission=0.90, ior=1.36,
                           absorption="#68452F", absorption_density=0.035)
    cap_mat = make_material("NOIRÉ | Matte Black Cap", "#101110", 0.72, metallic=0.035)
    label_mat = make_material("NOIRÉ | Ivory Label Paper", "#EDE7DB", 0.82,
                              paper_grain=True)
    ink = make_material("NOIRÉ | Midnight Label Ink", "#10191C", 0.56)
    accent = make_material("Nocturne | Walnut Accent", treatment["hex"], 0.62)
    ground_mat = make_material("NOIRÉ | Charcoal Studio Ground", "#24231F", 0.88)

    body, _ = build_body_shell(bottle_collection, glass)
    neck = build_glass_neck(bottle_collection, glass)
    liquid_obj = build_liquid(bottle_collection, liquid, level=0.87)
    cap = build_open_cap(bottle_collection, cap_mat)

    bottle_front = -0.53
    label_center_z = 1.93
    label = rounded_slab("Nocturne | Ivory Label", 2.06, 1.32, 0.035,
                         bottle_front - 0.018, 0.024, label_center_z,
                         label_collection, label_mat, "independently editable ivory label")
    label["catalogue_product_id"] = product["id"]
    label["label_material"] = "Ivory"
    label["intentional_contact"] = "Label back overlaps the bottle face by 0.006 conceptual units for attachment."
    stripe = rounded_slab("Nocturne | Walnut Label Rule", 0.038, 1.24, 0.008,
                          bottle_front - 0.044, 0.008, label_center_z,
                          label_collection, accent, "catalogue-derived narrow label accent",
                          center_x=-0.99)
    rule = rounded_slab("Nocturne | Fine Walnut Hairline", 0.78, 0.009, 0.004,
                        bottle_front - 0.045, 0.008, 2.055,
                        label_collection, accent, "restrained label rule")

    display_font = bpy.data.fonts.load(str(staged_fonts["CormorantGaramond[wght].ttf"]))
    ui_font = bpy.data.fonts.load(str(staged_fonts["Manrope[wght].ttf"]))
    scene["display_font_source"] = "Cormorant Garamond variable TTF; Blender-resolved face: " + display_font.name
    scene["ui_font_source"] = "Manrope variable TTF; Blender-resolved face: " + ui_font.name
    display_front = bottle_front - 0.046
    add_text("NOIRÉ | Approved Wordmark Treatment", catalogue["brand"]["name"],
             display_font, 0.32, 1.14, (0, display_front, 2.35),
             label_collection, ink)
    add_text("NOIRÉ | Maison Descriptor", catalogue["brand"]["house"].upper(),
             ui_font, 0.12, 1.10, (0, display_front - 0.001, 2.18),
             label_collection, ink)
    add_text("Nocturne | Product Name", product["name"], display_font,
             0.34, 1.04, (0, display_front, 1.84), label_collection, ink)
    add_text("Nocturne | Catalogue Tagline", product["tagline"], ui_font,
             0.12, 1.03, (0, display_front - 0.001, 1.55),
             label_collection, ink)

    ground = build_cyclorama(studio_collection, ground_mat)

    world = bpy.data.worlds.new("NOIRÉ | Low-Key Studio World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (*color_from_hex("#24231F"), 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.18
    scene.world = world

    add_area_light(studio_collection, "Studio | Warm Key Softbox", (3.8, -4.5, 6.4),
                   (0, 0, 2.1), 470, "#F0DFC5", 1.5, 4.0)
    add_area_light(studio_collection, "Studio | Cool Glass Strip", (-3.2, -1.2, 4.0),
                   (0, 0, 2.0), 360, "#D7E0E2", 0.75, 3.8)
    add_area_light(studio_collection, "Studio | Amber Rim", (1.0, 2.8, 5.4),
                   (0, 0, 2.2), 520, "#D6B78C", 1.1, 3.2)
    add_area_light(studio_collection, "Studio | Front Label Fill", (-0.5, -4.0, 2.5),
                   (0, 0, 1.9), 90, "#EDE7DB", 2.0, 1.6)
    add_area_light(studio_collection, "Studio | Amber Transmission Backlight", (0.0, 3.3, 2.35),
                   (0, 0, 1.95), 280, "#D9A56F", 2.4, 2.8)

    cameras = {
        "front": add_camera(studio_collection, "Camera | Front", (0, -10.1, 2.36),
                            (0, 0, 2.36), 50),
        "three_quarter": add_camera(studio_collection, "Camera | Three Quarter",
                                    (4.5, -9.5, 3.0), (0, 0, 2.28), 50),
        "detail": add_camera(studio_collection, "Camera | Label Detail",
                             (1.55, -5.9, 2.45), (0, -0.42, 1.95), 70),
    }

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces = 12
    scene.cycles.transmission_bounces = 8
    scene.cycles.glossy_bounces = 6
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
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
    scene.render.filepath = str(PREVIEW_ROOT / "nocturne-front")
    scene.camera = cameras["front"]

    modeled = [body, neck, liquid_obj, cap, label, stripe, rule]
    polygon_counts = {obj.name: check_mesh(obj) for obj in modeled}
    shell_edges = check_body_neck_manifold(body, neck)
    intersection_checks = check_surface_intersections([body, liquid_obj, neck, cap])

    cavity_width, cavity_depth = 2.22, 0.74
    liquid_width, liquid_depth = 2.12, 0.64
    side_clearance = (cavity_width - liquid_width) * 0.5
    front_back_clearance = (cavity_depth - liquid_depth) * 0.5
    cap_neck_clearance = 0.375 - 0.35
    if side_clearance <= 0 or front_back_clearance <= 0 or cap_neck_clearance <= 0:
        raise RuntimeError("A modeled insert has no positive clearance from its containing geometry")
    if abs(liquid_obj["fill_height_ratio"] - 0.87) > 0.002:
        raise RuntimeError("Liquid fill ratio differs from the requested conceptual 87%")
    for obj in modeled:
        obj["polygon_count"] = len(obj.data.polygons)
    scene["geometry_check"] = "mesh validate, normals, shell manifold and pairwise BVH checks passed"
    scene["body_neck_boundary_edges_after_weld"] = shell_edges[0]
    scene["body_neck_nonmanifold_edges_after_weld"] = shell_edges[1]
    scene["intersections_checked"] = "glass/liquid and neck/cap surfaces; zero overlaps"
    scene["intentional_contact"] = "label is attached to glass front; no other component overlap intended"
    scene["conceptual_clearances"] = f"liquid sides={side_clearance:.3f}; liquid front/back={front_back_clearance:.3f}; cap/neck={cap_neck_clearance:.3f}"

    bpy.ops.file.pack_all()
    bpy.context.preferences.filepaths.save_version = 0
    result = bpy.ops.wm.save_as_mainfile(filepath=str(MASTER_PATH), compress=True)
    if "FINISHED" not in result or not MASTER_PATH.is_file():
        raise RuntimeError("Master .blend was not saved")
    print("NOIRE_BUILD_RESULT=PASS")
    print("NOIRE_BUILD_VERSION=" + bpy.app.version_string)
    print("NOIRE_BUILD_MASTER=" + str(MASTER_PATH))
    print("NOIRE_BUILD_DISPLAY_FONT=" + display_font.name)
    print("NOIRE_BUILD_UI_FONT=" + ui_font.name)
    print("NOIRE_BUILD_POLYGONS=" + json.dumps(polygon_counts, ensure_ascii=False, sort_keys=True))
    print("NOIRE_BUILD_SHELL_BOUNDARY_EDGES=" + str(shell_edges[0]))
    print("NOIRE_BUILD_SHELL_NONMANIFOLD_EDGES=" + str(shell_edges[1]))
    print("NOIRE_BUILD_BVH_CHECKS=" + json.dumps(intersection_checks, ensure_ascii=False, sort_keys=True))
    print("NOIRE_BUILD_LIQUID_FILL=" + str(liquid_obj["fill_height_ratio"]))
    print("NOIRE_BUILD_MASTER_BYTES=" + str(MASTER_PATH.stat().st_size))


if __name__ == "__main__":
    main()
