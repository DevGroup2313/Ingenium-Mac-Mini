/* The townspeople of the live city. Each person is one GLB file (the figure, its skeleton and its loops): real people photographed
   in 3D by Renderpeople and shared on Sketchfab under CC BY 4.0 (each named in the notices), fitted with MPFB 2's default skeleton
   (MakeHuman, CC0) and moved by loops of recorded human movement (the CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu:
   "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.";
   BVH conversion by Bruce Hahne). They are dressed as Herodotus says the Babylonians dressed (1.195): each garment cut from flat
   cloth and let fall onto the person in Blender's cloth simulation, then run through each loop, so that it hangs, swings and folds
   as the person moves. What the cloth does beyond following the bones is kept as a few blend shapes per garment, which each loop
   plays with the skeleton. The note beside each file gives every loop's length and, for the walks, the pace its feet keep.

   add({src, x, z, yaw, clip, t}) stands a person at a place; add({src, path: [[x, z], ...], pace, clip: 'walk'}) sets one walking
   a closed round through those points, at the pace of the loop (so the feet do not slide), turning smoothly at the corners.
   src is a URL (checks) or an ArrayBuffer (the app's embedded copies). update(dt, eye) moves everyone on (those far from the eye are
   hidden and wait); hold(true) keeps each one still at its own time t; step(dt) moves everyone on by dt even while held (for checks
   drawn frame by frame); near(p, r) says whether anyone is within r metres of p (their shadows then need drawing again). */
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import * as SkeletonUtils from 'three/examples/jsm/utils/SkeletonUtils.js';

const TURN = 2.4;                      /* the fastest a walker turns, radians a second */
const FAR = 140;                       /* beyond this a person is not drawn, and waits */

/* the soft dark patch on the ground under each person: the light the body keeps from the ground near the feet */
function footShade() {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, 'rgba(0,0,0,0.62)'); r.addColorStop(0.45, 'rgba(0,0,0,0.34)'); r.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2,
    polygonOffsetUnits: -2, toneMapped: false, fog: true });
}

export function makePeople({ scene, groundAt }) {
  /* the figures come packed (meshopt, with their points held as whole numbers): a third of the bytes, unpacked here as they load */
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const cache = new Map();            /* one loaded copy per source; each person is a clone with its own skeleton */
  const folk = [];
  const shadeM = footShade(), shadeG = new THREE.PlaneGeometry(0.95, 0.75).rotateX(-Math.PI / 2);
  let held = false;

  function load(src) {
    if (!cache.has(src)) {
      const got = typeof src === 'string' ? loader.loadAsync(src) : new Promise((res, rej) => loader.parse(src, '', res, rej));
      cache.set(src, got.then(gl => { settle(gl.scene); return gl; }));
    }
    return cache.get(src);
  }

  /* cloth as this city's light shows it: its dyes a little deeper, as the city's curve lifts the middle tones that Blender's left where
     they were; the undyed whites taken down further (under this sun the whiter ones lost the shade of their folds to glare). The
     sheen of wool and linen kept, but in the cloth's own colour, taken from its own picture, and rough (tinted from the material's
     plain colour, which for a pictured cloth is white, it lay on the red wool as a pale satin glow); the shade of each fold comes with
     the figure, as the colour of its points (?sheen=0 for checks) */
  const DEEPER = { wool_tunic: 0.8, dress: 0.82, linen_tunic: 0.88, white_mantle: 0.8, mantle: 0.82, turban: 0.86, veil: 0.86,
    wool_tunic_band: 0.8, dress_band: 0.82 };
  /* (the wound linen of the headdress without sheen: on its small round wraps the soft glow at the edges read as fur) */
  const SHEEN = { wool_tunic: 0.4, dress: 0.4, white_mantle: 0.25, mantle: 0.25, linen_tunic: 0.18, turban: 0, veil: 0.22,
    wool_tunic_band: 0.4, dress_band: 0.4 };
  const SHEEN_K = (() => { const q = new URLSearchParams(location.search).get('sheen'); return q == null ? 1 : Math.max(0, +q || 0); })();
  const CHECK = new URLSearchParams(location.search);       // for checks: ?vc=0 without the folds' shade, ?nmap=0 without the weave's relief
  const NO_VC = CHECK.get('vc') === '0', NO_NMAP = CHECK.get('nmap') === '0', NO_CAST = CHECK.get('pshadow') === '0';
  function settle(root) {
    const seen = new Set();
    root.traverse(o => {
      if (!o.isMesh) return;
      for (const m of Array.isArray(o.material) ? o.material : [o.material]) {
        if (!m || seen.has(m)) continue;
        seen.add(m);
        const k = DEEPER[m.name];
        if (k) { m.color.multiplyScalar(k); m.roughness = Math.max(m.roughness, 0.9); }
        if ('sheen' in m) {
          m.sheen = (SHEEN[m.name] || 0) * SHEEN_K;
          if (m.sheen) {
            m.sheenColor.copy(m.color).multiplyScalar(0.9); m.sheenColorMap = m.map || null;
            m.sheenRoughness = 0.85; m.sheenRoughnessMap = null;
          }
        }
        m.envMapIntensity = k ? 0.6 : 0.8;
        if (k && NO_VC) m.vertexColors = false;
        if (k && NO_NMAP) m.normalMap = null;
        m.needsUpdate = true;
      }
    });
  }

  function ground(x, z, y0) {
    const y = groundAt(x, 60, z, 80);
    return y ?? y0 ?? 0;
  }

  /* where a walker is on its round, and which way the round goes there */
  const P = new THREE.Vector3(), T = new THREE.Vector3();
  function placeWalker(f, dt) {
    const L = f.curve.getLength();
    const u = (((f.s % L) + L) % L) / L;
    f.curve.getPointAt(u, P); f.curve.getTangentAt(u, T);
    f.o.position.set(P.x, ground(P.x, P.z, f.o.position.y), P.z);
    const want = Math.atan2(T.x, T.z);                       /* a person faces +z when yaw is 0 */
    if (f.yaw == null || !dt) f.yaw = want;
    else {
      let d = want - f.yaw; d = Math.atan2(Math.sin(d), Math.cos(d));
      f.yaw += Math.max(-TURN * dt, Math.min(TURN * dt, d));
    }
    f.o.rotation.y = f.yaw;
  }

  async function add(p) {
    const gl = await load(p.src);
    const o = SkeletonUtils.clone(gl.scene);
    o.traverse(m => {
      if (m.isMesh) {
        m.castShadow = !NO_CAST; m.receiveShadow = true;
        m.frustumCulled = false;                      /* a skinned body's bounds are its rest pose's; it moves beyond them */
      }
    });
    const shade = new THREE.Mesh(shadeG, shadeM); shade.position.y = 0.012; shade.renderOrder = 1;
    o.add(shade);
    scene.add(o);
    const mixer = new THREE.AnimationMixer(o);
    const clip = gl.animations.find(a => a.name === p.clip) || gl.animations[0];
    const act = mixer.clipAction(clip);
    const k = p.rate || 1;                            /* a little faster or slower than the recording, pace kept in step */
    act.timeScale = k; act.play();
    const f = { o, mixer, act, t: p.t || 0, spec: p, curve: null, s: 0, speed: 0, yaw: null, waiting: 0 };
    if (p.path && p.path.length > 2) {
      f.curve = new THREE.CatmullRomCurve3(p.path.map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal', 0.5);
      f.speed = (p.pace || 1) * k;
      f.s = p.s || 0;
      placeWalker(f, 0);
    } else {
      o.position.set(p.x, p.y ?? ground(p.x, p.z), p.z);
      o.rotation.y = p.yaw || 0;
    }
    mixer.setTime(f.t);
    folk.push(f);
    return f;
  }

  function move(dt, eye) {
    for (const f of folk) {
      const far = eye ? f.o.position.distanceToSquared(eye) > FAR * FAR : false;
      f.o.visible = !far;
      if (far) { f.waiting += dt; continue; }                /* the time a far person waited is made up when seen again */
      const d = dt + f.waiting; f.waiting = 0;
      f.mixer.update(d);
      if (f.curve) { f.s += f.speed * d; placeWalker(f, d); }
    }
  }

  function update(dt, eye) {
    if (held || !folk.length) return false;
    move(dt, eye);
    return true;
  }

  function step(dt) { move(dt, null); }

  function hold(on) {
    held = !!on;
    if (held) for (const f of folk) f.mixer.setTime(f.t);
  }

  function near(p, r) {
    for (const f of folk) if (f.o.visible && f.o.position.distanceToSquared(p) < r * r) return true;
    return false;
  }

  /* by Night the patch under the feet is fainter (the light comes from the lamps and the moon, not one bright sky) */
  function look(l) { shadeM.opacity = l === 'night' ? 0.55 : 1; }

  function clear() {
    for (const f of folk) { f.mixer.stopAllAction(); scene.remove(f.o); }
    folk.length = 0;
  }

  return { add, update, step, hold, near, look, clear, folk };
}
