"""Recorded poses on MPFB bodies (the default rig). Each body is first set in MPFB's own T-pose; then every bone is given the turn
in space that its counterpart in the recording makes away from the recording's T-pose (bvhpose.Motion.deltas). So the recorded
swing and twist of each limb carry over whatever the two skeletons' proportions; the fingers keep MPFB's T-pose and are curled
afterwards. The recordings: CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu), BVH conversion by Bruce Hahne."""
import json, os
import bpy
import numpy as np
from mathutils import Matrix, Vector
import bvhpose

MOCAP = '/tmp/claude-0/s/927226695634/scratchpad/dl_cmu/bvh'
TPOSE = '/root/.config/blender/4.5/extensions/user_default/mpfb/data/poses/default_fk/t-pose.json'

MAPB = {'root': 'Hips', 'pelvis.L': 'Hips', 'pelvis.R': 'Hips',
        'spine05': 'LowerBack', 'spine04': 'LowerBack', 'spine03': 'Spine', 'spine02': 'Spine', 'spine01': 'Spine1',
        'neck01': 'Neck', 'neck02': 'Neck1', 'neck03': 'Neck1', 'head': 'Head'}
for s, S in (('L', 'Left'), ('R', 'Right')):
    MAPB.update({'upperleg01.' + s: S + 'UpLeg', 'upperleg02.' + s: S + 'UpLeg', 'lowerleg01.' + s: S + 'Leg',
                 'lowerleg02.' + s: S + 'Leg', 'foot.' + s: S + 'Foot',
                 'clavicle.' + s: S + 'Shoulder', 'shoulder01.' + s: S + 'Shoulder',
                 'upperarm01.' + s: S + 'Arm', 'upperarm02.' + s: S + 'Arm', 'lowerarm01.' + s: S + 'ForeArm',
                 'lowerarm02.' + s: S + 'ForeArm', 'wrist.' + s: S + 'Hand'})

_CACHE = {}


def motion(name):
    if name not in _CACHE:
        _CACHE[name] = bvhpose.Motion(os.path.join(MOCAP, name + '.bvh'))
    return _CACHE[name]


def tpose(rig):
    for pb in rig.pose.bones:
        pb.rotation_mode = 'XYZ'; pb.rotation_euler = (0.0, 0.0, 0.0); pb.location = (0.0, 0.0, 0.0); pb.scale = (1.0, 1.0, 1.0)
    tp = json.load(open(TPOSE))
    for n, v in tp['bone_rotations'].items():
        if n in rig.pose.bones:
            pb = rig.pose.bones[n]
            if len(v) == 4:
                pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = v
            else:
                pb.rotation_euler = v
    bpy.context.view_layer.update()


def depth(b):
    d = 0
    while b.parent:
        d += 1; b = b.parent
    return d


def apply_motion(rig, name, frame, mirror=False):
    """pose the rig as the recording at frame (its hips turned to face -Y); mirror: left and right exchanged"""
    m = motion(name)
    D = m.deltas(frame)
    if mirror:
        Mx = np.diag([-1.0, 1.0, 1.0])
        D2 = {}
        for n, d in D.items():
            n2 = n.replace('Left', '#').replace('Right', 'Left').replace('#', 'Right')
            if n2.startswith('LThumb'): n2 = 'R' + n2[1:]
            elif n2.startswith('RThumb'): n2 = 'L' + n2[1:]
            D2[n2] = Mx @ d @ Mx
        D = D2
    tpose(rig)
    pbs = rig.pose.bones
    MW3 = rig.matrix_world.to_3x3(); MWi3 = MW3.inverted()
    RT = {n: pbs[n].matrix.to_3x3().copy() for n in MAPB if n in pbs}
    for pb in sorted([pb for pb in pbs if pb.name in MAPB], key=lambda pb: depth(pb.bone)):
        Da = MWi3 @ Matrix(D[MAPB[pb.name]].tolist()) @ MW3
        R = Da @ RT[pb.name]
        bpy.context.view_layer.update()
        pb.matrix = Matrix.Translation(pb.head.copy()) @ R.to_4x4()
    bpy.context.view_layer.update()


def ground(rig, body, evaluated, real_mask, lift=0.0):
    """move the whole body so that its lowest real point is at z = lift"""
    co = evaluated(body)[0]
    zmin = float(co[real_mask][:, 2].min())
    pb = rig.pose.bones['root']
    MW = rig.matrix_world
    M = MW @ pb.matrix
    M.translation.z += lift - zmin
    pb.matrix = MW.inverted() @ M
    bpy.context.view_layer.update()
    return zmin
