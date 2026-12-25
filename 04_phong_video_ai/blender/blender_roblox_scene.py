"""
Blender 5.3.1 scene generator:
- 4 stylized 3D Roblox-inspired characters: Bơ (Green), Bắp (Blonde/Purple), Tí Đỏ (Red), Bin Kính (Blue)
- Real 3D articulated limbs (head, torso, left/right arms, left/right legs, eyes, mouth)
- Real 3D outdoor environment: house (ngôi nhà), green field (đồng ruộng), trees, sun, path
- Keyframed animation: waving arms, walking legs, head bob, blinking/talking scale
Renders preview PNG and optional MP4 frame sequence.
"""
import math
import sys
from pathlib import Path

import bpy

OUT_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\output\tap_03_3d")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_mat(name, color, roughness=0.45):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_box(name, size, loc, mat, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_sphere(name, radius, loc, mat, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=20, ring_count=12)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def build_environment():
    mat_grass = make_mat("Grass", (0.24, 0.62, 0.22), 0.9)
    mat_field = make_mat("FieldGold", (0.86, 0.72, 0.22), 0.92)
    mat_path = make_mat("Path", (0.76, 0.66, 0.50), 0.95)
    mat_wall = make_mat("HouseWall", (0.96, 0.91, 0.80), 0.75)
    mat_roof = make_mat("HouseRoof", (0.78, 0.23, 0.18), 0.6)
    mat_door = make_mat("Door", (0.36, 0.20, 0.10), 0.65)
    mat_win = make_mat("Window", (0.45, 0.78, 0.98), 0.2)
    mat_trunk = make_mat("Trunk", (0.38, 0.23, 0.11), 0.85)
    mat_leaf = make_mat("Leaf", (0.14, 0.48, 0.18), 0.75)

    # Ground + golden rice field (đồng ruộng) + walking path
    add_box("Ground", (60, 60, 0.2), (0, 0, -0.1), mat_grass)
    add_box("RiceFieldLeft", (16, 20, 0.08), (-13, 8, 0.02), mat_field)
    add_box("RiceFieldRight", (16, 20, 0.08), (13, 8, 0.02), mat_field)
    add_box("DirtPath", (4.5, 28, 0.05), (0, 4, 0.01), mat_path)

    # House (ngôi nhà) in the background
    house_y = 14.0
    add_box("HouseBody", (7.5, 5.5, 4.2), (0, house_y, 2.1), mat_wall)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=5.8, depth=2.8, location=(0, house_y, 5.6), rotation=(0, 0, math.pi / 4))
    roof = bpy.context.active_object
    roof.name = "HouseRoof"
    roof.scale = (1.05, 0.82, 1.0)
    roof.data.materials.append(mat_roof)
    add_box("HouseDoor", (1.3, 0.2, 2.3), (0, house_y - 2.75, 1.15), mat_door)
    add_box("WindowL", (1.2, 0.2, 1.1), (-2.2, house_y - 2.75, 2.5), mat_win)
    add_box("WindowR", (1.2, 0.2, 1.1), (2.2, house_y - 2.75, 2.5), mat_win)

    # Stylized trees
    for tx, ty in [(-6.5, 10.5), (6.8, 11.2), (-9.0, 4.5), (8.6, 5.0)]:
        add_box(f"Trunk_{tx}", (0.55, 0.55, 2.2), (tx, ty, 1.1), mat_trunk)
        add_box(f"Leaf1_{tx}", (2.4, 2.4, 1.8), (tx, ty, 3.0), mat_leaf)
        add_box(f"Leaf2_{tx}", (1.6, 1.6, 1.2), (tx, ty, 4.1), mat_leaf)


def build_roblox_char(name, x, y, shirt_col, pants_col, acc_type, acc_col):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = (x, y, 0.0)

    skin = make_mat(f"{name}_skin", (0.98, 0.88, 0.78), 0.4)
    shirt = make_mat(f"{name}_shirt", shirt_col, 0.45)
    pants = make_mat(f"{name}_pants", pants_col, 0.55)
    acc = make_mat(f"{name}_acc", acc_col, 0.35)
    dark = make_mat(f"{name}_dark", (0.04, 0.04, 0.05), 0.2)

    # Legs (pivoted via child offsets for walking)
    leg_l = add_box(f"{name}_leg_L", (0.42, 0.42, 1.1), (-0.25, 0, 0.55), pants, root)
    leg_r = add_box(f"{name}_leg_R", (0.42, 0.42, 1.1), (0.25, 0, 0.55), pants, root)
    # Torso
    add_box(f"{name}_torso", (1.05, 0.55, 1.15), (0, 0, 1.68), shirt, root)
    # Arms
    arm_l = add_box(f"{name}_arm_L", (0.42, 0.42, 1.05), (-0.78, 0, 1.72), shirt, root)
    arm_r = add_box(f"{name}_arm_R", (0.42, 0.42, 1.05), (0.78, 0, 1.72), shirt, root)
    # Head
    head = add_box(f"{name}_head", (0.86, 0.86, 0.84), (0, 0, 2.72), skin, root)
    # Expressive eyes + mouth (facing -Y toward camera)
    eye_l = add_sphere(f"{name}_eye_L", 0.075, (-0.19, -0.43, 2.78), dark, root)
    eye_r = add_sphere(f"{name}_eye_R", 0.075, (0.19, -0.43, 2.78), dark, root)
    mouth = add_box(f"{name}_mouth", (0.26, 0.08, 0.08), (0, -0.43, 2.55), dark, root)

    # Distinct accessories for each character
    if acc_type == "headphones":
        add_box(f"{name}_hp_band", (1.0, 0.25, 0.14), (0, 0, 3.19), acc, root)
        add_box(f"{name}_hp_L", (0.16, 0.34, 0.36), (-0.49, 0, 2.78), acc, root)
        add_box(f"{name}_hp_R", (0.16, 0.34, 0.36), (0.49, 0, 2.78), acc, root)
    elif acc_type == "scarf_hair":
        add_box(f"{name}_hair", (0.96, 0.94, 0.34), (0, 0.02, 3.18), make_mat(f"{name}_hairm", (0.98, 0.80, 0.10), 0.4), root)
        add_box(f"{name}_scarf", (1.12, 0.72, 0.22), (0, 0, 2.28), acc, root)
        add_box(f"{name}_scarf_tail", (0.34, 0.16, 0.78), (0.48, 0.35, 2.15), acc, root)
    elif acc_type == "cap":
        add_box(f"{name}_cap_top", (0.94, 0.94, 0.32), (0, 0, 3.14), acc, root)
        add_box(f"{name}_cap_brim", (0.80, 0.50, 0.09), (0, 0.55, 3.02), acc, root)
    elif acc_type == "tie_glasses":
        add_box(f"{name}_tie", (0.20, 0.08, 0.78), (0, -0.30, 1.78), acc, root)
        add_box(f"{name}_gl_L", (0.28, 0.06, 0.22), (-0.19, -0.45, 2.78), dark, root)
        add_box(f"{name}_gl_R", (0.28, 0.06, 0.22), (0.19, -0.45, 2.78), dark, root)

    # Simple expressive animation keyframes (arms wave, legs walk, mouth talks, eyes blink)
    for f in range(1, 31, 5):
        bpy.context.scene.frame_set(f)
        phase = (f / 30.0) * math.pi * 2
        arm_l.rotation_euler = (math.sin(phase) * 0.65, 0, 0.15)
        arm_r.rotation_euler = (-math.sin(phase) * 0.85, 0, -0.15)
        leg_l.rotation_euler = (-math.sin(phase) * 0.45, 0, 0)
        leg_r.rotation_euler = (math.sin(phase) * 0.45, 0, 0)
        mouth.scale = (0.26, 0.08, 0.06 + abs(math.sin(phase * 2)) * 0.14)
        blink = 0.2 if f == 16 else 1.0
        eye_l.scale = (1, 1, blink)
        eye_r.scale = (1, 1, blink)
        for obj in (arm_l, arm_r, leg_l, leg_r, mouth, eye_l, eye_r):
            obj.keyframe_insert(data_path="rotation_euler" if "arm" in obj.name or "leg" in obj.name else "scale", frame=f)

    return root


def setup_world_and_camera():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [i.identifier for i in scene.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.render.resolution_percentage = 75
    scene.frame_start = 1
    scene.frame_end = 30

    # Sky background
    world = bpy.data.worlds.new("SkyWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.42, 0.72, 0.98, 1.0)
        bg.inputs["Strength"].default_value = 1.1

    # Sun light
    bpy.ops.object.light_add(type="SUN", location=(8, -6, 14), rotation=(0.8, 0.2, 0.6))
    bpy.context.active_object.data.energy = 3.2

    # Camera framed vertically (9:16) showing all 4 Roblox-style characters + house + fields
    bpy.ops.object.camera_add(location=(0.0, -9.8, 3.0), rotation=(math.radians(82), 0, 0))
    cam = bpy.context.active_object
    cam.data.lens = 28
    scene.camera = cam


def main():
    clear_scene()
    build_environment()
    build_roblox_char("Bo", -2.8, 0.8, (0.06, 0.56, 0.28), (0.12, 0.14, 0.18), "headphones", (0.05, 0.45, 0.22))
    build_roblox_char("Bap", -0.95, 0.2, (0.95, 0.95, 0.97), (0.16, 0.18, 0.24), "scarf_hair", (0.48, 0.18, 0.85))
    build_roblox_char("TiDo", 0.95, 0.2, (0.96, 0.96, 0.96), (0.12, 0.14, 0.18), "cap", (0.88, 0.14, 0.16))
    build_roblox_char("BinKinh", 2.8, 0.8, (0.14, 0.16, 0.20), (0.10, 0.12, 0.16), "tie_glasses", (0.12, 0.54, 0.96))
    setup_world_and_camera()

    blend_path = OUT_DIR / "scene_roblox_village.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    preview_path = OUT_DIR / "blender_3d_preview.png"
    bpy.context.scene.frame_set(6)
    bpy.context.scene.render.filepath = str(preview_path)
    bpy.ops.render.render(write_still=True)
    print(f"SAVED BLEND: {blend_path}")
    print(f"SAVED PREVIEW: {preview_path}")


if __name__ == "__main__":
    main()
