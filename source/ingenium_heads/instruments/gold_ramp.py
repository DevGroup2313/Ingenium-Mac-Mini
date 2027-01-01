"""gold_ramp.py : the gold of the same brightness (Ingenium 9.18, 1 January 2027), read by metal.py and patch_metal_live.py.

GRAMP gives, for silver's brightness from 0 to 1 in 33 steps, the gold of the pictures at that brightness (0 to 255), by Day (d) and by
Night (n). Measured from ing_matcap.py's two spheres (ING_METAL=gold and the silver recipe, 256 pixels, cut as patch_r290_matcap.py cuts
them): each pixel's silver brightness paired with the gold at the same pixel, the pairs averaged in 33 steps and smoothed; below the
darkest silver seen, the darkest gold scaled toward black; at Night, a step where the lamps made the gold dip held level."""
GRAMP = {
    "d": [[0,0,0],[8,6,3],[15,11,6],[23,17,9],[31,22,12],[39,28,15],[46,33,18],[54,39,21],[62,44,23],[69,50,26],[77,55,29],[85,61,32],[92,66,35],[98,70,36],[104,75,38],[111,80,40],[117,84,43],[125,91,47],[136,100,54],[148,111,62],[159,122,72],[166,129,80],[170,133,83],[177,141,91],[185,150,102],[192,158,112],[199,167,124],[208,179,141],[220,195,163],[229,207,179],[233,212,186],[241,225,205],[254,250,241]],
    "n": [[0,0,0],[13,7,3],[24,13,6],[31,18,9],[38,23,11],[44,28,14],[52,34,17],[63,41,21],[75,51,27],[88,61,34],[96,67,37],[102,71,39],[109,76,42],[119,84,48],[129,93,56],[141,104,66],[153,116,77],[166,129,92],[178,140,105],[182,146,110],[187,153,114],[190,157,116],[191,159,118],[193,160,119],[195,162,121],[196,164,122],[207,178,140],[217,191,160],[228,206,179],[239,222,201],[249,237,221],[254,248,237],[255,255,252]],
}
