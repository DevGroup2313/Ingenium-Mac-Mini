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
uniform vec3 uSun, uSunC; uniform float uRot, uT, uK; uniform vec4 uDrift; uniform vec2 uWind;
varying vec3 vDir;
#define BASE 2000.0
#define TAU 6.28318531
#define PI 3.14159265
float sh12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float svn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(sh12(i), sh12(i + vec2(1, 0)), f.x), mix(sh12(i + vec2(0, 1)), sh12(i + vec2(1, 1)), f.x), f.y); }
/* the angle between two directions, exact near the sun */
float angTo(vec3 a, vec3 b) { return 2.0 * asin(clamp(length(a - b) * 0.5, 0.0, 1.0)); }
/* the three tables: 0 the steep glow round the sun (to 14 degrees), 1 the glare over clouds there, 2 the clouds' brightness by angle (to 180) */
vec3 tabAt(float row, float u) { return texture(tTab, vec2(clamp(u, 0.0, 1.0) * 0.99609375 + 0.001953125, (row + 0.5) / 3.0)).rgb; }
/* where a direction looks in the photograph: its bearing turned by uRot, its height (row 0 the zenith) */
vec2 photoUV(vec3 d) { return vec2(fract((atan(d.x, -d.z) - uRot) / TAU), asin(clamp(d.y, 0.0, 1.0)) / (0.25 * TAU)); }
void skyClouds(vec3 d, out float aOut, out vec3 cOut) {
  aOut = 0.0; cOut = vec3(0.0);
  /* the steps between pixels, taken from the sky as it stands (the same for both samples, and free of the seam at north) */
  vec2 uv0 = photoUV(d), gx = dFdx(uv0), gy = dFdy(uv0);
  gx.x -= floor(gx.x + 0.5); gy.x -= floor(gy.x + 0.5);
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
    /* thinning from the edges as it goes, building from the core as it comes */
    float th = (1.0 - w) * 0.6;
    float a2 = clamp((a - th) / (1.0 - th), 0.0, 1.0) * sqrt(min(1.0, w * 2.0));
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
const DRIFT = new THREE.Vector4(qn('cT', 640), qn('cw', 4) * qn('cT', 640), qn('cc', 0.35), qn('cq', 0.25));
const WIND = new THREE.Vector2(qn('cwx', 0.94), qn('cwz', 0.34)).normalize();
function skyMaterial(night, sunDir, rot, k, sunC) {
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { tClear: { value: SKY.clear }, tCC: { value: SKY.c }, tCA: { value: SKY.a }, tTab: { value: SKY.tab },
      uSun: { value: sunDir.clone().normalize() }, uSunC: { value: sunC }, uRot: { value: rot }, uT: UCT, uK: { value: k },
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

