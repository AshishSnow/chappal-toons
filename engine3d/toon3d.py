"""Chappal Toons 3D kit (Blender bpy, Dec 2026): original chibi family characters + a cosy living-room set,
built procedurally from smooth primitives (soft 3D / Pixar-like toy look: subsurface skin, glossy eyes with
two catch-lights, rounded shapes, warm key + cool window fill + rim light, depth of field).
Usage:  import toon3d as T; T.reset(); T.room(); kid = T.character('kid', (x, y)); T.camera(...); T.render(path)"""
import bpy, math, mathutils

V = mathutils.Vector


# ------------------------------------------------------------------ scene / materials
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 24
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Punchy'
    sc.view_settings.exposure = -0.6
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.fps = 30
    w = bpy.data.worlds.new('world'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.75, 0.82, 1.0, 1); bg.inputs[1].default_value = 0.25
    return sc


_MATS = {}


def mat(name, col, rough=0.5, sss=0.0, spec=0.5, emit=0.0, coat=0.0):
    key = (name, tuple(col), rough, sss, emit)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    import colorsys
    h_, l_, s_ = colorsys.rgb_to_hls(*col[:3]); col = colorsys.hls_to_rgb(h_, l_, min(1, s_ * 1.35)) if s_ > 0.15 else col[:3]
    b.inputs['Base Color'].default_value = (*col[:3], 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (1.0, 0.45, 0.3)
        b.inputs['Subsurface Scale'].default_value = 0.08
    if coat:
        b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.08
    if emit:
        b.inputs['Emission Color'].default_value = (*col[:3], 1); b.inputs['Emission Strength'].default_value = emit
    _MATS[key] = m
    return m


def _fin(o, m, smooth=True, parent=None, sub=0):
    if smooth:
        bpy.ops.object.shade_smooth()
    if sub:
        md = o.modifiers.new('sub', 'SUBSURF'); md.levels = sub; md.render_levels = sub
    o.data.materials.append(m)
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o


def sph(loc, r, m, s=(1, 1, 1), rot=(0, 0, 0), parent=None, seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, rotation=rot, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = s
    return _fin(o, m, parent=parent)


def box(loc, size, m, bevel=0.08, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 5; md.limit_method = 'NONE'
    return _fin(o, m, parent=parent)


def cyl(loc, r, h, m, rot=(0, 0, 0), parent=None, bevel=0.02, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 4; md.limit_method = 'ANGLE'
    return _fin(o, m, parent=parent)


def tube(pts, r, m, parent=None, res=12):
    """smooth round tube through points (eyebrows, mouths, arms, legs, handles)"""
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True; cu.resolution_u = res
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('tube', cu); bpy.context.collection.objects.link(o)
    o.data.materials.append(m)
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o


def empty(name, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o); o.location = loc
    return o


# ------------------------------------------------------------------ characters (original designs)
LOOKS = {
    'kid': dict(skin=(0.96, 0.70, 0.55), hair=(0.07, 0.05, 0.06), shirt=(0.16, 0.48, 0.98), pants=(0.98, 0.78, 0.2),
                shoe=(0.95, 0.25, 0.3), iris=(0.36, 0.2, 0.1), k=0.78, head=0.62, style='kid'),
    'dad': dict(skin=(0.86, 0.60, 0.44), hair=(0.06, 0.05, 0.06), shirt=(0.15, 0.68, 0.35), pants=(0.2, 0.27, 0.5),
                shoe=(0.42, 0.25, 0.15), iris=(0.3, 0.18, 0.1), k=1.0, head=0.6, style='dad'),
    'mom': dict(skin=(0.93, 0.66, 0.52), hair=(0.18, 0.08, 0.06), shirt=(0.58, 0.3, 0.95), pants=(0.22, 0.32, 0.62),
                shoe=(0.98, 0.45, 0.65), iris=(0.32, 0.18, 0.08), k=0.97, head=0.6, style='mom'),
    'uncle': dict(skin=(0.88, 0.62, 0.48), hair=(0.62, 0.62, 0.66), shirt=(0.9, 0.22, 0.28), pants=(0.25, 0.28, 0.36),
                  shoe=(0.25, 0.18, 0.12), iris=(0.25, 0.2, 0.15), k=1.03, head=0.6, style='uncle'),
}


def character(kind, loc=(0, 0), face_rot=0.0, expr='happy', arms='down'):
    """build a chibi character standing at loc (x, y) on the floor, facing -Y (the camera).
    expr: happy | grin | shock | angry | worried | smug ;  arms: down | ears | up | out"""
    L = LOOKS[kind]; k = L['k']
    root = empty(kind, (loc[0], loc[1], 0))
    skin = mat(kind + '_skin', L['skin'], 0.42, sss=0.25)
    shirt = mat(kind + '_shirt', L['shirt'], 0.7)
    pants = mat(kind + '_pants', L['pants'], 0.75)
    shoe = mat(kind + '_shoe', L['shoe'], 0.35, coat=0.4)
    hairm = mat(kind + '_hair', L['hair'], 0.38, coat=0.3)
    x0, y0 = loc
    P = lambda x, y, z: (x0 + x * k, y0 + y * k, z * k)
    # legs + shoes
    for sx in (-0.17, 0.17):
        cyl(P(sx, 0, 0.32), 0.12 * k, 0.42 * k, pants, parent=root, bevel=0.03)
        sph(P(sx, -0.06, 0.09), 0.15 * k, shoe, (1, 1.45, 0.72), parent=root)
    # body (pear) + belly
    sph(P(0, 0, 0.82), 0.4 * k, shirt, (1.0, 0.86, 1.08), parent=root)
    if kind == 'mom':
        sph(P(0, 0, 0.55), 0.42 * k, shirt, (1.08, 0.9, 0.55), parent=root)   # tunic flare
    # arms
    sh = {'down': [(0.36, 0, 1.05), (0.5, -0.04, 0.82), (0.5, -0.08, 0.6)],
          'ears': [(0.36, 0, 1.08), (0.62, -0.1, 1.3), (0.58, -0.12, 1.66)],
          'up': [(0.36, 0, 1.1), (0.55, -0.05, 1.45), (0.6, -0.05, 1.85)],
          'out': [(0.36, 0, 1.05), (0.62, -0.18, 1.0), (0.8, -0.35, 1.02)]}[arms]
    for sd in (-1, 1):
        pts = [P(sd * x, y, z) for x, y, z in sh]
        tube(pts, 0.11 * k, shirt, parent=root)
        hx, hy, hz = pts[-1]
        sph((hx, hy, hz), 0.105 * k, skin, parent=root)
    # head
    hz = 1.55 if kind != 'kid' else 1.5
    R = L['head']
    hc = V(P(0, 0, hz))
    sph(tuple(hc), R * k, skin, (1.0, 0.95, 0.92), parent=root, seg=64)
    for sd in (-1, 1):   # ears
        sph(tuple(hc + V((sd * R * 0.98 * k, 0.02, -0.02 * k))), 0.13 * k, skin, (0.55, 0.8, 1), parent=root)
    _face(hc, R * k, L, expr, root, kind)
    _hair(hc, R * k, L, hairm, root, kind)
    root.rotation_euler = (0, 0, face_rot)
    return root


def _face(hc, R, L, expr, root, kind):
    white = mat('eyewhite', (0.98, 0.98, 0.96), 0.12, coat=0.6)
    irisM = mat('iris_' + kind, L['iris'], 0.15, coat=0.8)
    pup = mat('pupil', (0.01, 0.01, 0.015), 0.1, coat=0.8)
    glint = mat('glint', (1, 1, 1), 0.2, emit=6.0)
    ink = mat('ink', (0.08, 0.04, 0.05), 0.5)
    lip = mat('mouth', (0.45, 0.08, 0.12), 0.4)
    tongue = mat('tongue', (0.95, 0.42, 0.45), 0.4, sss=0.2)
    blush = mat('blush', (1.0, 0.45, 0.5), 0.6)
    ew = {'shock': 1.18, 'angry': 1.0, 'smug': 1.0, 'worried': 1.05}.get(expr, 1.0)
    eh = {'smug': 0.62, 'angry': 0.82}.get(expr, 1.0)
    big = 1.15 if kind == 'kid' else 1.0
    for sd in (-1, 1):
        ex = hc + V((sd * R * 0.36, -R * 0.84, R * 0.06))
        er = R * 0.22 * big
        sph(tuple(ex), er * ew, white, (1, 0.55, 1.18 * eh), parent=root)
        ip = ex + V((sd * -0.01 * R, -er * 0.42, -er * 0.05))
        ir = er * (0.5 if expr != 'shock' else 0.36)
        sph(tuple(ip), ir, irisM, (1, 0.45, 1.12 * eh), parent=root)
        sph(tuple(ip + V((0, -ir * 0.22, 0))), ir * 0.55, pup, (1, 0.4, 1.12 * eh), parent=root)
        sph(tuple(ip + V((-ir * 0.4, -ir * 0.48, ir * 0.45))), ir * 0.26, glint, parent=root)
        sph(tuple(ip + V((ir * 0.35, -ir * 0.5, -ir * 0.4))), ir * 0.12, glint, parent=root)
        # brows
        by = hc.y - R * 0.86
        bz = hc.z + R * (0.42 if expr not in ('shock', 'worried') else 0.5)
        tilt = {'angry': -0.12, 'worried': 0.1, 'smug': -0.04}.get(expr, 0.0) * R
        bx0, bx1 = hc.x + sd * R * 0.2, hc.x + sd * R * 0.54
        tube([(bx0, by, bz + tilt * -1), ((bx0 + bx1) / 2, by - 0.02 * R, bz + 0.05 * R), (bx1, by + 0.06 * R, bz + tilt)],
             R * 0.045, ink if kind != 'uncle' else mat('greybrow', (0.55, 0.55, 0.58), 0.5), parent=root)
        # blush
        sph(tuple(hc + V((sd * R * 0.58, -R * 0.74, -R * 0.24))), R * 0.13, blush, (1, 0.3, 0.6), parent=root)
    # nose
    sph(tuple(hc + V((0, -R * 0.96, -R * 0.12))), R * 0.09, mat(kind + '_nose', L['skin'], 0.4, sss=0.25), (1.1, 0.8, 0.9), parent=root)
    # mouth
    mz = hc.z - R * 0.38; my = hc.y - R * 0.86
    if expr in ('happy', 'smug'):
        w = 0.2 if expr == 'happy' else 0.15
        tube([(hc.x - R * w, my, mz + 0.05 * R), (hc.x, my - 0.04 * R, mz - 0.06 * R), (hc.x + R * w, my + 0.01 * R, mz + 0.06 * R + (0.04 * R if expr == 'smug' else 0))],
             R * 0.035, ink, parent=root)
    elif expr in ('grin', 'shock', 'angry', 'worried'):
        s = {'grin': (0.26, 0.5, 0.18), 'shock': (0.14, 0.4, 0.22), 'angry': (0.24, 0.4, 0.16), 'worried': (0.16, 0.35, 0.09)}[expr]
        sph((hc.x, my + 0.02 * R, mz - 0.02 * R), R, lip, (s[0], 0.12, s[2]), parent=root)
        if expr in ('grin', 'shock'):
            sph((hc.x, my - 0.02 * R, mz - s[2] * R * 0.5), R * 0.5, tongue, (s[0] * 1.2, 0.12, s[2] * 0.6), parent=root)
        if expr in ('grin', 'angry'):   # teeth row
            sph((hc.x, my - 0.03 * R, mz + s[2] * R * 0.62), R, mat('teeth', (1, 1, 0.97), 0.25), (s[0] * 0.86, 0.1, 0.05), parent=root)
    if kind == 'dad' or kind == 'uncle':   # mustache
        mm = mat(kind + '_must', L['hair'] if kind == 'dad' else (0.55, 0.55, 0.58), 0.5)
        for sd in (-1, 1):
            sph((hc.x + sd * R * 0.15, my - 0.06 * R, mz + R * 0.17), R * 0.16, mm, (1.25, 0.45, 0.5), rot=(0, sd * 0.25, 0), parent=root)
    if kind == 'uncle':   # round glasses
        gm = mat('glasses', (0.3, 0.18, 0.12), 0.3)
        for sd in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(location=tuple(hc + V((sd * R * 0.36, -R * 0.95, R * 0.06))), rotation=(math.pi / 2, 0, 0),
                                             major_radius=R * 0.25, minor_radius=R * 0.025)
            _fin(bpy.context.object, gm, parent=root)


def _hair(hc, R, L, m, root, kind):
    if kind == 'kid':
        sph(tuple(hc + V((0, 0.06 * R, 0.3 * R))), R * 1.04, m, (1.0, 0.98, 0.78), parent=root)
        sph(tuple(hc + V((-0.18 * R, -0.62 * R, 0.6 * R))), R * 0.62, m, (1.35, 0.55, 0.42), rot=(0.55, 0.32, 0.12), parent=root)   # swoopy fringe
        sph(tuple(hc + V((0.42 * R, -0.62 * R, 0.52 * R))), R * 0.36, m, (1.1, 0.5, 0.5), rot=(0.5, -0.5, 0), parent=root)
        for sd in (-1, 1):
            sph(tuple(hc + V((sd * 0.84 * R, -0.12 * R, 0.12 * R))), R * 0.3, m, (0.55, 0.8, 1.15), parent=root)   # sideburn volume
        sph(tuple(hc + V((0.05 * R, 0.1 * R, 1.08 * R))), R * 0.18, m, (0.5, 0.5, 1.2), rot=(0.3, 0.4, 0), parent=root)   # cowlick
    elif kind == 'dad':
        sph(tuple(hc + V((0, 0.08 * R, 0.36 * R))), R * 1.03, m, (1.0, 0.98, 0.7), parent=root)
        sph(tuple(hc + V((0.2 * R, -0.6 * R, 0.66 * R))), R * 0.5, m, (1.3, 0.6, 0.45), rot=(0.4, -0.2, 0), parent=root)
    elif kind == 'mom':
        sph(tuple(hc + V((0, 0.08 * R, 0.28 * R))), R * 1.06, m, (1.02, 1.0, 0.8), parent=root)
        sph(tuple(hc + V((0, 0.55 * R, 1.0 * R))), R * 0.42, m, parent=root)           # bun
        for sd in (-1, 1):
            sph(tuple(hc + V((sd * 0.82 * R, -0.25 * R, -0.15 * R))), R * 0.32, m, (0.6, 0.7, 1.4), parent=root)   # side locks
        sph(tuple(hc + V((-0.25 * R, -0.68 * R, 0.62 * R))), R * 0.45, m, (1.4, 0.5, 0.5), rot=(0.3, 0.35, 0), parent=root)
        sph(tuple(hc + V((0.98 * R, -0.05 * R, -0.3 * R))), R * 0.07, mat('gold', (1, 0.78, 0.25), 0.2, coat=0.6), parent=root)  # earring
    elif kind == 'uncle':   # bald top, grey sides
        for sd in (-1, 1):
            sph(tuple(hc + V((sd * 0.86 * R, 0.15 * R, 0.05 * R))), R * 0.36, m, (0.6, 1.0, 0.9), parent=root)


# ------------------------------------------------------------------ set: cosy December living room
def room():
    wood = mat('floor', (0.72, 0.43, 0.24), 0.55)
    wall = mat('wall', (0.55, 0.72, 0.95), 0.85)
    trim = mat('trim', (1, 0.97, 0.9), 0.5)
    bpy.ops.mesh.primitive_plane_add(size=30); _fin(bpy.context.object, wood, smooth=False)
    # wood plank lines
    for j in range(-10, 11):
        box((j * 0.55, 0, 0.001), (0.012, 30, 0.002), mat('plank', (0.6, 0.34, 0.18), 0.6), bevel=0)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 3.2, 0), rotation=(math.pi / 2, 0, 0)); _fin(bpy.context.object, wall, smooth=False)
    box((0, 3.15, 0.25), (30, 0.1, 0.5), trim, 0.02)                                   # skirting
    box((0, 3.14, 1.0), (30, 0.06, 0.06), trim, 0.02)                                  # dado rail
    for j in range(-12, 13):                                                           # soft vertical stripes
        box((j * 0.7, 3.17, 2.2), (0.3, 0.02, 2.4), mat('stripe', (0.48, 0.65, 0.9), 0.9), 0)
    # window with snowy glow
    box((-2.6, 3.12, 2.1), (1.7, 0.12, 1.5), trim, 0.04)
    box((-2.6, 3.08, 2.1), (1.5, 0.1, 1.3), mat('sky', (0.75, 0.88, 1.0), 0.5, emit=2.2), 0)
    box((-2.6, 3.0, 2.1), (0.06, 0.1, 1.3), trim, 0.01); box((-2.6, 3.0, 2.1), (1.5, 0.1, 0.06), trim, 0.01)
    for sd in (-1, 1):                                                                 # curtains
        box((-2.6 + sd * 1.0, 3.0, 2.0), (0.32, 0.12, 1.9), mat('curtain', (0.98, 0.55, 0.3), 0.8), 0.1)
    # fireplace
    brick = mat('brick', (0.78, 0.35, 0.26), 0.8)
    box((0.9, 3.0, 0.75), (1.7, 0.45, 1.5), brick, 0.05)
    box((0.9, 2.78, 0.55), (0.95, 0.1, 0.85), mat('hearth', (0.12, 0.07, 0.06), 0.9), 0.04)
    box((0.9, 2.85, 1.55), (2.0, 0.6, 0.12), trim, 0.03)                               # mantel
    fire = mat('fire', (1.0, 0.55, 0.15), 0.5, emit=18)
    for j, (fx, fz, s) in enumerate(((0.75, 0.32, 0.16), (0.92, 0.36, 0.2), (1.08, 0.31, 0.14))):
        sph((fx, 2.75, fz), s, fire, (0.7, 0.5, 1.5))
    for j, col in enumerate(((0.9, 0.15, 0.2), (0.15, 0.6, 0.3), (0.2, 0.45, 0.95))):  # stockings
        x = 0.3 + 0.6 * j
        box((x, 2.62, 1.3), (0.16, 0.08, 0.36), mat('stock%d' % j, col, 0.8), 0.06)
        sph((x + 0.07, 2.62, 1.12), 0.1, mat('stock%d' % j, col, 0.8), (1.3, 0.6, 0.8))
        box((x, 2.6, 1.47), (0.2, 0.1, 0.08), trim, 0.03)
    for j in range(2):                                                                 # candles
        cyl((0.35 + 1.1 * j, 2.85, 1.73), 0.05, 0.26, trim)
        sph((0.35 + 1.1 * j, 2.85, 1.9), 0.03, mat('flame', (1, 0.7, 0.3), 0.5, emit=25), (0.8, 0.8, 1.6))
    # clock above the mantel
    cyl((0.9, 3.08, 2.35), 0.28, 0.06, trim, rot=(math.pi / 2, 0, 0))
    cyl((0.9, 3.04, 2.35), 0.24, 0.04, mat('clockface', (1, 1, 0.97), 0.4), rot=(math.pi / 2, 0, 0))
    # christmas tree
    tree = mat('tree', (0.1, 0.5, 0.25), 0.7)
    cyl((-1.3, 2.4, 0.2), 0.22, 0.4, mat('pot', (0.85, 0.2, 0.22), 0.4, coat=0.3))
    for j, (r, z) in enumerate(((0.75, 0.7), (0.6, 1.2), (0.42, 1.65), (0.25, 2.0))):
        bpy.ops.mesh.primitive_cone_add(radius1=r, depth=0.7, location=(-1.3, 2.4, z), vertices=48); _fin(bpy.context.object, tree)
    star = mat('star', (1, 0.85, 0.3), 0.3, emit=6)
    sph((-1.3, 2.4, 2.42), 0.1, star, (1, 0.6, 1))
    import random
    rnd = random.Random(3)
    cols = ((0.95, 0.2, 0.25), (1, 0.8, 0.2), (0.25, 0.6, 1), (1, 1, 1))
    for j in range(18):
        z = rnd.uniform(0.5, 1.9); r = 0.78 * (1 - (z - 0.3) / 2.0) + 0.02
        a = rnd.uniform(-2.6, -0.5)
        sph((-1.3 + r * math.cos(a), 2.4 + r * math.sin(a), z), 0.05, mat('bauble%d' % (j % 4), cols[j % 4], 0.2, coat=0.8, emit=0.6))
    # armchair
    chair = mat('chair', (0.36, 0.72, 0.7), 0.8)
    box((2.9, 2.2, 0.45), (1.2, 1.0, 0.5), chair, 0.15)
    box((2.9, 2.62, 1.0), (1.2, 0.3, 1.1), chair, 0.15)
    for sd in (-1, 1):
        box((2.9 + sd * 0.55, 2.2, 0.75), (0.25, 1.0, 0.5), chair, 0.12)
    box((2.75, 2.35, 0.85), (0.4, 0.15, 0.35), mat('cushion', (1, 0.8, 0.35), 0.8), 0.12, rot=(0.2, 0, 0.2))
    # rug
    cyl((0.3, 0.4, 0.01), 2.3, 0.02, mat('rug', (0.95, 0.45, 0.2), 0.9), bevel=0.0)
    cyl((0.3, 0.4, 0.02), 1.8, 0.02, mat('rug2', (1, 0.72, 0.3), 0.9), bevel=0.0)
    # plant in foreground-left
    cyl((-2.9, 0.9, 0.25), 0.25, 0.5, mat('pot2', (0.95, 0.95, 0.9), 0.4))
    leaf = mat('leaf', (0.2, 0.62, 0.3), 0.6)
    for j in range(7):
        a = j * 0.9
        sph((-2.9 + 0.22 * math.cos(a), 0.9 + 0.22 * math.sin(a), 0.75 + 0.07 * (j % 3)), 0.2, leaf, (0.55, 0.3, 1.2), rot=(0.5 * math.sin(a), 0.5 * math.cos(a), a))
    # string of fairy lights on the wall
    for j in range(16):
        t = j / 15; x = -3.4 + 6.8 * t; z = 3.05 - 0.25 * math.sin(math.pi * t)
        sph((x, 3.1, z), 0.045, mat('fl%d' % (j % 4), cols[j % 4], 0.2, emit=8))


def lights(warm=1.0):
    bpy.ops.object.light_add(type='AREA', location=(-2.2, -3.2, 4.2))
    k = bpy.context.object; k.data.energy = 650 * warm; k.data.size = 3.0; k.data.color = (1.0, 0.92, 0.82)
    k.rotation_euler = (math.radians(50), 0, math.radians(-35))
    bpy.ops.object.light_add(type='AREA', location=(-2.6, 2.6, 2.2))                    # window fill (cool)
    f = bpy.context.object; f.data.energy = 180; f.data.size = 1.5; f.data.color = (0.7, 0.82, 1.0)
    f.rotation_euler = (math.radians(-75), 0, math.radians(-150))
    bpy.ops.object.light_add(type='AREA', location=(2.5, 2.4, 3.0))                     # warm rim from behind-right
    r = bpy.context.object; r.data.energy = 450; r.data.size = 1.2; r.data.color = (1.0, 0.7, 0.45)
    r.rotation_euler = (math.radians(-55), 0, math.radians(140))
    bpy.ops.object.light_add(type='POINT', location=(0.9, 2.3, 0.5))                    # fireplace glow
    g = bpy.context.object; g.data.energy = 120; g.data.color = (1.0, 0.55, 0.2); g.data.shadow_soft_size = 0.4


def camera(loc, target, lens=40, focus=None, fstop=2.8):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object; c.data.lens = lens
    d = V(target) - V(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.dof.use_dof = True
    c.data.dof.focus_distance = focus or d.length
    c.data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = c
    return c


def render(path, samples=None):
    sc = bpy.context.scene
    if samples:
        sc.cycles.samples = samples
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
