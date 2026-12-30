"""Create an original, primitive-based toon character demo in Blender.

Run:
    blender -b -P blender_demo.py

Outputs in the current working directory:
    goal10_character_demo.blend
    goal10_character_demo.png
"""
import bpy
import math
from mathutils import Vector

# Start from a clean scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def material(name, color, roughness=0.78):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.roughness = roughness
    return mat

skin = material("Warm porcelain skin", (0.78, 0.53, 0.43))
hair = material("Deep violet hair", (0.12, 0.08, 0.22))
coat = material("Muted plum coat", (0.24, 0.18, 0.29))
trim = material("Coat trim", (0.58, 0.48, 0.62))
dark = material("Boots and eyes", (0.035, 0.025, 0.05))
floor_mat = material("Studio floor", (0.055, 0.065, 0.09))

def uv(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(mat)
    return obj

def cylinder_between(name, a, b, radius, mat):
    mid = (Vector(a) + Vector(b)) / 2
    direction = Vector(b) - Vector(a)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius,
        depth=direction.length, location=mid)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = direction.to_track_quat("Z", "Y")
    obj.data.materials.append(mat)
    bevel = obj.modifiers.new("Soft edges", "BEVEL")
    bevel.width = 0.06
    bevel.segments = 2
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj

# Torso, head and hair.
uv("Coat torso", (0, 0, 2.65), (0.62, 0.38, 0.88), coat)
uv("Neck", (0, 0, 3.52), (0.18, 0.18, 0.24), skin)
uv("Head", (0, -0.015, 4.02), (0.48, 0.43, 0.62), skin)
uv("Hair cap", (0, 0.02, 4.38), (0.52, 0.46, 0.39), hair)
for i, x in enumerate([-0.34, -0.17, 0.0, 0.17, 0.34]):
    uv("Hair clump %02d" % i, (x, -0.32, 4.32 - abs(x) * 0.20),
       (0.15, 0.16, 0.34 if i in (1, 2, 3) else 0.25), hair)

# Eyes and coat details.
for x in (-0.19, 0.19):
    uv("Eye", (x, -0.405, 4.06), (0.055, 0.035, 0.075), dark)
uv("Coat collar", (0, -0.33, 3.32), (0.34, 0.12, 0.22), trim)
uv("Belt", (0, -0.005, 2.15), (0.52, 0.39, 0.09), trim)

# Arms: separate pivot empties allow a simple swing animation.
arm_pivots = []
for side in (-1, 1):
    pivot = bpy.data.objects.new("Arm pivot %s" % side, None)
    bpy.context.collection.objects.link(pivot)
    pivot.location = (side * 0.56, 0, 3.18)
    arm_pivots.append((pivot, side))
    upper = cylinder_between("Sleeve upper", (side * 0.56, 0, 3.18),
        (side * 0.78, 0, 2.55), 0.17, coat)
    lower = cylinder_between("Sleeve cuff", (side * 0.78, 0, 2.55),
        (side * 0.84, -0.02, 2.22), 0.13, trim)
    hand = uv("Hand", (side * 0.84, -0.02, 2.15), (0.13, 0.12, 0.16), skin)
    # Parent arm pieces to pivot while preserving their world transforms.
    for obj in (upper, lower, hand):
        world = obj.matrix_world.copy()
        obj.parent = pivot
        obj.matrix_world = world

# Legs and boots.
leg_objects = []
for side in (-1, 1):
    hip = (side * 0.25, 0, 1.92)
    knee = (side * 0.29, 0, 1.05)
    ankle = (side * 0.30, -0.02, 0.28)
    thigh = cylinder_between("Coat leg", hip, knee, 0.20, coat)
    shin = cylinder_between("Leg", knee, ankle, 0.14, dark)
    boot = uv("Boot", (side * 0.30, -0.14, 0.16), (0.20, 0.34, 0.16), dark)
    leg_objects.extend([thigh, shin, boot])

# Ground.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.03))
bpy.context.object.name = "Ground"
bpy.context.object.data.materials.append(floor_mat)

# Animate a short arm-swing loop. This is a blockout animation, not a rig.
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 24
for pivot, side in arm_pivots:
    for frame, angle in ((1, -0.38 * side), (7, 0.38 * side),
                         (13, -0.38 * side), (19, 0.38 * side),
                         (25, -0.38 * side)):
        pivot.rotation_euler[1] = angle
        pivot.keyframe_insert(data_path="rotation_euler", frame=frame)
if scene.animation_data and scene.animation_data.action:
    for fc in scene.animation_data.action.fcurves:
        for key in fc.keyframe_points:
            key.interpolation = "SINE"

# Camera and lighting.
bpy.ops.object.camera_add(location=(6.2, -10.5, 5.2))
camera = bpy.context.object
camera.name = "Demo camera"
target = Vector((0, 0, 2.2))
camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.type = "ORTHO"
camera.data.ortho_scale = 6.2
scene.camera = camera

bpy.ops.object.light_add(type="AREA", location=(1, -5, 7))
key = bpy.context.object
key.name = "Key light"
key.data.energy = 850
key.data.shape = "DISK"
key.data.size = 5

scene.render.engine = "BLENDER_EEVEE_NEXT" if hasattr(bpy.types, "BLENDER_EEVEE_NEXT") else "BLENDER_EEVEE"
scene.render.resolution_x = 960
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = bpy.path.abspath("//goal10_character_demo.png")
scene.render.fps = 24
scene.frame_set(1)

# Save blend and render preview.
bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath("//goal10_character_demo.blend"))
bpy.ops.render.render(write_still=True)
print("Created goal10_character_demo.blend and goal10_character_demo.png")
