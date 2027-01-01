"""cut720.py FILMS_DIR CUTS_DIR [LAND_FALLS_DIR]: the Yosemite Upper Falls film's water, cut from its rock by land_falls.py's own cut, from Wikimedia Commons' 720p copy
(its positions, given for the 3840-point original, scaled by a third), kept smaller (s) for the valley's side falls."""
import os, sys
os.environ['FALLS_FILMS'], os.environ['FALLS_CUTS'] = sys.argv[1], sys.argv[2]   # the film (yosemite_720p.webm: Wikimedia Commons' 720p copy); where the cut goes
sys.path.insert(0, sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender'))   # land_falls.py's folder (Carpe-Diem-Gift's source/quiet_screen_v3/blender)
import land_falls as LF
k = 1.0 / 3.0
f = LF.FILMS['yosemite']
f['file'] = 'yosemite_720p.webm'
f['box'] = (340, 198, 284, 364)   # the recorded box scaled by a third, each side made even, so the frames read whole
f['lip'] = tuple(v * k for v in f['lip'])
f['rock'] = ((660, 234, 140), (478, 214, 88))   # the recorded still rock, scaled by a third, their box made even
f['floor'] = tuple(tuple(v * k for v in p) for p in f['floor'])
f['still'] = tuple(v * k for v in f['still'])
f['s'] = float(os.environ.get('SIDE_S', '0.66'))
f['wide'] = 3
LF.cut('yosemite')
# (its result, kept beside this file as yosemite_side.npz, is what side_falls.py lays into the valley)
