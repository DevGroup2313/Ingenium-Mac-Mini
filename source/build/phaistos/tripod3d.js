/* PHAISTOS · THE GOLDEN TRIPOD IN REAL 3D (3.8, 30 November 2026; her choice of the previews: "It is the best looking one there")
   Her words: "The 3D design of the tripod and fire look very fake and not realistic at all, I want you to change that".
   The tripod is no longer a drawing given depth: it is a model, turned and forged as a bronze-age tripod cauldron is (a deep bowl on a
   lathe, its rim beaded, two ring handles standing on it, three legs splayed to the floor with a ring stretcher between them), in polished
   gold that reflects a real room (a soft sky, two softboxes, a pale marble floor). The fire is a living flame in the bowl, layered tongues of
   turbulent light from a white-gold heart through orange to a deep red edge, with sparks that rise and fade, and its light falls on the gold:
   the bowl's inner wall, the rim and the handles glow and flicker with it. Plain WebGL through three.js (r128), Chrome 83 and later.
   PhxTripod.make(canvas, {night:false, size:...}) → {render(t), resize(w,h), setNight(b), dispose()} */
(function (W) {
  "use strict";
  var THREE = W.THREE;

  /* the room the gold reflects is the very room the other 3D drawings were painted in (medal_render.py's env, the compass's own light):
     a soft bright sky above, the floor below, the camera behind the eye, a large window above on the left whose reflection is a crisp
     pane, a slim light on the right, and the thin dark horizon line that gives polished metal its definition. By day and by night the
     same, as theirs is: the gold never darkens. */
  function S(a, b, x) { var t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  var L0 = (function () { var v = [-0.5, -0.62, 0.6], n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]); return [v[0] / n, v[1] / n, v[2] / n]; })();
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function nrm(v) { var n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]); return [v[0] / n, v[1] / n, v[2] / n]; }
  var E1 = nrm([-L0[2], 0, L0[0]]), E2 = cross(L0, E1);
  function win(x, y, z) {
    var on = (x * L0[0] + y * L0[1] + z * L0[2]) >= 0.6 ? 1 : 0;
    var a = Math.abs(x * E1[0] + y * E1[1] + z * E1[2]), b = Math.abs(x * E2[0] + y * E2[1] + z * E2[2]);
    return on * (1 - S(0.17, 0.215, a)) * (1 - S(0.25, 0.3, b));
  }
  var FLOOR = 0.62, HORIZON = 0.46;
  function room(x, y, z) {   /* x right, y DOWN, z towards the eye, as the painter's */
    var up = -y, a = 0.86 + 0.13 * S(-0.2, 0.9, up), r = a * 0.985, g = a * 0.98, b = a * 1.0, f = S(-0.05, 0.65, -up) * FLOOR;
    r -= f * 0.4; g -= f * 0.4; b -= f * 0.36;
    var hz = (1 - S(0.1, 0.28, Math.abs(y))) * (1 - S(0.5, 0.78, z)) * 0.85, hd = HORIZON;
    r += (hd - r) * hz; g += (hd - g) * hz; b += (hd * 1.12 - b) * hz;
    var cam = S(0.88, 0.975, z) * 0.8, cd = 0.5; r += (cd - r) * cam; g += (cd - g) * cam; b += (cd * 1.08 - b) * cam;
    var k = win(x, y, z); r += k * 1.3; g += k * 1.3; b += k * 1.34;
    var fs = S(0.55, 0.72, x) * (1 - S(0.25, 0.5, Math.abs(y + 0.1))); r += fs * 0.6; g += fs * 0.6; b += fs * 0.64;
    return [Math.max(r, 0), Math.max(g, 0), Math.max(b, 0)];
  }
  /* 3.10: by night the gold mirrors the night it stands in, not a lit room (her words: "The tripod still does not look like its a part of
     the stupid landscape and just looks like a poorly placed last minute add-on"), and never goes black (her words: "I don't want the
     tripod to be black"): above, the night sky, clearer at its horizon, with the moon behind the tripod on the left; below, the terrace
     it stands on, lit warm by its own fire, brightest close by. A gold bowl at night by its fire glows warm gold, and so does this one. */
  function nightRoom(x, y, z) {   /* x right, y DOWN, z towards the eye */
    var up = -y, r, g, b;
    if (up >= 0) {
      var hz = Math.exp(-up * 3.2);
      r = 0.05 + 0.20 * hz; g = 0.075 + 0.24 * hz; b = 0.14 + 0.30 * hz;
    } else {
      var dn = Math.min(1, -up / 0.85), lit = Math.pow(dn, 1.15), near = S(0.0, 0.12, -up);
      r = 0.16 + 0.98 * lit; g = 0.11 + 0.62 * lit; b = 0.08 + 0.30 * lit;
      r = r * near + 0.14 * (1 - near); g = g * near + 0.15 * (1 - near); b = b * near + 0.2 * (1 - near);
    }
    /* the moon, behind and to the left, and its halo */
    var m = nrm([-0.46, -0.52, -0.72]), d = x * m[0] + y * m[1] + z * m[2];
    var disc = S(0.9984, 0.9993, d) * 9.0, halo = Math.pow(Math.max(0, d), 36) * 0.5;
    return [r + (disc + halo) * 0.9, g + (disc + halo) * 0.95, b + (disc + halo) * 1.05];
  }
  function gradEnv(night) {
    var Wd = 1024, Hd = 512, d = new Float32Array(Wd * Hd * 4), px, py;
    for (py = 0; py < Hd; py++) for (px = 0; px < Wd; px++) {
      /* three.js's equirectangular direction for this texel (y up), then the painter's (y down) */
      var u = (px + 0.5) / Wd, v = (py + 0.5) / Hd, phi = (u - 0.5) * 2 * Math.PI, th = (0.5 - v) * Math.PI;
      var dx = Math.cos(th) * Math.sin(phi), dy = Math.sin(th), dz = Math.cos(th) * Math.cos(phi);
      var c = night ? nightRoom(dx, -dy, dz) : room(dx, -dy, dz), i = (py * Wd + px) * 4;
      d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 1;
    }
    var tex = new THREE.DataTexture(d, Wd, Hd, THREE.RGBAFormat, THREE.FloatType);
    tex.mapping = THREE.EquirectangularReflectionMapping; tex.magFilter = THREE.LinearFilter; tex.minFilter = THREE.LinearFilter; tex.flipY = false; tex.needsUpdate = true;
    return tex;
  }

  var GOLDC = [0.72, 0.625, 0.43];   /* measured to match the owl's and the Carved Phi's gold (hue 39, saturation 0.28, body #927c55) */
  function goldMat(env) {
    return new THREE.MeshStandardMaterial({ color: new THREE.Color(GOLDC[0], GOLDC[1], GOLDC[2]), metalness: 1.0, roughness: 0.1,
      envMap: env, envMapIntensity: 1.0 });
  }

  function rod(a, b, r0, r1, mat) {   /* a tapered round leg from a to b */
    var dir = new THREE.Vector3().subVectors(b, a), len = dir.length();
    var m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, len, 28, 1), mat);
    m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize()); return m;
  }
  function build(mat, matDeep, matBowl) {
    var T = new THREE.Group(), i;
    /* the cauldron, turned on a lathe: a deep rounded bowl, its wall's thickness, an outward rolled lip */
    var pts = [], N = 48, R = 0.66, Dp = 0.66;
    for (i = 0; i <= N; i++) { var a = (i / N) * Math.PI * 0.5; pts.push(new THREE.Vector2(0.001 + R * Math.pow(Math.sin(a), 0.9), Dp - Dp * Math.cos(a))); }
    pts.push(new THREE.Vector2(R + 0.02, Dp + 0.01)); pts.push(new THREE.Vector2(R + 0.055, Dp + 0.03)); pts.push(new THREE.Vector2(R + 0.06, Dp + 0.055));
    pts.push(new THREE.Vector2(R + 0.035, Dp + 0.07)); pts.push(new THREE.Vector2(R - 0.025, Dp + 0.06));
    for (i = N; i >= 0; i--) { var b = (i / N) * Math.PI * 0.5; pts.push(new THREE.Vector2(0.001 + (R - 0.035) * Math.pow(Math.sin(b), 0.9), Dp + 0.03 - (Dp - 0.02) * Math.cos(b))); }
    var bowl = new THREE.Mesh(new THREE.LatheGeometry(pts, 160), matBowl || mat); bowl.position.y = -0.12; T.add(bowl);
    var top = Dp - 0.12;
    /* the rim's beads, and two fine mouldings on the bowl's shoulder */
    var bead = new THREE.SphereGeometry(0.017, 12, 8);
    for (i = 0; i < 84; i++) { var t = i / 84 * Math.PI * 2, s = new THREE.Mesh(bead, mat); s.position.set(Math.cos(t) * (R + 0.012), top - 0.05, Math.sin(t) * (R + 0.012)); T.add(s); }
    [top - 0.12, top - 0.2].forEach(function (yy, k) { var rr = R * Math.pow(Math.sin(Math.acos(1 - (yy + 0.12) / Dp)), 0.9) + 0.004;
      var band = new THREE.Mesh(new THREE.TorusGeometry(rr, k ? 0.008 : 0.012, 10, 180), k ? matDeep : mat); band.rotation.x = Math.PI / 2; band.position.y = yy; T.add(band); });
    /* two large ring handles standing upright on the rim, each on a collar */
    [-1, 1].forEach(function (sx) {
      var ring = new THREE.Mesh(new THREE.TorusGeometry(0.25, 0.034, 24, 128), mat); ring.position.set(sx * 0.45, top + 0.34, 0); T.add(ring);
      var groove = new THREE.Mesh(new THREE.TorusGeometry(0.25, 0.012, 10, 128), matDeep); groove.position.set(sx * 0.45, top + 0.34, 0.03); T.add(groove);
      var col = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.066, 0.08, 32), mat); col.position.set(sx * 0.45, top + 0.08, 0); T.add(col);
    });
    /* three tall legs, straight and slightly splayed, tapering to the floor; a bead at each knee; a stepped round foot */
    [90, 210, 330].forEach(function (deg) {
      var r = deg * Math.PI / 180, cx = Math.cos(r), cz = Math.sin(r);
      var a0 = new THREE.Vector3(cx * 0.56, top - 0.2, cz * 0.56), b0 = new THREE.Vector3(cx * 0.92, -1.34, cz * 0.92);
      T.add(rod(a0, b0, 0.056, 0.04, mat));
      var plate = new THREE.Mesh(new THREE.SphereGeometry(0.06, 24, 16), mat); plate.position.copy(a0); plate.scale.set(1, 1.5, 1); T.add(plate);
      var knee = new THREE.Vector3().lerpVectors(a0, b0, 0.36); var kb = new THREE.Mesh(new THREE.SphereGeometry(0.05, 24, 16), mat); kb.position.copy(knee); T.add(kb);
      var kr = new THREE.Mesh(new THREE.TorusGeometry(0.047, 0.012, 10, 40), matDeep); kr.position.copy(knee); kr.lookAt(knee.x, knee.y + 1, knee.z); T.add(kr);
      var f1 = new THREE.Mesh(new THREE.CylinderGeometry(0.062, 0.09, 0.05, 32), mat); f1.position.set(b0.x, -1.345, b0.z); T.add(f1);
      var f2 = new THREE.Mesh(new THREE.SphereGeometry(0.052, 20, 14), mat); f2.position.set(b0.x, -1.3, b0.z); T.add(f2);
    });
    /* the bowl's foot: a small turned knob under it */
    var knob = new THREE.Mesh(new THREE.SphereGeometry(0.07, 24, 16), mat); knob.position.y = -0.12; knob.scale.set(1, 0.7, 1); T.add(knob);
    return T;
  }

  /* ---------- the fire: layered tongues of turbulent light ---------- */
  var NOISE = [
    "vec3 mod289(vec3 x){return x-floor(x*(1.0/289.0))*289.0;} vec2 mod289(vec2 x){return x-floor(x*(1.0/289.0))*289.0;}",
    "vec3 permute(vec3 x){return mod289(((x*34.0)+1.0)*x);}",
    "float snoise(vec2 v){const vec4 C=vec4(0.211324865405187,0.366025403784439,-0.577350269189626,0.024390243902439);",
    " vec2 i=floor(v+dot(v,C.yy)); vec2 x0=v-i+dot(i,C.xx); vec2 i1=(x0.x>x0.y)?vec2(1.0,0.0):vec2(0.0,1.0);",
    " vec4 x12=x0.xyxy+C.xxzz; x12.xy-=i1; i=mod289(i); vec3 p=permute(permute(i.y+vec3(0.0,i1.y,1.0))+i.x+vec3(0.0,i1.x,1.0));",
    " vec3 m=max(0.5-vec3(dot(x0,x0),dot(x12.xy,x12.xy),dot(x12.zw,x12.zw)),0.0); m=m*m; m=m*m;",
    " vec3 x=2.0*fract(p*C.www)-1.0; vec3 h=abs(x)-0.5; vec3 ox=floor(x+0.5); vec3 a0=x-ox; m*=1.79284291400159-0.85373472095314*(a0*a0+h*h);",
    " vec3 g; g.x=a0.x*x0.x+h.x*x0.y; g.yz=a0.yz*x12.xz+h.yz*x12.yw; return 130.0*dot(m,g);}",
    "float fbm(vec2 p){float f=0.0,a=0.5; for(int i=0;i<5;i++){f+=a*snoise(p); p=p*2.03+vec2(1.7,9.2); a*=0.5;} return f;}"].join("\n");

  function flameMat(seed) {
    return new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      uniforms: { t: { value: 0 }, seed: { value: seed }, flare: { value: 0 }, night: { value: 0 } },
      vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }",
      fragmentShader: [
        "uniform float t, seed, flare, night; varying vec2 vUv;", NOISE,
        "vec3 ramp(float k){",                                     /* the colour of burning wood's flame by its heat */
        "  vec3 c = mix(vec3(0.45,0.04,0.0), vec3(0.95,0.28,0.03), smoothstep(0.05,0.35,k));",
        "  c = mix(c, vec3(1.0,0.62,0.16), smoothstep(0.3,0.6,k));",
        "  c = mix(c, vec3(1.0,0.9,0.55), smoothstep(0.6,0.85,k));",
        "  return mix(c, vec3(1.0,0.93,0.72), smoothstep(0.88,1.0,k)); }",
        "float fb(vec2 p){float f=0.0,a=0.5; for(int i=0;i<4;i++){f+=a*snoise(p); p=p*2.0+vec2(1.7,9.2); a*=0.5;} return f;}",
        "float churn(vec2 p, float t){ return mix(fb(p + vec2(0.0, -t)), fb(p*1.13 + vec2(3.1, -t*1.27)), 0.5 + 0.5*sin(t*0.61)); }",
        "void main(){",
        "  float x = (vUv.x - 0.5) * 2.0, y = vUv.y, sp = 1.0 + flare*0.7, tt = t*sp + seed*7.0;",
        "  float n1 = churn(vec2(x*1.05 + seed, y*1.35), tt*1.15);",          /* the large slow roll of the flame */
        "  float n2 = churn(vec2(x*2.3 - seed*1.3, y*2.6), tt*1.9);",          /* its quicker licks */
        "  float lean = 0.12*sin(t*0.7 + seed)*y*y;",
        "  float xs = x + n1*0.34*(0.1 + y*1.2) + n2*0.08*y + lean;",
        "  float h = 0.86 + 0.2*flare + 0.08*n1;",
        "  float w = 0.58 * pow(max(0.0, 1.0 - y/h), 0.62) * (0.92 + 0.2*n1);",
        "  float body = smoothstep(w, w*0.18, abs(xs));",
        "  float tear = smoothstep(-0.45, 0.55, n2*0.9 + n1*0.5 + 0.62 - y*1.65);",   /* tongues that tear away and vanish towards the top */
        "  float k = body * tear * smoothstep(0.0, 0.08, y);",
        "  float core = smoothstep(0.7, 0.0, abs(xs)/max(w,0.001)) * smoothstep(0.55, 0.0, y) * body;",
        "  float heat = clamp(k*0.8 + core*0.6, 0.0, 1.0);",
        "  vec3 c = ramp(heat) * (0.7 + 0.75*heat);",
        "  float a = smoothstep(0.05, 0.5, heat) * smoothstep(0.0, 0.2, k);",
        "  gl_FragColor = vec4(c*a*1.2, a*0.92); }"].join("\n")
    });
  }

  function emberMat() {
    return new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      uniforms: { t: { value: 0 }, px: { value: 1 } },
      vertexShader: [
        "attribute float phase; attribute float speed; uniform float t, px; varying float vA;",
        "void main(){ float life = fract(t*speed + phase); vec3 p = position;",
        "  p.y += life * 0.9; p.x += sin(t*2.0 + phase*30.0) * 0.05 * life; p.z += cos(t*1.7 + phase*20.0) * 0.05 * life;",
        "  vA = (1.0 - life) * smoothstep(0.0, 0.1, life);",
        "  vec4 mv = modelViewMatrix*vec4(p,1.0); gl_Position = projectionMatrix*mv; gl_PointSize = px * (2.2 + 2.0*(1.0-life)) * (3.0 / -mv.z); }"].join("\n"),
      fragmentShader: "varying float vA; void main(){ vec2 d = gl_PointCoord - 0.5; float r = dot(d,d); float a = smoothstep(0.25, 0.0, r) * vA; gl_FragColor = vec4(vec3(1.0,0.62,0.22)*a, a); }"
    });
  }

  function make(canvas, opts) {
    opts = opts || {}; if (opts.gold) GOLDC = opts.gold;
    var renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: !!opts.keep, powerPreference: "low-power" });
    renderer.setPixelRatio(opts.ratio || Math.min(2, W.devicePixelRatio || 1));
    if (!THREE.ShaderChunk.__phxTone) { THREE.ShaderChunk.__phxTone = 1;
      THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace("vec3 CustomToneMapping( vec3 color ) { return color; }",
        "vec3 CustomToneMapping( vec3 v ) { vec3 hi = 0.8 + 0.2 * ( 1.0 - exp( -( v - 0.8 ) * 5.0 ) ); return mix( max( v, 0.0 ), hi, step( 0.8, v ) ); }"); }
    renderer.outputEncoding = THREE.LinearEncoding; renderer.toneMapping = THREE.CustomToneMapping; renderer.toneMappingExposure = 1.0;
    renderer.physicallyCorrectLights = true; renderer.setClearColor(0x000000, 0);
    var scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(opts.fov || 24, 1, 0.1, 60);
    var pmrem = new THREE.PMREMGenerator(renderer), envs = {}, night = !!opts.night;
    function env(n) { var k = n ? "n" : "d"; if (!envs[k]) envs[k] = pmrem.fromEquirectangular(gradEnv(!!n)).texture; return envs[k]; }
    var mat = goldMat(env(night)), deep = goldMat(env(night)); deep.color = new THREE.Color(GOLDC[0] * 0.66, GOLDC[1] * 0.64, GOLDC[2] * 0.6); deep.roughness = 0.3;
    var ham = goldMat(env(night)); ham.normalMap = hammered(); ham.normalScale = new THREE.Vector2(0.09, 0.09); ham.roughness = 0.12;
    var T = build(mat, deep, ham); scene.add(T);
    /* 3.9: a key light from the window's side casts real shadows (the rings on the rim, the rim on the bowl, the legs on each other), and a
       light from behind traces its edges, so it stands in depth, by day and by night (her words: "more depth and definition so that it
       actually looks real and 3D on both Day and Night mode") */
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    /* 3.10: the shadows are drawn again only when something that casts them moves (the eye, the size, day and night), not at every frame */
    renderer.shadowMap.autoUpdate = false; renderer.shadowMap.needsUpdate = true;
    T.traverse(function (o) { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    var key = new THREE.DirectionalLight(0xfff4e2, night ? 0.9 : 1.35); key.position.set(-2.6, 4.2, 3.4); key.castShadow = true;
    key.shadow.mapSize.set(1024, 1024); key.shadow.camera.left = -1.8; key.shadow.camera.right = 1.8; key.shadow.camera.top = 1.8; key.shadow.camera.bottom = -1.8;
    key.shadow.camera.near = 1; key.shadow.camera.far = 12; key.shadow.bias = -0.0006; key.shadow.radius = 3; scene.add(key);
    var rim = new THREE.DirectionalLight(night ? 0x9cc3e6 : 0xffffff, night ? 1.6 : 0.8); rim.position.set(2.4, 2.2, -4.2); scene.add(rim);
    /* 3.10: by night it stands on the palace's terrace: flagstones lit by its own fire, the legs' shadows thrown outward by the flames and
       toward you by the moon behind it, the stone fading into the night of the land round it (sky.js draws the land behind) */
    /* 3.10 (her words: "fill it in the entire card of the Welcome text so that it reads as one design"): the terrace is the whole floor of
       the welcome card, under the words too, its stones whole to the card's edges, never cut in a line; behind the tripod it gives way,
       stone by stone, to the plain and the land beyond (sky.js); the further from the fire, the more only the moon lights it */
    var gview = { value: new THREE.Vector2(0, 1) }, gmat = new THREE.MeshStandardMaterial({ color: 0x9a8a76, roughness: 0.93, metalness: 0,
      map: flagstones(), transparent: true, depthWrite: false, envMapIntensity: 0.18 });
    gmat.onBeforeCompile = function (sh) {
      sh.uniforms.gView = gview;
      sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vGW;")
        .replace("#include <project_vertex>", "#include <project_vertex>\nvGW = (modelMatrix * vec4(transformed, 1.0)).xyz;");
      sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vGW;\nuniform vec2 gView;\n" +
          "float gH(vec2 q) { return fract(sin(dot(q, vec2(127.1, 311.7))) * 43758.5453); }\n" +
          "float gN(vec2 q) { vec2 i = floor(q), f = fract(q); f = f * f * (3.0 - 2.0 * f); return mix(mix(gH(i), gH(i + vec2(1.0, 0.0)), f.x), mix(gH(i + vec2(0.0, 1.0)), gH(i + vec2(1.0, 1.0)), f.x), f.y); }")
        .replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\n" +
          "  float gz = dot(vGW.xz, gView), gx = dot(vGW.xz, vec2(gView.y, -gView.x));\n" +
          "  float gq = gN(vec2(gx * 0.32, 3.7)), gn = gN(vGW.xz * 1.35) * 0.65 + gN(vGW.xz * 3.1) * 0.35, gb = 0.9 + 1.4 * gq + 0.7 * gn;\n" +
          "  diffuseColor.a *= (1.0 - smoothstep(gb, gb + 2.8, -gz)) * (1.0 - smoothstep(9.0, 12.5, abs(gx) + 1.6 * gn));")
        /* away from the fire the stone is lit by the moon alone: darker, and of the land's own moonlit blue-grey; where it gives way it takes
           the very colour of the land beyond (sampled from the land behind it), so the terrace and the land are one night, not two pictures */
        .replace("#include <tonemapping_fragment>", "  float gr = length(vGW.xz); gl_FragColor.rgb *= 0.34 + 0.66 * exp(-gr * gr / 10.0);\n#include <tonemapping_fragment>")
        .replace("#include <premultiplied_alpha_fragment>", "  float gc = smoothstep(1.3, 4.6, gr), gm = dot(gl_FragColor.rgb, vec3(0.299, 0.587, 0.114));\n" +
          "  gl_FragColor.rgb = mix(gl_FragColor.rgb, gm * vec3(0.8, 0.93, 1.14), 0.82 * gc);\n" +
          "  gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(0.18, 0.214, 0.258), smoothstep(gb - 0.6, gb + 2.0, -gz));\n#include <premultiplied_alpha_fragment>");
    };
    var ground = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), gmat);
    ground.rotation.x = -Math.PI / 2; ground.position.y = -1.372; ground.receiveShadow = true; ground.renderOrder = -2; ground.visible = night; scene.add(ground);
    var moon = new THREE.DirectionalLight(0xc4d6ff, 0.0); moon.position.set(-2.3, 3.3, -4.6); moon.castShadow = true;
    moon.shadow.mapSize.set(1024, 1024); moon.shadow.camera.left = -2.6; moon.shadow.camera.right = 2.6; moon.shadow.camera.top = 2.6; moon.shadow.camera.bottom = -2.6;
    moon.shadow.camera.near = 1; moon.shadow.camera.far = 14; moon.shadow.bias = -0.0008; scene.add(moon);
    /* half the moon's light casts no shadow (the sky's own light round it), so its shadows on the stone are soft and faint, as moonlight's
       are, never a dark blot in front of the tripod */
    var moonFill = new THREE.DirectionalLight(0xc4d6ff, 0.0); moonFill.position.copy(moon.position); scene.add(moonFill);
    var hearth = new THREE.PointLight(0xffa24e, 0.0, 7.5, 2); hearth.position.set(0, 0.98, 0.02); hearth.castShadow = true;
    hearth.shadow.mapSize.set(512, 512); hearth.shadow.bias = -0.004; hearth.shadow.camera.near = 0.08; hearth.shadow.camera.far = 8; scene.add(hearth);
    /* its shadow on the floor (3.9: small enough to fade away inside the drawing, so its edge is never cut off in a straight line where
       the drawing ends) */
    var sc = D2(); var shadow = new THREE.Mesh(new THREE.PlaneGeometry(2.5, 1.9), new THREE.MeshBasicMaterial({ map: sc, transparent: true, depthWrite: false, opacity: 0.6 }));
    shadow.rotation.x = -Math.PI / 2; shadow.position.y = -1.37; scene.add(shadow);
    /* the fire: three crossed sheets of flame and a soft glow, its heart under the rim */
    var fire = new THREE.Group(); fire.position.set(0, 0.3, 0); scene.add(fire);
    var flames = [], i;
    for (i = 0; i < 3; i++) { var f = new THREE.Mesh(new THREE.PlaneGeometry(1.2 - i * 0.18, 1.8 - i * 0.3), flameMat(i * 2.9 + 0.7)); f.position.set((i - 1) * 0.07, 0.78 - i * 0.07, -0.02 * i); fire.add(f); flames.push(f); }
    /* 3.9: no glow disc round the fire (her words: "remove the weird circle effect that is around the fire on the tripod on Night mode"); its
       light is in the gold itself */
    var glow = { material: {} }; if (false) { var glowTex = D2(true); glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xff9a40, transparent: true, blending: night ? THREE.AdditiveBlending : THREE.NormalBlending, depthWrite: false, opacity: night ? 0.5 : 0.22 }));
    glow.scale.set(1.9, 1.6, 1); glow.position.y = 0.38; fire.add(glow); }
    /* sparks */
    var NE = 46, pos = new Float32Array(NE * 3), ph = new Float32Array(NE), spd = new Float32Array(NE);
    for (i = 0; i < NE; i++) { var a2 = Math.random() * 6.283, rr = Math.random() * 0.22; pos[i * 3] = Math.cos(a2) * rr; pos[i * 3 + 1] = 0.25 + Math.random() * 0.2; pos[i * 3 + 2] = Math.sin(a2) * rr; ph[i] = Math.random(); spd[i] = 0.35 + Math.random() * 0.5; }
    var eg = new THREE.BufferGeometry(); eg.setAttribute("position", new THREE.BufferAttribute(pos, 3)); eg.setAttribute("phase", new THREE.BufferAttribute(ph, 1)); eg.setAttribute("speed", new THREE.BufferAttribute(spd, 1));
    var em = emberMat(); var embers = new THREE.Points(eg, em); fire.add(embers);
    /* the fire's light on the gold: warm, flickering, from inside the bowl and a little above it */
    var fl = new THREE.PointLight(0xffb050, 6, 4.5, 2); fl.position.set(0, 0.5, 0.05); scene.add(fl);
    var fl2 = new THREE.PointLight(0xffc27a, 2.5, 3.2, 2); fl2.position.set(0, 1.05, 0.35); scene.add(fl2);
    
    var yaw = opts.yaw != null ? opts.yaw : 0.32, pitch = opts.pitch != null ? opts.pitch : 0.24, flare = 0, flareT = -9;
    /* by night the eye stands a little lower, nearer the terrace, as one stands beside a fire */
    function place() { var d = opts.dist || 8.6, p = pitch - (night ? 0.07 : 0); camera.position.set(Math.sin(yaw) * d * Math.cos(p), -0.3 + Math.sin(p) * d, Math.cos(yaw) * d * Math.cos(p)); camera.lookAt(0, -0.2, 0); gview.value.set(Math.sin(yaw), Math.cos(yaw)); renderer.shadowMap.needsUpdate = true; }
    place();
    /* 3.10: the drawing may be given more room round it (by night, for the terrace): the tripod keeps its own size and place in its box, and
       the picture widens round it */
    var baseFov = opts.fov || 24, fr = null;
    function applyFrame(w, h) {
      if (!fr) { camera.fov = baseFov; camera.aspect = w / h; camera.clearViewOffset(); camera.updateProjectionMatrix(); return; }
      var cx = fr.x0 + fr.W0 / 2, cy = fr.y0 + fr.H0 / 2, fw = 2 * Math.max(cx, w - cx), fh = 2 * Math.max(cy, h - cy);
      camera.fov = 2 * Math.atan(Math.tan(baseFov * Math.PI / 360) * fh / fr.H0) * 180 / Math.PI; camera.aspect = fw / fh;
      camera.setViewOffset(fw, fh, fw / 2 - cx, fh / 2 - cy, w, h); camera.updateProjectionMatrix();
    }
    function resize(w, h) { renderer.setSize(w, h, false); applyFrame(w, h); renderer.shadowMap.needsUpdate = true; }
    resize(canvas.clientWidth || opts.w || 400, canvas.clientHeight || opts.h || 400);
    function nz(t) { return Math.sin(t * 7.3) * 0.5 + Math.sin(t * 13.1 + 1.3) * 0.3 + Math.sin(t * 23.7 + 2.1) * 0.2; }
    function render(t) {
      var k = Math.max(0, 1 - (t - flareT) / 1.6); flare = k * k;
      flames.forEach(function (f) { f.material.uniforms.t.value = t; f.material.uniforms.flare.value = flare; f.lookAt(camera.position.x, f.getWorldPosition(new THREE.Vector3()).y, camera.position.z); });
      
      em.uniforms.t.value = t; em.uniforms.px.value = renderer.getPixelRatio() * ((fr ? fr.H0 : canvas.clientHeight) || 400) / 140;
      var fk = 0.82 + 0.18 * nz(t) + flare * 0.9; fl.intensity = (night ? 2.6 : 1.7) * fk; fl2.intensity = (night ? 0.9 : 0.55) * fk;
      if (night) hearth.intensity = 7.5 * fk;
      renderer.render(scene, camera);
    }
    /* by day the room's lights; by night a faint fill from the front, the moon behind on the left, the hearth's own light on the stone */
    function lights() {
      key.intensity = night ? 0.28 : 1.35; key.castShadow = !night;
      rim.color.set(night ? 0x9cc3e6 : 0xffffff); rim.intensity = night ? 0.55 : 0.8;
      moon.intensity = night ? 0.62 : 0; moonFill.intensity = night ? 0.63 : 0; moon.castShadow = night; hearth.intensity = night ? 7.5 : 0; hearth.castShadow = night;
      ground.visible = night; ground.material.envMap = env(true); ground.material.needsUpdate = true; shadow.material.opacity = night ? 0.4 : 0.6;
    }
    lights();
    return { render: render, resize: resize, scene: scene, camera: camera, renderer: renderer,
      setNight: function (b) { night = !!b; [mat, deep, ham].forEach(function (m) { m.envMap = env(night); m.needsUpdate = true; }); lights(); place(); },
      frame: function (o) { fr = o || null; resize(canvas.clientWidth || opts.w || 400, canvas.clientHeight || opts.h || 400); },
      look: function (y, p) { yaw = y; pitch = p; place(); }, flare: function (t) { flareT = t; } };
  }

  function hammered() {   /* a hand-hammered surface: overlapping shallow dents, as a smith's hammer leaves them */
    var n = 512, c = document.createElement("canvas"); c.width = c.height = n; var x = c.getContext("2d"), h = new Float32Array(n * n), i, j, k;
    for (k = 0; k < 900; k++) { var cx = Math.random() * n, cy = Math.random() * n, r = 6 + Math.random() * 14;
      for (j = Math.max(0, cy - r | 0); j < Math.min(n, cy + r + 1 | 0); j++) for (i = Math.max(0, cx - r | 0); i < Math.min(n, cx + r + 1 | 0); i++) {
        var d = ((i - cx) * (i - cx) + (j - cy) * (j - cy)) / (r * r); if (d < 1) h[j * n + i] -= (1 - d) * (1 - d) * 0.6; } }
    var im = x.createImageData(n, n);
    for (j = 0; j < n; j++) for (i = 0; i < n; i++) { var dx = h[j * n + (i + 1) % n] - h[j * n + (i + n - 1) % n], dy = h[((j + 1) % n) * n + i] - h[((j + n - 1) % n) * n + i];
      var v = Math.sqrt(dx * dx + dy * dy + 1); var o = (j * n + i) * 4; im.data[o] = (0.5 - dx / v * 0.5) * 255; im.data[o + 1] = (0.5 - dy / v * 0.5) * 255; im.data[o + 2] = (0.5 + 0.5 / v) * 255; im.data[o + 3] = 255; }
    x.putImageData(im, 0, 0); var t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 1.5); return t;
  }
  /* the terrace's flagstones: large slabs of the island's pale limestone, worn, their joints dark; twelve courses that meet themselves at
     every edge, so the stone runs on with no seam and no tile to be seen */
  function flagstones() {
    var n = 1024, c = document.createElement("canvas"); c.width = c.height = n; var x = c.getContext("2d"), i, j, seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    x.fillStyle = "#6a5f52"; x.fillRect(0, 0, n, n);
    var hs = [], hsum = 0, rows = [0], y = 0;
    for (j = 0; j < 12; j++) { var hh = 74 + rnd() * 22; hs.push(hh); hsum += hh; }
    for (j = 0; j < 11; j++) { y += hs[j] * n / hsum; rows.push(Math.round(y)); }
    rows.push(n);
    for (j = 0; j < rows.length - 1; j++) {
      var y0 = rows[j], y1 = rows[j + 1], ws = [], tot = 0;
      while (tot < n - 110) { var w = 96 + rnd() * 76; ws.push(w); tot += w; }
      var k = n / tot, xx = rnd() * n;
      ws.forEach(function (w0) {
        var w = w0 * k, v = 0.8 + rnd() * 0.32, r0 = Math.round(178 * v), g0 = Math.round(164 * v), b0 = Math.round(146 * v);
        var a0 = 2 + rnd() * 2.2, a1 = 2 + rnd() * 2.2, a2 = 2 + rnd() * 2.2, a3 = 2 + rnd() * 2.2, a4 = 2 + rnd() * 2.2, a5 = 2 + rnd() * 2.2, a6 = 2 + rnd() * 2.2, a7 = 2 + rnd() * 2.2;
        [xx - n, xx].forEach(function (x0) {
          x.fillStyle = "rgb(" + r0 + "," + g0 + "," + b0 + ")";
          x.beginPath(); x.moveTo(x0 + a0, y0 + a1); x.lineTo(x0 + w - a2, y0 + a3); x.lineTo(x0 + w - a4, y1 - a5); x.lineTo(x0 + a6, y1 - a7); x.closePath(); x.fill();
        });
        xx += w; if (xx > n) xx -= n;
      });
    }
    var im = x.getImageData(0, 0, n, n), d = im.data;
    for (i = 0; i < d.length; i += 4) { var q = (Math.random() - 0.5) * 22; d[i] = Math.max(0, Math.min(255, d[i] + q)); d[i + 1] = Math.max(0, Math.min(255, d[i + 1] + q * 0.95)); d[i + 2] = Math.max(0, Math.min(255, d[i + 2] + q * 0.9)); }
    x.putImageData(im, 0, 0);
    var t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30 / 7.68, 30 / 7.68); t.anisotropy = 8; return t;
  }
  function D2(glow) {
    var c = document.createElement("canvas"); c.width = c.height = 128; var x = c.getContext("2d");
    var g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    if (glow) { g.addColorStop(0, "rgba(255,200,120,1)"); g.addColorStop(0.35, "rgba(255,140,50,.45)"); g.addColorStop(1, "rgba(255,120,40,0)"); }
    else { g.addColorStop(0, "rgba(20,30,50,.6)"); g.addColorStop(0.42, "rgba(20,30,50,.3)"); g.addColorStop(0.72, "rgba(20,30,50,.09)"); g.addColorStop(0.92, "rgba(20,30,50,.012)"); g.addColorStop(1, "rgba(20,30,50,0)"); }
    x.fillStyle = g; x.fillRect(0, 0, 128, 128); var t = new THREE.CanvasTexture(c); return t;
  }

  W.PhxTripod = { make: make };
})(window);
