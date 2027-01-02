<style id="r443-css">
/* ============ R443 · OPES: THE FLOATING ASTROLABE, IN BOTH APPS (Ingenium 8.44, Phaistos 3.37; 9 December 2026) ============
   Her words (8 December 2026): "I want that same floating 3D rendered astrolabe design and I want it to be fully clickable and interactive
   on the 3D header. Please make sure that it does not overheat my devices and drain my battery and make my fans run really loud."
   And (9 December 2026): "I want this new Opes page added to Phaistos ... I also want you to finally push it to both apps please." "The
   astrolabe from Opes needs to be refined further and sharpened. I want the image to be more crisp and have more definition and depth. I
   want the visuals to look clean and crisp especially on Day mode since it looks the most blurry and out of focus there but the Night mode
   look could be refined more as well and I really want the animations and clicking sounds to be that of the apps and not this weird
   chirpy and hollow clicks. I want the digital fidget toy animation and effect."
   So Opes opens, in both apps, on the astrolabe of the preview (Opes, the floating astrolabe, its second preview), drawn across the whole
   head card under its own sky, the page's words over its left side. Against that preview:
   - sharper: it draws at the screen's own sharpness from the first picture (the preview began at three quarters of it and stretched the
     picture, which was the blur she saw by Day), and steps down only while the graphics chip is truly late; the sky's constellations are
     drawn at the screen's own pixels, fine lines and small sharp stars; the dome's arcs are one fine line at each edge;
   - more definition and depth: a fine dark keyline in the enamel round every gold line and letter, as a champlevé cell's wall shades it;
     the gold's reflections crisper (smoother gold), and by day a finer, darker horizon, two dark flags at the sides and a warm wall behind
     for the gold to mirror, a stronger key light and a softer fill, and a sharper shadow;
   - the apps' own feel: pressed, a part sinks a tenth (the logos' own depth, r402) and springs back past its place, then plays one of
     Home's flourishes, a different one each time and every seventh the grand one; held over half a second, a double turn with a glow;
     turned by hand, it clicks into a notch every thirty degrees with a small overshoot, and each notch ticks with the app's own touch
     sound, as a fidget spinner does; the sounds are the app's own (window.IngSound): the touch on coming onto a part, the key going down
     on a press, the card's sound when a tool's card rises, and Ingenium's seal sounds as Home's logo does;
   - its rest: in Ingenium it is still after thirty seconds untouched (twelve on a touch screen), as every head is; in Phaistos it moves
     while it is seen, as Phaistos's heads do (3.36); both at most thirty pictures a second, and nothing is drawn out of sight.
   Each look has its own sky, enamel and light: Ingenium by day and by night; Phaistos in Light blue by day, Blush by day, Navy at night
   and Dark red at night, its gold in the metal chosen in Display; it follows the theme at once, at rest too. Where 3D cannot be drawn
   (no WebGL, or only a software one), the page keeps its earlier head (r433), which has both looks. ============ */
.skh.oa-head{--oa-sky:linear-gradient(180deg,#e4daf6 0%,#efe8fb 50%,#faf7ff 100%);background:var(--oa-sky)}
body[data-theme="night"] .skh.oa-head{--oa-sky:linear-gradient(180deg,#0f0b22 0%,#1b1440 50%,#2c2064 100%)}
html[data-phx-pal] .skh.oa-head{--oa-sky:linear-gradient(180deg,#d6e8f8 0%,#e6f1fb 50%,#f6fbff 100%)}
html[data-phx-pal] body[data-theme="night"] .skh.oa-head{--oa-sky:linear-gradient(180deg,#08111f 0%,#0f1d35 50%,#1a2f52 100%)}
html[data-phx-pal="blush"] .skh.oa-head{--oa-sky:linear-gradient(180deg,#f6dde3 0%,#fbeaee 50%,#fff8f9 100%)}
html[data-phx-pal="blush"] body[data-theme="night"] .skh.oa-head{--oa-sky:linear-gradient(180deg,#1c0810 0%,#2b0e18 50%,#481a2a 100%)}
.skh.oa-head .skh-obj{display:none}
.skh.oa-head .oa-vis{position:absolute;inset:0;z-index:1;border-radius:inherit;overflow:hidden}
.skh.oa-head .oa-cv{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:pan-y;cursor:grab;outline:none;opacity:0;transition:opacity .45s ease}
.skh.oa-head .oa-vis.on .oa-cv{opacity:1}
.skh.oa-head .oa-vis.lost .oa-cv{visibility:hidden}
.skh.oa-head .oa-cv.pt{cursor:pointer}.skh.oa-head .oa-cv.dr{cursor:grabbing}
.skh.oa-head .skh-words{pointer-events:none}
.skh.oa-head .skh-words>*{pointer-events:auto}
.skh.oa-head .skh-hint{pointer-events:none}
body[data-theme="night"] .skh.oa-head .skh-words{text-shadow:0 1px 12px rgba(0,0,0,.35)}
/* the name beside a planet: a small card of the app's own keys, so it reads over the moving gold */
.skh.oa-head .oa-label{position:absolute;left:0;top:0;z-index:8;transform:translate(-50%,-100%);pointer-events:none;padding:8px 13px 9px;border-radius:13px;
  border:1px solid var(--sk-hair,rgba(40,22,68,.1));background:linear-gradient(var(--sk-keyA,#fff),var(--sk-keyB,#f6f2fb));color:var(--sk-ink1);
  box-shadow:var(--sk-keyhi,0 8px 18px rgba(40,22,68,.14));opacity:0;transition:opacity .18s ease;white-space:nowrap;text-align:center}
.skh.oa-head .oa-label.on{opacity:1}
.skh.oa-head .oa-label i{display:block;margin-bottom:4px;font:600 9.5px/1 var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif);
  letter-spacing:.2em;text-transform:uppercase;font-style:normal;color:var(--sk-ink3)}
.skh.oa-head .oa-label b{display:block;font:600 17px/1.12 var(--sk-serif);letter-spacing:.02em;color:var(--sk-ink1)}
.skh.oa-head .oa-label small{display:block;margin-top:3px;font-size:11px;font-weight:600;line-height:1.2;color:var(--sk-acc)}
.skh.oa-head .oa-label small:empty{display:none}
/* a key for each planet, the seal and the globe, unseen until reached with the keyboard */
.skh.oa-head .oa-keys{position:absolute;right:18px;bottom:14px;z-index:9;display:flex;gap:6px}
.skh.oa-head .oa-keys button{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap;border:0}
.skh.oa-head .oa-keys button:focus-visible{position:static;width:auto;height:auto;margin:0;padding:7px 12px;overflow:visible;clip-path:none;border-radius:11px;
  border:1px solid var(--sk-hair);background:linear-gradient(var(--sk-keyA),var(--sk-keyB));color:var(--sk-ink1);box-shadow:var(--sk-key);
  font:600 12px/1.2 var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif);outline:2.5px solid var(--sk-acc);outline-offset:2px}
/* narrower windows: the words (and the hint under them) narrow as the studio kit's do, so the astrolabe never runs into them. Opes's page
   keeps its own copy of the kit's styles under its name (#page-instrumenta), which outranks a rule of classes: each rule here is written
   both ways, so that it holds on Opes's page in every edition and wherever else the head is mounted */
@media (max-width:1180px){#page-instrumenta .skh.oa-head .skh-words,.skh.oa-head .skh-words{width:420px}
  #page-instrumenta .skh.oa-head .skh-hint,.skh.oa-head .skh-hint{max-width:420px}}
@media (max-width:980px){#page-instrumenta .skh.oa-head .skh-words,.skh.oa-head .skh-words{width:360px}
  #page-instrumenta .skh.oa-head .skh-hint,.skh.oa-head .skh-hint{max-width:360px}
  #page-instrumenta .skh.oa-head .skh-title,.skh.oa-head .skh-title{font-size:40px}}
/* a phone: the words first, the astrolabe under them across the card, the hint last; the card grows to hold them */
@media (max-width:760px){#page-instrumenta .skh.oa-head,.skh.oa-head{display:flex;flex-direction:column;height:auto;padding:24px 18px 22px}
  #page-instrumenta .skh.oa-head .skh-words,.skh.oa-head .skh-words{order:1;position:static;width:auto}
  #page-instrumenta .skh.oa-head .oa-vis,.skh.oa-head .oa-vis{order:2;position:relative;inset:auto;height:300px;margin:8px -18px 0;border-radius:0;
    -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 30px,#000 calc(100% - 30px),transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 30px,#000 calc(100% - 30px),transparent 100%)}
  #page-instrumenta .skh.oa-head .skh-hint,.skh.oa-head .skh-hint{order:3;position:static;margin-top:14px;max-width:none}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p443"]="started";}catch(_){}
/* R443 · Opes: the floating astrolabe, in both apps: see the note at the top of its styles. window.OpesAstroHead */
(function r443(){
"use strict";
if(window.OpesAstroHead)return;
var W=window,D=document;

/* ================= the astrolabe (OpesAstro), made on first use, once three.js is there =================
   An astrolabe of polished gold floats under its own sky: the mater's tiers and banded drum, an enamel ring of the zodiac with its degree
   scale and gold teeth, the plate engraved with its almucantars, a turning rete, and at the heart an enamelled globe with gold lands on a
   gold pedestal. The five programs of Opes are its planets, each on a gold stem gliding along its own rail: Blender the Sun, Inkscape the
   Moon, GIMP lapis lazuli, Krita carnelian, FFmpeg a faceted stone. Behind it, the arcs of a celestial dome and the lines of the
   constellations. The gold is the tripod's (Phaistos's tripod3d.js): the same colour, the same polish, mirroring the world it stands in.
   The lands of the globe: Natural Earth, 1:110m land (public domain, naturalearthdata.com). Drawn with three.js r128 (MIT licence), which
   the page carries once, just before this module (build_page.py); Phaistos draws its tripod and its pool with the same copy.
   make(canvas, {look, land, sealDay, sealNight, phi, soft}) gives {render(t), resize(w,h), sharp(ratio), setLook(look), framing(cx, r, wx),
   pick(x,y), hover(i), hoverSeal(on), select(i, then), clear(), flourish(), grab(), drag(dx,dy,ms), letGo(), press(part), release(held),
   cancel(), zoom(k), touch(), ticks(fn), motion(m), busy(), screenOf(i), names, dispose()}; pace(renderer, dpr) chooses its sharpness. */
var ENG=null;
function engine(){if(ENG)return ENG;if(!W.THREE)return null;try{
ENG = (function (W) {
  "use strict";
  var THREE = W.THREE, D = W.document;

  function S(a, b, x) { var t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  function nrm(v) { var n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]); return [v[0] / n, v[1] / n, v[2] / n]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function rgb(h) { var c = new THREE.Color(h); return [c.r, c.g, c.b]; }
  function mix3(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }

  /* ================= the looks: each app, each palette, by day and by night ================= */
  /* sky: top, middle, low (behind the astrolabe), glow; arc: the dome's arcs; line: the constellations; plate, band, drum: the enamels;
     ocean: the globe's sea; stone: the fifth planet. Phaistos carries no purple (no hue from 230 to 332 degrees). */
  var LOOK = {
    ing: {
      day: { top: "#cbbbef", mid: "#ddd2f7", low: "#f1ecfd", glow: "#ffffff", arc: "#7d68c8", arcA: 0.5, line: "#6a52bd", lineA: 0.72, node: "#ffffff",
        plate: "#cdbff1", band: "#9a8ade", drum: "#8f7fd8", ocean: "#6585e0", stone: "#7d4ccf", hemiT: "#f6f1ff", hemiB: "#e9e2f4", rimC: "#ffffff" },
      night: { top: "#0f0b22", mid: "#1b1440", low: "#2c2064", glow: "#5a46b0", arc: "#b4a2ff", arcA: 0.3, line: "#d9b866", lineA: 0.55, node: "#fff1c8",
        plate: "#1f1944", band: "#2d226c", drum: "#271d60", ocean: "#2c52c4", stone: "#9a6ae0", hemiT: "#3a2d78", hemiB: "#120d26", rimC: "#b6a6ff" }
    },
    sky: {
      day: { top: "#bcd8f3", mid: "#d5e7f8", low: "#eef6fe", glow: "#ffffff", arc: "#5f8fc4", arcA: 0.5, line: "#4f7fb8", lineA: 0.72, node: "#ffffff",
        plate: "#c4dbf3", band: "#81aadc", drum: "#779fd2", ocean: "#5d90d8", stone: "#55aebd", hemiT: "#eef6ff", hemiB: "#e3edf6", rimC: "#ffffff" },
      night: { top: "#08111f", mid: "#0f1d35", low: "#1a2f52", glow: "#2f5a92", arc: "#a6c6ee", arcA: 0.28, line: "#d9b866", lineA: 0.55, node: "#fff1c8",
        plate: "#12213c", band: "#183262", drum: "#152b55", ocean: "#2459b4", stone: "#7cc7d2", hemiT: "#2a4a78", hemiB: "#070e1a", rimC: "#a9c8f0" }
    },
    blush: {
      day: { top: "#efc9d3", mid: "#f6dde4", low: "#fdf2f5", glow: "#ffffff", arc: "#c4788d", arcA: 0.5, line: "#b8627b", lineA: 0.72, node: "#ffffff",
        plate: "#efccd7", band: "#d995a6", drum: "#d08a9c", ocean: "#c97b92", stone: "#de7f98", hemiT: "#fff2f5", hemiB: "#f5e6ea", rimC: "#ffffff" },
      night: { top: "#1c0810", mid: "#2b0e18", low: "#481a2a", glow: "#8a3550", arc: "#f1b4c3", arcA: 0.26, line: "#d9b866", lineA: 0.55, node: "#fff1c8",
        plate: "#2a0f19", band: "#561a2b", drum: "#4a1626", ocean: "#7a2840", stone: "#f0b0c0", hemiT: "#5a2335", hemiB: "#14050a", rimC: "#f2b8c6" }
    }
  };
  /* the metals: Royal is the tripod's own gold (measured to the owl's and the Carved Phi's), the others as Display names them */
  var METAL = { royal: [0.72, 0.625, 0.43], champagne: [0.735, 0.665, 0.52], antique: [0.655, 0.525, 0.315], silver: [0.70, 0.69, 0.665] };
  /* 9.18 (1 January 2027): the metal chosen on any head (instruments/metal.py): in Ingenium the astrolabe takes the pictures' gold, by Day and by
     Night, or their silver (measured against Lector's instruments in the gold she approved) */
  var ING_METAL = { gold: { day: [0.74, 0.60, 0.30], night: [0.71, 0.63, 0.43] }, silver: { day: [0.675, 0.68, 0.71], night: [0.66, 0.665, 0.705] } };
  function lookOf(o) { var k = o.app === "ing" ? "ing" : (o.pal === "blush" ? "blush" : "sky"); return LOOK[k][o.night ? "night" : "day"]; }

  /* ================= the world the gold mirrors ================= */
  /* as the tripod's room (tripod3d.js): a bright sky above, a large window above on the left whose reflection is a crisp pane, a slim light on
     the right and the thin dark horizon line that gives polished metal its definition; here the sky is the astrolabe's own (each palette's),
     and below it a sea of soft cloud by day, by night the deep sky lit warm in front by the Sun's own light. By day the gold never darkens. */
  var L0 = nrm([-0.5, -0.62, 0.6]), E1 = nrm([-L0[2], 0, L0[0]]), E2 = cross(L0, E1);
  function win(x, y, z) {   /* x right, y DOWN, z towards the eye */
    var on = (x * L0[0] + y * L0[1] + z * L0[2]) >= 0.6 ? 1 : 0;
    var a = Math.abs(x * E1[0] + y * E1[1] + z * E1[2]), b = Math.abs(x * E2[0] + y * E2[1] + z * E2[2]);
    return on * (1 - S(0.17, 0.215, a)) * (1 - S(0.25, 0.3, b));
  }
  function adiff(a, b) { var d0 = Math.abs(a - b) % (Math.PI * 2); return d0 > Math.PI ? Math.PI * 2 - d0 : d0; }
  function pool(a, c0, w) { var q = adiff(a, c0) / w; return Math.exp(-q * q); }
  function envTex(L, night, cool) {
    var Wd = 1024, Hd = 512, d = new Float32Array(Wd * Hd * 4), px, py;
    var top = rgb(L.top), low = rgb(L.low), mid = rgb(L.mid), rimc = rgb(L.rimC);
    var floorDay = mix3(low, [1, 0.985, 0.95], 0.45), deep = mix3(top, [0, 0, 0], 0.35);
    var lamp = cool ? [0.9, 0.93, 1.0] : [1.0, 0.8, 0.56];   /* by night, the warm lamplight of a study (for silver, cool moonlight) */
    for (py = 0; py < Hd; py++) for (px = 0; px < Wd; px++) {
      /* this texel's direction as three.js reads an equirectangular picture (tested): x right, y up, z towards the eye */
      var u = (px + 0.5) / Wd, v = (py + 0.5) / Hd, a = (u - 0.5) * 2 * Math.PI, th = (v - 0.5) * Math.PI;
      var x = Math.cos(th) * Math.cos(a), y = Math.sin(th), z = Math.cos(th) * Math.sin(a), c;
      if (y >= 0) {
        var t = Math.pow(Math.min(1, y), 0.55);
        c = t < 0.5 ? mix3(low, mid, t * 2) : mix3(mid, top, (t - 0.5) * 2);
        if (!night) c = [c[0] * 1.02, c[1] * 1.02, c[2] * 1.02];
        else {
          c = [c[0] * 1.3 + 0.015, c[1] * 1.3 + 0.015, c[2] * 1.3 + 0.025];
          /* lamplight low in the sky behind and beside the instrument, in soft pools: the plate's gold catches it */
          var el = Math.asin(Math.min(1, y)), band = Math.exp(-Math.pow((el - 0.36) / 0.22, 2));
          var pl = 0.3 + 0.7 * Math.max(pool(a, -1.57, 0.5), 0.85 * pool(a, -2.45, 0.42), 0.9 * pool(a, -0.65, 0.42), 0.55 * pool(a, 0.4, 0.5), 0.55 * pool(a, 2.75, 0.5), 0.85 * pool(a, 1.57, 0.62));
          var wv = band * pl * 0.95; c = [c[0] + lamp[0] * wv, c[1] + lamp[1] * wv, c[2] + lamp[2] * wv];
        }
      } else {
        var dn = Math.min(1, -y / 0.8);
        if (!night) c = mix3(floorDay, [0.6, 0.585, 0.56], S(0.0, 1.0, dn) * 0.5);
        else {
          c = mix3(mix3(low, deep, 0.4), deep, dn);
          /* warm light in front, below the eye: the drum's gold numerals catch it */
          var wf = Math.exp(-(x * x * 0.8 + (z - 0.7) * (z - 0.7) * 1.2)) * (1 - S(0.0, 1.0, dn) * 0.45), wl = 0.2 * (1 - dn * 0.5);
          c = [c[0] + lamp[0] * (1.15 * wf + wl), c[1] + lamp[1] * (1.15 * wf + wl), c[2] + lamp[2] * (1.15 * wf + wl)];
        }
      }
      /* the thin dark horizon (not behind the eye) */
      /* (9 December 2026) by day finer and darker than before: the line that gives polished gold its edge */
      var hz = (1 - S(night ? 0.012 : 0.006, night ? 0.07 : 0.042, Math.abs(y))) * (1 - S(0.5, 0.82, z));
      var hd = night ? [0.02, 0.02, 0.03] : mix3(top, [0.16, 0.16, 0.2], 0.72);
      c = mix3(c, hd, hz * (night ? 0.8 : 0.86));
      if (!night) {
        /* two dark flags standing at the sides, as a photographer sets them beside polished metal: the drum and the limb carry a dark
           band on each flank, so the gold reads round and deep rather than flat and pale */
        var fa = Math.max(1 - S(0.15, 0.23, adiff(a, 0)), 1 - S(0.15, 0.23, adiff(a, Math.PI))) * S(-0.66, -0.5, y) * (1 - S(0.36, 0.5, y));
        c = mix3(c, mix3(top, [0.1, 0.1, 0.13], 0.82), fa * 0.74);
        /* a warm wall behind, low in the sky: the plate's engraving mirrors it, so its lines read as gold on the pale enamel */
        var wb = pool(a, -Math.PI / 2, 0.85) * S(0.03, 0.14, y) * (1 - S(0.42, 0.68, y));
        c = mix3(c, cool ? [0.78, 0.79, 0.82] : [0.84, 0.7, 0.48], wb * 0.4);
      }
      /* the window above on the left and the slim light on the right (y down for the painter's function) */
      var k = win(x, -y, z), wi = night ? 0.85 : 1.35;
      c = night ? [c[0] + k * wi * lamp[0], c[1] + k * wi * lamp[1], c[2] + k * wi * lamp[2]] : [c[0] + k * wi, c[1] + k * wi, c[2] + k * wi * 1.02];
      var fs = S(0.55, 0.72, x) * (1 - S(0.25, 0.5, Math.abs(y - 0.1))), fi = night ? 0.4 : 0.55;
      c = night ? [c[0] + fs * fi * rimc[0], c[1] + fs * fi * rimc[1], c[2] + fs * fi * rimc[2]] : [c[0] + fs * fi, c[1] + fs * fi, c[2] + fs * fi];
      /* behind the eye, a softer middle */
      /* behind the eye: by day a softer middle; by night a broad warm lamp behind the viewer, so that gold turned to the eye stays gold */
      if (!night) { var cam = S(0.88, 0.975, z) * 0.55; c = mix3(c, [0.62, 0.62, 0.645], cam); }
      else { var fr = S(0.12, 0.78, z) * S(-0.22, 0.02, y) * (1 - S(0.62, 0.86, y)); c = mix3(c, cool ? [0.9, 0.92, 0.97] : [0.97, 0.79, 0.57], fr * 0.88); }
      var i = (py * Wd + px) * 4; d[i] = Math.max(0, c[0]); d[i + 1] = Math.max(0, c[1]); d[i + 2] = Math.max(0, c[2]); d[i + 3] = 1;
    }
    var tex = new THREE.DataTexture(d, Wd, Hd, THREE.RGBAFormat, THREE.FloatType);
    tex.mapping = THREE.EquirectangularReflectionMapping; tex.magFilter = THREE.LinearFilter; tex.minFilter = THREE.LinearFilter; tex.flipY = false; tex.needsUpdate = true;
    return tex;
  }

  /* ================= pictures drawn for the enamels and the engraving ================= */
  /* every engraved surface is one picture of three layers: red its relief (raised gold, sunk lines), green where it is gold, blue the enamel's
     own cloud; the enamel's colour and the metal's are given apart (so a look changes them without drawing again) */
  function layers(w, h) {
    function c() { var e = D.createElement("canvas"); e.width = w; e.height = h; var x = e.getContext("2d"); return { c: e, x: x }; }
    return { w: w, h: h, R: c(), G: c(), B: c() };
  }
  function merge(Lr, baseR, kr, wrap) {
    var w = Lr.w, h = Lr.h, out = D.createElement("canvas"); out.width = w; out.height = h; var ox = out.getContext("2d");
    var r = Lr.R.x.getImageData(0, 0, w, h).data, g = Lr.G.x.getImageData(0, 0, w, h).data, b = Lr.B.x.getImageData(0, 0, w, h).data;
    var im = ox.createImageData(w, h), o = im.data, kl = kr ? keyline(g, w, h, kr, wrap) : null;
    var base = baseR == null ? 128 : baseR;
    for (var i = 0, p = 0; i < o.length; i += 4, p++) { o[i] = Math.round(base + r[i] * (255 - base) / 255); o[i + 1] = g[i];
      var bv = b[i + 3] ? b[i] : 128; if (kl && kl[p] > 14) bv = Math.round(58 * (1 - kl[p] / 255)); o[i + 2] = bv; o[i + 3] = 255; }
    ox.putImageData(im, 0, 0); return out;
  }
  /* the keyline (9 December 2026): where the enamel meets the gold, a fine dark line in the enamel, as the wall of a champlevé cell shades
     the enamel beside it; by day it is what lets the gold letters and lines stand clear of a pale enamel. It is the gold's own mask spread
     by a few texels (a box blur run twice each way), less the gold itself, written into the blue layer below the enamel's cloud (which
     never falls under 73 of 255), so the shader can tell the two apart */
  function keyline(g, w, h, rad, wrap) {
    var n = w * h, a = new Float32Array(n), t = new Float32Array(n), i;
    for (i = 0; i < n; i++) a[i] = g[i * 4] / 255;
    function pass(src, dst, across) {
      var len = across ? w : h, lines = across ? h : w, step = across ? 1 : w, k = 1 / (2 * rad + 1), L, j, q;
      for (L = 0; L < lines; L++) { var o0 = across ? L * w : L, sum = 0;
        for (q = -rad; q <= rad; q++) { j = q; if (j < 0) j = (across && wrap) ? j + len : 0; if (j >= len) j = (across && wrap) ? j - len : len - 1; sum += src[o0 + j * step]; }
        for (j = 0; j < len; j++) { dst[o0 + j * step] = sum * k;
          var jo = j - rad, ji = j + rad + 1;
          if (jo < 0) jo = (across && wrap) ? jo + len : 0; if (ji >= len) ji = (across && wrap) ? ji - len : len - 1;
          sum += src[o0 + ji * step] - src[o0 + jo * step]; } }
    }
    pass(a, t, true); pass(t, a, false); pass(a, t, true); pass(t, a, false);
    var out = new Uint8ClampedArray(n);
    for (i = 0; i < n; i++) { var gv = g[i * 4] / 255; out[i] = Math.round(255 * Math.max(0, Math.min(1, a[i] * 2.6) * (1 - gv))); }
    return out;
  }
  function noise2(n, P, seed) {   /* smooth value noise that meets itself at every edge */
    var s = seed || 7; function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    var L = new Float32Array(P * P); for (var q = 0; q < P * P; q++) L[q] = rnd();
    return function (x, y) { var fx = x * P / n, fy = y * P / n, x0 = Math.floor(fx), y0 = Math.floor(fy), tx = fx - x0, ty = fy - y0;
      tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty); var x1 = (x0 + 1) % P, y1 = (y0 + 1) % P; x0 = ((x0 % P) + P) % P; y0 = ((y0 % P) + P) % P;
      var a = L[y0 * P + x0], b = L[y0 * P + x1], c = L[y1 * P + x0], d = L[y1 * P + x1]; return a + (b - a) * tx + (c - a) * ty + (a - b - c + d) * tx * ty; };
  }
  function cloud(Lr, scale, seed) {   /* the enamel's own slow cloud, in blue */
    var w = Lr.w, h = Lr.h, x = Lr.B.x, im = x.createImageData(w, h), d = im.data;
    var n1 = noise2(w, Math.max(2, Math.round(4 * scale)), seed), n2 = noise2(w, Math.max(3, Math.round(13 * scale)), seed + 5);
    for (var j = 0; j < h; j++) for (var i = 0; i < w; i++) { var v = 128 + 70 * (n1(i, j * w / h) - 0.5) + 40 * (n2(i, j * w / h) - 0.5), o = (j * w + i) * 4;
      d[o] = d[o + 1] = d[o + 2] = v; d[o + 3] = 255; }
    x.putImageData(im, 0, 0);
  }
  function both(Lr, fn) {   /* draw the same line in gold (green) and raised (red) */
    Lr.G.x.save(); Lr.R.x.save(); fn(Lr.G.x, 1); fn(Lr.R.x, 0); Lr.G.x.restore(); Lr.R.x.restore();
  }

  /* the plate: almucantars of a latitude of 40 degrees (a stereographic projection, as a real plate is cut), the tropics and the equator,
     the five rails' grooves, a rosette round the heart */
  function platePic(R, rails) {
    var n = 2048, Lr = layers(n, n), c = n / 2, k = (n / 2) / R;
    [Lr.R.x, Lr.G.x].forEach(function (x) { x.fillStyle = "#000"; x.fillRect(0, 0, n, n); });
    cloud(Lr, 1, 3);
    var Req = R / Math.tan((90 + 23.44) / 2 * Math.PI / 180), phi = 40 * Math.PI / 180;
    function circ(x, cx, cy, r, wpx) { x.beginPath(); x.arc(c + cx * k, c - cy * k, r * k, 0, Math.PI * 2); x.lineWidth = wpx; x.stroke(); }
    both(Lr, function (x, gold) {
      x.strokeStyle = "#fff"; x.save(); x.beginPath(); x.arc(c, c, R * k - 2, 0, Math.PI * 2); x.clip();
      /* the equator and the tropics, full circles */
      circ(x, 0, 0, Req, 6.5); circ(x, 0, 0, Req * Math.tan((90 - 23.44) / 2 * Math.PI / 180), 5.5);
      /* almucantars, from the horizon up every 6 degrees, finer as they climb */
      for (var a = 0; a <= 84; a += 6) { var hA = a * Math.PI / 180, den = Math.sin(phi) + Math.sin(hA);
        circ(x, 0, -Req * Math.cos(phi) / den, Req * Math.cos(hA) / den, a === 0 ? 6.5 : (a % 18 === 0 ? 4.4 : 3)); }
      /* the rosette round the heart */
      for (var i = 0; i < 32; i++) { var t = i / 32 * Math.PI * 2, r0 = 0.19, r1 = i % 2 ? 0.27 : 0.33;
        x.beginPath(); x.moveTo(c + Math.cos(t - 0.05) * r0 * k, c + Math.sin(t - 0.05) * r0 * k); x.lineTo(c + Math.cos(t) * r1 * k, c + Math.sin(t) * r1 * k);
        x.lineTo(c + Math.cos(t + 0.05) * r0 * k, c + Math.sin(t + 0.05) * r0 * k); x.lineWidth = 2.6; x.stroke(); }
      circ(x, 0, 0, 0.19, 4); circ(x, 0, 0, 0.35, 3.4);
      x.restore();
      /* the plate's own border */
      circ(x, 0, 0, R - 0.008, 14);
    });
    var out = merge(Lr, 90, 2, false);
    /* the grooves, cut after the merge: darker relief beside each rail */
    var ox = out.getContext("2d"); ox.globalCompositeOperation = "source-over";
    rails.forEach(function (r) { ox.strokeStyle = "rgba(20,0,128,1)"; ox.lineWidth = 7; ox.beginPath(); ox.arc(c, c, r * k, 0, Math.PI * 2); ox.stroke(); });
    return out;
  }

  /* the ring of the zodiac, unrolled: u goes round the ring, v from its inner edge (bottom of the picture) to its outer (top) */
  var SIGNS = ["ARIES", "TAURUS", "GEMINI", "CANCER", "LEO", "VIRGO", "LIBRA", "SCORPIO", "SAGITTARIUS", "CAPRICORNUS", "AQUARIUS", "PISCES"];
  var SERIF = "'Home Cormorant', 'Cormorant Garamond', Cormorant, 'Iowan Old Style', Palatino, 'Palatino Linotype', 'Book Antiqua', Georgia, 'DejaVu Serif', serif";
  function bandPic() {
    var w = 4096, h = 256, Lr = layers(w, h);
    [Lr.R.x, Lr.G.x].forEach(function (x) { x.fillStyle = "#000"; x.fillRect(0, 0, w, h); });
    cloud(Lr, 2, 11);
    both(Lr, function (x) {
      x.fillStyle = "#fff"; x.strokeStyle = "#fff";
      /* its edges */
      x.fillRect(0, 0, w, 7); x.fillRect(0, h - 7, w, 7); x.fillRect(0, 62, w, 3); x.fillRect(0, h - 70, w, 3);
      /* the degree scale, at the outer edge */
      for (var dg = 0; dg < 360; dg++) { var X = dg / 360 * w, L = dg % 10 === 0 ? 50 : dg % 5 === 0 ? 36 : 22, Wd = dg % 10 === 0 ? 4 : 2.4; x.fillRect(X - Wd / 2, 7, Wd, L); }
      /* the signs' dividers and names; tops toward the centre, so the near side reads upright */
      for (var s = 0; s < 12; s++) { var X0 = s / 12 * w; x.fillRect(X0 - 2.5, 0, 5, h);
        x.save(); x.translate(X0 + w / 24, (62 + h - 70) / 2 + 2); x.scale(1, -1);
        x.font = "600 64px " + SERIF; x.textAlign = "center"; x.textBaseline = "middle";
        var name = SIGNS[s], spread = Math.min(1, 290 / Math.max(1, x.measureText(name).width)); x.scale(spread, 1);
        x.fillText(name, 0, 0); x.lineWidth = 2.4; x.strokeText(name, 0, 0); x.restore();
      }
      /* little stars at each fifteen degrees, beside the inner edge */
      for (var q = 0; q < 24; q++) { var Xs = (q + 0.5) / 24 * w; x.beginPath(); for (var p = 0; p < 8; p++) { var rr = p % 2 ? 3 : 9, tt = p / 8 * Math.PI * 2;
        x.lineTo(Xs + Math.cos(tt) * rr, h - 38 + Math.sin(tt) * rr); } x.closePath(); x.fill(); }
    });
    return merge(Lr, 100, 2, true);
  }
  /* the drum's band: the hours, I to XXIV, between two fine borders */
  var HOURS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV"];
  function drumPic() {
    var w = 4096, h = 128, Lr = layers(w, h);
    [Lr.R.x, Lr.G.x].forEach(function (x) { x.fillStyle = "#000"; x.fillRect(0, 0, w, h); });
    cloud(Lr, 3, 17);
    both(Lr, function (x) {
      x.fillStyle = "#fff"; x.strokeStyle = "#fff"; x.lineWidth = 2.2; x.fillRect(0, 8, w, 4); x.fillRect(0, h - 12, w, 4);
      x.font = "600 58px " + SERIF; x.textAlign = "center"; x.textBaseline = "middle";
      for (var i = 0; i < 24; i++) { var X = (i + 0.5) / 24 * w; x.fillText(HOURS[i], X, h / 2 + 3); x.strokeText(HOURS[i], X, h / 2 + 3);
        var Xd = (i + 1) / 24 * w; x.beginPath(); x.moveTo(Xd, h / 2 - 12); x.lineTo(Xd + 8, h / 2 + 2); x.lineTo(Xd, h / 2 + 16); x.lineTo(Xd - 8, h / 2 + 2); x.closePath(); x.fill(); }
    });
    return merge(Lr, 100, 2, true);
  }
  /* the globe: gold lands on the sea's enamel, the meridians and parallels in fine gold */
  function globePic(land) {
    var w = 1024, h = 512, Lr = layers(w, h);
    Lr.R.x.fillStyle = "#000"; Lr.R.x.fillRect(0, 0, w, h); Lr.G.x.fillStyle = "#000"; Lr.G.x.fillRect(0, 0, w, h);
    cloud(Lr, 2, 23);
    if (land) { Lr.G.x.drawImage(land, 0, 0, w, h); Lr.R.x.filter = "blur(2px)"; Lr.R.x.drawImage(land, 0, 0, w, h); Lr.R.x.filter = "none"; }
    both(Lr, function (x) { x.strokeStyle = "#fff"; x.globalAlpha = 0.85;
      for (var m = 0; m < 12; m++) { var X = m / 12 * w; x.lineWidth = 1.6; x.beginPath(); x.moveTo(X, 0); x.lineTo(X, h); x.stroke(); }
      for (var p = 1; p < 6; p++) { var Y = p / 6 * h; x.lineWidth = p === 3 ? 2.6 : 1.6; x.beginPath(); x.moveTo(0, Y); x.lineTo(w, Y); x.stroke(); }
      x.globalAlpha = 1; });
    return merge(Lr, 70, 1, true);
  }
  /* the stones' own markings: lapis with its specks of gold pyrite, carnelian with its bands */
  function stonePic(kind) {
    var n = 256, Lr = layers(n, n), i, j;
    Lr.R.x.fillStyle = "#000"; Lr.R.x.fillRect(0, 0, n, n); Lr.G.x.fillStyle = "#000"; Lr.G.x.fillRect(0, 0, n, n);
    var nb = noise2(n, 5, kind === "lapis" ? 31 : 37), nf = noise2(n, 17, kind === "lapis" ? 41 : 43), im = Lr.B.x.createImageData(n, n), d = im.data;
    for (j = 0; j < n; j++) for (i = 0; i < n; i++) { var o = (j * n + i) * 4, v;
      if (kind === "lapis") v = 128 + 90 * (nb(i, j) - 0.5) + 60 * (nf(i, j) - 0.5);
      else v = 128 + 110 * Math.sin((j / n * 9 + nb(i, j) * 3.2) * Math.PI) * 0.5 + 40 * (nf(i, j) - 0.5);
      d[o] = d[o + 1] = d[o + 2] = Math.max(0, Math.min(255, v)); d[o + 3] = 255; }
    Lr.B.x.putImageData(im, 0, 0);
    if (kind === "lapis") { var s = 5; function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
      both(Lr, function (x) { x.fillStyle = "#fff"; for (var k = 0; k < 140; k++) { x.globalAlpha = 0.6 + 0.4 * rnd(); x.beginPath(); x.arc(rnd() * n, rnd() * n, 0.6 + rnd() * 1.6, 0, 6.2832); x.fill(); } x.globalAlpha = 1; }); }
    return merge(Lr, 110);
  }
  /* the Moon: a pearl with its seas in soft grey and a scatter of small craters */
  function moonPic() {
    var w = 512, h = 256, c = D.createElement("canvas"); c.width = w; c.height = h; var x = c.getContext("2d"), im = x.createImageData(w, h), d = im.data;
    var n1 = noise2(w, 6, 53), n2 = noise2(w, 19, 59);
    for (var j = 0; j < h; j++) for (var i = 0; i < w; i++) { var o = (j * w + i) * 4, m = n1(i, j * 2) * 0.75 + n2(i, j * 2) * 0.25, sea = S(0.5, 0.68, m) * 0.3, v = 1 - sea;
      d[o] = 246 * v + 30 * sea; d[o + 1] = 242 * v + 30 * sea; d[o + 2] = 234 * v + 44 * sea; d[o + 3] = 255; }
    x.putImageData(im, 0, 0);
    var s = 61; function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var k = 0; k < 46; k++) { var cx = rnd() * w, cy = h * (0.15 + rnd() * 0.7), r = 1.5 + Math.pow(rnd(), 2.2) * 9;
      x.strokeStyle = "rgba(118,112,110,0.32)"; x.lineWidth = Math.max(1, r * 0.28); x.beginPath(); x.ellipse(cx, cy, r, r * 0.92, 0, 0, 6.2832); x.stroke();
      x.fillStyle = "rgba(255,255,255,0.16)"; x.beginPath(); x.ellipse(cx - r * 0.2, cy - r * 0.2, r * 0.55, r * 0.5, 0, 0, 6.2832); x.fill(); }
    return c;
  }
  /* the Sun's gold, lightly hammered so that it catches the light in many small facets */
  function hammerPic() {
    var w = 256, h = 128, c = D.createElement("canvas"); c.width = w; c.height = h; var x = c.getContext("2d");
    x.fillStyle = "#808080"; x.fillRect(0, 0, w, h);
    var s = 71; function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var k = 0; k < 420; k++) { var cx = rnd() * w, cy = rnd() * h, r = 2 + rnd() * 4.5, g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
      g.addColorStop(0, "rgba(40,40,40,0.5)"); g.addColorStop(1, "rgba(128,128,128,0)"); x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, 6.2832); x.fill(); }
    return c;
  }
  function tex(cv, aniso, wrap) {
    var t = new THREE.CanvasTexture(cv); t.anisotropy = aniso || 1; if (wrap) { t.wrapS = THREE.RepeatWrapping; }
    t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; return t;
  }

  /* ================= materials ================= */
  /* engraved enamel and gold in one: the picture's green says where it is gold, its red is the relief, its blue the enamel's cloud */
  function maskMat(pic, o) {
    var m = new THREE.MeshStandardMaterial({ map: pic, bumpMap: pic, bumpScale: o.bump || 0.0, metalness: 1, roughness: 1 });
    var u = { cEnamel: { value: new THREE.Color(o.enamel || "#ffffff") }, cGold: { value: new THREE.Color() }, eRough: { value: o.eRough != null ? o.eRough : 0.3 },
      gRough: { value: o.gRough != null ? o.gRough : 0.16 }, vAmt: { value: o.vAmt != null ? o.vAmt : 0.1 }, gLo: { value: o.gLo != null ? o.gLo : 0.5 },
      eGlow: { value: 0 }, eDiff: { value: 1 }, kAmt: { value: 0.4 }, gSpec: { value: 1 } };
    m.userData.u = u;
    m.onBeforeCompile = function (sh) {
      for (var k in u) sh.uniforms[k] = u[k];
      sh.fragmentShader = sh.fragmentShader
        .replace("#include <common>", "#include <common>\nuniform vec3 cEnamel;\nuniform vec3 cGold;\nuniform float eRough;\nuniform float gRough;\nuniform float vAmt;\nuniform float gLo;\nuniform float eGlow;\nuniform float eDiff;\nuniform float kAmt;\nuniform float gSpec;\nfloat mG;")
        /* by day the bright sky floods a pale enamel to white: only the enamel's share of the light is softened (the gold has none, being metal),
           so the enamel keeps its own colour and the engraved gold stands clear of it */
        .replace("#include <lights_fragment_end>", "#include <lights_fragment_end>\nreflectedLight.indirectDiffuse *= mix( eDiff, 1.0, mG );\nreflectedLight.directDiffuse *= mix( mix( eDiff, 1.0, 0.35 ), 1.0, mG );\nreflectedLight.indirectSpecular *= mix( 1.0, gSpec, mG );")
        .replace("#include <map_fragment>", "vec4 mk = texture2D( map, vUv ); mG = smoothstep( gLo - 0.18, gLo + 0.18, mk.g );\n" +
          "float kl = 1.0 - smoothstep( 0.02, 0.24, mk.b ); float cb = max( mk.b, 0.29 );\n" +
          "diffuseColor.rgb = mix( cEnamel * ( 1.0 + vAmt * ( cb - 0.5 ) * 2.0 ) * ( 1.0 - kAmt * kl ), cGold, mG );")
        .replace("#include <roughnessmap_fragment>", "float roughnessFactor = mix( eRough, gRough, mG );")
        .replace("#include <metalnessmap_fragment>", "float metalnessFactor = mG;")
        /* by night an enamel may hold a little of its own light (the globe's sea), never the gold */
        .replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb * eGlow * ( 1.0 - mG );");
    };
    m.customProgramCacheKey = function () { return "opesMask"; };
    return m;
  }

  /* ================= the instrument ================= */
  var R_OUT = 1.6, R_PLATE = 1.1;
  var RAILS = [0.42, 0.55, 0.68, 0.81, 0.94];
  /* the five programs (HEADS in Opes, 8.47: MPFB rides with Blender, so it is not a planet): each a planet on its own rail, its pin's height, its size, its pace (seconds a turn), where it starts.
     The planets ride just above the plate; they pass one another, spin, and some carry a moon or a ring */
  var BODIES = [
    { id: "blender", kind: "sun", rail: 2, h: 0.034, r: 0.084, per: 29, a0: 3.75, spin: 0.55, tilt: 0.3 },
    { id: "inkscape", kind: "moon", rail: 0, h: 0.016, r: 0.058, per: 16, a0: 0.6, spin: 0.9, tilt: 0.42 },
    { id: "gimp", kind: "lapis", rail: 1, h: 0.016, r: 0.055, per: 22, a0: 2.3, spin: 1.1, tilt: 0.36, sat: { r: 0.013, d: 0.04, per: 3.6, inc: 0.38, mat: "gold" } },
    { id: "krita", kind: "carnelian", rail: 3, h: 0.018, r: 0.057, per: 37, a0: 5.15, spin: 1.0, tilt: 0.62, sat: { r: 0.012, d: 0.044, per: 4.8, inc: -0.32, mat: "pearl" } },
    { id: "ffmpeg", kind: "stone", rail: 4, h: 0.016, r: 0.059, per: 47, a0: 1.3, spin: 0.8, tilt: 0.3, ring: true }
  ];

  function lathe(pts, seg, mat) { return new THREE.Mesh(latheGeo(pts, seg), mat); }
  function latheGeo(pts, seg) { return new THREE.LatheGeometry(pts.map(function (p) { return new THREE.Vector2(p[0], p[1]); }), seg || 256); }
  /* many small pieces of one metal drawn as one: fewer draws, a cooler device */
  function part(g, pos, rot, outerY) {
    var o = new THREE.Object3D(); o.position.set(pos[0], pos[1], pos[2]); if (rot) o.rotation.set(rot[0], rot[1], rot[2]); o.updateMatrix();
    var m = o.matrix.clone(); if (outerY) m.premultiply(new THREE.Matrix4().makeRotationY(outerY)); return { g: g, m: m };
  }
  function merged(parts) {
    var pos = [], nor = [], uvs = [];
    parts.forEach(function (p) { var g = (p.g.index ? p.g.toNonIndexed() : p.g.clone()); g.applyMatrix4(p.m); var at = g.attributes;
      pos.push(at.position.array); nor.push(at.normal.array); uvs.push(at.uv ? at.uv.array : new Float32Array(at.position.count * 2)); g.dispose(); });
    function cat(list, n) { var len = 0, o = 0; list.forEach(function (l) { len += l.length; }); var out = new Float32Array(len); list.forEach(function (l) { out.set(l, o); o += l.length; }); return new THREE.BufferAttribute(out, n); }
    var G = new THREE.BufferGeometry(); G.setAttribute("position", cat(pos, 3)); G.setAttribute("normal", cat(nor, 3)); G.setAttribute("uv", cat(uvs, 2)); G.computeBoundingSphere(); return G;
  }
  function ringUV(geo, r0, r1, flipU) {   /* a ring's picture laid round it: u round, v from the inner edge out */
    var p = geo.attributes.position, uv = geo.attributes.uv;
    for (var i = 0; i < p.count; i++) { var x = p.getX(i), y = p.getY(i), a = Math.atan2(y, x); if (a < 0) a += Math.PI * 2;
      var u = a / (Math.PI * 2); uv.setXY(i, flipU ? 1 - u : u, (Math.sqrt(x * x + y * y) - r0) / (r1 - r0)); }
    uv.needsUpdate = true; return geo;
  }

  /* ================= the press: Ingenium's own feel =================
     Her words (9 December 2026): "I really want the animations and clicking sounds to be that of the apps and not this weird chirpy and hollow
     clicks. I want the digital fidget toy animation and effect". And before (the same day): "the clicking does not have the signature heavy
     sink and animations from Ingenium and Phaistos that I love". So each part is pressed as Build's diamond is (r292) and as the Ingenia logos
     are (r402): held, it sinks (seven in a hundred smaller, and down into its seat, in a fifth of a second); let go, it springs back up past
     its place and settles (1.1 s, the diamond's own curve); and with that it plays a flourish, a different one at each press and every seventh
     the grand one, as Home's seal does (r175). A press held for more than half a second gives a full double turn with a glow, as the logos'
     do (r402). The small parts (a planet, the seal) play at the seal's own pace, the globe a little slower, and the whole instrument at the
     diamond's (a stone that fills the head). Calm stretches them as it stretches the engine (13 s to 9); Minimal keeps only the press and its
     sound. Nothing is drawn round a pressed part (no ring, no glow disc): a part's glow is its own light. */
  function bez(x1, y1, x2, y2) { function B(a, b, u) { return 3 * a * u * (1 - u) * (1 - u) + 3 * b * u * u * (1 - u) + u * u * u; }
    return function (x) { if (x <= 0) return 0; if (x >= 1) return 1; var lo = 0, hi = 1, u = x; for (var i = 0; i < 24; i++) { u = (lo + hi) / 2; if (B(x1, x2, u) < x) lo = u; else hi = u; } return B(y1, y2, u); }; }
  var EIO = bez(.42, 0, .58, 1), EGL = bez(.42, 0, .2, 1), ESP = bez(.25, .9, .3, 1), ESPR = bez(.2, .8, .25, 1), EOUT = bez(0, 0, .58, 1);
  function seg(F, x, e) { if (x <= F[0][0]) return F[0][1]; for (var i = 1; i < F.length; i++) { if (x <= F[i][0]) { var a = F[i - 1], b = F[i], u = (x - a[0]) / ((b[0] - a[0]) || 1); return a[1] + (b[1] - a[1]) * e(u); } } return F[F.length - 1][1]; }
  function lin(F, x) { return seg(F, x, function (u) { return u; }); }
  var SMALL = ["spin", "pulse", "hop", "wobble", "twirl", "beat"], LARGE = ["spin", "pulse", "hop", "twirl", "beat"];
  /* a flourish's part in a frame: f gathers scale (sc, and its squash sx and sy), a hop (lift, in the part's own size), turns (yaw about its
     axis, roll about the eye's line, wob a rocking lean) and its own light (glow) */
  function flourishFx(f, F, t, k, big) {
    var e = (t - F.t) / k, d = F.d, n = F.n; if (e < 0) return;
    if (!big) {   /* Home's seal (r175), in seconds; and the logos' held turn (r402) */
      e /= (F.slow || 1); if (e > 1.6) return;
      if (n === "spin" || n === "grand") { f.yaw += d * Math.PI * 2 * ESP(Math.min(1, e / 1.15)); f.sc *= lin([[0, 1], [.35, 1.08], [1, 1]], EIO(Math.min(1, e / 0.9))); }
      if (n === "pulse") f.sc *= lin([[0, 1], [.28, 1.13], [.6, .97], [.8, 1.03], [1, 1]], EOUT(Math.min(1, e / 0.95)));
      if (n === "hop" || n === "grand") { var h = EIO(Math.min(1, e / 0.9)); f.lift += lin([[0, 0], [.12, -.03], [.42, .18], [.7, 0], [.85, .03], [1, 0]], h);
        f.sx *= lin([[0, 1], [.12, 1.06], [.42, .97], [.7, 1.05], [.85, 1], [1, 1]], h); f.sy *= lin([[0, 1], [.12, .92], [.42, 1.04], [.7, .94], [.85, 1], [1, 1]], h); }
      if (n === "wobble") f.wob += d * lin([[0, 0], [.2, 30], [.45, -20], [.68, 11], [.86, -4], [1, 0]], EIO(Math.min(1, e / 1.25))) * Math.PI / 180;
      if (n === "twirl") { var tw = ESPR(Math.min(1, e / 1.1)); f.roll += d * lin([[0, 0], [.45, Math.PI], [.8, Math.PI * 2], [1, Math.PI * 2]], tw); f.sc *= lin([[0, 1], [.45, .9], [.8, 1.04], [1, 1]], tw); }
      if (n === "beat") { var bt = EIO(Math.min(1, e / 1.1)); f.sc *= lin([[0, 1], [.14, 1.3], [.3, 1.04], [.46, 1.24], [.7, 1], [1, 1]], bt); f.glow += lin([[0, 0], [.14, 1], [.3, .35], [.46, .85], [.7, 0], [1, 0]], bt); }
      if (n === "grand") f.glow += lin([[0, 0], [.3, 1], [1, 0]], Math.min(1, e / 1.0));
      if (n === "held") { var hb = EGL(Math.min(1, e / 1.25)); f.yaw += d * Math.PI * 4 * hb; f.sc *= lin([[0, 1], [.25, 1.1], [1, 1]], hb); f.glow += lin([[0, 0], [.3, 1], [1, 0]], Math.min(1, e / 0.9)); }
    } else {      /* Build's diamond (r292), on the engine's own clock */
      if (e > 3.4) return;
      if (n === "spin" || n === "grand" || n === "held") { f.yaw += d * Math.PI * 2 * EGL(Math.min(1, e / 3.0)); f.sc *= lin([[0, 1], [.4, 1.07], [1, 1]], EIO(Math.min(1, e / 2.6))); }
      if (n === "pulse") f.sc *= lin([[0, 1], [.3, 1.08], [.62, .985], [.82, 1.015], [1, 1]], EIO(Math.min(1, e / 2.0)));
      if (n === "hop" || n === "grand") f.lift += lin([[0, 0], [.12, -.03], [.42, .18], [.7, 0], [.85, .03], [1, 0]], EIO(Math.min(1, e / 1.9))) * 1.17;
      if (n === "twirl") { var tw2 = EGL(Math.min(1, e / 3.0)); f.yaw += d * Math.PI * 2 * lin([[0, 0], [.45, .5], [.8, 1], [1, 1]], tw2); f.sc *= lin([[0, 1], [.45, .94], [.8, 1.02], [1, 1]], tw2); }
      if (n === "beat") f.sc *= lin([[0, 1], [.16, 1.12], [.32, 1.02], [.48, 1.09], [.72, 1], [1, 1]], EIO(Math.min(1, e / 2.25)));
      if (n === "held" || n === "grand") f.glow += lin([[0, 0], [.25, 1], [1, 0]], Math.min(1, e / 1.6));
    }
  }

  /* ================= how sharply it draws while it moves =================
     Her words (9 December 2026): "I want the image to be more crisp and have more definition and depth. I want the visuals to look clean and
     crisp especially on Day mode since it looks the most blurry and out of focus there". Measured the same day: while it moved it drew at
     the screen's own points (a pixel ratio of 1), and a sharp screen (two pixels to each point) stretched that picture to twice its size,
     which is the blur; at rest it drew at 2 and was crisp. Now, as Nexus's sphere does (its Pace, and its measure of the graphics chip's
     time), it starts at 1.5 and draws sharper a step at a time while the chip has room (1.75, then 2, never more than the screen has): each
     drawing's time on the chip is measured by a fence the chip passes, at most twice a second. A late picture, or a chip more than a third
     busy, and it steps back at once, and does not try that step again while the page is open. At rest it draws once more at up to 2, as
     before. At most 30 pictures a second, as before. */
  function pace(renderer, dpr) {
    var gl = null; try { gl = renderer.getContext(); } catch (e) { gl = null; }
    var STEPS = [1, 1.25, 1.5, 1.75, 2], top = Math.min(2, dpr || 1), lvl = STEPS.length - 1, fellAt = {}, gaps = [], lastT = 0, at = 0, good = 0, bad = 0, ms = 0, iv = 0, atD = 0, wait = false, probed = 0;
    while (lvl > 0 && STEPS[lvl] > top + 0.001) lvl--;
    /* 8.46: on a sharp screen it never draws below one and a half pixels to each point, however slow the frames */
    var floor = top >= 1.75 ? 2 : 0;
    function drew() {
      var now = performance.now(); if (atD) { var d = Math.min(1000, now - atD); iv = iv ? iv * 0.8 + d * 0.2 : d; } atD = now;
      if (!gl || !gl.fenceSync || wait || now - probed < 500) return;
      var f = null; try { f = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); gl.flush(); } catch (e) { f = null; } if (!f) return; wait = true; probed = now;
      (function look() { var st = 0, t = performance.now() - now; try { st = gl.getSyncParameter(f, gl.SYNC_STATUS); } catch (e) { st = -1; }
        if (st === gl.SIGNALED || st === -1 || t > 300) { try { gl.deleteSync(f); } catch (e) {} wait = false; if (st !== -1) ms = ms ? ms * 0.5 + Math.min(t, 300) * 0.5 : Math.min(t, 300); return; }
        setTimeout(look, 2); })();
    }
    function load() { return iv ? ms / Math.max(16.7, iv) : 0; }
    function tick(now) {
      if (lastT && now - lastT < 400) gaps.push(now - lastT); lastT = now;
      if (gaps.length < 24) return;
      var a = 0, mn = 1e9, late = 0, i; for (i = 0; i < gaps.length; i++) { a += gaps[i]; mn = Math.min(mn, gaps[i]); } a /= gaps.length;
      for (i = 0; i < gaps.length; i++) if (gaps[i] > mn * 1.6) late++;
      /* 8.46, her words (9 December 2026): "The Opes page's 3D header cards' drawing still looks blurry and does not look sharp enough on
         Day mode". Found: it stepped down at frames that came unevenly, or at the chip's time as a fence reported it, and on a Mac
         both happen while the chip has room (the screen gives frames unevenly, and Safari's engine can report a fence late), so it
         drew at one pixel to each point on a screen of two, and the picture was stretched to twice its size: the blur, plainest by
         Day, on the pale sky. Now only frames that truly come slowly (below 25 a second, at two looks in a row, or below 17 at one)
         make it draw less sharply, never below one and a half on a sharp screen */
      gaps = []; var ld = load(), worse = a > 42, much = a > 60;
      if (worse) { good = 0; bad++; if ((much || bad >= 2) && lvl > floor && now - at > 1000) { fellAt[lvl] = now; lvl--; at = now; bad = 0; } }
      else { bad = 0;
        if (a < 38 && lvl < STEPS.length - 1 && STEPS[lvl + 1] <= top + 0.001 && (!fellAt[lvl + 1] || now - fellAt[lvl + 1] > 60000)) {
          if (++good >= 2 && now - at > 2000) { lvl++; at = now; good = 0; } }
        else good = 0; }
    }
    return { drew: drew, tick: tick, ratio: function (dpr) { return Math.max(1, Math.min(STEPS[lvl], dpr || 1, 2)); }, step: function () { return STEPS[lvl]; }, load: load };
  }

  function make(canvas, opts) {
    opts = opts || {};
    var look = { app: "ing", pal: "sky", night: false, metal: "royal" }; for (var k in (opts.look || {})) look[k] = opts.look[k];
    var renderer = new (opts.simple && THREE.WebGL1Renderer ? THREE.WebGL1Renderer : THREE.WebGLRenderer)({ canvas: canvas, antialias: !opts.simple, alpha: true,
      premultipliedAlpha: true, preserveDrawingBuffer: !!opts.keep, powerPreference: "low-power", failIfMajorPerformanceCaveat: !opts.soft });
    var RATIO0 = Math.min(2, W.devicePixelRatio || 1); renderer.setPixelRatio(RATIO0);
    if (!THREE.ShaderChunk.__phxTone) { THREE.ShaderChunk.__phxTone = 1;   /* the tripod's own soft shoulder, the same gold */
      THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace("vec3 CustomToneMapping( vec3 color ) { return color; }",
        "vec3 CustomToneMapping( vec3 v ) { vec3 hi = 0.8 + 0.2 * ( 1.0 - exp( -( v - 0.8 ) * 5.0 ) ); return mix( max( v, 0.0 ), hi, step( 0.8, v ) ); }"); }
    renderer.outputEncoding = THREE.LinearEncoding; renderer.toneMapping = THREE.CustomToneMapping; renderer.toneMappingExposure = 1.0;
    renderer.physicallyCorrectLights = true; renderer.setClearColor(0x000000, 0);
    /* the ring of the zodiac, the drum and the plate are seen at a slant: their pictures filtered at up to 16 samples, so the letters stay crisp */
    var aniso = Math.min(16, renderer.capabilities.getMaxAnisotropy ? renderer.capabilities.getMaxAnisotropy() : 1);
    var scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(27, 1, 0.1, 80);
    var pmrem = new THREE.PMREMGenerator(renderer), envs = {};
    function envFor() { var cool = look.app !== "ing" && look.metal === "silver", key = (look.app === "ing" ? "ing" : look.pal) + (look.night ? "n" : "d") + (cool ? "s" : ""); if (!envs[key]) { var src = envTex(lookOf(look), look.night, cool); envs[key] = pmrem.fromEquirectangular(src).texture; src.dispose(); } return envs[key]; }

    /* --- the materials --- */
    var gold = new THREE.MeshStandardMaterial({ metalness: 1, roughness: 0.085 });
    var goldSoft = new THREE.MeshStandardMaterial({ metalness: 1, roughness: 0.17 });
    var goldDeep = new THREE.MeshStandardMaterial({ metalness: 1, roughness: 0.24 });
    var plateM = maskMat(tex(platePic(R_PLATE, RAILS), aniso), { bump: 0.005, eRough: 0.34, gRough: 0.12, vAmt: 0.1 });
    var bandM = maskMat(tex(bandPic(), aniso, true), { bump: 0.003, eRough: 0.3, gRough: 0.1, vAmt: 0.12 });
    var drumM = maskMat(tex(drumPic(), aniso, true), { bump: 0.0025, eRough: 0.3, gRough: 0.1, vAmt: 0.12 });
    var globeM = maskMat(tex(globePic(opts.land || null), aniso, true), { bump: 0.004, eRough: 0.24, gRough: 0.2, vAmt: 0.16 });
    var lapisM = maskMat(tex(stonePic("lapis"), 1, true), { bump: 0.0, eRough: 0.22, gRough: 0.2, vAmt: 0.3, enamel: "#2a4fa6" });
    var carnM = maskMat(tex(stonePic("carnelian"), 1, true), { bump: 0.0, eRough: 0.16, gRough: 0.2, vAmt: 0.2, enamel: "#cf5a33" });
    carnM.emissive = new THREE.Color("#4a1206"); carnM.emissiveIntensity = 0.5;
    var pearlM = new THREE.MeshPhysicalMaterial({ color: "#f4efe7", roughness: 0.3, metalness: 0, clearcoat: 0.7, clearcoatRoughness: 0.18, emissive: new THREE.Color("#5a524a"), emissiveIntensity: 0 });
    lapisM.emissive = new THREE.Color("#2a4aa8"); lapisM.emissiveIntensity = 0;
    var stoneM = new THREE.MeshPhysicalMaterial({ color: "#9a6ae0", roughness: 0.04, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03, flatShading: true, envMapIntensity: 1.7, emissive: new THREE.Color("#000000"), emissiveIntensity: 0 });
    var sunM = new THREE.MeshStandardMaterial({ metalness: 0.85, roughness: 0.2, bumpMap: tex(hammerPic(), 1, true), bumpScale: 0.004, emissive: new THREE.Color("#ff9a2e"), emissiveIntensity: 0.5 });
    var moonTex = tex(moonPic(), aniso, true);
    var moonM = new THREE.MeshPhysicalMaterial({ color: "#d9d3ca", map: moonTex, roughness: 0.36, metalness: 0, clearcoat: 0.55, clearcoatRoughness: 0.2, emissive: new THREE.Color("#ffffff"), emissiveMap: moonTex, emissiveIntensity: 0 });
    var allGold = [gold, goldSoft, goldDeep, sunM], allMask = [plateM, bandM, drumM, globeM, lapisM, carnM], allEnv = allGold.concat(allMask, [pearlM, stoneM, moonM]);
    /* each planet's own light: the Sun always, the stones a little by night so that their colours read */
    function glowBase(k) { var n = look.night; return k === "sun" ? (n ? 1.0 : 0.42) : k === "carnelian" ? (n ? 0.6 : 0.45) : k === "moon" ? (n ? 0.12 : 0) : k === "lapis" ? (n ? 0.32 : 0) : (n ? 0.3 : 0); }

    /* --- the astrolabe: A floats, and turns and tilts under the hand --- */
    var A = new THREE.Group(); scene.add(A);
    var mater = new THREE.Group(); A.add(mater);
    /* the mater turned on a lathe: the inner limb's rounded rim, the seat of the zodiac ring, the outer limb, the banded drum, the underside
       falling to a finial */
    mater.add(lathe([[1.093, -0.004], [1.096, 0.026], [1.106, 0.042], [1.124, 0.05], [1.142, 0.05], [1.16, 0.043], [1.174, 0.03], [1.18, 0.016], [1.18, 0.012],
      [1.455, 0.012], [1.456, 0.02], [1.462, 0.046], [1.476, 0.068], [1.5, 0.079], [1.54, 0.081], [1.572, 0.076], [1.592, 0.06], [1.603, 0.036], [1.607, 0.0],
      [1.616, -0.011], [1.607, -0.023], [1.594, -0.03], [1.594, -0.104], [1.607, -0.111], [1.616, -0.122], [1.607, -0.134], [1.598, -0.15], [1.57, -0.174],
      [1.5, -0.195], [1.35, -0.214], [1.1, -0.234], [0.8, -0.252], [0.5, -0.266], [0.26, -0.276], [0.13, -0.286], [0.105, -0.3], [0.078, -0.33], [0.052, -0.362],
      [0.03, -0.392], [0.012, -0.408], [0.0, -0.41]].reverse(), 256, gold));
    /* the plate */
    var plate = new THREE.Mesh(new THREE.CircleGeometry(R_PLATE - 0.004, 200), plateM); plate.rotation.x = -Math.PI / 2; mater.add(plate);
    /* the ring of the zodiac */
    var zod = new THREE.Group(); mater.add(zod);   /* the ring of the zodiac and its teeth turn together */
    var band = new THREE.Mesh(ringUV(new THREE.RingGeometry(1.18, 1.456, 360, 1), 1.18, 1.456, false), bandM); band.rotation.x = -Math.PI / 2; band.position.y = 0.017; zod.add(band);
    /* the drum's band of hours */
    var drum = new THREE.Mesh(new THREE.CylinderGeometry(1.5945, 1.5945, 0.074, 256, 1, true), drumM); drum.position.y = -0.067; mater.add(drum);
    /* the teeth: gold points on the ring at each sign's start */
    var toothShape = new THREE.Shape(); toothShape.moveTo(0, -0.03); toothShape.lineTo(0.085, 0); toothShape.lineTo(0, 0.03); toothShape.lineTo(0.012, 0); toothShape.closePath();
    var toothGeo = new THREE.ExtrudeGeometry(toothShape, { depth: 0.006, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 2 });
    var teeth = []; for (var s = 0; s < 12; s++) teeth.push(part(toothGeo, [1.37, 0.02, 0], [-Math.PI / 2, 0, 0], -s / 12 * Math.PI * 2));
    zod.add(new THREE.Mesh(merged(teeth), gold));
    /* the rails, raised gold rings on the plate */
    mater.add(new THREE.Mesh(merged(RAILS.map(function (r) { return part(new THREE.TorusGeometry(r, 0.0048, 8, 256), [0, 0.004, 0], [Math.PI / 2, 0, 0]); })), goldSoft));

    /* the seal on the drum's front: the app's own mark in its enamel, under one slim polished bezel, set flat across the band of hours
       (no beads, no heavy frame); it rises a little under the hand, and its mark turns once when pressed */
    var SEAL_R = 0.066, SEAL_Z = 1.6185, SEAL_Y = -0.067;
    var seal = new THREE.Group(); seal.name = "seal"; seal.position.set(0, SEAL_Y, SEAL_Z); mater.add(seal);
    var sealSpin = new THREE.Group(); seal.add(sealSpin);
    var sealFace = new THREE.MeshStandardMaterial({ metalness: 0.05, roughness: 0.36, emissive: new THREE.Color(1, 1, 1), emissiveIntensity: 0 });
    /* the face: the enamel very slightly domed, as a watch's dial is, its picture laid flat across it */
    var capH = 0.0022, capR = (SEAL_R * SEAL_R + capH * capH) / (2 * capH), faceGeo = new THREE.SphereGeometry(capR, 72, 6, 0, Math.PI * 2, 0, Math.asin(SEAL_R / capR));
    (function () { var p = faceGeo.attributes.position, uv = faceGeo.attributes.uv; for (var i = 0; i < p.count; i++) uv.setXY(i, 0.5 + p.getX(i) / (2 * SEAL_R), 0.5 - p.getZ(i) / (2 * SEAL_R)); uv.needsUpdate = true; })();
    faceGeo.translate(0, 0.0042 - capR, 0); faceGeo.rotateX(Math.PI / 2);
    sealSpin.add(new THREE.Mesh(faceGeo, sealFace));
    /* the bezel: a narrow rounded band of polished gold, its outer wall running back to the drum (walked outer foot, over the crown, to the inner lip) */
    var bezelGeo = latheGeo([[0.0775, -0.0235], [0.0775, 0.0032], [0.0772, 0.0056], [0.0763, 0.0075], [0.0748, 0.0088], [0.0727, 0.0095], [0.0705, 0.0092],
      [0.0686, 0.0082], [0.0672, 0.0066], [0.0663, 0.0047], [0.066, 0.0015]], 128);
    bezelGeo.rotateX(Math.PI / 2); sealSpin.add(new THREE.Mesh(bezelGeo, gold));
    var sealHit = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.05, 24), new THREE.MeshBasicMaterial()); sealHit.rotation.x = Math.PI / 2; sealHit.visible = false; seal.add(sealHit);

    /* the rete: its outer ring, its sixteen star pointers each with a pearl at its tip, its ecliptic ring off the centre; it turns slowly */
    var rete = new THREE.Group(); A.add(rete);
    var rr = new THREE.Mesh(new THREE.TorusGeometry(1.046, 0.0085, 10, 256), gold); rr.rotation.x = Math.PI / 2; rr.scale.z = 0.6; rr.position.y = 0.009; rete.add(rr);
    var ecl = new THREE.Mesh(new THREE.TorusGeometry(0.6, 0.0055, 8, 220), goldSoft); ecl.rotation.x = Math.PI / 2; ecl.position.set(0.0, 0.007, -0.2); rete.add(ecl);
    var bladeShape = new THREE.Shape(); bladeShape.moveTo(0, -0.012); bladeShape.quadraticCurveTo(-0.03, -0.004, -0.058, 0); bladeShape.quadraticCurveTo(-0.03, 0.004, 0, 0.012); bladeShape.closePath();
    var bladeGeo = new THREE.ExtrudeGeometry(bladeShape, { depth: 0.004, bevelEnabled: true, bevelThickness: 0.002, bevelSize: 0.002, bevelSegments: 1 });
    var pearlStud = new THREE.SphereGeometry(0.0078, 12, 10);
    var blades = [], studs = [];
    for (var p = 0; p < 16; p++) { var pa = -(p / 16 * Math.PI * 2 + (p % 3) * 0.05);
      blades.push(part(bladeGeo, [1.044, 0.006, 0], [-Math.PI / 2, 0, 0], pa)); studs.push(part(pearlStud, [1.044 - 0.06, 0.012, 0], null, pa)); }
    rete.add(new THREE.Mesh(merged(blades), gold)); rete.add(new THREE.Mesh(merged(studs), pearlM));

    /* the index on the ring: an alidade's sighted tip, swinging to the planet pointed at */
    var index = new THREE.Group(); A.add(index);
    var ixShape = new THREE.Shape(); ixShape.moveTo(1.47, -0.028); ixShape.lineTo(1.2, -0.012); ixShape.lineTo(1.15, 0); ixShape.lineTo(1.2, 0.012); ixShape.lineTo(1.47, 0.028); ixShape.closePath();
    var ix = new THREE.Mesh(new THREE.ExtrudeGeometry(ixShape, { depth: 0.006, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 2 }), gold);
    ix.rotation.x = -Math.PI / 2; ix.position.y = 0.03; index.add(ix);
    var vane = new THREE.Mesh(new THREE.BoxGeometry(0.008, 0.07, 0.05), gold); vane.position.set(1.42, 0.07, 0); index.add(vane);
    var knob = new THREE.Mesh(new THREE.SphereGeometry(0.012, 14, 10), gold); knob.position.set(1.42, 0.11, 0); index.add(knob);

    /* the heart: a gold pedestal, the globe in its enamel, a meridian ring */
    var heart = new THREE.Group(); A.add(heart);
    heart.add(lathe([[0.172, 0.0], [0.17, 0.012], [0.14, 0.02], [0.125, 0.034], [0.08, 0.046], [0.058, 0.064], [0.056, 0.078], [0.07, 0.088], [0.1, 0.095], [0.118, 0.1],
      [0.122, 0.104], [0.112, 0.106], [0.06, 0.096], [0.0, 0.092]], 128, gold));
    var tilt = new THREE.Group(); tilt.position.y = 0.39; tilt.rotation.z = 0.41; heart.add(tilt);
    var globe = new THREE.Mesh(new THREE.SphereGeometry(0.3, 112, 72), globeM); tilt.add(globe);
    var mer = new THREE.Mesh(new THREE.TorusGeometry(0.33, 0.0065, 10, 160), gold); mer.rotation.y = 0.5; tilt.add(mer);
    [-1, 1].forEach(function (sg) { var kb = new THREE.Mesh(new THREE.SphereGeometry(0.014, 14, 10), gold); kb.position.y = sg * 0.33; tilt.add(kb); });
    var globeHit = new THREE.Mesh(new THREE.SphereGeometry(0.34, 20, 14), new THREE.MeshBasicMaterial()); globeHit.visible = false; tilt.add(globeHit);

    /* the planets: each rides its rail on a small gold dish, on a slender pin with a knop, held in a tulip collet; the jewels in four fine claws */
    var dishGeo = latheGeo([[0.031, 0.0], [0.031, 0.0032], [0.0275, 0.006], [0.019, 0.0078], [0.0115, 0.0098], [0.0078, 0.0145], [0.0, 0.016]], 48);
    var pinGeo = new THREE.CylinderGeometry(0.0024, 0.0036, 1, 12, 1, true), knopGeo = new THREE.SphereGeometry(0.0058, 16, 12);
    var bodies = BODIES.map(function (B, i) {
      var g = new THREE.Group(), r = RAILS[B.rail], R = B.r; A.add(g);
      var carriage = new THREE.Group(); g.add(carriage); carriage.position.x = r;
      carriage.add(new THREE.Mesh(dishGeo, gold));
      var stemG = new THREE.Group(); carriage.add(stemG);
      var pin = new THREE.Mesh(pinGeo, gold); pin.position.y = 0.5; stemG.add(pin);
      var knop = new THREE.Mesh(knopGeo, gold); carriage.add(knop);
      var top = new THREE.Group(); carriage.add(top);
      /* the collet (and, for the jewels, its claws) in one piece */
      var cupParts = [part(latheGeo([[0.0, -0.1 * R], [0.12 * R, -0.1 * R], [0.26 * R, -0.04 * R], [0.42 * R, 0.06 * R], [0.58 * R, 0.16 * R], [0.66 * R, 0.22 * R], [0.65 * R, 0.25 * R]], 48), [0, 0, 0])];
      if (B.kind !== "sun") for (var cl = 0; cl < 4; cl++) cupParts.push(part(new THREE.TorusGeometry(1.012 * R, 0.0017, 6, 10, 0.62), [0, R, 0], [0, 0, -0.873], cl * Math.PI / 2 + Math.PI / 4));
      top.add(new THREE.Mesh(merged(cupParts), gold));
      var orb = new THREE.Group(); top.add(orb); orb.position.y = R;
      var mat = B.kind === "sun" ? sunM : B.kind === "moon" ? moonM : B.kind === "lapis" ? lapisM : B.kind === "carnelian" ? carnM : stoneM;
      var geo = B.kind === "stone" ? new THREE.IcosahedronGeometry(R, 2) : new THREE.SphereGeometry(R, 64, 44);
      var sph = new THREE.Mesh(geo, mat); sph.rotation.x = B.tilt || 0; orb.add(sph);
      /* a small moon going round its planet, on a tilted path; or, for the jewel, a fine gold ring that turns about it */
      var sat = null, satG = null, ringG = null;
      if (B.sat) { satG = new THREE.Group(); satG.rotation.x = B.sat.inc; orb.add(satG);
        sat = new THREE.Mesh(new THREE.SphereGeometry(B.sat.r, 24, 18), B.sat.mat === "gold" ? gold : pearlM); sat.position.x = R + B.sat.d; satG.add(sat); }
      if (B.ring) { ringG = new THREE.Group(); ringG.rotation.z = 0.42; orb.add(ringG);
        var rg = new THREE.Mesh(new THREE.TorusGeometry(R * 1.55, 0.0024, 8, 120), gold); rg.rotation.x = Math.PI / 2; ringG.add(rg); }
      var corona = null;
      if (B.kind === "sun") {   /* the Sun's crown: twelve long rays and twelve short, fine and bevelled, inside a thin ring, turned always to the eye */
        var cs = new THREE.Shape(), N = 12; for (var q = 0; q <= N * 4; q++) { var ta = q / (N * 4) * Math.PI * 2, rq = q % 2 ? R * 1.14 : (q % 4 === 0 ? R * 1.5 : R * 1.3);
          if (q === 0) cs.moveTo(Math.cos(ta) * rq, Math.sin(ta) * rq); else cs.lineTo(Math.cos(ta) * rq, Math.sin(ta) * rq); }
        var hole = new THREE.Path(); hole.absarc(0, 0, R * 1.08, 0, Math.PI * 2, true); cs.holes.push(hole);
        var crownGeo = merged([part(new THREE.ExtrudeGeometry(cs, { depth: 0.0035, bevelEnabled: true, bevelThickness: 0.0016, bevelSize: 0.0014, bevelSegments: 2, curveSegments: 36 }), [0, 0, -0.00175]),
          part(new THREE.TorusGeometry(R * 1.11, 0.0024, 8, 72), [0, 0, 0])]);
        corona = new THREE.Mesh(crownGeo, gold); var crown = new THREE.Group(); crown.position.y = R; top.add(crown); crown.add(corona);
      }
      var hit = new THREE.Mesh(new THREE.SphereGeometry(Math.max(0.1, R * 1.75), 16, 12), new THREE.MeshBasicMaterial()); hit.visible = false; orb.add(hit);
      var o = { B: B, i: i, g: g, carriage: carriage, stemG: stemG, knop: knop, top: top, orb: orb, sph: sph, corona: corona, hit: hit, a: B.a0, lift: 0, liftT: 0, fxGlow: 0,
        satG: satG, ringG: ringG, satA: i * 1.7 };
      hit.userData.pick = { kind: "body", i: i };
      return o;
    });
    globeHit.userData.pick = { kind: "globe" }; sealHit.userData.pick = { kind: "seal" };
    var hits = bodies.map(function (o) { return o.hit; }).concat([globeHit, sealHit]);
    /* the instrument's own body (its mater, plate and rings): asked only where no planet, globe or seal is */
    var frameHit = new THREE.Mesh(new THREE.CylinderGeometry(1.62, 1.62, 0.5, 48, 1), new THREE.MeshBasicMaterial()); frameHit.position.y = -0.17; frameHit.visible = false;
    frameHit.userData.pick = { kind: "frame" }; A.add(frameHit);

    /* --- the sky: one picture behind all, then the dome's arcs in the air --- */
    var skyU = { cTop: { value: new THREE.Color() }, cMid: { value: new THREE.Color() }, cLow: { value: new THREE.Color() }, cGlow: { value: new THREE.Color() },
      cLine: { value: new THREE.Color() }, cNode: { value: new THREE.Color() }, lineA: { value: 0.5 }, night: { value: 0 }, t: { value: 0 }, aspect: { value: 2 },
      glowAt: { value: new THREE.Vector2(0.66, 0.5) }, lines: { value: null }, words: { value: 0.42 }, pr: { value: 1 } };
    /* (9 December 2026) the constellations: their stars placed once, in the card's own proportions, and drawn again at the drawing's own size
       whenever it changes, so each line is one fine stroke on the screen's own pixels and each star a small sharp point (they were drawn
       once into a picture of 2048 by 1024 and stretched to fit, which softened them) */
    var CONS = (function () {
      var sd = 19; function rnd() { sd = (sd * 16807) % 2147483647; return sd / 2147483647; }
      var CON = [[0.08, 0.16], [0.24, 0.1], [0.4, 0.2], [0.58, 0.08], [0.76, 0.14], [0.9, 0.24], [0.14, 0.8], [0.32, 0.88], [0.52, 0.86], [0.72, 0.9], [0.93, 0.74], [0.88, 0.48], [0.05, 0.5]];
      return CON.map(function (c0) { var n = 4 + Math.floor(rnd() * 4), px = c0[0], py = c0[1], pts = [[px, py]], ang = rnd() * 6.28;
        for (var i = 1; i < n; i++) { ang += (rnd() - 0.5) * 1.9; var L = 50 + rnd() * 90; px += Math.cos(ang) * L / 2048; py += Math.sin(ang) * L * 0.8 / 1024; pts.push([px, py]); }
        return { pts: pts, close: n > 5 && rnd() > 0.5 }; });
    })();
    function linesPic(w, h, pr) {
      var c = D.createElement("canvas"); c.width = w; c.height = h; var x = c.getContext("2d"); x.fillStyle = "#000"; x.fillRect(0, 0, w, h);
      x.lineJoin = "round"; x.lineCap = "round";
      CONS.forEach(function (C) { var p = C.pts;
        x.strokeStyle = "rgb(255,0,0)"; x.lineWidth = 1.15 * pr; x.beginPath(); p.forEach(function (q, i) { if (i) x.lineTo(q[0] * w, q[1] * h); else x.moveTo(q[0] * w, q[1] * h); });
        if (C.close) x.lineTo(p[1][0] * w, p[1][1] * h); x.stroke();
        x.globalCompositeOperation = "lighter";
        p.forEach(function (q) { var X = q[0] * w, Y = q[1] * h, R = 4.5 * pr, gr = x.createRadialGradient(X, Y, 0, X, Y, R);
          gr.addColorStop(0, "rgba(0,110,0,1)"); gr.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = gr; x.beginPath(); x.arc(X, Y, R, 0, 6.2832); x.fill();
          x.fillStyle = "rgb(0,255,0)"; x.beginPath(); x.arc(X, Y, 1.7 * pr, 0, 6.2832); x.fill(); });
        x.globalCompositeOperation = "source-over"; });
      var t = new THREE.CanvasTexture(c); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.magFilter = THREE.LinearFilter; return t;
    }
    var linesAt = "";
    function linesFor(w, h) { var pr = RATIO0, W2 = Math.max(2, Math.min(4096, Math.round(w * pr))), H2 = Math.max(2, Math.min(4096, Math.round(h * pr))), key = W2 + "x" + H2;
      if (key === linesAt) return; linesAt = key; var old = skyU.lines.value; skyU.lines.value = linesPic(W2, H2, W2 / Math.max(1, w)); if (old) old.dispose(); }
    var skyM = new THREE.ShaderMaterial({ uniforms: skyU, depthTest: false, depthWrite: false, extensions: { derivatives: true },
      vertexShader: "varying vec2 vU; void main(){ vU = uv; gl_Position = vec4(position.xy, 0.9999, 1.0); }",
      fragmentShader: [
        "uniform vec3 cTop, cMid, cLow, cGlow, cLine, cNode; uniform float lineA, night, t, aspect, words, pr; uniform vec2 glowAt; uniform sampler2D lines; varying vec2 vU;",
        "float h21(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }",
        "void main(){",
        "  float y = vU.y; vec3 c = y > 0.5 ? mix(cMid, cTop, smoothstep(0.5, 1.0, y)) : mix(cLow, cMid, smoothstep(0.0, 0.5, y));",
        "  vec2 q = vec2((vU.x - glowAt.x) * aspect, vU.y - glowAt.y); float gl = exp(-dot(q, q) * 2.6);",
        "  c = mix(c, cGlow, gl * mix(0.55, 0.42, night));",
        /* the stars: a few by day, many by night, each twinkling at its own pace */
        "  float wk = smoothstep(words - 0.02, words + 0.12, vU.x);",
        /* the stars as a real sky, never polka dots (her words, 9 December 2026: "This is too many stars, they look like polkadots"):
           by night about one faint speck in every eight cells of 18 points, each soft and of its own size and strength, and about one
           bright star in every nine cells of 64 points, a clear core with a small glow, twinkling slowly; by day only a few faint glints.
           Counted in the card's own points, so a larger card has more sky, not larger dots; fewer behind the words, so every word reads */
        "  vec2 fp = gl_FragCoord.xy / max(pr, 0.5);",
        "  vec2 ga = fp / 18.0; vec2 ia = floor(ga); float ha = h21(ia + 17.0);",
        "  if (night > 0.5 && ha > mix(0.97, 0.88, wk)) { vec2 sa = ia + 0.15 + 0.7 * vec2(h21(ia + 3.1), h21(ia + 7.7)); float da = length(ga - sa) * 18.0;",
        "    float ra = mix(0.5, 0.9, h21(ia + 5.5)); float aa = (0.2 + 0.42 * h21(ia + 9.1) * h21(ia + 9.1)) * mix(0.35, 1.0, wk);",
        "    c += cNode * aa * exp(-da * da / (2.0 * ra * ra)); }",
        "  vec2 gb = fp / 64.0; vec2 ib = floor(gb); float hb = h21(ib + 41.0);",
        "  if (hb > mix(1.01, mix(0.93, 0.86, night), wk)) { vec2 sb = ib + 0.15 + 0.7 * vec2(h21(ib + 2.3), h21(ib + 6.1)); float db = length(gb - sb) * 64.0;",
        "    float rb = mix(0.8, 1.35, h21(ib + 4.4)); float hp = 0.5 / max(pr, 0.5); float core = 1.0 - smoothstep(rb - hp, rb + hp, db);",
        "    float halo = exp(-db * db / (rb * rb * 6.0)) * 0.28; float tw = 0.82 + 0.18 * sin(t * (0.5 + 1.2 * h21(ib + 1.3)) + 6.28 * hb);",
        "    vec3 tint = mix(vec3(1.0, 0.93, 0.84), vec3(0.86, 0.92, 1.0), h21(ib + 8.8));",
        "    c += cNode * tint * (core + halo) * tw * mix(0.4, 1.0, night); }",
        /* the constellations, faint behind the words */
        "  vec4 L = texture2D(lines, vU); float wm = mix(0.25, 1.0, wk);",
        "  c = mix(c, cLine, L.r * lineA * wm); c += cNode * L.g * mix(0.5, 1.0, night) * wm;",
        "  gl_FragColor = vec4(c, 1.0); }"].join("\n") });
    var sky = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), skyM); sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky);
    /* the dome's arcs: three great bands of light standing behind the astrolabe, their edges bright */
    var arcU = { cArc: { value: new THREE.Color() }, aA: { value: 0.6 }, night: { value: 0 }, t: { value: 0 }, pr: { value: 1 } };
    /* each arc its own material sharing the look's uniforms, so that the light travelling along it starts at its own place */
    var arcMats = [0, 1, 2].map(function (i) { return new THREE.ShaderMaterial({ uniforms: { cArc: arcU.cArc, aA: arcU.aA, night: arcU.night, t: arcU.t, pr: arcU.pr, ph: { value: i * 0.37 } },
      transparent: true, depthWrite: false, side: THREE.DoubleSide, extensions: { derivatives: true },
      vertexShader: "varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: "uniform vec3 cArc; uniform float aA, night, t, ph, pr; varying vec2 vU; void main(){ float v = vU.y; float e = smoothstep(0.0, 0.08, v) * smoothstep(1.0, 0.92, v);" +
        " float fw = max(fwidth(v), 1e-4), lw = fw * pr * 0.5;" +
        " float rim = (1.0 - smoothstep(lw, lw + fw * 1.1, abs(v - 0.12))) + 0.8 * (1.0 - smoothstep(lw, lw + fw * 1.1, abs(v - 0.88)));" +
        " float dx = vU.x - fract(t * 0.045 + ph); float g = exp(-dx * dx / 0.0016);" +
        " float a = (0.1 * e + 0.85 * rim) * aA * (1.0 + 1.6 * g);" +
        " float ends = smoothstep(0.0, 0.18, vU.x) * smoothstep(1.0, 0.82, vU.x); gl_FragColor = vec4(mix(cArc, vec3(1.0), g * 0.55), min(1.0, a * ends)); }" }); });
    var arcs = new THREE.Group(); scene.add(arcs);
    [[1.0, 1.07], [1.38, 1.44], [1.76, 1.81]].forEach(function (ab, i) {
      var geo = new THREE.RingGeometry(ab[0], ab[1], 160, 1, -0.08, Math.PI + 0.16);
      var p = geo.attributes.position, uv = geo.attributes.uv;
      for (var j = 0; j < p.count; j++) { var x = p.getX(j), y = p.getY(j), a = Math.atan2(y, x); uv.setXY(j, (a + 0.08) / (Math.PI + 0.16), (Math.sqrt(x * x + y * y) - ab[0]) / (ab[1] - ab[0])); }
      var m = new THREE.Mesh(geo, arcMats[i]); m.position.set(0, -0.02, -1.95 - i * 0.28); m.renderOrder = -5; arcs.add(m); });

    /* --- the lights --- */
    var hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, 0.6); scene.add(hemi);
    var key = new THREE.DirectionalLight(0xfff4e4, 2.0); key.position.set(-3.0, 5.2, 3.6); key.castShadow = !opts.simple; scene.add(key);
    key.shadow.mapSize.set(2048, 2048); key.shadow.camera.left = -2.0; key.shadow.camera.right = 2.0; key.shadow.camera.top = 2.0; key.shadow.camera.bottom = -2.0;
    key.shadow.camera.near = 2; key.shadow.camera.far = 12; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.012; key.shadow.radius = 3;
    var rim = new THREE.DirectionalLight(0xffffff, 0.8); rim.position.set(2.8, 2.6, -4.2); scene.add(rim);
    var sunL = new THREE.PointLight(0xffb15a, 0.3, 1.1, 2); scene.add(sunL);
    renderer.shadowMap.enabled = !opts.simple; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    A.traverse(function (o) { if (o.isMesh && o.visible) { o.castShadow = true; o.receiveShadow = true; } });
    plate.castShadow = false; band.castShadow = false;

    /* --- a look --- */
    function setLook(o) {
      for (var k in (o || {})) look[k] = o[k];
      var L = lookOf(look), env = envFor(), G = look.app === "ing" ? ING_METAL[look.ingMetal === "silver" ? "silver" : "gold"][look.night ? "night" : "day"] : (METAL[look.metal || "royal"] || METAL.royal), gc = new THREE.Color(G[0], G[1], G[2]);
      allEnv.forEach(function (m) { m.envMap = env; m.needsUpdate = true; });
      gold.color.copy(gc); goldSoft.color.copy(gc).multiplyScalar(0.96); goldDeep.color.setRGB(G[0] * 0.8, G[1] * 0.78, G[2] * 0.74); sunM.color.copy(gc);
      allMask.forEach(function (m) { m.userData.u.cGold.value.copy(gc); m.userData.u.kAmt.value = look.night ? 0.26 : 0.6; });
      bandM.userData.u.gSpec.value = drumM.userData.u.gSpec.value = look.night ? 1 : 0.55;
      renderer.toneMappingExposure = look.night ? 1.0 : 0.95;
      plateM.userData.u.cEnamel.value.set(L.plate); bandM.userData.u.cEnamel.value.set(L.band); drumM.userData.u.cEnamel.value.set(L.drum); globeM.userData.u.cEnamel.value.set(L.ocean);
      stoneM.color.set(L.stone); stoneM.emissive.set(L.stone).multiplyScalar(0.45); sealFace.envMap = env;
      sunM.emissiveIntensity = glowBase("sun"); globeM.userData.u.eGlow.value = look.night ? 0.13 : 0;
      /* by day the sky's light on each enamel is softened (never on the gold), so the enamels keep their pastel and the engraving reads */
      plateM.userData.u.eDiff.value = look.night ? 1 : 0.6; bandM.userData.u.eDiff.value = drumM.userData.u.eDiff.value = look.night ? 1 : 0.55;
      globeM.userData.u.eDiff.value = look.night ? 1 : 0.74;
      /* by night the globe's gilded lands take a little more of the lamplight, so that they read as gold and not bronze */
      globeM.envMapIntensity = look.night ? 1.45 : 1.0; globeM.userData.u.gRough.value = look.night ? 0.26 : 0.2;
      skyU.cTop.value.set(L.top); skyU.cMid.value.set(L.mid); skyU.cLow.value.set(L.low); skyU.cGlow.value.set(L.glow);
      skyU.cLine.value.set(look.night ? "#" + gc.getHexString() : L.line); skyU.cNode.value.set(L.node); skyU.lineA.value = L.lineA; skyU.night.value = look.night ? 1 : 0;
      arcU.cArc.value.set(look.night ? L.arc : L.line); arcU.aA.value = look.night ? L.arcA : 0.42; arcU.night.value = look.night ? 1 : 0; arcMats.forEach(function (m) { m.blending = look.night ? THREE.AdditiveBlending : THREE.NormalBlending; m.needsUpdate = true; });
      hemi.color.set(L.hemiT); hemi.groundColor.set(L.hemiB); hemi.intensity = look.night ? 0.5 : 0.54;
      key.color.set(look.night ? 0xd6e0ff : 0xfff4e4); key.intensity = look.night ? 0.9 : 1.95;
      rim.color.set(L.rimC); rim.intensity = look.night ? 1.6 : 0.8;
      /* the Sun's own light: a warm pool on the plate as it passes, never a glare on the polished gold */
      sunL.intensity = look.night ? 0.3 : 0.2; stoneM.envMapIntensity = look.night ? 1.5 : 1.1;
      sealLook();
      renderer.shadowMap.needsUpdate = true;
    }
    /* the seal's face: Ingenium's own seal, by day and by night as its icons are; Phaistos's Phi in the gold of the metal chosen, on its palette */
    function sealLook() {
      var L = lookOf(look), pic = look.app === "ing" ? (look.night ? opts.sealNight : opts.sealDay) : opts.phi;
      if (!pic) { sealFace.map = null; sealFace.color.set(L.band); sealFace.needsUpdate = true; return; }
      var n = 512, c = D.createElement("canvas"); c.width = c.height = n; var x = c.getContext("2d");
      if (look.app === "ing") {   /* the seal is round: its picture fills the face */
        x.fillStyle = look.night ? "#2a2343" : "#f3eefb"; x.fillRect(0, 0, n, n); x.save(); x.beginPath(); x.arc(n / 2, n / 2, n / 2, 0, 6.2832); x.clip();
        var inset = n * 0.012; x.drawImage(pic, -inset, -inset, n + 2 * inset, n + 2 * inset); x.restore();
      } else {
        var gr = x.createRadialGradient(n * 0.42, n * 0.38, 0, n / 2, n / 2, n * 0.62); gr.addColorStop(0, "#" + new THREE.Color(L.plate).lerp(new THREE.Color("#ffffff"), look.night ? 0.12 : 0.5).getHexString());
        gr.addColorStop(1, L.band); x.fillStyle = gr; x.fillRect(0, 0, n, n);
        var s = n * 0.74; x.drawImage(pic, (n - s) / 2, (n - s) / 2 + n * 0.02, s, s);
        if (look.app !== "ing" && look.metal === "silver") { x.globalCompositeOperation = "saturation"; x.fillStyle = "#808080"; x.globalAlpha = 0.85; x.fillRect(0, 0, n, n); x.globalAlpha = 1; x.globalCompositeOperation = "source-over"; }
      }
      if (sealFace.map) sealFace.map.dispose();
      var t = new THREE.CanvasTexture(c); t.anisotropy = aniso; sealFace.map = t; sealFace.emissiveMap = t; sealFace.color.set(0xffffff); sealFace.needsUpdate = true;
    }

    /* --- where the eye stands, and where the astrolabe sits in the picture --- */
    var zoomK = 1, zoomT = 1, cx = 0.66, view = { w: 400, h: 300 }, fitD = 5.35;
    /* the eye stands far enough back that the whole instrument floats in the picture, its seal clear of the bottom edge */
    var DIST = 5.35, AIM = -0.06, ELEV = 0.33;
    /* the eye's distance is chosen so that the instrument's half-width on the card is what the page asks (fitR, in the card's points) */
    var fitR = 0, wordsX = -1;
    function place() { var d = fitD * zoomK, el = ELEV; camera.position.set(0, AIM + Math.sin(el) * d, Math.cos(el) * d); camera.lookAt(0, AIM, 0); }
    function applyFrame() {
      var w = view.w, h = view.h, px = cx * w, fw = 2 * Math.max(px, w - px);
      if (fitR > 0) fitD = Math.max(3.9, Math.min(14, 1.68 * h / (2 * Math.tan(13.5 * Math.PI / 180) * fitR)));
      else fitD = Math.max(DIST, 1.95 / Math.tan(13.5 * Math.PI / 180) / Math.max(0.3, w / h));
      camera.aspect = fw / h; camera.fov = 27; camera.setViewOffset(fw, h, fw / 2 - px, 0, w, h); camera.updateProjectionMatrix(); place();
      skyU.aspect.value = w / h; skyU.glowAt.value.set(cx, 0.52); skyU.words.value = wordsX >= 0 ? (wordsX > 0.01 ? wordsX : -1) : Math.max(0, cx - 0.26);
    }
    function prs() { var r = renderer.getPixelRatio(); skyU.pr.value = r; arcU.pr.value = r; }
    function resize(w, h, ratio) { view.w = Math.max(1, w); view.h = Math.max(1, h); if (ratio) renderer.setPixelRatio(ratio); renderer.setSize(view.w, view.h, false); applyFrame(); linesFor(view.w, view.h); prs(); renderer.shadowMap.needsUpdate = true; }
    function sharp(r) { r = Math.max(0.75, Math.min(RATIO0, r)); if (Math.abs(renderer.getPixelRatio() - r) > 0.01) { renderer.setPixelRatio(r); renderer.setSize(view.w, view.h, false); prs(); } }

    /* --- the motion --- */
    var DET = Math.PI / 6, settle = false, lastDet = 0, letAt = -99, onTick = null, tiltV = 0, springing = false;
    var last = -1, yaw = 0, yawV = 0, tilt0 = 0, tiltK = 0, dragging = false, idleAt = 0, hov = -1, sel = -1, glide = null, flo = -9, ixA = BODIES[0].a0, ixV = 0, retA = 0, zodA = 0, drumA = 0, paceK = 1, sealHov = false, sealL = 0;
    var front = function () { return Math.PI / 2 + yaw; };
    /* the press: one part at a time is held (who: b0 to b4 for the planets, seal, globe, frame); each part's flourish is its own */
    var P = { who: null, down: -1, up: -1, depth: 1 }, FLS = {}, flCount = 0, flLast = "", motionMode = "full", gA = 0;
    function PK() { return motionMode === "calm" ? 13 / 9 : 1; }
    function pressFx(f, who, t, k, big) {
      if (P.who !== who) return;
      var dp = big ? 0.06 : 0.1;
      if (P.down >= 0) { var e = EIO(Math.min(1, (t - P.down) / 0.2)); f.sc *= 1 - dp * e; f.drop += e; }
      else if (P.up >= 0) { var ke = (t - P.up) / (1.1 * k); if (ke >= 0 && ke < 1) { var s = 1 - (1 - seg([[0, 0.93], [.3, 1.045], [.56, .985], [.8, 1.01], [1, 1]], ke, EIO)) * (dp / 0.07) * Math.max(0.55, P.depth);
        f.sc *= s; f.drop += (1 - s) / dp; } }
    }
    function fxOf(who, t, big) { var f = { sc: 1, sx: 1, sy: 1, drop: 0, lift: 0, yaw: 0, roll: 0, wob: 0, glow: 0 }, k = PK(); pressFx(f, who, t, k, big);
      var F = FLS[who]; if (F && motionMode !== "minimal") flourishFx(f, F, t, k, big); return f; }
    function pickName(set) { flCount++; if (flCount % 7 === 0) return "grand"; var c = set.filter(function (x) { return x !== flLast; }); return c[Math.floor(Math.random() * c.length)]; }
    function whoOf(h) { return !h ? null : h.kind === "body" ? "b" + h.i : h.kind; }
    function flourishing(t) { for (var w in FLS) if (FLS[w] && t - FLS[w].t < (w === "frame" ? 3.5 : 1.7 * (FLS[w].slow || 1)) * PK()) return true; return false; }
    function ease(x) { return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
    function render(t) {
      var dt = last < 0 ? 0 : Math.min(0.1, Math.max(0, t - last)); last = t; skyU.t.value = t;
      var fk = Math.max(0, 1 - (t - flo) / 2.6), fl = fk > 0 ? Math.sin(fk * Math.PI) : 0;
      /* it floats; pressed, the whole instrument sinks as Build's diamond does, and a part pressed weighs it down a little */
      var ff = fxOf("frame", t, true), pd = 0;
      if (P.who && P.who !== "frame") { var pf = { sc: 1, drop: 0 }; pressFx(pf, P.who, t, PK(), false); pd = pf.drop; }
      A.position.y = 0.035 * Math.sin(t * 0.72) - ff.drop * 0.04 + ff.lift * 0.22 - pd * 0.012; A.scale.setScalar(ff.sc);
      A.rotation.x = 0.018 * Math.sin(t * 0.53 + 1.1) + tiltK; A.rotation.z = 0.014 * Math.sin(t * 0.61 + 0.4);
      /* the hand's turn, and its slow return to the front when let go */
      /* let go, it coasts and slows; then the nearest notch takes it with a little overshoot, as a fidget spinner's detent does; after
         six seconds untouched it turns slowly home, its seal to the front (9 December 2026) */
      springing = false;
      if (!dragging) {
        var idle = t - idleAt > 6;
        if (!settle && Math.abs(yawV) < 1.1) settle = true;
        if (settle) { var tgt = idle ? Math.round(yaw / (Math.PI * 2)) * Math.PI * 2 : Math.round(yaw / DET) * DET, kk = idle ? 4 : 42, cc = idle ? 4 : 8.2;
          yawV += ((tgt - yaw) * kk - yawV * cc) * dt; springing = Math.abs(tgt - yaw) > 0.0015 || Math.abs(yawV) > 0.01; }
        else yawV *= Math.pow(0.04, dt);
        yaw += yawV * dt;
        tiltV += ((tilt0 - tiltK) * 55 - tiltV * 8) * dt; tiltK += tiltV * dt; if (Math.abs(tilt0 - tiltK) > 0.001 || Math.abs(tiltV) > 0.005) springing = true;
      }
      var dn = Math.floor((yaw + DET / 2) / DET); if (dn !== lastDet) { lastDet = dn; if (onTick && (dragging || t - letAt < 4)) onTick(); }
      A.rotation.y = yaw + ff.yaw;
      zoomK += (zoomT - zoomK) * Math.min(1, dt * 5); place();
      /* the planets go round, each at its own pace; while one is chosen it glides to the front and the others wait */
      /* while the hand rests on a planet, the planets slow almost to a stop, so that the one pointed at is easy to press */
      paceK += ((hov >= 0 ? 0.12 : 1) - paceK) * Math.min(1, dt * 4);
      bodies.forEach(function (o, i) {
        if (glide && glide.i === i) { var gk = Math.min(1, (t - glide.t0) / glide.dur); o.a = glide.a0 + (glide.a1 - glide.a0) * ease(gk); if (gk >= 1) { glide.done && glide.done(); glide = null; } }
        else if (!glide) o.a += dt * (Math.PI * 2 / o.B.per) * paceK * (1 + fl * 5);
        o.g.rotation.y = -o.a;
        o.lift += ((i === hov || i === sel ? 1 : 0) - o.lift) * Math.min(1, dt * 7);
        /* pressed, the planet sinks down its pin into the collet; let go, it springs up past its place; its flourish plays on the planet itself */
        var f = fxOf("b" + i, t, false), R0 = o.B.r;
        var h = Math.max(0.004, o.B.h + o.lift * 0.03 + 0.004 * Math.sin(t * 1.3 + i * 1.7) - f.drop * R0 * 0.5 + f.lift * R0 * 2.2);
        o.stemG.scale.y = h; o.stemG.position.y = 0.014; o.top.position.y = h + 0.014; o.knop.position.y = 0.014 + h * 0.46;
        var sc = (1 + o.lift * 0.08) * f.sc; o.orb.scale.set(sc * f.sx, sc * f.sy, sc * f.sx); o.orb.rotation.set(0, f.yaw, f.roll + f.wob); o.fxGlow = f.glow;
        o.sph.rotation.y += dt * o.B.spin * (1 + fl * 3);
        if (o.satG) { o.satA += dt * (Math.PI * 2 / o.B.sat.per) * (1 + fl * 2); o.satG.rotation.y = o.satA; }
        if (o.ringG) o.ringG.rotation.y += dt * 0.7 * (1 + fl * 3);
        if (o.corona) { var cr = o.corona.parent; o.coronaA = (o.coronaA || 0) + dt * 0.2; o.corona.rotation.z = o.coronaA + f.yaw + f.roll; cr.scale.set(sc * f.sx, sc * f.sy, sc * f.sx); cr.position.y = o.orb.position.y; var q = new THREE.Quaternion(); o.top.getWorldQuaternion(q); cr.quaternion.copy(q.invert().multiply(camera.quaternion)); }
        var k0 = o.B.kind; o.sph.material.emissiveIntensity = glowBase(k0) + o.lift * (k0 === "sun" ? 0.35 : 0.55) + (k0 === "sun" ? fl * 0.5 : 0) + (f.glow + ff.glow * 0.6) * (k0 === "sun" ? 0.6 : 0.75);
      });
      /* the index: to the planet pointed at, else following the Sun */
      var target = hov >= 0 ? bodies[hov].a : sel >= 0 ? bodies[sel].a : bodies[0].a;
      if (fk > 0) target += Math.PI * 2 * ease(1 - fk);
      var dA = Math.atan2(Math.sin(target - ixA), Math.cos(target - ixA)); ixV += (dA * 26 - ixV * 9) * dt; ixA += ixV * dt; index.rotation.y = -ixA;
      retA += dt * (Math.PI * 2 / 90) * (1 + fl * 6); rete.rotation.y = -retA;
      zodA += dt * (Math.PI * 2 / 200) * (1 + fl * 6); zod.rotation.y = zodA;
      drumA += dt * (Math.PI * 2 / 150) * (1 + fl * 6); drum.rotation.y = -drumA;
      /* the globe: pressed, it sinks onto its pedestal; its flourish plays on the globe in its meridian (a whirl, a hop, a lean, a forward roll) */
      var fg = fxOf("globe", t, false);
      gA += dt * (Math.PI * 2 / 24) * (1 + fl * 8); globe.rotation.y = gA + fg.yaw; arcU.t.value = t;
      tilt.position.y = 0.39 - fg.drop * 0.05 + fg.lift * 0.3; tilt.scale.set(fg.sc * fg.sx, fg.sc * fg.sy, fg.sc * fg.sx);
      tilt.rotation.z = 0.41 + fg.wob * 0.6; tilt.rotation.x = fg.roll; globeM.userData.u.eGlow.value = (look.night ? 0.13 : 0) + fg.glow * 0.3;
      /* the seal rises a little under the hand; in a flourish its mark turns once beneath the still bezel */
      sealL += ((sealHov ? 1 : 0) - sealL) * Math.min(1, dt * 7);
      /* pressed, the seal sinks into the drum; let go, it springs out past its place and plays Home's seal's flourishes */
      var fs = fxOf("seal", t, false), ss = (1 + sealL * 0.05) * fs.sc;
      seal.position.z = SEAL_Z + sealL * 0.008 - fs.drop * 0.014 + fs.lift * 0.06; sealSpin.scale.set(ss * fs.sx, ss * fs.sy, ss);
      sealSpin.rotation.z = (fk > 0 ? -Math.PI * 2 * ease(1 - fk) : 0) - fs.yaw - fs.roll; seal.rotation.y = fs.wob; sealFace.emissiveIntensity = fs.glow * 0.3;
      var sb = bodies[0].orb, wp = new THREE.Vector3(); sb.getWorldPosition(wp); sunL.position.copy(wp);
      renderer.shadowMap.needsUpdate = true;
      renderer.render(scene, camera);
    }

    /* --- the hand --- */
    var ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
    function pick(x, y) {
      ndc.set(x / view.w * 2 - 1, -(y / view.h) * 2 + 1); A.updateMatrixWorld(true); ray.setFromCamera(ndc, camera);
      var h = ray.intersectObjects(hits, false); if (h.length) return h[0].object.userData.pick;
      h = ray.intersectObject(frameHit, false); return h.length ? h[0].object.userData.pick : null;
    }
    function screenOf(i) {
      var o = bodies[i]; if (!o) return null; var v = new THREE.Vector3(); o.orb.getWorldPosition(v); v.project(camera);
      return { x: (v.x + 1) / 2 * view.w, y: (1 - v.y) / 2 * view.h, r: o.B.r };
    }
    function select(i, cb) {
      var o = bodies[i]; if (!o) return; sel = i; var a1 = front(), da = ((a1 - o.a) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
      if (da > Math.PI * 1.6) da -= Math.PI * 2;   /* a little way back rather than nearly all the way round */
      glide = { i: i, t0: last < 0 ? 0 : last, a0: o.a, a1: o.a + da, dur: 0.55 + Math.abs(da) * 0.32, done: function () { if (cb) cb(i); } };
    }
    var api = {
      render: render, resize: resize, sharp: sharp, scene: scene, camera: camera, renderer: renderer, setLook: setLook, look: function () { return look; },
      frame: function (c) { cx = c; applyFrame(); }, pick: pick, screenOf: screenOf,
      hover: function (i) { hov = i == null ? -1 : i; }, hoverSeal: function (on) { sealHov = !!on; }, select: select, clear: function () { sel = -1; },
      flourish: function () { flo = last < 0 ? 0 : last; },
      grab: function () { dragging = true; yawV = 0; settle = false; tiltV = 0; },
      drag: function (dx, dy, dtMs) { yaw += dx * 0.0062; tiltK = Math.max(-0.22, Math.min(0.3, tiltK + dy * 0.0028)); yawV = dx * 0.0062 / Math.max(0.008, (dtMs || 16) / 1000); idleAt = last; },
      /* (9 December 2026) the end of a turn was named release, as the end of a press is, and the second took its place: after a turn the
         astrolabe stayed held, never coasted, never came home and never rested. The turn ends with letGo */
      letGo: function () { dragging = false; yawV = Math.max(-6, Math.min(6, yawV)); idleAt = last; letAt = last; settle = false; },
      ticks: function (fn) { onTick = fn || null; },
      framing: function (c, r, wx) { cx = c; fitR = r || 0; wordsX = wx == null ? -1 : wx; applyFrame(); },
      zoom: function (k) { zoomT = Math.max(0.78, Math.min(1.18, k)); }, zoomed: function () { return zoomT; },
      touch: function () { idleAt = last; },
      /* the press: press(pick) as the finger or button comes down, then release(held) when it lifts (true when held over half a second), or
         cancel() when it turns into a drag (the part springs back, without a flourish). The time is the drawing's own clock (seconds). */
      press: function (h, now) { var who = whoOf(h); if (!who) return null; var t = now != null ? now : last; P = { who: who, down: t, up: -1, depth: 0 }; return who; },
      release: function (held, now) { if (!P.who || P.down < 0) return ""; var t = now != null ? now : last; P.depth = EIO(Math.min(1, (t - P.down) / 0.22)); P.down = -1; P.up = t;
        if (motionMode === "minimal") return "press";
        var big = P.who === "frame", n = held ? "held" : pickName(big ? LARGE : SMALL); if (n !== "held") flLast = n;
        FLS[P.who] = { n: n, d: Math.random() < 0.5 ? -1 : 1, t: t, slow: P.who === "globe" ? 1.35 : 1 }; return n; },
      cancel: function (now) { if (!P.who || P.down < 0) return; var t = now != null ? now : last; P.depth = EIO(Math.min(1, (t - P.down) / 0.22)); P.down = -1; P.up = t; },
      held: function () { return P.down >= 0 ? P.who : null; },
      motion: function (m) { motionMode = m === "calm" || m === "minimal" ? m : "full"; },
      busy: function () { return !!glide || dragging || springing || Math.abs(yawV) > 0.02 || Math.abs(zoomT - zoomK) > 0.002 || (last - flo) < 2.6 || P.down >= 0 ||
        (P.up >= 0 && last - P.up < 1.15 * PK()) || flourishing(last); },
      names: BODIES.map(function (b) { return b.id; }),
      dispose: function () {
        try { scene.traverse(function (o) { if (o.geometry) o.geometry.dispose(); if (o.material) [].concat(o.material).forEach(function (m) {
          for (var k in m) if (m[k] && m[k].isTexture) m[k].dispose(); m.dispose(); }); });
          for (var e in envs) envs[e].dispose(); pmrem.dispose(); if (skyU.lines.value) skyU.lines.value.dispose(); } catch (e) {}
        renderer.dispose(); }
    };
    
    linesFor(view.w, view.h); prs(); setLook(look);
    return api;
  }

  return { make: make, pace: pace, LOOK: LOOK, METAL: METAL, BODIES: BODIES };
})(W);
}catch(e){ENG=null;try{console.warn("Opes astrolabe: "+(e&&e.message||e));}catch(x){}}return ENG;}
/* ---------------- the head: the astrolabe across the whole card ----------------
   OpesAstroHead.mount(HD, o) puts the astrolabe into a head made by the kit (r290's hero: HD.el, HD.words, HD.hint) and returns
   {focus(id), flourish(), wake(), busy(), drop()}, or null where it cannot be drawn (the page then mounts its earlier head). o gives:
   phx (Phaistos's looks and words), shown() (the page is the one on screen), info(id) ({name, status} of a tool), open(id) (its card
   rises), fallback() (called if the drawing fails after mounting). */
var PICS = /*ING_OPES_PICS*/{}/*END_OPES_PICS*/;
var TOUCH = false; try { TOUCH = !!(W.matchMedia && W.matchMedia("(pointer: coarse)").matches); } catch (e) {}
function mk(t, c) { var e = D.createElement(t); if (c) e.className = c; return e; }
function snd(role) { try { if (W.IngSound && W.IngSound.play) W.IngSound.play(role); } catch (e) {} }
function night() { return D.body.getAttribute("data-theme") === "night"; }
function pal() { return D.documentElement.getAttribute("data-phx-pal") === "blush" ? "blush" : "sky"; }
function ingMetal() { var m = D.documentElement.getAttribute("data-ing-metal"); if (!m) { try { m = W.IngMetal && IngMetal.get ? IngMetal.get() : null; } catch (e) { m = null; } } return m === "silver" ? "silver" : "gold"; }
function metal() { var m = D.documentElement.getAttribute("data-phx-metal"); return /^(royal|champagne|antique|silver)$/.test(m || "") ? m : "royal"; }
function motionNow() { var m = "full"; try { m = D.body.getAttribute("data-motion") || "full";
  if (W.matchMedia && W.matchMedia("(prefers-reduced-motion: reduce)").matches) m = "minimal"; } catch (e) {} return m; }
function ratioRest() { return Math.min(2, W.devicePixelRatio || 1); }
function fontsReady() { return new Promise(function (ok) { var done = false; function fin() { if (!done) { done = true; ok(); } } setTimeout(fin, 1500);
  try { if (D.fonts && D.fonts.load) D.fonts.load('600 64px "Home Cormorant"').then(fin, fin); else fin(); } catch (e) { fin(); } }); }
function picture(src) { return new Promise(function (ok) { if (!src) return ok(null); var im = new Image(); im.onload = function () { ok(im); }; im.onerror = function () { ok(null); }; im.src = src; }); }
var KIND = { blender: "The Sun", inkscape: "The Moon", gimp: "Lapis lazuli", krita: "Carnelian" };
var ONE = null;   /* the one head there is */

function mount(HD, o) {
  if (!HD || !HD.el || !W.THREE || !engine()) return null;
  if (ONE && ONE.host === HD.el && !ONE.dead) return ONE.ctl;
  if (ONE) ONE.ctl.drop();
  ONE = head(HD, o || {}); return ONE.ctl;
}

function head(HD, o) {
  var E = engine(), host = HD.el, isPhx = !!o.phx, me = { host: host, dead: false };
  var vis = mk("div", "oa-vis"), cv = mk("canvas", "oa-cv"); vis.appendChild(cv); host.insertBefore(vis, host.firstChild); host.classList.add("oa-head");
  cv.setAttribute("aria-hidden", "true");
  var lab = mk("div", "oa-label"); lab.setAttribute("aria-hidden", "true"); lab.appendChild(mk("i")); lab.appendChild(mk("b")); lab.appendChild(mk("small")); host.appendChild(lab);
  var keys = mk("div", "oa-keys"); host.appendChild(keys);
  var api = null, pace = null, running = false, raf = 0, lastDraw = 0, wakeUntil = 0, onScreen = true, off = { x: 0, y: 0 }, labI = -1, IMG = null, MOT = motionNow(), framed = "";
  var io = null, ro = null, mo = null, mq = null;
  function shown() { try { return o.shown ? !!o.shown() : true; } catch (e) { return true; } }
  function lookNow() { return { app: isPhx ? "phx" : "ing", pal: pal(), night: night(), metal: metal(), ingMetal: ingMetal() }; }
  function kindOf(id) { return id === "ffmpeg" ? (isPhx ? (pal() === "blush" ? "Rose quartz" : "Aquamarine") : "Amethyst") : (KIND[id] || ""); }
  function infoOf(id) { var f = null; try { f = o.info ? o.info(id) : null; } catch (e) { f = null; } return f || { name: id, status: "" }; }
  function now() { return performance.now() / 1000; }

  /* ---- the drawing ---- */
  function live() { return !!api && !me.dead && onScreen && !D.hidden && shown(); }
  function draw(moving) { if (!api || me.dead) return; try { api.sharp(moving && pace ? pace.ratio(ratioRest()) : ratioRest()); api.render(now()); if (pace) pace.drew(); } catch (e) { fail(e); } }
  function wake(ms) { if (!api || me.dead) return; wakeUntil = Math.max(wakeUntil, performance.now() + (ms || (TOUCH ? 12000 : 30000))); if (!running) start(); }
  function start() { if (!live()) return; running = true; cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); }
  /* 8.45 (heat, found by the rest check of 8.44: Opes drew on at the rest, a whole core in a browser that draws on the processor):
     in Ingenium the astrolabe also holds still the moment the app rests (IngStill, modules/r324.js: 30 seconds without a touch, 12 on a
     phone, or the window put aside), even inside its own thirty seconds, as the other scenes do (modules/r392.js); the app's first touch
     wakes it where it was. Phaistos keeps its own rule: its heads move while they are seen (3.36, her answer: "Never rest") */
  function resting() { try { return !!(W.IngStill && W.IngStill.on()); } catch (e) { return false; } }
  function back() { if (!me.dead && api && shown()) wake(); }
  /* 8.95, her answer (27 December 2026) to calming Opes's astrolabe, Vesta and the logo: "Yes, calm them" (her words of the same day:
     "please also make sure that these new 3D animations and designs are not overheating my devices and making my fans go louder").
     While it is only seen, the astrolabe draws at most 24 pictures a second, as Phaistos's cities do (20 on a screen that shows 60 a
     second, 24 on one that shows 120); under the pointer, in a press or a drag, and while a part it set moving still turns, 30 as before. Each picture is the same: only fewer are drawn when nothing asks for more */
  var HOT = 0;
  function loop(t) {
    if (!running) return; if (!live()) { pause(); return; }
    /* Phaistos: its heads move while they are seen (3.36); Ingenium: still after thirty seconds untouched, or at the app's rest; both
       still under Minimal */
    var keep = isPhx && MOT !== "minimal";
    if (!keep && resting() && api && !api.busy()) { rest(); try { W.IngStill.wake(back); } catch (e) {} return; }
    if (t - lastDraw >= (t - HOT < 1500 || (api && api.busy()) ? 1000 / 30 : 1000 / 24) - 2) { lastDraw = t; draw(true); if (pace) pace.tick(t); placeLabel(); }
    if (!keep && t > wakeUntil && api && !api.busy()) { rest(); return; }
    raf = requestAnimationFrame(loop);
  }
  function rest() { running = false; cancelAnimationFrame(raf); if (!api) return; draw(false); placeLabel(); }
  function pause() { running = false; cancelAnimationFrame(raf); }
  function layout() {
    if (!api || me.dead) return; var vr = vis.getBoundingClientRect(), hr = host.getBoundingClientRect(), w = Math.max(1, Math.round(vr.width)), h = Math.max(1, Math.round(vr.height));
    if (vr.width < 2 || vr.height < 2) return;
    off = { x: vr.left - hr.left, y: vr.top - hr.top };
    var stacked = false; try { stacked = W.getComputedStyle(vis).position !== "absolute"; } catch (e) {}
    var cx, r, wx = -1;
    if (stacked) { cx = 0.5; wx = 0; r = Math.max(90, Math.min(w / 2 - 14, h * 0.6, 190)); }
    else { var wr = HD.words ? HD.words.getBoundingClientRect() : null, right = (wr && wr.width ? Math.max(0, Math.min(w * 0.6, wr.right - vr.left)) : w * 0.42) + 20;
      var avail = Math.max(260, w - right - 24); r = Math.max(140, Math.min(300, avail / 2, h * 0.62)); cx = Math.min(0.8, (right + avail / 2) / w); wx = right / w; }
    /* only when something changed: setting a canvas's size clears it */
    var key = [w, h, cx.toFixed(4), r.toFixed(1), wx.toFixed(4)].join(); if (key === framed) return; framed = key;
    api.resize(w, h); api.framing(cx, r, wx);
  }

  /* ---- the name beside a planet ---- */
  function showLabel(i) { labI = i; if (i < 0 || !api) { lab.classList.remove("on"); return; } var id = api.names[i], f = infoOf(id);
    lab.children[0].textContent = kindOf(id); lab.children[1].textContent = f.name || id; lab.children[2].textContent = f.status || ""; lab.classList.add("on"); placeLabel(); }
  function placeLabel() { if (labI < 0 || !api) return; var p = api.screenOf(labI); if (!p) return; lab.style.left = (off.x + p.x) + "px"; lab.style.top = (off.y + p.y - 24) + "px"; }

  /* ---- the hand: as the apps' keys. A part under the finger sinks at once and sounds; let go without moving, it springs back and plays
     its flourish, then does what it is for (a planet comes to the front and its tool's card rises; the seal sets the whole instrument
     turning). Moved more than a few points, the press becomes a turn of the astrolabe, the part springs back without a flourish, and the
     astrolabe clicks through its notches ---- */
  var down = null, ptrs = {}, pinch0 = 0, zoom0 = 1, hoverI = -1, hoverK = "";
  function local(e) { var r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
  function pressRole(h) { return h && h.kind === "seal" && !isPhx ? "paper" : "keys"; }
  function hook() {
    cv.addEventListener("pointerdown", function (e) { HOT = performance.now(); if (!api || (e.button != null && e.button !== 0)) return; ptrs[e.pointerId] = local(e); var n = Object.keys(ptrs).length;
      if (n === 2) { var k = Object.keys(ptrs), a = ptrs[k[0]], b = ptrs[k[1]]; pinch0 = Math.hypot(a.x - b.x, a.y - b.y); zoom0 = api.zoomed(); api.cancel(now()); down = null; return; }
      var p = local(e), h = api.pick(p.x, p.y);
      down = { x: p.x, y: p.y, t: performance.now(), moved: false, lx: p.x, ly: p.y, lt: performance.now(), h: h };
      try { cv.setPointerCapture(e.pointerId); } catch (x) {}
      api.touch(); if (h) { api.press(h, now()); snd(pressRole(h)); } wake(); });
    cv.addEventListener("pointermove", function (e) { HOT = performance.now(); if (!api) return; var p = local(e); if (ptrs[e.pointerId]) ptrs[e.pointerId] = p;
      var k = Object.keys(ptrs); if (k.length === 2 && pinch0) { var a = ptrs[k[0]], b = ptrs[k[1]], d = Math.hypot(a.x - b.x, a.y - b.y); api.zoom(zoom0 * pinch0 / Math.max(20, d)); wake(); return; }
      if (down) { var dx = p.x - down.lx, dy = p.y - down.ly, t = performance.now();
        if (!down.moved && Math.hypot(p.x - down.x, p.y - down.y) > 6) { down.moved = true; api.cancel(now()); api.grab(); cv.classList.add("dr"); showLabel(-1); api.hover(null); api.hoverSeal(false); hoverI = -1; hoverK = ""; }
        if (down.moved) api.drag(dx, dy, t - down.lt);
        down.lx = p.x; down.ly = p.y; down.lt = t; wake(); return; }
      var h = api.pick(p.x, p.y), part = h && h.kind !== "frame" ? h : null, i = part && part.kind === "body" ? part.i : -1, key = part ? part.kind + (part.i != null ? part.i : "") : "";
      cv.classList.toggle("pt", !!h); api.hoverSeal(!!part && part.kind === "seal");
      if (i !== hoverI) { hoverI = i; api.hover(i < 0 ? null : i); showLabel(i); }
      /* coming onto a part ticks as it does on a raised key (a mouse or a pen; a finger presses) */
      if (key !== hoverK) { hoverK = key; if (key && e.pointerType !== "touch") snd("hover"); }
      wake(); });
    function up(e) { delete ptrs[e.pointerId]; if (Object.keys(ptrs).length < 2) pinch0 = 0; if (!down || !api) { down = null; return; } var d = down; down = null; cv.classList.remove("dr");
      if (d.moved) { api.letGo(); wake(); return; }
      if (e.type === "pointercancel") { api.cancel(now()); wake(); return; }
      var held = performance.now() - d.t > 500, h = d.h; api.release(held, now());
      if (h && h.kind === "body") choose(h.i); else if (h && h.kind === "seal") api.flourish();
      wake(); }
    cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
    cv.addEventListener("pointerleave", function () { if (down) return; hoverI = -1; hoverK = ""; cv.classList.remove("pt"); if (api) { api.hover(null); api.hoverSeal(false); } showLabel(-1); });
    cv.addEventListener("wheel", function (e) { if (!e.ctrlKey || !api) return; e.preventDefault(); api.zoom(api.zoomed() * Math.exp(e.deltaY * 0.004)); wake(); }, { passive: false });
    cv.addEventListener("dblclick", function () { if (!api) return; api.zoom(api.zoomed() < 0.95 ? 1 : 0.84); wake(); });
    cv.addEventListener("webglcontextlost", function (e) { e.preventDefault(); lost(); }, false);
  }
  /* a planet chosen: it glides to the front, the pointer on the ring swings to it, and its tool's card rises with the app's card sound */
  function choose(i) { if (!api) return; var id = api.names[i]; showLabel(i);
    api.select(i, function () { snd("cards"); try { if (o.open) o.open(id); } catch (e) {} setTimeout(function () { if (labI === i && hoverI !== i) showLabel(-1); }, 1600); });
    wake(); }
  /* a key pressed from the keyboard presses its part as a finger would: down, and up a moment later */
  function keyPress(h, then) { if (!api) return; api.press(h, now()); snd(pressRole(h)); wake(); setTimeout(function () { if (!api) return; api.release(false, now()); if (then) then(); wake(); }, 140); }
  ["blender", "inkscape", "gimp", "krita", "ffmpeg"].forEach(function (id, i) { var b = mk("button"); b.type = "button"; b.textContent = infoOf(id).name + ": open its card";
    b.addEventListener("focus", function () { if (api) { api.hover(i); showLabel(i); wake(); } });
    b.addEventListener("blur", function () { if (api) api.hover(null); showLabel(-1); });
    b.addEventListener("click", function () { keyPress({ kind: "body", i: i }, function () { choose(i); }); }); keys.appendChild(b); });
  (function () { var s = mk("button"); s.type = "button"; s.textContent = isPhx ? "The Phi: a flourish" : "The seal: a flourish";
    s.addEventListener("click", function () { keyPress({ kind: "seal" }, function () { if (api) api.flourish(); }); });
    s.addEventListener("focus", function () { if (api) { api.hoverSeal(true); wake(); } }); s.addEventListener("blur", function () { if (api) api.hoverSeal(false); }); keys.appendChild(s);
    var g = mk("button"); g.type = "button"; g.textContent = "The globe: a flourish"; g.addEventListener("click", function () { keyPress({ kind: "globe" }); }); keys.appendChild(g); })();

  /* ---- made, lost, failed ---- */
  function make() {
    if (me.dead) return;
    try { api = E.make(cv, { look: lookNow(), land: IMG.land, sealDay: IMG.sealDay, sealNight: IMG.sealNight, phi: IMG.phi, soft: !!W.__oaSoft }); }
    catch (e) { api = null; return fail(e); }
    try { pace = E.pace(api.renderer, W.devicePixelRatio || 1); } catch (e) { pace = null; }
    api.motion(MOT); api.ticks(function () { snd("hover"); });
    framed = ""; vis.classList.remove("lost"); vis.classList.add("on"); layout(); draw(false); wake();
  }
  function lost() { pause(); var old = api; api = null; pace = null; vis.classList.add("lost"); showLabel(-1);
    setTimeout(function () { if (me.dead) return; try { if (old) old.dispose(); } catch (x) {} var c2 = cv.cloneNode(false); vis.replaceChild(c2, cv); cv = c2; hook(); make(); }, 1200); }
  function fail(e) { try { console.warn("Opes astrolabe: " + (e && e.message || e)); } catch (x) {} if (me.dead) return; ctl.drop(); try { if (o.fallback) o.fallback(); } catch (x) {} }

  /* ---- what wakes it, and what it follows ---- */
  function poke() { if (!me.dead && api && shown()) wake(); }
  var EVS = ["pointerdown", "pointermove", "keydown", "wheel", "touchstart"];
  EVS.forEach(function (ev) { W.addEventListener(ev, poke, { passive: true, capture: true }); });
  function vis2() { if (D.hidden) pause(); else if (api) { draw(false); wake(); } }
  D.addEventListener("visibilitychange", vis2);
  function relook() { MOT = motionNow(); if (!api) return; api.setLook(lookNow()); api.motion(MOT); if (labI >= 0) showLabel(labI); if (!running && shown()) draw(false); }
  try { mo = new MutationObserver(relook); mo.observe(D.body, { attributes: true, attributeFilter: ["data-theme", "data-motion"] });
    mo.observe(D.documentElement, { attributes: true, attributeFilter: ["data-phx-pal", "data-phx-metal", "data-ing-metal"] }); } catch (e) {}
  try { mq = W.matchMedia("(prefers-reduced-motion: reduce)"); if (mq.addEventListener) mq.addEventListener("change", relook); } catch (e) { mq = null; }
  try { if (W.IntersectionObserver) { io = new IntersectionObserver(function (es) { es.forEach(function (e) { onScreen = e.isIntersecting; if (!onScreen) pause(); else wake(); }); }, { threshold: 0.02 }); io.observe(host); } } catch (e) {}
  try { if (W.ResizeObserver) { ro = new ResizeObserver(function () { layout(); if (!running && shown()) draw(false); }); ro.observe(host); } } catch (e) {}
  hook();
  var ctl = {
    focus: function (id) { if (!api) return; var i = api.names.indexOf(id); if (i < 0) return; showLabel(i);
      api.select(i, function () { setTimeout(function () { if (labI === i && hoverI !== i) { showLabel(-1); if (api) api.clear(); } }, 1600); }); wake(); },
    flourish: function () { if (api) { api.flourish(); wake(); } },
    wake: function () { if (api && !me.dead) { if (!running) layout(); wake(); } },
    busy: function () { return !!api && (running || api.busy()); },
    on: function () { return !!api && !me.dead; },
    /* for the checks (and a picture of the page): hold one sharp picture still, or let it move again */
    hold: function (on) { if (!api) return; if (on) { pause(); framed = ""; layout(); draw(false); } else wake(); },
    state: function () { return api ? { ratio: api.renderer.getPixelRatio(), step: pace ? pace.step() : 0, load: pace ? pace.load() : 0, running: running, busy: api.busy(), frame: framed,
      spots: api.names.map(function (n, i) { var q = api.screenOf(i); return q ? [n, Math.round(off.x + q.x), Math.round(off.y + q.y)] : null; }), label: lab.classList.contains("on") ? lab.textContent : "" } : null; },
    drop: function () { if (me.dead) return; me.dead = true; pause();
      EVS.forEach(function (ev) { W.removeEventListener(ev, poke, { passive: true, capture: true }); }); D.removeEventListener("visibilitychange", vis2);
      try { if (mo) mo.disconnect(); if (io) io.disconnect(); if (ro) ro.disconnect(); if (mq && mq.removeEventListener) mq.removeEventListener("change", relook); } catch (e) {}
      try { if (api) api.dispose(); } catch (e) {} api = null;
      [vis, lab, keys].forEach(function (e) { if (e && e.parentNode) e.parentNode.removeChild(e); }); host.classList.remove("oa-head"); }
  };
  me.ctl = ctl;
  /* the pictures and the serif first (the zodiac's names are written in it), then the astrolabe, a moment after the page is on screen */
  Promise.all([picture(PICS.land), picture(PICS.sealDay), picture(PICS.sealNight), picture(PICS.phi), fontsReady()]).then(function (r) {
    IMG = { land: r[0], sealDay: r[1], sealNight: r[2], phi: r[3] }; setTimeout(make, 30); });
  return me;
}
W.OpesAstroHead = { mount: mount, engine: function () { return engine(); }, head: function () { return ONE && !ONE.dead ? ONE.ctl : null; } };
})();
try{window.__ingParts["p443"]="running";}catch(_){}
</script>
