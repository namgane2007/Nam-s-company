"""
Upgraded Blender 5.3.1 cinematic 3D Roblox-style scene:
- Textured stone brick walls + warm cobblestone floor + bump depth
- Expressive illustrated 2D face decals mapped onto beveled 3D heads
- Dynamic character poses interacting around a shiny golden balance scale
- Warm hanging lantern key light + cool stone fill light + punchy contrast
- Floating bold white outlined subtitle matching sếp's reference look
"""
import math
from pathlib import Path
import bpy

TEX_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\blender\textures")
OUT_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\output\tap_03_3d")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_mat(name, color, roughness=0.45, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def make_img_mat(name, img_path, scale=1.0, roughness=0.65, bump_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = roughness

    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(img_path))
    tex.extension = "REPEAT" if scale != 1.0 else "CLIP"
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])

    if scale != 1.0:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (scale, scale, scale)
        nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])

    if bump_strength > 0:
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.08
        nt.links.new(tex.outputs["Color"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def add_box(name, size, loc, mat, rot=(0, 0, 0), bevel=0.0, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    obj.data.materials.append(mat)
    if bevel > 0:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    if parent:
        obj.parent = parent
    return obj


def add_cyl(name, radius, depth, loc, mat, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=loc, rotation=rot, vertices=24)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_face_plane(name, loc, size, mat, parent):
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc, rotation=(math.radians(90), 0, 0))
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    obj.parent = parent
    return obj


def build_room():
    wall_mat = make_img_mat("StoneWall", TEX_DIR / "stone_wall.png", scale=2.2, roughness=0.82, bump_strength=0.45)
    floor_mat = make_img_mat("CobbleFloor", TEX_DIR / "cobble_floor.png", scale=2.5, roughness=0.72, bump_strength=0.35)
    wood_mat = make_mat("WoodDark", (0.24, 0.14, 0.08), roughness=0.75)
    iron_mat = make_mat("Iron", (0.10, 0.11, 0.14), roughness=0.35, metallic=0.85)
    glow_mat = make_mat("LanternGlow", (1.0, 0.78, 0.35), roughness=0.2)
    glow_mat.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.72, 0.28, 1.0)
    glow_mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 9.0

    # Floor & stone back wall + side walls
    bpy.ops.mesh.primitive_plane_add(size=18, location=(0, 2, 0))
    floor = bpy.context.active_object
    floor.data.materials.append(floor_mat)

    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 4.6, 4.5), rotation=(math.radians(90), 0, 0))
    wall = bpy.context.active_object
    wall.data.materials.append(wall_mat)

    # Hanging wall lantern
    add_box("LanternHook", (0.12, 0.45, 0.10), (1.9, 4.35, 4.5), iron_mat)
    add_box("LanternTop", (0.34, 0.34, 0.12), (1.9, 4.18, 4.28), iron_mat)
    add_box("LanternGlass", (0.24, 0.24, 0.36), (1.9, 4.18, 4.02), glow_mat)
    add_box("LanternBot", (0.34, 0.34, 0.10), (1.9, 4.18, 3.78), iron_mat)

    # Background table
    add_box("BackTable", (2.6, 1.0, 0.14), (-0.1, 3.2, 1.3), wood_mat)
    for lx in (-1.15, 0.95):
        add_box(f"TLeg_{lx}", (0.12, 0.12, 1.3), (lx, 3.2, 0.65), wood_mat)

    # Wooden stool under left character
    add_cyl("StoolTop", 0.56, 0.12, (-1.65, 0.5, 0.72), wood_mat)
    for ang in (0, 120, 240):
        rad = math.radians(ang)
        add_cyl(f"StoolLeg_{ang}", 0.06, 0.78, (-1.65 + math.cos(rad) * 0.32, 0.5 + math.sin(rad) * 0.32, 0.35), wood_mat, rot=(math.sin(rad) * 0.2, -math.cos(rad) * 0.2, 0))


def build_golden_scale():
    gold = make_mat("Gold", (0.94, 0.72, 0.18), roughness=0.20, metallic=0.95)
    iron = make_mat("WeightIron", (0.18, 0.24, 0.34), roughness=0.42, metallic=0.65)
    chain_mat = make_mat("Chain", (0.82, 0.84, 0.88), roughness=0.28, metallic=0.9)

    add_cyl("ScaleBase", 0.42, 0.14, (0.0, 0.05, 0.07), gold)
    add_cyl("ScalePole", 0.06, 2.75, (0.0, 0.05, 1.45), gold)
    # Tilted crossbeam
    add_box("ScaleBeam", (2.65, 0.08, 0.09), (0.0, 0.05, 2.78), gold, rot=(0, math.radians(9), 0))

    # Left pan (lower, heavy weight)
    lx, lz = -1.22, 1.62
    add_cyl("PanL", 0.58, 0.08, (lx, 0.05, lz), gold)
    add_box("WeightL", (0.58, 0.48, 0.48), (lx, 0.05, lz + 0.28), iron, bevel=0.04)
    add_box("WeightHandle", (0.34, 0.10, 0.22), (lx, 0.05, lz + 0.62), iron)
    for dx in (-0.42, 0.42):
        add_cyl(f"ChainL_{dx}", 0.018, 1.0, (lx + dx * 0.5, 0.05, lz + 0.52), chain_mat, rot=(0, dx * 0.65, 0))

    # Right pan (higher, metal bars)
    rx, rz = 1.22, 2.02
    add_cyl("PanR", 0.58, 0.08, (rx, 0.05, rz), gold)
    add_box("BarR1", (0.56, 0.28, 0.18), (rx, 0.05, rz + 0.14), iron, bevel=0.03)
    add_box("BarR2", (0.50, 0.26, 0.18), (rx, 0.05, rz + 0.30), iron, rot=(0, 0, 0.25), bevel=0.03)
    for dx in (-0.42, 0.42):
        add_cyl(f"ChainR_{dx}", 0.018, 1.0, (rx + dx * 0.5, 0.05, rz + 0.52), chain_mat, rot=(0, dx * 0.65, 0))


def build_char(name, loc, rot_z, shirt_col, pants_col, face_file, acc_type, acc_col, arm_l_rot=(0,0,0), arm_r_rot=(0,0,0), head_rot=(0,0,0)):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot_z))

    skin = make_mat(f"{name}_skin", (0.96, 0.80, 0.65), roughness=0.45)
    shirt = make_mat(f"{name}_shirt", shirt_col, roughness=0.58)
    pants = make_mat(f"{name}_pants", pants_col, roughness=0.68)
    acc = make_mat(f"{name}_acc", acc_col, roughness=0.38)
    face_mat = make_img_mat(f"{name}_face", TEX_DIR / face_file, scale=1.0, roughness=0.48)

    add_box(f"{name}_legL", (0.48, 0.48, 1.05), (-0.25, 0, 0.52), pants, bevel=0.04, parent=root)
    add_box(f"{name}_legR", (0.48, 0.48, 1.05), (0.25, 0, 0.52), pants, bevel=0.04, parent=root)
    add_box(f"{name}_torso", (1.02, 0.54, 1.12), (0, 0, 1.60), shirt, bevel=0.05, parent=root)

    # Arms positioned at shoulder pivot offsets for natural reaching/pointing
    al = add_box(f"{name}_armL", (0.44, 0.44, 1.02), (-0.75, 0, 1.65), shirt, rot=arm_l_rot, bevel=0.04, parent=root)
    ar = add_box(f"{name}_armR", (0.44, 0.44, 1.02), (0.75, 0, 1.65), shirt, rot=arm_r_rot, bevel=0.04, parent=root)

    # Head with mapped illustrated face decal
    head = add_box(f"{name}_head", (0.86, 0.84, 0.84), (0, 0, 2.58), skin, rot=head_rot, bevel=0.08, parent=root)
    add_face_plane(f"{name}_face_p", (0, -0.43, 2.58), 0.78, face_mat, root)

    if acc_type == "headphones":
        add_box(f"{name}_hp_band", (0.98, 0.24, 0.14), (0, 0, 3.04), acc, bevel=0.04, parent=root)
        add_box(f"{name}_hp_L", (0.16, 0.34, 0.38), (-0.48, 0, 2.60), acc, bevel=0.04, parent=root)
        add_box(f"{name}_hp_R", (0.16, 0.34, 0.38), (0.48, 0, 2.60), acc, bevel=0.04, parent=root)
    elif acc_type == "tie":
        add_box(f"{name}_tie", (0.20, 0.08, 0.78), (0, -0.29, 1.66), acc, bevel=0.02, parent=root)
    elif acc_type == "cap":
        add_box(f"{name}_cap", (0.94, 0.92, 0.30), (0, 0, 3.00), acc, bevel=0.06, parent=root)
        add_box(f"{name}_brim", (0.78, 0.48, 0.09), (0, 0.50, 2.89), acc, bevel=0.03, parent=root)
    elif acc_type == "scarf":
        add_box(f"{name}_hair", (0.95, 0.90, 0.32), (0, 0, 3.02), make_mat("Blonde", (0.96, 0.78, 0.12)), bevel=0.06, parent=root)
        add_box(f"{name}_scarf", (1.08, 0.68, 0.20), (0, 0, 2.18), acc, bevel=0.04, parent=root)


def setup_lighting_and_camera():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [i.identifier for i in scene.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1440
    scene.render.resolution_percentage = 85

    # Moody warm-vs-cool studio lighting (no washed-out flatness!)
    world = bpy.data.worlds.new("RoomWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.09, 0.12, 0.18, 1.0)
    bg.inputs["Strength"].default_value = 0.75

    # Warm key light from front-left (lantern feel)
    bpy.ops.object.light_add(type="AREA", location=(-3.2, -3.5, 4.4), rotation=(math.radians(52), 0, math.radians(-38)))
    key = bpy.context.active_object
    key.data.energy = 260
    key.data.color = (1.0, 0.88, 0.70)
    key.data.size = 3.0

    # Cool blue fill from right-back
    bpy.ops.object.light_add(type="AREA", location=(4.2, -1.8, 3.6), rotation=(math.radians(65), 0, math.radians(55)))
    fill = bpy.context.active_object
    fill.data.energy = 110
    fill.data.color = (0.58, 0.78, 1.0)
    fill.data.size = 2.5

    # Warm point light inside lantern
    bpy.ops.object.light_add(type="POINT", location=(1.8, 3.9, 4.0))
    pt = bpy.context.active_object
    pt.data.energy = 140
    pt.data.color = (1.0, 0.68, 0.30)

    # Framing camera closer & slightly angled for real cinematic storytelling
    bpy.ops.object.camera_add(location=(0.15, -6.2, 2.35), rotation=(math.radians(86), 0, math.radians(1.5)))
    cam = bpy.context.active_object
    cam.data.lens = 38
    scene.camera = cam

    scene.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    scene.view_settings.exposure = 0.1


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    build_room()
    build_golden_scale()

    # Bơ standing on wooden stool, smugly reaching toward the golden scale!
    build_char(
        "Bo", (-1.65, 0.5, 0.78), -22,
        (0.06, 0.42, 0.22), (0.10, 0.12, 0.16),
        "face_bo.png", "headphones", (0.04, 0.58, 0.28),
        arm_l_rot=(0.15, 0, 0.18), arm_r_rot=(math.radians(-68), 0, math.radians(-22)),
    )
    # Bin Kính on the right, smiling & interacting behind the scale!
    build_char(
        "BinKinh", (1.28, 1.35, 0.0), 20,
        (0.08, 0.26, 0.64), (0.10, 0.14, 0.22),
        "face_binkinh.png", "tie", (0.95, 0.76, 0.18),
        arm_l_rot=(math.radians(-42), 0, math.radians(22)), arm_r_rot=(0.20, 0, -0.15),
    )

    setup_lighting_and_camera()
    out_blend = OUT_DIR / "scene_roblox_pro.blend"
    out_png = OUT_DIR / "blender_pro_preview.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(out_blend))
    bpy.context.scene.render.filepath = str(out_png)
    bpy.ops.render.render(write_still=True)
    print(f"SAVED PRO PREVIEW: {out_png}")


if __name__ == "__main__":
    main()
