"""Poses from recorded human movement: the CMU Graphics Lab Motion Capture Database, in the BVH conversion by Bruce Hahne
(MotionBuilder-friendly; each file's first frame is a T-pose facing +Z, Y up). CMU: "This data is free for use in research and
commercial projects worldwide"; acknowledgement asked: "The data used in this project was obtained from mocap.cs.cmu.edu. The
database was created with funding from NSF EIA-0196217." (READMEFIRST.txt of the conversion). Plain numpy, no Blender.

    m = Motion(path)
    G, P = m.fk(frame)            # world rotations (3x3) and positions of every joint, in the file's axes (Y up)
    D = m.deltas(frame)           # each joint's turn in space away from the T-pose of frame 0, in Blender's axes (Z up, facing -Y)
"""
import math
import numpy as np

# the file's axes (Y up, facing +Z) to Blender's (Z up, facing -Y): x -> x, y -> z, z -> -y (a proper rotation)
C = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]])


def _rot(axis, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    if axis == 'X':
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'Y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


class Motion:
    def __init__(self, path):
        toks = open(path, encoding='utf-8', errors='replace').read().split()
        self.names, self.parent, self.offset, self.chans = [], [], [], []
        i, stack, last = 0, [], -1
        while toks[i] != 'MOTION':
            t = toks[i]
            if t in ('ROOT', 'JOINT'):
                self.names.append(toks[i + 1]); self.parent.append(stack[-1] if stack else -1)
                self.offset.append(None); self.chans.append([]); last = len(self.names) - 1; i += 2
            elif t == 'End':                       # End Site: a leaf with an offset only
                self.names.append(self.names[stack[-1]] + '_end'); self.parent.append(stack[-1])
                self.offset.append(None); self.chans.append([]); last = len(self.names) - 1; i += 2
            elif t == '{':
                stack.append(last); i += 1
            elif t == '}':
                stack.pop(); i += 1
            elif t == 'OFFSET':
                self.offset[last] = np.array([float(x) for x in toks[i + 1:i + 4]]); i += 4
            elif t == 'CHANNELS':
                n = int(toks[i + 1]); self.chans[last] = toks[i + 2:i + 2 + n]; i += 2 + n
            else:
                i += 1
        nf = int(toks[i + 2]); self.dt = float(toks[i + 5]); vals = np.array([float(x) for x in toks[i + 6:]])
        nc = sum(len(c) for c in self.chans)
        self.frames = vals[:nf * nc].reshape(nf, nc)
        self.index = {n: k for k, n in enumerate(self.names)}

    def fk(self, f):
        row = self.frames[f]
        G, P, c = [None] * len(self.names), [None] * len(self.names), 0
        for k, (p, off, ch) in enumerate(zip(self.parent, self.offset, self.chans)):
            R, T = np.eye(3), off.copy()
            for name in ch:
                v = row[c]; c += 1
                if name.endswith('position'):         # the root's place (a position channel stands in for the offset)
                    T['XYZ'.index(name[0])] = v
                else:
                    R = R @ _rot(name[0], v)
            if p < 0:
                G[k], P[k] = R, T
            else:
                G[k] = G[p] @ R; P[k] = P[p] + G[p] @ T
        return G, P

    def deltas(self, f, face=True):
        """each joint's world rotation at frame f relative to its world rotation in the T-pose (frame 0), in Blender's axes;
        face: turned about the vertical so that the hips face as they do in the T-pose (-Y)"""
        G0, _ = self.fk(0); G, P = self.fk(f)
        D = {}
        for n, k in self.index.items():
            D[n] = C @ (G[k] @ G0[k].T) @ C.T
        if face:
            h = D[self.names[0]]
            fwd = h @ np.array([0.0, -1.0, 0.0])           # where the hips' front now points
            yaw = math.atan2(fwd[0], -fwd[1])             # 0 when it points to -Y
            c, s = math.cos(-yaw), math.sin(-yaw)
            Y = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
            # the sign: rotate so that fwd goes back to -Y
            if np.dot(Y @ fwd, np.array([0.0, -1.0, 0.0])) < np.dot(Y.T @ fwd, np.array([0.0, -1.0, 0.0])):
                Y = Y.T
            for n in D:
                D[n] = Y @ D[n]
        return D

    def positions(self, f):
        """joint positions in Blender's axes (metres, if the file's units are taken as about 1/18 m: only the shape matters)"""
        _, P = self.fk(f)
        return {n: C @ P[k] for n, k in self.index.items()}
