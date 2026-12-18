/* Urbs: Babylon to walk in, made from the same Blender city as Phaistos's Home header (babylon7.py; tools/export_city.py and
   tools/prep_city.py turn it into the buffers read here). three.js draws it live: by Day the sun behind the eye's left and the
   header's own sky (baked in Blender: the same light), by Night the moon, stars that keep still, and the lamps; real shadows; the river; the palms stirring in the wind.
   three-mesh-bvh keeps the walker on the ground and out of the walls.
   The owner's words on the last street (18 December 2026): "weird moving things", "the shimmering lights look really creepy",
   "the floating weird black things". So nothing moves here but the palms in the wind and the river's surface, both slow; no
   birds, bats, dust or smoke; the lamps burn steady; fine patterns fade before they can shimmer. */
import * as THREE from 'three';
import { MeshBVH, acceleratedRaycast } from 'three-mesh-bvh';
import { gunzipSync } from 'fflate';

THREE.Mesh.prototype.raycast = acceleratedRaycast;

/* numbers a check may set in the page's address (?ds=5 and so on); nothing else reads them */
const Q = new URLSearchParams(location.search);
const qn = (k, d) => { const v = parseFloat(Q.get(k)); return Number.isFinite(v) ? v : d; };

/* Blender's AgX with its look "Medium High Contrast", as the header was rendered (babylon7.py): three's AgX, and before its curve
   the look's contrast of 1.2 in AgX's log space about middle grey (Blender's config.ocio: GradingPrimary, log, pivot -0.2).
   After the curve, a milder form of AgX's own look "Punchy" (a power on the curve's output and a saturation about its luminance, as in
   Benjamin Wrensch's minimal AgX): the middle tones deeper and the colours fuller, the highlights kept, so the city is not pale */
const GRADE = { pow: qn('gp', 1.3), sat: qn('gs', 1.38) };
/* the copy that shows no purple (window.STREET_GRADE "nopurple", or ?grade=nopurple for a check), for an app whose owner asked for none:
   the last step of the picture turns every colour in purple's hues (230 to 332 degrees, read as the screen shows it) to a clear blue
   with the same strongest and weakest channels (the indigo side) or to its own grey (the mauve side), once after the curve and again
   after the haze is laid over, with a margin that grows as the colour grows faint, so that rounding to whole numbers cannot carry a
   colour back into purple. A colour outside those hues is left exactly as it was */
const NOPURPLE = window.STREET_GRADE === 'nopurple' || Q.get('grade') === 'nopurple';
const NP_GLSL = /* glsl */`
#ifndef NP_FUNCS
#define NP_FUNCS
vec3 npEnc( vec3 c ) { c = clamp( c, 0.0, 1.0 ); return mix( c * 12.92, 1.055 * pow( c, vec3( 1.0 / 2.4 ) ) - 0.055, step( vec3( 0.0031308 ), c ) ); }
vec3 npDec( vec3 s ) { s = clamp( s, 0.0, 1.0 ); return mix( s / 12.92, pow( ( s + 0.055 ) / 1.055, vec3( 2.4 ) ), step( vec3( 0.04045 ), s ) ); }
vec3 npShown( vec3 s ) {
	s = clamp( s, 0.0, 1.0 );
	float mx = max( s.r, max( s.g, s.b ) ), mn = min( s.r, min( s.g, s.b ) ), c = mx - mn;
	if ( c * 255.0 < 2.0 ) return s;
	float h = mx == s.r ? 60.0 * mod( ( s.g - s.b ) / c, 6.0 ) : ( mx == s.g ? 60.0 * ( ( s.b - s.r ) / c + 2.0 ) : 60.0 * ( ( s.r - s.g ) / c + 4.0 ) );
	float m = 62.0 / max( c * 255.0, 1.0 ), lo = 229.0 - m, hi = 333.0 + m;
	if ( h < lo - 5.0 || h > hi + 5.0 ) return s;
	if ( h < 290.0 ) return mix( s, vec3( mn, mn + 0.4333 * c, mx ), smoothstep( lo - 5.0, lo, h ) );
	return mix( s, vec3( dot( s, vec3( 0.2126, 0.7152, 0.0722 ) ) ), 1.0 - smoothstep( hi, hi + 5.0, h ) );
}
#endif
`;
if (NOPURPLE) {
  THREE.ShaderChunk.fog_pars_fragment = NP_GLSL + THREE.ShaderChunk.fog_pars_fragment;
  const ff = 'gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );';
  if (THREE.ShaderChunk.fog_fragment.includes(ff))
    THREE.ShaderChunk.fog_fragment = THREE.ShaderChunk.fog_fragment.replace(ff, ff + '\n\tgl_FragColor.rgb = npShown( gl_FragColor.rgb );');
  else console.warn('urbs: the haze step was not found; the grade is laid after the curve only');
}
THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace(
  'vec3 CustomToneMapping( vec3 color ) { return color; }', (NOPURPLE ? NP_GLSL : '') + /* glsl */`vec3 CustomToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3( vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ), vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 ) );
	const mat3 AgXOutsetMatrix = mat3( vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ), vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 ) );
	const float AgxMinEv = - 12.47393, AgxMaxEv = 4.026069, MidEv = - 2.4739311;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = log2( max( color, 1e-10 ) );
	color = ( color - MidEv ) * 1.2 + MidEv;
	color = clamp( ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv ), 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	{ float l = dot( color, vec3( 0.2126, 0.7152, 0.0722 ) );
	  color = l + ${GRADE.sat.toFixed(3)} * ( pow( max( color, vec3( 0.0 ) ), vec3( ${GRADE.pow.toFixed(3)} ) ) - l ); }
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	${NOPURPLE ? 'color = npDec( npShown( npEnc( color ) ) );' : ''}
	return clamp( color, 0.0, 1.0 );
}`);
/* the same curve here, for the haze: three lays fog over the finished picture, so its colour is given as the picture shows it */
function toneJS(r, g, b, exposure) {
  const M = (m, v) => [m[0] * v[0] + m[3] * v[1] + m[6] * v[2], m[1] * v[0] + m[4] * v[1] + m[7] * v[2], m[2] * v[0] + m[5] * v[1] + m[8] * v[2]];
  const S2R = [0.6274, 0.0691, 0.0164, 0.3293, 0.9195, 0.0880, 0.0433, 0.0113, 0.8956];
  const R2S = [1.6605, -0.1246, -0.0182, -0.5876, 1.1329, -0.1006, -0.0728, -0.0083, 1.1187];
  const IN = [0.856627153315983, 0.137318972929847, 0.11189821299995, 0.0951212405381588, 0.761241990602591, 0.0767994186031903,
    0.0482516061458583, 0.101439036467562, 0.811302368396859];
  const OUT = [1.1271005818144368, -0.1413297634984383, -0.14132976349843826, -0.11060664309660323, 1.157823702216272, -0.11060664309660294,
    -0.016493938717834573, -0.016493938717834257, 1.2519364065950405];
  const sig = x => { const x2 = x * x, x4 = x2 * x2; return 15.5 * x4 * x2 - 40.14 * x4 * x + 31.96 * x4 - 6.868 * x2 * x + 0.4298 * x2 + 0.1191 * x - 0.00232; };
  let v = M(IN, M(S2R, [r * exposure, g * exposure, b * exposure]));
  v = v.map(c => sig(Math.min(1, Math.max(0, ((Math.log2(Math.max(c, 1e-10)) + 2.4739311) * 1.2 - 2.4739311 + 12.47393) / 16.5))));
  const l = 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
  v = v.map(c => l + GRADE.sat * (Math.pow(Math.max(0, c), GRADE.pow) - l));
  v = M(R2S, M(OUT, v).map(c => Math.pow(Math.max(0, c), 2.2)));
  const enc = c => { c = Math.min(1, Math.max(0, c)); return c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055; };
  return new THREE.Color(enc(v[0]), enc(v[1]), enc(v[2]));
}

const $ = id => document.getElementById(id);
const root = document.documentElement;
const EMBED = (typeof window.STREET_EMBED === 'object' && window.STREET_EMBED) || null;
const touch = matchMedia('(hover: none)').matches || Q.has('touch');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const DATA = window.URBS_DATA || {};
const UA = navigator.userAgent || '';
const weak = !Q.has('strong') && (touch || /Android|iPhone|iPad|Silk|Kindle|KF[A-Z]{2,4}/.test(UA) || (navigator.hardwareConcurrency || 8) <= 4 || Q.has('weak'));

/* ---------------------------------------------------------------- the look: Day or Night, following the app (or the page's theme) */
function themeLook() {
  const t = root.dataset.theme;
  if (t === 'dark') return 'night';
  if (t === 'light') return 'day';
  return matchMedia('(prefers-color-scheme: dark)').matches ? 'night' : 'day';
}
let look = EMBED ? (EMBED.look === 'night' ? 'night' : 'day')
  : (Q.get('look') === 'night' || Q.get('look') === 'day') ? Q.get('look') : themeLook();
root.dataset.look = look;
if (EMBED) root.classList.add('embed');

const canvas = $('urbs'), veil = $('veil'), bar = $('bar'), stage = $('stage'), hint = $('hint');
const kDay = $('k-day'), kNight = $('k-night'), kBack = $('k-back');
function leave() { try { parent.postMessage({ street: 'close' }, '*'); } catch (e) { /* nothing to hand back to */ } }
if (EMBED) {
  kBack.hidden = false;
  if (EMBED.back) kBack.querySelector('span').textContent = String(EMBED.back);
}
kBack.addEventListener('click', leave);
if (touch) { hint.querySelector('.mouse').hidden = true; hint.querySelector('.touchy').hidden = false; }

function progress(f, text) {
  bar.style.width = Math.round(Math.max(0.02, Math.min(1, f)) * 100) + '%';
  if (text) stage.textContent = text;
}
const nextFrame = () => new Promise(r => requestAnimationFrame(() => r()));

/* the still pictures: behind the veil while the city is put together, and in its place where it cannot be drawn live */
function stillSrc(l) { return (DATA.stills && DATA.stills[l]) || ('data/still_' + l + '.jpg'); }
$('veil-pic').style.backgroundImage = 'url("' + stillSrc(look) + '")';
let mode = 'boot';
function useStill(why) {
  mode = 'still';
  console.info('urbs: still pictures', why);
  try { if (renderer) renderer.setAnimationLoop(null); } catch (e) { /* gone already */ }
  cancelAnimationFrame(raf);
  canvas.hidden = true;
  hint.classList.add('gone');
  $('pad').hidden = true;
  $('still').hidden = false;
  $('still-img').src = stillSrc(look);
  $('why').textContent = why === 'lost' ? 'The live city stopped on this device, so its picture is shown.'
    : 'This device cannot draw the live city, so its picture is shown.';
  veil.classList.add('gone');
}

/* ---------------------------------------------------------------- reading the city's files */
function b64bytes(s) {
  if (typeof Uint8Array.fromBase64 === 'function') return Uint8Array.fromBase64(s);
  const bin = atob(s), n = bin.length, u = new Uint8Array(n);
  for (let i = 0; i < n; i++) u[i] = bin.charCodeAt(i);
  return u;
}
async function gunzip(u8) {
  if (!(u8[0] === 0x1f && u8[1] === 0x8b)) return u8;              // already opened on the way (a server may do that)
  if (typeof DecompressionStream === 'function') {
    try {
      const s = new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'));
      return new Uint8Array(await new Response(s).arrayBuffer());
    } catch (e) { /* fall back below */ }
  }
  return gunzipSync(u8);
}
async function bytesOf(name, file) {
  if (DATA[name]) return gunzip(b64bytes(DATA[name]));
  const r = await fetch('data/' + file);
  if (!r.ok) throw new Error('missing ' + file);
  return gunzip(new Uint8Array(await r.arrayBuffer()));
}
function view(buf, [off, len], Type) {
  const o = buf.byteOffset + off, n = len / Type.BYTES_PER_ELEMENT;
  if (o % Type.BYTES_PER_ELEMENT === 0) return new Type(buf.buffer, o, n);
  return new Type(buf.slice(off, off + len).buffer);
}
function loadImage(src) {
  return new Promise((res, rej) => {
    const im = new Image();
    im.decoding = 'async';
    im.onload = () => res(im);
    im.onerror = () => rej(new Error('picture ' + src.slice(0, 48)));
    im.src = src;
  });
}
const s2l = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
function meanOf(im) {
  const c = document.createElement('canvas'); c.width = c.height = 16;
  const g = c.getContext('2d'); g.drawImage(im, 0, 0, 16, 16);
  const d = g.getImageData(0, 0, 16, 16).data; let r = 0, gg = 0, b = 0;
  for (let i = 0; i < d.length; i += 4) { r += s2l(d[i]); gg += s2l(d[i + 1]); b += s2l(d[i + 2]); }
  const n = d.length / 4; return new THREE.Vector3(r / n, gg / n, b / n);
}

/* ---------------------------------------------------------------- settings */
const CFG = {
  eye: 1.62, radius: 0.32, stepUp: 0.55, drop: 2.6, walk: 2.7, run: 7.5,
  fov: 62, fovMin: 20, fovMax: 80, water: 0.45,
  start: { x: -57, z: -167, yaw: 0, pitch: 0.035 },
};
/* the places to go to at once (Blender's x, three's z = -y), each with the way it faces */
const PLACES = [
  { name: 'The Ishtar Gate', line: 'Blue glazed brick, its bulls and dragons', sign: 'gate', x: -57, z: -232, yaw: 0, pitch: 0.09 },
  { name: 'The Processional Way', line: 'The road of the New Year procession', sign: 'way', x: -57, z: -167, yaw: 0, pitch: 0.035 },
  { name: 'The river and the quay', line: 'The Euphrates, its boats and its walk', sign: 'river', x: -150, z: -156.5, yaw: -2.2, pitch: -0.02 },
  { name: 'The hanging gardens', line: 'Terraces of trees, as later writers tell', sign: 'palm', x: 63, z: -222, yaw: 0, pitch: 0.12 },
  { name: 'The great tower', line: 'Etemenanki, the temple tower', sign: 'tower', x: 52.5, z: -470, yaw: 0, pitch: 0.16 },
];
/* each place's sign, drawn small in the keys' glaze */
const SIGNS = {
  gate: '<path d="M3 21V8.2h5v1h8v-1h5V21h-6.2v-4.3a2.8 2.8 0 0 0-5.6 0V21z"/><path d="M3 6.3h1.4v1.5H3zM4.8 6.3h1.4v1.5H4.8zM6.6 6.3H8v1.5H6.6zM16 6.3h1.4v1.5H16zM17.8 6.3h1.4v1.5h-1.4zM19.6 6.3H21v1.5h-1.4z"/>',
  way: '<path d="M2.5 21L10.6 3.5h1.1L5.4 21zM21.5 21L13.4 3.5h-1.1L18.6 21z"/><path d="M11.55 4.6h.9l.15 2.1h-1.2zM11.3 9h1.4l.25 3.1h-1.9zM11 14.5h2l.35 4.9h-2.7z"/>',
  river: '<path d="M2 8.5c2.5 0 2.5-1.8 5-1.8s2.5 1.8 5 1.8 2.5-1.8 5-1.8 2.5 1.8 5 1.8v2.2c-2.5 0-2.5-1.8-5-1.8s-2.5 1.8-5 1.8-2.5-1.8-5-1.8-2.5 1.8-5 1.8zm0 6c2.5 0 2.5-1.8 5-1.8s2.5 1.8 5 1.8 2.5-1.8 5-1.8 2.5 1.8 5 1.8v2.2c-2.5 0-2.5-1.8-5-1.8s-2.5 1.8-5 1.8-2.5-1.8-5-1.8-2.5 1.8-5 1.8z"/>',
  palm: '<path d="M11.3 9.6h1.4l.9 11.4h-3.2z"/><path d="M12 9.8C9.6 6.6 6 6.2 3 7.6c3.2-.3 5.9.6 7.6 2.4C8.4 9.4 5.6 10.4 4 13c2.4-1.6 5.2-2.2 7.6-1.6zm0 0c2.4-3.2 6-3.6 9-2.2-3.2-.3-5.9.6-7.6 2.4 2.2-.6 5 .4 6.6 3-2.4-1.6-5.2-2.2-7.6-1.6zM12 9.6c-.6-2.6.2-5 2.2-6.6-.8 2.2-.9 4.4-.6 6.6z"/>',
  tower: '<path d="M10 3.5h4v3h2v3.5h2v3.5h2V21H4v-7.5h2V10h2V6.5h2z"/>',
};
function dirFrom(azDeg, elDeg) {        // babylon7.py's sun and moon (Blender: x right, y ahead, z up) in three's axes
  const az = azDeg * Math.PI / 180, el = elDeg * Math.PI / 180;
  return new THREE.Vector3(-Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el));
}
const LOOKS = {
  /* babylon7's own numbers: by Day its sun lamp (4.2, warm) and its sky (baked: sky_day.dat) at exposure 0; by Night its moon lamp
     (0.65, silver), its night sky's colour all round, exposure +0.6. The haze is the horizon's own colour, set once the sky is read */
  /* by Day the sun a little stronger than the header's and the sky's light from all round brought down to a measured share of it
     (skyShare of the sun's on level ground, with the glow round the sun taken out): the shade then reads as shade, the walls in it
     lit warm from the sunlit ground. The sky as seen keeps its glow, at bgI */
  /* since the sky is a photograph, the sun stands where the photograph's stood (its height set once the sky is read, the bearing the
     header's) and its light is the photograph's sun, a little warmed by the dust of the plain; the sky is drawn as bright against the
     sun as the photograph has it (skyK, from bgI 1), and its light from all round is skyShare of the sun's on level ground */
  day: { sun: dirFrom(116, 47.9), col: new THREE.Color(1.0, 0.95, 0.86), sunI: qn('ds', 5.2), envI: 1.0, exposure: qn('dx', 1.08),
    skyShare: qn('dr', 0.40), bgI: qn('db', 1.0), skyK: 1.0, ground: new THREE.Color(0.44, 0.36, 0.26),
    fog: new THREE.Color(0.80, 0.74, 0.64), fogD: 0.00042, clear: new THREE.Color(0.40, 0.48, 0.58), night: 0 },
  night: { sun: dirFrom(140, 47.9), col: new THREE.Color(0.62, 0.74, 1.0), sunI: 0.65, envI: 1.0, exposure: 1.516,
    fog: new THREE.Color(0.010, 0.016, 0.032), fogD: 0.0015, clear: new THREE.Color(0.006, 0.010, 0.022), night: 1 },
};
const SHADOW = weak ? 2048 : 4096, SHADOW_R = weak ? 115 : 150;
/* sharpness: up to 1.5 device pixels to the canvas pixel where the device has them (lowered at once if the frames run slow) */
const DPR_MAX = Math.min(window.devicePixelRatio || 1, weak ? 1.0 : qn('dpr', 1.5));
const FPS_MOVE = weak ? 40 : 60, FPS_REST = weak ? 24 : 30;

/* ---------------------------------------------------------------- shaders: the city */
const U = {
  uTime: { value: 0 }, uNight: { value: 0 }, uWin: { value: 1.7 }, uFlame: { value: 9.0 }, uSway: { value: reduce ? 0 : 1 },
  tPla: { value: null }, tPlaN: { value: null }, tBri: { value: null }, tBriN: { value: null }, tGla: { value: null }, tGlaN: { value: null },
  /* the floors, each from its own photograph, and each photograph's mean (so the floor's colour is set here, its grain from the picture) */
  tPav: { value: null }, tPavN: { value: null }, tEar: { value: null }, tEarN: { value: null }, tSoi: { value: null }, tSoiN: { value: null },
  tGra: { value: null },
  uPavM: { value: new THREE.Vector3(1, 1, 1) }, uEarM: { value: new THREE.Vector3(1, 1, 1) }, uSoiM: { value: new THREE.Vector3(1, 1, 1) },
  uGraM: { value: new THREE.Vector3(1, 1, 1) },
  uPavC: { value: new THREE.Vector3(0.421, 0.351, 0.250).multiplyScalar(qn('pk', 1)) }, uEarC: { value: new THREE.Vector3(0.36, 0.28, 0.19) },
  uSoiC: { value: new THREE.Vector3(0.085, 0.062, 0.042) }, uGraC: { value: new THREE.Vector3(0.090, 0.105, 0.045) },
  uAmb: { value: 0.5 },     /* the daylight that reaches into the rooms behind the openings (by Night next to none) */
  /* the city seen from above (its height at each half metre), for the shade of lanes, courts and corners: tHgt, its bounds, on or off;
     uBounce the light thrown back by the sunlit walls into what the open sky cannot reach */
  tHgt: { value: null }, uHB: { value: new THREE.Vector4(0, 0, 1, 1) }, uHY: { value: new THREE.Vector2(0, 1) }, uAOn: { value: 0 },
  uBounce: { value: new THREE.Color(0, 0, 0) },
};
const HMAP = { X0: -566, X1: 502, Z0: -722, Z1: -126, Y0: -2, Y1: 100, w: weak ? 1024 : 2048, h: weak ? 576 : 1152 };
const NOISE = /* glsl */`
float uHash(vec3 p) { p = fract(p * 0.1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
float uNoise(vec3 p) {
  vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(uHash(i), uHash(i + vec3(1, 0, 0)), f.x), mix(uHash(i + vec3(0, 1, 0)), uHash(i + vec3(1, 1, 0)), f.x), f.y),
             mix(mix(uHash(i + vec3(0, 0, 1)), uHash(i + vec3(1, 0, 1)), f.x), mix(uHash(i + vec3(0, 1, 1)), uHash(i + vec3(1, 1, 1)), f.x), f.y), f.z);
}`;
const CITY_HEAD = /* glsl */`
uniform sampler2D tPla, tPlaN, tBri, tBriN, tGla, tGlaN, tPav, tPavN, tEar, tEarN, tSoi, tSoiN, tGra;
uniform vec3 uPavM, uEarM, uSoiM, uGraM, uPavC, uEarC, uSoiC, uGraC;
uniform float uNight, uWin, uFlame, uAmb, uAOn;
uniform sampler2D tHgt;
uniform vec4 uHB;
uniform vec2 uHY;
uniform vec3 uBounce;
#define AO_DIRS ${weak ? 4 : 6}
#define AO_STEPS ${weak ? 4 : 5}
varying vec3 vW;
flat varying int vK;
varying float vFoot;
${NOISE}
struct BoxUV { vec2 uv; vec2 dx; vec2 dy; vec3 t; vec3 b; };
/* box projection along the face's own axis, with the derivatives of the world position, so the grain keeps its sharpness and never
   breaks into a line of coarse pixels where two faces meet */
BoxUV boxUV(vec3 p, vec3 dpx, vec3 dpy, vec3 n, float s) {
  vec3 a = abs(n); BoxUV o;
  /* as Blender's box projection lays it (x faces take its y and z, y faces its x and z, z faces its x and y), in three's axes */
  if (a.y >= a.x && a.y >= a.z) { o.uv = vec2(p.x, -p.z) / s; o.dx = vec2(dpx.x, -dpx.z) / s; o.dy = vec2(dpy.x, -dpy.z) / s; o.t = vec3(1.0, 0.0, 0.0); o.b = vec3(0.0, 0.0, -1.0); }
  else if (a.x >= a.z) { o.uv = vec2(-p.z, p.y) / s; o.dx = vec2(-dpx.z, dpx.y) / s; o.dy = vec2(-dpy.z, dpy.y) / s; o.t = vec3(0.0, 0.0, -1.0); o.b = vec3(0.0, 1.0, 0.0); }
  else { o.uv = p.xy / s; o.dx = dpx.xy / s; o.dy = dpy.xy / s; o.t = vec3(1.0, 0.0, 0.0); o.b = vec3(0.0, 1.0, 0.0); }
  return o;
}
/* the city's height at a point (from the map made once from above); off the map, no height */
float hAt(vec2 xz) {
  vec2 uv = (xz - uHB.xy) / uHB.zw;
  if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) return -1e3;
  vec4 t = texture(tHgt, uv);
  return uHY.x + (t.r + t.g / 255.0) * uHY.y;
}
/* how much of the open sky a point sees: in each of a few directions the highest rise of the city round it (the horizon's angle),
   taken as cos^2 of it on a floor and as 1 - sin of it on a wall (the directions it faces only), averaged; far off, no change */
float cityAO(vec3 p, vec3 n) {
  if (uAOn < 0.5) return 1.0;
  float dist = length(p - cameraPosition);
  if (dist > 700.0) return 1.0;
  bool wallF = abs(n.y) < 0.6;
  vec2 nx = length(n.xz) > 1e-3 ? normalize(n.xz) : vec2(0.0, 1.0);
  vec2 o = p.xz + (wallF ? nx * 0.75 : vec2(0.0));
  float y0 = p.y + (wallF ? 0.05 : 0.2);
  float sum = 0.0, ws = 0.0;
  for (int i = 0; i < AO_DIRS; i++) {
    float a = (float(i) + 0.37) * 6.2831853 / float(AO_DIRS);
    vec2 d = vec2(cos(a), sin(a));
    float w = wallF ? max(dot(d, nx), 0.0) + 0.05 : 1.0;
    float t = 0.0, st = 0.55;
    for (int j = 0; j < AO_STEPS; j++) {
      t = max(t, (hAt(o + d * st) - y0) / st);
      st *= 2.05;
    }
    float v = wallF ? 1.0 - t / sqrt(1.0 + t * t) : 1.0 / (1.0 + t * t);
    sum += v * w; ws += w;
  }
  float vis = sum / ws;
  return mix(vis, 1.0, smoothstep(450.0, 700.0, dist));
}
/* what is seen through an opening: a room D deep behind the face, its floor at fy and its ceiling at cy, the light coming in by the
   opening and falling away inward (the far wall darkest, the floor by the sill brightest), by Night a lamp within when the window is lit */
vec3 interior(vec3 p, vec3 n, float fy, float cy, float D, bool lamp, float seed) {
  vec3 dir = normalize(p - cameraPosition);
  float into = max(-dot(dir, n), 0.06);
  float tb = D / into;
  float tf = dir.y < -1e-4 ? (fy - p.y) / dir.y : 1e9;
  float tc = dir.y > 1e-4 ? (cy - p.y) / dir.y : 1e9;
  float t = min(tb, min(tf, tc));
  vec3 h = p + dir * t;
  float dep = clamp(t * into, 0.0, D);
  vec3 a; float lit;
  /* a doorway or an arch (5 m deep) lets in far more light than a window, so its room falls away more slowly and its far wall is
     seen by day as a shaded wall, not as a black hole */
  bool big = D > 4.0;
  if (t == tb) { a = vec3(0.50, 0.42, 0.33); lit = big ? 0.55 : 0.22; }
  else if (t == tf) { a = vec3(0.46, 0.38, 0.29); lit = 0.75; }
  else { a = vec3(0.40, 0.33, 0.26); lit = 0.30; }
  a *= 0.8 + 0.4 * seed;
  /* a few things in the room: a darker band low on the far wall (a bench, a chest), beams across the ceiling */
  if (t == tb && h.y - fy < 0.8) a *= 0.55;
  if (t == tc && fract(dot(h.xz, vec2(1.0)) * 1.7) < 0.22) a *= 0.45;
  float fall = exp(-dep * (big ? 0.30 : 0.85));
  vec3 c = a * uAmb * lit * (0.05 + 0.95 * fall);
  if (lamp) c += a * vec3(1.0, 0.45, 0.13) * uWin * uNight * (0.35 + 0.65 * exp(-abs(dep - D * 0.55) * 0.9)) * (0.55 + 0.6 * seed);
  return c;
}`;
const CITY_COLOR = /* glsl */`
  vec3 dpx = dFdx(vW), dpy = dFdy(vW);
  vec3 fN = normalize(cross(dpx, dpy));
  float fwY = fwidth(vW.y);
  float fwS = max(fwidth(vW.x), fwidth(vW.z)) / 1.05;
  int gK = vK & 7;
  vec3 base = diffuseColor.rgb;
  vec2 gNm = vec2(0.0); float gNs = 0.0; vec3 gT = vec3(1.0, 0.0, 0.0), gB = vec3(0.0, 1.0, 0.0);
  float wall = 0.0;
  int gF = vK & 8, k15 = vK & 15;
  vec3 gIn = vec3(0.0);
  if (k15 == 14 || k15 == 15) {
    /* an opening: no surface of its own, the room behind it instead (a window's rooms 3.2 m a storey, a doorway's floor its foot) */
    float sd = uHash(floor(vW * 0.8) + 0.5);
    bool win = k15 == 14;
    float fy = win ? vW.y - mod(vFoot, 3.2) : vW.y - vFoot;
    float cy = win ? fy + 2.9 : fy + 60.0;
    vec3 nn = abs(fN.y) < 0.5 ? fN : vec3(0.0, 0.0, 1.0);
    gIn = interior(vW, nn, fy, cy, win ? 3.4 : 5.0, (vK & 16) != 0, sd);
    base = vec3(0.004);
  } else if (k15 == 4 || k15 == 8 || k15 == 12) {
    /* the floors, each laid from its own photograph: limestone flags on the walks and squares (12), packed earth in the streets and
       courts (4), the gardens' earth under its low green cover (8). Each is laid twice, the second turned and larger, the two mixed
       by a slow noise, so the tile never repeats to the eye; the colour is the floor's own (uPavC, uEarC, uSoiC), the grain the
       photograph's about its mean */
    bool pave = k15 == 12, soil = k15 == 8;
    float sc = pave ? 4.0 : soil ? 2.11 : 4.0;
    BoxUV b = boxUV(vW, dpx, dpy, fN, sc);
    const mat2 RT = mat2(0.8, 0.6, -0.6, 0.8);
    vec2 u2 = RT * b.uv * 0.43 + vec2(0.37, 0.71), d2x = RT * b.dx * 0.43, d2y = RT * b.dy * 0.43;
    float mx = smoothstep(0.30, 0.70, uNoise(vW * 0.071 + 3.1));
    vec3 c; vec4 nr;
    if (pave) {
      c = textureGrad(tPav, b.uv, b.dx, b.dy).rgb / uPavM;
      nr = textureGrad(tPavN, b.uv, b.dx, b.dy);
      float ao = mix(1.0, nr.b, 0.9);
      /* no two stretches of the walk alike: a slow change of tone, a few slabs a little warmer, as limestone from two beds */
      float sl = uNoise(vec3(floor(vW.x / 1.0), 0.0, floor(vW.z / 1.0)) * 0.73);
      c *= (0.90 + 0.16 * uNoise(vW * 0.13)) * mix(vec3(1.0), vec3(1.05, 0.98, 0.90), step(0.78, sl));
      base = uPavC * c * ao;
      gNs = 0.85;
    } else if (soil) {
      vec3 s1 = textureGrad(tSoi, b.uv, b.dx, b.dy).rgb, s2 = textureGrad(tSoi, u2, d2x, d2y).rgb;
      nr = mix(textureGrad(tSoiN, b.uv, b.dx, b.dy), textureGrad(tSoiN, u2, d2x, d2y), mx);
      vec3 cs = uSoiC * mix(s1, s2, mx) / uSoiM;
      /* the low cover: patches of green over the dark earth, thicker where the bed is wide open */
      vec3 g = uGraC * textureGrad(tGra, vW.xz / 2.0, dpx.xz / 2.0, dpy.xz / 2.0).rgb / uGraM;
      float cov = smoothstep(0.42, 0.66, uNoise(vW * 0.55) * 0.7 + uNoise(vW * 2.3) * 0.3);
      base = mix(cs, g, cov * 0.85);
      gNs = 0.7;
    } else {
      vec3 e1 = textureGrad(tEar, b.uv, b.dx, b.dy).rgb, e2 = textureGrad(tEar, u2, d2x, d2y).rgb;
      nr = mix(textureGrad(tEarN, b.uv, b.dx, b.dy), textureGrad(tEarN, u2, d2x, d2y), mx);
      c = mix(e1, e2, mx) / uEarM;
      /* the photograph's own colour pulled toward the plain's grey-brown silt, so the streets read as the city's dust, not desert */
      float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
      c = mix(vec3(l), c, 0.55);
      /* trodden paths darker and smoother, dust paler by the walls: a slow wash over the whole */
      c *= 0.88 + 0.22 * uNoise(vW * 0.045) + 0.06 * uNoise(vW * 0.6);
      base = uEarC * c;
      gNs = 0.9;
    }
    gNm = nr.xy * 2.0 - 1.0; gT = b.t; gB = b.b;
  } else if (gK == 1) {
    /* lime-washed mud plaster: babylon7's mat_plaster */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 2.6);
    vec3 t = textureGrad(tPla, b.uv, b.dx, b.dy).rgb;
    float bw = dot(t, vec3(0.2126, 0.7152, 0.0722));
    float v0 = mix(0.86, 1.08, clamp((bw - 0.25) / 0.5, 0.0, 1.0));
    float pv = mix(0.84, 1.06, clamp((uNoise(vW * 0.42) - 0.35) / 0.33, 0.0, 1.0));
    base *= v0 * pv;
    gNm = textureGrad(tPlaN, b.uv, b.dx, b.dy).xy * 2.0 - 1.0; gNs = 0.55; gT = b.t; gB = b.b;
    wall = 1.0;
  } else if (gK == 2) {
    /* baked brick (the walls, the quay, the tower): the brick's own colour, faded, brightened, under the part's tint */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 2.8);
    vec3 t = textureGrad(tBri, b.uv, b.dx, b.dy).rgb;
    float l = dot(t, vec3(0.2126, 0.7152, 0.0722));
    base *= mix(vec3(l), t, 0.45) * 1.25 * (0.95 + 0.08 * uHash(floor(vW * 0.21)));
    gNm = textureGrad(tBriN, b.uv, b.dx, b.dy).xy * 2.0 - 1.0; gNs = 0.8; gT = b.t; gB = b.b;
    wall = 1.0;
  } else if (gK == 3) {
    /* the Ishtar Gate's glazed bricks: a tile of twelve metres laid by box projection (babylon7's mat_glaze) */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 12.0);
    base *= textureGrad(tGla, b.uv, b.dx, b.dy).rgb * 0.8;
    gNm = textureGrad(tGlaN, b.uv, b.dx, b.dy).xy * 2.0 - 1.0; gNs = 0.9; gT = b.t; gB = b.b;
  } else if (gK == 7 && gF == 0) {
    /* steps laid as a slope: the treads lit, the risers in their own shade; the pattern fades to its mean before it can shimmer */
    float r = dot(base, vec3(0.3333)) > 0.57 ? 0.4 : 0.25;
    float w = fract(vW.y / r);
    float f = mix(0.45, 1.0, smoothstep(0.55, 0.62, w));
    base *= mix(f, 0.68, smoothstep(0.2, 0.7, fwY / r));
  } else if (gK == 5 || gK == 6) {
    base *= 0.88 + 0.24 * uNoise(vW * vec3(1.7, 3.1, 1.7));
  }
  if (wall > 0.5) {
    /* darker at the foot (splash and dust), faint streaks running down from the top */
    float st = uNoise(vec3(vW.x * 1.4, vW.y * 0.12, vW.z * 1.4));
    base *= mix(0.78, 1.0, smoothstep(0.0, 1.6, vFoot)) * mix(1.0, 0.9, clamp((st - 0.45) / 0.3, 0.0, 1.0));
  }
  base *= 0.94 + 0.12 * uNoise(vW * 0.035);
  diffuseColor.rgb = base;`;
const CITY_ROUGH = /* glsl */`
  float roughnessFactor = roughness;
  if (gK == 3) roughnessFactor = 0.38 + 0.22 * uNoise(vW * 2.3);
  if ((vK & 15) == 12) roughnessFactor = 0.62 + 0.2 * uNoise(vW * 0.9);   /* limestone, worn smooth where walked */
  if ((vK & 15) == 4 || (vK & 15) == 8) roughnessFactor = 0.97;
  if ((vK & 15) >= 14) roughnessFactor = 1.0;
  if ((vK & 64) != 0) roughnessFactor = 0.3;
  if ((vK & 128) != 0) roughnessFactor = 0.42;
  if ((vK & 48) != 0) roughnessFactor = 0.95;`;
const CITY_METAL = /* glsl */`
  float metalnessFactor = (vK & 64) != 0 ? 1.0 : 0.0;`;
const CITY_NORMAL = /* glsl */`
  if (gNs > 0.0) {
    vec3 pn = normalize(fN + (gT * gNm.x + gB * gNm.y) * gNs);
    normal = normalize((viewMatrix * vec4(pn, 0.0)).xyz);
  }`;
const CITY_EMIT = /* glsl */`
  totalEmissiveRadiance += gIn;
  if ((vK & 32) != 0) totalEmissiveRadiance += vec3(1.0, 0.42, 0.10) * uFlame * uNight;`;

function cityMaterial() {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.9, metalness: 0 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute float kind;\nattribute float foot;\nvarying vec3 vW;\nflat varying int vK;\nvarying float vFoot;')
      .replace('#include <color_vertex>', '#include <color_vertex>\n\tvColor.rgb *= vColor.rgb;\n\tvK = int(kind + 0.5);\n\tvFoot = foot * 0.1;')
      .replace('#include <project_vertex>', '#include <project_vertex>\n\tvW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\n' + CITY_HEAD)
      .replace('#include <color_fragment>', '#include <color_fragment>\n' + CITY_COLOR)
      .replace('#include <roughnessmap_fragment>', CITY_ROUGH)
      .replace('#include <metalnessmap_fragment>', CITY_METAL)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + CITY_NORMAL)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + CITY_EMIT)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
	{
	  float vis = cityAO(vW, fN);
	  reflectedLight.indirectDiffuse = reflectedLight.indirectDiffuse * vis + BRDF_Lambert(material.diffuseColor) * uBounce * (1.0 - vis);
	  reflectedLight.indirectSpecular *= mix(1.0, vis, 0.85);
	}`);
  };
  m.customProgramCacheKey = () => 'urbs-city-4';
  return m;
}

/* the city's heights seen from straight above, drawn once into a texture: each texel the top of whatever stands there (the highest
   face wins the depth test), kept as sixteen bits in red and green so a linear filter still reads true heights */
function heightMap() {
  const H = HMAP;
  const rt = new THREE.WebGLRenderTarget(H.w, H.h, { type: THREE.UnsignedByteType, format: THREE.RGBAFormat, depthBuffer: true,
    minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
  rt.texture.colorSpace = THREE.NoColorSpace;
  const m = new THREE.ShaderMaterial({
    side: THREE.DoubleSide,
    uniforms: { uB: { value: new THREE.Vector4(H.X0, H.Z0, H.X1 - H.X0, H.Z1 - H.Z0) }, uY: { value: new THREE.Vector2(H.Y0, H.Y1 - H.Y0) } },
    vertexShader: /* glsl */`uniform vec4 uB; uniform vec2 uY; varying float vH;
      void main() {
        vec4 w = modelMatrix * vec4(position, 1.0);
        vH = clamp((w.y - uY.x) / uY.y, 0.0, 1.0);
        gl_Position = vec4((w.x - uB.x) / uB.z * 2.0 - 1.0, (w.z - uB.y) / uB.w * 2.0 - 1.0, 0.999 - 1.998 * vH, 1.0);
      }`,
    fragmentShader: /* glsl */`varying float vH; void main() { float v = vH * 255.0; gl_FragColor = vec4(floor(v) / 255.0, fract(v), 0.0, 1.0); }`,
  });
  const sc = new THREE.Scene();
  for (const c of chunks) { const k = new THREE.Mesh(c.geometry, m); k.frustumCulled = false; k.matrixAutoUpdate = false; k.matrix.copy(c.matrix); k.matrixWorld.copy(c.matrixWorld); sc.add(k); }
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const prevT = renderer.getRenderTarget(), prevC = renderer.getClearColor(new THREE.Color()), prevA = renderer.getClearAlpha();
  const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false;
  renderer.setRenderTarget(rt); renderer.setClearColor(0x000000, 1); renderer.clear(true, true, false);
  renderer.render(sc, cam);
  renderer.setRenderTarget(prevT); renderer.setClearColor(prevC, prevA); renderer.shadowMap.enabled = sm;
  m.dispose();
  U.tHgt.value = rt.texture; U.uHB.value.set(H.X0, H.Z0, H.X1 - H.X0, H.Z1 - H.Z0); U.uHY.value.set(H.Y0, H.Y1 - H.Y0);
  U.uAOn.value = Q.has('noao') ? 0 : 1;
}

/* ---------------------------------------------------------------- shaders: the palms (babylon7's palm_mesh, its four materials) */
function palmMaterial() {
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.8, metalness: 0 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute float pmat;\nuniform float uTime, uSway;\nvarying float vPm;\nvarying vec2 vPuv;\nvarying float vTone;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
	vPm = pmat; vPuv = uv;
	#ifdef USE_INSTANCING
	vec3 ip = vec3(instanceMatrix[3][0], instanceMatrix[3][1], instanceMatrix[3][2]);
	#else
	vec3 ip = vec3(0.0);
	#endif
	float ph = ip.x * 0.37 + ip.z * 0.23;
	vTone = fract(sin(ph * 12.9898) * 43758.5453);
	float hh = max(position.y, 0.0);
	float sw = (sin(uTime * 0.52 + ph) * 0.62 + sin(uTime * 0.87 + ph * 1.7) * 0.38) * uSway;
	transformed.x += sw * 0.0010 * hh * hh;
	transformed.z += cos(uTime * 0.44 + ph * 1.3) * 0.0007 * hh * hh * uSway;
	if (pmat > 0.5 && pmat < 1.5) { float r = length(position.xz); transformed.y += sin(uTime * 1.1 + ph + r * 0.9) * 0.016 * r * uSway; }`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying float vPm;\nvarying vec2 vPuv;\nvarying float vTone;\nuniform float uNight;\nfloat pTh;')
      .replace('#include <color_fragment>', `#include <color_fragment>
	vec2 q = vPuv * vec2(7.0, 3.4);
	float aa = clamp(1.6 - max(fwidth(q.x), fwidth(q.y)) * 2.2, 0.0, 1.0);
	vec3 pc;
	pTh = 0.0;
	if (vPm < 0.5) {
	  /* a date palm's trunk: the bases of old fronds in two crossing spirals, each a wedge of grey-brown wood standing out over
	     the dark fibre below it, worn smoother toward the foot; lit with its own relief (pTh, used as a bump) */
	  vec2 t = vPuv * vec2(9.0, 3.4 * 2.2);
	  vec2 d = vec2(t.x + t.y, t.x - t.y), c = floor(d), f = fract(d);
	  float up = (f.x - f.y) * 0.5 + 0.5;                       /* 0 at a base's lower tip, 1 at its upper edge */
	  float e = min(min(f.x, 1.0 - f.x), min(f.y, 1.0 - f.y));
	  float hs = fract(sin(dot(c, vec2(12.9898, 78.233))) * 43758.5453);
	  float fib = fract(sin(dot(floor(vec2(t.x * 26.0, t.y * 2.5)), vec2(7.13, 3.71))) * 917.13);
	  float boot = smoothstep(0.03, 0.14, e);
	  vec3 wood = mix(vec3(0.33, 0.27, 0.20), vec3(0.42, 0.36, 0.28), hs) * (0.86 + 0.22 * fib);
	  vec3 fibre = vec3(0.115, 0.085, 0.060) * (0.8 + 0.4 * fib);
	  vec3 cc = mix(fibre, wood * mix(0.62, 1.0, smoothstep(0.0, 0.85, up)), boot);
	  pc = mix(vec3(0.25, 0.205, 0.155), cc, aa);
	  pTh = (boot * (0.35 + 0.65 * up) + 0.08 * fib) * aa;
	} else if (vPm < 1.5) {
	  float hs = fract(sin(dot(floor(vPuv * vec2(9.0, 23.0)), vec2(12.9898, 78.233))) * 43758.5453);
	  pc = mix(vec3(0.15, 0.24, 0.13), vec3(0.21, 0.29, 0.12), mix(0.5, hs, aa)) * (0.9 + 0.2 * vTone);
	} else if (vPm < 2.5) pc = vec3(0.46, 0.38, 0.25);
	else pc = vec3(0.72, 0.38, 0.10);
	diffuseColor.rgb = pc;`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor = vPm < 0.5 ? 0.95 : (vPm < 1.5 ? 0.62 : (vPm < 2.5 ? 0.9 : 0.6));`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
	if (vPm < 0.5) {
	  /* the trunk's relief from pTh (a bump by screen derivatives, as three's own bump map does it) */
	  vec3 sp = -vViewPosition, dpx = dFdx(sp), dpy = dFdy(sp);
	  float hx = dFdx(pTh) * 0.06, hy = dFdy(pTh) * 0.06;
	  vec3 r1 = cross(dpy, normal), r2 = cross(normal, dpx);
	  float det = dot(dpx, r1);
	  vec3 gr = sign(det) * (hx * r1 + hy * r2);
	  normal = normalize(abs(det) * normal - gr);
	}`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
	/* light passing through the fronds (babylon7's mat_leaf: a quarter translucent) */
	if (vPm > 0.5 && vPm < 1.5) totalEmissiveRadiance += diffuseColor.rgb * 0.06 * (1.0 - 0.85 * uNight);`);
  };
  m.customProgramCacheKey = () => 'urbs-palm-2';
  return m;
}

/* trees, bushes and jars: vertex colours, matte, the trees stirring a little */
function plantMaterial(sway) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.88, metalness: 0 });
  if (sway) {
    m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, U);
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\nuniform float uTime, uSway;')
        .replace('#include <begin_vertex>', `#include <begin_vertex>
	#ifdef USE_INSTANCING
	float ph = instanceMatrix[3][0] * 0.31 + instanceMatrix[3][2] * 0.17;
	#else
	float ph = 0.0;
	#endif
	float hh = max(position.y - 0.6, 0.0);
	transformed.x += sin(uTime * 0.6 + ph) * 0.012 * hh * hh * uSway;
	transformed.z += cos(uTime * 0.5 + ph * 1.3) * 0.009 * hh * hh * uSway;`);
    };
    m.customProgramCacheKey = () => 'urbs-plant-sway';
  }
  return m;
}

/* ---------------------------------------------------------------- the trees: the header's own scans (tools/prep_trees.py)
   The olives are the scan's gnarled trunks and boughs with olive sprigs for leaves (tools/olive_sprigs.py): narrow leaves in pairs,
   dark grey-green above, silvery below. The cypresses and bushes keep their own leaves, made a living green.
   Light: each leaf, twig and piece of bark knows how open it is to the sky through its own crown (measured once, in the tools), so
   a crown is shaded inside and lit on its top, as a real one; a leaf with the sun behind it lets a little light through, yellower.
   Wind, in three parts, as a real tree moves: the whole tree leans and rocks with the slow swell of the wind (more the higher, and
   all trees the same way); its boughs and twigs sway each on their own (more the further out); each leaf stirs on its stalk. All of
   it in the tree's own metres, so a bush stirs less than a tall tree; all of it gentle, and still under Reduce motion. */
const OFF_S = 0.5;
const TREE_HEAD = /* glsl */`
attribute vec4 wind;
uniform float uTime, uSway;
varying float vOpen;
#ifdef TREE_LEAF
attribute vec4 off;
uniform float uGrow;
#endif`;
const TREE_MOVE = /* glsl */`
	#ifdef TREE_LEAF
	transformed += off.xyz * (${OFF_S.toFixed(2)} * uGrow);
	#endif
	vOpen = wind.z;
	#ifdef USE_INSTANCING
	float tph = fract(sin(dot(instanceMatrix[3].xz, vec2(12.9898, 78.233))) * 43758.5453) * 6.2832;
	float tsc = length(instanceMatrix[0].xyz);
	vec3 wdir = normalize(transpose(mat3(instanceMatrix)) * vec3(0.8, 0.0, 0.6));
	#else
	float tph = 0.0, tsc = 1.0;
	vec3 wdir = vec3(0.8, 0.0, 0.6);
	#endif
	float tt = uTime;
	float gust = 0.45 + 0.55 * (0.5 + 0.5 * sin(tt * 0.23 + tph)) * (0.65 + 0.35 * sin(tt * 0.091 + tph * 1.7));
	vec3 p0 = transformed;
	float hyW = max(p0.y, 0.0) * tsc, rW = length(p0.xz) * tsc;
	float rock = 0.35 + 0.65 * (0.65 * sin(tt * 0.71 + tph) + 0.35 * sin(tt * 1.37 + tph * 1.9));
	transformed += wdir * (0.0011 * hyW * hyW * gust * rock * uSway / tsc);
	float bph = dot(p0 * tsc, vec3(0.95, 0.65, 0.8)) + tph;
	float bsw = 0.6 * sin(tt * 1.7 + bph) + 0.4 * sin(tt * 2.6 + bph * 1.4);
	transformed += (wdir * 0.75 + vec3(0.0, 0.45, 0.0)) * (0.010 * rW * gust * bsw * uSway / tsc);
	#ifdef TREE_LEAF
	float fl = wind.y * gust * uSway / tsc;
	transformed += normal * (0.011 * fl * sin(tt * 4.4 + wind.x * 6.2832 + tph));
	transformed += wdir * (0.005 * fl * sin(tt * 3.1 + wind.x * 9.1));
	#endif`;
function treeMaterial(map, cut, kind, grow) {
  const leaf = kind === 'leaf';
  const m = new THREE.MeshStandardMaterial({ map, alphaMap: leaf ? cut : null, roughness: leaf ? 0.72 : 0.93, metalness: 0,
    side: THREE.DoubleSide, alphaTest: leaf ? 0.42 : 0, alphaToCoverage: leaf });
  if (leaf) m.defines = { TREE_LEAF: '' };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    if (leaf) sh.uniforms.uGrow = grow;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\n' + TREE_HEAD)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + TREE_MOVE);
    let f = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying float vOpen;')
      /* shade from the crown itself: the sky's light by how open the place is, the sun's partly (its shadows from the leaves are
         too coarse to darken the inside of a crown on their own) */
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
	{ float occ = clamp(vOpen * 1.12, 0.08, 1.0);
	  reflectedLight.indirectDiffuse *= occ; reflectedLight.indirectSpecular *= occ;
	  reflectedLight.directDiffuse *= mix(${leaf ? '0.28' : '0.45'}, 1.0, occ); reflectedLight.directSpecular *= occ; }`);
    if (leaf) {
      f = f
        /* the leaves keep their cover as the picture grows smaller (each smaller copy of the sheet is more see-through), so a far
           crown does not thin away or sparkle */
        .replace('#include <alphamap_fragment>', `#include <alphamap_fragment>
	{ vec2 ts = vec2(textureSize(alphaMap, 0)); vec2 ddx = dFdx(vAlphaMapUv * ts), ddy = dFdy(vAlphaMapUv * ts);
	  diffuseColor.a *= 1.0 + 0.28 * max(0.0, 0.5 * log2(max(dot(ddx, ddx), dot(ddy, ddy)))); }`)
        /* both faces of a leaf take the light of the side of the crown it is on; turned a little toward the eye where that side faces
           away, as a leaf seen edge-on would otherwise mirror the bright sky at the horizon and look white */
        .replace('#include <normal_fragment_begin>', `#include <normal_fragment_begin>
	normal = normalize(vNormal);
	{ vec3 toEye = normalize(-vViewPosition); normal = normalize(normal + max(0.0, 0.35 - dot(normal, toEye)) * toEye); }`)
        /* light through the leaf: most when the sun is behind it, warmer and yellower, less deep in the crown */
        .split('RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );')
        .join(`RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
		{ float tv = pow(saturate(dot(geometryViewDir, -directLight.direction)), 4.0), tb = saturate(dot(-geometryNormal, directLight.direction));
		  reflectedLight.directDiffuse += directLight.color * material.diffuseColor * vec3(0.95, 1.06, 0.52) * (0.34 * tv + 0.16 * tb) * vOpen; }`);
    }
    sh.fragmentShader = f;
  };
  m.customProgramCacheKey = () => 'urbs-tree-2-' + kind;
  return m;
}
/* a leaf's shadow: its own cut, its own place in the wind */
function treeDepth(cut, grow) {
  const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, alphaMap: cut, alphaTest: 0.5, side: THREE.DoubleSide });
  m.defines = { TREE_LEAF: '' };
  m.onBeforeCompile = sh => {
    sh.uniforms.uTime = U.uTime; sh.uniforms.uSway = U.uSway; sh.uniforms.uGrow = grow;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\n' + TREE_HEAD)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + TREE_MOVE);
  };
  m.customProgramCacheKey = () => 'urbs-tree-depth-2';
  return m;
}
function treeGeometry(buf, r) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(view(buf, r.pos, Float32Array), 3));
  g.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(view(buf, r.nrm, Int8Array), 4), 3, 0, true));
  g.setAttribute('uv', r.uvq ? new THREE.BufferAttribute(view(buf, r.uv, Uint16Array), 2, true) : new THREE.BufferAttribute(view(buf, r.uv, Float32Array), 2));
  g.setAttribute('wind', new THREE.BufferAttribute(view(buf, r.wind, Uint8Array), 4, true));
  if (r.off) g.setAttribute('off', new THREE.BufferAttribute(view(buf, r.off, Int16Array), 4, true));
  g.setIndex(new THREE.BufferAttribute(r.i32 ? view(buf, r.idx, Uint32Array) : view(buf, r.idx, Uint16Array), 1));
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 3, 0), 12);
  return g;
}
/* the same buffers drawn in part: the first cards (or pieces) only, for the middle and far distance */
function sharedGeometry(g, count) {
  const h = new THREE.BufferGeometry();
  for (const [k, a] of Object.entries(g.attributes)) h.setAttribute(k, a);
  h.setIndex(g.index);
  h.setDrawRange(0, count);
  h.boundingSphere = g.boundingSphere;
  return h;
}

/* ---------------------------------------------------------------- small procedural things: noise, trees, jars, the water's ripples */
function hash3(x, y, z) { let h = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return h - Math.floor(h); }
function vnoise(x, y, z) {
  const xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z), xf = x - xi, yf = y - yi, zf = z - zi;
  const s = t => t * t * (3 - 2 * t), u = s(xf), v = s(yf), w = s(zf);
  const l = (a, b, t) => a + (b - a) * t;
  return l(l(l(hash3(xi, yi, zi), hash3(xi + 1, yi, zi), u), l(hash3(xi, yi + 1, zi), hash3(xi + 1, yi + 1, zi), u), v),
           l(l(hash3(xi, yi, zi + 1), hash3(xi + 1, yi, zi + 1), u), l(hash3(xi, yi + 1, zi + 1), hash3(xi + 1, yi + 1, zi + 1), u), v), w);
}
function colourise(g, fn) {
  const p = g.attributes.position, c = new Float32Array(p.count * 3), v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const k = fn(v); c[i * 3] = k[0]; c[i * 3 + 1] = k[1]; c[i * 3 + 2] = k[2]; }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3));
  return g;
}
function jarGeo(kind) {
  const prof = kind === 0
    ? [[0, 0.0], [0.11, 0.0], [0.2, 0.1], [0.26, 0.32], [0.25, 0.5], [0.17, 0.64], [0.1, 0.7], [0.12, 0.74], [0.115, 0.77], [0.09, 0.77]]
    : [[0, 0.0], [0.13, 0.0], [0.19, 0.2], [0.23, 0.3], [0.235, 0.34], [0.21, 0.35]];
  const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 12);
  g.deleteAttribute('uv');
  return colourise(g, q => (k => [0.43 * k, 0.21 * k, 0.11 * k])(0.85 + 0.25 * vnoise(q.x * 14, q.y * 14, q.z * 14)));
}
/* the river's ripples: a tile of slow waves of whole wavelengths, so it repeats without a seam */
function rippleTexture() {
  const N = 256, d = new Uint8Array(N * N * 4), W = [];
  let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 24; i++) {
    const a = rnd() * Math.PI * 2, f = 1 + Math.floor(rnd() * 9);
    W.push([Math.round(Math.cos(a) * f), Math.round(Math.sin(a) * f), rnd() * Math.PI * 2, 1 / (f + 1.5)]);
  }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    let dx = 0, dy = 0;
    for (const [kx, ky, ph, am] of W) {
      const t = 2 * Math.PI * (kx * x + ky * y) / N + ph, c = Math.cos(t) * am * 2 * Math.PI / N;
      dx += c * kx; dy += c * ky;
    }
    const nx = -dx * 18, ny = -dy * 18, l = Math.hypot(nx, ny, 1), o = (y * N + x) * 4;
    d[o] = (nx / l * 0.5 + 0.5) * 255; d[o + 1] = (ny / l * 0.5 + 0.5) * 255; d[o + 2] = (1 / l * 0.5 + 0.5) * 255; d[o + 3] = 255;
  }
  const t = new THREE.DataTexture(d, N, N, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true; t.colorSpace = THREE.NoColorSpace; t.needsUpdate = true;
  return t;
}
/* the header's Day sky (tools/prep_sky.py): an RGBE picture, row 0 at the bottom, opened into half floats */
function skyTexture(bytes) {
  const n = bytes.length >> 2, W = Math.round(Math.sqrt(n * 2)), H = n / W;
  const d = new Uint16Array(n * 4), h = THREE.DataUtils.toHalfFloat;
  for (let i = 0, o = 0; i < n; i++, o += 4) {
    const e = bytes[o + 3], f = e ? Math.pow(2, e - 136) : 0;
    d[o] = h(bytes[o] * f); d[o + 1] = h(bytes[o + 1] * f); d[o + 2] = h(bytes[o + 2] * f); d[o + 3] = 0x3c00;
  }
  const t = new THREE.DataTexture(d, W, H, THREE.RGBAFormat, THREE.HalfFloatType);
  t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.LinearSRGBColorSpace;
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; t.wrapS = THREE.RepeatWrapping;
  t.needsUpdate = true;
  /* the haze: the mean of the rows just over the horizon */
  let r = 0, g = 0, b = 0;
  for (let y = H / 2; y < H / 2 + 3; y++) for (let x = 0; x < W; x++) {
    const o = (y * W + x) * 4, e = bytes[o + 3], f = e ? Math.pow(2, e - 136) : 0;
    r += bytes[o] * f; g += bytes[o + 1] * f; b += bytes[o + 2] * f;
  }
  t.userData.horizon = [r / (3 * W), g / (3 * W), b / (3 * W)];
  return t;
}
/* the light from all round by Day, made from the sky picture: the glow round the sun capped at its row's middle value (that light
   comes from the sun's own side and would fill the very shadows the sun casts), the lower half a warm sunlit ground (its albedo times
   the light that falls on it, over pi), and the strength set so the sky gives skyShare of the sun's light on level ground */
function skyLight(sky, L) {
  const W = sky.image.width, H = sky.image.height, src = sky.image.data;
  const hf = THREE.DataUtils.fromHalfFloat, h = THREE.DataUtils.toHalfFloat;
  const f = new Float32Array(W * H * 3);
  for (let i = 0; i < W * H; i++) { f[i * 3] = hf(src[i * 4]); f[i * 3 + 1] = hf(src[i * 4 + 1]); f[i * 3 + 2] = hf(src[i * 4 + 2]); }
  const s = L.sun.clone().normalize(), lum = (o) => 0.2126 * f[o] + 0.7152 * f[o + 1] + 0.0722 * f[o + 2];
  let E = 0;
  for (let y = H >> 1; y < H; y++) {
    const el = ((y + 0.5) / H - 0.5) * Math.PI, ce = Math.cos(el), se = Math.sin(el);
    const row = []; for (let x = 0; x < W; x++) row.push(lum((y * W + x) * 3));
    row.sort((a, b) => a - b); const med = row[W >> 1];
    for (let x = 0; x < W; x++) {
      const ph = ((x + 0.5) / W - 0.5) * 2 * Math.PI, o = (y * W + x) * 3;
      const a = Math.acos(Math.min(1, Math.max(-1, Math.cos(ph) * ce * s.x + se * s.y + Math.sin(ph) * ce * s.z)));
      const w = 1 - THREE.MathUtils.smoothstep(a, 0.52, 0.87), l = lum(o), cap = med * 1.12;
      if (w > 0 && l > cap) { const k = 1 - w + w * cap / l; f[o] *= k; f[o + 1] *= k; f[o + 2] *= k; }
      E += lum(o) * se * ce;
    }
  }
  E *= (Math.PI / H) * (2 * Math.PI / W);                  /* the sky's light on level ground, in the picture's own units */
  const Esun = L.sunI * Math.max(0.05, s.y), envI = L.skyShare * Esun / Math.max(E, 1e-4);
  /* the ground under the horizon: lit by sun and sky, seen as albedo / pi of that (in the picture's units, before envI) */
  const g = L.ground, Eg = (Esun + L.skyShare * Esun) / envI / Math.PI;
  for (let y = 0; y < (H >> 1); y++) for (let x = 0; x < W; x++) {
    const o = (y * W + x) * 3, k = 0.9 + 0.1 * Math.sin(x * 0.37) * Math.sin(y * 0.53);
    f[o] = g.r * Eg * k; f[o + 1] = g.g * Eg * k; f[o + 2] = g.b * Eg * k;
  }
  const d = new Uint16Array(W * H * 4);
  for (let i = 0; i < W * H; i++) { d[i * 4] = h(f[i * 3]); d[i * 4 + 1] = h(f[i * 3 + 1]); d[i * 4 + 2] = h(f[i * 3 + 2]); d[i * 4 + 3] = 0x3c00; }
  const t = new THREE.DataTexture(d, W, H, THREE.RGBAFormat, THREE.HalfFloatType);
  t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.LinearSRGBColorSpace;
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; t.wrapS = THREE.RepeatWrapping;
  t.needsUpdate = true;
  return { tex: t, envI };
}
function glowTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,214,150,1)'); gr.addColorStop(0.18, 'rgba(255,170,80,0.55)'); gr.addColorStop(0.5, 'rgba(255,130,40,0.12)'); gr.addColorStop(1, 'rgba(255,120,30,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

/* ---------------------------------------------------------------- the sky: a photographed sky, its clouds carried by the wind
   The clouds are a real sky's, from one photograph (Poly Haven, CC0), cut from the blue round them (tools/sky/key_clouds.py and
   export_sky.py): where they stand (their cover) and their own light. They lie on a level sheet 2 km up and the wind carries them over
   the blue, which keeps still. So the sheet never runs out, each stretch of sky shows the photograph moved on by the wind and, every few
   minutes, a quarter of the way back again: the clouds there thin away from their edges while the ones behind them build from their
   cores, at a moment that differs over the sky, as clouds come and go. Their brightness follows their angle from the sun as the
   photograph's do, wherever the wind takes them. By Night the same clouds stand in the moon's light (it stands where the photograph's sun
   stood), dim, grey and silver near the moon, never darker than the night behind them, the stars hidden where they pass */
const SKY_VS = /* glsl */`varying vec3 vDir;
  void main() { vec4 w = modelMatrix * vec4(position, 1.0); vDir = w.xyz - cameraPosition; gl_Position = projectionMatrix * viewMatrix * w; gl_Position.z = gl_Position.w; }`;
const SKY_GLSL = /* glsl */`
uniform sampler2D tClear, tCC, tCA, tTab;
uniform vec3 uSun, uSunC; uniform float uT, uK; uniform vec4 uDrift; uniform vec2 uWind, uRotCS;
varying vec3 vDir;
#define BASE 2000.0
#define PI 3.14159265
float sh12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float svn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(sh12(i), sh12(i + vec2(1, 0)), f.x), mix(sh12(i + vec2(0, 1)), sh12(i + vec2(1, 1)), f.x), f.y); }
/* the angle between two directions, exact near the sun */
float angTo(vec3 a, vec3 b) { return 2.0 * asin(clamp(length(a - b) * 0.5, 0.0, 1.0)); }
/* the three tables: 0 the steep glow round the sun (to 14 degrees), 1 the glare over clouds there, 2 the clouds' brightness by angle (to 180) */
vec3 tabAt(float row, float u) { return texture(tTab, vec2(clamp(u, 0.0, 1.0) * 0.99609375 + 0.001953125, (row + 0.5) / 3.0)).rgb; }
/* where a direction looks in the photograph, the dome seen from below (an even fisheye, the zenith in the middle, the horizon the
   rim, north up): its bearing turned by the turn (uRotCS, its cosine and sine), its angle from the zenith the distance out */
vec2 photoUV(vec3 d) {
  float s = length(d.xz), k = s > 1e-5 ? atan(s, d.y) / s : 1.0;          /* the angle from the zenith over its sine */
  vec2 h = vec2(d.x, -d.z);                                                 /* east, north */
  return 0.5 + vec2(h.x * uRotCS.x - h.y * uRotCS.y, h.x * uRotCS.y + h.y * uRotCS.x) * k / PI;
}
void skyClouds(vec3 d, out float aOut, out vec3 cOut) {
  aOut = 0.0; cOut = vec3(0.0);
  /* the steps between pixels, taken from the sky as it stands (the same for both samples) */
  vec2 uv0 = photoUV(d), gx = dFdx(uv0), gy = dFdy(uv0);
  if (d.y <= 0.0) return;
  vec2 X = d.xz / max(d.y, 0.012) * BASE;                      /* where the sight line meets the sheet */
  float q = 0.5 + uDrift.w * (svn(X / 6500.0 + 17.3) * 2.0 - 1.0);  /* this stretch's own moment of change */
  float f = fract((uT / uDrift.x - q + 0.125) * 4.0);
  float pc = q - 0.125 + f * 0.25, c = uDrift.z;
  float wn = f > 0.5 ? 0.5 * smoothstep(1.0 - c, 1.0, f) : 0.5 - 0.5 * smoothstep(0.0, c, f);
  float pn = f > 0.5 ? pc - 0.25 : pc + 0.25;
  float fNew = tabAt(2.0, angTo(d, uSun) / PI).r;
  float A = 0.0; vec3 Cs = vec3(0.0);
  for (int i = 0; i < 2; i++) {
    float p = i == 0 ? pc : pn, w = i == 0 ? 1.0 - wn : wn;
    if (w < 0.002) continue;
    vec2 Xi = X - (p - 0.5) * uDrift.y * uWind;
    vec3 di = normalize(vec3(Xi.x, BASE, Xi.y));
    vec2 uv = photoUV(di);
    float a = clamp((textureGrad(tCA, uv, gx, gy).r - 0.006) * 1.006, 0.0, 1.0);
    if (a <= 0.0) continue;
    vec3 t = min(pow(textureGrad(tCC, uv, gx, gy).rgb, vec3(2.2)), vec3(0.995));
    vec3 C = t / (1.0 - t);
    /* thinning from its edges and breaking up as it goes, building from its core as it comes: what is thinner than th is gone, what is
       thicker keeps its own cover (the core goes last, thinning only at the very end), th a little uneven over the cloud so it parts
       into pieces; never a whole cloud gone faint like a ghost */
    float e = w * (1.0 - w);
    float th = (1.0 - w) * 1.14 - 0.14 + ((svn(Xi / 260.0 + float(i) * 7.3) - 0.5) * 0.9 + (svn(Xi / 70.0 + 3.1) - 0.5) * 0.5) * e;
    float a2 = a * smoothstep(th, th + 0.14, a);
    float R = clamp(pow(fNew / tabAt(2.0, angTo(di, uSun) / PI).r, 0.7), 0.35, 3.0);
    Cs += C * (a2 / max(a, 0.004)) * R * (1.0 - A);
    A += a2 * (1.0 - A);
  }
  float hz = smoothstep(0.0, 0.015, d.y);                       /* into the haze at the very horizon */
  aOut = A * hz; cOut = Cs * hz;
}`;
const DAY_MAIN = /* glsl */`
void main() {
  vec3 d = normalize(vDir);
  vec3 S = texture(tClear, vec2(atan(d.z, d.x) * 0.15915494 + 0.5, asin(clamp(d.y, -1.0, 1.0)) * 0.31830989 + 0.5)).rgb;
  float a; vec3 C; skyClouds(d, a, C);
  float g = degrees(angTo(d, uSun));
  vec3 glow = vec3(0.0), gla = vec3(0.0);
  if (g < 14.0) { glow = tabAt(0.0, g / 14.0); gla = tabAt(1.0, g / 14.0); }
  float disc = 1.0 - smoothstep(0.25, 0.28, g);
  gl_FragColor = vec4(((S + glow + disc * uSunC) * (1.0 - a) + C + a * gla) * uK, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const NIGHT_MAIN = /* glsl */`
float h21(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
void main() {
  vec3 d = normalize(vDir);
  float up = max(d.y, 0.0), m = dot(d, uSun);
  vec3 S = mix(vec3(0.016, 0.026, 0.052), vec3(0.003, 0.006, 0.016), pow(up, 0.5));
  S = mix(S, vec3(0.010, 0.014, 0.022), smoothstep(0.0, -0.2, d.y));
  S += vec3(0.10, 0.13, 0.20) * pow(max(m, 0.0), 300.0) + vec3(0.025, 0.032, 0.05) * pow(max(m, 0.0), 10.0);
  /* stars: one in a cell now and then, each a point a pixel and a half across whatever the screen (most faint, a few bright, a few warm
     and a few cold), so turning never makes them flicker and they never look like flakes */
  vec3 st = vec3(0.0);
  vec2 sp = vec2(atan(d.z, d.x) * 95.0, asin(clamp(d.y, -1.0, 1.0)) * 95.0);
  vec2 cell = floor(sp), fc = fract(sp) - 0.5;
  float r = h21(cell);
  if (r > 0.980 && d.y > 0.03) {
    vec2 o = vec2(h21(cell + 7.1), h21(cell + 3.3)) - 0.5;
    float px = clamp(length(fwidth(d)) * 95.0, 0.004, 0.2);
    float b = (r - 0.980) / 0.020; b = b * b * b;
    float k = length(fc - o * 0.5);
    st = mix(vec3(1.0, 0.86, 0.72), vec3(0.78, 0.86, 1.0), h21(cell + 1.7))
       * (smoothstep(px * 0.95, 0.0, k) * (0.10 + 2.2 * b) + smoothstep(px * 3.2, 0.0, k) * 0.12 * b) * smoothstep(0.03, 0.3, d.y);
  }
  /* the moon: a little larger than the eye sees it, its seas soft and dark, its rim a little dimmer */
  float g = degrees(angTo(d, uSun));
  vec3 moon = vec3(0.0);
  if (g < 0.9) {
    vec3 e1 = normalize(cross(uSun, vec3(0.0, 1.0, 0.0))), e2 = cross(e1, uSun);
    vec2 lp = vec2(dot(d, e1), dot(d, e2)) / radians(0.8);
    float sea = smoothstep(0.42, 0.72, svn(lp * 2.2 + vec2(3.1, 7.7))) * 0.24 + svn(lp * 6.0 + 1.3) * 0.08;
    moon = uSunC * (1.0 - smoothstep(0.76, 0.82, g)) * (1.0 - sea) * (1.0 - 0.22 * dot(lp, lp));
  }
  /* the clouds by moonlight */
  float a; vec3 C; skyClouds(d, a, C);
  float an = 1.0 - pow(1.0 - a, 1.6);
  float l = dot(C, vec3(0.2126, 0.7152, 0.0722));
  vec3 Cn = mix(vec3(l), C, 0.3) * vec3(0.74, 0.84, 1.0) * uK * (an / max(a, 0.001));
  Cn = max(Cn, an * S * 1.5);
  vec3 gla = g < 40.0 ? tabAt(1.0, g / 42.0) * uK * 0.03 : vec3(0.0);
  vec3 col = (S + st + moon) * (1.0 - an) + Cn + an * gla + moon * an * (1.0 - smoothstep(0.15, 0.7, a)) * 0.4;
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
/* the sky's pictures and tables, read once (build), shared by both looks */
const SKY = { clear: null, c: null, a: null, tab: null, j: null };
const DRIFT = new THREE.Vector4(qn('cT', 960), qn('cw', 3) * qn('cT', 960), qn('cc', 0.22), qn('cq', 0.25));   /* cycle s, sheet's travel m, fade, spread */
const WIND = new THREE.Vector2(qn('cwx', 0.94), qn('cwz', 0.34)).normalize();
function skyMaterial(night, sunDir, rot, k, sunC) {
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { tClear: { value: SKY.clear }, tCC: { value: SKY.c }, tCA: { value: SKY.a }, tTab: { value: SKY.tab },
      uSun: { value: sunDir.clone().normalize() }, uSunC: { value: sunC }, uRotCS: { value: new THREE.Vector2(Math.cos(rot), Math.sin(rot)) },
      uT: UCT, uK: { value: k },
      uDrift: { value: DRIFT }, uWind: { value: WIND } },
    vertexShader: SKY_VS,
    fragmentShader: SKY_GLSL + (night ? NIGHT_MAIN : DAY_MAIN),
  });
}
/* the tables as a small picture of three rows */
function skyTable(j) {
  const N = 256, d = new Uint16Array(N * 3 * 4), h = THREE.DataUtils.toHalfFloat;
  [j.glow, j.glare, j.bright].forEach((rows, r) => {
    for (let i = 0; i < N; i++) {
      const v = Array.isArray(rows[i]) ? rows[i] : [rows[i], rows[i], rows[i]], o = (r * N + i) * 4;
      d[o] = h(v[0]); d[o + 1] = h(v[1]); d[o + 2] = h(v[2]); d[o + 3] = 0x3c00;
    }
  });
  const t = new THREE.DataTexture(d, N, 3, THREE.RGBAFormat, THREE.HalfFloatType);
  t.magFilter = t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; t.needsUpdate = true;
  return t;
}

/* ---------------------------------------------------------------- the world */
const UCT = { value: 0 };                                           /* the clouds' clock */
let renderer, scene, camera, sun, skyDay, daySky, nightSky, water, glows, envDay, envNight, envSky, raf = 0;
const T0 = Q.has('ct') ? qn('ct', 0) : Math.random() * 6400;      /* the clouds' clock starts at a moment of its own each visit */
let clockFix = null;
const chunks = [], pool = [], waters = [];
let LIGHTS = [], palms = null, scatters = [], plantsXZ = [], trees = [];
const shadowAt = new THREE.Vector3(1e9, 0, 0);

async function build() {
  progress(0.04, 'Opening the city');
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance', stencil: false, alpha: false });
  } catch (e) { return useStill('none'); }
  if (!renderer.capabilities.isWebGL2) return useStill('none');
  canvas.addEventListener('webglcontextlost', ev => { ev.preventDefault(); useStill('lost'); }, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.CustomToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.shadowMap.autoUpdate = false;
  renderer.setPixelRatio(DPR_MAX);
  renderer.setSize(innerWidth, innerHeight, false);
  const ANISO = Math.min(weak ? 8 : 16, renderer.capabilities.getMaxAnisotropy());

  scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0xffffff, 0.001);
  camera = new THREE.PerspectiveCamera(CFG.fov, innerWidth / innerHeight, 0.3, 6000);
  camera.rotation.order = 'YXZ';

  /* the files */
  const json = JSON.parse(new TextDecoder().decode(await bytesOf('json', 'city_web.json.dat')));
  progress(0.12, 'Reading the streets');
  const city = await bytesOf('city', 'city_web.dat');
  progress(0.34, 'Reading the palms');
  const palmBuf = await bytesOf('palms', 'palms.dat');
  const lodBuf = await bytesOf('lod', 'palms_lod.dat');
  skyDay = skyTexture(await bytesOf('sky', 'sky_day.dat'));
  SKY.clear = skyTexture(await bytesOf('skyClear', 'sky_clear.dat'));
  SKY.j = JSON.parse(new TextDecoder().decode(await bytesOf('skyJson', 'sky_photo.json.dat')));
  SKY.tab = skyTable(SKY.j);
  {
    /* the sun and the moon where the photograph's sun stood; the sun's light the photograph's, warmed a little (dw); the sky's scale so
       that sun and sky keep the photograph's balance */
    const j = SKY.j, sn = j.sun_normal, mx = Math.max(sn[0], sn[1], sn[2]), w = qn('dw', 0.5), lum = (c) => 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    LOOKS.day.sun.copy(dirFrom(116, j.sun_el)); LOOKS.night.sun.copy(dirFrom(140, j.sun_el));
    const col = [sn[0] / mx, sn[1] / mx * (1 - 0.10 * w), sn[2] / mx * (1 - 0.26 * w)];
    LOOKS.day.col.setRGB(col[0], col[1], col[2]);
    LOOKS.day.skyK = LOOKS.day.sunI * lum(col) / lum(sn) * LOOKS.day.bgI;
  }
  const treeJson = JSON.parse(new TextDecoder().decode(await bytesOf('treesJson', 'trees.json.dat')));
  const treeBuf = await bytesOf('trees', 'trees.dat');
  { const [r, g, b] = skyDay.userData.horizon, k = LOOKS.day.skyK; LOOKS.day.fog.copy(toneJS(r * k, g * k, b * k, LOOKS.day.exposure)); }
  LOOKS.night.fog.copy(toneJS(0.010, 0.017, 0.045, LOOKS.night.exposure));
  progress(0.46, 'Laying the brick and the plaster');
  const texFile = { pla: 'plaster.jpg', plaN: 'plaster_n.jpg', bri: 'brick.jpg', briN: 'brick_n.jpg', gla: 'ishtar.png', glaN: 'ishtar_n.png',
    pav: 'pave.jpg', pavN: 'pave_n.jpg', ear: 'earth.jpg', earN: 'earth_n.jpg', soi: 'soil.jpg', soiN: 'soil_n.jpg', gra: 'grass.jpg' };
  const ims = {};
  await Promise.all(Object.entries(texFile).map(async ([k, f]) => {
    try { ims[k] = await loadImage((DATA.tex && DATA.tex[k]) || ('data/' + f)); } catch (e) { ims[k] = null; }
  }));
  /* the clouds' two pictures, their light and their cover: full size where the device is strong and can hold it, half where not */
  {
    const sz = !weak && renderer.capabilities.maxTextureSize >= 4096 ? 'hi' : 'lo';
    const src = (k) => (DATA.clouds && DATA.clouds[k + '_' + sz]) || ('data/sky/cloud_' + k + '_' + sz + '.jpg');
    let imC = null, imA = null;
    try { [imC, imA] = await Promise.all([loadImage(src('c')), loadImage(src('a'))]); } catch (e) { imC = imA = null; }
    const ct = (im, red) => {
      const t = im ? new THREE.Texture(im) : new THREE.DataTexture(new Uint8Array(red ? [0] : [0, 0, 0, 255]), 1, 1, red ? THREE.RedFormat : THREE.RGBAFormat);
      if (red) t.format = THREE.RedFormat;
      t.colorSpace = THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping;
      t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = ANISO;
      t.needsUpdate = true;
      return t;
    };
    SKY.c = ct(imC, false); SKY.a = ct(imA, true);
  }
  const tex = (im, srgb) => {
    let t;
    if (im) t = new THREE.Texture(im);
    else { t = new THREE.DataTexture(new Uint8Array(srgb ? [200, 200, 200, 255] : [128, 128, 255, 255]), 1, 1); }
    t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = ANISO;
    t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
    return t;
  };
  U.tPla.value = tex(ims.pla, true); U.tPlaN.value = tex(ims.plaN, false);
  U.tBri.value = tex(ims.bri, true); U.tBriN.value = tex(ims.briN, false);
  U.tGla.value = tex(ims.gla, true); U.tGlaN.value = tex(ims.glaN, false);
  U.tPav.value = tex(ims.pav, true); U.tPavN.value = tex(ims.pavN, false);
  U.tEar.value = tex(ims.ear, true); U.tEarN.value = tex(ims.earN, false);
  U.tSoi.value = tex(ims.soi, true); U.tSoiN.value = tex(ims.soiN, false);
  U.tGra.value = tex(ims.gra, true);
  for (const [k, u] of [['pav', U.uPavM], ['ear', U.uEarM], ['soi', U.uSoiM], ['gra', U.uGraM]]) if (ims[k]) u.value.copy(meanOf(ims[k]));
  await nextFrame();
  /* the city: 23 meshes of one material */
  progress(0.52, 'Raising the walls');
  const mat = cityMaterial();
  for (const c of json.chunks) {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(view(city, c.pos, Float32Array), 3));
    g.setIndex(new THREE.BufferAttribute(c.i32 ? view(city, c.idx, Uint32Array) : view(city, c.idx, Uint16Array), 1));
    g.setAttribute('color', new THREE.BufferAttribute(view(city, c.col, Uint8Array), 3, true));
    g.setAttribute('kind', new THREE.BufferAttribute(view(city, c.kind, Uint8Array), 1, false));
    g.setAttribute('foot', new THREE.BufferAttribute(view(city, c.foot, Uint8Array), 1, false));
    const b = c.box;
    g.boundingBox = new THREE.Box3(new THREE.Vector3(b[0], b[1], b[2]), new THREE.Vector3(b[3], b[4], b[5]));
    g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere());
    const m = new THREE.Mesh(g, mat);
    m.castShadow = m.receiveShadow = true;
    m.matrixAutoUpdate = false;
    m.userData.box = g.boundingBox.clone().expandByScalar(1.0);
    scene.add(m);
    chunks.push(m);
  }
  heightMap();

  /* the palms: eight of them, each near and far, set where babylon7 planted 483 */
  const pmat = palmMaterial();
  const geoOf = (buf, r) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(view(buf, r.pos, Float32Array), 3));
    g.setAttribute('normal', new THREE.BufferAttribute(view(buf, r.nrm, Float32Array), 3));
    g.setAttribute('uv', new THREE.BufferAttribute(view(buf, r.uv, Float32Array), 2));
    g.setAttribute('pmat', new THREE.BufferAttribute(view(buf, r.mat, Uint8Array), 1, false));
    g.computeBoundingSphere();
    return g;
  };
  const P = json.plants.palm, NV = json.palms.length;
  const pm = P.map(p => new THREE.Matrix4().compose(new THREE.Vector3(p[0], p[1], p[2]),
    new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), p[3]), new THREE.Vector3(p[4], p[4], p[4])));
  const byV = Array.from({ length: NV }, () => []);
  P.forEach((p, i) => byV[(p[5] | 0) % NV].push(i));
  palms = { near: [], far: [], byV, pm, P };
  for (let v = 0; v < NV; v++) {
    for (const [list, buf, rec] of [[palms.near, palmBuf, json.palms[v]], [palms.far, lodBuf, json.palms_lod[v]]]) {
      const im = new THREE.InstancedMesh(geoOf(buf, rec), pmat, Math.max(1, byV[v].length));
      im.count = 0; im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true;
      scene.add(im); list.push(im);
    }
  }
  for (const p of P) plantsXZ.push([p[0], p[2], 0.32 * p[4]]);

  /* trees, bushes, jars and pots */
  const still = plantMaterial(false);
  const scatter = (items, geos, material, radius, shadow) => {
    const per = geos.map(() => []);
    items.forEach((p, i) => per[(p[5] | 0) % geos.length].push(i));
    geos.forEach((g, v) => {
      if (!per[v].length) return;
      const im = new THREE.InstancedMesh(g, material, per[v].length);
      im.count = 0; im.frustumCulled = false; im.castShadow = shadow; im.receiveShadow = true;
      const mats = per[v].map(i => { const p = items[i]; return new THREE.Matrix4().compose(new THREE.Vector3(p[0], p[1], p[2]),
        new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), p[3]), new THREE.Vector3(p[4], p[4], p[4])); });
      scene.add(im);
      scatters.push({ im, mats, xz: per[v].map(i => [items[i][0], items[i][2]]), r2: radius * radius });
    });
  };
  /* the trees: the olives, cypresses and bushes where babylon7 planted them, each kind its own scans, near and far */
  const treeTex = {};
  await Promise.all(Object.entries(treeJson.tex).map(async ([k, f]) => {
    let im = null;
    try { im = await loadImage((DATA.treePics && DATA.treePics[k]) || ('data/trees/' + f)); } catch (e) { im = null; }
    const t = im ? new THREE.Texture(im) : new THREE.DataTexture(new Uint8Array(k.endsWith('_a') ? [255, 255, 255, 255] : [70, 80, 50, 255]), 1, 1);
    t.colorSpace = k.endsWith('_a') ? THREE.NoColorSpace : THREE.SRGBColorSpace;   // a leaf sheet's cut is plain numbers
    t.anisotropy = ANISO; t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
    treeTex[k] = t;
  }));
  /* one material for each picture and level (a level's leaves grown by their own amount), one leaf shadow for each level */
  const tmats = {};
  const tmat = (k, kind, grow) => {
    const key = k + kind + (grow ? grow.value : '');
    return tmats[key] || (tmats[key] = treeMaterial(treeTex[k], treeTex[k + '_a'], kind, grow));
  };
  const tdepths = {};
  const tdepth = (k, grow) => tdepths[k + grow.value] || (tdepths[k + grow.value] = treeDepth(treeTex[k + '_a'], grow));
  const grows = {};
  const growOf = g => grows[g] || (grows[g] = { value: g });
  for (const group of ['olive', 'cypress', 'bush']) {
    const vs = treeJson.variants.filter(v => v.group === group), items = json.plants[group] || [];
    vs.forEach((v, vi) => {
      const mine = items.filter(p => ((p[5] | 0) % vs.length) === vi);
      if (!mine.length) return;
      const rec = { mats: mine.map(p => new THREE.Matrix4().compose(new THREE.Vector3(p[0], p[1], p[2]),
        new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), p[3]), new THREE.Vector3(p[4], p[4], p[4]))),
        xz: mine.map(p => [p[0], p[2]]), far2: group === 'bush' ? 380 * 380 : 1e12, lv: {} };
      const leafGeo = treeGeometry(treeBuf, v.leaves);
      const twigGeo = v.twigs && v.twig ? treeGeometry(treeBuf, v.twigs) : null;
      const add = (geo, m, depth) => {
        const im = new THREE.InstancedMesh(geo, m, mine.length);
        im.count = 0; im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true;
        if (depth) im.customDepthMaterial = depth;
        scene.add(im); return im;
      };
      for (const lvl of ['near', 'mid', 'far']) {
        const L = v.leaves.levels[lvl], gr = growOf(L.grow);
        const parts = [add(treeGeometry(treeBuf, v.levels[lvl].bark), tmat(v.bark, 'bark'))];
        parts.push(add(sharedGeometry(leafGeo, L.cards * 6), tmat(v.leaf, 'leaf', gr), tdepth(v.leaf, gr)));
        if (twigGeo && v.twigs.levels[lvl]) parts.push(add(sharedGeometry(twigGeo, v.twigs.levels[lvl]), tmat(v.twig, 'twig')));
        rec.lv[lvl] = parts;
      }
      trees.push(rec);
    });
  }
  scatter(json.plants.jar, [jarGeo(0), jarGeo(1)], still, 150, true);
  scatter(json.plants.pot, [jarGeo(1)], still, 150, true);
  for (const p of json.plants.cypress) plantsXZ.push([p[0], p[2], 0.6]);
  for (const p of json.plants.olive) plantsXZ.push([p[0], p[2], 0.3]);

  /* the river: one still sheet, its ripples slow, the sky in it */
  const ripples = rippleTexture();
  const wmat = new THREE.MeshStandardMaterial({ color: new THREE.Color(0.012, 0.03, 0.042), roughness: 0.13, metalness: 0, normalMap: ripples });
  wmat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWw;')
      .replace('#include <project_vertex>', '#include <project_vertex>\n\tvWw = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWw;\nuniform float uTime, uSway;')
      .replace('#include <normal_fragment_maps>', `
	vec2 wq = vWw.xz;
	float tt = uTime * uSway;
	vec3 n1 = texture2D(normalMap, wq * 0.031 + vec2(tt * 0.0045, tt * 0.0030)).xyz * 2.0 - 1.0;
	vec3 n2 = texture2D(normalMap, wq * 0.083 + vec2(-tt * 0.0060, tt * 0.0042)).xyz * 2.0 - 1.0;
	float far = exp(-length(vWw - cameraPosition) / 260.0);
	vec2 sl = (n1.xy + n2.xy * 0.6) * (0.10 + 0.32 * far);
	vec3 wn = normalize(vec3(sl.x, 1.0, sl.y));
	normal = normalize((viewMatrix * vec4(wn, 0.0)).xyz);`);
  };
  wmat.customProgramCacheKey = () => 'urbs-water-1';
  const wg = new THREE.PlaneGeometry(9000, 9000, 1, 1); wg.rotateX(-Math.PI / 2);
  water = new THREE.Mesh(wg, wmat);
  water.position.set(0, 0, 0); water.receiveShadow = true; water.matrixAutoUpdate = false; water.updateMatrix();
  scene.add(water); waters.push(water);
  /* the gate square's two basins, their water at the brim */
  for (const [x, y, z, w] of json.pools || []) {
    const pg = new THREE.PlaneGeometry(w, w, 1, 1); pg.rotateX(-Math.PI / 2);
    const pw = new THREE.Mesh(pg, wmat.clone());
    pw.material.onBeforeCompile = wmat.onBeforeCompile; pw.material.customProgramCacheKey = wmat.customProgramCacheKey;
    pw.position.set(x, y + 0.011, z); pw.receiveShadow = true; pw.matrixAutoUpdate = false; pw.updateMatrix();
    scene.add(pw); waters.push(pw);
  }

  /* sun or moon, one light with its shadows; the sky by Day, the dome by Night */
  sun = new THREE.DirectionalLight(0xffffff, 3);
  sun.castShadow = true;
  sun.shadow.mapSize.set(SHADOW, SHADOW);
  Object.assign(sun.shadow.camera, { left: -SHADOW_R, right: SHADOW_R, top: SHADOW_R, bottom: -SHADOW_R, near: 200, far: 1000 });
  sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.bias = -0.00025; sun.shadow.normalBias = 0.04; sun.shadow.radius = 2.5;
  scene.add(sun, sun.target);

  /* the two skies: by Day the photograph's, by Night the same clouds by moonlight over the dark dome (each drawn after the city, so the
     sky hidden by it costs nothing) */
  {
    const j = SKY.j, rad = Math.PI / 180, sn = j.sun_normal;
    nightSky = new THREE.Mesh(new THREE.SphereGeometry(3000, 48, 24), skyMaterial(true, LOOKS.night.sun, j.rot_night * rad, qn('nk', 0.06),
      new THREE.Vector3(0.80, 0.86, 1.0).multiplyScalar(2.6)));
    nightSky.frustumCulled = false; nightSky.renderOrder = 1;
    scene.add(nightSky);
    daySky = new THREE.Mesh(new THREE.SphereGeometry(3000, 48, 24), skyMaterial(false, LOOKS.day.sun, j.rot_day * rad, LOOKS.day.skyK,
      new THREE.Vector3(sn[0], sn[1], sn[2]).multiplyScalar(700)));
    daySky.frustumCulled = false; daySky.renderOrder = 1;
    scene.add(daySky);
  }

  /* light from all round: by Day the header's sky with the sunlit ground under it; by Night the dome over a dark ground */
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envScene = (top) => {
    const s = new THREE.Scene();
    s.add(top);
    const ground = new THREE.Mesh(new THREE.CircleGeometry(60, 32), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.18, 0.14, 0.10), side: THREE.DoubleSide }));
    ground.rotation.x = -Math.PI / 2; ground.position.y = -2;
    s.add(ground);
    return { s, ground };
  };
  envSky = pmrem.fromEquirectangular(skyDay).texture;            /* the sky as it is: what the water mirrors */
  { const lit = skyLight(skyDay, LOOKS.day); envDay = pmrem.fromEquirectangular(lit.tex).texture; LOOKS.day.envI = lit.envI; lit.tex.dispose(); }
  const nsE = new THREE.Mesh(new THREE.SphereGeometry(50, 32, 16), nightSky.material);
  const eN = envScene(nsE); eN.ground.material.color.setRGB(0.008, 0.009, 0.012);
  envNight = pmrem.fromScene(eN.s, 0, 0.1, 200).texture;
  pmrem.dispose();

  /* the lamps by Night: steady flames in the city mesh, a soft glow round each, and the nearest few lighting the walls */
  LIGHTS = json.lights.map(l => ({ x: l[0], y: l[1], z: l[2], w: l[3], kind: l[4] }));
  const gp = new Float32Array(LIGHTS.length * 3);
  LIGHTS.forEach((l, i) => { gp[i * 3] = l.x; gp[i * 3 + 1] = l.y + (l.kind === 'brazier' ? 0.7 : 0.45); gp[i * 3 + 2] = l.z; });
  const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(gp, 3));
  glows = new THREE.Points(gg, new THREE.PointsMaterial({ map: glowTexture(), size: 2.6, sizeAttenuation: true, transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending, color: new THREE.Color(1.0, 0.75, 0.5), fog: true }));
  glows.frustumCulled = false; glows.renderOrder = 5;
  scene.add(glows);
  for (let i = 0; i < (weak ? 4 : 8); i++) {
    const p = new THREE.PointLight(new THREE.Color(1.0, 0.52, 0.18), 0, 30, 2);
    p.userData.target = 0;
    scene.add(p); pool.push(p);
  }

  /* the walker's floor and walls: a bounding volume for each mesh, built a few at a time so the page keeps breathing */
  for (let i = 0; i < chunks.length; i++) {
    const g = chunks[i].geometry;
    g.boundsTree = new MeshBVH(g, { maxLeafSize: 12 });
    progress(0.56 + 0.3 * (i + 1) / chunks.length, 'Paving the streets');
    if (i % 3 === 2) await nextFrame();
  }

  /* where the walk begins */
  W.pos.set(CFG.start.x, 0, CFG.start.z);
  W.pos.y = groundAt(W.pos.x, 60, W.pos.z, 90) ?? 3.5;
  W.eyeY = W.pos.y + CFG.eye;
  W.yaw = W.tYaw = CFG.start.yaw; W.pitch = W.tPitch = CFG.start.pitch;

  progress(0.9, 'Lighting the city');
  applyLook(look, true);
  placeScatter(true);
  update(0);
  /* compile both looks before the first picture, so turning Day to Night never stops the page */
  try {
    applyLook(look === 'day' ? 'night' : 'day', true);
    await renderer.compileAsync(scene, camera);
    applyLook(look, true);
    await renderer.compileAsync(scene, camera);
  } catch (e) { applyLook(look, true); }
  progress(1, 'Ready');
  mode = 'live';
  renderer.shadowMap.needsUpdate = true;
  render();
  veil.classList.add('gone');
  showHint();
  wake();
}

/* ---------------------------------------------------------------- Day and Night */
function applyLook(l, quiet) {
  const L = LOOKS[l];
  nightSky.visible = l === 'night'; daySky.visible = l === 'day';
  scene.environment = l === 'day' ? envDay : envNight;
  scene.environmentIntensity = L.envI;
  scene.background = null;
  daySky.material.uniforms.uK.value = LOOKS.day.skyK;
  for (const w of waters) { w.material.envMap = l === 'day' ? envSky : envNight; w.material.envMapIntensity = l === 'day' ? LOOKS.day.skyK : L.envI; w.material.needsUpdate = true; }
  renderer.setClearColor(L.clear);
  sun.color.copy(L.col); sun.intensity = L.sunI;
  scene.fog.color.copy(L.fog); scene.fog.density = L.fogD;
  renderer.toneMappingExposure = L.exposure;
  U.uNight.value = L.night;
  U.uAmb.value = l === 'day' ? qn('da', 0.55) : 0.004;
  /* what the sunlit walls throw back into the shade (warm by Day); by Night the moon's is too faint to count */
  if (l === 'day') U.uBounce.value.setRGB(1.0, 0.80, 0.58).multiplyScalar(qn('dbn', 0.85)); else U.uBounce.value.setRGB(0.004, 0.005, 0.008);
  glows.visible = l === 'night';
  for (const p of pool) p.visible = l === 'night';
  shadowAt.set(1e9, 0, 0);
  placeShadow();
  if (!quiet) { pickLamps(true); wake(); }
}
function setLook(l) {
  if (l !== 'day' && l !== 'night') return;
  look = l;
  root.dataset.look = l;
  kDay.setAttribute('aria-pressed', String(l === 'day'));
  kNight.setAttribute('aria-pressed', String(l === 'night'));
  if (mode === 'live') applyLook(l);
  else if (mode === 'still') $('still-img').src = stillSrc(l);
  else $('veil-pic').style.backgroundImage = 'url("' + stillSrc(l) + '")';
}
kDay.setAttribute('aria-pressed', String(look === 'day'));
kNight.setAttribute('aria-pressed', String(look === 'night'));
kDay.addEventListener('click', () => setLook('day'));
kNight.addEventListener('click', () => setLook('night'));
if (EMBED) {
  window.addEventListener('message', ev => {
    const d = ev.data;
    if (ev.source === parent && d && d.street === 'look' && (d.look === 'day' || d.look === 'night') && d.look !== look) setLook(d.look);
  });
} else {
  /* the page's own theme, followed at once when it turns by itself */
  new MutationObserver(() => setLook(themeLook())).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { if (!root.dataset.theme) setLook(themeLook()); });
}

/* ---------------------------------------------------------------- shadows, lamps and what stands near: placed round the walker */
function placeShadow() {
  if (shadowAt.distanceToSquared(W.pos) < 36 * 36) return;
  const L = LOOKS[look];
  /* snapped to whole texels of the shadow map, so a new place never makes the edges crawl */
  const step = (2 * SHADOW_R) / SHADOW;
  const zc = L.sun.clone().normalize(), xc = new THREE.Vector3(0, 1, 0).cross(zc).normalize(), yc = zc.clone().cross(xc);
  const c = new THREE.Vector3().addScaledVector(xc, Math.round(W.pos.dot(xc) / step) * step)
    .addScaledVector(yc, Math.round(W.pos.dot(yc) / step) * step).addScaledVector(zc, W.pos.dot(zc));
  shadowAt.copy(W.pos);
  sun.target.position.copy(c);
  sun.position.copy(c).addScaledVector(L.sun, 600);
  sun.target.updateMatrixWorld(); sun.updateMatrixWorld();
  renderer.shadowMap.needsUpdate = true;
  placeScatter(true);
}
let palmAt = new THREE.Vector3(1e9, 0, 0), scatterAt = new THREE.Vector3(1e9, 0, 0);
function placePalms(force) {
  if (!force && palmAt.distanceToSquared(W.pos) < 5 * 5) return;
  palmAt.copy(W.pos);
  const NEAR2 = (weak ? 55 : 80) ** 2;
  const nn = palms.near.map(() => 0), ff = palms.far.map(() => 0);
  palms.byV.forEach((list, v) => {
    for (const i of list) {
      const p = palms.P[i], dx = p[0] - W.pos.x, dz = p[2] - W.pos.z;
      if (dx * dx + dz * dz < NEAR2) palms.near[v].setMatrixAt(nn[v]++, palms.pm[i]);
      else palms.far[v].setMatrixAt(ff[v]++, palms.pm[i]);
    }
    palms.near[v].count = nn[v]; palms.far[v].count = ff[v];
    palms.near[v].instanceMatrix.needsUpdate = true; palms.far[v].instanceMatrix.needsUpdate = true;
  });
}
function placeScatter(force) {
  if (!force && scatterAt.distanceToSquared(W.pos) < 30 * 30) return;
  scatterAt.copy(W.pos);
  for (const s of scatters) {
    let n = 0;
    for (let i = 0; i < s.mats.length; i++) {
      const dx = s.xz[i][0] - W.pos.x, dz = s.xz[i][1] - W.pos.z;
      if (dx * dx + dz * dz < s.r2) s.im.setMatrixAt(n++, s.mats[i]);
    }
    s.im.count = n; s.im.instanceMatrix.needsUpdate = true;
  }
  placeTrees(true);
  placePalms(true);
}
/* the trees near at hand in their full leaf, those across the square in a lighter one, the far ones lighter still; looked at again
   every few steps */
let treeAt = new THREE.Vector3(1e9, 0, 0);
function placeTrees(force) {
  if (!force && treeAt.distanceToSquared(W.pos) < 3 * 3) return;
  treeAt.copy(W.pos);
  const near2 = (weak ? 18 : 26) ** 2, mid2 = (weak ? 50 : 75) ** 2;
  for (const t of trees) {
    const n = { near: 0, mid: 0, far: 0 };
    for (let i = 0; i < t.mats.length; i++) {
      const dx = t.xz[i][0] - W.pos.x, dz = t.xz[i][1] - W.pos.z, d2 = dx * dx + dz * dz;
      const lvl = d2 < near2 ? 'near' : d2 < mid2 ? 'mid' : d2 < t.far2 ? 'far' : null;
      if (!lvl) continue;
      for (const im of t.lv[lvl]) im.setMatrixAt(n[lvl], t.mats[i]);
      n[lvl]++;
    }
    for (const lvl of ['near', 'mid', 'far']) for (const im of t.lv[lvl]) { im.count = n[lvl]; im.instanceMatrix.needsUpdate = true; }
  }
}
let lampAt = new THREE.Vector3(1e9, 0, 0);
function pickLamps(force) {
  if (look !== 'night') return;
  if (!force && lampAt.distanceToSquared(W.pos) < 4 * 4) return;
  lampAt.copy(W.pos);
  const near = LIGHTS.map(l => [l, (l.x - W.pos.x) ** 2 + (l.z - W.pos.z) ** 2]).filter(a => a[1] < 150 * 150).sort((a, b) => a[1] - b[1]).slice(0, pool.length);
  pool.forEach((p, i) => {
    const a = near[i];
    if (!a) { p.userData.target = 0; return; }
    const l = a[0];
    const moved = p.position.distanceToSquared(new THREE.Vector3(l.x, l.y + 0.5, l.z)) > 0.01;
    if (moved) { p.intensity = 0; p.position.set(l.x, l.y + 0.5, l.z); }
    p.color.setRGB(1.0, l.kind === 'lamp' ? 0.62 : 0.52, l.kind === 'lamp' ? 0.30 : 0.18);
    p.distance = l.kind === 'brazier' ? 36 : 28;
    p.userData.target = l.kind === 'brazier' ? 70 : l.kind === 'inside' ? 30 : 42;
  });
}

/* ---------------------------------------------------------------- walking */
const W = { pos: new THREE.Vector3(), vel: new THREE.Vector3(), eyeY: 0, yaw: 0, pitch: 0, tYaw: 0, tPitch: 0, fov: CFG.fov, tFov: CFG.fov };
const keys = new Set();
let goal = null, goalT = 0, goalFrom = new THREE.Vector3();
const ray = new THREE.Raycaster(); ray.firstHitOnly = true;
const DOWN = new THREE.Vector3(0, -1, 0);
const _o = new THREE.Vector3(), _seg = new THREE.Line3(), _box = new THREE.Box3(), _tp = new THREE.Vector3(), _cp = new THREE.Vector3(), _d = new THREE.Vector3();
function chunksAt(x, z, r) {
  return chunks.filter(m => { const b = m.userData.box; return x > b.min.x - r && x < b.max.x + r && z > b.min.z - r && z < b.max.z + r; });
}
function groundAt(x, y, z, reach) {
  const up = reach ? 0 : CFG.stepUp + 0.05;
  _o.set(x, y + up, z);
  ray.set(_o, DOWN); ray.near = 0; ray.far = reach || (up + CFG.drop);
  const hits = ray.intersectObjects(chunksAt(x, z, 0), false);
  let best = null;
  for (const h of hits) if (best === null || h.point.y > best) best = h.point.y;
  return best;
}
/* the walls: a capsule from just over a step to the top of the head, pushed out of every triangle it meets, sideways only */
function collide(p) {
  const r = CFG.radius;
  _seg.start.set(p.x, p.y + CFG.stepUp + r, p.z);
  _seg.end.set(p.x, p.y + 1.78 - r, p.z);
  for (let it = 0; it < 4; it++) {
    let moved = false;
    _box.makeEmpty(); _box.expandByPoint(_seg.start); _box.expandByPoint(_seg.end); _box.expandByScalar(r);
    for (const m of chunksAt(_seg.start.x, _seg.start.z, r + 1)) {
      const bvh = m.geometry.boundsTree;
      if (!bvh) continue;
      bvh.shapecast({
        intersectsBounds: box => box.intersectsBox(_box),
        intersectsTriangle: tri => {
          const dist = tri.closestPointToSegment(_seg, _tp, _cp);
          if (dist < r) {
            _d.subVectors(_cp, _tp);
            const full = _d.length();
            _d.y = 0;
            const hl = _d.length();
            if (full < 1e-6 || hl < 0.3 * full) return false;   /* a floor or a ceiling: not a wall */
            _d.multiplyScalar((r - dist) / hl);
            _seg.start.add(_d); _seg.end.add(_d);
            moved = true;
          }
          return false;
        },
      });
    }
    if (!moved) break;
  }
  p.x = _seg.start.x; p.z = _seg.start.z;
}
function pushPlants(p) {
  for (const [x, z, r0] of plantsXZ) {
    const dx = p.x - x, dz = p.z - z;
    if (Math.abs(dx) > 2 || Math.abs(dz) > 2) continue;
    const d = Math.hypot(dx, dz), r = r0 + CFG.radius;
    if (d < r && d > 1e-4) { p.x = x + dx / d * r; p.z = z + dz / d * r; }
  }
}
const _t = new THREE.Vector3();
function tryMove(nx, nz) {
  _t.set(nx, W.pos.y, nz);
  collide(_t);
  pushPlants(_t);
  const g = groundAt(_t.x, W.pos.y, _t.z);
  if (g === null || g < CFG.water || g > W.pos.y + CFG.stepUp) return false;   /* the river, a drop too deep, a rise too high */
  W.pos.x = _t.x; W.pos.z = _t.z; W.pos.y = g;
  return true;
}
function step(dt) {
  const nx = W.pos.x + W.vel.x * dt, nz = W.pos.z + W.vel.z * dt;
  if (tryMove(nx, nz)) return true;
  if (tryMove(nx, W.pos.z)) { W.vel.z *= 0.5; return true; }        /* slide along what stopped it */
  if (tryMove(W.pos.x, nz)) { W.vel.x *= 0.5; return true; }
  W.vel.multiplyScalar(0.3);
  return false;
}
function update(dt) {
  let busy = false;
  const k = 1 - Math.exp(-dt * 14);
  if (keys.has('arrowleft') || keys.has('q')) { W.tYaw += dt * 1.5; busy = true; }
  if (keys.has('arrowright') || keys.has('e')) { W.tYaw -= dt * 1.5; busy = true; }
  if (keys.has('+') || keys.has('=')) { W.tFov = Math.max(CFG.fovMin, W.tFov - dt * 30); busy = true; }
  if (keys.has('-') || keys.has('_')) { W.tFov = Math.min(CFG.fovMax, W.tFov + dt * 30); busy = true; }
  W.yaw += (W.tYaw - W.yaw) * k; W.pitch += (W.tPitch - W.pitch) * k;
  W.fov += (W.tFov - W.fov) * (1 - Math.exp(-dt * 9));
  if (Math.abs(W.tYaw - W.yaw) > 2e-4 || Math.abs(W.tPitch - W.pitch) > 2e-4 || Math.abs(W.tFov - W.fov) > 0.02) busy = true;
  let fx = 0, fz = 0;
  if (keys.has('w') || keys.has('arrowup')) fz -= 1;
  if (keys.has('s') || keys.has('arrowdown')) fz += 1;
  if (keys.has('a')) fx -= 1;
  if (keys.has('d')) fx += 1;
  if (pad.on) { fx += pad.x; fz += pad.y; }
  const speed = keys.has('shift') || pad.run ? CFG.run : CFG.walk;
  let wx = 0, wz = 0;
  if (fx || fz) {
    goal = null;
    const sn = Math.sin(W.yaw), cs = Math.cos(W.yaw);
    wx = fx * cs + fz * sn; wz = -fx * sn + fz * cs;
    const l = Math.hypot(wx, wz); if (l > 1) { wx /= l; wz /= l; }
    wx *= speed; wz *= speed;
  } else if (goal) {
    const dx = goal.x - W.pos.x, dz = goal.z - W.pos.z, d = Math.hypot(dx, dz);
    goalT += dt;
    if (d < 0.5) goal = null;
    else if (goalT > 0.8) {
      if (goalFrom.distanceTo(W.pos) < 0.25) goal = null;            /* walked into something: stop there */
      goalFrom.copy(W.pos); goalT = 0;
    }
    if (goal) { const s = Math.min(CFG.walk * 1.15, d * 1.8 + 0.3); wx = dx / d * s; wz = dz / d * s; }
  }
  const a = 1 - Math.exp(-dt * ((wx || wz) ? 6.5 : 9));
  W.vel.x += (wx - W.vel.x) * a; W.vel.z += (wz - W.vel.z) * a;
  if (W.vel.x * W.vel.x + W.vel.z * W.vel.z > 2e-4) { step(dt); busy = true; }
  else W.vel.set(0, 0, 0);
  const eyeT = W.pos.y + CFG.eye;
  W.eyeY += (eyeT - W.eyeY) * (1 - Math.exp(-dt * 11));
  if (Math.abs(eyeT - W.eyeY) > 0.003) busy = true;
  camera.position.set(W.pos.x, W.eyeY, W.pos.z);
  camera.rotation.set(W.pitch, W.yaw, 0);
  if (Math.abs(camera.fov - W.fov) > 0.005) { camera.fov = W.fov; camera.updateProjectionMatrix(); }
  if (busy) { placePalms(false); placeTrees(false); placeScatter(false); placeShadow(); pickLamps(false); }
  nightSky.position.copy(camera.position); daySky.position.copy(camera.position);
  return busy;
}

/* ---------------------------------------------------------------- hands, keys and pad */
const pointers = new Map();
let pinch0 = 0, fov0 = CFG.fov, downAt = null;
canvas.addEventListener('pointerdown', e => {
  if (mode !== 'live') return;
  canvas.setPointerCapture(e.pointerId);
  pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pointers.size === 1) downAt = { x: e.clientX, y: e.clientY, t: performance.now(), moved: 0 };
  if (pointers.size === 2) { const [a, b] = [...pointers.values()]; pinch0 = Math.hypot(a.x - b.x, a.y - b.y); fov0 = W.tFov; downAt = null; }
  canvas.classList.add('dragging');
  wake();
});
canvas.addEventListener('pointermove', e => {
  const p = pointers.get(e.pointerId);
  if (!p) return;
  const dx = e.clientX - p.x, dy = e.clientY - p.y;
  p.x = e.clientX; p.y = e.clientY;
  if (pointers.size === 1) {
    const s = 0.0042 * (W.fov / CFG.fov) * (touch ? 1.25 : 1);
    W.tYaw += dx * s;
    W.tPitch = Math.max(-1.25, Math.min(1.25, W.tPitch + dy * s));
    if (downAt) downAt.moved += Math.abs(dx) + Math.abs(dy);
    hideHint();
  } else if (pointers.size === 2) {
    const [a, b] = [...pointers.values()];
    const d = Math.hypot(a.x - b.x, a.y - b.y);
    if (pinch0 > 0) W.tFov = Math.max(CFG.fovMin, Math.min(CFG.fovMax, fov0 * pinch0 / Math.max(20, d)));
  }
  wake();
});
function endPointer(e) {
  if (!pointers.has(e.pointerId)) return;
  pointers.delete(e.pointerId);
  if (!pointers.size) canvas.classList.remove('dragging');
  if (downAt && pointers.size === 0 && downAt.moved < 7 && performance.now() - downAt.t < 450) walkTo(e.clientX, e.clientY);
  downAt = null;
}
canvas.addEventListener('pointerup', endPointer);
canvas.addEventListener('pointercancel', endPointer);
canvas.addEventListener('wheel', e => {
  e.preventDefault();
  W.tFov = Math.max(CFG.fovMin, Math.min(CFG.fovMax, W.tFov * Math.exp(e.deltaY * 0.0011)));
  wake();
}, { passive: false });
function walkTo(cx, cy) {
  const r = canvas.getBoundingClientRect();
  const ndc = new THREE.Vector2(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(ndc, camera); ray.near = 0; ray.far = 600;
  const hits = ray.intersectObjects(chunks, false);
  if (!hits.length) return;
  const h = hits[0];
  const n = h.face ? h.face.normal : null;
  const pt = h.point.clone();
  if (!(n && Math.abs(n.y) > 0.6)) pt.addScaledVector(ray.ray.direction, -0.8);   /* a wall: walk to its foot */
  goal = pt; goalT = 0; goalFrom.copy(W.pos);
  hideHint();
  wake();
}
const MOVE_KEYS = ['w', 'a', 's', 'd', 'q', 'e', 'arrowup', 'arrowdown', 'arrowleft', 'arrowright', 'shift', '+', '=', '-', '_'];
addEventListener('keydown', e => {
  if (e.target && e.target.closest && e.target.closest('input,textarea,select')) return;
  const k = e.key.toLowerCase();
  if (k === 'escape' && EMBED) { leave(); return; }
  if (MOVE_KEYS.includes(k)) {
    if (!(e.metaKey || e.ctrlKey || e.altKey)) { keys.add(k); if (k !== 'shift') e.preventDefault(); hideHint(); wake(); }
  }
});
addEventListener('keyup', e => keys.delete(e.key.toLowerCase()));
addEventListener('blur', () => keys.clear());
const pad = { on: false, x: 0, y: 0, run: false, id: null };
if (touch) {
  const el = $('pad'), knob = $('knob');
  el.hidden = false;
  const move = e => {
    const r = el.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    let dx = (e.clientX - cx) / (r.width / 2), dy = (e.clientY - cy) / (r.height / 2);
    const l = Math.hypot(dx, dy); if (l > 1) { dx /= l; dy /= l; }
    pad.x = Math.abs(dx) < 0.12 ? 0 : dx; pad.y = Math.abs(dy) < 0.12 ? 0 : dy; pad.run = l > 0.92;
    knob.style.transform = 'translate(' + (dx * 34).toFixed(1) + 'px,' + (dy * 34).toFixed(1) + 'px)';
  };
  el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); pad.on = true; pad.id = e.pointerId; move(e); hideHint(); wake(); e.stopPropagation(); });
  el.addEventListener('pointermove', e => { if (pad.on && e.pointerId === pad.id) { move(e); wake(); } });
  const end = () => { pad.on = false; pad.x = pad.y = 0; pad.run = false; knob.style.transform = ''; };
  el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end);
}
/* places to go to at once: the veil comes up, the walker stands there, the veil goes */
const kPlaces = $('k-places'), panel = $('places'), fade = $('fade');
PLACES.forEach(p => {
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'key place';
  b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + SIGNS[p.sign] + '</svg><span><b></b><small></small></span>';
  b.querySelector('b').textContent = p.name; b.querySelector('small').textContent = p.line;
  b.addEventListener('click', () => { closePlaces(); goTo(p); });
  panel.appendChild(b);
});
function closePlaces() { panel.hidden = true; kPlaces.setAttribute('aria-expanded', 'false'); }
kPlaces.addEventListener('click', () => { const open = panel.hidden; panel.hidden = !open; kPlaces.setAttribute('aria-expanded', String(open)); });
addEventListener('pointerdown', e => { if (!panel.hidden && !panel.contains(e.target) && !kPlaces.contains(e.target)) closePlaces(); });
function goTo(p) {
  if (mode !== 'live') return;
  fade.classList.add('on');
  setTimeout(() => { window.__urbs.go(p); setTimeout(() => fade.classList.remove('on'), 60); }, reduce ? 0 : 380);
}
let hintTimer = 0;
function showHint() { hint.classList.remove('gone'); clearTimeout(hintTimer); hintTimer = setTimeout(hideHint, 9000); }
function hideHint() { if (!hint.classList.contains('gone')) { clearTimeout(hintTimer); hintTimer = setTimeout(() => hint.classList.add('gone'), 1500); } }

/* ---------------------------------------------------------------- the frame: as fast as the eye needs while moving, calmer at rest */
let last = 0, lastDraw = 0, busyUntil = 0, dpr = DPR_MAX, gapSum = 0, gapN = 0, drewLast = false, lastRaf = 0;
function wake() { busyUntil = performance.now() + 600; if (!raf && mode === 'live' && !document.hidden) raf = requestAnimationFrame(frame); }
function render() {
  U.uTime.value = performance.now() / 1000;
  UCT.value = clockFix ?? (reduce ? T0 : T0 + performance.now() / 1000);   /* the clouds keep still for those who ask for less motion */
  for (const p of pool) { const t = p.userData.target || 0; p.intensity += (t - p.intensity) * 0.12; }
  renderer.render(scene, camera);
  if (NOPURPLE) noPurplePass();
}
/* the copy that shows no purple: the finished picture (the lamps' glows laid over it and the softened edges of its shapes included,
   which no single surface's grade can reach) copied from the screen and laid back over it once through the same grade */
let npPass = null;
function noPurplePass() {
  if (!npPass) {
    const mat = new THREE.ShaderMaterial({
      uniforms: { tScreen: { value: null } }, toneMapped: false, depthTest: false, depthWrite: false,
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      fragmentShader: NP_GLSL + 'uniform sampler2D tScreen; varying vec2 vUv;\nvoid main() { gl_FragColor = vec4(npShown(texture2D(tScreen, vUv).rgb), 1.0); }',
    });
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat); quad.frustumCulled = false;
    const sc = new THREE.Scene(); sc.add(quad);
    npPass = { mat, sc, cam: new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), tex: null, v: new THREE.Vector2(), w: 0, h: 0 };
  }
  renderer.getDrawingBufferSize(npPass.v);
  if (!npPass.tex || npPass.w !== npPass.v.x || npPass.h !== npPass.v.y) {
    if (npPass.tex) npPass.tex.dispose();
    npPass.tex = new THREE.FramebufferTexture(npPass.v.x, npPass.v.y);
    npPass.tex.minFilter = npPass.tex.magFilter = THREE.NearestFilter;
    npPass.w = npPass.v.x; npPass.h = npPass.v.y; npPass.mat.uniforms.tScreen.value = npPass.tex;
  }
  renderer.copyFramebufferToTexture(npPass.tex);
  const ac = renderer.autoClear; renderer.autoClear = false;
  renderer.render(npPass.sc, npPass.cam);
  renderer.autoClear = ac;
}
function frame(now) {
  raf = 0;
  if (mode !== 'live' || document.hidden) return;
  raf = requestAnimationFrame(frame);
  const gap = lastRaf ? now - lastRaf : 16.7; lastRaf = now;
  if (drewLast && gap < 250) {               /* how long a drawn frame really takes: the picture grows finer or coarser to keep it smooth */
    gapSum += gap; gapN++;
    if (gapN >= 45) {
      const avg = gapSum / gapN; gapSum = gapN = 0;
      const target = 1000 / FPS_MOVE;
      if (avg > target * 1.55 && dpr > 0.6) { dpr = Math.max(0.6, dpr - 0.12); renderer.setPixelRatio(dpr); renderer.setSize(innerWidth, innerHeight, false); }
      else if (avg < target * 1.08 && dpr < DPR_MAX) { dpr = Math.min(DPR_MAX, dpr + 0.06); renderer.setPixelRatio(dpr); renderer.setSize(innerWidth, innerHeight, false); }
    }
  }
  drewLast = false;
  const dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
  const busy = update(dt) || now < busyUntil;
  if (busy) busyUntil = Math.max(busyUntil, now + 250);
  const fps = busy ? FPS_MOVE : (reduce ? 0 : FPS_REST);
  if (!fps) { if (!busy) { cancelAnimationFrame(raf); raf = 0; } return; }
  if (now - lastDraw < 1000 / fps - 2) return;
  lastDraw = now;
  render();
  drewLast = busy;
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) { last = 0; lastRaf = 0; wake(); } });
addEventListener('resize', () => {
  if (!renderer) return;
  renderer.setSize(innerWidth, innerHeight, false);
  if (camera) { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
  if (mode === 'live') { render(); wake(); }
});

/* for checks: where the walker stands, and a way to stand elsewhere (the places menu uses it too) */
window.__urbs = {
  state: () => ({ mode, look, x: W.pos.x, y: W.pos.y, z: W.pos.z, yaw: W.yaw, pitch: W.pitch, fov: W.fov, dpr }),
  go(p) {
    W.pos.set(p.x, 0, p.z);
    W.pos.y = groundAt(p.x, 120, p.z, 140) ?? 3.5;
    W.eyeY = W.pos.y + CFG.eye;
    W.yaw = W.tYaw = p.yaw || 0; W.pitch = W.tPitch = p.pitch || 0;
    W.vel.set(0, 0, 0); goal = null;
    placeShadow(); placeScatter(true); pickLamps(true); update(0); render(); wake();
    return this.state();
  },
  places: PLACES,
  ground: (x, z) => groundAt(x, 120, z, 140),
  look: setLook,
  clock(t) { clockFix = t; if (mode === 'live') render(); },
};

build().catch(e => { console.warn('urbs: live start failed', e); useStill('none'); });
