"""
Render 4 polished 3D Blender 5.3.1 shots (1080x1920) for Episode 03 (~2.2 min entertainment story):
1. shot_scale_wide.png      (workshop, golden scale, Bơ on stool, Bin Kính shifted cleanly clear of bar)
2. shot_bo_closeup.png      (close-up on Bơ with smug face gesturing)
3. shot_binkinh_closeup.png (close-up on Bin Kính with glasses smiling & explaining)
4. shot_village_all.png     (outdoor house + golden rice field with all 4 vibrant 3D characters)
"""
import math
from pathlib import Path
import bpy

TEX_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\blender\textures")
SHOT_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\output\tap_03_2min\shots")
SHOT_DIR.mkdir(parents=True, exist_ok=True)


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
        m = obj.modifiers.new("Bevel", "BEVEL")
        m.width = bevel
        m.segments = 2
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


def add_char(name, loc, rot_z, shirt_col, pants_col, face_file, acc_type, acc_col, al_rot=(0,0,0), ar_rot=(0,0,0)):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot_z))

    skin = make_mat(f"{name}_skin", (0.96, 0.80, 0.65), 0.45)
    shirt = make_mat(f"{name}_shirt", shirt_col, 0.55)
    pants = make_mat(f"{name}_pants", pants_col, 0.68)
    acc = make_mat(f"{name}_acc", acc_col, 0.35)
    face_mat = make_img_mat(f"{name}_face", TEX_DIR / face_file, scale=1.0, roughness=0.45)

    add_box(f"{name}_legL", (0.46, 0.46, 1.05), (-0.25, 0, 0.52), pants, bevel=0.04, parent=root)
    add_box(f"{name}_legR", (0.46, 0.46, 1.05), (0.25, 0, 0.52), pants, bevel=0.04, parent=root)
    add_box(f"{name}_torso", (1.02, 0.54, 1.12), (0, 0, 1.60), shirt, bevel=0.05, parent=root)

    # Shoulder-pivoted arms using empty pivots so arm rotates naturally from shoulder!
    pL = bpy.data.objects.new(f"{name}_pL", None)
    bpy.context.collection.objects.link(pL)
    pL.parent = root
    pL.location = (-0.75, 0, 2.02)
    pL.rotation_euler = al_rot
    add_box(f"{name}_armL", (0.42, 0.42, 1.00), (0, 0, -0.45), shirt, bevel=0.04, parent=pL)

    pR = bpy.data.objects.new(f"{name}_pR", None)
    bpy.context.collection.objects.link(pR)
    pR.parent = root
    pR.location = (0.75, 0, 2.02)
    pR.rotation_euler = ar_rot
    add_box(f"{name}_armR", (0.42, 0.42, 1.00), (0, 0, -0.45), shirt, bevel=0.04, parent=pR)

    add_box(f"{name}_head", (0.86, 0.84, 0.84), (0, 0, 2.58), skin, bevel=0.08, parent=root)
    # Full front-face decal so cartoon eyes/mouth read boldly!
    add_face_plane(f"{name}_face_p", (0, -0.425, 2.58), 0.82, face_mat, root)

    if acc_type == "headphones":
        add_box(f"{name}_hp_band", (0.98, 0.24, 0.14), (0, 0, 3.05), acc, bevel=0.04, parent=root)
        add_box(f"{name}_hp_L", (0.16, 0.34, 0.38), (-0.48, 0, 2.60), acc, bevel=0.04, parent=root)
        add_box(f"{name}_hp_R", (0.16, 0.34, 0.38), (0.48, 0, 2.60), acc, bevel=0.04, parent=root)
    elif acc_type == "tie":
        add_box(f"{name}_tie", (0.20, 0.08, 0.78), (0, -0.29, 1.66), acc, bevel=0.02, parent=root)
    elif acc_type == "cap":
        add_box(f"{name}_cap", (0.94, 0.92, 0.30), (0, 0, 3.01), acc, bevel=0.06, parent=root)
        add_box(f"{name}_brim", (0.78, 0.48, 0.09), (0, 0.50, 2.90), acc, bevel=0.03, parent=root)
    elif acc_type == "scarf":
        add_box(f"{name}_hair", (0.95, 0.90, 0.32), (0, 0, 3.02), make_mat("Blonde", (0.98, 0.78, 0.10)), bevel=0.06, parent=root)
        add_box(f"{name}_scarf", (1.10, 0.70, 0.22), (0, 0, 2.18), acc, bevel=0.04, parent=root)
        add_box(f"{name}_stail", (0.30, 0.16, 0.72), (0.48, 0.30, 2.02), acc, rot=(0.2, 0, 0.2), bevel=0.03, parent=root)


def render_shot(name, loc, rot_deg, lens=35, res_x=1080, res_y=1920):
    scene = bpy.context.scene
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 75
    cam = scene.camera
    cam.location = loc
    cam.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    cam.data.lens = lens
    out = SHOT_DIR / f"{name}.png"
    scene.render.filepath = str(out)
    bpy.ops.render.render(write_still=True)
    print(f"RENDERED: {out}")


def build_workshop_shots():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    wall_mat = make_img_mat("StoneWall", TEX_DIR / "stone_wall.png", scale=2.2, roughness=0.82, bump_strength=0.45)
    floor_mat = make_img_mat("CobbleFloor", TEX_DIR / "cobble_floor.png", scale=2.5, roughness=0.72, bump_strength=0.35)
    wood_mat = make_mat("WoodDark", (0.24, 0.14, 0.08), 0.75)
    iron_mat = make_mat("Iron", (0.10, 0.11, 0.14), 0.35, 0.85)
    gold = make_mat("Gold", (0.94, 0.72, 0.18), 0.20, 0.95)
    weight_m = make_mat("WeightIron", (0.18, 0.24, 0.34), 0.42, 0.65)
    chain_m = make_mat("Chain", (0.85, 0.87, 0.90), 0.25, 0.9)
    glow = make_mat("LanternGlow", (1.0, 0.78, 0.35), 0.2)
    glow.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.72, 0.28, 1.0)
    glow.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 9.0

    bpy.ops.mesh.primitive_plane_add(size=18, location=(0, 2, 0))
    bpy.context.active_object.data.materials.append(floor_mat)
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 4.6, 4.5), rotation=(math.radians(90), 0, 0))
    bpy.context.active_object.data.materials.append(wall_mat)

    # Lantern
    add_box("LH", (0.12, 0.45, 0.10), (1.95, 4.35, 4.7), iron_mat)
    add_box("LG", (0.24, 0.24, 0.36), (1.95, 4.18, 4.22), glow)
    add_box("LT", (0.34, 0.34, 0.12), (1.95, 4.18, 4.48), iron_mat)
    add_box("LB", (0.34, 0.34, 0.10), (1.95, 4.18, 3.98), iron_mat)

    # Stool under Bơ
    add_cyl("StoolTop", 0.56, 0.12, (-1.75, 0.55, 0.72), wood_mat)
    for ang in (0, 120, 240):
        r = math.radians(ang)
        add_cyl(f"SL_{ang}", 0.06, 0.78, (-1.75 + math.cos(r) * 0.32, 0.55 + math.sin(r) * 0.32, 0.35), wood_mat, rot=(math.sin(r) * 0.2, -math.cos(r) * 0.2, 0))

    # Golden scale (centered)
    add_cyl("SBase", 0.42, 0.14, (0.0, 0.1, 0.07), gold)
    add_cyl("SPole", 0.06, 2.70, (0.0, 0.1, 1.42), gold)
    add_box("SBeam", (2.40, 0.08, 0.09), (0.0, 0.1, 2.72), gold, rot=(0, math.radians(8), 0))
    for side, sx, sz, tilt in [("L", -1.12, 1.66, 0), ("R", 1.12, 1.98, 0)]:
        add_cyl(f"Pan{side}", 0.54, 0.08, (sx, 0.1, sz), gold)
        add_box(f"Wt{side}", (0.48, 0.40, 0.38 if side == "L" else 0.24), (sx, 0.1, sz + 0.24), weight_m, bevel=0.04)
        for dx in (-0.36, 0.36):
            add_cyl(f"Ch{side}_{dx}", 0.015, 0.90, (sx + dx * 0.5, 0.1, sz + 0.48), chain_m, rot=(0, dx * 0.72, 0))

    # Bơ on stool (left) + Bin Kính shifted CLEARLY to the right so scale doesn't block glasses!
    add_char("Bo", (-1.75, 0.55, 0.78), -20, (0.06, 0.50, 0.24), (0.10, 0.12, 0.16), "face_bo.png", "headphones", (0.04, 0.62, 0.30), al_rot=(0.15, 0, 0.2), ar_rot=(-1.05, 0, -0.35))
    add_char("BinKinh", (1.65, 1.35, 0.0), 22, (0.09, 0.30, 0.72), (0.10, 0.14, 0.22), "face_binkinh.png", "tie", (0.95, 0.76, 0.18), al_rot=(-0.65, 0, 0.30), ar_rot=(0.15, 0, -0.20))

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [i.identifier for i in scene.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    world = bpy.data.worlds.new("RoomWorld")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.09, 0.13, 0.20, 1.0)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.80

    bpy.ops.object.light_add(type="AREA", location=(-3.2, -3.5, 4.4), rotation=(math.radians(52), 0, math.radians(-38)))
    k = bpy.context.active_object
    k.data.energy = 280
    k.data.color = (1.0, 0.88, 0.70)
    k.data.size = 3.0

    bpy.ops.object.light_add(type="AREA", location=(4.2, -1.8, 3.6), rotation=(math.radians(65), 0, math.radians(55)))
    f = bpy.context.active_object
    f.data.energy = 140
    f.data.color = (0.62, 0.80, 1.0)
    f.data.size = 2.6

    bpy.ops.object.light_add(type="POINT", location=(1.85, 3.9, 4.2))
    pt = bpy.context.active_object
    pt.data.energy = 150
    pt.data.color = (1.0, 0.68, 0.30)

    bpy.ops.object.camera_add(location=(0.0, -7.2, 2.5))
    scene.camera = bpy.context.active_object
    scene.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"

    render_shot("shot_scale_wide", (0.0, -7.4, 2.55), (86, 0, 0), lens=32)
    render_shot("shot_bo_closeup", (-1.15, -3.85, 3.10), (88, 0, 9), lens=42)
    render_shot("shot_binkinh_closeup", (1.15, -3.45, 2.35), (87, 0, -10), lens=42)


def build_village_shot():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    grass = make_mat("Grass", (0.20, 0.56, 0.18), 0.90)
    field = make_mat("FieldGold", (0.88, 0.68, 0.14), 0.92)
    path = make_mat("Path", (0.70, 0.56, 0.38), 0.92)
    wall = make_mat("Wall", (0.95, 0.88, 0.72), 0.75)
    roof = make_mat("Roof", (0.78, 0.20, 0.15), 0.60)
    door = make_mat("Door", (0.32, 0.18, 0.08), 0.65)
    trunk = make_mat("Trunk", (0.34, 0.20, 0.09), 0.85)
    leaf = make_mat("Leaf", (0.12, 0.44, 0.16), 0.75)

    add_box("Ground", (60, 60, 0.2), (0, 0, -0.1), grass)
    add_box("FieldL", (16, 22, 0.08), (-12.5, 9, 0.02), field)
    add_box("FieldR", (16, 22, 0.08), (12.5, 9, 0.02), field)
    add_box("Path", (4.8, 30, 0.05), (0, 4, 0.01), path)
    add_box("House", (7.5, 5.2, 4.0), (0, 14, 2.0), wall, bevel=0.08)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=5.8, depth=2.8, location=(0, 14, 5.4), rotation=(0, 0, math.pi / 4))
    r = bpy.context.active_object
    r.scale = (1.05, 0.80, 1.0)
    r.data.materials.append(roof)
    add_box("Door", (1.3, 0.2, 2.2), (0, 11.35, 1.1), door)
    for tx, ty in [(-6.2, 10.5), (6.5, 11.0), (-8.5, 4.8), (8.2, 5.2)]:
        add_box(f"T_{tx}", (0.55, 0.55, 2.2), (tx, ty, 1.1), trunk)
        add_box(f"L_{tx}", (2.4, 2.4, 1.8), (tx, ty, 3.0), leaf, bevel=0.1)

    add_char("Bo", (-2.6, 1.2, 0.0), -12, (0.06, 0.50, 0.24), (0.10, 0.12, 0.16), "face_bo.png", "headphones", (0.04, 0.62, 0.30), al_rot=(0.1, 0, 0.15), ar_rot=(-0.55, 0, -0.25))
    add_char("Bap", (-0.9, 0.2, 0.0), -4, (0.94, 0.94, 0.97), (0.16, 0.18, 0.24), "face_bap.png", "scarf", (0.48, 0.18, 0.85), al_rot=(-1.2, 0, 0.25), ar_rot=(-0.4, 0, -0.25))
    add_char("TiDo", (0.9, 0.2, 0.0), 6, (0.96, 0.96, 0.96), (0.12, 0.14, 0.18), "face_tido.png", "cap", (0.88, 0.14, 0.16), al_rot=(-0.9, 0, 0.35), ar_rot=(-1.35, 0, -0.25))
    add_char("BinKinh", (2.6, 1.2, 0.0), 14, (0.09, 0.30, 0.72), (0.10, 0.14, 0.22), "face_binkinh.png", "tie", (0.95, 0.76, 0.18), al_rot=(-0.45, 0, 0.2), ar_rot=(0.15, 0, -0.15))

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [i.identifier for i in scene.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    world = bpy.data.worlds.new("Sky")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.30, 0.62, 0.96, 1.0)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.85
    bpy.ops.object.light_add(type="SUN", location=(8, -6, 14), rotation=(0.75, 0.2, 0.55))
    bpy.context.active_object.data.energy = 2.6
    bpy.ops.object.camera_add(location=(0.0, -9.2, 2.7))
    scene.camera = bpy.context.active_object
    scene.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    render_shot("shot_village_all", (0.0, -9.6, 2.75), (84, 0, 0), lens=28)


if __name__ == "__main__":
    build_workshop_shots()
    build_village_shot()
    print("ALL 4 SHOTS DONE")
