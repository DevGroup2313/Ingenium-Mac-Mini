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
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { N8AOPass } from 'n8ao';
import { makePeople } from './people.js';

THREE.Mesh.prototype.raycast = acceleratedRaycast;

/* numbers a check may set in the page's address (?ds=5 and so on); nothing else reads them */
const Q = new URLSearchParams(location.search);
const qn = (k, d) => { const v = parseFloat(Q.get(k)); return Number.isFinite(v) ? v : d; };

/* Blender's AgX with its look "Medium High Contrast", as the header was rendered (babylon7.py): three's AgX, and before its curve
   the look's contrast of 1.2 in AgX's log space about middle grey (Blender's config.ocio: GradingPrimary, log, pivot -0.2).
   After the curve, a milder form of AgX's own look "Punchy" (a power on the curve's output and a saturation about its luminance, as in
   Benjamin Wrensch's minimal AgX): the middle tones deeper and the colours fuller, the highlights kept, so the city is not pale */
const GRADE = { pow: qn('gp', 1.3), sat: qn('gs', 1.24) };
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
	/* by Night the exposure comes 64 higher (applyLook), which says it is night */
	float nightG = step( 32.0, toneMappingExposure );
	color *= toneMappingExposure - 64.0 * nightG;
	if ( nightG > 0.5 ) {
		/* by moonlight the eye sees what is dim without its colour (the rods see none), a cool grey; what the fire lights keeps its own
		   colour, more of it the brighter it is. So the moonlit gate is a dark grey-blue, not a bright blue, and the walls by the
		   torches stay warm */
		float lumN = dot( color, vec3( 0.2126, 0.7152, 0.0722 ) );
		float keep = mix( ${qn('nsat', 0.24).toFixed(3)}, 1.0, smoothstep( -4.3, -0.2, log2( max( lumN, 1e-6 ) ) ) );
		color = mix( vec3( lumN ) * vec3( 0.92, 0.98, 1.10 ), color, keep );
	}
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
function toneJS(r, g, b, exposure, night) {
  if (night) {
    /* as the curve does by Night: what is dim toward a cool grey */
    const e = exposure, l = (0.2126 * r + 0.7152 * g + 0.0722 * b) * e, t = Math.min(1, Math.max(0, (Math.log2(Math.max(l, 1e-6)) + 4.3) / 4.1));
    const keep = qn('nsat', 0.24) + (1 - qn('nsat', 0.24)) * t * t * (3 - 2 * t);
    r = (l * 0.92 + (r * e - l * 0.92) * keep) / e; g = (l * 0.98 + (g * e - l * 0.98) * keep) / e; b = (l * 1.10 + (b * e - l * 1.10) * keep) / e;
  }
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
  return new THREE.Color().setRGB(enc(v[0]), enc(v[1]), enc(v[2]), THREE.SRGBColorSpace);
}

const $ = id => document.getElementById(id);
const root = document.documentElement;
const EMBED = (typeof window.STREET_EMBED === 'object' && window.STREET_EMBED) || null;
// the city's words in the app's language (src/words.js, set before the city's data); English where it is missing
const WORDS = (typeof window.URBS_WORDS === 'object' && window.URBS_WORDS) || null;
const say = (k, en) => (WORDS && WORDS.t(k)) || en;
const touch = matchMedia('(hover: none)').matches || Q.has('touch');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const DATA = window.URBS_DATA || {};
const UA = navigator.userAgent || '';
const weak = !Q.has('strong') && (touch || /Android|iPhone|iPad|Silk|Kindle|KF[A-Z]{2,4}/.test(UA) || (navigator.hardwareConcurrency || 8) <= 4 || Q.has('weak'));
// Soft shadows without a moving dither. three's PCF turns five taps by a screen
// noise per pixel (meant to be smoothed over frames), which shows as a fine
// crosshatch in still shade. Here the taps stand on a fixed grid of hardware
// filtered samples (a tent filter): 16 taps on strong devices, 9 on weak ones.
{
  const PCF_N = weak ? 3 : 4;
  const old = THREE.ShaderChunk.shadowmap_pars_fragment;
  const a = old.indexOf('float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;', old.indexOf('SHADOWMAP_TYPE_PCF'));
  const b = old.indexOf(') * 0.2;', a);
  if (a > 0 && b > a) {
    const grid = /* glsl */`
				float sh = 0.0;
				const int PN = ${PCF_N};
				vec2 st = radius / ${((PCF_N - 1) / 2).toFixed(2)} * 0.75;
				for ( int i = 0; i < PN; i ++ ) for ( int j = 0; j < PN; j ++ ) {
					vec2 o = ( vec2( float( i ), float( j ) ) - ${((PCF_N - 1) / 2).toFixed(2)} ) * st;
					sh += texture( shadowMap, vec3( shadowCoord.xy + o, shadowCoord.z ) );
				}
				shadow = sh / float( PN * PN );`;
    THREE.ShaderChunk.shadowmap_pars_fragment = old.slice(0, a) + grid + old.slice(b + ') * 0.2;'.length);
  } else console.warn('urbs: the shadow filter step was not found; three\'s own is used');
}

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
if (touch) { hint.querySelector('.mouse').hidden = true; hint.querySelector('.touchy').hidden = false; root.classList.add('touch'); }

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
  $('why').textContent = why === 'lost' ? say('lost', 'The live city stopped on this device, so its picture is shown.')
    : say('none', 'This device cannot draw the live city, so its picture is shown.');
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
    fog: new THREE.Color(0.80, 0.74, 0.64), fogLin: new THREE.Color(0.80, 0.74, 0.64), fogD: qn('dfd', 0.00070), clear: new THREE.Color(0.40, 0.48, 0.58), night: 0 },
  night: { sun: dirFrom(140, 47.9), col: new THREE.Color(0.62, 0.74, 1.0), sunI: 0.65, envI: 1.0, exposure: 1.516,
    fog: new THREE.Color(0.010, 0.016, 0.032), fogLin: new THREE.Color(qn('nfr', 0.0310), qn('nfg', 0.0316), qn('nfb', 0.0364)), fogD: 0.0015, clear: new THREE.Color(0.020, 0.021, 0.025), night: 1 },
};
const SHADOW = weak ? 2048 : 4096, SHADOW_R = weak ? 115 : 150;
/* sharpness: up to 1.5 device pixels to the canvas pixel where the device has them (lowered at once if the frames run slow).
   The owner's words (18 December 2026): "I don't want them to look like lego buildings and look pixaleted". A phone or a tablet
   (weak) drew at one canvas pixel to the page's pixel and could fall to 0.6 when its frames ran slow, which on a screen of two or
   three device pixels to the page's pixel is the coarse, stepped picture the owner saw. Now a phone or a tablet draws at up to 1.25, and
   no device falls below DPR_MIN: a frame a little slower rather than a picture in coarse steps. */
const DPR_MAX = Math.min(window.devicePixelRatio || 1, weak ? qn('dpr', 1.25) : qn('dpr', 1.5));
const DPR_MIN = Math.min(DPR_MAX, weak ? 0.85 : 1.0);
/* the shade where things meet (N8AO, CC0: ambient occlusion read from the depth of each frame): the foot of each wall on the street,
   under the beams, awnings and parapets, in the window's reveal, between the bricks of a merlon. Drawn at half size and smoothed;
   on a computer only (a phone or a tablet keeps the city's own shade from above, cityAO); ?ao=0 or ?ao=1 for checks */
const AO_ON = Q.has('ao') ? Q.get('ao') !== '0' : !weak;
const FPS_MOVE = weak ? 40 : 60, FPS_REST = weak ? 24 : 30;

/* ---------------------------------------------------------------- shaders: the city */
const U = {
  uTime: { value: 0 }, uNight: { value: 0 }, uWin: { value: 1.7 }, uFlame: { value: 9.0 }, uSway: { value: reduce ? 0 : 1 },
  tPla: { value: null }, tPlaN: { value: null }, tLim: { value: null }, tLimN: { value: null }, uLimM: { value: new THREE.Vector3(1, 1, 1) },
  tTrunk: { value: null }, tTrunkN: { value: null }, tPCrown: { value: null }, tPCrownN: { value: null }, tPStalk: { value: null }, tPLeaf: { value: null }, tWood: { value: null }, tWoodN: { value: null }, uWoodM: { value: new THREE.Vector3(1, 1, 1) }, uBriM: { value: new THREE.Vector3(1, 1, 1) }, tBri: { value: null }, tBriN: { value: null }, tGla: { value: null }, tGlaN: { value: null },
  /* the floors, each from its own photograph, and each photograph's mean (so the floor's colour is set here, its grain from the picture) */
  tPav: { value: null }, tPavN: { value: null }, tEar: { value: null }, tEarN: { value: null }, tSoi: { value: null }, tSoiN: { value: null },
  tGra: { value: null },
  /* 8.62: the city's surfaces stacked (cityStacks, below) */
  tSurf: { value: null }, tSurfN: { value: null },
  uPavM: { value: new THREE.Vector3(1, 1, 1) }, uEarM: { value: new THREE.Vector3(1, 1, 1) }, uSoiM: { value: new THREE.Vector3(1, 1, 1) },
  uGraM: { value: new THREE.Vector3(1, 1, 1) },
  uPavC: { value: new THREE.Vector3(0.392, 0.330, 0.240).multiplyScalar(qn('pk', 1)) }, uEarC: { value: new THREE.Vector3(0.36, 0.28, 0.19) },
  uSoiC: { value: new THREE.Vector3(0.135, 0.098, 0.064) }, uGraC: { value: new THREE.Vector3(0.110, 0.125, 0.052) },
  uAmb: { value: 0.5 },     /* the daylight that reaches into the rooms behind the openings (by Night next to none) */
  /* the city seen from above (its height at each half metre), for the shade of lanes, courts and corners: tHgt, its bounds, on or off;
     uBounce the light thrown back by the sunlit walls into what the open sky cannot reach */
  tHgt: { value: null }, uHB: { value: new THREE.Vector4(0, 0, 1, 1) }, uHY: { value: new THREE.Vector2(0, 1) }, uAOn: { value: 0 },
  uBounce: { value: new THREE.Color(0, 0, 0) }, uFill: { value: new THREE.Color(0, 0, 0) },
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
/* 8.62 (19 December 2026): the city's surfaces in two stacks of pictures (each picture a layer), their colours in one and their normal maps
   in the other, and the glazed brick alone at its full size. Each was a texture of its own: with the city's height, its light and its
   shadow the material read 21, and Apple's graphics chips give a material 16, so on a Mac, an iPhone or an iPad the material could not be
   made and the city's ground, walls and houses were not drawn at all (the owner's words, 19 December 2026: "it only shows water and a lot
   of poorly generated trees"). Now it reads 8. */
uniform highp sampler2DArray tSurf, tSurfN;
uniform sampler2D tGla, tGlaN;
#define L_PLA 0.0
#define L_LIM 1.0
#define L_BRI 2.0
#define L_PAV 3.0
#define L_EAR 4.0
#define L_SOI 5.0
#define L_GRA 6.0
#define L_WOOD 7.0
uniform vec3 uLimM, uWoodM, uBriM, uPavM, uEarM, uSoiM, uGraM, uPavC, uEarC, uSoiC, uGraC;
uniform float uNight, uWin, uFlame, uAmb, uAOn;
const float qn_fall = ${qn('fall', 1).toFixed(3)};
const float qn_bg = ${qn('bg', 0.35).toFixed(3)}, qn_crs = ${qn('crs', 1).toFixed(3)};
const float qn_ln = ${qn('ln', 0.30).toFixed(3)}, qn_mn = ${qn('mn', 0.55).toFixed(3)}, qn_dirt = ${qn('dirt', 1).toFixed(3)}, qn_stk = ${qn('stk', 1).toFixed(3)};
const float qn_lw0 = ${qn('lw0', 0.48).toFixed(3)}, qn_lw1 = ${qn('lw1', 0.60).toFixed(3)}, qn_lk = ${qn('lk', 0.9).toFixed(3)}, qn_bk = ${qn('bk', 0.45).toFixed(3)};
uniform sampler2D tHgt;
uniform vec4 uHB;
uniform vec2 uHY;
uniform vec3 uBounce, uFill;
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
  if (t == tb) { a = vec3(0.50, 0.42, 0.33); lit = big ? 0.55 : 0.22;
    /* 8.77: the far wall of a doorway or an arch lit most low down, by the light the ground throws in, and least toward its head */
    if (big) lit *= mix(1.25, 0.70, smoothstep(0.0, 3.5, h.y - fy)); }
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
  float gRev = 0.0, gSunV = 1.0; vec3 gRevN = vec3(0.0, 1.0, 0.0);
  if (k15 == 14 || k15 == 15) {
    /* an opening: no surface of its own, the room behind it instead (a window's rooms 3.2 m a storey, a doorway's floor its foot) */
    float sd = uHash(floor(vW * 0.8) + 0.5);
    bool win = k15 == 14;
    float fy = win ? vW.y - mod(vFoot, 3.2) : vW.y - vFoot;
    float cy = win ? fy + 2.9 : fy + 60.0;
    vec3 nn = abs(fN.y) < 0.5 ? fN : vec3(0.0, 0.0, 1.0);
    bool drawn = false;
    if (win) {
      /* 8.61: a window is a hole through a thick mud wall, not a black square on it. Its corners say where they stand on it
         (tools/mark_windows.py: red across, green up, blue its own number), so each point of its face knows the window's width and
         height and follows the eye's ray into the wall: onto a jamb, the sill or the head, in the wall's plaster, lit by the sun
         only where the sun reaches past the opening's edges; or through to the back, where a wooden frame holds it (a grille of
         three bars on some) and the room lies beyond */
      vec2 wu = base.rg; float wsd = base.b;
      vec2 ux = vec2(dFdx(wu.x), dFdy(wu.x)), vx = vec2(dFdx(wu.y), dFdy(wu.y));
      float det = ux.x * vx.y - vx.x * ux.y;
      if (abs(det) > 1e-9) {
        vec3 T = (vx.y * dpx - vx.x * dpy) / det, Bv = (ux.x * dpy - ux.y * dpx) / det;
        float W = length(T), Hh = length(Bv);
        if (W > 0.2 && W < 4.0 && Hh > 0.2 && Hh < 4.0 && abs(dot(T / W, Bv / Hh)) < 0.2) {
          vec3 tx = T / W, ty = Bv / Hh, d = normalize(vW - cameraPosition);
          vec3 no = normalize(cross(tx, ty)); if (dot(no, d) > 0.0) no = -no;
          const float DR = 0.42;                      /* the wall's thickness at the window: about two bricks' length */
          vec3 o = vec3(clamp(wu.x, 0.0, 1.0) * W, clamp(wu.y, 0.0, 1.0) * Hh, 0.0);
          vec3 r = vec3(dot(d, tx), dot(d, ty), -dot(d, no));
          float t1 = r.x > 1e-5 ? (W - o.x) / r.x : (r.x < -1e-5 ? -o.x / r.x : 1e9);
          float t2 = r.y > 1e-5 ? (Hh - o.y) / r.y : (r.y < -1e-5 ? -o.y / r.y : 1e9);
          float t3 = DR / max(r.z, 1e-4);
          float t = min(min(t1, t2), t3);
          vec3 h = o + r * t;
          #if NUM_DIR_LIGHTS > 0
          vec3 Lw = normalize((vec4(directionalLights[0].direction, 0.0) * viewMatrix).xyz);
          #else
          vec3 Lw = vec3(0.0, 1.0, 0.0);
          #endif
          vec3 Ll = vec3(dot(Lw, tx), dot(Lw, ty), dot(Lw, no));
          /* does the sun reach this point of the opening, past its edges? (soft at the edge, as the sun's disc is) */
          float sv = 0.0;
          if (Ll.z > 0.02) {
            vec2 e = h.xy + Ll.xy * (h.z / Ll.z);
            vec2 m = min(e, vec2(W, Hh) - e);
            sv = smoothstep(-0.012, 0.012, min(m.x, m.y));
          }
          vec3 pw = vW + d * t;                       /* the point the eye's ray reaches (the frame is square, so t is metres) */
          if (t < t3) {
            vec3 rn = t1 < t2 ? (r.x > 0.0 ? -tx : tx) : (r.y > 0.0 ? -ty : ty);
            float hz = h.z / DR;
            /* the wall's own plaster, darker toward the back where less sky reaches, a little worn on the sill */
            vec3 al = vec3(0.47, 0.40, 0.31) * (0.82 + 0.3 * uNoise(pw * 4.0 + 1.7));
            if (t2 < t1 && r.y < 0.0) al *= 0.86;
            base = al * (0.60 + 0.40 * (1.0 - hz));
            gRev = 1.0; gRevN = rn; gSunV = sv;
            if ((vK & 16) != 0) gIn = al * vec3(1.0, 0.45, 0.13) * uWin * uNight * 0.35 * hz;
          } else {
            float fw = 0.055;
            bool frame = h.x < fw || h.x > W - fw || h.y < fw || h.y > Hh - fw;
            bool bar = wsd < 0.45 && abs(fract(h.x / W * 4.0 + 0.5) - 0.5) * (W / 4.0) < 0.017;
            if (frame || bar) {
              base = vec3(0.115, 0.085, 0.060) * (0.85 + 0.3 * wsd);
              gRev = 1.0; gRevN = no; gSunV = sv;
              if ((vK & 16) != 0) gIn = base * vec3(1.0, 0.45, 0.13) * uWin * uNight * 0.25;
            } else {
              gIn = interior(pw, no, fy, cy, 3.4, (vK & 16) != 0, sd);
              base = vec3(0.004);
            }
          }
          drawn = true;
        }
      }
    }
    if (!drawn) {
      /* one shade for the whole opening: a seed from the point's own cell split an arch down its middle where two cells met */
      gIn = interior(vW, nn, fy, cy, win ? 3.4 : 5.0, (vK & 16) != 0, 0.5);
      base = vec3(0.004);
    }
  } else if (k15 == 4 || k15 == 8 || k15 == 12) {
    /* the floors, each laid from its own photograph: limestone flags on the walks and squares (12), packed earth in the streets and
       courts (4), the gardens' earth under its low green cover (8). Each is laid twice, the second turned and larger, the two mixed
       by a slow noise, so the tile never repeats to the eye; the colour is the floor's own (uPavC, uEarC, uSoiC), the grain the
       photograph's about its mean */
    bool pave = k15 == 12, soil = k15 == 8;
    float sc = pave ? 2.15 : soil ? 2.11 : 4.0;   /* the paving: Poly Haven's red_sandstone_pavement, 2.15 m */
    BoxUV b = boxUV(vW, dpx, dpy, fN, sc);
    const mat2 RT = mat2(0.8, 0.6, -0.6, 0.8);
    vec2 u2 = RT * b.uv * 0.43 + vec2(0.37, 0.71), d2x = RT * b.dx * 0.43, d2y = RT * b.dy * 0.43;
    float mx = smoothstep(0.30, 0.70, uNoise(vW * 0.071 + 3.1));
    vec3 c; vec4 nr;
    if (pave) {
      c = textureGrad(tSurf, vec3(b.uv, L_PAV), b.dx, b.dy).rgb / uPavM;
      nr = textureGrad(tSurfN, vec3(b.uv, L_PAV), b.dx, b.dy);
      float ao = mix(1.0, nr.b, 0.9);
      /* no two stretches of the walk alike: a slow change of tone, a few slabs a little warmer, as limestone from two beds */
      float sl = uNoise(vec3(floor(vW.x / 1.0), 0.0, floor(vW.z / 1.0)) * 0.73);
      c *= (0.90 + 0.16 * uNoise(vW * 0.13)) * mix(vec3(1.0), vec3(1.05, 0.98, 0.90), step(0.78, sl));
      /* the photograph's own pink taken a third of the way to its grey: the stone of the plain, not a polished floor */
      c = mix(vec3(dot(c, vec3(0.2126, 0.7152, 0.0722))), c, 0.68);
      base = uPavC * c * ao;
      /* a city's paving, not a new floor (the owner's words: "I want them to look real"): the plain's dust settled in every joint,
         drifts of it in long soft patches where the wind leaves it, a few dark stains (water thrown out, oil, dung swept away), and
         the stone a little paler and cleaner where the most feet go, down the middle of a way */
      float jn = clamp((1.0 - nr.b) * 1.6, 0.0, 1.0);
      vec3 dust = vec3(0.47, 0.39, 0.29);
      base = mix(base, dust * 0.62, jn * 0.72);
      float dr = smoothstep(0.52, 0.80, uNoise(vW * vec3(0.09, 0.0, 0.035) + 7.3) * 0.75 + uNoise(vW * 0.7) * 0.25);
      base = mix(base, dust * (0.92 + 0.12 * uNoise(vW * 3.1)), dr * 0.55);
      float stn = smoothstep(0.70, 0.86, uNoise(vW * 0.31 + 11.0)) * smoothstep(0.35, 0.7, uNoise(vW * 2.3 + 5.0));
      base *= 1.0 - 0.32 * stn;
      gNs = 0.85 * (1.0 - 0.6 * dr);
    } else if (soil) {
      vec3 s1 = textureGrad(tSurf, vec3(b.uv, L_SOI), b.dx, b.dy).rgb, s2 = textureGrad(tSurf, vec3(u2, L_SOI), d2x, d2y).rgb;
      nr = mix(textureGrad(tSurfN, vec3(b.uv, L_SOI), b.dx, b.dy), textureGrad(tSurfN, vec3(u2, L_SOI), d2x, d2y), mx);
      vec3 cs = uSoiC * mix(s1, s2, mx) / uSoiM;
      /* the low cover: patches of green over the dark earth, thicker where the bed is wide open */
      vec3 g = uGraC * textureGrad(tSurf, vec3(vW.xz / 2.0, L_GRA), dpx.xz / 2.0, dpy.xz / 2.0).rgb / uGraM;
      float cov = smoothstep(0.42, 0.66, uNoise(vW * 0.55) * 0.7 + uNoise(vW * 2.3) * 0.3);
      base = mix(cs, g, cov * 0.6);
      gNs = 0.7;
    } else {
      vec3 e1 = textureGrad(tSurf, vec3(b.uv, L_EAR), b.dx, b.dy).rgb, e2 = textureGrad(tSurf, vec3(u2, L_EAR), d2x, d2y).rgb;
      nr = mix(textureGrad(tSurfN, vec3(b.uv, L_EAR), b.dx, b.dy), textureGrad(tSurfN, vec3(u2, L_EAR), d2x, d2y), mx);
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
    /* mud plaster (babylon7's mat_plaster, Poly Haven's clay_plaster), and on the paler houses an old lime wash over it
       (cracked_concrete_wall): cracked, stained by rain and dust, gone in places so the coat under it shows. The house's own colour
       says how far it is washed: the darker houses bare mud, the palest wholly washed, those between thinly */
    float hl = dot(base, vec3(0.2126, 0.7152, 0.0722));
    float lw = smoothstep(qn_lw0, qn_lw1, hl);
    BoxUV b = boxUV(vW, dpx, dpy, fN, 2.6);
    vec3 t = textureGrad(tSurf, vec3(b.uv, L_PLA), b.dx, b.dy).rgb;
    float bw = dot(t, vec3(0.2126, 0.7152, 0.0722));
    float v0 = mix(0.80, 1.12, clamp((bw - 0.25) / 0.5, 0.0, 1.0));
    float pv = mix(0.84, 1.06, clamp((uNoise(vW * 0.42) - 0.35) / 0.33, 0.0, 1.0));
    vec3 mudC = base * v0 * pv;
    vec2 mudN = textureGrad(tSurfN, vec3(b.uv, L_PLA), b.dx, b.dy).xy * 2.0 - 1.0;
    gT = b.t; gB = b.b;
    vec3 limC = mudC; vec2 limN = mudN;
    if (lw > 0.0) {
      /* laid twice, the second turned and larger, mixed by a slow noise, so no wall shows the same crack twice */
      BoxUV l1 = boxUV(vW, dpx, dpy, fN, 1.6);
      const mat2 RT = mat2(0.8, 0.6, -0.6, 0.8);
      vec2 u2 = RT * l1.uv * 0.47 + vec2(0.29, 0.61), d2x = RT * l1.dx * 0.47, d2y = RT * l1.dy * 0.47;
      float mx = smoothstep(0.32, 0.68, uNoise(vW * 0.09 + 5.7));
      vec3 c = mix(textureGrad(tSurf, vec3(l1.uv, L_LIM), l1.dx, l1.dy).rgb, textureGrad(tSurf, vec3(u2, L_LIM), d2x, d2y).rgb, mx) / uLimM;
      vec4 n1 = textureGrad(tSurfN, vec3(l1.uv, L_LIM), l1.dx, l1.dy), n2 = textureGrad(tSurfN, vec3(u2, L_LIM), d2x, d2y);
      /* the wash is worn in some stretches and low on the wall (rain, splash, carts); elsewhere it holds, even and pale */
      float wz = clamp(smoothstep(0.42, 0.78, uNoise(vW * 0.11 + 1.3)) + (1.0 - smoothstep(0.3, 2.2, vFoot)) * 0.7, 0.0, 1.0);
      float k = qn_lk * (0.28 + 0.72 * wz);
      limN = mix(n1.xy * 2.0 - 1.0, transpose(RT) * (n2.xy * 2.0 - 1.0), mx) * (0.45 + 0.55 * wz);
      float ao = mix(1.0, mix(n1.b, n2.b, mx), 0.5 * k);
      /* the photograph's stains and its bared patches laid over the house's own colour, its pale wash a little warmed by the dust */
      limC = base * mix(vec3(1.0), c * vec3(1.0, 0.985, 0.955), k) * ao * (0.93 + 0.1 * pv);
    }
    base = mix(mudC, limC, lw);
    /* 8.77: the relief calmer, the lime wash most of all. At full strength the photograph's crazing stood up from the wall in small
       puffed cells, as crumpled paper (the owner's words, 19 December 2026: "The walls and the city overall still looks really rough") */
    gNm = mix(mudN, limN, lw); gNs = mix(qn_mn, qn_ln, lw);
    {
      /* the foot of every wall darkened by splashed rain, rising damp and the street's dust, up to a ragged line about knee high,
         and on the washed walls faint streaks where rain ran down from the roof's edge */
      float fe = uNoise(vec3(vW.x * 1.3, 0.0, vW.z * 1.3)) * 0.65 + uNoise(vW * 4.7 + 0.3) * 0.35;
      float fh = 0.30 + 0.62 * fe;
      float dirt = (1.0 - smoothstep(fh * 0.45, fh, vFoot)) * mix(0.75, 1.0, lw) * qn_dirt;
      base *= mix(vec3(1.0), vec3(0.78, 0.71, 0.62), dirt * 0.55);
      float sk = smoothstep(0.60, 0.92, uNoise(vec3((vW.x + vW.z) * 2.4, vW.y * 0.11, 7.1)));
      sk *= smoothstep(0.35, 0.75, uNoise(vec3((vW.x + vW.z) * 0.37, vW.y * 0.05, 2.9)));
      base *= 1.0 - 0.09 * sk * lw * qn_stk;
    }
    /* where the mud plaster itself has crumbled, the brick under it, darker and rougher, in ragged patches, most often low on the
       wall where rain splashes and carts rub (on the washed houses the photograph's own bared patches serve) */
    float fl = uNoise(vW * 0.55 + 2.0) * 0.6 + uNoise(vW * 2.4) * 0.3 + uNoise(vW * 9.0) * 0.1;
    float low = 1.0 - smoothstep(0.4, 2.6, vFoot);
    float fall = smoothstep(0.79 - 0.07 * low, 0.82 - 0.07 * low, fl) * qn_fall * (1.0 - lw);
    if (fall > 0.0) {
      BoxUV bb = boxUV(vW, dpx, dpy, fN, 2.4);
      vec3 mb = textureGrad(tSurf, vec3(bb.uv, L_BRI), bb.dx, bb.dy).rgb;
      float ml = dot(mb, vec3(0.2126, 0.7152, 0.0722));
      vec3 mud = base * (0.72 + 0.5 * (ml - 0.25)) * vec3(1.0, 0.93, 0.84);
      base = mix(base, mud, fall);
      gNm = mix(gNm, textureGrad(tSurfN, vec3(bb.uv, L_BRI), bb.dx, bb.dy).xy * 2.0 - 1.0, fall); gNs = mix(gNs, 0.9, fall);
    }
    wall = 1.0;
  } else if (gK == 2) {
    /* baked brick (the walls, the quay, the tower): the brick's own colour, faded, brightened, under the part's tint */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 2.8);
    vec3 t = textureGrad(tSurf, vec3(b.uv, L_BRI), b.dx, b.dy).rgb / uBriM;
    float l = dot(t, vec3(0.2126, 0.7152, 0.0722));
    /* 8.77: the photograph of rough clay blocks kept only as the bricks' grain, at a third of its contrast and relief: at full
       strength it stood up from the walls in puffed cells, as crumpled paper (the owner's words, 19 December 2026: "The walls and
       the city overall still looks really rough and is not quite up to standards yet") */
    base *= mix(vec3(1.0), mix(vec3(l), t, 0.5), qn_bg) * qn_bk * (0.95 + 0.08 * uHash(floor(vW * 0.21)));
    gNm = textureGrad(tSurfN, vec3(b.uv, L_BRI), b.dx, b.dy).xy * 2.0 - 1.0; gNs = 0.8 * qn_bg; gT = b.t; gB = b.b;
    if (abs(fN.y) < 0.6) {
      /* the courses of baked brick, as Babylon laid them: bricks a foot square (about 33 cm, so 8 cm high in the face) in courses each
         offset by half a brick, set in bitumen, its joints dark (Herodotus 1.179); each brick a little paler or warmer from its
         firing, a few dark and over-fired. The pattern gives way to the wall's mean before it is fine enough to shimmer */
      vec2 bq = vec2(dot(vW.xz, b.t.xz) + b.t.y * vW.y, vW.y) * vec2(3.0, 12.0);
      bq.x += 0.5 * mod(floor(bq.y), 2.0);
      vec2 cl = floor(bq), fq = fract(bq), eq = min(fq, 1.0 - fq);
      float fwx = max(fwidth(bq.x), 1e-4), fwy = max(fwidth(bq.y), 1e-4);
      float fade = (1.0 - smoothstep(0.07, 0.24, max(fwx, fwy))) * qn_crs;
      float bh = uHash(vec3(cl, 2.3)), bh2 = uHash(vec3(cl, 8.9));
      vec3 fire = vec3(1.0 + 0.07 * (bh - 0.5), 1.0, 1.0 - 0.09 * (bh - 0.5)) * (0.91 + 0.16 * bh2);
      if (bh2 < 0.06) fire *= 0.72;
      base *= mix(vec3(1.0), fire, fade);
      float jx = 1.0 - smoothstep(0.022 - fwx, 0.022 + fwx, eq.x);
      float jy = 1.0 - smoothstep(0.085 - fwy, 0.085 + fwy, eq.y);
      /* the joints dark; where the courses are too fine to draw, the wall keeps their mean (about a fifth of its face is joint),
         so it does not grow paler with distance */
      float jr = max(jx, jy), jn = jr * fade;
      vec3 jc = vec3(0.24, 0.21, 0.18);
      base *= mix(mix(vec3(1.0), jc, 0.21 * 0.85), mix(vec3(1.0), jc, jr * 0.85), fade);
      /* each brick's arris rounded down into the joint: the face's normal bent toward the nearer joint, under and over each course
         most (the sun falls from above), so the courses read in the light and their joints lie in their own shade */
      float rx = (1.0 - smoothstep(0.0, 0.07, eq.x - 0.022)) * sign(fq.x - 0.5);
      float ry = (1.0 - smoothstep(0.0, 0.22, eq.y - 0.085)) * sign(fq.y - 0.5);
      vec2 rn = vec2(rx * 0.35, ry * 0.55) * fade * (1.0 - jn);
      gNm = gNm * qn_bg + rn / max(gNs, 1e-3) * 0.8;
      gNs = max(gNs, 0.3);
      /* the foot of the wall darkened by splashed rain, rising damp and the street's dust, as the houses' are */
      float fe = uNoise(vec3(vW.x * 1.3, 0.0, vW.z * 1.3)) * 0.65 + uNoise(vW * 4.7 + 0.3) * 0.35;
      float fh = 0.30 + 0.62 * fe;
      base *= mix(vec3(1.0), vec3(0.78, 0.71, 0.62), (1.0 - smoothstep(fh * 0.45, fh, vFoot)) * 0.5 * qn_dirt);
    }
    wall = 1.0;
  } else if (gK == 3) {
    /* the Ishtar Gate's glazed bricks: a tile of twelve metres laid by box projection (babylon7's mat_glaze) */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 12.0);
    base *= textureGrad(tGla, b.uv, b.dx, b.dy).rgb * 0.8;
    {
      /* bricks of about 33 by 8 cm (a quarter of a Babylonian brick's face as laid), courses offset by half a brick */
      vec2 bq = vec2(dot(vW.xz, b.t.xz) + b.t.y * vW.y, vW.y) * vec2(3.0, 12.0);
      bq.x += 0.5 * mod(floor(bq.y), 2.0);
      float bh = uHash(vec3(floor(bq), 3.7));
      float fade = 1.0 - smoothstep(0.08, 0.25, max(fwidth(bq.x), fwidth(bq.y)));
      base *= mix(1.0, 0.88 + 0.24 * bh, fade);
    }
    gNm = textureGrad(tGlaN, b.uv, b.dx, b.dy).xy * 2.0 - 1.0; gNs = 0.9; gT = b.t; gB = b.b;
  } else if (gK == 7 && gF == 0) {
    /* steps laid as a slope: the treads lit, the risers in their own shade; the pattern fades to its mean before it can shimmer */
    float r = dot(base, vec3(0.3333)) > 0.57 ? 0.4 : 0.25;
    float w = fract(vW.y / r);
    float f = mix(0.45, 1.0, smoothstep(0.55, 0.62, w));
    base *= mix(f, 0.68, smoothstep(0.2, 0.7, fwY / r));
  } else if (gK == 5 || gK == 6) {
    /* wood: old, dry, unpainted planks (Poly Haven's brown_planks_03, Rob Tuytel, CC0, 1 m), the boards upright on a door. babylon7
       painted its doors a bright blue; wood was dear in Babylon and the doors of its houses were most likely bare, so they are bare
       here, grey-brown and weathered, no two alike, the beams a little darker */
    BoxUV b = boxUV(vW, dpx, dpy, fN, 1.0);
    vec3 t = textureGrad(tSurf, vec3(b.uv, L_WOOD), b.dx, b.dy).rgb / uWoodM;
    vec4 nr = textureGrad(tSurfN, vec3(b.uv, L_WOOD), b.dx, b.dy);
    bool paint = base.b > base.r * 1.2;
    float hs = uHash(floor(vW * 0.6) + 0.5);
    vec3 tint = paint ? mix(vec3(0.30, 0.26, 0.21), vec3(0.42, 0.38, 0.33), hs) : base * vec3(0.92, 0.86, 0.80);
    float l = dot(t, vec3(0.2126, 0.7152, 0.0722));
    base = tint * mix(vec3(l), t, 0.6) * mix(1.0, nr.b, 0.8);
    gNm = nr.xy * 2.0 - 1.0; gNs = 0.9; gT = b.t; gB = b.b;
  } else if (vK == 0) {
    /* 8.75: cloth (the awnings, the bales, the sails): linen and wool, never a smooth painted sheet. babylon7 dyed some a strong blue;
       blue was the dearest dye of the age and an awning in the sun fades within a season, so the blues are undyed linen here, grey-brown
       with use, and the reds and yellows of madder and weld faded toward it. A weave too fine to see but felt in the light: slubs along
       its threads, shallow folds where it sags, dust gathered in patches */
    float cl = dot(base, vec3(0.2126, 0.7152, 0.0722));
    float hs = uHash(floor(vW * 0.37) + 0.5);
    vec3 linen = mix(vec3(0.46, 0.41, 0.32), vec3(0.60, 0.55, 0.45), hs);
    vec3 dyed = mix(vec3(cl), base, 0.5) * vec3(1.0, 0.94, 0.86);
    base = base.b > base.r * 1.1 ? linen * (0.86 + 0.2 * cl) : mix(dyed, linen, 0.3);
    BoxUV b = boxUV(vW, dpx, dpy, fN, 1.0);
    float fw = max(length(b.dx), length(b.dy));
    base *= 1.0 + 0.16 * (uNoise(vec3(b.uv.x * 3.0, b.uv.y * 90.0, 0.5)) - 0.5) * (1.0 - smoothstep(0.004, 0.02, fw));
    float fa = b.uv.x * 6.2831 * 1.4 + uNoise(vW * 0.7) * 3.0;
    gNm = vec2(cos(fa) * 0.25 * (1.0 - smoothstep(0.05, 0.2, fw)), 0.0); gNs = 1.0; gT = b.t; gB = b.b;
    base *= (0.93 + 0.07 * sin(fa)) * (0.86 + 0.18 * uNoise(vW * 1.3));
  }
  {
    /* 8.75: what the river wets: the quay's brick, its steps and posts, the boats' sides and the far bank's earth simply darker, as wet
       brick and earth are, up to an uneven line; clean, with no green and no slime (the owner found the slimy river "gross and dirty") */
    float wetL = 0.55 + 0.35 * uNoise(vec3(vW.x * 0.35, 0.0, vW.z * 0.35));
    float wet = 1.0 - smoothstep(wetL - 0.25, wetL + 0.05, vW.y);
    if (wet > 0.0 && (vK & 32) == 0 && k15 < 14) base = mix(base, base * vec3(0.60, 0.58, 0.55), wet);
  }
  if (wall > 0.5 || gK == 3) {
    /* darker and browner at the foot (splash and the street's dust), an uneven tide line, faint streaks running down from the top */
    float st = uNoise(vec3(vW.x * 1.4, vW.y * 0.12, vW.z * 1.4));
    float tide = 1.1 + 0.6 * uNoise(vec3(vW.x * 0.8, 0.0, vW.z * 0.8));
    float ft = 1.0 - smoothstep(0.0, tide, vFoot);
    base = mix(base, base * vec3(0.70, 0.62, 0.52), ft * 0.85) * mix(1.0, 0.88, clamp((st - 0.45) / 0.3, 0.0, 1.0));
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
  if ((vK & 48) != 0) roughnessFactor = 0.95;
  if (vK == 0) roughnessFactor = 1.0;
  if (vW.y < 0.9 && (vK & 15) < 14) roughnessFactor = mix(roughnessFactor, 0.35, 1.0 - smoothstep(0.3, 0.9, vW.y));`;
const CITY_METAL = /* glsl */`
  float metalnessFactor = (vK & 64) != 0 ? 1.0 : 0.0;`;
const CITY_NORMAL = /* glsl */`
  if (gRev > 0.5) normal = normalize((viewMatrix * vec4(gRevN, 0.0)).xyz);
  else if (gNs > 0.0) {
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
	reflectedLight.directDiffuse *= gSunV; reflectedLight.directSpecular *= gSunV;
	{
	  float vis = cityAO(vW, fN);
	  reflectedLight.indirectDiffuse = reflectedLight.indirectDiffuse * vis + BRDF_Lambert(material.diffuseColor) * uBounce * (1.0 - vis);
	  /* and from all round, the light the sunlit walls and ground throw back: in a town of pale walls under a high sun the shade is
	     full of it, warm and bright, never the sky's cold blue alone */
	  reflectedLight.indirectDiffuse += BRDF_Lambert(material.diffuseColor) * uFill * mix(1.0, vis, 0.5);
	  reflectedLight.indirectSpecular *= mix(1.0, vis, 0.85);
	}`);
  };
  m.customProgramCacheKey = () => 'urbs-city-8';
  return m;
}

/* 8.75 (23 December 2026): no face of the city longer than 40 m. The quay and the walk along the river were laid as strips the river's
   whole length (2.3 km) in two faces each, and a face so long and so thin is placed by the graphics chip with too little precision:
   along the quay's edge, where its coping is bevelled four centimetres wide, a thin line of false colour (magenta) ran the river's length.
   Each such face is halved across its longest side, again and again, until no side is longer than maxLen; a new point takes the mean
   of its two ends (colour, height above the foot) and the kind of the face it splits, and two faces that share a side share its new
   points, so nothing opens between them. Faces whose corners differ in kind are left whole. The city looks as before */
function splitLong(P, I, C, K, F, maxLen) {
  const m2 = maxLen * maxLen;
  const d2 = (p, a, b) => { const x = p[a * 3] - p[b * 3], y = p[a * 3 + 1] - p[b * 3 + 1], z = p[a * 3 + 2] - p[b * 3 + 2]; return x * x + y * y + z * z; };
  let any = false;
  for (let t = 0; t < I.length && !any; t += 3) any = d2(P, I[t], I[t + 1]) > m2 || d2(P, I[t + 1], I[t + 2]) > m2 || d2(P, I[t + 2], I[t]) > m2;
  if (!any) return { pos: P, idx: I, col: C, kind: K, foot: F };
  const pos = Array.from(P), col = Array.from(C), kind = Array.from(K), foot = Array.from(F), out = [], seen = new Map();
  const mid = (a, b, k) => {
    const key = a < b ? a * 4194304 + b : b * 4194304 + a;
    let n = seen.get(key);
    if (n !== undefined) return n;
    n = pos.length / 3;
    for (let i = 0; i < 3; i++) { pos.push((pos[a * 3 + i] + pos[b * 3 + i]) / 2); col.push(Math.round((col[a * 3 + i] + col[b * 3 + i]) / 2)); }
    kind.push(k); foot.push(Math.round((foot[a] + foot[b]) / 2));
    seen.set(key, n);
    return n;
  };
  const st = [];
  for (let t = 0; t < I.length; t += 3) {
    st.push(I[t], I[t + 1], I[t + 2]);
    while (st.length) {
      const c = st.pop(), b = st.pop(), a = st.pop();
      const ab = d2(pos, a, b), bc = d2(pos, b, c), ca = d2(pos, c, a), L = Math.max(ab, bc, ca);
      if (L <= m2 || kind[a] !== kind[b] || kind[b] !== kind[c]) { out.push(a, b, c); continue; }
      if (L === ab) { const m = mid(a, b, kind[c]); st.push(a, m, c, m, b, c); }
      else if (L === bc) { const m = mid(b, c, kind[a]); st.push(a, b, m, a, m, c); }
      else { const m = mid(c, a, kind[b]); st.push(a, b, m, m, b, c); }
    }
  }
  const nv = pos.length / 3;
  return { pos: new Float32Array(pos), idx: nv > 65535 ? new Uint32Array(out) : new Uint16Array(out), col: new Uint8Array(col),
    kind: new Uint8Array(kind), foot: new Uint8Array(foot) };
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

/* ---------------------------------------------------------------- shaders: the palms (a real date palm, tools/palm_plantcatalog.py)
   The owner's words (19 December 2026): "The trees and trunk also look really fake and crappy and need to be fixed as well, not just
   the river." So the drawn palm is gone. Each palm is now PlantCatalog's "Realistic HD Date palm (16/78)" (CC BY 4.0, credited in the
   notices): every leaflet modelled, the trunk, the crown and the leaflets coloured from photographs of a real palm. Two materials:
   the trunk, with its bark photograph and relief map; and the crown, its leaflets (pmat 1), the old frond bases at its heart (2, with
   their relief map) and the stalks (3). The crown is kept once and set on each of the four trunks by its lift (aLift, one a palm). The
   wind as before: each palm bends a little from its foot, and its fronds rise and fall, more toward their tips; leaflets and stalks
   move as one, so no leaflet ever parts from its stalk */
const PALM_SWAY = `
	vPm = pmat; vPuv = uv;
	#ifdef USE_INSTANCING
	vec3 ip = vec3(instanceMatrix[3][0], instanceMatrix[3][1], instanceMatrix[3][2]);
	#else
	vec3 ip = vec3(0.0);
	#endif
	float ph = ip.x * 0.37 + ip.z * 0.23;
	vTone = fract(sin(ph * 12.9898) * 43758.5453);
	#ifdef PALM_CROWN
	transformed.y += aLift;
	float pr = length(position.xz);
	transformed.y += sin(uTime * 1.1 + ph + pr * 0.9) * 0.016 * pr * uSway;
	#endif
	float hh = max(transformed.y, 0.0);
	float sw = (sin(uTime * 0.52 + ph) * 0.62 + sin(uTime * 0.87 + ph * 1.7) * 0.38) * uSway;
	transformed.x += sw * 0.0010 * hh * hh;
	transformed.z += cos(uTime * 0.44 + ph * 1.3) * 0.0007 * hh * hh * uSway;`;
const PALM_HEAD = '\nattribute float pmat;\nuniform float uTime, uSway;\nvarying float vPm;\nvarying vec2 vPuv;\nvarying float vTone;';
function palmVertex(sh, crown) {
  sh.vertexShader = sh.vertexShader
    .replace('#include <common>', '#include <common>' + PALM_HEAD + (crown ? '\n#define PALM_CROWN\nattribute float aLift;' : ''))
    .replace('#include <begin_vertex>', '#include <begin_vertex>' + PALM_SWAY);
}
/* a relief map laid by a frame worked out from the picture's own coordinates (as three does it where a mesh has no tangents); the
   maps are the model's own, in the usual sense (green toward the picture's top) */
const PALM_RELIEF = `
	  vec3 q0 = dFdx(-vViewPosition), q1 = dFdy(-vViewPosition);
	  vec2 st0 = dFdx(pUv), st1 = dFdy(pUv);
	  vec3 nN = normal, q1p = cross(q1, nN), q0p = cross(nN, q0);
	  vec3 tT = q1p * st0.x + q0p * st1.x, tB = q1p * st0.y + q0p * st1.y;
	  float det = max(dot(tT, tT), dot(tB, tB));
	  float isc = det == 0.0 ? 0.0 : inversesqrt(det);
	  normal = normalize(tT * (pMn.x * isc) + tB * (pMn.y * isc) + nN * pMn.z);`;
function palmMaterial(crown) {
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.85, metalness: 0 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    palmVertex(sh, crown);
    const head = '\nvarying float vPm;\nvarying vec2 vPuv;\nvarying float vTone;\nuniform float uNight;\nvec2 pUv;\nvec3 pMn;\nfloat pRelief;\n' +
      (crown ? 'uniform sampler2D tPCrown, tPCrownN, tPStalk, tPLeaf;' : 'uniform sampler2D tTrunk, tTrunkN;');
    const colour = crown ? `
	pUv = vPuv; pMn = vec3(0.0, 0.0, 1.0); pRelief = 0.0;
	vec3 pc;
	if (vPm < 1.5) {
	  /* the leaflets: their own photograph, each palm a little greener or greyer than the next */
	  pc = texture2D(tPLeaf, vPuv).rgb * (0.92 + 0.16 * vTone);
	} else if (vPm < 2.5) {
	  /* the crown's heart: the old frond bases and their fibre */
	  pc = texture2D(tPCrown, vPuv).rgb;
	  pMn = texture2D(tPCrownN, vPuv).rgb * 2.0 - 1.0; pRelief = 1.0;
	} else pc = texture2D(tPStalk, vPuv).rgb;
	diffuseColor.rgb = pc;` : `
	/* the bark: each palm starts it at its own place round the trunk and up it */
	pUv = vPuv + vec2(vTone * 0.37, vTone * 1.7);
	vec3 pc = texture2D(tTrunk, pUv).rgb * (0.90 + 0.20 * fract(vTone * 7.31));
	pMn = texture2D(tTrunkN, pUv).rgb * 2.0 - 1.0; pRelief = 1.0;
	diffuseColor.rgb = pc;`;
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>' + head)
      .replace('#include <color_fragment>', '#include <color_fragment>' + colour)
      .replace('#include <roughnessmap_fragment>', crown
        ? 'float roughnessFactor = vPm < 1.5 ? 0.74 : (vPm < 2.5 ? 0.92 : 0.82);'
        : 'float roughnessFactor = 0.93;')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
	if (pRelief > 0.5) {${PALM_RELIEF}
	}`)
      .replace('#include <emissivemap_fragment>', crown ? `#include <emissivemap_fragment>
	/* light passing through the leaflets (a quarter translucent, as babylon7's leaves were) */
	if (vPm < 1.5) totalEmissiveRadiance += diffuseColor.rgb * 0.06 * (1.0 - 0.85 * uNight);` : '#include <emissivemap_fragment>');
  };
  m.customProgramCacheKey = () => crown ? 'urbs-palm-crown-1' : 'urbs-palm-trunk-1';
  return m;
}
/* the palms' shadows cast from where the wind has them, and each crown from the top of its own trunk */
function palmDepth(crown) {
  const m = new THREE.MeshDepthMaterial();
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    palmVertex(sh, crown);
  };
  m.customProgramCacheKey = () => crown ? 'urbs-palm-crown-depth-1' : 'urbs-palm-trunk-depth-1';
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
   8.80: where babylon7 planted olives and cypresses there now stand tamarisks and poplars, from PlantCatalog's scans (CC BY 4.0,
   credited in the notices), made ready by tools/trees_plantcatalog.py with prep_trees.py's functions. Herodotus writes (1.193) that
   the Babylonian land bears neither fig nor vine nor olive, and that its people's oil was made from sesame seed; the Euphrates poplar (Populus
   euphratica) is in the Flora of Iraq, and an Akkadian poem, "Tamarisk and Palm", sets the tamarisk beside the date palm. The scans
   are of their relatives (Tamarix gallica; the Lombardy and black poplars, Populus nigra), so no exact species is claimed. The
   bushes (searsia, Poly Haven) keep their own leaves, made a living green.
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
  /* 8.77: sixteen sides, drawn smooth (with a material of their own, where the jars are scattered), where twelve flat facets made each
     jar look cut from card */
  const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 16);
  g.deleteAttribute('uv');
  return colourise(g, q => (k => [0.43 * k, 0.21 * k, 0.11 * k])(0.85 + 0.25 * vnoise(q.x * 14, q.y * 14, q.z * 14)));
}
/* the river's ripples (8.75): a patch of wind-blown water made as oceanographers model the sea's surface, a spectrum of waves (Phillips's,
   as Tessendorf lays it out in "Simulating Ocean Water", 2001) turned into a surface by an inverse Fourier transform. So it tiles without
   a seam and holds no one wave a viewer could pick out: every length from a third of the tile to a hundredth, each with its fair share
   of slope (to the hundredth only faintly: finer still would only glitter on a screen), most of them running with the wind and a few across it. Kept as its slopes (red across the wind, green along it), scaled so
   their spread is a quarter of the range: the water shader reads them back at the size and slope each of its layers needs. */
function fft(re, im, n, off, st, inv) {
  for (let i = 1, j = 0; i < n; i++) {
    let bit = n >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) { const a = off + i * st, b = off + j * st; let t = re[a]; re[a] = re[b]; re[b] = t; t = im[a]; im[a] = im[b]; im[b] = t; }
  }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = (inv ? 2 : -2) * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang), h = len >> 1;
    for (let i = 0; i < n; i += len) {
      let cr = 1, ci = 0;
      for (let k = 0; k < h; k++) {
        const a = off + (i + k) * st, b = a + h * st;
        const xr = re[b] * cr - im[b] * ci, xi = re[b] * ci + im[b] * cr;
        re[b] = re[a] - xr; im[b] = im[a] - xi; re[a] += xr; im[a] += xi;
        const nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr;
      }
    }
  }
}
function waveTexture(aniso) {
  const N = 256, M = N * N, re = new Float32Array(M), im = new Float32Array(M), gr = new Float32Array(M), gi = new Float32Array(M);
  let s = 11; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < M; i++) { const r = Math.sqrt(-2 * Math.log(rnd() + 1e-12)), a = 2 * Math.PI * rnd(); gr[i] = r * Math.cos(a); gi[i] = r * Math.sin(a); }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = y * N + x, kx = x < N / 2 ? x : x - N, ky = y < N / 2 ? y : y - N, k = Math.hypot(kx, ky);
    if (k < 0.5) continue;
    const c = kx / k;
    const P = Math.exp(-((3.5 / k) ** 2)) * Math.pow(k, -4) * (0.22 + 0.78 * c * c * c * c) * Math.exp(-((k / (N * 0.26)) ** 2));
    const amp = Math.sqrt(P / 2), j = ((N - y) % N) * N + ((N - x) % N);
    /* the height's coefficient, its own mirror's conjugate (so the surface is real), and from it the two slopes in one transform */
    const hr = (gr[i] + gr[j]) * 0.5 * amp, hi = (gi[i] - gi[j]) * 0.5 * amp;
    re[i] = -kx * hi - ky * hr; im[i] = kx * hr - ky * hi;
  }
  for (let y = 0; y < N; y++) fft(re, im, N, y * N, 1, true);
  for (let x = 0; x < N; x++) fft(re, im, N, x, N, true);
  let v = 0;
  for (let i = 0; i < M; i++) v += re[i] * re[i] + im[i] * im[i];
  const sc = 1 / (4 * Math.sqrt(v / (2 * M))), d = new Uint8Array(M * 4);
  for (let i = 0; i < M; i++) {
    d[i * 4] = Math.round((Math.max(-1, Math.min(1, re[i] * sc)) * 0.5 + 0.5) * 255);
    d[i * 4 + 1] = Math.round((Math.max(-1, Math.min(1, im[i] * sc)) * 0.5 + 0.5) * 255);
    d[i * 4 + 2] = 128; d[i * 4 + 3] = 255;
  }
  const t = new THREE.DataTexture(d, N, N, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter;
  t.anisotropy = aniso; t.generateMipmaps = true; t.colorSpace = THREE.NoColorSpace; t.needsUpdate = true;
  return t;
}
/* ---------------------------------------------------------------- the river (8.75)
   The owner's words (19 December 2026): "The water for the river looks really fake and synthetic, it does not look like real water with
   natural movement ... Please make the river look like a real moving river." Then, of the first answer, which made the water silty with
   lines of scum and foam by the quays: "The river just looks gross and dirty now, not better and more realistic. I am not a fan." So: clean,
   clear, deep water, a dark green of its own (a river's, not the sea's blue), and most of what the eye sees in it is what it mirrors. Three layers of the wind-blown
   ripples (waveTexture), each its own size and turned its own way, carried down by the current (0.9 m/s, to the east) and blown on by the
   wind from the north-west; gusts that roughen the water in passing patches and lulls that leave it glassy. Its light: its own colour, lit
   by the sun and the sky (in the city's shade where the city shades it), and what the surface mirrors, in water's own share (Fresnel, an
   index of 1.333): the sky, or, where the mirrored ray meets the city or the far bank, their walls and palms instead, so the quay and the
   houses stand in the water upside down as they do in a real river. By Night the same water under the moon, its path of light broken by
   the ripples, the lamps' light on it in long trembling streaks, a few windows of the far bank in it. The offsets that carry everything
   are reckoned in JavaScript (waterTick) and wrapped where the patterns repeat, so the water never jumps however long it is watched. */
const RIVER = { flow: new THREE.Vector2(qn('rf', 0.9), 0), wind: new THREE.Vector2(1, 0.8).normalize(),
  /* each layer: its tile in metres, its turn from the wind (degrees), how fast its ripples run before the wind (m/s), its slope */
  layers: [[2.4, 0, 0.42, qn('ra1', 0.046)], [6.3, 31, 0.62, qn('ra2', 0.040)], [15.7, -23, 0.95, qn('ra3', 0.028)]] };
const BANK = { z: -22, top: 3.4, x0: -2048, w: 4096 };
const WU = {
  tWav: { value: null }, tBank: { value: null },
  uWE: { value: [new THREE.Vector4(), new THREE.Vector4(), new THREE.Vector4()] },
  uWL: { value: [new THREE.Vector4(), new THREE.Vector4(), new THREE.Vector4()] },
  uWG: { value: new THREE.Vector4() }, uWB: { value: new THREE.Vector4() }, uWP: { value: new THREE.Vector4() },
  uBody: { value: new THREE.Vector3(qn('sr', 0.018), qn('sg', 0.034), qn('sb', 0.026)) },
  uReflC: { value: new THREE.Color() }, uQuayC: { value: new THREE.Color() }, uBankC: { value: new THREE.Color() },
  uPalmC: { value: new THREE.Color() }, uWinC: { value: new THREE.Color() },
  uBank: { value: new THREE.Vector4(BANK.z, BANK.x0, BANK.w, 0) },
};
function waterTick(t) {
  const fx = RIVER.flow.x, fz = RIVER.flow.y, wx = RIVER.wind.x, wz = RIVER.wind.y;
  RIVER.layers.forEach(([L, ang, c, amp], i) => {
    const a = ang * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
    const e1x = wx * ca - wz * sa, e1z = wx * sa + wz * ca, e2x = -e1z, e2z = e1x;
    WU.uWE.value[i].set(e1x, e1z, e2x, e2z);
    const ox = ((fx * e1x + fz * e1z) + c) * t / L, oz = (fx * e2x + fz * e2z) * t / L;
    WU.uWL.value[i].set(1 / L, ox - Math.floor(ox), oz - Math.floor(oz), amp);
  });
  const m = v => v - 256 * Math.floor(v / 256);
  const gx = (fx + wx * 2.4) * t, gz = (fz + wz * 2.4) * t;
  WU.uWG.value.set(m(gx * 0.021), m(gz * 0.021), m(gx * 0.067), m(gz * 0.067));
  WU.uWB.value.set(m(fx * t / 23), m(fz * t / 23), (t / 40) % 1, m(fx * t * 0.025));
  WU.uWP.value.set(m(fx * t * 0.012), 0, m(fx * t * 0.05), m(fz * t * 0.05));
}
const WATER_HEAD = /* glsl */`
varying vec3 vWw;
uniform sampler2D tWav, tHgt, tBank;
uniform vec4 uHB; uniform vec2 uHY;
uniform vec4 uWE[3], uWL[3], uWG, uWB, uWP, uBank;
uniform vec3 uBody, uReflC, uQuayC, uBankC, uPalmC, uWinC;
uniform float uNight;
float wHash(vec2 p) { p = mod(p, 256.0); vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float wNoise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(wHash(i), wHash(i + vec2(1.0, 0.0)), f.x), mix(wHash(i + vec2(0.0, 1.0)), wHash(i + vec2(1.0, 1.0)), f.x), f.y); }
float wHAt(vec2 xz) {
  vec2 uv = (xz - uHB.xy) / uHB.zw;
  if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) return -1e3;
  vec4 t = texture(tHgt, uv);
  return uHY.x + (t.r + t.g / 255.0) * uHY.y;
}
vec3 wN, wNr; float wR, wSig;`;
const WATER_COLOR = /* glsl */`
  {
    vec2 wp = vWw.xz;
    float wd = length(vWw - cameraPosition);
#ifdef POOL
    float gust = 0.3;
#else
    /* gusts: patches of rougher water twenty to eighty metres across running before the wind, glassy lulls between them */
    float gust = smoothstep(0.28, 0.80, wNoise(wp * 0.021 - uWG.xy) * 0.62 + wNoise(wp * 0.067 - uWG.zw) * 0.38);
#endif
    /* the three layers of ripples, each read in its own turned frame and its slopes turned back */
    float env = 0.30 + 1.25 * gust;
    vec2 sl = vec2(0.0), slR = vec2(0.0);
    for (int i = 0; i < 3; i++) {
      vec4 E = uWE[i], Lw = uWL[i];
      vec2 uv = vec2(dot(wp, E.xy), dot(wp, E.zw)) * Lw.x - Lw.yz;
      vec2 s = (texture(tWav, uv).xy * 2.0 - 1.0) * 4.0;
      float e = i == 2 ? mix(1.0, env, 0.4) : env;
#ifdef POOL
      e *= i == 0 ? 0.5 : 0.25;
#endif
      vec2 si = (s.x * E.xy + s.y * E.zw) * Lw.w * e;
      sl += si; slR += si * (i == 2 ? 0.8 : 0.15);
    }
    wN = normalize(vec3(-sl.x, 1.0, -sl.y));
    /* the mirrored ray is traced along a smoother surface, and the spread of the finer slopes it leaves out softens what it meets: a far
       wall seen in rippled water is drawn out and softened, not broken into specks */
    wNr = normalize(vec3(-slR.x, 1.0, -slR.y));
    wSig = length(vec2(uWL[0].w, uWL[1].w)) * env * 0.9 + 0.004;
    /* how rough it looks: a little more in the gusts, more far off (ripples too small to see there still scatter the light), and never
       finer than a pixel can hold (so the sun's glints neither swim nor crawl) */
    wR = mix(0.055, 0.085, gust) + 0.09 * (1.0 - exp(-wd / 240.0));
    vec3 dn = fwidth(wN);
    wR = sqrt(wR * wR + min(dot(dn, dn) * 0.6, 0.12));
    /* the water's own colour: clear and deep, a dark green, the same everywhere but for a faint, broad change of depth and light
       carried slowly down by the current (no lines, no foam, no mud) */
#ifdef POOL
    vec3 body = uBody * 0.9;
#else
    float deep = wNoise(wp * 0.011 - uWP.xy) * 0.5 + wNoise(wp * 0.027 - uWP.zw) * 0.5;
    vec3 body = uBody * (0.94 + 0.12 * deep);
#endif
    diffuseColor.rgb = body;
  }`;
const WATER_REFL = /* glsl */`
  {
    vec3 V = normalize(cameraPosition - vWw);
    vec3 Rw = reflect(-V, wNr);
    Rw.y = max(Rw.y, 0.015); Rw = normalize(Rw);
    float occ = 0.0, hy = 0.0; int what = 0; vec4 bk = vec4(0.0);
    /* the city: along the mirrored ray, how surely it meets the city, softened by how far the finer ripples scatter it by then */
    float t = 1.0;
    for (int i = 0; i < 10; i++) {
      vec3 q = vWw + Rw * t;
      float spread = 0.25 + 2.0 * wSig * t;
      float o = smoothstep(-spread, spread, wHAt(q.xz) - q.y);
      if (o > occ) { occ = o; hy = q.y; what = 1; }
      if (occ > 0.99) break;
      t *= 1.72;
    }
#ifndef POOL
    /* the far bank: its outline where the ray crosses the bank's line (solid to bk.r, the palms' crowns between bk.b and bk.g) */
    if (occ < 0.99 && Rw.z > 1e-3) {
      float tb = (uBank.x - vWw.z) / Rw.z;
      if (tb > 0.0) {
        vec3 q = vWw + Rw * tb;
        float spread = 0.3 + 2.0 * wSig * tb;
        bk = texture(tBank, vec2((q.x - uBank.y) / uBank.z, 0.5));
        float os = smoothstep(-spread, spread, bk.r * 32.0 - q.y);
        float op = bk.g > 0.002 ? smoothstep(-spread, spread, bk.g * 32.0 - q.y) * smoothstep(-spread, spread, q.y - bk.b * 32.0) * 0.85 : 0.0;
        float ob = max(os, op);
        if (ob > occ) { occ = ob; hy = q.y; what = os >= op ? 2 : 3; }
      }
    }
#endif
    if (occ > 0.003) {
      float Fr = 0.02 + 0.98 * pow(1.0 - clamp(dot(wN, V), 0.0, 1.0), 5.0);
      vec3 c = what == 3 ? uPalmC : (hy < 3.6 ? uQuayC * mix(0.55, 1.0, smoothstep(0.3, 1.4, hy)) : (what == 2 ? uBankC : uReflC));
      if (what == 2 && hy > 3.9 && hy < 10.0) c += uWinC * bk.a * uNight;
      reflectedLight.indirectSpecular = mix(reflectedLight.indirectSpecular, c * Fr, 0.92 * occ);
    }
  }`;
function riverMaterial(pool) {
  const m = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0.018, 0.034, 0.026), roughness: 0.06, metalness: 0, ior: 1.333 });
  if (pool) m.defines = { POOL: '' };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, WU, { tHgt: U.tHgt, uHB: U.uHB, uHY: U.uHY, uNight: U.uNight });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWw;')
      .replace('#include <project_vertex>', '#include <project_vertex>\n\tvWw = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + WATER_HEAD)
      .replace('#include <color_fragment>', '#include <color_fragment>\n' + WATER_COLOR)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = wR;')
      .replace('#include <normal_fragment_maps>', 'normal = normalize((viewMatrix * vec4(wN, 0.0)).xyz);')
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\n' + WATER_REFL);
  };
  m.customProgramCacheKey = () => pool ? 'urbs-pool-3' : 'urbs-river-3';
  return m;
}
/* what the river mirrors of the city and the far bank, by Day and by Night (the walls' light as the eye would meet it there) */
function riverLook(l) {
  if (l === 'day') {
    WU.uReflC.value.setRGB(0.36, 0.29, 0.21).multiplyScalar(qn('rrc', 1.0));
    WU.uQuayC.value.setRGB(0.30, 0.24, 0.17).multiplyScalar(qn('rrc', 1.0));
    WU.uBankC.value.setRGB(0.40, 0.33, 0.25).multiplyScalar(qn('rrc', 1.0));
    WU.uPalmC.value.setRGB(0.045, 0.055, 0.025);
    WU.uWinC.value.setRGB(0, 0, 0);
  } else {
    WU.uReflC.value.setRGB(0.0045, 0.0045, 0.0052);
    WU.uQuayC.value.setRGB(0.0040, 0.0038, 0.0042);
    WU.uBankC.value.setRGB(0.0050, 0.0050, 0.0058);
    WU.uPalmC.value.setRGB(0.0016, 0.0019, 0.0022);
    WU.uWinC.value.setRGB(1.0, 0.45, 0.13).multiplyScalar(qn('rwc', 0.9));
  }
}

/* the far bank (8.75): Babylon had a city on the river's other side too, its western half behind its own quay. Seen across 128 m of
   water through the haze: a quay of baked brick, the houses behind it in their mud plaster, a few of their windows lit by Night, date
   palms along the walk and in the gardens, palm groves on the open banks beyond, and further off the far wall with its towers. Plain
   solids in the city's own material; returns them, the palms to plant, and what bankProfile needs to know of each */
function farBank(weak) {
  let sd = 2027; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const P = [], C = [], K = [], F = [], solids = [], wins = [], palms = [];
  const PL = [[0.0, [0.68, 0.63, 0.54]], [0.14, [0.60, 0.52, 0.41]], [0.28, [0.52, 0.43, 0.32]], [0.42, [0.45, 0.36, 0.27]], [0.54, [0.64, 0.56, 0.44]],
    [0.66, [0.56, 0.58, 0.58]], [0.76, [0.64, 0.51, 0.44]], [0.86, [0.61, 0.48, 0.32]], [0.94, [0.71, 0.66, 0.57]]];
  const plaster = t => { let c = PL[0][1]; for (const [q, v] of PL) if (t >= q) c = v; return c; };
  const T = BANK.top, Z = BANK.z;
  /* a box: centre x, foot y0, centre z, width (x), height, depth (z), colour, kind; four sides and a top, wound to face out */
  function box(cx, y0, cz, w, h, d, col, kind) {
    const x0 = cx - w / 2, x1 = cx + w / 2, z0 = cz - d / 2, z1 = cz + d / 2, y1 = y0 + h;
    const e = col.map(v => Math.round(Math.sqrt(Math.max(0, Math.min(1, v))) * 255));
    for (const q of [[[x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [x1, y0, z0]], [[x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [x0, y0, z1]],
      [[x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [x0, y0, z0]], [[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]],
      [[x0, y1, z0], [x0, y1, z1], [x1, y1, z1], [x1, y1, z0]]]) {
      for (const k of [0, 1, 2, 0, 2, 3]) {
        const v = q[k]; P.push(v[0], v[1], v[2]); C.push(e[0], e[1], e[2]); K.push(kind);
        F.push(Math.max(0, Math.min(255, Math.round((v[1] - y0) * 10))));
      }
    }
  }
  /* a level or sloping quad of earth (its four corners, wound to face up) */
  function quad(a, b, c2, d, kind) {
    const e = [228, 228, 228];
    for (const v of [a, b, c2, a, c2, d]) { P.push(v[0], v[1], v[2]); C.push(...e); K.push(kind); F.push(Math.max(0, Math.min(255, Math.round((v[1] + 1) * 10)))); }
  }
  const X0 = -900, X1 = 800;
  /* the open bank, sloping from under the water to the plain, all along; the plain behind it */
  quad([-4500, -0.8, Z - 0.5], [-4500, T, Z + 10], [4500, T, Z + 10], [4500, -0.8, Z - 0.5], 4);
  quad([-4500, T, Z + 10], [-4500, T, 1600], [4500, T, 1600], [4500, T, Z + 10], 4);
  /* the quay of baked brick along the city's stretch, and its walk */
  for (let x = X0; x < X1; x += 40) {
    const w = Math.min(40, X1 - x), k = 0.95 + 0.08 * rnd();
    box(x + w / 2, -1.5, Z + 1.5, w + 0.02, T + 1.5 + 0.02, 3.0, [0.80 * k, 0.68 * k, 0.54 * k], 2);
  }
  solids.push([X0, X1, T]);
  /* the houses, in rows behind the walk: one to three storeys of mud plaster, a few larger buildings of brick, gardens between */
  const rows = [Z + 10, Z + 26, Z + 44, Z + 66, Z + 92, Z + 124];
  rows.forEach((z0, ri) => {
    let x = X0 + rnd() * 6;
    while (x < X1 - 8) {
      const w = 6 + rnd() * 9, d = 8 + rnd() * 6;
      if (rnd() < 0.13) {          /* a garden: palms in it */
        const n = 1 + Math.floor(rnd() * 3);
        for (let i = 0; i < n; i++) palms.push([x + 1.5 + rnd() * (w - 3), T, z0 + 1.5 + rnd() * (d - 3), rnd() * 6.283, 0.85 + rnd() * 0.35, Math.floor(rnd() * 8)]);
        x += w + rnd() * 3; continue;
      }
      const big = rnd() < 0.06, st = big ? 0 : 1 + Math.floor(rnd() * (ri === 0 ? 3 : 2.6));
      const h = big ? 11 + rnd() * 6 : st * 3.2 + 0.6 + rnd() * 0.5;
      const col = big ? [0.95 * 0.9, 0.86 * 0.9, 0.72 * 0.9] : plaster(rnd());
      box(x + w / 2, T, z0 + d / 2, w, h, d, col, big ? 2 : 1);
      if (ri < 2) solids.push([x, x + w, T + h]);
      /* its openings toward the river: a door, small high windows, a quarter of them lit by Night */
      if (ri === 0 && !big) {
        if (rnd() < 0.6) box(x + w * (0.25 + 0.5 * rnd()), T, z0 - 0.04, 1.1, 2.1, 0.1, [0.16, 0.10, 0.06], 5);
        for (let f = 0; f < st; f++) {
          const nw = 1 + Math.floor(rnd() * Math.max(1, w / 4));
          for (let i = 0; i < nw; i++) {
            if (f === 0 && rnd() < 0.5) continue;
            const wx = x + (i + 0.5) * w / nw + (rnd() - 0.5) * 0.8, wy = T + f * 3.2 + 1.7, lit = rnd() < 0.24;
            box(wx, wy, z0 - 0.04, 0.6 + rnd() * 0.3, 0.75 + rnd() * 0.3, 0.1, [0.02, 0.016, 0.012], lit ? 31 : 15);
            if (lit) wins.push(wx);
          }
        }
      }
      x += w + (rnd() < 0.3 ? 2.5 + rnd() * 3 : 0.0);
    }
  });
  /* palms along the walk, and groves on the open banks up and down the river */
  for (let x = X0 + 10; x < X1; x += 22 + rnd() * 14) palms.push([x, T, Z + 6 + rnd() * 1.5, rnd() * 6.283, 0.9 + rnd() * 0.35, Math.floor(rnd() * 8)]);
  const grove = (a, b) => { for (let x = a; x < b; x += (weak ? 30 : 18) + rnd() * 12) {
    palms.push([x, T, Z + 11 + rnd() * 5, rnd() * 6.283, 0.85 + rnd() * 0.4, Math.floor(rnd() * 8)]);
    if (!weak && rnd() < 0.55) palms.push([x + rnd() * 8, T, Z + 22 + rnd() * 14, rnd() * 6.283, 0.85 + rnd() * 0.4, Math.floor(rnd() * 8)]);
  } };
  grove(-2300, X0 - 20); grove(X1 + 20, 2300);
  /* the far wall and its towers, three hundred metres back */
  for (let x = X0 - 60; x < X1 + 60; x += 55) {
    box(x + 27.5, T, 330, 55.05, 15, 7, [0.95 * 0.85, 0.86 * 0.85, 0.72 * 0.85], 2);
    box(x, T, 330, 11, 21, 11, [0.95 * 0.88, 0.86 * 0.88, 0.72 * 0.88], 2);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('color', new THREE.BufferAttribute(new Uint8Array(C), 3, true));
  g.setAttribute('kind', new THREE.BufferAttribute(new Uint8Array(K), 1, false));
  g.setAttribute('foot', new THREE.BufferAttribute(new Uint8Array(F), 1, false));
  g.computeBoundingBox(); g.computeBoundingSphere();
  return { geo: g, palms, solids, wins };
}
/* the far bank's outline as the river mirrors it: for every 2 m along it the top of what stands solid there (red), the band of the
   palms' crowns (blue its foot, green its top) and the light of a lit window (alpha), each height in 32nds of 32 m */
function bankProfile(bank, palms) {
  const N = 2048, d = new Uint8Array(N * 4), solid = new Float32Array(N).fill(BANK.top), ct = new Float32Array(N), cb = new Float32Array(N).fill(99), wl = new Float32Array(N);
  const ix = x => Math.floor((x - BANK.x0) / BANK.w * N);
  for (const [a, b, h] of bank.solids) for (let i = Math.max(0, ix(a)); i <= Math.min(N - 1, ix(b)); i++) solid[i] = Math.max(solid[i], h);
  for (const p of bank.palms) {
    /* the crown's band, from a little under the top of its trunk to its highest leaflet, and as wide as the crown */
    const k = palms ? palms.size(p[4]) : p[4], top = palms ? palms.tops[(p[5] | 0) % palms.tops.length] : 11;
    const lo = (top + (palms ? palms.crownLo : -0.3)) * k, hi = (top + (palms ? palms.crownHi : 4.4)) * k, r = 3.8 * k;
    for (let i = Math.max(0, ix(p[0] - r)); i <= Math.min(N - 1, ix(p[0] + r)); i++) { ct[i] = Math.max(ct[i], p[1] + hi); cb[i] = Math.min(cb[i], p[1] + lo); }
  }
  for (const x of bank.wins) { const i = ix(x); if (i >= 0 && i < N) wl[i] = 1; }
  /* softened along the bank by a few metres, as the ripples draw a reflection out sideways a little too */
  const soft = (a, r) => { const o = new Float32Array(N); for (let i = 0; i < N; i++) { let sum = 0, n = 0; for (let k = -r; k <= r; k++) { const j = i + k; if (j >= 0 && j < N) { sum += a[j]; n++; } } o[i] = sum / n; } return o; };
  const solidS = soft(solid, 1), wlS = soft(wl, 1);
  solid.set(solidS); wl.set(wlS.map(v => Math.min(1, v * 2)));
  for (let i = 0; i < N; i++) {
    d[i * 4] = Math.min(255, Math.round(solid[i] / 32 * 255));
    d[i * 4 + 1] = Math.min(255, Math.round(ct[i] / 32 * 255));
    d[i * 4 + 2] = Math.min(255, Math.round((cb[i] > 98 ? 0 : cb[i]) / 32 * 255));
    d[i * 4 + 3] = Math.round(wl[i] * 255);
  }
  const t = new THREE.DataTexture(d, N, 1, THREE.RGBAFormat);
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearFilter; t.colorSpace = THREE.NoColorSpace; t.needsUpdate = true;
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
  const pack = (a) => {
    const d = new Uint16Array(W * H * 4);
    for (let i = 0; i < W * H; i++) { d[i * 4] = h(a[i * 3]); d[i * 4 + 1] = h(a[i * 3 + 1]); d[i * 4 + 2] = h(a[i * 3 + 2]); d[i * 4 + 3] = 0x3c00; }
    const t = new THREE.DataTexture(d, W, H, THREE.RGBAFormat, THREE.HalfFloatType);
    t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.LinearSRGBColorSpace;
    t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; t.wrapS = THREE.RepeatWrapping;
    t.needsUpdate = true;
    return t;
  };
  /* what the Golden Tripod's gold mirrors by Day (tripod3d.js dayOut): this sky, and under it the city's roofs and walls standing round
     the horizon, a thin darker line where they meet the ground (what gives polished metal its definition), and the sunlit paving,
     hazing toward the horizon */
  const fg = f.slice(), half = H >> 1, sm = THREE.MathUtils.smoothstep;
  for (let y = 0; y < H; y++) {
    const el = ((y + 0.5) / H - 0.5) * Math.PI;
    for (let x = 0; x < W; x++) {
      const o = (y * W + x) * 3, k = 0.85 + 0.15 * Math.sin(x * 0.11) * Math.sin(x * 0.037 + 1.3);
      if (y >= half) {
        const city = (1 - sm(el, 0.0, 0.07 + 0.03 * Math.sin(x * 0.05))) * 0.8;
        for (let c = 0; c < 3; c++) fg[o + c] += ([g.r, g.g, g.b][c] * Eg * 0.78 * k - fg[o + c]) * city;
      } else {
        const near = sm(Math.min(1, -el / 0.6), 0.0, 0.35), gl = (g.r * 0.2126 + g.g * 0.7152 + g.b * 0.0722);
        for (let c = 0; c < 3; c++) { const gc = [g.r, g.g, g.b][c]; fg[o + c] = (gc + (gl - gc) * 0.3 * (1 - near)) * Eg * (0.8 + 0.25 * near); }
      }
      const line = 1 - 0.55 * (1 - sm(Math.abs(el), 0.004, 0.03));
      fg[o] *= line; fg[o + 1] *= line; fg[o + 2] *= line;
    }
  }
  /* turned upside down, as Phaistos's tripod has it (its bowl takes the sky's blue, its rims, rings and legs the paving's gold: the
     blue and gold tripod the owner chose there on 1 December: "I want the blueish gold look of the tripod on the first Day mode look") */
  const fl = new Float32Array(fg.length);
  for (let y = 0; y < H; y++) fl.set(fg.subarray((H - 1 - y) * W * 3, (H - y) * W * 3), y * W * 3);
  return { tex: pack(f), gold: pack(fl), envI };
}
function glowTexture() {
  /* the light a flame throws into the night air round it, as a camera sees it: a soft warm halo that fades smoothly into the dark (an
     exponential falloff, not a ball with an edge), brightest where the flame stands; gold and amber, never pink or red */
  const N = 128, c = document.createElement('canvas'); c.width = c.height = N;
  const g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const r = Math.hypot(x + 0.5 - N / 2, y + 0.5 - N / 2) / (N / 2);
    const core = 0.42 * Math.exp(-((r / 0.10) ** 2)), halo = r < 1 ? 0.30 * Math.exp(-r / 0.17) * (1 - r) ** 2 : 0;
    const a = Math.min(1, core + halo), w = core / Math.max(1e-6, core + halo), i = (y * N + x) * 4;
    d[i] = 255; d[i + 1] = Math.round(190 + 50 * w); d[i + 2] = Math.round(110 + 90 * w); d[i + 3] = Math.round(255 * a);
  }
  g.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

/* ---------------------------------------------------------------- the fire and the Golden Tripod
   The owner's words (19 December 2026): "The tripod furnace looks fake, I want you to reuse the one from Phaistos home welcome 3D card
   instead". So the braziers at the Ishtar Gate and on the top of Etemenanki are that tripod (Phaistos's tripod3d.js: its model as it is,
   with fewer facets), and every fire in the city is that tripod's fire: a wood fire's flame as it is, several tongues from one bed,
   each wavering and leaning, torn by the rising air into licks that break away; white-hot yellow low in the middle, orange as it cools,
   a dull red at its torn edges and tips; paler by Day. The flame moves as a flame does; its light on the walls stays steady (the
   owner's words on the last street: "the shimmering lights look really creepy"). Under Reduce motion the flame keeps still. */
const FLAME_GLSL = `
vec3 fm289(vec3 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec2 fm289(vec2 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec3 fperm(vec3 x) { return fm289(((x * 34.0) + 1.0) * x); }
float fsn(vec2 v) {
  const vec4 C = vec4(0.211324865405187, 0.366025403784439, -0.577350269189626, 0.024390243902439);
  vec2 i = floor(v + dot(v, C.yy)); vec2 x0 = v - i + dot(i, C.xx); vec2 i1 = (x0.x > x0.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0);
  vec4 x12 = x0.xyxy + C.xxzz; x12.xy -= i1; i = fm289(i);
  vec3 p = fperm(fperm(i.y + vec3(0.0, i1.y, 1.0)) + i.x + vec3(0.0, i1.x, 1.0));
  vec3 m = max(0.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.0); m = m * m; m = m * m;
  vec3 x = 2.0 * fract(p * C.www) - 1.0; vec3 h = abs(x) - 0.5; vec3 ox = floor(x + 0.5); vec3 a0 = x - ox;
  m *= 1.79284291400159 - 0.85373472095314 * (a0 * a0 + h * h);
  vec3 g; g.x = a0.x * x0.x + h.x * x0.y; g.yz = a0.yz * x12.xz + h.yz * x12.yw; return 130.0 * dot(m, g);
}
float flb(vec2 p) { float f = 0.0, a = 0.5; for (int i = 0; i < 5; i++) { f += a * fsn(p); p = p * 2.03 + vec2(1.7, 9.2); a *= 0.5; } return f; }
vec3 framp(float k) {
  vec3 c = mix(vec3(0.42, 0.04, 0.0), vec3(0.98, 0.30, 0.03), smoothstep(0.02, 0.3, k));
  c = mix(c, vec3(1.0, 0.58, 0.1), smoothstep(0.25, 0.55, k));
  c = mix(c, vec3(1.0, 0.84, 0.38), smoothstep(0.5, 0.8, k));
  return mix(c, vec3(1.0, 0.96, 0.84), smoothstep(0.82, 1.0, k));
}`;

/* the tripod's gold, measured in Phaistos to match the owl's and the Carved Phi's gold (there drawn as the screen shows it, so here read
   as such and turned to light) */
const GOLD = new THREE.Color().setRGB(0.72, 0.625, 0.43, THREE.SRGBColorSpace);
const TRI_S = 0.6;       /* the tripod's size in the city: its rim 1.2 m from the ground, the tops of its rings 1.5 m */
const TRI_FOOT = 1.372;  /* in the tripod's own units, how far below its middle its feet stand */
/* the tripod's model, as Phaistos turns and forges it (tripod3d.js build()): the parts in polished gold, those in deeper gold, and the
   hammered bowl, each one geometry */
function tripodGeometries() {
  const gold = [], deep = [], bowl = [];
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const at = (g, p, q, s) => g.applyMatrix4(new THREE.Matrix4().compose(p, q || new THREE.Quaternion(), s || V(1, 1, 1)));
  /* the cauldron, turned on a lathe: a deep rounded bowl, its wall's thickness, an outward rolled lip */
  const pts = [], N = 30, R = 0.66, Dp = 0.66;
  for (let i = 0; i <= N; i++) { const a = (i / N) * Math.PI * 0.5; pts.push(new THREE.Vector2(0.001 + R * Math.pow(Math.sin(a), 0.9), Dp - Dp * Math.cos(a))); }
  pts.push(new THREE.Vector2(R + 0.02, Dp + 0.01), new THREE.Vector2(R + 0.055, Dp + 0.03), new THREE.Vector2(R + 0.06, Dp + 0.055),
    new THREE.Vector2(R + 0.035, Dp + 0.07), new THREE.Vector2(R - 0.025, Dp + 0.06));
  for (let i = N; i >= 0; i--) { const b = (i / N) * Math.PI * 0.5; pts.push(new THREE.Vector2(0.001 + (R - 0.035) * Math.pow(Math.sin(b), 0.9), Dp + 0.03 - (Dp - 0.02) * Math.cos(b))); }
  bowl.push(new THREE.LatheGeometry(pts, weak ? 56 : 80).translate(0, -0.12, 0));
  const top = Dp - 0.12;
  /* the rim's beads, and two fine mouldings on the bowl's shoulder */
  for (let i = 0; i < 84; i++) { const t = i / 84 * Math.PI * 2; gold.push(new THREE.SphereGeometry(0.017, 6, 4).translate(Math.cos(t) * (R + 0.012), top - 0.05, Math.sin(t) * (R + 0.012))); }
  [top - 0.12, top - 0.2].forEach((yy, k) => {
    const rr = R * Math.pow(Math.sin(Math.acos(1 - (yy + 0.12) / Dp)), 0.9) + 0.004;
    (k ? deep : gold).push(new THREE.TorusGeometry(rr, k ? 0.008 : 0.012, 6, 96).rotateX(Math.PI / 2).translate(0, yy, 0));
  });
  /* two large ring handles standing upright on the rim, each on a collar */
  for (const sx of [-1, 1]) {
    gold.push(new THREE.TorusGeometry(0.25, 0.034, 12, 64).translate(sx * 0.45, top + 0.34, 0));
    deep.push(new THREE.TorusGeometry(0.25, 0.012, 6, 64).translate(sx * 0.45, top + 0.34, 0.03));
    gold.push(new THREE.CylinderGeometry(0.042, 0.066, 0.08, 16).translate(sx * 0.45, top + 0.08, 0));
  }
  /* three tall legs, straight and slightly splayed, tapering to the floor; a bead and a ring at each knee; a stepped round foot */
  const up = V(0, 1, 0);
  for (const deg of [90, 210, 330]) {
    const r = deg * Math.PI / 180, cx = Math.cos(r), cz = Math.sin(r);
    const a0 = V(cx * 0.56, top - 0.2, cz * 0.56), b0 = V(cx * 0.92, -1.34, cz * 0.92), dir = b0.clone().sub(a0), len = dir.length();
    gold.push(at(new THREE.CylinderGeometry(0.04, 0.056, len, 14, 1), a0.clone().add(b0).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(up, dir.normalize())));
    gold.push(at(new THREE.SphereGeometry(0.06, 12, 8), a0, null, V(1, 1.5, 1)));
    const knee = a0.clone().lerp(b0, 0.36);
    gold.push(new THREE.SphereGeometry(0.05, 12, 8).translate(knee.x, knee.y, knee.z));
    deep.push(new THREE.TorusGeometry(0.047, 0.012, 6, 24).rotateX(Math.PI / 2).translate(knee.x, knee.y, knee.z));
    gold.push(new THREE.CylinderGeometry(0.062, 0.09, 0.05, 16).translate(b0.x, -1.345, b0.z));
    gold.push(new THREE.SphereGeometry(0.052, 10, 7).translate(b0.x, -1.3, b0.z));
  }
  /* the bowl's foot: a small turned knob under it */
  gold.push(at(new THREE.SphereGeometry(0.07, 12, 8), V(0, -0.12, 0), null, V(1, 0.7, 1)));
  const one = (list) => { const g = mergeGeometries(list); list.forEach(x => x.dispose()); return g; };
  return { gold: one(gold), deep: one(deep), bowl: one(bowl) };
}
/* a hand-hammered surface: overlapping shallow dents, as a smith's hammer leaves them (tripod3d.js hammered()) */
function hammeredNormal() {
  const n = 512, c = document.createElement('canvas'); c.width = c.height = n;
  const x = c.getContext('2d'), h = new Float32Array(n * n);
  let sd = 7;
  const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647;
  for (let k = 0; k < 900; k++) {
    const cx = rnd() * n, cy = rnd() * n, r = 6 + rnd() * 14;
    for (let j = Math.max(0, cy - r | 0); j < Math.min(n, cy + r + 1 | 0); j++) for (let i = Math.max(0, cx - r | 0); i < Math.min(n, cx + r + 1 | 0); i++) {
      const d = ((i - cx) ** 2 + (j - cy) ** 2) / (r * r); if (d < 1) h[j * n + i] -= (1 - d) * (1 - d) * 0.6;
    }
  }
  const im = x.createImageData(n, n);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const dx = h[j * n + (i + 1) % n] - h[j * n + (i + n - 1) % n], dy = h[((j + 1) % n) * n + i] - h[((j + n - 1) % n) * n + i];
    const v = Math.sqrt(dx * dx + dy * dy + 1), o = (j * n + i) * 4;
    im.data[o] = (0.5 - dx / v * 0.5) * 255; im.data[o + 1] = (0.5 - dy / v * 0.5) * 255; im.data[o + 2] = (0.5 + 0.5 / v) * 255; im.data[o + 3] = 255;
  }
  x.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 1.5); t.colorSpace = THREE.NoColorSpace;
  return t;
}
/* what the gold mirrors by Night (tripod3d.js nightRoom): above, the night sky, clearer at its horizon, the moon where the city's moon
   is; below, the paving it stands on, lit warm by its own fire, brightest close by. A gold bowl by its fire at night glows warm gold,
   and so does this one; it is never black (the owner's words on Phaistos's: "I don't want the tripod to be black") */
function goldNightEnv(renderer) {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, uniforms: { uMoon: { value: LOOKS.night.sun.clone().normalize() } },
    vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform vec3 uMoon; varying vec3 vD;
      void main() {
        vec3 d = normalize(vD), c;
        if (d.y >= 0.0) { float hz = exp(-d.y * 3.2); c = mix(vec3(0.010, 0.016, 0.034), vec3(0.05, 0.07, 0.12), hz); }
        else { float dn = min(1.0, -d.y / 0.85), lit = pow(dn, 1.15), near = smoothstep(0.0, 0.12, -d.y);
          c = mix(vec3(0.03, 0.035, 0.05), vec3(0.07, 0.045, 0.025) + vec3(1.30, 0.66, 0.24) * lit, near); }
        float m = max(0.0, dot(d, uMoon));
        c += vec3(0.75, 0.85, 1.0) * (smoothstep(0.9984, 0.9993, m) * 4.0 + pow(m, 36.0) * 0.06);
        gl_FragColor = vec4(c, 1.0);
      }`,
  });
  const s = new THREE.Scene(), ball = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), mat);
  s.add(ball);
  const pm = new THREE.PMREMGenerator(renderer), tex = pm.fromScene(s, 0, 0.1, 100).texture;
  pm.dispose(); ball.geometry.dispose(); mat.dispose();
  return tex;
}
/* the tripods themselves: one instance of each part for each tripod, its feet on the ground under it, its rings across the way */
function goldenTripods(list, renderer) {
  const G = tripodGeometries(), ham = hammeredNormal();
  const gold = new THREE.MeshStandardMaterial({ color: GOLD, metalness: 1.0, roughness: 0.1 });
  const deep = new THREE.MeshStandardMaterial({ color: GOLD.clone().multiply(new THREE.Color(0.66, 0.64, 0.6)), metalness: 1.0, roughness: 0.3 });
  const bowl = new THREE.MeshStandardMaterial({ color: GOLD, metalness: 1.0, roughness: 0.12, normalMap: ham, normalScale: new THREE.Vector2(0.09, 0.09) });
  const night = goldNightEnv(renderer), group = new THREE.Group(), m4 = new THREE.Matrix4();
  for (const [g, mat] of [[G.gold, gold], [G.deep, deep], [G.bowl, bowl]]) {
    const im = new THREE.InstancedMesh(g, mat, list.length);
    list.forEach((l, i) => im.setMatrixAt(i, m4.compose(new THREE.Vector3(l.x, l.ys + TRI_FOOT * TRI_S, l.z), new THREE.Quaternion(), new THREE.Vector3(TRI_S, TRI_S, TRI_S))));
    im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere();
    im.castShadow = true; im.receiveShadow = true;
    group.add(im);
  }
  /* by Day the city's own sky and its sunlit paving (the scene's light from all round); by Night the night above and its fire below */
  group.userData.look = (l) => {
    for (const mat of [gold, deep, bowl]) {
      mat.envMap = l === 'night' ? night : envGold; mat.envMapIntensity = l === 'night' ? 1.0 : LOOKS.day.envI; mat.needsUpdate = true;
    }
  };
  return group;
}
/* the fire's tongues, as Phaistos's tripod lays them in its bowl ([across, width, height, middle, depth] in the tripod's units, its fire
   0.3 above the tripod's middle): the largest in the middle, three more round it, each its own */
const TRI_FIRE = [[0.0, 1.1, 1.55, 0.64, 0.0], [-0.13, 0.8, 1.22, 0.55, -0.03], [0.14, 0.76, 1.14, 0.52, 0.02], [0.03, 0.68, 0.98, 0.47, -0.05]];

/* what holds each lamp (tools/torch_stands.py found the surface under it and the wall beside it): a pole of wood from the ground with a
   stone at its foot, an iron cup with pitch in it; an iron bracket on a wall holding a short torch; an iron basket on a wall bracket;
   for the small lamps of the gardens a slender stand and a clay lamp. Made of a few plain solids, one mesh, lit as the city is by Day
   and by Night. The braziers on three legs are the Golden Tripod (goldenTripods). Returns the mesh; for each lamp where its flame
   stands (its foot, width, height); the tongues of every fire ([x, foot, z, width, height, seed, by Day too]); and the tripods */
function lampBodies(lights) {
  const P = [], N = [], C = [], flames = [], cards = [], tripods = [];
  let fire = 0;
  const seedOf = () => (fire++ * 7.31) % 61;
  const WOOD = [0.20, 0.13, 0.08], IRON = [0.075, 0.068, 0.062], PITCH = [0.035, 0.028, 0.022], STONE = [0.42, 0.37, 0.30], CLAY = [0.46, 0.27, 0.16];
  const v3 = (x, y, z) => new THREE.Vector3(x, y, z);
  /* a frustum from a to b (any direction), radii r0 at a and r1 at b, smooth sides, its ends closed when asked */
  function frustum(a, b, r0, r1, n, col, capA, capB) {
    const ax = b.clone().sub(a), len = ax.length(); ax.normalize();
    const t = Math.abs(ax.y) < 0.95 ? v3(0, 1, 0) : v3(1, 0, 0), e1 = new THREE.Vector3().crossVectors(ax, t).normalize(), e2 = new THREE.Vector3().crossVectors(ax, e1);
    const slope = (r0 - r1) / Math.max(1e-6, len);
    const ring = (c, r, k) => { const th = k / n * Math.PI * 2, d = e1.clone().multiplyScalar(Math.cos(th)).addScaledVector(e2, Math.sin(th)); return [c.clone().addScaledVector(d, r), d.clone().addScaledVector(ax, slope).normalize()]; };
    for (let k = 0; k < n; k++) {
      const [p0, n0] = ring(a, r0, k), [p1, n1] = ring(a, r0, k + 1), [q0] = ring(b, r1, k), [q1] = ring(b, r1, k + 1);
      for (const [pp, nn] of [[p0, n0], [p1, n1], [q1, n1], [p0, n0], [q1, n1], [q0, n0]]) { P.push(pp.x, pp.y, pp.z); N.push(nn.x, nn.y, nn.z); C.push(...col); }
      if (capA) for (const pp of [a, p1, p0]) { P.push(pp.x, pp.y, pp.z); N.push(-ax.x, -ax.y, -ax.z); C.push(...col); }
      if (capB) for (const pp of [b, q0, q1]) { P.push(pp.x, pp.y, pp.z); N.push(ax.x, ax.y, ax.z); C.push(...col); }
    }
  }
  /* a level box, centred at c, w across x, h tall, d along z */
  function box(c, w, h, d, col) {
    const X = w / 2, Y = h / 2, Z = d / 2;
    const F = [[[1, 0, 0], [[X, -Y, -Z], [X, Y, -Z], [X, Y, Z], [X, -Y, Z]]], [[-1, 0, 0], [[-X, -Y, Z], [-X, Y, Z], [-X, Y, -Z], [-X, -Y, -Z]]],
      [[0, 1, 0], [[-X, Y, -Z], [-X, Y, Z], [X, Y, Z], [X, Y, -Z]]], [[0, -1, 0], [[-X, -Y, Z], [-X, -Y, -Z], [X, -Y, -Z], [X, -Y, Z]]],
      [[0, 0, 1], [[X, -Y, Z], [X, Y, Z], [-X, Y, Z], [-X, -Y, Z]]], [[0, 0, -1], [[-X, -Y, -Z], [-X, Y, -Z], [X, Y, -Z], [X, -Y, -Z]]]];
    for (const [nn, q] of F) for (const i of [0, 1, 2, 0, 2, 3]) { P.push(c.x + q[i][0], c.y + q[i][1], c.z + q[i][2]); N.push(...nn); C.push(...col); }
  }
  /* 8.77: an upright log of palm from y0 to y1, radius r0 at its foot and r1 at its head. A palm's trunk is ringed where its old leaves
     were cut away, every few centimetres, and fibrous between: so the log is made of thirty-two sides and a ring every 7 cm, each ring a
     shallow ridge, darker in the groove under it; its colour in fine streaks round it, darker for its lowest 35 cm, blackened for its
     highest 30 cm; its girth a little uneven; its head closed */
  const LOG = [0.118, 0.088, 0.062];
  function palmLog(x, y0, y1, z, r0, r1, seed) {
    const n = 32, H = y1 - y0, R = Math.max(2, Math.round(H / 0.07)), T = [];
    for (let j = 0; j <= R; j++) { T.push(j / R); if (j < R) T.push((j + 0.62) / R); }
    const at = (k, j) => {
      /* the rings wander up and down round the trunk, as the leaf bases of a palm climb it in a spiral, and so never line up as a grid */
      const th = k / n * Math.PI * 2, wob = j > 0 && j < T.length - 1 ? 0.3 / R * Math.sin(2 * th + seed + j * 0.7) : 0, t = T[j] + wob, y = y0 + H * t;
      const ridge = j % 2 === 0 ? 1.0 : 0.0;   /* each ring's ridge, and the groove under it */
      const r = (r0 + (r1 - r0) * t) * (1 + 0.028 * Math.sin(3 * th + seed) + 0.016 * Math.sin(7 * th + 2.3 * seed)) * (1 + 0.022 * ridge);
      const streak = 0.86 + 0.14 * (0.5 + 0.5 * Math.sin(9 * th + 1.7 * seed + 1.4 * Math.sin(4 * th + seed + y * 2.0))) * (0.65 + 0.35 * Math.sin(13 * th + 3.1 * seed + y * 5.0));
      const foot = Math.max(0, 1 - (y - y0) / 0.35), soot = Math.max(0, 1 - (y1 - y) / 0.3);
      const k2 = streak * (ridge ? 1.0 : 0.84) * (1 - 0.22 * foot) * (1 - 0.65 * soot * soot) * (0.94 + 0.12 * (0.5 + 0.5 * Math.sin(y * 17.0 + seed)));
      const nn = v3(Math.cos(th), (r0 - r1) / H, Math.sin(th)).normalize();
      return [v3(x + Math.cos(th) * r, y, z + Math.sin(th) * r), nn, LOG.map(c => c * k2)];
    };
    for (let j = 0; j < T.length - 1; j++) for (let k = 0; k < n; k++) {
      const a0 = at(k, j), a1 = at(k + 1, j), b0 = at(k, j + 1), b1 = at(k + 1, j + 1);
      for (const [pp, nn, cc] of [a0, b1, a1, a0, b0, b1]) { P.push(pp.x, pp.y, pp.z); N.push(nn.x, nn.y, nn.z); C.push(...cc); }
    }
    for (let k = 0; k < n; k++) {   /* its head, sooted */
      const a0 = at(k, T.length - 1)[0], a1 = at(k + 1, T.length - 1)[0];
      for (const pp of [v3(x, y1, z), a1, a0]) { P.push(pp.x, pp.y, pp.z); N.push(0, 1, 0); C.push(...PITCH); }
    }
  }
  /* an iron cup on a short neck, pitch-soaked tow in it, its foot at y0 (s the scale: 1 a torch, 0.55 a clay lamp) */
  function cup(x, y0, z, s, col) {
    frustum(v3(x, y0, z), v3(x, y0 + 0.06 * s, z), 0.022 * s, 0.03 * s, 8, col, true, false);
    frustum(v3(x, y0 + 0.06 * s, z), v3(x, y0 + 0.16 * s, z), 0.05 * s, 0.085 * s, 10, col, true, false);
    frustum(v3(x, y0 + 0.16 * s, z), v3(x, y0 + 0.14 * s, z), 0.085 * s, 0.075 * s, 10, col, false, false);   /* the lip, turned in */
    frustum(v3(x, y0 + 0.12 * s, z), v3(x, y0 + 0.175 * s, z), 0.074 * s, 0.03 * s, 8, PITCH, false, true);   /* the tow, domed */
    return y0 + 0.16 * s;
  }
  /* 8.75: an iron fire basket (a cresset) on a post: a dished plate, six straps flaring up to a ring, pitch-soaked wood heaped in it */
  function cresset(x, y0, z) {
    frustum(v3(x, y0 - 0.07, z), v3(x, y0, z), 0.074, 0.074, 8, IRON, true, false);                       /* the collar on the post */
    frustum(v3(x, y0, z), v3(x, y0 + 0.05, z), 0.05, 0.115, 10, IRON, true, false);                          /* the plate */
    for (let k = 0; k < 6; k++) {
      const a = (k + 0.5) / 6 * Math.PI * 2, c = Math.cos(a), sn = Math.sin(a);
      frustum(v3(x + c * 0.11, y0 + 0.04, z + sn * 0.11), v3(x + c * 0.185, y0 + 0.28, z + sn * 0.185), 0.012, 0.011, 4, IRON, false, true);
    }
    frustum(v3(x, y0 + 0.255, z), v3(x, y0 + 0.285, z), 0.19, 0.192, 16, IRON, false, false);                /* the ring */
    frustum(v3(x, y0 + 0.04, z), v3(x, y0 + 0.2, z), 0.115, 0.05, 9, PITCH, false, true);                   /* the heap */
    return y0 + 0.17;
  }
  const STONE2 = [0.36, 0.31, 0.25], BOWL = [0.29, 0.18, 0.11];
  for (const l of lights) {
    const { x, y, z, type, ys } = l, small = l.kind === 'lamp';
    if (type === 1 && !small) {
      /* a torch on the way: a post of squared timber 17 cm thick on two courses of stone, an iron band near its foot, the basket on top */
      const foot = y - 0.31;
      box(v3(x, ys + 0.09, z), 0.54, 0.18, 0.54, STONE);
      box(v3(x, ys + 0.25, z), 0.40, 0.14, 0.40, STONE2);
      frustum(v3(x, ys + 0.32, z), v3(x, foot - 0.07, z), 0.088, 0.07, 8, WOOD, false, false);
      frustum(v3(x, ys + 0.55, z), v3(x, ys + 0.61, z), 0.092, 0.091, 8, IRON, true, true);
      const top = cresset(x, foot, z), sd = seedOf();
      flames.push([x, top - 0.02, z, 0.42, 0.84, 1]);
      cards.push([x, top - 0.02, z, 0.42, 0.84, sd, 0], [x + 0.03, top - 0.01, z - 0.02, 0.3, 0.62, sd + 2.9, 0], [x - 0.04, top - 0.015, z + 0.03, 0.26, 0.5, sd + 5.8, 0]);
    } else if (type === 0 || type === 1) {
      const s = small ? 0.55 : 1, foot = type === 0 ? ys : y - 0.31 * s;
      if (type === 1) {
        box(v3(x, ys + 0.05, z), 0.26 * s + 0.06, 0.12, 0.26 * s + 0.06, STONE);
        frustum(v3(x, ys + 0.1, z), v3(x, foot, z), 0.03, 0.024, 8, WOOD, false, false);
      }
      let top;
      if (type === 0 && !small) {
        /* 8.77: the post under the bowl. The city's own post (tools/babylon7.py) is a square of sawn timber 12 cm across and 2.2 m tall,
           which by Day read as a plank stood on end. It is dressed here as a log of date palm, the timber of the Babylonian plain: 23 cm
           across at its foot and 19 at its head (wide enough to hold the square post inside it), a little uneven in its girth, its
           fibres in long grey-brown streaks, darker and damp for its lowest span, blackened under the fire, with an iron band below its
           head; it stands on two courses of stone */
        const g0 = ys - 2.2;
        box(v3(x, g0 + 0.09, z), 0.5, 0.18, 0.5, STONE);
        box(v3(x, g0 + 0.23, z), 0.36, 0.1, 0.36, STONE2);
        palmLog(x, g0 + 0.28, ys, z, 0.115, 0.097, (x * 7.13 + z * 3.71) % 6.28);
        frustum(v3(x, ys - 0.34, z), v3(x, ys - 0.27, z), 0.108, 0.108, 20, IRON, true, true);
        /* 8.75: a fire bowl of fired clay on a low foot, blackened at its lip, as the lamps set on walls and steps were */
        frustum(v3(x, foot, z), v3(x, foot + 0.05, z), 0.075, 0.06, 10, BOWL, true, false);
        frustum(v3(x, foot + 0.05, z), v3(x, foot + 0.2, z), 0.08, 0.17, 12, BOWL, true, false);
        frustum(v3(x, foot + 0.2, z), v3(x, foot + 0.215, z), 0.17, 0.165, 12, PITCH, false, false);
        frustum(v3(x, foot + 0.14, z), v3(x, foot + 0.21, z), 0.15, 0.06, 9, PITCH, false, true);
        top = foot + 0.2;
      } else top = cup(x, foot, z, s, small ? CLAY : IRON);
      const sd = seedOf();
      if (small) {
        flames.push([x, top - 0.02, z, 0.09, 0.17, 0]);
        cards.push([x, top - 0.02, z, 0.09, 0.17, sd, 0]);
      } else {
        flames.push([x, top - 0.035, z, 0.34, 0.72, 1]);
        cards.push([x, top - 0.035, z, 0.34, 0.72, sd, 0], [x + 0.015, top - 0.03, z - 0.012, 0.25, 0.55, sd + 2.9, 0]);
      }
    } else if (type === 2) {
      /* a torch in a wall bracket: a thick handle of wood in an iron ring, the ring on a forged arm and a strut, the arm on a plate let into
         the wall (8.75: all of it heavier than before, as smiths made them) */
      const nx = l.nx, nz = l.nz, wx = x - nx * 0.45, wz = z - nz * 0.45, foot = y - 0.31;
      frustum(v3(x, foot - 0.58, z), v3(x, foot + 0.02, z), 0.034, 0.044, 8, WOOD, true, false);            /* the torch's handle */
      const top = cup(x, foot, z, 1.15, IRON);
      frustum(v3(x, foot - 0.33, z), v3(x, foot - 0.24, z), 0.06, 0.06, 12, IRON, true, true);             /* the ring that holds it */
      frustum(v3(wx + nx * 0.015, foot - 0.285, wz + nz * 0.015), v3(x - nx * 0.055, foot - 0.285, z - nz * 0.055), 0.024, 0.024, 6, IRON, true, true);
      frustum(v3(wx + nx * 0.015, foot - 0.78, wz + nz * 0.015), v3(x - nx * 0.065, foot - 0.32, z - nz * 0.065), 0.018, 0.018, 6, IRON, true, true);
      box(v3(wx + nx * 0.016, foot - 0.52, wz + nz * 0.016), Math.abs(nx) > 0.5 ? 0.032 : 0.16, 0.64, Math.abs(nx) > 0.5 ? 0.16 : 0.032, IRON);
      const sd = seedOf();
      flames.push([x, top - 0.035, z, 0.36, 0.76, 1]);
      cards.push([x, top - 0.035, z, 0.36, 0.76, sd, 0], [x + 0.015, top - 0.03, z - 0.012, 0.26, 0.57, sd + 2.9, 0]);
    } else if (type === 3) {
      /* the Golden Tripod: its fire burns by Day as well, as Phaistos's does */
      tripods.push(l);
      const sd = seedOf();
      TRI_FIRE.forEach((f, k) => {
        const foot = ys + (TRI_FOOT + 0.3 + f[3] - f[2] / 2) * TRI_S;
        cards.push([x + f[0] * TRI_S, foot, z + f[4] * TRI_S, f[1] * TRI_S, f[2] * TRI_S, sd + k * 2.9, 1]);
        if (k === 0) flames.push([x, foot, z, f[1] * TRI_S, f[2] * TRI_S, 2]);
      });
    } else if (type === 4) {
      const nx = l.nx, nz = l.nz, wx = x - nx * 0.6, wz = z - nz * 0.6, yb = y - 0.62;
      frustum(v3(x, yb, z), v3(x, yb + 0.34, z), 0.16, 0.3, 10, IRON, true, false);
      frustum(v3(x, yb + 0.22, z), v3(x, yb + 0.3, z), 0.27, 0.1, 8, PITCH, false, true);
      frustum(v3(wx, yb + 0.05, wz), v3(x - nx * 0.15, yb + 0.05, z - nz * 0.15), 0.022, 0.022, 6, IRON, true, true);
      frustum(v3(wx, yb - 0.45, wz), v3(x - nx * 0.18, yb + 0.02, z - nz * 0.18), 0.016, 0.016, 6, IRON, true, true);
      const sd = seedOf();
      flames.push([x, yb + 0.2, z, 0.55, 0.85, 2]);
      cards.push([x, yb + 0.2, z, 0.55, 0.85, sd, 0], [x - 0.06, yb + 0.22, z + 0.03, 0.42, 0.66, sd + 2.9, 0], [x + 0.07, yb + 0.22, z - 0.03, 0.4, 0.6, sd + 5.8, 0]);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
  g.computeBoundingSphere();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, metalness: 0.0 }));
  m.receiveShadow = true; m.matrixAutoUpdate = false; m.updateMatrix();
  return { mesh: m, flames, cards, tripods };
}

/* the flames: one upright card for each tongue, turned about its own upright to face the eye (a flame looks the same from every side),
   its fire drawn in it as Phaistos's tripod draws it; a tripod's fire by Day and by Night, a torch's by Night only. The fire lays its
   light over what is behind it and hides a little of it (by Day it would vanish if it only added light), and fades with the haze */
function flameMesh(cards) {
  const n = cards.length, P = new Float32Array(n * 4 * 3), UV = new Float32Array(n * 4 * 2), A = new Float32Array(n * 4 * 4), I = [];
  cards.forEach((f, i) => {
    for (let k = 0; k < 4; k++) {
      const o = i * 4 + k; P[o * 3] = f[0]; P[o * 3 + 1] = f[1]; P[o * 3 + 2] = f[2];
      UV[o * 2] = k === 1 || k === 2 ? 1 : 0; UV[o * 2 + 1] = k >= 2 ? 1 : 0;
      A[o * 4] = f[3]; A[o * 4 + 1] = f[4]; A[o * 4 + 2] = f[5]; A[o * 4 + 3] = f[6];
    }
    I.push(i * 4, i * 4 + 1, i * 4 + 2, i * 4, i * 4 + 2, i * 4 + 3);
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(UV, 2));
  g.setAttribute('aCard', new THREE.BufferAttribute(A, 4)); g.setIndex(I);
  const mat = new THREE.ShaderMaterial({
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uKd: { value: qn('fkd', 2.6) }, uKn: { value: qn('fkn', 3.4) } }]),
    vertexShader: `attribute vec4 aCard; uniform float uNight; varying vec2 vUv; varying float vSeed;
      #include <fog_pars_vertex>
      void main() {
        vUv = uv; vSeed = aCard.z;
        vec3 to = cameraPosition - position; to.y = 0.0;
        vec3 side = normalize(vec3(to.z, 0.0, -to.x) + vec3(1e-5, 0.0, 0.0));
        vec3 p = position + side * (uv.x - 0.5) * aCard.x + vec3(0.0, uv.y * aCard.y, 0.0);
        vec4 mvPosition = viewMatrix * vec4(p, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        if (aCard.w < 0.5 && uNight < 0.5) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);   /* a torch by Day: not lit */
        #include <fog_vertex>
      }`,
    fragmentShader: `uniform float uTime, uSway, uNight, uKd, uKn; varying vec2 vUv; varying float vSeed;
      #include <common>
      #include <fog_pars_fragment>
      ${FLAME_GLSL}
      void main() {
        float x = (vUv.x - 0.5) * 2.0, y = vUv.y, sd = vSeed, tt = uTime * uSway + sd * 5.3;
        /* the air rising through it: the flame's own shape carried up and twisted */
        vec2 q = vec2(x * 1.3, y * 1.5 - tt * 1.25);
        vec2 w = vec2(flb(q + vec2(sd, 0.0)), flb(q + vec2(5.2 + sd, 1.3)));
        float n = flb(vec2(x * 2.1, y * 2.3 - tt * 2.0) + w * 1.3);
        float n2 = flb(vec2(x * 5.2 - sd, y * 4.6 - tt * 3.6) + w * 0.7);
        float sway = (0.16 * sin(tt * 0.85 + y * 2.4) + 0.22 * w.x) * y * y;
        float width = 0.6 * pow(max(0.0, 1.0 - y / 0.92), 0.55);
        float d = width - abs(x - sway) + 0.34 * n * (0.25 + y) + 0.13 * n2 * y - 0.08;
        d *= smoothstep(0.0, 0.07, y);
        float tongue = smoothstep(-0.04, 0.24, d);
        float heat = clamp(d * 2.4 + (1.0 - y) * 0.38 - 0.14, 0.0, 1.0) * tongue;
        vec3 c = framp(heat);
        c = mix(mix(c, vec3(dot(c, vec3(0.3, 0.55, 0.15))), 0.12), c, uNight);      /* daylight washes its colour a little */
        float a = tongue * smoothstep(0.03, 0.34, heat) * mix(0.8, 1.0, uNight);
        float fogK = 1.0;
        #ifdef USE_FOG
          fogK = exp(-fogDensity * fogDensity * vFogDepth * vFogDepth);
        #endif
        gl_FragColor = vec4(pow(c, vec3(2.2)) * mix(uKd, uKn, uNight) * a * fogK, a * mix(0.76, 0.9, uNight) * fogK);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
    transparent: true, depthWrite: false, fog: true, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
  });
  mat.uniforms.uTime = U.uTime; mat.uniforms.uSway = U.uSway; mat.uniforms.uNight = U.uNight;
  const m = new THREE.Mesh(g, mat);
  m.frustumCulled = false; m.renderOrder = 4; m.matrixAutoUpdate = false;
  return m;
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
       into pieces; never a whole cloud gone faint like a ghost. Its unevenness follows the sample's own phase, not its place in this
       loop, so when the two samples trade places at the turn nothing changes and no straight seam crosses the sky (8.75) */
    float e = w * (1.0 - w);
    float th = (1.0 - w) * 1.14 - 0.14 + ((svn(Xi / 260.0 + p * 29.2) - 0.5) * 0.9 + (svn(Xi / 70.0 + 3.1) - 0.5) * 0.5) * e;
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
/* By Night (8.75). The owner's words (19 December 2026): "The night sky looks a bit fake, please fix it." It was a blue with no red in
   it, lit evenly, and stars set one to a grid cell now and then. Now the night is darkest overhead and a deep blue-grey toward the
   horizon, where the eye looks through more air; the air round the moon holds its light; low over the city lies a faint warmth from its
   lamps. Across it runs the Milky Way, NASA's map of the glow of the faint stars (tools/sky/night_sky.py), set where it stood over
   Babylon about 575 BC and dimmed by the air low down. The moon is the moon itself (NASA's map of its near side, from the Lunar
   Reconnaissance Orbiter's camera), a little past its first quarter, lit from where the sun stands below the horizon, its own north
   where the sky turns it. The clouds stand in its light grey, soft and dim, brighter toward it, their undersides a little warm low over
   the city, never darker than the night behind them. The stars themselves are drawn one by one over this (starField). The light from
   all round that the city takes from this sky (uEnv) keeps the dome it was set by, so the walls keep their moonlit night */
const NIGHT_MAIN = /* glsl */`
uniform sampler2D tMW, tMoon;
uniform vec3 uSunN, uMoonN;
uniform float uEnv, uMWk, uMoonK;
#define MOON_R 0.5
float h21(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
/* how many airs thick the sky is toward a height over the horizon (Kasten and Young 1989) */
float airmass(float y) { float e = degrees(asin(clamp(y, 0.0, 1.0))); return 1.0 / (max(y, 0.0) + 0.50572 * pow(e + 6.07995, -1.6364)); }
NIGHT_DOME
void main() {
  vec3 d = normalize(vDir);
  float up = max(d.y, 0.0), m = dot(d, uSun);
  float g = degrees(angTo(d, uSun));
  float a; vec3 C; skyClouds(d, a, C);
  float an = 1.0 - pow(1.0 - a, 1.6);
  float l = dot(C, vec3(0.2126, 0.7152, 0.0722));
  vec3 gla = g < 40.0 ? tabAt(1.0, g / 42.0) * uK * 0.03 : vec3(0.0);
  if (uEnv > 0.5) {
    /* the dome the city's night light was set by (8.60): for the light from all round only */
    vec3 S = mix(vec3(0.016, 0.026, 0.052), vec3(0.003, 0.006, 0.016), pow(up, 0.5));
    S = mix(S, vec3(0.010, 0.014, 0.022), smoothstep(0.0, -0.2, d.y));
    S += vec3(0.10, 0.13, 0.20) * pow(max(m, 0.0), 300.0) + vec3(0.025, 0.032, 0.05) * pow(max(m, 0.0), 10.0);
    vec3 Cn = mix(vec3(l), C, 0.3) * vec3(0.74, 0.84, 1.0) * uK * (an / max(a, 0.001));
    Cn = max(Cn, an * S * 1.5);
    gl_FragColor = vec4(S * (1.0 - an) + Cn + an * gla, 1.0);
    return;
  }
  vec3 S = nightDome(d);
  /* the Milky Way, dimmed and reddened by the air low down; its faintest glow left out, as the moonlit air hides it */
  float ext = exp(-0.2579 * (airmass(max(d.y, 0.002)) - 1.0));          /* 0.28 magnitudes an air (a dusty plain), as a factor */
  vec2 mu = vec2(fract(atan(d.x, -d.z) * 0.15915494), asin(clamp(d.y, 0.0, 1.0)) * 0.63661977);
  vec3 mwc = textureLod(tMW, mu, 0.0).rgb;
  vec3 mw = max(mwc * mwc - 0.04, 0.0) * uMWk * ext * mix(vec3(1.0, 0.86, 0.66), vec3(1.0), ext) * smoothstep(0.0, 0.06, d.y);
  /* the moon: the near side as it faces the earth, a little larger than the eye sees it, as bright to its rim as at its middle
     (Lommel and Seeliger), its dark side lit only faintly by the earth */
  vec3 moon = vec3(0.0);
  if (g < MOON_R + 0.1) {
    vec3 upv = normalize(uMoonN - uSun * dot(uMoonN, uSun)), rt = normalize(cross(uSun, upv));
    vec2 lp = vec2(dot(d, rt), dot(d, upv)) / radians(MOON_R);
    float r = length(lp), px = max(fwidth(r), 1e-4);
    float disc = 1.0 - smoothstep(1.0 - px, 1.0 + px, r);
    if (disc > 0.0) {
      vec3 n = vec3(lp, sqrt(max(1.0 - r * r, 0.0)));
      vec3 sd = normalize(vec3(dot(uSunN, rt), dot(uSunN, upv), -dot(uSunN, uSun)));
      float c0 = dot(n, sd), mu0 = max(c0, 0.0), mv = max(n.z, 0.05);
      float lit = 2.0 * mu0 / (mu0 + mv) * smoothstep(-0.015, 0.05, c0);
      vec3 alb = texture(tMoon, clamp(lp * 0.5 + 0.5, 0.0, 1.0)).rgb;
      moon = alb * (lit + 0.006) * uMoonK * disc;
    }
  }
  /* the clouds by moonlight: what stands over the night behind them halved, so they read soft and grey, not lit like day; a little
     lamplight under them low over the city */
  vec3 Cr = mix(vec3(l), C, 0.15) * vec3(0.90, 0.94, 1.0) * uK / max(a, 0.001);
  vec3 base = S * 1.12;
  vec3 Cc = base + max(Cr - base, 0.0) * 0.5 + vec3(0.0030, 0.0019, 0.0009) * exp(-up * 9.0);
  vec3 col = (S + mw + moon) * (1.0 - an) + Cc * an + an * gla + moon * an * (1.0 - smoothstep(0.15, 0.7, a)) * 0.4;
  col += (h21(gl_FragCoord.xy) - 0.5) * 0.0005;                          /* a still grain finer than a step of the screen: no bands */
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
/* the night itself, without its clouds, moon or Milky Way: shared by the sky and by the stars (what lies behind each) */
const NIGHT_DOME = /* glsl */`
vec3 nightDome(vec3 d) {
  float up = max(d.y, 0.0), mm = max(dot(d, uSun), 0.0);
  vec3 S = mix(vec3(0.0168, 0.0180, 0.0218), vec3(0.0270, 0.0288, 0.0348), pow(1.0 - up, 4.0));
  S += vec3(0.0040, 0.0028, 0.0016) * exp(-up * 22.0);                                 /* the city's lamps, low over it */
  S += vec3(0.0030, 0.0040, 0.0060) * (pow(mm, 6.0) * 0.8 + pow(mm, 60.0) * 1.2) + vec3(0.010, 0.012, 0.016) * pow(mm, 900.0);
  return mix(S, vec3(0.020, 0.021, 0.025), smoothstep(0.0, -0.15, d.y));
}`;
/* the sky's pictures and tables, read once (build), shared by both looks */
const SKY = { clear: null, c: null, a: null, tab: null, j: null, mw: null, moon: null, night: null, stars: null };
const DRIFT = new THREE.Vector4(qn('cT', 960), qn('cw', 3) * qn('cT', 960), qn('cc', 0.22), qn('cq', 0.25));   /* cycle s, sheet's travel m, fade, spread */
const WIND = new THREE.Vector2(qn('cwx', 0.94), qn('cwz', 0.34)).normalize();
function skyMaterial(night, sunDir, rot, k, sunC, env) {
  const N = SKY.night;
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { tClear: { value: SKY.clear }, tCC: { value: SKY.c }, tCA: { value: SKY.a }, tTab: { value: SKY.tab },
      uSun: { value: sunDir.clone().normalize() }, uSunC: { value: sunC }, uRotCS: { value: new THREE.Vector2(Math.cos(rot), Math.sin(rot)) },
      uT: UCT, uK: { value: k },
      uDrift: { value: DRIFT }, uWind: { value: WIND },
      /* by Night: the Milky Way and the moon's pictures, the sun under the horizon and the moon's north (night_sky.json) */
      tMW: { value: SKY.mw }, tMoon: { value: SKY.moon }, uEnv: { value: env ? 1 : 0 }, uMWk: { value: qn('mwk', 0.0085) }, uMoonK: { value: qn('mok', 7.0) },
      uSunN: { value: new THREE.Vector3().fromArray(N ? N.sun : [-0.77, -0.63, 0.06]).normalize() },
      uMoonN: { value: new THREE.Vector3().fromArray(N ? N.moon_north : [0, 1, 0]).normalize() } },
    vertexShader: SKY_VS,
    fragmentShader: SKY_GLSL + (night ? NIGHT_MAIN.replace('NIGHT_DOME', NIGHT_DOME) : DAY_MAIN),
  });
}

/* the stars of Babylon's sky, one by one (tools/sky/night_sky.py: the 4,221 stars of the Yale Bright Star Catalogue above the horizon
   that night, to magnitude 6.5, each where it stood about 575 BC): each a point of light, its core a pixel and a half across whatever
   the screen and however near the view is drawn (the brightest few a little wider, as the eye's glare makes them), its brightness its
   magnitude's, its colour its own, faint and only a little tinted as the eye sees star colours at night. Low down the air dims and
   reddens them, and toward the horizon they go out; the moonlit air hides the faintest; a cloud passing hides them; they keep still. */
const STAR_VS = /* glsl */`
uniform sampler2D tCA; uniform vec4 uDrift; uniform vec2 uWind, uRotCS; uniform float uT, uPx, uLim, uSk; uniform vec3 uSun;
attribute float aMag; attribute vec3 aCol;
varying vec3 vC, vSky; varying float vSig, vSz;
#define BASE 2000.0
#define PI 3.14159265
float sh12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float svn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(sh12(i), sh12(i + vec2(1, 0)), f.x), mix(sh12(i + vec2(0, 1)), sh12(i + vec2(1, 1)), f.x), f.y); }
vec2 photoUV(vec3 d) {
  float s = length(d.xz), k = s > 1e-5 ? atan(s, d.y) / s : 1.0;
  vec2 h = vec2(d.x, -d.z);
  return 0.5 + vec2(h.x * uRotCS.x - h.y * uRotCS.y, h.x * uRotCS.y + h.y * uRotCS.x) * k / PI;
}
/* the clouds' cover toward d, as the sky works it out (SKY_GLSL skyClouds), read a little softer */
float coverAt(vec3 d) {
  if (d.y <= 0.0) return 0.0;
  vec2 X = d.xz / max(d.y, 0.012) * BASE;
  float q = 0.5 + uDrift.w * (svn(X / 6500.0 + 17.3) * 2.0 - 1.0);
  float f = fract((uT / uDrift.x - q + 0.125) * 4.0);
  float pc = q - 0.125 + f * 0.25, c = uDrift.z;
  float wn = f > 0.5 ? 0.5 * smoothstep(1.0 - c, 1.0, f) : 0.5 - 0.5 * smoothstep(0.0, c, f);
  float pn = f > 0.5 ? pc - 0.25 : pc + 0.25;
  float A = 0.0;
  for (int i = 0; i < 2; i++) {
    float p = i == 0 ? pc : pn, w = i == 0 ? 1.0 - wn : wn;
    if (w < 0.002) continue;
    vec2 Xi = X - (p - 0.5) * uDrift.y * uWind;
    float a = clamp((textureLod(tCA, photoUV(normalize(vec3(Xi.x, BASE, Xi.y))), 1.0).r - 0.006) * 1.006, 0.0, 1.0);
    if (a <= 0.0) continue;
    float e = w * (1.0 - w);
    float th = (1.0 - w) * 1.14 - 0.14 + ((svn(Xi / 260.0 + p * 29.2) - 0.5) * 0.9 + (svn(Xi / 70.0 + 3.1) - 0.5) * 0.5) * e;
    A += a * smoothstep(th, th + 0.14, a) * (1.0 - A);
  }
  return A * smoothstep(0.0, 0.015, d.y);
}
NIGHT_DOME
void main() {
  vec3 d = normalize(position);
  float e = degrees(asin(clamp(d.y, 0.0, 1.0)));
  float X = 1.0 / (max(d.y, 0.0) + 0.50572 * pow(e + 6.07995, -1.6364));
  float m = aMag + 0.28 * (X - 1.0);
  float an = 1.0 - pow(1.0 - coverAt(d), 1.6);
  float f = pow(10.0, -0.4 * m) * smoothstep(uLim + 0.5, uLim - 0.6, m) * (1.0 - an) * step(0.0, d.y);
  f *= smoothstep(0.55, 0.8, degrees(acos(clamp(dot(d, uSun), -1.0, 1.0))));        /* none over the moon's disc */
  float glare = clamp(-0.45 * (m - 1.2), 0.0, 1.4);
  vSig = (0.62 + 0.42 * glare) * uPx;
  vSz = 2.0 * ceil(3.0 * vSig) + 1.0;
  vC = aCol * vec3(1.0, exp(-0.05 * (X - 1.0)), exp(-0.13 * (X - 1.0))) * f * uSk / (1.0 + 0.8 * glare * glare);
  vSky = nightDome(d);
  gl_PointSize = vSz;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  gl_Position.z = gl_Position.w;
  if (f < 2e-4) gl_Position = vec4(0.0, 0.0, 2.0, 1.0);                        /* out of sight: beyond the far plane, so never drawn */
}`;
const STAR_FS = /* glsl */`
varying vec3 vC, vSky; varying float vSig, vSz;
void main() {
  vec2 q = (gl_PointCoord - 0.5) * vSz;
  float psf = exp(-dot(q, q) / (2.0 * vSig * vSig));
  if (psf < 0.003) discard;
  vec3 c = vC * psf;
  #if defined( TONE_MAPPING )
  /* drawn straight to the screen (no shade pass): what the star adds to the night behind it, as the screen shows both */
  vec4 a1 = linearToOutputTexel(vec4(toneMapping(vSky + c), 1.0)), a0 = linearToOutputTexel(vec4(toneMapping(vSky), 1.0));
  gl_FragColor = vec4(max(a1.rgb - a0.rgb, 0.0), 1.0);
  #else
  gl_FragColor = vec4(c, 1.0);
  #endif
}`;
function starField(bytes, n, moonDir, rot) {
  const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const P = new Float32Array(n * 3), M = new Float32Array(n), Cc = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const o = i * 12, x = dv.getInt16(o, true), y = dv.getInt16(o + 2, true), z = dv.getInt16(o + 4, true), L = Math.hypot(x, y, z) || 1;
    P[i * 3] = x / L * 2900; P[i * 3 + 1] = y / L * 2900; P[i * 3 + 2] = z / L * 2900;
    M[i] = dv.getUint8(o + 6) / 25 - 2;
    Cc[i * 3] = dv.getUint8(o + 7) / 255; Cc[i * 3 + 1] = dv.getUint8(o + 8) / 255; Cc[i * 3 + 2] = dv.getUint8(o + 9) / 255;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(P, 3));
  g.setAttribute('aMag', new THREE.BufferAttribute(M, 1));
  g.setAttribute('aCol', new THREE.BufferAttribute(Cc, 3));
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 3000);
  const mat = new THREE.ShaderMaterial({
    uniforms: { tCA: { value: SKY.a }, uDrift: { value: DRIFT }, uWind: { value: WIND }, uRotCS: { value: new THREE.Vector2(Math.cos(rot), Math.sin(rot)) },
      uT: UCT, uPx: { value: 1 }, uLim: { value: qn('slim', 5.9) }, uSk: { value: qn('ssk', 2.4) }, uSun: { value: moonDir.clone().normalize() } },
    vertexShader: STAR_VS.replace('NIGHT_DOME', NIGHT_DOME), fragmentShader: STAR_FS,
    transparent: true, depthWrite: false, depthTest: true, blending: THREE.AdditiveBlending, fog: false,
  });
  const pts = new THREE.Points(g, mat);
  pts.frustumCulled = false; pts.renderOrder = 2; pts.matrixAutoUpdate = true;
  return pts;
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
let renderer, scene, camera, sun, skyDay, daySky, nightSky, nightEnvMat = null, stars = null, water, glows, flamesM, tripodsG = null, envDay, envNight, envSky, envGold, raf = 0;
const T0 = Q.has('ct') ? qn('ct', 0) : Math.random() * 6400;      /* the clouds' clock starts at a moment of its own each visit */
let clockFix = null;
let people = null;                 /* the townspeople (people.js), made once the scene is */
let peopleShadeAt = 0;
const chunks = [], pool = [], waters = [];
let LIGHTS = [], palms = null, scatters = [], plantsXZ = [], trees = [];
const shadowAt = new THREE.Vector3(1e9, 0, 0);

/* ---------------------------------------------------------------- the townspeople
   Real people photographed in 3D (Renderpeople's scans, shared on Sketchfab under CC BY 4.0), dressed as Herodotus says the
   Babylonians dressed (1.195: a linen tunic to the feet, a woollen tunic over it, a small white cloak, a turban, shoes of their
   country), fitted with a skeleton and moved by recorded human movement (people.js). The page brings their figures
   (window.URBS_PEOPLE: each a GLB in base64); a check may bring them from a folder instead (?people=<folder URL>). They stand where
   people stand in a street: by the doors and along the house fronts, in twos, and walking its length. */
/* who stands where (three's x and z; yaw turns a person to face (sin yaw, cos yaw)); a walker goes round its path at its own pace.
   The Processional Way here runs north to the Ishtar Gate between house fronts some 67 m apart. */
const CAST = [
  /* a man and a woman in talk, a little ahead on the left of the way */
  { who: 'eric', x: -62.0, z: -178.4, yaw: Math.PI / 2 - 0.35, clip: 'talk', t: 0.4 },
  { who: 'sophia', x: -60.85, z: -178.65, yaw: -Math.PI / 2 + 0.35, clip: 'listen', t: 1.6 },
  /* two men by the palms on the right, one telling, one listening */
  { who: 'nathan', x: -36.2, z: -184.0, yaw: -Math.PI / 2 + 0.5, clip: 'talk', t: 2.1 },
  { who: 'manuel', x: -37.25, z: -183.3, yaw: Math.PI / 2 + 0.6, clip: 'listen', t: 0.9 },
  /* two women at the corner of the street on the left, near the gate */
  { who: 'carla', x: -78.5, z: -196.5, yaw: 0.8, clip: 'talk', t: 1.1 },
  { who: 'claudia', x: -77.7, z: -195.6, yaw: -2.3, clip: 'listen', t: 2.7 },
  /* walking the way, to the gate and back */
  { who: 'sophia', path: [[-50.5, -150], [-50.5, -204], [-47.5, -207], [-47.5, -150]], clip: 'walk', s: 30 },
  { who: 'nathan', path: [[-66, -146], [-66, -206], [-69, -209], [-69, -146]], clip: 'walk', s: 85 },
  { who: 'carla', path: [[-42, -152], [-42, -200], [-39, -203], [-39, -152]], clip: 'walk', s: 10, rate: 0.95 },
  /* a man waiting by the house front on the right */
  { who: 'eric', x: -27.5, z: -170.5, yaw: -Math.PI / 2 - 0.3, clip: 'idle', t: 1.7 },
];
async function placePeople() {
  const src = window.URBS_PEOPLE || null, base = Q.get('people');
  if ((!src && !base) || !people) return;
  const bufs = {}, pace = Object.assign({}, src && src.pace);
  const get = who => {
    if (base) return base.replace(/\/?$/, '/') + who + '.glb';
    if (!bufs[who]) {
      const b = atob(src.glb[who]); const u = new Uint8Array(b.length);
      for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
      bufs[who] = u.buffer;
    }
    return bufs[who];
  };
  if (base) {                                              /* each figure's note gives its walk's pace */
    for (const who of new Set(CAST.map(c => c.who))) {
      try { const n = await (await fetch(base.replace(/\/?$/, '/') + who + '.json')).json(); pace[who] = (n.clips.walk && n.clips.walk.pace) || 0; } catch (e) { /* not there */ }
    }
  }
  for (const c of CAST) {
    if (!base && !(src.glb && src.glb[c.who])) continue;
    if (base && pace[c.who] === undefined) continue;
    try { await people.add({ ...c, pace: pace[c.who] || 1, src: get(c.who) }); } catch (e) { console.warn('urbs: a person could not be placed', c.who, e); }
    await nextFrame();
  }
  if (reduce) people.hold(true);                          /* for those who ask for less motion they stand still */
  renderer.shadowMap.needsUpdate = true;
  if (mode === 'live') { render(); wake(); }
}

async function build() {
  progress(0.04, say('opening', 'Opening the city'));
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
  people = makePeople({ scene, groundAt });
  scene.fog = new THREE.FogExp2(0xffffff, 0.001);
  camera = new THREE.PerspectiveCamera(CFG.fov, innerWidth / innerHeight, 0.3, 6000);
  camera.rotation.order = 'YXZ';

  /* the files */
  const json = JSON.parse(new TextDecoder().decode(await bytesOf('json', 'city_web.json.dat')));
  progress(0.12, say('streets', 'Reading the streets'));
  const city = await bytesOf('city', 'city_web.dat');
  progress(0.34, say('palms', 'Reading the palms'));
  const palmBuf = await bytesOf('palms', 'palms.dat');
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
  /* the haze is the horizon's own light: the photograph's rows just over it by Day, the night sky's colour at the horizon by Night, so
     the far water and the far city meet the sky without a line. Kept twice: as light, laid over the picture before its curve (with the
     shade pass, which curves the whole frame at its end), and as the screen shows it, laid over after the curve (without it) */
  { const [r, g, b] = skyDay.userData.horizon, k = LOOKS.day.skyK; LOOKS.day.fogLin.setRGB(r * k, g * k, b * k); }
  for (const L of [LOOKS.day, LOOKS.night]) { const c = L.fogLin; L.fog.copy(toneJS(c.r, c.g, c.b, L.exposure, L.night)); }
  progress(0.46, say('brick', 'Laying the brick and the plaster'));
  const texFile = { pla: 'plaster.jpg', plaN: 'plaster_n.jpg', lim: 'lime.jpg', limN: 'lime_n.jpg', trunk: 'trunk.jpg', trunkN: 'trunk_n.jpg', pCrown: 'palm_crown.jpg', pCrownN: 'palm_crown_n.jpg', pStalk: 'palm_stalk.jpg', pLeaf: 'palm_leaf.jpg', wood: 'wood.jpg', woodN: 'wood_n.jpg', bri: 'brick.jpg', briN: 'brick_n.jpg', gla: 'ishtar.png', glaN: 'ishtar_n.png',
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
  /* the night's own sky (tools/sky/night_sky.py): where the stars stood over Babylon that night, the Milky Way as NASA mapped it, the
     moon's face from the Lunar Reconnaissance Orbiter's camera. Any part missing, the night sky goes on without it */
  try {
    SKY.night = JSON.parse(new TextDecoder().decode(await bytesOf('nightJson', 'night_sky.json.dat')));
    SKY.stars = await bytesOf('stars', 'stars.dat');
  } catch (e) { SKY.night = null; SKY.stars = null; }
  {
    const src = (k, f) => (DATA.clouds && DATA.clouds[k]) || ('data/sky/' + f);
    let imW = null, imM = null;
    try { imW = await loadImage(src('mw', 'milkyway.jpg')); } catch (e) { imW = null; }
    try { imM = await loadImage(src('moon', 'moon.jpg')); } catch (e) { imM = null; }
    const t1 = (im, srgb, rgba) => {
      const t = im ? new THREE.Texture(im) : new THREE.DataTexture(new Uint8Array(rgba), 1, 1, THREE.RGBAFormat);
      t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
      t.needsUpdate = true;
      return t;
    };
    /* the Milky Way: read at its own size only (no smaller copies), round the horizon without a seam */
    SKY.mw = t1(imW, false, [0, 0, 0, 255]);
    SKY.mw.wrapS = THREE.RepeatWrapping; SKY.mw.wrapT = THREE.ClampToEdgeWrapping;
    SKY.mw.minFilter = THREE.LinearFilter; SKY.mw.magFilter = THREE.LinearFilter; SKY.mw.generateMipmaps = false;
    SKY.moon = t1(imM, true, [150, 146, 140, 255]);
    SKY.moon.wrapS = SKY.moon.wrapT = THREE.ClampToEdgeWrapping;
    SKY.moon.minFilter = THREE.LinearMipmapLinearFilter; SKY.moon.magFilter = THREE.LinearFilter; SKY.moon.generateMipmaps = !!imM;
    if (!imM) SKY.moon.minFilter = THREE.LinearFilter;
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
  U.tTrunk.value = tex(ims.trunk, true); U.tTrunkN.value = tex(ims.trunkN, false);
  U.tPCrown.value = tex(ims.pCrown, true); U.tPCrownN.value = tex(ims.pCrownN, false); U.tPStalk.value = tex(ims.pStalk, true);
  /* the leaflets' sheet: three photographs side by side, read to their edges and never round them */
  U.tPLeaf.value = tex(ims.pLeaf, true); U.tPLeaf.value.wrapS = U.tPLeaf.value.wrapT = THREE.ClampToEdgeWrapping;
  U.tGla.value = tex(ims.gla, true); U.tGlaN.value = tex(ims.glaN, false);
  /* 8.62: the other eight surfaces in one stack, and their normal maps in a second (the grass has none: a flat one stands in its layer),
     in the order of the material's layers (L_PLA to L_WOOD); each picture laid in at the stack's size, turned as a texture of its own
     was (its rows from the foot up), so the city looks exactly as before */
  const stack = (list, srgb) => {
    const S = 1024, n = list.length, data = new Uint8Array(S * S * 4 * n);
    const cv = document.createElement('canvas'); cv.width = cv.height = S;
    const cx = cv.getContext('2d', { willReadFrequently: true });
    list.forEach((im, i) => {
      if (im) {
        cx.setTransform(1, 0, 0, -1, 0, S); cx.imageSmoothingEnabled = true; cx.imageSmoothingQuality = 'high';
        cx.clearRect(0, 0, S, S); cx.drawImage(im, 0, 0, S, S); cx.setTransform(1, 0, 0, 1, 0, 0);
        data.set(cx.getImageData(0, 0, S, S).data, i * S * S * 4);
      } else {
        const c = srgb ? [200, 200, 200, 255] : [128, 128, 255, 255];
        for (let k = i * S * S * 4, e = k + S * S * 4; k < e; k += 4) { data[k] = c[0]; data[k + 1] = c[1]; data[k + 2] = c[2]; data[k + 3] = c[3]; }
      }
    });
    const t = new THREE.DataArrayTexture(data, S, S, n);
    t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType;
    t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = ANISO;
    t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
    return t;
  };
  U.tSurf.value = stack([ims.pla, ims.lim, ims.bri, ims.pav, ims.ear, ims.soi, ims.gra, ims.wood], true);
  U.tSurfN.value = stack([ims.plaN, ims.limN, ims.briN, ims.pavN, ims.earN, ims.soiN, null, ims.woodN], false);
  for (const [k, u] of [['lim', U.uLimM], ['wood', U.uWoodM], ['bri', U.uBriM], ['pav', U.uPavM], ['ear', U.uEarM], ['soi', U.uSoiM], ['gra', U.uGraM]]) if (ims[k]) u.value.copy(meanOf(ims[k]));
  await nextFrame();
  /* the city: 23 meshes of one material */
  progress(0.52, say('walls', 'Raising the walls'));
  const mat = cityMaterial();
  for (const c of json.chunks) {
    const g = new THREE.BufferGeometry();
    const sp = splitLong(view(city, c.pos, Float32Array), c.i32 ? view(city, c.idx, Uint32Array) : view(city, c.idx, Uint16Array),
      view(city, c.col, Uint8Array), view(city, c.kind, Uint8Array), view(city, c.foot, Uint8Array), 40);
    g.setAttribute('position', new THREE.BufferAttribute(sp.pos, 3));
    g.setIndex(new THREE.BufferAttribute(sp.idx, 1));
    g.setAttribute('color', new THREE.BufferAttribute(sp.col, 3, true));
    g.setAttribute('kind', new THREE.BufferAttribute(sp.kind, 1, false));
    g.setAttribute('foot', new THREE.BufferAttribute(sp.foot, 1, false));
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
  /* the river's far bank, and its palms planted with the city's */
  const bank = Q.has('nobank') ? null : farBank(weak);
  if (bank) {
    const bm = new THREE.Mesh(bank.geo, mat);
    bm.castShadow = bm.receiveShadow = true; bm.matrixAutoUpdate = false;
    scene.add(bm);
    for (const p of bank.palms) json.plants.palm.push(p);
  }

  /* the palms: the real date palm on four trunks, each near (every leaflet), middle (half of them) and far (a quarter), set where
     babylon7 planted them. One mesh for each trunk and distance, and one crown for each distance holding every palm's, lifted onto
     its own trunk */
  const palmT = palmMaterial(false), palmC = palmMaterial(true), palmTD = palmDepth(false), palmCD = palmDepth(true);
  const geoOf = (buf, r) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(view(buf, r.pos, Float32Array), 3));
    g.setAttribute('normal', new THREE.BufferAttribute(view(buf, r.nrm, Float32Array), 3));
    g.setAttribute('uv', new THREE.BufferAttribute(view(buf, r.uv, Float32Array), 2));
    g.setAttribute('pmat', new THREE.BufferAttribute(view(buf, r.mat, Uint8Array), 1, false));
    g.setIndex(new THREE.BufferAttribute(view(buf, r.idx, Uint32Array), 1));
    g.computeBoundingSphere();
    return g;
  };
  const PJ = json.palms, NT = PJ.trunks.length, P = json.plants.palm;
  /* babylon7 planted its palms 0.81 to 1.50 times its own size; this palm is already an old one, 18 m tall, so they are kept nearer
     a real date palm's height (some 12 to 22 m in all) */
  const size = s => 0.8 + (s - 0.8) * 0.5;
  const pm = P.map(p => new THREE.Matrix4().compose(new THREE.Vector3(p[0], p[1], p[2]),
    new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), p[3]), new THREE.Vector3(size(p[4]), size(p[4]), size(p[4]))));
  const pv = P.map(p => (p[5] | 0) % NT);
  palms = { trunk: { near: [], mid: [], far: [] }, crown: {}, pv, pm, P, size, lift: PJ.trunks.map(t => t.top - PJ.t0), tops: PJ.trunks.map(t => t.top) };
  for (const lv of ['near', 'mid', 'far']) {
    for (let v = 0; v < NT; v++) {
      const im = new THREE.InstancedMesh(geoOf(palmBuf, PJ.trunks[v][lv]), palmT, Math.max(1, pv.filter(x => x === v).length));
      im.count = 0; im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true; im.customDepthMaterial = palmTD;
      scene.add(im); palms.trunk[lv].push(im);
    }
    const g = geoOf(palmBuf, PJ.crown[lv]);
    const lift = new THREE.InstancedBufferAttribute(new Float32Array(Math.max(1, P.length)), 1);
    lift.setUsage(THREE.DynamicDrawUsage);
    g.setAttribute('aLift', lift);
    const im = new THREE.InstancedMesh(g, palmC, Math.max(1, P.length));
    im.count = 0; im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true; im.customDepthMaterial = palmCD;
    scene.add(im); palms.crown[lv] = im;
  }
  { palms.crown.near.geometry.computeBoundingBox(); const bb = palms.crown.near.geometry.boundingBox; palms.crownLo = bb.min.y - PJ.t0; palms.crownHi = bb.max.y - PJ.t0; }
  for (let i = 0; i < P.length; i++) plantsXZ.push([P[i][0], P[i][2], 0.42 * size(P[i][4])]);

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
  /* the trees where babylon7 planted them (its groups 'olive', 'cypress' and 'bush': since 8.80 a tamarisk, a poplar and the searsia
     bushes), each kind its own scans, near and far */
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
  const jarM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.86, metalness: 0 });
  scatter(json.plants.jar, [jarGeo(0), jarGeo(1)], jarM, 150, true);
  scatter(json.plants.pot, [jarGeo(1)], jarM, 150, true);
  for (const p of json.plants.cypress) plantsXZ.push([p[0], p[2], 0.6]);
  for (const p of json.plants.olive) plantsXZ.push([p[0], p[2], 0.3]);

  /* the river and the gate square's two basins (riverMaterial): its ripples made once, the far bank's outline mirrored in it */
  WU.tWav.value = waveTexture(ANISO);
  const wg = new THREE.PlaneGeometry(9000, 9000, 1, 1); wg.rotateX(-Math.PI / 2);
  water = new THREE.Mesh(wg, riverMaterial(false));
  water.position.set(0, 0, 0); water.receiveShadow = true; water.matrixAutoUpdate = false; water.updateMatrix();
  scene.add(water); waters.push(water);
  const poolMat = riverMaterial(true);
  for (const [x, y, z, w] of json.pools || []) {
    const pg = new THREE.PlaneGeometry(w, w, 1, 1); pg.rotateX(-Math.PI / 2);
    const pw = new THREE.Mesh(pg, poolMat);
    pw.position.set(x, y + 0.011, z); pw.receiveShadow = true; pw.matrixAutoUpdate = false; pw.updateMatrix();
    scene.add(pw); waters.push(pw);
  }
  if (bank) WU.tBank.value = bankProfile(bank, palms);

  /* sun or moon, one light with its shadows; the sky by Day, the dome by Night */
  sun = new THREE.DirectionalLight(0xffffff, 3);
  sun.castShadow = true;
  sun.shadow.mapSize.set(SHADOW, SHADOW);
  Object.assign(sun.shadow.camera, { left: -SHADOW_R, right: SHADOW_R, top: SHADOW_R, bottom: -SHADOW_R, near: 200, far: 1000 });
  sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.bias = -0.00025; sun.shadow.normalBias = 0.04; sun.shadow.radius = qn('shr', 2.5);
  scene.add(sun, sun.target);

  /* the two skies: by Day the photograph's, by Night the same clouds by moonlight over the dark dome (each drawn after the city, so the
     sky hidden by it costs nothing) */
  {
    const j = SKY.j, rad = Math.PI / 180, sn = j.sun_normal;
    nightSky = new THREE.Mesh(new THREE.SphereGeometry(3000, 48, 24), skyMaterial(true, LOOKS.night.sun, j.rot_night * rad, qn('nk', 0.06),
      new THREE.Vector3(0.80, 0.86, 1.0).multiplyScalar(2.6)));
    nightSky.frustumCulled = false; nightSky.renderOrder = 1;
    scene.add(nightSky);
    /* the light the night sky sheds on the city is worked out from the sky as it was before (uEnv), so the city by Night stays as it is */
    nightEnvMat = skyMaterial(true, LOOKS.night.sun, j.rot_night * rad, qn('nk', 0.06), new THREE.Vector3(0.80, 0.86, 1.0).multiplyScalar(2.6), true);
    if (SKY.stars && SKY.night) {
      stars = starField(SKY.stars, Math.min(SKY.night.stars | 0, Math.floor(SKY.stars.byteLength / 12)), LOOKS.night.sun, j.rot_night * rad);
      scene.add(stars);
    }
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
  { const lit = skyLight(skyDay, LOOKS.day); envDay = pmrem.fromEquirectangular(lit.tex).texture; LOOKS.day.envI = lit.envI; lit.tex.dispose();
    envGold = pmrem.fromEquirectangular(lit.gold).texture; lit.gold.dispose(); }
  const nsE = new THREE.Mesh(new THREE.SphereGeometry(50, 32, 16), nightEnvMat);
  const eN = envScene(nsE); eN.ground.material.color.setRGB(0.008, 0.009, 0.012);
  envNight = pmrem.fromScene(eN.s, 0, 0.1, 200).texture;
  pmrem.dispose();

  /* the lamps: each held by something (a pole, a bracket, three legs), its flame burning steady by Night with a soft glow round it, and
     the nearest few lighting the walls; by Day the same poles and brackets stand there, the pitch in their cups dark */
  LIGHTS = json.lights.map(l => ({ x: l[0], y: l[1], z: l[2], w: l[3], kind: l[4], type: l[5] ?? -1, ys: l[6] ?? l[1] - 2.5, nx: l[7] || 0, nz: l[8] || 0 }));
  const lb = lampBodies(LIGHTS);
  scene.add(lb.mesh);
  if (lb.tripods.length) { tripodsG = goldenTripods(lb.tripods, renderer); scene.add(tripodsG); }
  flamesM = flameMesh(lb.cards);
  scene.add(flamesM);
  /* each lamp's light where its flame burns, a third of the way up it */
  let fi = 0;
  for (const l of LIGHTS) {
    if (l.type < 0) { l.ly = l.y; continue; }
    const f = lb.flames[fi++]; l.ly = f[1] + f[4] * 0.33; l.fx = f[0]; l.fz = f[2];
    /* a torch on a wall: its light reckoned 0.9 m out from the flame, so the wall beside it is lit warm, not burnt white */
    if (l.type === 2 || l.type === 4) { l.fx += l.nx * 0.9; l.fz += l.nz * 0.9; }
    /* 8.77: a fire that stands free has its light reckoned a little over its flame, so the rim of the bowl or the ring of the basket the
       flame burns in, a hand's breadth from it, is lit orange and not burnt white */
    if (l.type === 0 || l.type === 1) l.ly += qn('lr', 0.55);
  }
  /* a soft glow in the night air round the small flames far off; none round a large fire (the owner's words on Phaistos's tripod:
     "remove the weird circle effect that is around the fire") */
  glows = new THREE.Group();
  [[0, 0.5], [1, 1.1]].forEach(([cls, size]) => {
    const fs = lb.flames.filter(f => f[5] === cls);
    if (!fs.length) return;
    const gp = new Float32Array(fs.length * 3);
    fs.forEach((f, i) => { gp[i * 3] = f[0]; gp[i * 3 + 1] = f[1] + f[4] * 0.3; gp[i * 3 + 2] = f[2]; });
    const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(gp, 3));
    const pts = new THREE.Points(gg, new THREE.PointsMaterial({ map: glowTexture(), size, sizeAttenuation: true, transparent: true,
      depthWrite: false, blending: THREE.AdditiveBlending, color: new THREE.Color(1.0, 0.86, 0.66), opacity: 0.32, fog: true }));
    pts.frustumCulled = false; pts.renderOrder = 5;
    glows.add(pts);
  });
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
    progress(0.56 + 0.3 * (i + 1) / chunks.length, say('paving', 'Paving the streets'));
    if (i % 3 === 2) await nextFrame();
  }

  /* where the walk begins */
  W.pos.set(CFG.start.x, 0, CFG.start.z);
  W.pos.y = groundAt(W.pos.x, 60, W.pos.z, 90) ?? 3.5;
  W.eyeY = W.pos.y + CFG.eye;
  W.yaw = W.tYaw = CFG.start.yaw; W.pitch = W.tPitch = CFG.start.pitch;

  progress(0.9, say('lighting', 'Lighting the city'));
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
  /* 8.62: if any of the city's materials could not be made on this device, its picture is shown, never a city with parts missing */
  try { if ((renderer.info.programs || []).some(pr => pr && pr.diagnostics && pr.diagnostics.runnable === false)) return useStill('none'); } catch (e) { /* no record */ }
  makeComposer();
  scene.fog.color.copy(composer ? LOOKS[look].fogLin : LOOKS[look].fog);
  progress(1, say('ready', 'Ready'));
  mode = 'live';
  renderer.shadowMap.needsUpdate = true;
  render();
  veil.classList.add('gone');
  showHint();
  wake();
  placePeople();
}

/* ---------------------------------------------------------------- Day and Night */
function applyLook(l, quiet) {
  const L = LOOKS[l];
  if (people) people.look(l);
  nightSky.visible = l === 'night'; daySky.visible = l === 'day';
  if (stars) stars.visible = l === 'night';
  scene.environment = l === 'day' ? envDay : envNight;
  scene.environmentIntensity = L.envI;
  scene.background = null;
  daySky.material.uniforms.uK.value = LOOKS.day.skyK;
  for (const w of waters) { w.material.envMap = l === 'day' ? envSky : envNight; w.material.envMapIntensity = l === 'day' ? LOOKS.day.skyK : L.envI; w.material.needsUpdate = true; }
  riverLook(l);
  renderer.setClearColor(L.clear);
  sun.color.copy(L.col); sun.intensity = L.sunI;
  scene.fog.color.copy(composer ? L.fogLin : L.fog); scene.fog.density = L.fogD;
  renderer.toneMappingExposure = L.exposure + (l === 'night' ? 64 : 0);      /* the curve reads the 64 as night (CustomToneMapping) */
  U.uNight.value = L.night;
  U.uAmb.value = l === 'day' ? qn('da', 0.55) : 0.004;
  /* what the sunlit walls throw back into the shade (warm by Day); by Night the moon's is too faint to count */
  if (l === 'day') U.uBounce.value.setRGB(1.0, 0.80, 0.58).multiplyScalar(qn('dbn', 0.85)); else U.uBounce.value.setRGB(0.004, 0.005, 0.008);
  if (l === 'day') U.uFill.value.setRGB(1.0, 0.86, 0.70).multiplyScalar(qn('fill', 0.55)); else U.uFill.value.setRGB(0.002, 0.0025, 0.004);
  glows.visible = l === 'night'; flamesM.visible = true;
  if (tripodsG) tripodsG.userData.look(l);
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
let palmAt = new THREE.Vector3(1e9, 0, 0), palmYaw = 0, scatterAt = new THREE.Vector3(1e9, 0, 0);
function placePalms(force) {
  /* every palm near at hand in its full leaf, those across the square in a little over half of it, the far ones in one leaflet of
     seven, each made wider; looked at again every few steps, or when the view turns. The far ones out of sight (behind, or well to
     the side) are left out: their shadows never reach the ground in view, and they are most of the palms */
  const turned = Math.abs(Math.atan2(Math.sin(W.yaw - palmYaw), Math.cos(W.yaw - palmYaw))) > 0.18;
  if (!force && !turned && palmAt.distanceToSquared(W.pos) < 4 * 4) return;
  palmAt.copy(W.pos); palmYaw = W.yaw;
  const near2 = (weak ? 20 : 30) ** 2, mid2 = (weak ? 60 : 90) ** 2;
  const vx = -Math.sin(W.yaw), vz = -Math.cos(W.yaw);
  const half = Math.atan(Math.tan(THREE.MathUtils.degToRad(Math.max(W.fov, CFG.fovMax || W.fov)) / 2) * Math.max(1, camera.aspect)) + 0.35;
  const cosMax = Math.cos(Math.min(Math.PI, half));
  const nt = { near: palms.lift.map(() => 0), mid: palms.lift.map(() => 0), far: palms.lift.map(() => 0) }, nc = { near: 0, mid: 0, far: 0 };
  for (let i = 0; i < palms.P.length; i++) {
    const p = palms.P[i], dx = p[0] - W.pos.x, dz = p[2] - W.pos.z, d2 = dx * dx + dz * dz;
    const lv = d2 < near2 ? 'near' : d2 < mid2 ? 'mid' : 'far';
    if (lv === 'far' && (dx * vx + dz * vz) < cosMax * Math.sqrt(d2)) continue;
    const v = palms.pv[i], c = palms.crown[lv];
    palms.trunk[lv][v].setMatrixAt(nt[lv][v]++, palms.pm[i]);
    c.setMatrixAt(nc[lv], palms.pm[i]); c.geometry.attributes.aLift.array[nc[lv]++] = palms.lift[v];
  }
  for (const lv of ['near', 'mid', 'far']) {
    palms.trunk[lv].forEach((im, v) => { im.count = nt[lv][v]; im.instanceMatrix.needsUpdate = true; });
    const c = palms.crown[lv];
    c.count = nc[lv]; c.instanceMatrix.needsUpdate = true; c.geometry.attributes.aLift.needsUpdate = true;
  }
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
    const lx = l.fx ?? l.x, lz = l.fz ?? l.z;
    const moved = p.position.distanceToSquared(new THREE.Vector3(lx, l.ly, lz)) > 0.01;
    if (moved) { p.intensity = 0; p.position.set(lx, l.ly, lz); }
    p.color.setRGB(1.0, l.kind === 'lamp' ? 0.62 : 0.52, l.kind === 'lamp' ? 0.30 : 0.18);
    /* 8.75: a pitch torch's light on a wall a metre off is several times the moon's on the street, not fifty times: at the old
       strength (42) every torch burnt a white disc into the wall beside it */
    /* 8.77: at 8.75's strength the fires that stand free lit nothing round them: the flame burnt and the walk under it stayed the moon's
       grey. The bowls on their posts along the river walk, with no wall within a few metres, now light the walk round them warm; the
       baskets on the posts of the Processional Way, which stand close to its walls, a little less, so the wall beside each is lit warm
       and not burnt pale. The torches on the walls keep 8.75's strength, their light reckoned 0.9 m out from the wall */
    const onWall = l.type === 2 || l.type === 4;
    p.distance = l.kind === 'brazier' ? qn('ld2', 26) : onWall ? qn('ld1', 16) : l.type === 0 ? qn('ld0', 22) : qn('ld3', 18);
    p.userData.target = l.kind === 'brazier' ? qn('lb', 20) : l.kind === 'inside' ? qn('li', 10) : l.kind === 'lamp' ? qn('ll', 3)
      : onWall ? qn('lt', 9) : l.type === 0 ? qn('lt0', 40) : qn('lt1', 14);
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
  if (people) people.update(dt, W.pos);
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
  if (stars) { stars.position.copy(camera.position); stars.material.uniforms.uPx.value = renderer.getPixelRatio(); }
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
  b.querySelector('b').textContent = say('p_' + p.sign, p.name); b.querySelector('small').textContent = say('p_' + p.sign + '_line', p.line);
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
  waterTick(U.uTime.value * U.uSway.value);
  UCT.value = clockFix ?? (reduce ? T0 : T0 + performance.now() / 1000);   /* the clouds keep still for those who ask for less motion */
  for (const p of pool) { const t = p.userData.target || 0; p.intensity += (t - p.intensity) * 0.12; }
  if (people && !weak && people.folk.length) {
    const t = performance.now();
    if (t - peopleShadeAt > 66 && people.near(W.pos, 70)) { renderer.shadowMap.needsUpdate = true; peopleShadeAt = t; }
  }
  if (composer) composer.render(); else renderer.render(scene, camera);
  if (NOPURPLE) noPurplePass();
}
/* the canvas and the passes after it, at the canvas's own size in device pixels */
function sizeAll() {
  renderer.setSize(innerWidth, innerHeight, false);
  if (composer) { composer.setPixelRatio(renderer.getPixelRatio()); composer.setSize(innerWidth, innerHeight); }
}
/* the passes: the frame drawn into a target of its own (its edges smoothed by four samples, its depth kept), the shade where things
   meet laid over it, then the city's own curve and colour (OutputPass reads the renderer's tone mapping, the CustomToneMapping above) */
let composer = null, aoPass = null;
function makeComposer() {
  if (!AO_ON) return;
  try {
    const w = Math.max(1, Math.floor(innerWidth * renderer.getPixelRatio())), h = Math.max(1, Math.floor(innerHeight * renderer.getPixelRatio()));
    const c = new EffectComposer(renderer, new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType }));
    c.setPixelRatio(renderer.getPixelRatio()); c.setSize(innerWidth, innerHeight);
    const ao = new N8AOPass(scene, camera, w, h);
    ao.beautyRenderTarget.samples = Math.min(4, renderer.capabilities.maxSamples || 4);
    ao.configuration.gammaCorrection = false;
    ao.configuration.halfRes = true;
    ao.setQualityMode(qn('aoq', 0) ? 'High' : 'Medium');
    ao.configuration.aoRadius = qn('aor', 2.4);
    ao.configuration.distanceFalloff = qn('aof', 0.8);
    ao.configuration.intensity = qn('aoi', 3.0);
    ao.configuration.screenSpaceRadius = false;
    c.addPass(ao);
    c.addPass(new OutputPass());
    composer = c; aoPass = ao;
  } catch (e) { console.warn('urbs: no shade pass', e); composer = null; aoPass = null; }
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
      if (avg > target * 1.55 && dpr > DPR_MIN) { dpr = Math.max(DPR_MIN, dpr - 0.12); renderer.setPixelRatio(dpr); sizeAll(); }
      else if (avg < target * 1.08 && dpr < DPR_MAX) { dpr = Math.min(DPR_MAX, dpr + 0.06); renderer.setPixelRatio(dpr); sizeAll(); }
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
  sizeAll();
  if (camera) { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
  if (mode === 'live') { render(); wake(); }
});

/* for checks: where the walker stands, and a way to stand elsewhere (the places menu uses it too) */
window.__urbs = {
  state: () => ({ mode, look, x: W.pos.x, y: W.pos.y, z: W.pos.z, yaw: W.yaw, pitch: W.pitch, fov: W.fov, dpr, ao: !!composer }),
  go(p) {
    W.pos.set(p.x, 0, p.z);
    W.pos.y = groundAt(p.x, 120, p.z, 140) ?? 3.5;
    W.eyeY = W.pos.y + CFG.eye;
    W.yaw = W.tYaw = p.yaw || 0; W.pitch = W.tPitch = p.pitch || 0;
    if (p.fov) W.fov = W.tFov = Math.min(CFG.fovMax, Math.max(CFG.fovMin, p.fov));   // checks only: a narrower view for close pictures
    W.vel.set(0, 0, 0); goal = null;
    placeShadow(); placeScatter(true); pickLamps(true); update(0); render(); wake();
    return this.state();
  },
  places: PLACES,
  ground: (x, z) => groundAt(x, 120, z, 140),
  look: setLook,
  clock(t) { clockFix = t; if (mode === 'live') render(); },
  /* for checks: townspeople added, held still at their own times, and the frame drawn again */
  people: { add: p => people.add(p).then(() => { render(); return people.folk.length; }), hold: on => { people.hold(on); render(); },
            step: dt => { people.step(dt); render(); }, clear: () => people.clear(), count: () => people.folk.length,
            /* for checks: one person's garment as drawn (its shapes and its skeleton applied), its points in the city's metres */
            shape(i, name) {
              const f = people.folk[i]; if (!f) return null;
              let m = null; f.o.updateMatrixWorld(true);
              f.o.traverse(o => { if (!m && o.isMesh && (o.name === name || (o.material && o.material.name === name))) m = o; });
              if (!m) return null;
              const g = m.geometry, n = g.attributes.position.count, v = new THREE.Vector3(), pos = new Array(n * 3);
              for (let k = 0; k < n; k++) { m.getVertexPosition(k, v); v.applyMatrix4(m.matrixWorld); pos[k * 3] = v.x; pos[k * 3 + 1] = v.y; pos[k * 3 + 2] = v.z; }
              /* and the normal the shader starts from (before the skeleton turns it): the rest normal plus each shape's change, weighted */
              const nrm = new Array(n * 3), MN = g.morphAttributes.normal || [], inf = m.morphTargetInfluences || [], u = new THREE.Vector3();
              for (let k = 0; k < n; k++) {
                v.fromBufferAttribute(g.attributes.normal, k);
                for (let j = 0; j < MN.length; j++) if (inf[j]) v.addScaledVector(u.fromBufferAttribute(MN[j], k), inf[j]);
                v.normalize(); nrm[k * 3] = v.x; nrm[k * 3 + 1] = v.y; nrm[k * 3 + 2] = v.z;
              }
              return { n, pos, nrm, index: g.index ? Array.from(g.index.array) : null, infl: m.morphTargetInfluences ? Array.from(m.morphTargetInfluences) : null,
                       names: Object.keys(m.morphTargetDictionary || {}), mat: m.material.name, side: m.material.side, vc: !!m.material.vertexColors,
                       normals: !!(g.morphAttributes.normal && g.morphAttributes.normal.length), relative: g.morphTargetsRelative };
            } },
  draw: () => render(),
  /* for checks: the nearest wall or floor along a ray from o in the direction d (distance, point and the face's normal) */
  ray(o, d, far) {
    const r = new THREE.Raycaster(new THREE.Vector3(...o), new THREE.Vector3(...d).normalize(), 0, far || 30); r.firstHitOnly = true;
    const hits = r.intersectObjects(chunksAt(o[0], o[2], far || 30), false).sort((a, b) => a.distance - b.distance);
    if (!hits.length) return null;
    const h = hits[0], n = h.face ? h.face.normal.clone().transformDirection(h.object.matrixWorld) : null;
    return { d: h.distance, p: h.point.toArray(), n: n && n.toArray() };
  },
};

build().catch(e => { console.warn('urbs: live start failed', e); useStill('none'); });
