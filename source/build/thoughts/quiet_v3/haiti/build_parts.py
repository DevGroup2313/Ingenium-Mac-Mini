"""Parts for buildings seen from one to six kilometres (Blender 4.5): prisms from footprints, boxes, roofs, domes, windows."""
import bpy, bmesh, math
from mathutils import Vector, Matrix


class Mesh:
    """collects parts as (bmesh, material) and makes one object with a slot for each material"""
    def __init__(self, name):
        self.name = name; self.parts = []

    def add(self, bm, mat):
        self.parts.append((bm, mat)); return bm

    def done(self, coll, loc=(0, 0, 0), rot=0.0, smooth=False):
        me = bpy.data.meshes.new(self.name); big = bmesh.new(); mats = []
        for bm, m in self.parts:
            if m not in mats:
                mats.append(m)
            tmp = bpy.data.meshes.new("_t"); bm.to_mesh(tmp); bm.free()
            for p in tmp.polygons:
                p.material_index = mats.index(m); p.use_smooth = smooth
            big.from_mesh(tmp); bpy.data.meshes.remove(tmp)
        big.to_mesh(me); big.free()
        for m in mats:
            me.materials.append(m)
        o = bpy.data.objects.new(self.name, me); coll.objects.link(o)
        o.location = loc; o.rotation_euler = (0, 0, rot)
        return o


def prism(poly, z0, z1, taper=0.0):
    """a solid from a footprint (list of (x, y), counter-clockwise) between heights z0 and z1; taper moves the top inward (metres)"""
    bm = bmesh.new()
    n = len(poly)
    cx = sum(p[0] for p in poly) / n; cy = sum(p[1] for p in poly) / n
    lo = [bm.verts.new((x, y, z0)) for x, y in poly]
    hi = []
    for x, y in poly:
        dx, dy = x - cx, y - cy; d = math.hypot(dx, dy) or 1.0
        k = max(0.0, (d - taper) / d)
        hi.append(bm.verts.new((cx + dx * k, cy + dy * k, z1)))
    bm.faces.new(list(reversed(lo))); bm.faces.new(hi)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def box(cx, cy, z0, sx, sy, sz, yaw=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((cx, cy, z0 + sz / 2)) @ Matrix.Rotation(yaw, 4, 'Z'), verts=bm.verts)
    return bm


def gable_roof(cx, cy, z0, sx, sy, h, yaw=0.0, over=0.4):
    """a pitched roof over a box sx by sy (the ridge along x)"""
    bm = bmesh.new(); hx, hy = sx / 2 + over, sy / 2 + over
    v = [bm.verts.new(p) for p in ((-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0), (-hx, 0, h), (hx, 0, h))]
    bm.faces.new((v[0], v[1], v[5], v[4])); bm.faces.new((v[2], v[3], v[4], v[5]))
    bm.faces.new((v[0], v[4], v[3])); bm.faces.new((v[1], v[2], v[5])); bm.faces.new((v[3], v[2], v[1], v[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((cx, cy, z0)) @ Matrix.Rotation(yaw, 4, 'Z'), verts=bm.verts)
    return bm


def hip_roof(cx, cy, z0, sx, sy, h, yaw=0.0, over=0.3):
    bm = bmesh.new(); hx, hy = sx / 2 + over, sy / 2 + over; r = max(0.0, hx - hy)
    v = [bm.verts.new(p) for p in ((-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0), (-r, 0, h), (r, 0, h))]
    bm.faces.new((v[0], v[1], v[5], v[4])); bm.faces.new((v[2], v[3], v[4], v[5]))
    bm.faces.new((v[0], v[4], v[3])); bm.faces.new((v[1], v[2], v[5])); bm.faces.new((v[3], v[2], v[1], v[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((cx, cy, z0)) @ Matrix.Rotation(yaw, 4, 'Z'), verts=bm.verts)
    return bm


def cone_roof(cx, cy, z0, r, h, seg=14):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=0.05, depth=h)
    bmesh.ops.translate(bm, vec=(cx, cy, z0 + h / 2), verts=bm.verts)
    return bm


def cylinder(cx, cy, z0, r, h, seg=16, r_top=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r_top is None else r_top, depth=h)
    bmesh.ops.translate(bm, vec=(cx, cy, z0 + h / 2), verts=bm.verts)
    return bm


def dome(cx, cy, z0, r, seg=20, rings=8, rise=1.0):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings * 2, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
    for v in bm.verts:
        v.co.z *= rise
    bmesh.ops.translate(bm, vec=(cx, cy, z0), verts=bm.verts)
    return bm


def windows_on(face_p0, face_p1, z0, z1, cols, rows, w, h, depth=0.12, arch=False):
    """dark window panels on a wall from p0 to p1 (x, y), between heights z0 and z1, standing a little out of the wall plane;
    returns a bmesh of thin boxes (their material: dark glass or a lamp)"""
    p0, p1 = Vector((face_p0[0], face_p0[1], 0)), Vector((face_p1[0], face_p1[1], 0))
    d = p1 - p0; L = d.length; u = d / L; n = Vector((u.y, -u.x, 0))
    bm = bmesh.new()
    for r in range(rows):
        zc = z0 + (z1 - z0) * (r + 0.5) / rows
        for c in range(cols):
            t = L * (c + 0.5) / cols
            ctr = p0 + u * t + n * (depth * 0.5)
            q = bmesh.new(); bmesh.ops.create_cube(q, size=1.0)
            bmesh.ops.scale(q, vec=(w, depth, h), verts=q.verts)
            ang = math.atan2(u.y, u.x)
            bmesh.ops.transform(q, matrix=Matrix.Translation((ctr.x, ctr.y, zc)) @ Matrix.Rotation(ang, 4, 'Z'), verts=q.verts)
            me = bpy.data.meshes.new("_w"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return bm


def merge(*bms):
    out = bmesh.new()
    for b in bms:
        me = bpy.data.meshes.new("_m"); b.to_mesh(me); b.free(); out.from_mesh(me); bpy.data.meshes.remove(me)
    return out
