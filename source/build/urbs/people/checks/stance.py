# stance.py: over a clip, each ankle's offset from its hip, to the side (outward +) and forward, mm, in the body's own frame
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; clip = a[0]; step = int(a[1]) if len(a) > 1 else 6
sc = bpy.context.scene; rig = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
for tr in rig.animation_data.nla_tracks:
    tr.mute = tr.name != clip
st = rig.animation_data.nla_tracks[clip].strips[0]; rows = []
W = lambda b: np.array(rig.matrix_world @ rig.pose.bones[b].head)
for f in range(int(st.frame_start), int(st.frame_end) + 1, step):
    sc.frame_set(f)
    sd = W('upperleg01.L') - W('upperleg01.R'); sd[2] = 0; sd /= np.linalg.norm(sd); fw = np.cross(sd, [0, 0, 1.0])
    out = []
    for s, sg in (('L', 1), ('R', -1)):
        d = W('foot.' + s) - W('upperleg01.' + s); out.append('%s side %+4.0f fwd %+4.0f' % (s, 1000 * sg * d @ sd, 1000 * d @ fw))
    gap = (W('foot.L') - W('foot.R')) @ sd
    rows.append('f%3d %s | feet apart %3.0f' % (f, ' | '.join(out), 1000 * gap))
print('STANCE', clip); print('\n'.join(rows))
