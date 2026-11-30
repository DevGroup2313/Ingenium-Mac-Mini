/* ============ PHAISTOS: its own name, pages, logo, Guide and courtyard, over the page it is made from (28 November 2026) ============
   Phaistos is made from Ingenium's Gift edition (nothing of the owner's in it) for her parents: "Phastos is the baby of Ingenium. It is a
   lighter and much more simplified and user-friendly version"; "I don't want any mention of Ingenium, this is an entirely new app with its
   own look and identity"; its pages: Chat and Code, Mentes and Concordia, the Guide and Settings. Every part here is kept in place as the
   page draws and redraws itself (a watcher on the page, never a timer that stops). */
(function (W) {
  "use strict";
  var D = W.document;
  var LOGO = /*PHX_LOGO*/null, WORD = /*PHX_WORD*/"", LEDE = /*PHX_LEDE*/"", EMB = /*PHX_EMB*/null, GOLD = /*PHX_GOLD*/null;
  var KEEP = { home: 1, chat: 1, code: 1, models: 1, blend: 1, guide: 1, settings: 1 };
  /* Home's four doors, each with its own gold emblem (emblems.py) */
  var TILES = [["chat", "Chat", "Talk with a mind on this device, in your own words.", "Start a conversation"],
    ["code", "Code", "Make and change small apps, with a mind beside you.", "Open Code"],
    ["models", "Mentes", "Choose the minds that answer, and keep them on this device.", "Choose a mind"],
    ["blend", "Concordia", "Ask several minds at once, and see where they agree.", "Start a blend"]];
  var ROMAN = { "I": "1", "II": "2", "III": "3", "IV": "4" };
  var HIDE_CH = { "Home": 1, "Vesta": 1, "Your devices": 1, "Making things": 1, "Ingenia": 1, "Scholarship": 1 };   /* 3.8: the side buttons are Phaistos's too */
  /* its own words where the page it is made from speaks of a desk, an orb or the name it came with */
  var SAY = [[/\bPress your orb to enter\./g, "Choose your name to come in."], [/\bPress your orb\./g, "Choose your name."],
    [/\bopens your desk again\b/g, "opens Phaistos again"], [/\bopens your desk\b/g, "opens Phaistos"],
    [/Everything is sealed until its profile signs in again\./g, "Everything stays locked until its person signs in again."],
    [/Each profile opens as its owner chose\./g, "Each person's space opens as its owner chose."],
    [/\bstep I\b/g, "step 1"], [/\bstep II\b/g, "step 2"], [/\bstep III\b/g, "step 3"], [/\bstep IV\b/g, "step 4"],
    [/\bIngenium\b/g, "Phaistos"], [/\bINGENIUM\b/g, "PHAISTOS"], [/\bthe leaf opens the quiet screen\b/g, "the dove opens the quiet screen"],
    [/[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}]/gu, "\u2726"], [/\u2705/g, "\u2713"]];   /* no green, even in a small picture */
  function say(v) { for (var i = 0; i < SAY.length; i++) v = v.replace(SAY[i][0], SAY[i][1]); return v; }
  var TEST = /Ingenium|INGENIUM|the leaf opens|Press your orb|your desk|sealed until its profile|Each profile opens|\bstep (?:I|II|III|IV)\b|[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}\u2705]/u;
  function skip(n) {
    for (var p = n.parentNode; p && p.nodeType === 1; p = p.parentNode) {
      var t = p.tagName; if (t === "SCRIPT" || t === "STYLE" || t === "TEXTAREA" || t === "svg" || t === "CODE" || t === "PRE") return true;
      if (p.classList && (p.classList.contains("msg") || p.classList.contains("cc-msg") || p.isContentEditable)) return true;  /* what people write stays theirs */
    }
    return false;
  }
  function fixText(n) { var v = n.nodeValue; if (v && TEST.test(v) && !skip(n)) { var w = say(v); if (w !== v) n.nodeValue = w; } }
  function rename(root) {
    if (!root) return;
    if (root.nodeType === 3) { fixText(root); return; }
    if (root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n; while ((n = w.nextNode())) fixText(n);
    var els = root.querySelectorAll ? root.querySelectorAll("[title],[aria-label],[placeholder]") : [];
    [].forEach.call(els, function (e) { ["title", "aria-label", "placeholder"].forEach(function (a) { var v = e.getAttribute(a); if (v && TEST.test(v)) e.setAttribute(a, say(v)); }); });
  }
  function logo(host, size, cls) { var e = W.PHL.make(LOGO, { host: host, size: size || 0, cls: cls || "" }); e.classList.add("ph-lamp"); return e; }
  /* ---------- the logo in real gold (gold_render.py), and the pages' emblems: living keys, as Ingenium's seals are ----------
     Her words: "I want to keep its signature look intact and have it be animated and clickable like Ingenium's logo button. I want
     Phaistos' logo buttons to be interactive and amusing in the same way that Ingenium's logo buttons are thoughout the app".
     Under the pointer it lifts and leans toward it, and the light runs across it; pressed, it sinks; let go, it does one of its
     small turns (a hop, a twirl, a wobble, a bow, a spin); at rest the light passes over it now and then. Never a glow at rest. */
  var FX = ["hop", "twirl", "wobble", "bow", "spin"], lastFx = "";
  function still() { try { return W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) { return false; } }
  function shine(el) { if (!el.__sweep || still()) return; el.classList.remove("phx-shine"); void el.offsetWidth; el.classList.add("phx-shine"); clearTimeout(el.__st); el.__st = setTimeout(function () { el.classList.remove("phx-shine"); }, 1250); }
  function flourish(el) {
    if (still()) return;
    var k; do { k = FX[Math.floor(Math.random() * FX.length)]; } while (k === lastFx && FX.length > 1); lastFx = k;
    FX.forEach(function (f) { el.classList.remove("phx-fx-" + f); }); void el.offsetWidth; el.classList.add("phx-fx-" + k);
    clearTimeout(el.__ft); el.__ft = setTimeout(function () { el.classList.remove("phx-fx-" + k); }, 1000);
    try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {}
    shine(el);
  }
  /* 3.7: pressed, the tripod's fire flares: it rises and brightens for a moment, its light spreads over the bowl and the card, a few sparks go
     up, and it settles; the tripod itself only seats a little in its place, as something heavy and standing does */
  function flare(el) {
    el.classList.remove("phx-flare"); void el.offsetWidth; el.classList.add("phx-flare");
    clearTimeout(el.__fl); el.__fl = setTimeout(function () { el.classList.remove("phx-flare"); }, 1600);
    try { Fire.flare(); } catch (e) {}
    try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {}
    shine(el);
  }
  function wireGold(el) {
    el.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { el.classList.add("phx-hov"); shine(el); } });
    el.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse" || still()) return; var r = el.getBoundingClientRect(); if (!r.width) return;
      if (el.__t3d) { el.__t3d.look(0.32 + ((e.clientX - r.left) / r.width - 0.5) * 0.36, 0.24 - ((e.clientY - r.top) / r.height - 0.5) * 0.12); return; }
      var k = el.__calm ? .3 : 1;   /* 3.7: a burning tripod only leans a little toward the pointer */
      el.style.setProperty("--ry", (((e.clientX - r.left) / r.width - .5) * 26 * k).toFixed(1) + "deg");
      el.style.setProperty("--rx", (-((e.clientY - r.top) / r.height - .5) * 22 * k).toFixed(1) + "deg");
    });
    el.addEventListener("pointerleave", function () { el.classList.remove("phx-hov", "phx-down"); el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg"); if (el.__t3d) el.__t3d.look(0.32, 0.24); });
    el.addEventListener("pointerdown", function () { el.classList.add("phx-down"); });
    el.addEventListener("pointerup", function () { el.classList.remove("phx-down"); (el.__calm ? flare : flourish)(el); });
    el.addEventListener("pointercancel", function () { el.classList.remove("phx-down", "phx-hov"); });
    el.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") (el.__calm ? flare : flourish)(el); });
  }
  /* ---------- her three choices (29 November 2026), kept on this device: Colour (Light blue, Blush), Metal (Gold, Silver: "I want the silver
     look built-in as a second option"), Logo (the Carved Phi, and the Golden Tripod: "I want the fire tripod logo added in as a backup option
     and I want the fire inside of the tripod to be made real and 3D and to be animated and look like a real fire") ---------- */
  function opt(name, ok, def) { var v = D.documentElement.getAttribute("data-phx-" + name); return ok.indexOf(v) >= 0 ? v : def; }
  function metalSuf() { return opt("metal", ["gold", "silver"], "gold") === "silver" ? "_s" : ""; }
  function faceSuf() { return D.body && D.body.getAttribute("data-theme") === "night" ? "_n" : (opt("pal", ["sky", "blush"], "sky") === "blush" ? "_b" : ""); }
  function artUrl(kind, k) { var set = GOLD[kind] || {}, m = metalSuf(), f = faceSuf(); return (set[m + f] || set[f] || set[""] || {})[k]; }
  function logoKey() { return "phi"; }   /* 3.8: the Carved Phi alone, wherever the logo stands */
  function logoUrl(k) { var L = GOLD.frames[k || logoKey()] || GOLD.frames.phi; return L[metalSuf()] || L[""]; }
  function goldLogo(size, label, tag, fixed, calm) {
    /* never a <button>: a page's own rules paint every button (by night, a dark square round the logo); it is a plain element that acts as a key */
    var el = D.createElement("span");
    if (tag === "span") el.setAttribute("role", "img"); else { el.setAttribute("role", "button"); el.setAttribute("tabindex", "0"); }
    el.className = "phx-gold phx-gold-logo"; el.setAttribute("aria-label", label || "Phaistos"); el.style.setProperty("--g", size + "px");
    el.innerHTML = '<span class="phx-gold-tilt"><span class="phx-gold-img"></span></span>';
    if (fixed) el.setAttribute("data-phx-fixed", fixed);
    if (calm) { el.__calm = true; el.classList.add("phx-calm"); el.insertAdjacentHTML("afterbegin", '<i class="phx-fire-light" aria-hidden="true"></i>'); }
    el.__sweep = true; wireGold(el); dressLogo(el); return el;
  }
  function dressLogo(el) {
    var key = el.getAttribute("data-phx-fixed") || logoKey();
    var im = el.querySelector(".phx-gold-img"), u = "url(" + logoUrl(key) + ")"; if (im && im.style.backgroundImage !== u) im.style.backgroundImage = u;
    var tilt = el.querySelector(".phx-gold-tilt"), f = tilt && tilt.querySelector(".phx-fire"), want = key === "tripod";
    if (want && !f && tilt) { f = Fire.make(); tilt.insertBefore(f, tilt.firstChild); }
    if (!want && f) { Fire.drop(f); }
  }
  /* ---------- 3.8: the Golden Tripod as a true 3D model (tripod3d.js, drawn by three.js): a cauldron turned on a lathe with a beaded rim,
     two ring handles, three legs, in the same champagne gold and the same light as the other 3D drawings, by day and by night; its live fire
     burns in the bowl and its light falls on the gold. Under the pointer it turns a little toward her; pressed, its fire flares. Her words
     (30 November 2026): "The 3D design of the tripod and fire look very fake and not realistic at all", then, of the model she chose: "Bring
     back this design and commit and push it everywhere. It is the best looking one there" ---------- */
  function tripod3d(size) {
    if (!W.THREE || !W.PhxTripod) return null;
    var el = D.createElement("span"), cv = D.createElement("canvas"), t3;
    el.className = "phx-gold phx-gold-logo phx-calm phx-t3d"; el.setAttribute("role", "button"); el.setAttribute("tabindex", "0");
    el.setAttribute("aria-label", "The Golden Tripod. Press it, and its fire answers."); el.style.setProperty("--g", size + "px");
    cv.width = size; cv.height = Math.round(size * 1.07); el.appendChild(cv);
    try { t3 = W.PhxTripod.make(cv, { w: size, h: Math.round(size * 1.07), ratio: Math.min(1.5, W.devicePixelRatio || 1), night: D.body.getAttribute("data-theme") === "night", dist: 7.5 }); }
    catch (e) { return null; }
    if (!t3) return null;
    el.__t3d = t3; el.__calm = true; wireGold(el); Fire.add3d(cv, t3); return el;
  }
  function emblem(k, size) {
    var el = D.createElement("span"); el.className = "phx-gold phx-emb"; el.setAttribute("aria-hidden", "true"); el.style.setProperty("--g", size + "px"); el.setAttribute("data-k", k);
    el.innerHTML = '<span class="phx-gold-tilt"><img class="phx-gold-pic" alt="" draggable="false" data-phx-art="emblems" data-phx-k="' + k + '"><i class="phx-glint" aria-hidden="true"></i></span>';
    el.style.setProperty("--md-d", (Math.random() * 6).toFixed(1) + "s"); wireGold(el); dressArt(el); return el;
  }
  function dressArt(root) { [].forEach.call((root || D).querySelectorAll("img[data-phx-art]"), function (im) { var u = artUrl(im.getAttribute("data-phx-art"), im.getAttribute("data-phx-k")); if (u && im.getAttribute("src") !== u) im.src = u; }); }
  function dressAll() { dressArt(D); [].forEach.call(D.querySelectorAll(".phx-gold-logo:not(.phx-t3d)"), dressLogo);
    var nt = D.body.getAttribute("data-theme") === "night"; [].forEach.call(D.querySelectorAll(".phx-t3d"), function (el) { if (el.__t3d && el.__t3dN !== nt) { el.__t3dN = nt; try { el.__t3d.setNight(nt); } catch (e) {} } }); }
  /* ---------- the tripod's fire: a real flame, drawn by the graphics chip as it burns (rising turbulence, a licking tip, a white-hot heart);
     it stands behind the bowl's rim, so the bowl holds it; deep orange at its edge, never red, so it never turns violet where it meets a pale
     blue; still under Minimal motion; where the chip cannot draw it, the drawn flame of the logo flickers in its place ---------- */
  var Fire = (function () {
    var VS = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
    var FS = "precision mediump float;uniform vec2 R;uniform float T;uniform float B;" +
      "float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}" +
      "float n(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),u.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),u.x),u.y);}" +
      "float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p*=2.03;a*=.5;}return v;}" +
      "float tongue(vec2 p,float t,float s){float d=fbm(vec2(p.x*2.2+s,p.y*2.6-t));float d2=fbm(vec2(p.x*4.1+3.1+s,p.y*4.6-t*1.8));" +
      "float w=mix(.7,.05,pow(clamp(p.y,0.,1.),.8));float x=p.x+(d-.5)*.62*p.y+(d2-.5)*.16;" +
      "float body=1.-smoothstep(w*.45,w,abs(x));float top=1.-smoothstep(.48+d*.46,1.,p.y);return body*top*(.7+.6*d2);}" +
      /* 3.7: B, the flare when she presses the tripod: the flame stands taller, burns brighter and quicker, its light spreads */
      "void main(){vec2 uv=gl_FragCoord.xy/R;vec2 p=vec2((uv.x-.5)*2.,uv.y/(1.+.42*B));float t=T*(1.55+.9*B);" +
      "float base=smoothstep(0.,.06,p.y);" +
      /* the flame: a main tongue and a second, smaller one that leans and dances beside it */
      "float f=tongue(p,t,0.)*base;float f2=tongue(vec2((p.x-.16*sin(T*1.3))*1.35,p.y*1.25),t*1.2,7.)*base*.8;f=max(f,f2);" +
      /* its white-hot heart, low in the flame */
      "float core=(1.-smoothstep(.05,.42,abs(p.x+(fbm(vec2(p.y*3.,t))-.5)*.2)))*(1.-smoothstep(.1,.6,p.y))*base;" +
      /* sparks rising from it, now and then */
      "float sp=0.;for(int i=0;i<4;i++){float fi=float(i);float k=fract(T*.35+h(vec2(fi,3.7)));vec2 c=vec2((h(vec2(fi,1.1))-.5)*.5+.08*sin(T*2.+fi*2.),.35+k*.7);" +
      "sp+=(1.-k)*smoothstep(.035,0.,length((p-c)*vec2(1.,.7)));}" +
      /* the colour: deep orange at the edge, gold inside, near white at the heart (no red: no violet where it meets a pale blue) */
      "vec3 c=mix(vec3(1.,.55,.14),vec3(1.,.8,.32),smoothstep(.1,.5,f));c=mix(c,vec3(1.,.97,.86),clamp(core*1.3,0.,1.));" +
      "float fa=clamp((f*1.75+core*.4)*(1.+.5*B),0.,1.);" +
      /* the light it gives: a soft warm glow round it */
      "float g=exp(-length(vec2(p.x*1.5,(p.y-.32)*1.15))*3.4)*(.2+.22*B);vec3 gc=vec3(1.,.72,.32);" +
      "float sa=clamp(sp,0.,1.);vec3 sc=vec3(1.,.86,.5);" +
      "vec3 rgb=c*fa+gc*g*(1.-fa);float a=fa+g*(1.-fa);rgb=rgb*(1.-sa)+sc*sa;a=max(a,sa);" +
      "gl_FragColor=vec4(rgb,a);}";
    var live = [], raf = 0, t0 = Date.now();
    function still() { try { return W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) { return false; } }
    function gl(cv) {
      var g = null; try { g = cv.getContext("webgl", { premultipliedAlpha: true, alpha: true, antialias: true }) || cv.getContext("experimental-webgl"); } catch (e) {} if (!g) return null;
      function sh(type, src) { var s = g.createShader(type); g.shaderSource(s, src); g.compileShader(s); return g.getShaderParameter(s, g.COMPILE_STATUS) ? s : null; }
      var v = sh(g.VERTEX_SHADER, VS), f = sh(g.FRAGMENT_SHADER, FS); if (!v || !f) return null;
      var pr = g.createProgram(); g.attachShader(pr, v); g.attachShader(pr, f); g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return null;
      g.useProgram(pr); var b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), g.STATIC_DRAW);
      var loc = g.getAttribLocation(pr, "a"); g.enableVertexAttribArray(loc); g.vertexAttribPointer(loc, 2, g.FLOAT, false, 0, 0);
      return { g: g, R: g.getUniformLocation(pr, "R"), T: g.getUniformLocation(pr, "T"), B: g.getUniformLocation(pr, "B") };
    }
    function draw(x, t) {
      if (x.t3d) { x.t3d.render(t); var hh = x.host || (x.host = x.cv.closest(".phx-gold")); if (hh) hh.style.setProperty("--phx-flick", flick(t).toFixed(3)); return; }
      var cv = x.cv, r = cv.getBoundingClientRect(), dpr = Math.min(1.5, W.devicePixelRatio || 1), w = Math.max(8, Math.round(r.width * dpr)), h = Math.max(8, Math.round(r.height * dpr));
      if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
      var g = x.ctx.g; g.viewport(0, 0, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.uniform2f(x.ctx.R, w, h); g.uniform1f(x.ctx.T, t); g.uniform1f(x.ctx.B, boost()); g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
      /* the light it gives the gold round it, flickering with it (a few slow and quick waves, never steady) */
      var host = x.host || (x.host = cv.closest(".phx-gold")); if (host) host.style.setProperty("--phx-flick", flick(t).toFixed(3));
    }
    /* 3.7 (heat): the fire rests. It drew about thirty frames a second for as long as the app was open, out of sight or not, with no one
       there; now it burns at 24 frames a second while she is at the app, burns on quietly at 8 after 40 seconds without a touch, a key or
       the pointer, and draws nothing while the window is hidden or not the one in front, or no fire is in view; the first touch wakes it.
       It is drawn at the screen's own sharpness only up to 1.5. */
    var last = 0, touched = Date.now(), resting = false, IDLE = 40000, flareAt = 0;
    function boost() { var a = (Date.now() - flareAt) / 1000; return a < 0 || a > 2.2 ? 0 : (a < .18 ? a / .18 : Math.exp(-(a - .18) * 2.1)); }
    function flick(t) { return Math.max(.35, Math.min(1, .72 + .12 * Math.sin(t * 6.1) + .08 * Math.sin(t * 13.7 + 1.3) + .06 * Math.sin(t * 23.3 + .4) + .35 * boost())); }
    function flare() { flareAt = Date.now(); live.forEach(function (x) { if (x.t3d) try { x.t3d.flare((flareAt - t0) / 1000); } catch (e) {} }); wake(); }
    function front() { try { return !D.hidden && (typeof D.hasFocus !== "function" || D.hasFocus()); } catch (e) { return true; } }
    function wake() { touched = Date.now(); if (resting) { resting = false; D.documentElement.classList.remove("phx-rest"); } if (!raf && live.length) raf = requestAnimationFrame(loop); }
    ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "focus"].forEach(function (ev) { W.addEventListener(ev, wake, { passive: true, capture: true }); });
    D.addEventListener("visibilitychange", function () { if (!D.hidden) wake(); });
    function loop() {
      raf = 0; var now = Date.now();
      live = live.filter(function (x) { return x.cv.isConnected; });
      if (!live.length) return;
      var seen = live.some(function (x) { return x.ctx && x.cv.offsetParent; });
      if (still()) { live.forEach(function (x) { if (x.ctx && x.cv.offsetParent && !x.stillDrawn) { x.stillDrawn = 1; try { draw(x, 1.3); } catch (e) {} } }); return; }
      if (!front() || !seen) {
        /* hidden, behind another window, or no fire in view: nothing is drawn; a fire out of view is looked for again now and then */
        resting = true; D.documentElement.classList.add("phx-rest");
        if (!seen && front()) setTimeout(function () { if (!raf) raf = requestAnimationFrame(loop); }, 1500);
        return;
      }
      /* 3.7: while she is at the app it burns at 24 frames a second; after 40 seconds without a touch it burns on, quietly, at 8 */
      var idle = now - touched > IDLE && !boost(), every = idle ? 125 : 41;
      if (idle && !resting) { resting = true; D.documentElement.classList.add("phx-rest"); }
      if (now - last >= every) { last = now; var t = (now - t0) / 1000;
        live.forEach(function (x) { if (x.ctx && x.cv.offsetParent) try { draw(x, t); } catch (e) {} }); }
      if (idle) setTimeout(function () { if (!raf) raf = requestAnimationFrame(loop); }, every); else raf = requestAnimationFrame(loop);
    }
    function make() {
      var wrap = D.createElement("span"); wrap.className = "phx-fire"; var cv = D.createElement("canvas"); wrap.appendChild(cv);
      var ctx = gl(cv);
      if (!ctx) { wrap.innerHTML = GOLD.flame || ""; wrap.classList.add("phx-fire-drawn"); return wrap; }
      live.push({ cv: cv, ctx: ctx }); if (!raf) raf = requestAnimationFrame(loop); return wrap;
    }
    function drop(wrap) { var cv = wrap.querySelector("canvas"); live = live.filter(function (x) { return x.cv !== cv; }); try { var c = cv && cv.getContext("webgl"); var e = c && c.getExtension("WEBGL_lose_context"); if (e) e.loseContext(); } catch (e) {} wrap.remove(); }
    /* 3.8: the Golden Tripod in 3D (tripod3d.js) burns in the same loop, at the same pace, resting as the fire rests */
    function add3d(cv, t3d) { live.push({ cv: cv, ctx: true, t3d: t3d }); if (!raf) raf = requestAnimationFrame(loop); }
    return { make: make, drop: drop, flare: flare, add3d: add3d };
  })();
  /* 3.7 (heat): the whole app rests after 40 seconds without a touch, a key or the pointer, and while its window is hidden or not the one
     in front: Phaistos's own moving parts (the logo's sway and passing light, the medallions, the fire) wait, still, and the first touch
     wakes them (html.phx-rest, design.css). A reply being written goes on as it is. */
  (function () {
    var t = Date.now(), H = D.documentElement;
    function on() { t = Date.now(); H.classList.remove("phx-rest"); }
    ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "focus"].forEach(function (ev) { W.addEventListener(ev, on, { passive: true, capture: true }); });
    setInterval(function () {
      var away = D.hidden || (typeof D.hasFocus === "function" && !D.hasFocus());
      if (away || Date.now() - t > 40000) H.classList.add("phx-rest");
    }, 2000);
  })();
  /* at rest, now and then, the light passes over the logo where it can be seen */
  setInterval(function () {
    if (still() || D.hidden || D.documentElement.classList.contains("phx-rest")) return;  /* 3.7: and not while the app rests */
    [].forEach.call(D.querySelectorAll(".phx-gold-logo"), function (el) { if (el.offsetParent && !el.classList.contains("phx-hov") && Math.random() < .55) shine(el); });
  }, 7000);
  function brand() {
    var b = D.querySelector(".topbar .brand");
    if (b && !b.querySelector(".ph-brand")) {
      var s = D.createElement("span"); s.className = "ph-brand"; s.appendChild(goldLogo(28, "Phaistos", "span")); s.insertAdjacentHTML("beforeend", '<span class="phx-brandname">Phaistos</span>'); b.appendChild(s);
      b.title = "Phaistos"; b.setAttribute("aria-label", "Phaistos: open the welcome");
    }
    var seal = D.getElementById("introSeal");
    if (seal && !seal.querySelector(".phx-gold")) { [].forEach.call(seal.children, function (c) { c.style.display = "none"; }); var sw = Math.round(seal.getBoundingClientRect().width) || 96; seal.appendChild(goldLogo(sw, "Phaistos", "span")); }
  }
  /* ---------- the courtyard's head: the logo, the wordmark, the day and the words, kept in step with the sign-in's own ---------- */
  var DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  /* 3.7: the day in Latin, as the family writes its dates and as Phaistos names its pages (her words: "please rewrite the live English date
     on Phaistos to either Latin or Ancient Greek to match the visuals and identity of the app"): the day of the week, the day of the month
     in Roman numerals and the month in the genitive, Dies Solis · XXIX Novembris; the English date stays under the pointer */
  function roman(n) { var v = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]], s = ""; v.forEach(function (p) { while (n >= p[0]) { s += p[1]; n -= p[0]; } }); return s; }
  function todayEn() { var d = new Date(); return DAYS[d.getDay()] + ", " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  /* 3.7, her words (30 November 2026): "I want the latin date to be in Roman numerals, not written out": the day, the month and the year in
     Roman numerals, as a date is cut in stone (XXX · XI · MMXXVI) */
  function today() { var d = new Date(); return roman(d.getDate()) + " · " + roman(d.getMonth() + 1) + " · " + roman(d.getFullYear()); }
  function court() {
    var st = D.getElementById("sioStage"); if (!st) return;
    var head = st.querySelector(".sio-head"); if (!head) return;
    var mk = head.querySelector(".phx-mark");
    if (!mk) {
      mk = D.createElement("div"); mk.className = "phx-mark";
      var key = goldLogo(96, "Phaistos. Press it for fun.");
      mk.appendChild(key); mk.insertAdjacentHTML("beforeend", '<span class="phx-word">Phaistos</span>');   /* the name in the family's serif, as in the top bar */
      var dy = D.createElement("div"); dy.className = "phx-day"; var h = D.createElement("h1"); h.className = "phx-hello"; var p = D.createElement("p"); p.className = "phx-sub";
      head.insertBefore(mk, head.firstChild); head.appendChild(dy); head.appendChild(h); head.appendChild(p);
    }
    var set = function (sel, t) { var e = head.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; };
    set(".phx-day", today());
    set(".phx-hello", say((head.querySelector(".sio-hello") || {}).textContent || ""));
    set(".phx-sub", say((head.querySelector(".sio-sub") || {}).textContent || ""));
    /* the portraits stand under the words, wherever the words end */
    try { var hb = Math.round(head.getBoundingClientRect().bottom); if (hb > 0 && st.__hb !== hb) { st.__hb = hb; st.style.setProperty("--phx-hb", hb + "px"); } } catch (e) {}
  }
  /* ---------- Phaistos's own pages: Home, and a plaque with its emblem at the head of each ---------- */
  function setText(root, sel, t) { var e = root.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; }
  function go(page) { var b = D.querySelector('.dock .nav-btn[data-page="' + page + '"]'); if (b) b.click(); }
  function greet() { var h = new Date().getHours(); return h < 12 ? "Good morning" : h < 18 ? "Good afternoon" : "Good evening"; }
  function art(host, k, size) {
    if (!host || host.querySelector(":scope > .phx-pl-art")) return;
    var a = D.createElement("div"); a.className = "phx-pl-art"; a.appendChild(emblem(k, size || 132)); host.appendChild(a);
  }
  function eyebrow(words, t) { if (!words || words.querySelector(":scope > .phx-eyebrow")) return; var e = D.createElement("div"); e.className = "phx-eyebrow"; e.textContent = t; words.insertBefore(e, words.firstChild); }
  function home() {
    var pg = D.getElementById("page-home"), hx = D.getElementById("hx"); if (!pg || !hx) return;
    var box = pg.querySelector(".phx-home");
    if (!box) {
      box = D.createElement("section"); box.className = "phx-home";
      /* Ingenium's own head (as its Ingenia head is made): the words and keys at the left, the gold logo standing free at the right */
      box.innerHTML = '<div class="phx-plaque phx-hero"><div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1><p class="phx-lede"></p>' +
        '<div class="phx-keys"></div><div class="phx-paper" hidden><span>Next</span><p class="phx-small"></p></div><p class="phx-hint">Press the golden tripod, and its fire answers.</p></div>' +
        '<div class="phx-pl-art"></div></div><div class="phx-tiles" role="list"></div>';
      /* 3.7: the welcome card's own drawing is the Golden Tripod, burning, whatever logo the header wears (her words, 30 November 2026: "replace
         the Phaistos curved Phi logo from the Welcome card and instead put the tripod 3D design ... animate the fire ... lifelike like a real 3D
         fire burning on the tripod ... animated on hover like the rest of the app ... clickable but appropriate to the design, it is supposed
         to be a live burning tripod, its not supposed to jump up and down and flip side to side") */
      box.querySelector(".phx-pl-art").appendChild(tripod3d(334) || goldLogo(210, "The Golden Tripod. Press it, and its fire answers.", null, "tripod", true));
      var tiles = box.querySelector(".phx-tiles");
      /* each room a card: its medallion, its name in the serif, what it is for, and its key (the whole card opens it too) */
      TILES.forEach(function (t) {
        var b = D.createElement("article"); b.className = "phx-tile"; b.setAttribute("role", "listitem"); b.setAttribute("data-room", t[0]);
        b.appendChild(emblem(t[0], 84));
        b.insertAdjacentHTML("beforeend", '<span class="phx-tile-name"></span><span class="phx-tile-says"></span><span class="phx-tile-keys"><button type="button" class="btn phx-key phx-tile-key"></button></span>');
        b.querySelector(".phx-tile-name").textContent = t[1]; b.querySelector(".phx-tile-says").textContent = t[2];
        var kb = b.querySelector(".phx-tile-key"); kb.textContent = t[3]; kb.setAttribute("aria-label", t[3] + ": " + t[1]);
        b.addEventListener("click", function (e) { if (e.target.closest(".phx-gold")) return; go(t[0]); });
        tiles.appendChild(b);
      });
      /* what Phaistos keeps, said once, plainly (as Carpe Diem says it is offline by design) */
      var keep = D.createElement("div"); keep.className = "phx-keep";
      keep.innerHTML = '<span class="phx-keep-mark" aria-hidden="true">\u2726</span><div><b>On this device</b><p>Your conversations, the minds you keep and your settings stay on this device.</p></div>';
      box.appendChild(keep);
      hx.parentNode.insertBefore(box, hx);
    }
    setText(box, ".phx-eyebrow", today());
    var eb = box.querySelector(".phx-eyebrow"); if (eb && eb.title !== todayEn()) { eb.title = todayEn(); eb.setAttribute("lang", "la"); }
    var hello = say((D.getElementById("hxHello") || {}).textContent || "").trim();
    setText(box, ".phx-title", hello || greet());
    setText(box, ".phx-lede", LEDE);
    /* the next step is the page's own (it changes as a model is fetched): its words and its keys, mirrored here */
    var nx = hx.querySelector(".hx-next"), keys = box.querySelector(".phx-keys");
    var src = nx ? [].filter.call(nx.querySelectorAll("button"), function (b) { return !b.hidden && b.style.display !== "none" && b.textContent.trim(); }) : [];
    var sig = src.map(function (b) { return b.textContent.trim(); }).join("|");
    if (keys.__sig !== sig) {
      keys.__sig = sig; keys.innerHTML = "";
      src.forEach(function (b, i) {
        var k = D.createElement("button"); k.type = "button"; k.className = "phx-key btn" + (i === 0 ? " gold primary" : ""); k.textContent = say(b.textContent.trim());
        k.addEventListener("click", function () { b.click(); }); keys.appendChild(k);
      });
    }
    var np = nx ? nx.querySelector("p") : null, note = np ? say(np.textContent.trim()) : "";
    setText(box, ".phx-small", note); var pp = box.querySelector(".phx-paper"); if (pp && pp.hidden !== !note) pp.hidden = !note;
  }
  function plaque(page, k, brow) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    var h = sec.querySelector(":scope > .page-title"), l = sec.querySelector(":scope > .lede"), pq = sec.querySelector(":scope > .phx-plaque");
    if (!pq) {
      /* 3.7: the Guide's and Settings's heads stand as tall as every other page's, their medallions as large (236, as Mentes's and
         Concordia's), swaying under the pointer and answering a press as theirs do (her words: "give the Guide and Settings page their own
         3D headers ... consistent with the other pages' 3D headers ... animated and clickable") */
      pq = D.createElement("div"); pq.className = "phx-plaque phx-full";
      pq.innerHTML = '<div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1><p class="phx-lede"></p></div>';
      art(pq, k, 236); sec.insertBefore(pq, h || sec.firstChild);
    }
    setText(pq, ".phx-eyebrow", brow); setText(pq, ".phx-title", h ? h.textContent.trim() : ""); setText(pq, ".phx-lede", l ? say(l.textContent.trim()) : "");
  }
  function hello(page, k) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    [].forEach.call(sec.querySelectorAll("*"), function (e) {
      if (e.children.length || e.closest(".phx-hello-art,.msg,.cm-editor,textarea")) return;
      var t = (e.textContent || "").trim();
      if (!t || t.length > 3 || /[A-Za-z0-9]/.test(t) && t !== "</>") return;
      var r = e.getBoundingClientRect(); if (!r.width || r.top > 700) return;
      var nx = e.nextElementSibling; if (!nx || !/^Good (morning|afternoon|evening)/.test((nx.textContent || "").trim())) return;
      if (e.style.display !== "none") e.style.display = "none";
      if (!e.previousElementSibling || !e.previousElementSibling.classList.contains("phx-hello-art")) {
        var a = D.createElement("div"); a.className = "phx-hello-art"; a.appendChild(emblem(k, 84)); e.parentNode.insertBefore(a, e);
      }
    });
  }
  function heads() {
    var tm = D.querySelector("#page-models .tr-head"); if (tm) { art(tm, "models", 236); eyebrow(D.querySelector("#page-models .tr-words"), "Minds"); }
    var tb = D.querySelector("#page-blend .bx-head"); if (tb) { art(tb, "blend", 236); eyebrow(D.querySelector("#page-blend .bx-words"), "Minds"); }
    [].forEach.call(D.querySelectorAll("#page-blend .bx-steps li *"), function (e) { if (e.children.length) return; var n = ROMAN[(e.textContent || "").trim()]; if (n) e.textContent = n; });
    plaque("guide", "guide", "Help"); plaque("settings", "settings", "Help");
    /* (the chat box keeps its own small star: no gold drawing in it, at her word) */
  }
  function welcome() {
    var c = D.querySelector("#introDoor .intro-card"); if (!c) return;
    var l = c.querySelector(".intro-lede"); if (l && LEDE && l.textContent !== LEDE) l.textContent = LEDE;
  }
  function groups() {
    var dock = D.querySelector(".dock"); if (!dock) return;
    [].forEach.call(dock.querySelectorAll(".nav-btn[data-page]"), function (b) { var v = KEEP[b.getAttribute("data-page")] ? "" : "none"; if (b.style.display !== v) b.style.display = v; });
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) { var t = l.textContent.trim(); if (t === "Studio") l.textContent = "Talk"; else if (t === "Learn") l.textContent = "Help"; });
    /* Home stands first, above the groups */
    var hm = dock.querySelector('.nav-btn[data-page="home"]'), fl = dock.querySelector(".grp-label");
    if (hm && fl && hm.compareDocumentPosition(fl) & Node.DOCUMENT_POSITION_PRECEDING) fl.parentNode.insertBefore(hm, fl);
    var m = dock.querySelector('.nav-btn[data-page="models"]');
    if (m && !dock.querySelector(".ph-minds")) { var lab = D.createElement("div"); lab.className = "grp-label ph-minds"; lab.textContent = "Minds"; m.parentNode.insertBefore(lab, m); }
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) {
      var e = l.nextElementSibling, seen = false;
      while (e && !e.classList.contains("grp-label")) { if (e.style.display !== "none" && e.classList.contains("nav-btn") && e.getAttribute("data-page")) seen = true; e = e.nextElementSibling; }
      var v = seen ? "" : "none"; if (l.style.display !== v) l.style.display = v;
    });
    /* 3.8: the side keys stand again, every one with its work (the bell, Day or night, Clepsydra, Schedae, a thought caught, the quiet screen),
       in Phaistos's own dress (design.css), at her word: "I want you to add the side emoji buttons and all of their functions and Schedae's
       sticky notes and Clepsydra's timer with full and absolute parity" */
  }
  function guide() {
    var g = D.getElementById("page-guide"); if (!g) return; var n = 0;
    [].forEach.call(g.querySelectorAll(".tour-entry-chap"), function (c) {
      var s = c.querySelectorAll("span"), name = s.length > 1 ? s[1].textContent.trim() : "";
      if (HIDE_CH[name]) { if (c.style.display !== "none") c.style.display = "none"; } else { n++; if (s[0] && s[0].textContent !== String(n)) s[0].textContent = String(n); }
    });
    var cnt = g.querySelector(".gt2-count"); if (cnt && n && cnt.textContent !== n + " chapters") cnt.textContent = n + " chapters";
    [].forEach.call(g.querySelectorAll(".rm-tab"), function (t) { if (/Making and study/.test(t.textContent)) t.style.display = "none"; });
  }
  /* ---------- 3.8: the side keys, as Ingenium's, every one with its work (her words, 30 November 2026: "I want you to add the side emoji
     buttons and all of their functions and Schedae's sticky notes and Clepsydra's timer with full and absolute parity"). Two of them spoke of
     a page Phaistos does not have (Vesta): the thought bubble's Inbox no longer offers Steps (they live on Vesta), and the time on the top bar
     opens Clepsydra ---------- */
  function clockKey(e) { if (e) { e.preventDefault(); e.stopPropagation(); } var f = D.getElementById("fabTimer"); if (f) f.click(); }
  function side() {
    var q = D.querySelector("#fabQuiet > span"); if (q && q.textContent !== "\uD83D\uDD4A\uFE0F") q.textContent = "\uD83D\uDD4A\uFE0F";
    try { var P = W.IngInbox && W.IngInbox.places; if (P) for (var i = P.length - 1; i >= 0; i--) if (P[i] && P[i].key === "task") P.splice(i, 1); } catch (e) {}
    var c = D.getElementById("clockPill");
    if (c) { if (c.onclick !== clockKey) c.onclick = clockKey;
      if (c.__phx !== 1) { c.__phx = 1; c.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") clockKey(e); }, true); }
      var tt = "The time. Press it for Clepsydra, the water clock."; if (c.title !== tt) c.title = tt; }
  }
  var KT = 0;
  function keys() {
    var now = Date.now(); if (now - KT < 1200) return; KT = now;
    var acc = getComputedStyle(D.documentElement).getPropertyValue("--accent").trim(); if (!acc) return;
    var d = D.createElement("i"); d.style.color = acc; D.body.appendChild(d); var A = getComputedStyle(d).color; d.remove();
    [].forEach.call(D.querySelectorAll("button,[role=button],a.btn,.chip,.rm-tab,.rm-step"), function (e) {
      if (!e.offsetParent || e.classList.contains("ph-keyfix") || e.classList.contains("rm-tab") || e.closest(".sio-orb,.phl,#sioStage,.brand,.phx-gold,.sticky-note,.tc-el,.rail-btn,.chat-grip")) return;   /* 3.8: never the logo, a note, the thought bubble's bar or a side key */
      var cs = getComputedStyle(e);
      if (cs.backgroundColor === A || (cs.backgroundImage || "").indexOf(A) >= 0 || cs.color === "rgb(255, 255, 255)") e.classList.add("ph-keyfix");
    });
  }
  function bar() {
    var d = D.getElementById("statusDot"); var pill = d && (d.closest("button") || d.parentElement);
    if (pill && /At the/.test(pill.textContent)) pill.style.display = "none";
    [].forEach.call(D.querySelectorAll(".topbar button"), function (x) { if (x.textContent.trim() === "›") x.style.display = "none"; });
  }
  function type() {
    [].forEach.call(D.querySelectorAll("h1,h2,h3,h4,.page-title,.sec,[class*=hello],[class*=greet],[class*=title]"), function (e) {
      if (e.__phx || e.closest("#sioStage")) return; e.__phx = 1;
      if (/Cormorant|Setup Serif|Iowan|Palatino|Georgia/i.test(getComputedStyle(e).fontFamily)) { e.style.fontFamily = '-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,"Helvetica Neue",Arial,sans-serif'; e.style.fontWeight = "600"; e.style.letterSpacing = "-.01em"; }
    });
  }
  /* ---------- its colours (29 November 2026): the palette chosen (lemon until she chooses), and the Display chooser ---------- */
  /* (29 November: her choice, "I choose the light blue colour but I want the blush colour as backup": Light blue, and Blush beside it) */
  var PALS = [["sky", "Light blue", "linear-gradient(135deg,#dfeefb 50%,#8dbbe4 50%)"], ["blush", "Blush", "linear-gradient(135deg,#fde7ea 50%,#e9a6b6 50%)"]];
  var CHOICE = { pal: { def: "sky", list: PALS, label: "Colour" },
    metal: { def: "gold", label: "Metal", list: [["gold", "Gold", "radial-gradient(circle at 35% 30%,#fff7e0,#e9cf8e 45%,#b8954a)"], ["silver", "Silver", "radial-gradient(circle at 35% 30%,#ffffff,#e2ddd4 45%,#a9a296)"]] },
    logo: { def: "phi", label: "Logo", list: [["phi", "The Carved Phi", "#ffffff"], ["tripod", "The Golden Tripod", "#ffffff"]] } };
  function choose(name, v) { var c = CHOICE[name], ok = c.list.map(function (x) { return x[0]; });
    try { if (v) localStorage.setItem("phx-" + name, v); v = v || localStorage.getItem("phx-" + name) || c.def; } catch (e) { v = v || c.def; }
    if (ok.indexOf(v) < 0) v = c.def;
    if (D.documentElement.getAttribute("data-phx-" + name) !== v) D.documentElement.setAttribute("data-phx-" + name, v);
    [].forEach.call(D.querySelectorAll('.phx-pal[data-c="' + name + '"] button'), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === v ? "true" : "false"); });
    try { dressAll(); } catch (e) {} }
  function pal(v) { choose("pal", v); }
  W.__phaistosPalette = pal; W.__phaistosChoose = choose;
  function chooser() {
    var t = D.getElementById("dpTheme"); if (!t || D.getElementById("phxPal")) return; var row = t.closest(".dp-row"); if (!row) return; var at = row;
    ["pal", "metal"].forEach(function (name) { var c = CHOICE[name];   /* 3.8: no Logo choice; the Carved Phi alone (the tripod burns on Home) */
      var r = D.createElement("div"); r.className = "dp-row"; r.innerHTML = '<div class="dp-label"></div><div class="phx-pal" role="group"></div>';
      r.querySelector(".dp-label").textContent = c.label; var g = r.querySelector(".phx-pal"); g.setAttribute("data-c", name); g.setAttribute("aria-label", "Phaistos's " + c.label.toLowerCase()); if (name === "pal") g.id = "phxPal";
      c.list.forEach(function (p) { var b = D.createElement("button"); b.type = "button"; b.setAttribute("data-v", p[0]); b.title = p[1]; b.setAttribute("aria-label", p[1]);
        if (name === "logo") { b.className = "phx-logo-pick"; b.style.backgroundImage = "url(" + ((GOLD.frames[p[0]] || GOLD.frames.phi)[""]) + ")"; } else b.style.background = p[2];
        b.addEventListener("click", function () { choose(name, p[0]); }); g.appendChild(b); });
      at.parentNode.insertBefore(r, at.nextSibling); at = r; choose(name); });
  }
  /* by day no dark mustard: a key or a word painted from Ingenium's violet (a dark gold now) takes the palette */
  function rgbs(str) { var out = [], re = /rgba?\(([^)]+)\)/g, m; while ((m = re.exec(str || ""))) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); if (p.length >= 3 && (p.length < 4 || p[3] > .3)) out.push(p); } return out; }
  function hl(c) { var r = c[0] / 255, g = c[1] / 255, b = c[2] / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn, h = 0, s = 0;
    if (d > 1e-6) { s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; if (h < 0) h += 360; } return [h, l, s]; }
  function mustard(c) { var x = hl(c); return x[0] >= 28 && x[0] <= 62 && x[2] >= .28 && x[1] <= .62 && x[1] >= .1; }
  /* 3.7: a cream where Ingenium has a lavender (the builder moves each light purple to the old Primrose): by day it takes the palette's own
     light colour, light blue in Light blue (her words: "apply the light blue or gold colours to the buttons in Phaistos that are amethyst or
     lavender inside of Ingenium"; design.css, .phx-lav); by night nothing changes (black and gold) */
  function cream(c) { var x = hl(c); return x[0] >= 30 && x[0] <= 62 && x[2] >= .80 && x[2] <= .965 && x[1] >= .25; }
  var GSEEN = new WeakSet(), GT = 0;
  function guard(root) {
    if (D.body.getAttribute("data-theme") === "night") return;
    root = root || D.querySelector(".page.active") || D.body; if (!root || root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_ELEMENT, null), e = root, n = 0;
    do {
      if (GSEEN.has(e)) continue; var tg = e.tagName; if (tg === "SCRIPT" || tg === "STYLE" || tg === "IMG" || tg === "CANVAS" || tg === "svg" || tg === "path" || tg === "INPUT" || tg === "TEXTAREA") continue;
      if (e.closest && e.closest(".phx-gold,.phx-plaque .phx-pl-art,#sioStage,.sticky-note,.tc-el,.brand")) continue;   /* 3.8: a note's ink and the thought bubble's bar are their own */
      /* 3.8: a status's own colour is never moved (the engine's dot green or amber, a model's swatch): it is its meaning, not a purple */
      if (/(^|\s)(dot|swatch|sw|sch-dot|ld|led|st-dot)(\s|$)/.test(String(e.className || "")) || (e.offsetWidth <= 14 && e.offsetHeight <= 14)) continue;
      if (!e.offsetParent && e !== D.body) continue; GSEEN.add(e); if (++n > 4000) break;
      var cs = getComputedStyle(e), c = rgbs(cs.color)[0];
      if (c && mustard(c) && e.childNodes.length && [].some.call(e.childNodes, function (x) { return x.nodeType === 3 && x.nodeValue.trim(); })) e.classList.add("phx-acc-t");
      var bg = rgbs(cs.backgroundImage).concat(rgbs(cs.backgroundColor));
      if (bg.some(mustard)) {
        var key = tg === "BUTTON" || (tg === "A" && /btn|k\b|key/.test(e.className)) || e.getAttribute("role") === "button";
        e.classList.add(key ? "ph-keyfix" : "phx-acc-bg");
      } else if (bg.some(cream)) e.classList.add("phx-lav");
      var bd = rgbs(cs.borderTopColor)[0]; if (bd && mustard(bd) && parseFloat(cs.borderTopWidth) > 0) e.classList.add("phx-acc-bd");
    } while ((e = w.nextNode()));
  }
  /* Mentes: the turret's cartridges, made again as Phaistos's own house medallions (their initial raised in gold on pearl; black enamel by night) */
  var HOUSE = { "lu-velox": "V", "lu-scriba": "S", "lu-magister": "M", "lu-faber": "F", "lu-oracle": "O" };
  function carts() {
    if (!GOLD.houses) return;
    if (!carts.__seen) { carts.__seen = 1; try { new MutationObserver(function () { dressAll(); }).observe(D.body, { attributes: true, attributeFilter: ["data-theme"] }); } catch (e) {} }
    [].forEach.call(D.querySelectorAll("#page-models .tm-stage,#page-models .tm-key"), function (k) {
      if (k.querySelector(".phx-cart")) return; var t = k.closest(".lu-tile"), ch = null;
      if (t) for (var c in HOUSE) if (t.classList.contains(c)) ch = HOUSE[c];
      var d = D.createElement("img"); d.alt = ""; d.className = "phx-cart"; d.draggable = false;
      d.setAttribute("data-phx-art", ch ? "houses" : "emblems"); d.setAttribute("data-phx-k", ch || "models"); k.appendChild(d); dressArt(k);
    });
  }
  function all(q) {
    try { brand(); } catch (e) {} try { court(); } catch (e) {} try { welcome(); } catch (e) {} try { groups(); } catch (e) {}
    try { home(); } catch (e) {} try { heads(); } catch (e) {}
    try { if (q) q.forEach(rename); else rename(D.body); } catch (e) {}
    try { guide(); } catch (e) {} try { keys(); } catch (e) {} try { bar(); } catch (e) {} try { chooser(); } catch (e) {} try { carts(); } catch (e) {} try { side(); } catch (e) {}
    try { var now = Date.now(); if (q && q.length) q.forEach(function (x) { if (x && x.nodeType === 1) guard(x); }); if (!q || now - GT > 2500) { GT = now; guard(null); } } catch (e) {}   /* (its titles keep their serif now: the old turning of serif titles into sans is gone) */
    if (D.title !== "Phaistos") D.title = "Phaistos";
  }
  var Q = [], due = 0;
  function soon() { if (due) return; due = setTimeout(function () { due = 0; var q = Q; Q = []; all(q.length > 400 ? null : q); }, 120); }
  function start() {
    W.PHL.style(); all(null);
    try {
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) { var m = ms[i]; if (m.type === "characterData") Q.push(m.target); else for (var j = 0; j < m.addedNodes.length; j++) Q.push(m.addedNodes[j]); }
        soon();
      }).observe(D.body, { childList: true, subtree: true, characterData: true });
    } catch (e) {}
    /* the sign-in's own words change without new nodes now and then (a greeting at a new hour): the head is read again each second */
    setInterval(function () { try { court(); } catch (e) {} }, 500);
    W.addEventListener("resize", function () { try { court(); } catch (e) {} });
  }
  if (D.body) start(); else D.addEventListener("DOMContentLoaded", start);
  W.__phaistos = { all: function () { all(null); }, say: say };
})(window);
