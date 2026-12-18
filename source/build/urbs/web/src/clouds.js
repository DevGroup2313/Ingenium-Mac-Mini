/* Clouds that look like clouds: one layer of fair-weather cumulus a mile and more up, drawn per pixel of the sky.
   Their shapes come from a small tileable noise made once at start (cloudNoise): smooth gradient noise for the large masses, cellular
   noise turned inside out for the round billows a cumulus is made of. In the sky (CLOUD_GLSL) the masses are cut out at a coverage
   with a crisp edge, the edges eaten by the billows, and lit from the sun: the side toward the sun bright and warm, the far side and the
   thick base grey-blue, the thin edges near the sun silvered, the far ones fading into the haze of the horizon. They drift with the wind
   and change their shape slowly as they go. The same code serves Babylon (Urbs) and the Quiet Screen. */

/* the noise, N x N, tileable: R the masses (gradient noise over cellular), G the billows (cellular, inside out), B and A two smooth
   noises that bend the masses as they drift. Made in about 50 ms; mip-mapped so the far clouds never sparkle */
export function cloudNoise(N = 256, seed = 20261218) {
  let s = seed >>> 0;
  const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t ^= t + Math.imul(t ^ (t >>> 7), 61 | t); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  function grad(P) {
    const g = new Float32Array(P * P * 2);
    for (let i = 0; i < P * P; i++) { const a = rnd() * 6.283185; g[2 * i] = Math.cos(a); g[2 * i + 1] = Math.sin(a); }
    const out = new Float32Array(N * N);
    for (let y = 0; y < N; y++) {
      const fy = y / N * P, iy = Math.floor(fy), ty = fy - iy, v = ty * ty * ty * (ty * (ty * 6 - 15) + 10);
      for (let x = 0; x < N; x++) {
        const fx = x / N * P, ix = Math.floor(fx), tx = fx - ix, u = tx * tx * tx * (tx * (tx * 6 - 15) + 10);
        const k = (cx, cy) => (((cy % P) * P) + (cx % P)) * 2;
        const a = k(ix, iy), b = k(ix + 1, iy), c = k(ix, iy + 1), d = k(ix + 1, iy + 1);
        const n00 = g[a] * tx + g[a + 1] * ty, n10 = g[b] * (tx - 1) + g[b + 1] * ty;
        const n01 = g[c] * tx + g[c + 1] * (ty - 1), n11 = g[d] * (tx - 1) + g[d + 1] * (ty - 1);
        const x0 = n00 + (n10 - n00) * u, x1 = n01 + (n11 - n01) * u;
        out[y * N + x] = x0 + (x1 - x0) * v;
      }
    }
    return out;
  }
  function cell(P, k = 9.0) {
    /* the distance to the nearest point of a jittered grid, taken as a smooth minimum, so the round heads meet in soft valleys and
       their light never shows the cells' straight edges */
    const pt = new Float32Array(P * P * 2);
    for (let i = 0; i < pt.length; i++) pt[i] = 0.15 + 0.7 * rnd();
    const out = new Float32Array(N * N);
    for (let y = 0; y < N; y++) {
      const fy = y / N * P, iy = Math.floor(fy);
      for (let x = 0; x < N; x++) {
        const fx = x / N * P, ix = Math.floor(fx); let sum = 0;
        for (let oy = -2; oy <= 2; oy++) for (let ox = -2; ox <= 2; ox++) {
          const cx = ix + ox, cy = iy + oy, kk = ((((cy % P) + P) % P) * P + (((cx % P) + P) % P)) * 2;
          const dx = cx + pt[kk] - fx, dy = cy + pt[kk + 1] - fy;
          sum += Math.exp(-k * Math.sqrt(dx * dx + dy * dy));
        }
        out[y * N + x] = Math.max(0, Math.min(1, -Math.log(sum) / k));
      }
    }
    return out;
  }
  const p4 = grad(4), p8 = grad(8), p16 = grad(16), w4 = cell(4), w8 = cell(8), w16 = cell(16), q1 = grad(4), q2 = grad(4);
  const b = v => Math.max(0, Math.min(255, Math.round(v * 255)));
  const dome = d => Math.pow(Math.max(0, 1 - (d / 0.58) * (d / 0.58)), 1.2);   /* a round head, not a cone, with no hard rim */
  const R = new Float32Array(N * N), G = new Float32Array(N * N);
  for (let i = 0; i < N * N; i++) {
    const pf = p4[i] * 0.55 + p8[i] * 0.28 + p16[i] * 0.17;
    R[i] = pf * 1.6 + dome(w4[i]) * 0.45 + dome(w8[i]) * 0.2;
    G[i] = dome(w8[i]) * 0.62 + dome(w16[i]) * 0.38;
  }
  /* each stretched to its whole range (from its 1st to its 99th hundredth), so a coverage means the same share of sky everywhere */
  const stretch = a => { const s2 = Float32Array.from(a).sort(), lo = s2[Math.floor(a.length * 0.01)], hi = s2[Math.floor(a.length * 0.99)];
    for (let i = 0; i < a.length; i++) a[i] = (a[i] - lo) / (hi - lo); };
  stretch(R); stretch(G);
  /* read twice as fine by a cubic B-spline: the clouds' light is worked from slopes of this noise, and the slopes of a plainly read
     coarse texture bend at each texel, which showed as flat facets on the near clouds */
  const M = 2 * N, data = new Uint8Array(M * M * 4);
  const bs = t => { const t2 = t * t, t3 = t2 * t; return [(1 - 3 * t + 3 * t2 - t3) / 6, (4 - 6 * t2 + 3 * t3) / 6, (1 + 3 * t + 3 * t2 - 3 * t3) / 6, t3 / 6]; };
  const at = (a, x, y) => a[(((y % N) + N) % N) * N + (((x % N) + N) % N)];
  for (let y = 0; y < M; y++) {
    const sy = y / 2 - 0.25, iy = Math.floor(sy), wy = bs(sy - iy), fy = sy - iy;
    for (let x = 0; x < M; x++) {
      const sx = x / 2 - 0.25, ix = Math.floor(sx), wx = bs(sx - ix), fx = sx - ix;
      let r = 0, g = 0;
      for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) {
        const w2 = wx[i] * wy[j]; r += w2 * at(R, ix - 1 + i, iy - 1 + j); g += w2 * at(G, ix - 1 + i, iy - 1 + j);
      }
      const o = 4 * (y * M + x);
      data[o] = b(r); data[o + 1] = b(g);
      const l = (a) => (at(a, ix, iy) * (1 - fx) + at(a, ix + 1, iy) * fx) * (1 - fy) + (at(a, ix, iy + 1) * (1 - fx) + at(a, ix + 1, iy + 1) * fx) * fy;
      data[o + 2] = b(l(q1) * 0.9 + 0.5); data[o + 3] = b(l(q2) * 0.9 + 0.5);
    }
  }
  return { data, size: M };

}

/* the sky's clouds. clouds(dir, sun, ...) returns rgb (the cloud's own light) and a (how much of the sky behind it it hides).
   dir: the eye's ray, y up; sun: toward the sun (or the moon); sunCol: its light as it reaches the clouds; amb: the sky's light on them
   from above; hz: the horizon's colour (the haze they fade into); t: seconds; cov: 0.40 (a few) to 0.62 (many); wind: metres a second */
export const CLOUD_GLSL = /* glsl */`
uniform sampler2D tCl;
#ifndef CL_FW
#define CL_FW(x) fwidth(x)
#endif
vec2 clMass(vec2 q, vec2 qd) {
  float base = texture2D(tCl, q).r;
  float det = texture2D(tCl, qd).g;
  float e = (1.0 - det) * 0.34;                                /* the billows eat the edges: the outline a row of round heads */
  return vec2((base - e) / (1.0 - e), det);
}
vec4 clouds(vec3 dir, vec3 sun, vec3 sunCol, vec3 amb, vec3 hz, float t, float cov, vec2 wind) {
  if (dir.y < 0.015) return vec4(0.0);
  float H = 1900.0, tile = 12500.0;
  float dist = H / (dir.y + 0.035 * (1.0 - dir.y));          /* a little earth curve: the layer sinks to the horizon, not along it */
  vec2 P = (dir.xz * dist + wind * t) / tile;
  vec2 w = texture2D(tCl, P * 0.31 + vec2(0.0021, 0.0013) * t).ba - 0.5;
  vec2 q = P + w * 0.18;
  vec2 qd = q * 2.4 + vec2(0.0037, -0.0011) * t;               /* the billows drift a little across the mass: it boils slowly */
  vec2 md = clMass(q, qd);
  float m = md.x;
  /* the fine fraying of the edges, where the cloud is thin */
  /* small heads over the whole cloud, more of them eating its thin edges: the cauliflower of a cumulus */
  float edge = 1.0 - smoothstep(cov, cov + 0.22, m);
#ifndef CL_LITE
  vec2 qf = qd * 3.1 + vec2(-0.006, 0.004) * t;
  float fr = texture2D(tCl, qf).g;
  m -= (1.0 - fr) * (0.05 + 0.11 * edge);
#endif
  float soft = 0.02 + CL_FW(m) * 1.3;
  float d = smoothstep(cov, cov + soft, m);
  if (d < 0.002) return vec4(0.0);
  float core = smoothstep(cov, cov + 0.32, m);               /* how thick the cloud is here: its edges thin, its heart deep */
  /* the sun's light. Near: the cloud's own slope toward the sun (its sunward heads bright, its far sides grey). Far: how much cloud
     lies between here and the sun across the layer */
  vec2 sd = sun.xz / max(length(sun.xz), 1e-4);
  float lift = clamp(sun.y, 0.10, 1.0);
  vec2 o = sd * 0.0035 / lift;
  float m1 = clMass(q + o, qd + o * 2.4).x;
  float rim = clamp(0.5 + (m - m1) * 6.0, 0.0, 1.0);
#ifndef CL_LITE
  float small = clamp(0.5 + (fr - texture2D(tCl, qf + sd * 0.016).g) * 3.0, 0.0, 1.0);   /* each small head lit on its sunward side */
#else
  float small = 0.5;
#endif
  float o1 = smoothstep(cov, cov + 0.25, texture2D(tCl, q + sd * 0.012 / lift).r);
#ifdef CL_LITE
  float o2 = o1;                                                /* a lighter sky for small devices: one look toward the sun, not two */
#else
  float o2 = smoothstep(cov, cov + 0.25, texture2D(tCl, q + sd * 0.032 / lift).r);
#endif
  float lit = exp(-(o1 * 0.55 + o2 * 0.45) * 1.8) * mix(0.24, 1.40, rim) * mix(0.74, 1.10, md.y) * mix(0.72, 1.22, small);
  float c = max(dot(dir, sun), 0.0);
  vec3 col = sunCol * lit * (1.15 + 3.0 * pow(c, 8.0) * (1.0 - core));   /* the thin parts toward the sun shine: the silver lining */
  col += amb * mix(1.05, 0.58, core) * mix(0.86, 1.06, md.y);   /* the sky's light: full on the thin parts, less in a thick base */
  /* overhead, one sees the clouds' undersides: grey, warmed a little by the land below, only their thin edges lit */
  float under = smoothstep(0.30, 0.92, dir.y) * core;
  col = mix(col, amb * 0.70 + sunCol * 0.12 * lit + vec3(0.075, 0.062, 0.048), under * 0.72);
  float haze = 1.0 - exp(-dist / 24000.0);
  col = mix(col, hz, haze * 0.8);
  float a = d * (0.90 + 0.10 * core) * smoothstep(0.015, 0.14, dir.y) * (1.0 - haze * 0.5);
  return vec4(col, a);
}`;

/* 3.0 (18 December 2026): the clouds as bodies of air and water, not shapes on a sheet. A cloud is a volume walked through by the eye's
   ray. Where it may stand comes from the mass map (tCv, the same noise as tCl read plainly, without mip-maps, as the steps of the walk
   are not in step from one pixel to the next): a small mass makes a low puff, a great one a tower, its sides drawing in as it rises,
   over a flat base a little under a mile up. Its billows are true round heads in three dimensions, from a small noise read so that one
   look gives a value in space (cloudVol3: the second channel is the first moved on by one layer); they ride with the wind and well up
   slowly as they go. At each step the sun's light is looked for twice toward the sun: close by (so that each head is lit on its sunward
   side and its crevices fall into shade) and farther in (the shade of the whole tower), and is scattered toward the eye forward most of
   all (the silver lining toward the sun) and again, more softly, as light bounces about inside. The base takes the sky's light dimmed
   and the land's light from below. Far clouds fade into the haze. */
export function cloudVol3(seed = 761213) {
  let s = seed >>> 0;
  const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t ^= t + Math.imul(t ^ (t >>> 7), 61 | t); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const N = 256, a = new Uint8Array(N * N), b = new Uint8Array(N * N), data = new Uint8Array(N * N * 4);
  for (let i = 0; i < N * N; i++) { a[i] = Math.floor(rnd() * 256); b[i] = Math.floor(rnd() * 256); }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const o = 4 * (y * N + x), k = ((y + 17) & 255) * N + ((x + 37) & 255);
    data[o] = a[y * N + x]; data[o + 1] = a[k]; data[o + 2] = b[y * N + x]; data[o + 3] = b[k];
  }
  return { data, size: N };
}
export const CLOUD3_GLSL = /* glsl */`
uniform sampler2D tCv, tV;
#ifdef CL_LITE
#define CV_N 110
#define CV_DET 0.5
#else
#define CV_N 160
#define CV_DET 1.0
#endif
float cvT, cvCov; vec2 cvW, cvD;
const float CV_B = 2000.0, CV_H = 1500.0, CV_L = 12000.0;   /* over dry land the clouds form high: their bases near 2 km */
float cvN(vec3 x) {
  vec3 p = floor(x), f = fract(x);
  f = f * f * (3.0 - 2.0 * f);
  p = mod(p, 256.0);
  vec2 uv = p.xy + vec2(37.0, 17.0) * p.z + f.xy;
  vec2 rg = texture2D(tV, (uv + 0.5) / 256.0).rg;
  return mix(rg.x, rg.y, f.z);
}
/* the cloud at p (metres; the eye at 0): its density, 0 to 1. det: how much of the finer billows to read (1 near, 0 far, never in
   steps, so that no line shows where the detail ends); gap: how far, in mass, the point is from any cloud (the walk strides there);
   m: the mass here (how tall the cloud stands over this spot) */
float cvMap(vec3 p, float det, out float gap, out float m) {
  gap = 1.0;
  vec2 q = (p.xz + cvD) / CV_L + cvW;
  vec4 mm = texture2D(tCv, q);
  m = mm.r;
  float h = (p.y - CV_B - (mm.a - 0.5) * 260.0) / CV_H;            /* the bases not all at one height: a little higher or lower */
  if (h < 0.0 || h > 1.0) return 0.0;
  float s = (m - (cvCov + (1.0 - cvCov) * 0.95 * h * h)) / 0.22;   /* a dome: the sides straight at first, drawn in toward the top */
  gap = -s;
  if (s < -0.75) return 0.0;
  if (det <= 0.0) return clamp(s * 3.0, 0.0, 1.0) * smoothstep(0.0, 0.025, h);
  vec3 r = (p + vec3(cvD.x, -cvT * 0.35, cvD.y)) / 430.0;
  float n = cvN(r) * 0.52 + cvN(r * 2.03 + 17.1) * 0.26;
  float w3 = clamp(det * 2.0, 0.0, 1.0), w4 = clamp(det * 2.0 - 1.0, 0.0, 1.0);
  n += w3 > 0.0 ? mix(0.065, cvN(r * 4.07 + 41.7) * 0.13, w3) : 0.065;
  n += w4 > 0.0 ? mix(0.0325, cvN(r * 8.11 + 73.3) * 0.065, w4) : 0.0325;
  float fb = smoothstep(0.0, 0.025, h - (n - 0.5) * 0.05);        /* the base flat, but not as a board: it sags and lifts a little */
  return clamp((s + (n - 0.5) * 2.3) * 6.0, 0.0, 1.0) * fb;
}
float cvHG(float mu, float g) { float g2 = g * g; return (1.0 - g2) / pow(1.0 + g2 - 2.0 * g * mu, 1.5); }
float cvPh(float mu, float k) { return mix(cvHG(mu, 0.62 * k), cvHG(mu, -0.18 * k), 0.30); }
vec4 clouds3(vec3 dir, vec3 sun, vec3 sunCol, vec3 amb, vec3 hz, vec3 gnd, float t, float cov, vec2 wind) {
  if (dir.y < 0.01) return vec4(0.0);
  cvT = t; cvCov = cov; cvD = wind * t;
  float t0 = CV_B / dir.y;
  if (t0 > 60000.0) return vec4(0.0);
  float t1 = min((CV_B + CV_H) / dir.y, 75000.0);
  cvW = (texture2D(tCv, (dir.xz * t0 + cvD) / CV_L * 0.31 + vec2(0.0021, 0.0013) * t).ba - 0.5) * 0.18;
  float j = fract(0.5 + dot(gl_FragCoord.xy, vec2(0.7548776662, 0.5698402910)));   /* where in its first step each pixel starts */
  float mu = dot(dir, sun);
  float ph0 = cvPh(mu, 1.0), ph1 = cvPh(mu, 0.5);
  float T = 1.0, dW = 0.0, wW = 0.0, g, g1, m, m1, fine = 0.0, inC = 0.0, fs = 0.0, dtp = 0.0;
  vec3 S = vec3(0.0);
  const float SG = 0.08;                                            /* the cloud's thickness to light, per metre */
  float tt = t0 + j * max(25.0, t0 * 0.016);
  for (int i = 0; i < CV_N; i++) {
    if (tt > t1 || T < 0.02) break;
    vec3 p = dir * tt;
    float det = min(1.0 - smoothstep(2500.0, 24000.0, tt), CV_DET);   /* a small device reads the finest billows nowhere */
    float din = max(8.0, tt * 0.0018) * (2.0 - CV_DET);
    float d = cvMap(p, det, g, m);
    if (d > 0.002 && fine < 0.5) {
      /* the first touch of a cloud: where its face begins is found by halving the last step four times, and the walk goes in from
         there in short steps (else the light of each pixel would depend on how deep its first step fell, which shows as a grain) */
      float a0 = max(tt - dtp, t0), b0 = tt;
      for (int k = 0; k < 4; k++) {
        float c0 = 0.5 * (a0 + b0);
        if (cvMap(dir * c0, det, g1, m1) > 0.002) b0 = c0; else a0 = c0;
      }
      fine = 1.0; inC = 0.0; fs = 0.0; tt = a0 + din * j;
      continue;
    }
    if (fine > 0.5) {                                                 /* out of it again: the next touch is found the same way */
      if (d > 0.002) inC = 1.0; else if (inC > 0.5 || fs > 5.0) fine = 0.0;
      fs += 1.0;
    }
    float dt = fine > 0.5 ? din : (g < 0.8 ? max(14.0, tt * 0.006) : max(25.0, tt * 0.016));   /* near any cloud, short steps: its thin edges are not missed */
    if (d > 0.002) {
      float d1 = cvMap(p + sun * 40.0, det * 0.5, g1, m1);
#ifdef CL_LITE
      float d3 = cvMap(p + sun * 420.0, 0.0, g1, m1), d2 = d3;        /* one look into the tower, not two */
#else
      float d2 = cvMap(p + sun * 200.0, 0.0, g1, m1);
      float d3 = cvMap(p + sun * 600.0, 0.0, g1, m1);
#endif
      float tau = SG * (d * 12.0 + d1 * 80.0 + d2 * 250.0 + d3 * 450.0);
      /* the sun's light: straight through (forward most of all), once more scattered, and the light that has wandered through the
         whole cloud and comes out on its far side, never as dark as a hard shadow: what makes a cloud white all over and grey in its
         shade, not black */
      float sl = ph0 * exp(-tau) + 0.35 * ph1 * exp(-tau * 0.25) + 0.85 / (1.0 + 0.10 * tau);
      /* the thin edges hold little light of their own when the sun is behind the eye (only toward the sun do they shine): without
         this every cloud would wear a bright outline */
      sl *= mix(1.0, 1.0 - exp(-SG * (d + d1) * 55.0), clamp(0.5 - 0.5 * mu, 0.0, 1.0));
      float h = clamp((p.y - CV_B) / CV_H, 0.0, 1.0);
      /* the sky's light comes down through the cloud over this point: less of it the taller the cloud stands here */
      float above = max(sqrt(max(m - cvCov, 0.0) / ((1.0 - cvCov) * 0.95)) - h, 0.0) * CV_H;
      vec3 Li = mix(sunCol, vec3(dot(sunCol, vec3(0.2126, 0.7152, 0.0722))), 0.25) * sl + amb * mix(0.38, 1.0, exp(-above / 420.0)) * (0.55 + 0.45 * h) + gnd * (1.0 - h) * 0.16;
      float tr = exp(-d * SG * dt);
      S += T * Li * (1.0 - tr);
      dW += T * (1.0 - tr) * tt; wW += T * (1.0 - tr);
      T *= tr;
    } else if (g > 0.85) dt *= 2.5;                                 /* far from any cloud: stride */
    tt += dt; dtp = dt;
  }
  float al = 1.0 - T;
  if (al < 0.002) return vec4(0.0);
  vec3 col = S / al;
  float dist = dW / max(wW, 1e-5);
  float haze = 1.0 - exp(-dist / 26000.0);
  col = mix(col, hz, haze * 0.85);
  al *= (1.0 - haze * 0.55) * smoothstep(0.01, 0.06, dir.y);
  return vec4(col, al);
}`;
