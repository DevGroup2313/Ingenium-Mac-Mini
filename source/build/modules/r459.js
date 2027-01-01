<style id="r459-css">
/* ============ R459 · THE GUIDE AND SETTINGS IN HEADS OF THEIR OWN, AND THE INSTRUMENTS SHE APPROVED (27 December 2026) ============
   The owner's words: "Ingenium's Settings and Guide pages need their own instruments and designs as well." Of a first live attempt: "These
   are too light on Day mode and too dark on Night mode, They are overly smooth and glossy". She then chose from rendered previews (Blender,
   Cycles): the compass's metal and crystal finish; for the Guide the star chart, the orrery, the guidebook and the celestial globe; for
   Settings the watch movement, the combination dial, the gyroscope and the control panel; for Mentes and Concordia the turret and the
   movement. Of a live redraw of those: "These are not the designs that I approved of. Please stop and put the ones that I chose and not
   this mess." And of the previews: "the light silver metal is too smooth and glossy and [lacks] colour contrast and definition for the
   Settings page instrument and the control panel, basically they all need to be sharpened and look more crisp and sharp, this goes for
   all of the pages and their instruments."
   So each instrument is the very picture she approved, refined as she asked (satin turned silver, darker steel and violet enamel beside
   it, crisper), rendered in layers: what turns is a layer of its own, turned in its own plane as the camera saw it, so that at rest the
   instrument is the picture itself. Its parts answer the pointer and a press (the rooms open, the wheels turn, the knobs click, the
   toggles flip), it leans toward the pointer with its layers a little apart, sways slowly, sinks with a sound when pressed, and follows
   Day and Night at once. With Minimal motion it rests. The pictures are in the block ing-scene-instruments, which Ingenium's build fills
   and carried.py keeps beside the page in the repositories (about 12 MB, which would otherwise take the page near GitHub's limit for one
   file), read the first time an instrument is wanted (ingFill), its length and fingerprint checked.
   9.18 (1 January 2027). Her words: "All of the instruments need to match and have the same gold colour and be changeable from gold to
   silver on the 3D header card." So every picture is rendered twice, in the fuller gold she approved for Lector's instruments and in the
   silver of 27 December, the gold in ing-scene-instruments and the silver in ing-scene-instruments-silver; a small coin in each head's
   corner well turns every instrument, those drawn live too, to the other metal. And since 9.17 these heads are in every edition and profile:
   her words, "I WAS VERY CLEAR ABOUT WANTING FULL PARITY ACROSS THE BUILDS AND EDITIONS." */
/* INGENIUM · THE HEADS' CITIES: the city's layer inside each head, and the Guide's and Settings's new heads (in preparation) */
.ihx-head{isolation:isolate}
.ihx-head>.ihx-pool{position:absolute;inset:0;z-index:0;border-radius:inherit;overflow:hidden;pointer-events:none;background-size:cover;background-position:center 46%;background-repeat:no-repeat}
.ihx-head>.ihx-pool>canvas{position:absolute;inset:0;width:100%;height:100%;display:block;border-radius:inherit}
#page-models .tr-head.ihx-head{overflow:hidden}
#page-models .tr-head.ihx-head>.tr-words,#page-models .tr-head.ihx-head>.tr-scene{position:relative;z-index:2}
/* the heads' own cards are drawn over by the city: their gradient stays beneath it, for the moment before the city is drawn */
/* the Guide and Settings: their old title and opening line give way to the head, which carries them */
#page-guide.ihx-on>.page-title,#page-guide.ihx-on>.lede,#page-settings.ihx-on>.page-title,#page-settings.ihx-on>.lede{display:none !important}
.ihx-plaque .skh-hint:empty,.ihx-plaque .skh-keys:empty{display:none}
/* the words over the city: no haze behind them (the owner's words of 26 December 2026, of Phaistos's: "I hate it and it makes the whole
   thing look cheap"), only a close shadow round each letter, pearl by day and deep violet by night */
html body .ihx-city :is(.tr-words,.bx-words,.skh-words) :is(h1,h2,p,small,b,span,.tr-eyebrow,.bx-eyebrow,.skh-eyebrow){text-shadow:0 0 1px rgba(255,255,255,.95),0 0 3px rgba(255,255,255,.85),0 1px 7px rgba(255,255,255,.6)}
html body[data-theme="night"] .ihx-city :is(.tr-words,.bx-words,.skh-words) :is(h1,h2,p,small,b,span,.tr-eyebrow,.bx-eyebrow,.skh-eyebrow){text-shadow:0 0 1px rgba(10,5,22,.95),0 0 3px rgba(10,5,22,.85),0 1px 8px rgba(10,5,22,.6)}
html body .ihx-city .tr-now{background:rgba(255,255,255,.18);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
html body[data-theme="night"] .ihx-city .tr-now{background:rgba(16,10,30,.28)}
/* the Guide's What's new key stood at the page's top right corner, where the head's own key now is: it comes down, under the head */
#page-guide.ihx-on>.gd-newwrap{position:relative !important;top:auto !important;right:auto !important;left:auto !important;display:flex !important;justify-content:flex-end;margin:0 0 10px !important}
/* 8.92: no layer of its own, so its card (layer 300) still rises over the side keys, as before the head (a phone's rail chevron had covered it) */
/* the new heads' words: the same soft blur of the city just behind them as Mentes's and Concordia's have (no tint), and by day a deeper
   glow round each letter, for the cities are bright and busy behind them */
html body .ihx-city .skh-words::before{content:"";position:absolute;left:-18px;top:-12px;right:-26px;bottom:-12px;z-index:-1;pointer-events:none;
  -webkit-backdrop-filter:blur(2.6px);backdrop-filter:blur(2.6px);background:none;
  -webkit-mask-image:radial-gradient(ellipse 72% 78% at 40% 50%,#000 52%,rgba(0,0,0,.6) 74%,transparent 100%);mask-image:radial-gradient(ellipse 72% 78% at 40% 50%,#000 52%,rgba(0,0,0,.6) 74%,transparent 100%)}
html body .ihx-city.ihx-exploring .skh-words::before{display:none}
html body:not([data-theme="night"]) .ihx-city :is(.tr-words,.bx-words,.skh-words) :is(h1,h2,p,small,b,span,.tr-eyebrow,.bx-eyebrow,.skh-eyebrow){text-shadow:0 0 1px #fff,0 0 2px #fff,0 0 5px rgba(255,255,255,.92),0 0 11px rgba(255,255,255,.7)}

/* INGENIUM · THE HEADS' INSTRUMENTS (port_inst.py, from Phaistos's engine's sheet, in Ingenium's colours) */

html body .ihx-has-i3 > .ihx-pl-art:not(#ihx-z),html body .ihx-has-i3 .tr-scene:not(#ihx-z),html body .ihx-has-i3 .bx-move:not(#ihx-z){visibility:hidden !important}
html body .ihx-has-i3 .tr-scene:not(#ihx-z) *,html body .ihx-has-i3 .bx-move:not(#ihx-z) *{visibility:hidden !important}
html body .ihx-has-i3 > .ihx-i3:not(#ihx-z){position:absolute;z-index:3;pointer-events:none;background:none !important;box-shadow:none !important;border:0 !important}
.ihx-i3-stage{position:absolute;inset:0;pointer-events:auto;cursor:grab;outline:none;touch-action:pan-y;-webkit-tap-highlight-color:transparent}
.ihx-i3-stage:active{cursor:grabbing}
.ihx-i3-stage:focus-visible{outline:2px solid rgba(201,164,86,.85);outline-offset:-8px;border-radius:22px}
.ihx-i3-cv{display:block}
html body .ihx-i3 > .ihx-i3-say:not(#ihx-z){position:absolute;left:-40px;right:-40px;bottom:0;text-align:center;font:600 10.5px/1.3 var(--px-sans,"Inter",system-ui,sans-serif);letter-spacing:.15em;text-transform:uppercase;color:#4b3282;
  text-shadow:0 0 1px rgba(255,255,255,.95),0 0 4px rgba(255,255,255,.8);background:none !important;pointer-events:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html body[data-theme="night"] .ihx-i3 > .ihx-i3-say:not(#ihx-z){color:#c9b4f0;text-shadow:0 0 1px rgba(2,8,20,.95),0 0 5px rgba(2,8,20,.8)}

html body .ihx-ic-ck:not(#ihx-z){-webkit-appearance:none;appearance:none;width:34px;height:28px;margin:0 2px 0 0;padding:0;border:0;border-radius:999px;display:grid;place-items:center;cursor:pointer;background:transparent;color:#5e3fa0;
  transition:color .2s ease,transform .25s ease}
html body[data-theme="night"] .ihx-ic-ck:not(#ihx-z){color:#b49be6}
html body .ihx-ic-ck:not(#ihx-z):hover,html body .ihx-ic-ck[aria-expanded="true"]:not(#ihx-z){color:#4b3282;transform:translateY(-1px)}
html body[data-theme="night"] .ihx-ic-ck:not(#ihx-z):hover,html body[data-theme="night"] .ihx-ic-ck[aria-expanded="true"]:not(#ihx-z){color:#ddd0f6}
html body .ihx-ic-ck:focus-visible{outline:2px solid #8f6ad0;outline-offset:3px}
.ihx-ic-ck svg{width:16px;height:16px;display:block;transition:transform .5s cubic-bezier(.2,.9,.25,1.1)}
.ihx-ic-ck[aria-expanded="true"] svg{transform:rotate(90deg)}
.ihx-ic-corner{position:absolute;top:14px;right:14px;z-index:9;pointer-events:auto}
.ihx-ic-well{display:inline-flex;padding:3px;border-radius:999px;background:rgba(255,255,255,.56)}
html body[data-theme="night"] .ihx-ic-well{background:rgba(8,18,34,.56)}

html body .ihx-ic-panel:not(#ihx-z):not(#ihx-y){position:absolute;right:16px;width:min(330px,46%);max-height:calc(100% - 70px);overflow:auto;z-index:10;box-sizing:border-box;display:flex;flex-direction:column;gap:8px;padding:14px;border-radius:20px;
  border:1.5px solid transparent;background:linear-gradient(180deg,#ffffff,#f6f2fc) padding-box,linear-gradient(150deg,#ece4fb 0%,#a585dc 30%,#f7f2ff 55%,#8a66c8 80%,#e6dcf8 100%) border-box !important;background-color:#fcfaff !important;
  box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 12px 32px rgba(18,38,66,.22),0 2px 6px rgba(18,38,66,.12) !important;color:#1c1233}
html body[data-theme="night"] .ihx-ic-panel:not(#ihx-z):not(#ihx-y){background:linear-gradient(180deg,#241a37,#120c20) padding-box,linear-gradient(150deg,#ddd0f6 0%,#5e3fa0 30%,#c9b4f0 55%,#47307a 80%,#b49be6 100%) border-box !important;background-color:#171025 !important;
  box-shadow:0 12px 34px rgba(0,0,0,.5),0 0 0 1px rgba(232,196,121,.08) inset !important;color:#f3effa}
.ihx-ic-panel[hidden]{display:none !important}
.ihx-ic-panel.ihx-ic-unfold{animation:phxIcUnfold .46s cubic-bezier(.2,.9,.25,1.06) backwards}
@keyframes phxIcUnfold{from{opacity:0;transform:translateY(-10px) scale(.97);transform-origin:100% 0}to{opacity:1;transform:none}}
.ihx-ic-title{font:600 20px/1.2 var(--px-serif,"Cormorant Garamond",Georgia,serif);letter-spacing:.005em}
.ihx-ic-hint{font:400 12px/1.45 var(--px-sans,"Inter",system-ui,sans-serif);opacity:.78;margin-top:-4px}
.ihx-ic-list{display:flex;flex-direction:column;gap:7px;margin-top:2px}
/* 9.18: every instrument in gold or in silver, the first row of the customising panel (her words: "folded into the existing customising panel") */
.ihx-ic-metal{display:grid;grid-template-columns:1fr auto auto;align-items:center;gap:6px;margin:2px 0 2px;padding:8px 10px;border-radius:14px;border:1px solid rgba(184,141,62,.35);background:rgba(255,255,255,.7);box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 1px 2px rgba(18,38,66,.08)}
html body[data-theme="night"] .ihx-ic-metal{background:rgba(20,36,64,.75);border-color:rgba(232,196,121,.28);box-shadow:0 1px 0 rgba(255,255,255,.05) inset}
.ihx-ic-metal b{font:600 12.5px/1.25 var(--px-sans,"Inter",system-ui,sans-serif)}
html body .ihx-ic-mt:not(#ihx-z){-webkit-appearance:none;appearance:none;border:1px solid rgba(110,80,180,.22);border-radius:999px;padding:6px 13px;cursor:pointer;font:600 12px/1 var(--px-sans,"Inter",system-ui,sans-serif);color:inherit;background:transparent;transition:transform .2s ease,box-shadow .2s ease}
html body .ihx-ic-mt:not(#ihx-z):hover{transform:translateY(-1px);box-shadow:0 4px 10px rgba(18,38,66,.14)}
html body .ihx-ic-mt:not(#ihx-z):active{transform:translateY(.5px) scale(.97)}
html body .ihx-ic-mt.is-now.ihx-ic-mt-gold:not(#ihx-z){background:linear-gradient(180deg,#e9c06a,#b98425);border-color:transparent;color:#2a1a04;box-shadow:0 0 0 1.5px rgba(201,164,86,.45)}
html body .ihx-ic-mt.is-now.ihx-ic-mt-silver:not(#ihx-z){background:linear-gradient(180deg,#f3f4f8,#b9bcc8);border-color:transparent;color:#22202c;box-shadow:0 0 0 1.5px rgba(150,150,170,.5)}
html body .ihx-ic-mt:focus-visible{outline:2px solid #8f6ad0;outline-offset:2px}
html body[data-motion="minimal"] .ihx-ic-mt:not(#ihx-z){transition:none}
html body .ihx-ic-opt:not(#ihx-z){-webkit-appearance:none;appearance:none;text-align:left;display:grid;grid-template-columns:1fr auto;gap:2px 8px;padding:10px 12px;border-radius:14px;cursor:pointer;font:inherit;color:inherit;
  border:1px solid rgba(184,141,62,.35);background:rgba(255,255,255,.7);box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 1px 2px rgba(18,38,66,.08);transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}
html body[data-theme="night"] .ihx-ic-opt:not(#ihx-z){background:rgba(20,36,64,.75);border-color:rgba(232,196,121,.28);box-shadow:0 1px 0 rgba(255,255,255,.05) inset}
html body .ihx-ic-opt:not(#ihx-z):hover{transform:translateY(-2px);box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 8px 18px rgba(18,38,66,.16);border-color:rgba(184,141,62,.7)}
html body[data-theme="night"] .ihx-ic-opt:not(#ihx-z):hover{box-shadow:0 8px 18px rgba(0,0,0,.4);border-color:rgba(232,196,121,.6)}
html body .ihx-ic-opt.is-now:not(#ihx-z){border-color:#a585dc;box-shadow:0 0 0 1.5px rgba(201,164,86,.55),0 6px 14px rgba(18,38,66,.12)}
.ihx-ic-opt b{font:600 14.5px/1.25 var(--px-sans,"Inter",system-ui,sans-serif);grid-column:1}
.ihx-ic-opt span{font:400 12px/1.4 var(--px-sans,"Inter",system-ui,sans-serif);opacity:.8;grid-column:1 / span 2}
.ihx-ic-opt em{grid-column:2;grid-row:1;align-self:center;font:700 9.5px/1 var(--px-sans,"Inter",system-ui,sans-serif);letter-spacing:.16em;text-transform:uppercase;font-style:normal;color:#5e3fa0}
html body[data-theme="night"] .ihx-ic-opt em{color:#c9b4f0}
html body .ihx-ic-opt:focus-visible{outline:2px solid #8f6ad0;outline-offset:2px}
@media (prefers-reduced-motion:reduce){.ihx-ic-panel.ihx-ic-unfold{animation:none}.ihx-ic-ck svg{transition:none}}
html body[data-ing-motion="minimal"] .ihx-ic-panel.ihx-ic-unfold{animation:none}

html body .ihx-i3 > .ihx-i3-say:not(#ihx-z){opacity:0;transform:translateY(4px);transition:opacity .35s ease,transform .35s ease}
html body .ihx-i3.is-saying > .ihx-i3-say:not(#ihx-z),html body .ihx-i3:hover > .ihx-i3-say:not(#ihx-z),html body .ihx-i3:focus-within > .ihx-i3-say:not(#ihx-z){opacity:1;transform:none}


html body .ihx-cv-phone.ihx-has-i3 > .ihx-cv-spacer.ihx-cv-strip:not(#ihx-z){height:300px}
html body .ihx-cv-phone.ihx-has-i3 > .ihx-pl-art:not(#ihx-z){display:none !important}

html body .ihx-has-i3 > .ihx-i3:not(#ihx-z){transition:opacity .35s ease}
html body .ihx-exploring.ihx-has-i3 > .ihx-i3:not(#ihx-z){opacity:0;pointer-events:none !important}
html body .ihx-exploring.ihx-has-i3 > .ihx-i3:not(#ihx-z) .ihx-i3-stage{pointer-events:none !important}
@media (prefers-reduced-motion:reduce){html body .ihx-has-i3 > .ihx-i3:not(#ihx-z){transition:none}}

/* 27 December 2026: the approved pictures, in layers */
html body .ihx-i3-stage .iil-tilt{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:50% 50%;will-change:transform}
html body .ihx-i3-stage .iil-full,html body .ihx-i3-stage .iil-l,html body .ihx-i3-stage .iil-fx{position:absolute;left:0;top:0;transform-origin:0 0;pointer-events:none;user-select:none;-webkit-user-select:none;-webkit-user-drag:none;max-width:none}
html body .ihx-i3-stage .iil-glow{position:absolute;left:0;top:0;border-radius:50%;pointer-events:none;transform-origin:0 0;mix-blend-mode:screen;background:radial-gradient(circle,rgba(214,196,255,.8),rgba(176,148,255,.3) 42%,rgba(150,120,255,0) 70%)}
html body .ihx-i3-stage .iil-mark{background:radial-gradient(circle,rgba(226,210,255,.75),rgba(180,150,255,.32) 40%,rgba(150,120,255,0) 72%)}
html body .ihx-i3-stage .iil-sheen{position:absolute;inset:0;pointer-events:none;background:linear-gradient(112deg,rgba(255,255,255,0) 38%,rgba(255,255,255,.22) 50%,rgba(255,255,255,0) 62%);background-size:260% 260%;mix-blend-mode:soft-light;opacity:.9}
html body[data-theme=night] .ihx-i3-stage .iil-sheen{mix-blend-mode:screen;opacity:.35}
html body .ihx-i3-stage .iil-planet{z-index:3}
/* Adamas's holders: laid on the scene's canvas, beneath it; the pointer is the canvas's, handed on (modules/r292.js) */
html body .ihx-i3.ihx-i3-build:not(#ihx-z){position:absolute;z-index:auto;pointer-events:none;background:none !important;box-shadow:none !important;border:0 !important;transition:transform .55s cubic-bezier(.25,.8,.3,1)}
html body .ihx-i3.ihx-i3-build:not(#ihx-z) .ihx-i3-stage{position:absolute;inset:0;pointer-events:none !important}
html body .ihx-i3.ihx-i3-build:not(#ihx-z) .ihx-i3-say{display:none !important}
html body .ihx-i3.ihx-i3-build.down:not(#ihx-z){transform:scale(.99)}
html body[data-motion="minimal"] .ihx-i3.ihx-i3-build:not(#ihx-z){transition:none}
/* the holder's round key beside the diamond's own colours key (modules/r314.js), not over it */
html body #page-build section.skh > .ihx-ic-corner:not(#ihx-z){right:62px;top:13px}
/* Lector (9.11): the instrument in the place of the fan of documents, at the head's right as in the preview she approved (each design
   fitted to about 300 pixels, clear of the Library); the fan and its seal hidden beneath it; on a phone, as the fan was, none */
html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z),html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z) *{visibility:hidden !important;pointer-events:none !important}
html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){transform:none !important;width:300px !important;height:300px !important;right:30px !important;top:calc(50% - 150px) !important}
@media (max-width:1180px){html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){width:260px !important;height:260px !important;right:24px !important;top:calc(50% - 130px) !important}}
@media (max-width:980px){html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){width:220px !important;height:220px !important;right:18px !important;top:calc(50% - 110px) !important}}
@media (max-width:760px){html body #page-lector section.skh > .ihx-i3:not(#ihx-z),html body #page-lector section.skh > .ihx-ic-corner:not(#ihx-z){display:none !important}}

/* 9.18 (1 January 2027): the metal's key, a small coin beside the instruments' key, gold or silver as every instrument is; raised a
   little under the pointer, pressed in on a press, turned once like a coin when it changes (never at rest, never with Minimal motion) */
html body .ihx-mt-ck:not(#ihx-z){-webkit-appearance:none;appearance:none;width:30px;height:28px;margin:0;padding:0;border:0;border-radius:999px;display:grid;place-items:center;cursor:pointer;background:transparent;perspective:140px;transition:transform .25s ease}
html body .ihx-mt-ck:not(#ihx-z):hover{transform:translateY(-1px)}
html body .ihx-mt-ck:not(#ihx-z):active{transform:translateY(.5px) scale(.96)}
html body .ihx-mt-ck:focus-visible{outline:2px solid #8f6ad0;outline-offset:3px}
html body .ihx-mt-ck .ihx-mt-coin:not(#ihx-z){display:block;position:relative;width:15px;height:15px;border-radius:50%;
  background:radial-gradient(circle at 34% 30%,#fffaf0 0%,#ecd6b0 22%,#c9a16a 55%,#a07840 85%,#7d5a2c 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,246,222,.55),inset 0 -1px 1.5px rgba(70,44,12,.35),0 1px 1.6px rgba(46,23,100,.3)}
html body .ihx-mt-ck .ihx-mt-coin:not(#ihx-z)::after{content:"";position:absolute;inset:3.2px;border-radius:50%;border:1px solid rgba(255,244,214,.5)}
html body[data-theme="night"] .ihx-mt-ck .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#fff8ec 0%,#e4cfb3 20%,#bb9972 52%,#8f6b40 84%,#5f4322 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,240,210,.35),inset 0 -1px 1.5px rgba(30,16,4,.45),0 1px 1.8px rgba(0,0,0,.45)}
html body[data-theme="night"] .ihx-mt-ck .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(255,236,200,.38)}
html body .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#ffffff 0%,#eceaf2 22%,#c4c1cf 55%,#9a96a8 85%,#77738a 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,255,255,.6),inset 0 -1px 1.5px rgba(40,36,70,.3),0 1px 1.6px rgba(46,23,100,.3)}
html body .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(255,255,255,.55)}
html body[data-theme="night"] .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z){background:radial-gradient(circle at 34% 30%,#f6f4fb 0%,#cfcbdc 20%,#9d99b0 52%,#6f6b85 84%,#4d4960 100%);
  box-shadow:inset 0 0 0 .75px rgba(255,255,255,.32),inset 0 -1px 1.5px rgba(8,6,20,.45),0 1px 1.8px rgba(0,0,0,.45)}
html body[data-theme="night"] .ihx-mt-ck[data-metal="silver"] .ihx-mt-coin:not(#ihx-z)::after{border-color:rgba(240,236,255,.36)}
html body .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z){animation:ihxMtFlip .46s cubic-bezier(.3,.7,.3,1)}
@keyframes ihxMtFlip{0%{transform:rotateY(0)}50%{transform:rotateY(90deg) scale(.92)}100%{transform:rotateY(0)}}
html body .ihx-i3-stage.ihx-mt-in{animation:ihxMtIn .38s ease}
@keyframes ihxMtIn{from{opacity:.15}to{opacity:1}}
html body[data-motion="minimal"] .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z),html body[data-motion="minimal"] .ihx-i3-stage.ihx-mt-in{animation:none}
@media (prefers-reduced-motion:reduce){html body .ihx-mt-ck .ihx-mt-coin.ihx-mt-flip:not(#ihx-z),html body .ihx-i3-stage.ihx-mt-in{animation:none}}

</style>
<script>
/* INGENIUM · THE HEADS' CITIES, MOUNTED (in preparation, 26 December 2026)
   The owner's words (26 December 2026): "I want for Ingenium's 3D headers to have their redesigned landscape 3D backgrounds as well", and
   of the Guide and Settings: "Ingenium's Settings and Guide pages need their own instruments and designs as well." So Mentes stands before
   Babylon, Concordia before the Roman Forum, and the Guide and Settings, which had no head, have one each, made with the heads' own kit
   (IngStudios.kit.hero, modules/r290.js), before Alexandria and Athens. Each city is drawn by ing_pool.js behind the words and the
   instrument; it is looked along with a drag, come nearer with the keys in the head's top right corner, a wheel or a pinch, and opened over
   the whole window. One loop draws the head in view, and none while the window is hidden. */
(function (W) {
  "use strict";
  var D = W.document;
  if (W.IngHeadCities) return;
  var KIND = { models: "summit", blend: "ridge2", guide: "sea", settings: "ridge" };
  /* the line over the new heads' titles (as every head has: what the page is for) */
  var EYE = {
    guide: { en: "Your way through the app", fr: "Votre chemin dans l\u2019app", ht: "Chemen ou nan app la", es: "Tu camino por la app", pt: "Seu caminho pelo app", it: "La tua strada nell\u2019app", nl: "Jouw weg door de app", de: "Dein Weg durch die App" },
    settings: { en: "Your own way of working", fr: "Votre fa\u00e7on de travailler", ht: "Fason pa w pou travay", es: "Tu propia forma de trabajar", pt: "Seu jeito de trabalhar", it: "Il tuo modo di lavorare", nl: "Jouw eigen manier van werken", de: "Deine eigene Arbeitsweise" } };
  function lang() { try { return (W.IngLang && W.IngLang.lang && W.IngLang.lang()) || "en"; } catch (e) { return "en"; } }
  function say(o) { return o[lang()] || o.en; }
  var made = {}, live = [], raf = 0;
  function plaque(pg) {
    var sec = D.getElementById("page-" + pg), K = W.IngStudios && W.IngStudios.kit; if (!sec || !K || !K.hero) return null;
    var h = sec.querySelector(":scope > .page-title"), l = sec.querySelector(":scope > .lede");
    var o = made[pg];
    if (!o) {
      o = made[pg] = K.hero({ eyebrow: say(EYE[pg]), title: h ? h.textContent.trim() : "", lede: l ? l.textContent.trim() : "", keys: [], hint: "" });
      o.el.classList.add("ihx-plaque", "ihx-" + pg); sec.insertBefore(o.el, h || sec.firstChild); sec.classList.add("sk-on", "ihx-on");
      /* 8.92: the head says what the page's own title and lede say, whenever they change (the Guide's first title, "Short guide", is
         put in the place of "Guide" when the page is first shown; the head had kept the first words). Any change in the page outside
         the head is enough to read them again, once a frame; words() writes only words that differ, so the head's own changes never
         call it back */
      if (W.MutationObserver) try { var q = 0, hd = o.el;
        new W.MutationObserver(function (rs) { for (var i = 0; i < rs.length; i++) if (!hd.contains(rs[i].target)) { if (!q) q = W.requestAnimationFrame(function () { q = 0; words(pg); }); return; } })
          .observe(sec, { childList: true, characterData: true, subtree: true }); } catch (e) {}
    }
    words(pg); return o.el;
  }
  function words(pg) { var o = made[pg], sec = D.getElementById("page-" + pg); if (!o || !sec) return;
    var h = sec.querySelector(":scope > .page-title"), l = sec.querySelector(":scope > .lede");
    var eb = o.el.querySelector(".skh-eyebrow span"), t = o.el.querySelector(".skh-title"), le = o.el.querySelector(".skh-lede");
    function put(n, v) { if (n && n.textContent !== v) n.textContent = v; }
    put(eb, say(EYE[pg])); if (h) put(t, h.textContent.trim()); if (l) put(le, l.textContent.trim());
    var al = h ? h.textContent.trim() : ""; if (o.el.getAttribute("aria-label") !== al) o.el.setAttribute("aria-label", al); }
  function hostOf(pg) {
    if (pg === "models") return D.querySelector("#page-models .tr-head");
    if (pg === "blend") return D.querySelector("#page-blend .bx-head");
    return plaque(pg);
  }
  function mount() {
    Object.keys(KIND).forEach(function (pg) {
      var host = hostOf(pg); if (!host) return; host.classList.add("ihx-head");
      if (!W.IngHeadPool || !W.ING_HX_CITIES || !W.ING_HX_CITIES[KIND[pg]] || host.querySelector(":scope > .ihx-pool")) return;
      host.classList.add("ihx-head");
      try { var hd = W.IngHeadPool.head(host, KIND[pg]); if (hd) { live.push(hd); calm(host, hd); ask(); } } catch (e) { try { console.warn("Ingenium: the city of a head could not be drawn", e); } catch (x) {} }
    });
  }
  /* 8.92, the owner's words (27 December 2026): "please also make sure that these new 3D animations and designs are not overheating my
     devices and making my fans go louder". A city is drawn at most 30 times a second while it is only looked at (a screen of 120 Hz drew
     it 120 times), as often as the screen allows for a moment and a half after a touch, a drag or a wheel over its head, and not at all
     while its head is out of view (scrolled away, or its page not shown); the rest after 30 s without a touch (IngGate) holds it as before */
  var t0 = Date.now(), LASTF = 0, HOT = 0;
  var IO = W.IntersectionObserver ? new W.IntersectionObserver(function (es) { es.forEach(function (e) { var x = e.target.__ihxCity; if (x) x.ihxSeen = e.isIntersecting; }); ask(); }) : null;
  function calm(host, hd) {
    if (IO) { host.__ihxCity = hd; IO.observe(host); }
    ["pointerdown", "pointermove", "wheel", "touchstart", "touchmove"].forEach(function (ev) { host.addEventListener(ev, function () { HOT = Date.now(); ask(); }, { passive: true }); });
  }
  function frame(ts) { raf = 0; if (D.hidden) return;
    var on = live.filter(function (x) { return x.ihxSeen !== false && x.cv && x.cv.offsetParent; });
    if (!on.length) { LASTF = 0; return; }   /* woken again when a head comes into view */
    if (Date.now() - HOT > 1500 && LASTF && ts - LASTF < 32) { ask(); return; }
    LASTF = ts; var t = (Date.now() - t0) / 1000;
    on.forEach(function (x) { try { x.draw(t); } catch (e) {} });
    ask(); }
  function ask() { if (!raf && !D.hidden) raf = W.requestAnimationFrame(frame); }
  D.addEventListener("visibilitychange", function () { if (!D.hidden) ask(); });
  W.addEventListener("ing-lang", function () { W.requestAnimationFrame(function () { words("guide"); words("settings"); }); });
  var tries = 0;
  function start() { mount(); var want = W.ING_HX_CITIES ? Object.keys(W.ING_HX_CITIES).length : 0; if ((live.length < want || !made.guide || !made.settings) && ++tries < 120) setTimeout(start, 700); }
  W.IngHeadCities = { mount: mount, heads: function () { return live; }, made: made };
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", function () { setTimeout(start, 300); }); else setTimeout(start, 300);
})(window);

/* INGENIUM · THE HEADS' INSTRUMENTS, LIVE (in preparation, 26 December 2026; made by source/ingenium_heads/instruments/port_inst.py from
   Phaistos's engine). The owner's words: "I want you to further improve and refine Ingenium's live 3D instruments so that they are on the
   same level and standards as Phaistos", and "They need to match Ingenium's theme, design, animation and identity". */
(function (W) {
  "use strict";
  var D = W.document;
  if (W.IngInst3D) return;
  var THREE = null;

  /* ---------- words ---------- */
  var T = {
    en: { key: "Choose this header's instrument", title: "The instrument", hint: "Press one to set it here. It is kept on this device.", now: "shown now", close: "Close",
          turret: ["The turret", "Five chambers round Ingenium's star. Drag it round and let it spin; press a chamber."],
          movement: ["The movement", "A gear for each model, turning with the blend. Press a gear."],
          mtGold: "Instruments in gold: press for silver", mtSilver: "Instruments in silver: press for gold", inGold: "In gold", inSilver: "In silver", finish: "Every instrument in", gold: "Gold", silver: "Silver", ckey: "Customise this card", ctitle: "This card", chint: "Its instrument in gold or in silver: every instrument of the app follows, so they always match.",
          cloches: ["Crystal minds", "Five violet stones, one for each model kept, each under its own glass bell round a column with Ingenium's star. Press a bell to lift it."],
          bookwheel: ["The bookwheel", "A reading wheel with five lecterns, an open book for each model kept, kept level as the wheel turns. Press a book, or turn the wheel."],
          valves: ["The valves", "Five glass valves, one for each model kept, glowing lilac on a silver chassis. Press a valve to light it."],
          alembic: ["The alembic", "Two flasks, one for each model joined, distilled into one before them. Press a flask, or the still."],
          harmonograph: ["The harmonograph", "Two pendulums, one for each model joined, drawing one figure together on a pearl card. Press a bob to set it swinging."],
          forks: ["The tuning forks", "Two silver forks a fifth apart on a sounding box, one for each model joined. Press a fork, or the mallet."],
          drum: ["The orrery drum", "The silver drum with the compass's orrery open in its seat and Ingenium's engine at its heart. Each part answers a press."],
          hcradle: ["The armillary bowl", "A horizon ring in silver and violet enamel on four half meridians, over a round base with Ingenium's star engraved at its heart. The diamond floats above it."],
          hcrown: ["The low coronet", "A band of eight faceted points and cut stones on a turned stem, Ingenium's star engraved in its floor. The diamond floats above it."],
          hhalo: ["The halo plinth", "A plinth cut in eight facets as a stone is, its top a halo of violet stones round Ingenium's star. Press the halo to turn it."],
          lens: ["The reading glass", "A crystal lens in a gilt rim on a jointed arm, over an open manuscript on a gilt stand. Press it to see where the reading stands."],
          lectern: ["The lectern", "A turned gilt stand on three scrolled feet, an open book on its desk under a crest with Ingenium's star, an oil lamp at its side. Press it to see where the reading stands."],
          quill: ["The inkwell and the quill", "A cut-crystal well of violet ink in a beaded gilt stand, a white quill in it, a gilt pen and a sealed letter beside it. Press it to see where the reading stands."],
          cipher: ["The cipher disc", "A fixed ring of engraved capitals, an enamel ring of letters within it and a gilt index with its stone, as on Alberti's wheel of 1467. Press it to see where the reading stands."],
          binding: ["The treasure binding", "A codex in a jewelled gold cover: enamel plaques, cabochons, Ingenium's star in a medallion and two clasps. Press it to see where the reading stands."],
          rdial: ["The reading dial", "Five leaves of vellum fanned round Ingenium's star like the petals of a rose, each in a gilt frame with a jewel at its tip. Press it to see where the reading stands."],
          rscroll: ["The scroll movement", "A scroll wound between two gilt rollers, its seal pressed with Ingenium's star, over enamel wheels and the great wheel. Press it to see where the reading stands."],
          holdTitle: "The holder", holdKey: "Choose the diamond's holder",
          step: "Step", of: "of", lectorHint: "Press the instrument to see where the reading stands. The key in the corner offers other instruments.",
          starchart: ["Star chart", "A star wheel turning in its silver ring, the Guide's rooms named round the rim. Press a room's name; drag to turn the sky."],
          globe: ["Celestial globe", "A star globe in its meridian and horizon rings, the rooms named on the horizon. Press a room's name; drag to spin it."],
          watch: ["Watch movement", "A movement seen through its crystal back, the rooms engraved round the rim. Press a room's name, a wheel, or the balance."],
          orrery: ["Orrery", "A planet for each room, round Ingenium's star. Press a planet; drag to set them turning."],
          sextant: ["Sextant", "Its arm points at the room open, with a stud on the arc for each room. Press a stud or drag the arm."],
          book: ["Guidebook", "Its pages turn to the room open. Press the right page for the next room, the left page for the one before."],
          gyro: ["Gyroscope", "A rotor spinning in its rings, with a mark on the outer ring for each room. Press a mark."],
          dial: ["Combination dial", "Each room is a sector under the index. Press a stud, or turn the knob."],
          panel: ["Control panel", "A lamp for each room round the great knob, and switches and dials to play with. Press a lamp."],
          model: "Model", room: "Room", none: "No model chosen yet", pick: "Choose two or more models in step 1", gb: "{n} GB for a model" },
    fr: { key: "Choisir l\u2019instrument de cet en-t\u00eate", title: "L\u2019instrument", hint: "Appuyez sur l\u2019un d\u2019eux pour le mettre ici. Il est gard\u00e9 sur cet appareil.", now: "affich\u00e9", close: "Fermer",
          turret: ["La tourelle", "Cinq chambres autour de l\u2019\u00e9toile d\u2019Ingenium. Faites-la tourner\u00a0; appuyez sur une chambre."],
          movement: ["Le mouvement", "Un engrenage par mod\u00e8le, qui tourne avec le m\u00e9lange. Appuyez sur un engrenage."],
          mtGold: "Instruments en or\u00a0: appuyez pour l\u2019argent", mtSilver: "Instruments en argent\u00a0: appuyez pour l\u2019or", inGold: "En or", inSilver: "En argent", finish: "Tous les instruments en", gold: "Or", silver: "Argent", ckey: "Personnaliser cette carte", ctitle: "Cette carte", chint: "Son instrument en or ou en argent : tous les instruments de l’app suivent, ils sont toujours assortis.",
          cloches: ["Esprits de cristal", "Cinq pierres violettes, une pour chaque modèle gardé, chacune sous sa cloche de verre autour d’une colonne à l’étoile d’Ingenium. Appuyez sur une cloche pour la soulever."],
          bookwheel: ["La roue à livres", "Une roue de lecture à cinq pupitres, un livre ouvert pour chaque modèle gardé, toujours à plat quand la roue tourne. Appuyez sur un livre, ou faites tourner la roue."],
          valves: ["Les lampes", "Cinq lampes de verre, une pour chaque modèle gardé, qui luisent lilas sur un châssis d’argent. Appuyez sur une lampe pour l’allumer."],
          alembic: ["L’alambic", "Deux fioles, une pour chaque modèle réuni, distillées en une seule devant elles. Appuyez sur une fiole, ou sur l’alambic."],
          harmonograph: ["L’harmonographe", "Deux pendules, un pour chaque modèle réuni, qui tracent ensemble une seule figure sur une carte nacrée. Appuyez sur un poids pour le lancer."],
          forks: ["Les diapasons", "Deux diapasons d’argent à la quinte sur une caisse de résonance, un pour chaque modèle réuni. Appuyez sur un diapason, ou sur le maillet."],
          drum: ["Le tambour au planétaire", "Le tambour d’argent, le planétaire de la boussole ouvert dans son siège et le moteur d’Ingenium en son cœur. Chaque partie répond à une pression."],
          hcradle: ["La coupe armillaire", "Un anneau d’horizon en argent et émail violet sur quatre demi-méridiens, au-dessus d’un socle rond où l’étoile d’Ingenium est gravée. Le diamant flotte au-dessus."],
          hcrown: ["La couronne basse", "Un bandeau de huit pointes à facettes et de pierres taillées sur une tige tournée, l’étoile d’Ingenium gravée en son fond. Le diamant flotte au-dessus."],
          hhalo: ["Le socle au halo", "Un socle taillé en huit facettes comme une pierre, son sommet un halo de pierres violettes autour de l’étoile d’Ingenium. Appuyez sur le halo pour le faire tourner."],
          lens: ["La loupe de lecture", "Une lentille de cristal dans un cercle doré sur un bras articulé, au-dessus d’un manuscrit ouvert sur un support doré. Appuyez dessus pour savoir où en est la lecture."],
          lectern: ["Le lutrin", "Un fût doré tourné sur trois pieds en volute, un livre ouvert sur son pupitre sous un cimier à l’étoile d’Ingenium, une lampe à huile à son côté. Appuyez dessus pour savoir où en est la lecture."],
          quill: ["L’encrier et la plume", "Un encrier de cristal taillé plein d’encre violette dans un support doré perlé, une plume blanche dedans, un stylo doré et une lettre scellée à côté. Appuyez dessus pour savoir où en est la lecture."],
          cipher: ["Le disque à chiffrer", "Un anneau fixe de capitales gravées, un anneau d’émail à lettres à l’intérieur et un index doré avec sa pierre, comme sur la roue d’Alberti de 1467. Appuyez dessus pour savoir où en est la lecture."],
          binding: ["La reliure d’orfèvrerie", "Un codex dans une couverture d’or ornée de pierres : plaques d’émail, cabochons, l’étoile d’Ingenium dans un médaillon et deux fermoirs. Appuyez dessus pour savoir où en est la lecture."],
          rdial: ["Le cadran de lecture", "Cinq feuilles de vélin en éventail autour de l’étoile d’Ingenium comme les pétales d’une rose, chacune dans un cadre doré avec une pierre à sa pointe. Appuyez dessus pour savoir où en est la lecture."],
          rscroll: ["Le mouvement au rouleau", "Un parchemin enroulé entre deux cylindres dorés, son sceau frappé de l’étoile d’Ingenium, au-dessus de roues d’émail et de la grande roue. Appuyez dessus pour savoir où en est la lecture."],
          holdTitle: "Le support", holdKey: "Choisir le support du diamant",
          step: "Étape", of: "sur", lectorHint: "Appuyez sur l’instrument pour savoir où en est la lecture. La touche du coin propose d’autres instruments.",
          starchart: ["Carte du ciel", "Une roue d\u2019\u00e9toiles tournant dans son anneau d\u2019argent, les salles du Guide nomm\u00e9es tout autour. Appuyez sur le nom d\u2019une salle\u00a0; faites tourner le ciel."],
          globe: ["Globe c\u00e9leste", "Un globe d\u2019\u00e9toiles dans ses anneaux, les salles nomm\u00e9es sur l\u2019horizon. Appuyez sur le nom d\u2019une salle\u00a0; faites-le tourner."],
          watch: ["Mouvement de montre", "Un mouvement vu par son fond de cristal, les salles grav\u00e9es tout autour. Appuyez sur le nom d\u2019une salle, une roue ou le balancier."],
          orrery: ["Plan\u00e9taire", "Une plan\u00e8te par salle, autour de l\u2019\u00e9toile d\u2019Ingenium. Appuyez sur une plan\u00e8te\u00a0; faites-les tourner."],
          sextant: ["Sextant", "Son bras montre la salle ouverte, avec un plot sur l\u2019arc pour chaque salle. Appuyez sur un plot ou faites glisser le bras."],
          book: ["Livre-guide", "Ses pages tournent vers la salle ouverte. Appuyez sur la page de droite pour la salle suivante, sur celle de gauche pour la pr\u00e9c\u00e9dente."],
          gyro: ["Gyroscope", "Un rotor qui tourne dans ses anneaux, avec une marque sur l\u2019anneau ext\u00e9rieur pour chaque salle. Appuyez sur une marque."],
          dial: ["Cadran \u00e0 combinaison", "Chaque salle est un secteur sous l\u2019index. Appuyez sur un plot ou tournez le bouton."],
          panel: ["Tableau de commande", "Un voyant par salle autour du grand bouton, et des interrupteurs et des cadrans pour jouer. Appuyez sur un voyant."],
          model: "Mod\u00e8le", room: "Salle", none: "Aucun mod\u00e8le choisi", pick: "Choisissez deux mod\u00e8les ou plus \u00e0 l\u2019\u00e9tape 1", gb: "{n} Go par mod\u00e8le" },
    ht: { key: "Chwazi enstriman t\u00e8t paj sa a", title: "Enstriman an", hint: "Peze youn pou mete l isit la. Li rete sou apar\u00e8y sa a.", now: "sa k la kounye a", close: "F\u00e8men",
          turret: ["Touy\u00e8l la", "Senk chanm otou zetwal Ingenium. Fe l vire; peze yon chanm."],
          movement: ["Mouvman an", "Yon angrenaj pou chak mod\u00e8l, ki vire ak melanj lan. Peze yon angrenaj."],
          mtGold: "Enstriman yo an l\u00f2: peze pou ajan", mtSilver: "Enstriman yo an ajan: peze pou l\u00f2", inGold: "An l\u00f2", inSilver: "An ajan", finish: "Tout enstriman yo an", gold: "Lò", silver: "Ajan", ckey: "Chwazi pou kat sa a", ctitle: "Kat sa a", chint: "Enstriman li an lò oswa an ajan: tout enstriman app la swiv, yo toujou mache ansanm.",
          cloches: ["Lespri kristal", "Senk wòch vyolèt, youn pou chak modèl ou kenbe, chak anba pwòp klòch vè pa l alantou yon kolòn ak zetwal Ingenium. Peze yon klòch pou leve l."],
          bookwheel: ["Wou liv la", "Yon wou lekti ak senk pipit, yon liv louvri pou chak modèl ou kenbe, toujou plat pandan wou a ap vire. Peze yon liv, oswa vire wou a."],
          valves: ["Lanp yo", "Senk lanp vè, youn pou chak modèl ou kenbe, ki klere lila sou yon chasi ajan. Peze yon lanp pou limen l."],
          alembic: ["Alanbik la", "De flakon, youn pou chak modèl ki mete ansanm, distile an youn devan yo. Peze yon flakon, oswa alanbik la."],
          harmonograph: ["Amònograf la", "De pandil, youn pou chak modèl ki mete ansanm, ki desinen yon sèl figi ansanm sou yon kat koulè pèl. Peze yon pwa pou fè l balanse."],
          forks: ["Dyapazon yo", "De dyapazon ajan a yon kent sou yon bòt rezonans, youn pou chak modèl ki mete ansanm. Peze yon dyapazon, oswa mayèt la."],
          drum: ["Tanbou planetaryòm nan", "Tanbou ajan an, planetaryòm bousòl la louvri nan syèj li ak motè Ingenium nan kè l. Chak pati reponn yon peze."],
          hcradle: ["Bòl amilè a", "Yon bag orizon an ajan ak emay vyolèt sou kat demi meridyen, anlè yon baz won ak zetwal Ingenium grave nan kè l. Dyaman an flote anlè l."],
          hcrown: ["Ti kouwòn ba a", "Yon bann uit pwent ak fasèt ak wòch taye sou yon tij tounen, zetwal Ingenium grave nan fon l. Dyaman an flote anlè l."],
          hhalo: ["Pyedestal limyè a", "Yon pyedestal taye an uit fasèt tankou yon wòch, tèt li yon wonn wòch vyolèt alantou zetwal Ingenium. Peze wonn nan pou vire l."],
          lens: ["Loup lekti a", "Yon lantiy kristal nan yon sèk dore sou yon bra ki pliye, anlè yon maniskri louvri sou yon sipò dore. Peze l pou w konnen kote lekti a rive."],
          lectern: ["Pipit la", "Yon pye dore tounen sou twa pye an volit, yon liv louvri sou pipit li anba yon krès ak zetwal Ingenium, yon lanp lwil bò kote l. Peze l pou w konnen kote lekti a rive."],
          quill: ["Lankriye a ak plim nan", "Yon lankriye kristal taye plen lank vyolèt nan yon sipò dore ak ti pèl, yon plim blan ladan l, yon plim dore ak yon lèt sele bò kote l. Peze l pou w konnen kote lekti a rive."],
          cipher: ["Disk chif la", "Yon bag fiks ak gwo lèt grave, yon bag emay ak lèt anndan l ak yon endis dore ak wòch li, tankou sou wou Alberti a nan 1467. Peze l pou w konnen kote lekti a rive."],
          binding: ["Kouvèti trezò a", "Yon liv nan yon kouvèti lò ak bijou: plak emay, kabochon, zetwal Ingenium nan yon medayon ak de agraf. Peze l pou w konnen kote lekti a rive."],
          rdial: ["Kadran lekti a", "Senk fèy velen louvri an evantay alantou zetwal Ingenium tankou petal yon wòz, chak nan yon ankadreman dore ak yon bijou nan pwent li. Peze l pou w konnen kote lekti a rive."],
          rscroll: ["Mouvman woulo a", "Yon woulo papye ant de silenn dore, sele l make ak zetwal Ingenium, anlè wou emay ak gwo wou a. Peze l pou w konnen kote lekti a rive."],
          holdTitle: "Sip\u00f2 a", holdKey: "Chwazi sip\u00f2 dyaman an",
          step: "Etap", of: "sou", lectorHint: "Peze enstriman an pou w konnen kote lekti a rive. Bouton nan kwen an ofri lòt enstriman.",
          starchart: ["Kat zetwal", "Yon wou zetwal k ap vire nan bag ajan li, sal Gid la ekri tout otou. Peze non yon sal; rale pou f\u00e8 syel la vire."],
          globe: ["Gl\u00f2b syel", "Yon gl\u00f2b zetwal nan bag li yo, sal yo ekri sou orizon an. Peze non yon sal; rale pou f\u00e8 l vire."],
          watch: ["Mekanis m\u00f2nt", "Yon mekanis ou w\u00e8 atrav\u00e8 do kristal li, sal yo grave tout otou. Peze non yon sal, yon wou oswa balansye a."],
          orrery: ["Planetary\u00f2m", "Yon plan\u00e8t pou chak sal, otou zetwal Ingenium. Peze yon plan\u00e8t; rale pou f\u00e8 yo vire."],
          sextant: ["Sekstan", "Bra li montre sal ki louvri a, ak yon pwen sou ak la pou chak sal. Peze yon pwen oswa rale bra a."],
          book: ["Liv gid", "Paj li yo vire sou sal ki louvri a. Peze paj adwat la pou sal ki vin apre a, paj agoch la pou sa ki te anvan an."],
          gyro: ["Jiwosk\u00f2p", "Yon wot\u00f2 k ap vire nan bag li yo, ak yon mak sou bag dey\u00f2 a pou chak sal. Peze yon mak."],
          dial: ["Kadran konbinezon", "Chak sal se yon sekt\u00e8 anba end\u00e8ks la. Peze yon pwen, oswa vire bouton an."],
          panel: ["Tablo kontw\u00f2l", "Yon limy\u00e8 pou chak sal otou gwo bouton an, ak ent\u00e8ript\u00e8 ak kadran pou jwe. Peze yon limy\u00e8."],
          model: "Mod\u00e8l", room: "Sal", none: "Pa gen mod\u00e8l ki chwazi", pick: "Chwazi de mod\u00e8l oswa plis nan etap 1", gb: "{n} GB pou yon mod\u00e8l" },
    es: { key: "Elegir el instrumento de esta cabecera", title: "El instrumento", hint: "Pulsa uno para ponerlo aqu\u00ed. Se guarda en este dispositivo.", now: "a la vista", close: "Cerrar",
          turret: ["La torreta", "Cinco c\u00e1maras alrededor de la estrella de Ingenium. Hazla girar; pulsa una c\u00e1mara."],
          movement: ["El mecanismo", "Un engranaje por modelo, que gira con la mezcla. Pulsa un engranaje."],
          mtGold: "Instrumentos en oro: pulsa para plata", mtSilver: "Instrumentos en plata: pulsa para oro", inGold: "En oro", inSilver: "En plata", finish: "Todos los instrumentos en", gold: "Oro", silver: "Plata", ckey: "Personalizar esta tarjeta", ctitle: "Esta tarjeta", chint: "Su instrumento en oro o en plata: todos los instrumentos de la app lo siguen, siempre a juego.",
          cloches: ["Mentes de cristal", "Cinco piedras violetas, una por cada modelo guardado, cada una bajo su campana de vidrio alrededor de una columna con la estrella de Ingenium. Pulsa una campana para alzarla."],
          bookwheel: ["La rueda de libros", "Una rueda de lectura con cinco atriles, un libro abierto por cada modelo guardado, siempre horizontal al girar la rueda. Pulsa un libro, o gira la rueda."],
          valves: ["Las válvulas", "Cinco válvulas de vidrio, una por cada modelo guardado, que brillan lila sobre un chasis de plata. Pulsa una válvula para encenderla."],
          alembic: ["El alambique", "Dos matraces, uno por cada modelo unido, destilados en uno solo ante ellos. Pulsa un matraz, o el alambique."],
          harmonograph: ["El armonógrafo", "Dos péndulos, uno por cada modelo unido, que dibujan juntos una sola figura sobre una tarjeta nacarada. Pulsa una pesa para hacerla oscilar."],
          forks: ["Los diapasones", "Dos diapasones de plata a una quinta sobre una caja de resonancia, uno por cada modelo unido. Pulsa un diapasón, o el mazo."],
          drum: ["El tambor del planetario", "El tambor de plata con el planetario de la brújula abierto en su asiento y el motor de Ingenium en su centro. Cada parte responde a una pulsación."],
          hcradle: ["El cuenco armilar", "Un anillo de horizonte en plata y esmalte violeta sobre cuatro medios meridianos, sobre una base redonda con la estrella de Ingenium grabada en su centro. El diamante flota encima."],
          hcrown: ["La corona baja", "Una banda de ocho puntas facetadas y piedras talladas sobre un tallo torneado, la estrella de Ingenium grabada en su fondo. El diamante flota encima."],
          hhalo: ["El pedestal del halo", "Un pedestal tallado en ocho facetas como una piedra, su cima un halo de piedras violetas alrededor de la estrella de Ingenium. Pulsa el halo para girarlo."],
          lens: ["La lupa de lectura", "Una lente de cristal en un aro dorado sobre un brazo articulado, encima de un manuscrito abierto en un soporte dorado. Púlsala para saber en qué punto está la lectura."],
          lectern: ["El atril", "Un pie dorado torneado sobre tres patas en voluta, un libro abierto en su pupitre bajo una cresta con la estrella de Ingenium y una lámpara de aceite a su lado. Púlsalo para saber en qué punto está la lectura."],
          quill: ["El tintero y la pluma", "Un tintero de cristal tallado con tinta violeta en un soporte dorado con perlas, una pluma blanca dentro, una pluma dorada y una carta sellada al lado. Púlsalo para saber en qué punto está la lectura."],
          cipher: ["El disco de cifrado", "Un anillo fijo de mayúsculas grabadas, un anillo de esmalte con letras dentro y un índice dorado con su piedra, como en la rueda de Alberti de 1467. Púlsalo para saber en qué punto está la lectura."],
          binding: ["La encuadernación de orfebrería", "Un códice en una cubierta de oro con joyas: placas de esmalte, cabujones, la estrella de Ingenium en un medallón y dos broches. Púlsala para saber en qué punto está la lectura."],
          rdial: ["El dial de lectura", "Cinco hojas de vitela en abanico alrededor de la estrella de Ingenium como los pétalos de una rosa, cada una en un marco dorado con una joya en la punta. Púlsalo para saber en qué punto está la lectura."],
          rscroll: ["El mecanismo del rollo", "Un rollo enrollado entre dos rodillos dorados, su sello con la estrella de Ingenium, sobre ruedas de esmalte y la gran rueda. Púlsalo para saber en qué punto está la lectura."],
          holdTitle: "El soporte", holdKey: "Elegir el soporte del diamante",
          step: "Paso", of: "de", lectorHint: "Pulsa el instrumento para saber en qué punto está la lectura. La tecla de la esquina ofrece otros instrumentos.",
          starchart: ["Carta celeste", "Una rueda de estrellas que gira en su anillo de plata, con las salas de la Gu\u00eda nombradas alrededor. Pulsa el nombre de una sala; arrastra para girar el cielo."],
          globe: ["Globo celeste", "Un globo de estrellas en sus anillos, con las salas nombradas en el horizonte. Pulsa el nombre de una sala; arr\u00e1stralo para girarlo."],
          watch: ["Mecanismo de reloj", "Un mecanismo visto por su fondo de cristal, con las salas grabadas alrededor. Pulsa el nombre de una sala, una rueda o el volante."],
          orrery: ["Planetario", "Un planeta por sala, alrededor de la estrella de Ingenium. Pulsa un planeta; arr\u00e1stralos para que giren."],
          sextant: ["Sextante", "Su brazo se\u00f1ala la sala abierta, con un bot\u00f3n en el arco por cada sala. Pulsa un bot\u00f3n o arrastra el brazo."],
          book: ["Libro gu\u00eda", "Sus p\u00e1ginas pasan a la sala abierta. Pulsa la p\u00e1gina derecha para la sala siguiente, la izquierda para la anterior."],
          gyro: ["Giroscopio", "Un rotor que gira en sus anillos, con una marca en el anillo exterior por cada sala. Pulsa una marca."],
          dial: ["Dial de combinaci\u00f3n", "Cada sala es un sector bajo el \u00edndice. Pulsa un bot\u00f3n o gira la perilla."],
          panel: ["Panel de mandos", "Una luz por sala alrededor de la gran perilla, e interruptores y diales para jugar. Pulsa una luz."],
          model: "Modelo", room: "Sala", none: "A\u00fan no hay modelo elegido", pick: "Elige dos o m\u00e1s modelos en el paso 1", gb: "{n} GB por modelo" },
    pt: { key: "Escolher o instrumento deste cabe\u00e7alho", title: "O instrumento", hint: "Toque em um para coloc\u00e1-lo aqui. Ele fica guardado neste dispositivo.", now: "em exibi\u00e7\u00e3o", close: "Fechar",
          turret: ["A torre", "Cinco c\u00e2maras em torno da estrela do Ingenium. Gire-a; toque em uma c\u00e2mara."],
          movement: ["O mecanismo", "Uma engrenagem para cada modelo, girando com a mistura. Toque em uma engrenagem."],
          mtGold: "Instrumentos em ouro: toque para prata", mtSilver: "Instrumentos em prata: toque para ouro", inGold: "Em ouro", inSilver: "Em prata", finish: "Todos os instrumentos em", gold: "Ouro", silver: "Prata", ckey: "Personalizar este cartão", ctitle: "Este cartão", chint: "Seu instrumento em ouro ou em prata: todos os instrumentos do app acompanham, sempre combinando.",
          cloches: ["Mentes de cristal", "Cinco pedras violeta, uma para cada modelo guardado, cada uma sob sua campana de vidro em volta de uma coluna com a estrela do Ingenium. Toque numa campana para erguê-la."],
          bookwheel: ["A roda de livros", "Uma roda de leitura com cinco estantes, um livro aberto para cada modelo guardado, sempre na horizontal quando a roda gira. Toque num livro, ou gire a roda."],
          valves: ["As válvulas", "Cinco válvulas de vidro, uma para cada modelo guardado, que brilham lilás num chassi de prata. Toque numa válvula para acendê-la."],
          alembic: ["O alambique", "Dois frascos, um para cada modelo unido, destilados em um só diante deles. Toque num frasco, ou no alambique."],
          harmonograph: ["O harmonógrafo", "Dois pêndulos, um para cada modelo unido, que desenham juntos uma só figura num cartão perolado. Toque num peso para fazê-lo balançar."],
          forks: ["Os diapasões", "Dois diapasões de prata a uma quinta numa caixa de ressonância, um para cada modelo unido. Toque num diapasão, ou no martelo."],
          drum: ["O tambor do planetário", "O tambor de prata com o planetário da bússola aberto no seu assento e o motor do Ingenium no centro. Cada parte responde a um toque."],
          hcradle: ["A taça armilar", "Um anel de horizonte em prata e esmalte violeta sobre quatro meios meridianos, sobre uma base redonda com a estrela do Ingenium gravada no centro. O diamante flutua acima."],
          hcrown: ["A coroa baixa", "Uma faixa de oito pontas facetadas e pedras lapidadas sobre uma haste torneada, a estrela do Ingenium gravada no fundo. O diamante flutua acima."],
          hhalo: ["O pedestal do halo", "Um pedestal lapidado em oito facetas como uma pedra, o topo um halo de pedras violeta em volta da estrela do Ingenium. Toque no halo para girá-lo."],
          lens: ["A lupa de leitura", "Uma lente de cristal num aro dourado sobre um braço articulado, por cima de um manuscrito aberto num suporte dourado. Toque nela para saber em que ponto está a leitura."],
          lectern: ["A estante de leitura", "Um pé dourado torneado sobre três pés em voluta, um livro aberto na estante sob um brasão com a estrela do Ingenium e uma lamparina de azeite ao lado. Toque nela para saber em que ponto está a leitura."],
          quill: ["O tinteiro e a pena", "Um tinteiro de cristal lapidado com tinta violeta num suporte dourado com pérolas, uma pena branca dentro, uma caneta dourada e uma carta selada ao lado. Toque nele para saber em que ponto está a leitura."],
          cipher: ["O disco cifrador", "Um anel fixo de maiúsculas gravadas, um anel de esmalte com letras por dentro e um índice dourado com a sua pedra, como na roda de Alberti de 1467. Toque nele para saber em que ponto está a leitura."],
          binding: ["A encadernação de ourivesaria", "Um códice numa capa de ouro com joias: placas de esmalte, cabuchões, a estrela do Ingenium num medalhão e dois fechos. Toque nela para saber em que ponto está a leitura."],
          rdial: ["O mostrador de leitura", "Cinco folhas de velino em leque à volta da estrela do Ingenium como as pétalas de uma rosa, cada uma numa moldura dourada com uma joia na ponta. Toque nele para saber em que ponto está a leitura."],
          rscroll: ["O mecanismo do rolo", "Um rolo enrolado entre dois cilindros dourados, o seu selo com a estrela do Ingenium, sobre rodas de esmalte e a grande roda. Toque nele para saber em que ponto está a leitura."],
          holdTitle: "O suporte", holdKey: "Escolher o suporte do diamante",
          step: "Passo", of: "de", lectorHint: "Toque no instrumento para saber em que ponto está a leitura. A tecla do canto oferece outros instrumentos.",
          starchart: ["Carta celeste", "Uma roda de estrelas girando em seu anel de prata, com as salas do Guia nomeadas ao redor. Toque no nome de uma sala; arraste para girar o c\u00e9u."],
          globe: ["Globo celeste", "Um globo de estrelas em seus an\u00e9is, com as salas nomeadas no horizonte. Toque no nome de uma sala; arraste para gir\u00e1-lo."],
          watch: ["Mecanismo de rel\u00f3gio", "Um mecanismo visto pelo fundo de cristal, com as salas gravadas ao redor. Toque no nome de uma sala, numa roda ou no balan\u00e7o."],
          orrery: ["Planet\u00e1rio", "Um planeta para cada sala, em torno da estrela do Ingenium. Toque em um planeta; arraste para faz\u00ea-los girar."],
          sextant: ["Sextante", "Seu bra\u00e7o aponta a sala aberta, com um pino no arco para cada sala. Toque em um pino ou arraste o bra\u00e7o."],
          book: ["Livro-guia", "Suas p\u00e1ginas viram para a sala aberta. Toque na p\u00e1gina da direita para a pr\u00f3xima sala, na da esquerda para a anterior."],
          gyro: ["Girosc\u00f3pio", "Um rotor girando em seus an\u00e9is, com uma marca no anel externo para cada sala. Toque em uma marca."],
          dial: ["Disco de combina\u00e7\u00e3o", "Cada sala \u00e9 um setor sob o \u00edndice. Toque em um pino ou gire o bot\u00e3o."],
          panel: ["Painel de controle", "Uma luz para cada sala em torno do grande bot\u00e3o, e interruptores e mostradores para brincar. Toque em uma luz."],
          model: "Modelo", room: "Sala", none: "Nenhum modelo escolhido ainda", pick: "Escolha dois ou mais modelos na etapa 1", gb: "{n} GB por modelo" },
    it: { key: "Scegli lo strumento di questa intestazione", title: "Lo strumento", hint: "Premine uno per metterlo qui. Resta su questo dispositivo.", now: "in vista", close: "Chiudi",
          turret: ["La torretta", "Cinque camere attorno alla stella di Ingenium. Falla girare; premi una camera."],
          movement: ["Il movimento", "Un ingranaggio per ogni modello, che gira con la miscela. Premi un ingranaggio."],
          mtGold: "Strumenti in oro: premi per l\u2019argento", mtSilver: "Strumenti in argento: premi per l\u2019oro", inGold: "In oro", inSilver: "In argento", finish: "Tutti gli strumenti in", gold: "Oro", silver: "Argento", ckey: "Personalizza questa scheda", ctitle: "Questa scheda", chint: "Il suo strumento in oro o in argento: tutti gli strumenti dell’app seguono, sempre in armonia.",
          cloches: ["Menti di cristallo", "Cinque pietre viola, una per ogni modello tenuto, ciascuna sotto la sua campana di vetro attorno a una colonna con la stella di Ingenium. Premi una campana per sollevarla."],
          bookwheel: ["La ruota dei libri", "Una ruota da lettura con cinque leggii, un libro aperto per ogni modello tenuto, sempre in piano mentre la ruota gira. Premi un libro, o gira la ruota."],
          valves: ["Le valvole", "Cinque valvole di vetro, una per ogni modello tenuto, che brillano lilla su un telaio d’argento. Premi una valvola per accenderla."],
          alembic: ["L’alambicco", "Due fiasche, una per ogni modello unito, distillate in una sola davanti a loro. Premi una fiasca, o l’alambicco."],
          harmonograph: ["L’armonografo", "Due pendoli, uno per ogni modello unito, che disegnano insieme una sola figura su un cartoncino perlato. Premi un peso per farlo oscillare."],
          forks: ["I diapason", "Due diapason d’argento a una quinta su una cassa armonica, uno per ogni modello unito. Premi un diapason, o il martelletto."],
          drum: ["Il tamburo del planetario", "Il tamburo d’argento con il planetario della bussola aperto nella sua sede e il motore di Ingenium al centro. Ogni parte risponde a una pressione."],
          hcradle: ["La coppa armillare", "Un anello d’orizzonte in argento e smalto viola su quattro mezzi meridiani, sopra una base rotonda con la stella di Ingenium incisa al centro. Il diamante fluttua sopra."],
          hcrown: ["La corona bassa", "Una fascia di otto punte sfaccettate e pietre tagliate su uno stelo tornito, la stella di Ingenium incisa sul fondo. Il diamante fluttua sopra."],
          hhalo: ["Il piedistallo con l’alone", "Un piedistallo tagliato in otto facce come una pietra, la cima un alone di pietre viola attorno alla stella di Ingenium. Premi l’alone per farlo girare."],
          lens: ["La lente da lettura", "Una lente di cristallo in una cornice dorata su un braccio snodato, sopra un manoscritto aperto su un supporto dorato. Premila per sapere a che punto è la lettura."],
          lectern: ["Il leggio", "Un fusto dorato tornito su tre piedi a voluta, un libro aperto sul leggio sotto un cimiero con la stella di Ingenium e una lucerna a olio accanto. Premilo per sapere a che punto è la lettura."],
          quill: ["Il calamaio e la penna d’oca", "Un calamaio di cristallo molato con inchiostro viola in un supporto dorato perlinato, una penna d’oca bianca dentro, una penna dorata e una lettera sigillata accanto. Premilo per sapere a che punto è la lettura."],
          cipher: ["Il disco cifrante", "Un anello fisso di maiuscole incise, un anello di smalto con lettere al suo interno e un indice dorato con la sua pietra, come nella ruota di Alberti del 1467. Premilo per sapere a che punto è la lettura."],
          binding: ["La legatura di oreficeria", "Un codice in una coperta d’oro con gemme: placche di smalto, cabochon, la stella di Ingenium in un medaglione e due fermagli. Premila per sapere a che punto è la lettura."],
          rdial: ["Il quadrante di lettura", "Cinque fogli di pergamena a ventaglio attorno alla stella di Ingenium come i petali di una rosa, ciascuno in una cornice dorata con una gemma in punta. Premilo per sapere a che punto è la lettura."],
          rscroll: ["Il meccanismo del rotolo", "Un rotolo avvolto tra due rulli dorati, il suo sigillo con la stella di Ingenium, sopra ruote di smalto e la ruota grande. Premilo per sapere a che punto è la lettura."],
          holdTitle: "Il sostegno", holdKey: "Scegli il sostegno del diamante",
          step: "Passo", of: "di", lectorHint: "Premi lo strumento per sapere a che punto è la lettura. Il tasto nell’angolo offre altri strumenti.",
          starchart: ["Carta celeste", "Una ruota di stelle che gira nel suo anello d\u2019argento, con le sale della Guida nominate attorno. Premi il nome di una sala; trascina per girare il cielo."],
          globe: ["Globo celeste", "Un globo di stelle nei suoi anelli, con le sale nominate sull\u2019orizzonte. Premi il nome di una sala; trascinalo per farlo girare."],
          watch: ["Movimento d\u2019orologio", "Un movimento visto dal fondello di cristallo, con le sale incise attorno. Premi il nome di una sala, una ruota o il bilanciere."],
          orrery: ["Planetario", "Un pianeta per ogni sala, attorno alla stella di Ingenium. Premi un pianeta; trascinali per farli girare."],
          sextant: ["Sestante", "Il suo braccio indica la sala aperta, con un perno sull\u2019arco per ogni sala. Premi un perno o trascina il braccio."],
          book: ["Libro guida", "Le sue pagine girano verso la sala aperta. Premi la pagina destra per la sala seguente, la sinistra per la precedente."],
          gyro: ["Giroscopio", "Un rotore che gira nei suoi anelli, con un segno sull\u2019anello esterno per ogni sala. Premi un segno."],
          dial: ["Quadrante a combinazione", "Ogni sala \u00e8 un settore sotto l\u2019indice. Premi un perno o gira la manopola."],
          panel: ["Pannello di comando", "Una spia per ogni sala attorno alla grande manopola, e interruttori e quadranti con cui giocare. Premi una spia."],
          model: "Modello", room: "Sala", none: "Nessun modello scelto", pick: "Scegli due o pi\u00f9 modelli al passo 1", gb: "{n} GB per un modello" },
    nl: { key: "Kies het instrument van deze kop", title: "Het instrument", hint: "Druk op een om het hier te zetten. Het blijft op dit apparaat bewaard.", now: "nu te zien", close: "Sluiten",
          turret: ["De revolver", "Vijf kamers rond de ster van Ingenium. Laat hem draaien; druk op een kamer."],
          movement: ["Het uurwerk", "Een tandwiel voor elk model, dat met de mix meedraait. Druk op een tandwiel."],
          mtGold: "Instrumenten in goud: druk voor zilver", mtSilver: "Instrumenten in zilver: druk voor goud", inGold: "In goud", inSilver: "In zilver", finish: "Alle instrumenten in", gold: "Goud", silver: "Zilver", ckey: "Deze kaart aanpassen", ctitle: "Deze kaart", chint: "Het instrument in goud of in zilver: elk instrument van de app volgt, zodat ze altijd passen.",
          cloches: ["Kristallen geesten", "Vijf violette stenen, één voor elk bewaard model, elk onder een eigen glazen stolp rond een zuil met de ster van Ingenium. Druk op een stolp om hem op te tillen."],
          bookwheel: ["Het boekenrad", "Een leesrad met vijf lessenaars, een open boek voor elk bewaard model, steeds vlak terwijl het rad draait. Druk op een boek, of draai het rad."],
          valves: ["De buizen", "Vijf glazen buizen, één voor elk bewaard model, die lila gloeien op een zilveren chassis. Druk op een buis om haar te laten gloeien."],
          alembic: ["De distilleerkolf", "Twee kolven, één voor elk samengevoegd model, tot één gedistilleerd voor hen. Druk op een kolf, of op de ketel."],
          harmonograph: ["De harmonograaf", "Twee slingers, één voor elk samengevoegd model, die samen één figuur tekenen op een parelmoeren kaart. Druk op een gewicht om het te laten slingeren."],
          forks: ["De stemvorken", "Twee zilveren stemvorken een kwint uit elkaar op een klankkast, één voor elk samengevoegd model. Druk op een stemvork, of op de hamer."],
          drum: ["De trommel met het planetarium", "De zilveren trommel met het planetarium van het kompas open in zijn zitting en de motor van Ingenium in het hart. Elk deel antwoordt op een druk."],
          hcradle: ["De armillaire schaal", "Een horizonring in zilver en violet email op vier halve meridianen, boven een ronde voet met de ster van Ingenium in het hart gegraveerd. De diamant zweeft erboven."],
          hcrown: ["De lage kroon", "Een band van acht gefacetteerde punten en geslepen stenen op een gedraaide steel, de ster van Ingenium in de bodem gegraveerd. De diamant zweeft erboven."],
          hhalo: ["De sokkel met de halo", "Een sokkel in acht facetten geslepen zoals een steen, de top een halo van violette stenen rond de ster van Ingenium. Druk op de halo om hem te draaien."],
          lens: ["Het leesglas", "Een kristallen lens in een vergulde rand aan een scharnierende arm, boven een open handschrift op een vergulde standaard. Druk erop om te zien hoe ver het lezen is."],
          lectern: ["De lessenaar", "Een gedraaide vergulde standaard op drie krulpoten, een open boek op het pult onder een kam met de ster van Ingenium, een olielampje ernaast. Druk erop om te zien hoe ver het lezen is."],
          quill: ["De inktpot en de veer", "Een inktpot van geslepen kristal met violette inkt in een vergulde standaard met parelrand, een witte veer erin, een vergulde pen en een verzegelde brief ernaast. Druk erop om te zien hoe ver het lezen is."],
          cipher: ["De cijferschijf", "Een vaste ring van gegraveerde hoofdletters, een emaillen ring met letters erbinnen en een vergulde wijzer met zijn steen, zoals op het wiel van Alberti uit 1467. Druk erop om te zien hoe ver het lezen is."],
          binding: ["De schatband", "Een codex in een gouden band met edelstenen: emaillen platen, cabochons, de ster van Ingenium in een medaillon en twee sloten. Druk erop om te zien hoe ver het lezen is."],
          rdial: ["De leesschijf", "Vijf bladen perkament als een waaier rond de ster van Ingenium, zoals de bloembladen van een roos, elk in een vergulde lijst met een steen aan de punt. Druk erop om te zien hoe ver het lezen is."],
          rscroll: ["Het rolmechanisme", "Een rol gewonden tussen twee vergulde rollen, het zegel met de ster van Ingenium, boven emaillen raderen en het grote rad. Druk erop om te zien hoe ver het lezen is."],
          holdTitle: "De houder", holdKey: "Kies de houder van de diamant",
          step: "Stap", of: "van", lectorHint: "Druk op het instrument om te zien hoe ver het lezen is. De toets in de hoek biedt andere instrumenten.",
          starchart: ["Sterrenkaart", "Een sterrenschijf die draait in zijn zilveren ring, met de zalen van de Gids rondom genoemd. Druk op de naam van een zaal; sleep om de hemel te draaien."],
          globe: ["Hemelglobe", "Een sterrenglobe in zijn ringen, met de zalen op de horizon genoemd. Druk op de naam van een zaal; sleep om hem te draaien."],
          watch: ["Uurwerk", "Een uurwerk gezien door zijn kristallen achterkant, met de zalen rondom gegraveerd. Druk op de naam van een zaal, een rad of de onrust."],
          orrery: ["Planetarium", "Een planeet voor elke zaal, rond de ster van Ingenium. Druk op een planeet; sleep om ze te laten draaien."],
          sextant: ["Sextant", "De arm wijst de open zaal aan, met een knopje op de boog voor elke zaal. Druk op een knopje of sleep de arm."],
          book: ["Gidsboek", "De bladzijden slaan om naar de open zaal. Druk op de rechterbladzijde voor de volgende zaal, op de linker voor de vorige."],
          gyro: ["Gyroscoop", "Een rotor die draait in zijn ringen, met een merkteken op de buitenste ring voor elke zaal. Druk op een merkteken."],
          dial: ["Cijferslot", "Elke zaal is een vak onder de wijzer. Druk op een knopje of draai aan de knop."],
          panel: ["Bedieningspaneel", "Een lampje voor elke zaal rond de grote knop, en schakelaars en meters om mee te spelen. Druk op een lampje."],
          model: "Model", room: "Zaal", none: "Nog geen model gekozen", pick: "Kies twee of meer modellen in stap 1", gb: "{n} GB voor een model" },
    de: { key: "Das Instrument dieses Kopfes w\u00e4hlen", title: "Das Instrument", hint: "Dr\u00fcck eines, um es hierher zu setzen. Es bleibt auf diesem Ger\u00e4t.", now: "jetzt zu sehen", close: "Schlie\u00dfen",
          turret: ["Der Revolver", "F\u00fcnf Kammern um den Stern von Ingenium. Lass ihn drehen; dr\u00fcck eine Kammer."],
          movement: ["Das Uhrwerk", "Ein Zahnrad f\u00fcr jedes Modell, das sich mit der Mischung dreht. Dr\u00fcck ein Zahnrad."],
          mtGold: "Instrumente in Gold: dr\u00fcck f\u00fcr Silber", mtSilver: "Instrumente in Silber: dr\u00fcck f\u00fcr Gold", inGold: "In Gold", inSilver: "In Silber", finish: "Alle Instrumente in", gold: "Gold", silver: "Silber", ckey: "Diese Karte anpassen", ctitle: "Diese Karte", chint: "Das Instrument in Gold oder Silber: jedes Instrument der App folgt, sodass sie immer zusammenpassen.",
          cloches: ["Kristallgeister", "Fünf violette Steine, einer für jedes behaltene Modell, jeder unter seiner eigenen Glasglocke um eine Säule mit dem Stern von Ingenium. Drück eine Glocke, um sie zu heben."],
          bookwheel: ["Das Bücherrad", "Ein Leserad mit fünf Pulten, ein offenes Buch für jedes behaltene Modell, stets waagerecht, während das Rad sich dreht. Drück ein Buch, oder dreh das Rad."],
          valves: ["Die Röhren", "Fünf Glasröhren, eine für jedes behaltene Modell, die auf einem silbernen Chassis lila glühen. Drück eine Röhre, um sie glühen zu lassen."],
          alembic: ["Der Destillierkolben", "Zwei Kolben, einer für jedes vereinte Modell, zu einem destilliert vor ihnen. Drück einen Kolben, oder den Brennhelm."],
          harmonograph: ["Der Harmonograph", "Zwei Pendel, eines für jedes vereinte Modell, die zusammen eine einzige Figur auf eine perlmuttene Karte zeichnen. Drück ein Gewicht, um es schwingen zu lassen."],
          forks: ["Die Stimmgabeln", "Zwei silberne Stimmgabeln eine Quinte auseinander auf einem Resonanzkasten, eine für jedes vereinte Modell. Drück eine Gabel, oder den Schlägel."],
          drum: ["Die Trommel mit dem Planetarium", "Die silberne Trommel mit dem Planetarium des Kompasses offen in ihrem Sitz und dem Motor von Ingenium im Herzen. Jeder Teil antwortet auf einen Druck."],
          hcradle: ["Die Armillarschale", "Ein Horizontring in Silber und violettem Email auf vier halben Meridianen, über einem runden Sockel mit dem Stern von Ingenium in der Mitte graviert. Der Diamant schwebt darüber."],
          hcrown: ["Die niedrige Krone", "Ein Reif aus acht facettierten Spitzen und geschliffenen Steinen auf einem gedrechselten Stiel, der Stern von Ingenium in seinen Boden graviert. Der Diamant schwebt darüber."],
          hhalo: ["Der Sockel mit dem Halo", "Ein Sockel, in acht Facetten geschliffen wie ein Stein, oben ein Halo aus violetten Steinen um den Stern von Ingenium. Drück den Halo, um ihn zu drehen."],
          lens: ["Das Leseglas", "Eine Kristalllinse in einer vergoldeten Fassung an einem Gelenkarm, über einer offenen Handschrift auf einem vergoldeten Ständer. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          lectern: ["Das Lesepult", "Ein gedrechselter vergoldeter Ständer auf drei Volutenfüßen, ein offenes Buch auf seinem Pult unter einem Aufsatz mit dem Stern von Ingenium, eine Öllampe daneben. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          quill: ["Das Tintenfass und die Feder", "Ein Tintenfass aus geschliffenem Kristall mit violetter Tinte in einem vergoldeten Ständer mit Perlrand, eine weiße Feder darin, daneben ein vergoldeter Stift und ein versiegelter Brief. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          cipher: ["Die Chiffrierscheibe", "Ein fester Ring aus gravierten Großbuchstaben, darin ein Emailring mit Buchstaben und ein vergoldeter Zeiger mit seinem Stein, wie auf Albertis Scheibe von 1467. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          binding: ["Der Prachteinband", "Ein Kodex in einem goldenen Einband mit Edelsteinen: Emailplatten, Cabochons, der Stern von Ingenium in einem Medaillon und zwei Schließen. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          rdial: ["Das Lesezifferblatt", "Fünf Blätter Pergament fächerförmig um den Stern von Ingenium wie die Blütenblätter einer Rose, jedes in einem vergoldeten Rahmen mit einem Stein an der Spitze. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          rscroll: ["Das Rollenwerk", "Eine Rolle zwischen zwei vergoldeten Walzen gewickelt, ihr Siegel mit dem Stern von Ingenium, über Emailrädern und dem großen Rad. Drück darauf, um zu sehen, wie weit das Lesen ist."],
          holdTitle: "Der Halter", holdKey: "Den Halter des Diamanten w\u00e4hlen",
          step: "Schritt", of: "von", lectorHint: "Drück das Instrument, um zu sehen, wie weit das Lesen ist. Die Taste in der Ecke bietet andere Instrumente.",
          starchart: ["Sternkarte", "Eine Sternscheibe, die sich in ihrem Silberring dreht, die R\u00e4ume der Anleitung ringsum genannt. Dr\u00fcck den Namen eines Raums; zieh, um den Himmel zu drehen."],
          globe: ["Himmelsglobus", "Ein Sternglobus in seinen Ringen, die R\u00e4ume am Horizont genannt. Dr\u00fcck den Namen eines Raums; zieh, um ihn zu drehen."],
          watch: ["Uhrwerk", "Ein Uhrwerk, durch seinen Kristallboden gesehen, die R\u00e4ume ringsum graviert. Dr\u00fcck den Namen eines Raums, ein Rad oder die Unruh."],
          orrery: ["Planetarium", "Ein Planet f\u00fcr jeden Raum, um den Stern von Ingenium. Dr\u00fcck einen Planeten; zieh, damit sie kreisen."],
          sextant: ["Sextant", "Sein Arm zeigt auf den offenen Raum, mit einem Knopf auf dem Bogen f\u00fcr jeden Raum. Dr\u00fcck einen Knopf oder zieh den Arm."],
          book: ["Reisef\u00fchrer", "Seine Seiten bl\u00e4ttern zum offenen Raum. Dr\u00fcck die rechte Seite f\u00fcr den n\u00e4chsten Raum, die linke f\u00fcr den vorigen."],
          gyro: ["Kreisel", "Ein Rotor, der sich in seinen Ringen dreht, mit einer Marke am \u00e4u\u00dferen Ring f\u00fcr jeden Raum. Dr\u00fcck eine Marke."],
          dial: ["Zahlenschloss", "Jeder Raum ist ein Feld unter dem Zeiger. Dr\u00fcck einen Knopf oder dreh am Rad."],
          panel: ["Schaltpult", "Eine Lampe f\u00fcr jeden Raum um den gro\u00dfen Drehknopf, und Schalter und Anzeigen zum Spielen. Dr\u00fcck eine Lampe."],
          model: "Modell", room: "Raum", none: "Noch kein Modell gew\u00e4hlt", pick: "W\u00e4hle in Schritt 1 zwei oder mehr Modelle", gb: "{n} GB f\u00fcr ein Modell" }
  };
  function lang() { try { return (W.IngLang && W.IngLang.lang && W.IngLang.lang()) || "en"; } catch (e) { return "en"; } }
  function t(k) { var w = T[lang()] || T.en; return w[k] != null ? w[k] : T.en[k]; }
  function mk(tag, c, txt) { var e = D.createElement(tag); if (c) e.className = c; if (txt != null) e.textContent = txt; return e; }
  function night() { return D.body.getAttribute("data-theme") === "night"; }
  function still() { try { if (D.body.getAttribute("data-motion") === "minimal") return true; return !!(W.matchMedia && W.matchMedia("(prefers-reduced-motion: reduce)").matches); } catch (e) { return false; } }
  function resting() { try { return !!(W.IngStill && W.IngStill.on()); } catch (e) { return false; } }
  function snd(role) { try { if (W.IngSound && W.IngSound.play) W.IngSound.play(role || "keys"); } catch (e) {} }

  var PAGES = {
    models: { head: ".tr-head", spot: ".tr-scene", list: ["turret", "cloches", "bookwheel", "valves"], kind: "models", grow: 1.0 },
    blend: { head: ".bx-head", spot: ".bx-move", list: ["movement", "alembic", "harmonograph", "forks"], kind: "blend", grow: 1.0 },
    guide: { head: ".ihx-plaque.ihx-guide", spot: ".skh-obj", list: ["starchart", "orrery", "book", "globe"], kind: "rooms", grow: 1.0 },
    settings: { head: ".ihx-plaque.ihx-settings", spot: ".skh-obj", list: ["watch", "dial", "gyro", "panel"], kind: "rooms", grow: 1.0 },
    build: { head: "section.skh", spot: ".skh-obj", list: ["drum", "hcradle", "hcrown", "hhalo"], kind: "holder", grow: 1.0 },
    lector: { head: "section.skh", spot: ".skh-obj", list: ["lens", "lectern", "quill", "cipher", "binding", "rdial", "rscroll"], kind: "lector", grow: 1.0 }
  };
  var KEEP = "ing-instruments";
  function chosen(pg) { var c = {}; try { c = JSON.parse(localStorage.getItem(KEEP) || "{}") || {}; } catch (e) {} try { if (W.state && W.state.ingInst) c = Object.assign({}, c, W.state.ingInst); } catch (e) {}
    return PAGES[pg].list.indexOf(c[pg]) >= 0 ? c[pg] : PAGES[pg].list[0]; }
  function choose(pg, id) { var c = {}; try { c = JSON.parse(localStorage.getItem(KEEP) || "{}") || {}; } catch (e) {} c[pg] = id;
    try { localStorage.setItem(KEEP, JSON.stringify(c)); } catch (e) {} try { if (W.state) { W.state.ingInst = Object.assign({}, W.state.ingInst || {}, c); if (typeof W.saveState === "function") W.saveState(); } } catch (e) {} }

  /* ---------- what each instrument shows of the page: the models kept and chosen, the rooms ---------- */
  function models() { var a = null; try { a = W.IngModelsTurret && typeof W.IngModelsTurret.chosen === "function" ? W.IngModelsTurret.chosen() : null; } catch (e) {} return (a || []).map(function (m) { return String(m.name || "Model"); }); }
  function blendParts() { var a = []; try { a = W.IngBlend && typeof W.IngBlend.parts === "function" ? W.IngBlend.parts() : []; } catch (e) {} return (a || []).filter(function (p) { return p && p.ok !== false; }).map(function (p) { return String(p.name || "Model"); }); }
  function tabs(pg) { var bar = D.getElementById("rmBar-" + pg); return bar ? [].slice.call(bar.querySelectorAll(".rm-tabs button")) : []; }
  function roomNames(pg) { return tabs(pg).map(function (b) { return (b.textContent || "").replace(/\s+/g, " ").trim(); }); }
  function roomOpen(pg) { var K = tabs(pg), i; for (i = 0; i < K.length; i++) { var b = K[i]; if (b.getAttribute("aria-selected") === "true" || b.getAttribute("aria-pressed") === "true" || /(^|\s)(on|is-on|active|is-active|sel|is-sel)(\s|$)/.test(b.className)) return i; }
    var P = [].slice.call(D.querySelectorAll("#page-" + pg + " > .rm-panel")); for (i = 0; i < P.length; i++) if (!P[i].hidden && getComputedStyle(P[i]).display !== "none") return i; return 0; }
  function openRoom(pg, i) { var K = tabs(pg); if (!K[i]) return; var y = W.scrollY; K[i].click(); if (W.scrollY !== y) W.scrollTo(W.scrollX, y); }

  function spring(s, goal, dt, k, c) { s.v += (k * (goal - s.x) - c * s.v) * dt; s.x += s.v * dt; return s.x; }
  var HEADS = {}, ACTIVE = null, RAF = 0, LAST = 0, INTER = 0;
  /* ---------- the approved pictures, in layers (27 December 2026) ----------
     The owner's words, of a live redraw of her approved instruments: "These are not the designs that I approved of. Please stop and put
     the ones that I chose and not this mess." So each instrument here is the very picture she approved (Blender, Cycles; refined at her
     word the same day: "the light silver metal is too smooth and glossy ... they all need to be sharpened and look more crisp and sharp"),
     cut into layers (ing_layers.py): what turns is a layer of its own, turned in its own plane as the camera saw it (the plane's
     homography, H R H^-1), so that at rest the instrument is the picture itself and in motion its wheels, dials and knobs turn as they
     would. Around them: a lean toward the pointer with the layers a little apart (popped-out depth), a slow sway, a sink and a sound on a
     press, a lilac light on what the pointer rests on, a sheen that follows the lean, and the open room lit. */
  /* ---------- the metal (9.18, 1 January 2027): every instrument in one gold, or every one in silver ----------
     Her words: "All of the instruments need to match and have the same gold colour and be changeable from gold to silver on the 3D
     header card." One choice for every head: kept with the app's choices and on this device; told to the heads drawn live (Adamas's
     drum, Vocatio's compass, Opes's astrolabe, Fabrica's tree) by the event "ing-metal" and the attribute data-ing-metal. */
  var MKEEP = "ing-metal";
  function metal() { var m = null; try { if (W.state && W.state.ingMetal) m = W.state.ingMetal; } catch (e) {} if (!m) { try { m = localStorage.getItem(MKEEP); } catch (e) {} }
    return m === "silver" ? "silver" : "gold"; }
  function other(m) { return m === "gold" ? "silver" : "gold"; }
  function tellMetal(m) { try { D.documentElement.setAttribute("data-ing-metal", m); } catch (e) {} try { W.dispatchEvent(new CustomEvent("ing-metal", { detail: { metal: m } })); } catch (e) {} }
  function setMetal(m) { m = m === "silver" ? "silver" : "gold"; try { localStorage.setItem(MKEEP, m); } catch (e) {}
    try { if (W.state) { W.state.ingMetal = m; if (typeof W.saveState === "function") W.saveState(); } } catch (e) {} tellMetal(m); }
  function checkMetal() { var m = metal(); if (D.documentElement.getAttribute("data-ing-metal") !== m) tellMetal(m); }   /* (the app's choices may come after this script) */
  try { D.documentElement.setAttribute("data-ing-metal", metal()); } catch (e) {}
  /* the gold of the same brightness, by Day and by Night (metal.py: measured from the two recipes' spheres) */
  var GRAMP = {"d":[[0,0,0],[8,6,3],[15,11,6],[23,17,9],[31,22,12],[39,28,15],[46,33,18],[54,39,21],[62,44,23],[69,50,26],[77,55,29],[85,61,32],[92,66,35],[98,70,36],[104,75,38],[111,80,40],[117,84,43],[125,91,47],[136,100,54],[148,111,62],[159,122,72],[166,129,80],[170,133,83],[177,141,91],[185,150,102],[192,158,112],[199,167,124],[208,179,141],[220,195,163],[229,207,179],[233,212,186],[241,225,205],[254,250,241]],"n":[[0,0,0],[13,7,3],[24,13,6],[31,18,9],[38,23,11],[44,28,14],[52,34,17],[63,41,21],[75,51,27],[88,61,34],[96,67,37],[102,71,39],[109,76,42],[119,84,48],[129,93,56],[141,104,66],[153,116,77],[166,129,92],[178,140,105],[182,146,110],[187,153,114],[190,157,116],[191,159,118],[193,160,119],[195,162,121],[196,164,122],[207,178,140],[217,191,160],[228,206,179],[239,222,201],[249,237,221],[254,248,237],[255,255,252]]};
  function goldOf(r, g, b, nt) { var R = GRAMP[nt ? "n" : "d"], L = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255, x = Math.max(0, Math.min(1, L)) * (R.length - 1), i = Math.min(R.length - 2, Math.floor(x)), f = x - i, A = R[i], B = R[i + 1];
    return [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, A[2] + (B[2] - A[2]) * f]; }
  var MCC = {};
  function mc(s, H) { if (!H || H.mt !== "gold") return s; var k = (H.nt ? "n" : "d") + s; if (MCC[k]) return MCC[k];
    var m = /rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)/.exec(s); if (!m) return s; var c = goldOf(+m[1], +m[2], +m[3], H.nt);
    return (MCC[k] = "rgba(" + Math.round(c[0]) + "," + Math.round(c[1]) + "," + Math.round(c[2]) + "," + (m[4] != null ? m[4] : "1") + ")"); }
  W.IngMetal = { get: metal, set: setMetal, toggle: function () { setMetal(other(metal())); }, goldOf: goldOf };
  /* the two sets of pictures: given whole (a trial), or in the page's own blocks, kept beside the page and fetched once (ingFill), each only
     when its metal is chosen; until then, the set already here */
  var SETS = { gold: null, silver: null }, SWAIT = {}, SBLK = { gold: "ing-scene-instruments", silver: "ing-scene-instruments-silver" };
  function setOf(m) {
    if (SETS[m]) return SETS[m]; var given = m === "silver" ? W.ING_INST_IMG_SILVER : W.ING_INST_IMG; if (given) { SETS[m] = given; return given; }
    var el = D.getElementById(SBLK[m]); if (!el) return null;
    var txt = (el.textContent || "").trim(); if (txt.length > 16 && txt.charAt(0) === "{") { try { SETS[m] = JSON.parse(txt); } catch (e) { SETS[m] = null; } return SETS[m]; }
    if (!SWAIT[m] && typeof W.ingFill === "function" && el.getAttribute("data-defer")) {
      SWAIT[m] = W.ingFill(SBLK[m]).then(function () { var s2 = (el.textContent || "").trim(); if (s2.charAt(0) === "{") { try { SETS[m] = JSON.parse(s2); } catch (e) {} }
        if (SETS[m] && makeAll()) Object.keys(HEADS).forEach(function (pg) { var H = HEADS[pg], was = H.mt; build(H); if (H.mt !== was) fadeIn(H); wake(H); }); }, function () {}); }
    return null; }
  function setNow() { var m = metal(); if (setOf(m)) return m; return SETS[other(m)] ? other(m) : m; }
  function imgs() { return SETS[setNow()] || null; }
  function lookOf(id, nt) { var S = imgs(), a = S && S[id]; return a ? (a[nt ? "night" : "day"] || a.day || null) : null; }
  /* the descriptions that name a metal, in the metal chosen */
  var TM = {"en":{"gold":{"valves":"Five glass valves, one for each model kept, glowing lilac on a gilt chassis. Press a valve to light it.","forks":"Two gilt forks a fifth apart on a sounding box, one for each model joined. Press a fork, or the mallet.","drum":"The gilt drum with the compass's orrery open in its seat and Ingenium's engine at its heart. Each part answers a press.","hcradle":"A horizon ring in gold and violet enamel on four half meridians, over a round base with Ingenium's star engraved at its heart. The diamond floats above it.","starchart":"A star wheel turning in its gilt ring, the Guide's rooms named round the rim. Press a room's name; drag to turn the sky."},"silver":{"lens":"A crystal lens in a silver rim on a jointed arm, over an open manuscript on a silver stand. Press it to see where the reading stands.","lectern":"A turned silver stand on three scrolled feet, an open book on its desk under a crest with Ingenium's star, an oil lamp at its side. Press it to see where the reading stands.","quill":"A cut-crystal well of violet ink in a beaded silver stand, a white quill in it, a silver pen and a sealed letter beside it. Press it to see where the reading stands.","cipher":"A fixed ring of engraved capitals, an enamel ring of letters within it and a silver index with its stone, as on Alberti's wheel of 1467. Press it to see where the reading stands.","binding":"A codex in a jewelled silver cover: enamel plaques, cabochons, Ingenium's star in a medallion and two clasps. Press it to see where the reading stands.","rdial":"Five leaves of vellum fanned round Ingenium's star like the petals of a rose, each in a silver frame with a jewel at its tip. Press it to see where the reading stands.","rscroll":"A scroll wound between two silver rollers, its seal pressed with Ingenium's star, over enamel wheels and the great wheel. Press it to see where the reading stands."}},"fr":{"gold":{"valves":"Cinq lampes de verre, une pour chaque mod\u00e8le gard\u00e9, qui luisent lilas sur un ch\u00e2ssis dor\u00e9. Appuyez sur une lampe pour l\u2019allumer.","forks":"Deux diapasons dor\u00e9s \u00e0 la quinte sur une caisse de r\u00e9sonance, un pour chaque mod\u00e8le r\u00e9uni. Appuyez sur un diapason, ou sur le maillet.","drum":"Le tambour dor\u00e9, le plan\u00e9taire de la boussole ouvert dans son si\u00e8ge et le moteur d\u2019Ingenium en son c\u0153ur. Chaque partie r\u00e9pond \u00e0 une pression.","hcradle":"Un anneau d\u2019horizon en or et \u00e9mail violet sur quatre demi-m\u00e9ridiens, au-dessus d\u2019un socle rond o\u00f9 l\u2019\u00e9toile d\u2019Ingenium est grav\u00e9e. Le diamant flotte au-dessus.","starchart":"Une roue d\u2019\u00e9toiles tournant dans son anneau dor\u00e9, les salles du Guide nomm\u00e9es tout autour. Appuyez sur le nom d\u2019une salle\u00a0; faites tourner le ciel."},"silver":{"lens":"Une lentille de cristal dans un cercle d\u2019argent sur un bras articul\u00e9, au-dessus d\u2019un manuscrit ouvert sur un support d\u2019argent. Appuyez dessus pour savoir o\u00f9 en est la lecture.","lectern":"Un f\u00fbt d\u2019argent tourn\u00e9 sur trois pieds en volute, un livre ouvert sur son pupitre sous un cimier \u00e0 l\u2019\u00e9toile d\u2019Ingenium, une lampe \u00e0 huile \u00e0 son c\u00f4t\u00e9. Appuyez dessus pour savoir o\u00f9 en est la lecture.","quill":"Un encrier de cristal taill\u00e9 plein d\u2019encre violette dans un support d\u2019argent perl\u00e9, une plume blanche dedans, un stylo d\u2019argent et une lettre scell\u00e9e \u00e0 c\u00f4t\u00e9. Appuyez dessus pour savoir o\u00f9 en est la lecture.","cipher":"Un anneau fixe de capitales grav\u00e9es, un anneau d\u2019\u00e9mail \u00e0 lettres \u00e0 l\u2019int\u00e9rieur et un index d\u2019argent avec sa pierre, comme sur la roue d\u2019Alberti de 1467. Appuyez dessus pour savoir o\u00f9 en est la lecture.","binding":"Un codex dans une couverture d\u2019argent orn\u00e9e de pierres : plaques d\u2019\u00e9mail, cabochons, l\u2019\u00e9toile d\u2019Ingenium dans un m\u00e9daillon et deux fermoirs. Appuyez dessus pour savoir o\u00f9 en est la lecture.","rdial":"Cinq feuilles de v\u00e9lin en \u00e9ventail autour de l\u2019\u00e9toile d\u2019Ingenium comme les p\u00e9tales d\u2019une rose, chacune dans un cadre d\u2019argent avec une pierre \u00e0 sa pointe. Appuyez dessus pour savoir o\u00f9 en est la lecture.","rscroll":"Un parchemin enroul\u00e9 entre deux cylindres d\u2019argent, son sceau frapp\u00e9 de l\u2019\u00e9toile d\u2019Ingenium, au-dessus de roues d\u2019\u00e9mail et de la grande roue. Appuyez dessus pour savoir o\u00f9 en est la lecture."}},"ht":{"gold":{"valves":"Senk lanp v\u00e8, youn pou chak mod\u00e8l ou kenbe, ki klere lila sou yon chasi dore. Peze yon lanp pou limen l.","forks":"De dyapazon dore a yon kent sou yon b\u00f2t rezonans, youn pou chak mod\u00e8l ki mete ansanm. Peze yon dyapazon, oswa may\u00e8t la.","drum":"Tanbou dore a, planetary\u00f2m bous\u00f2l la louvri nan sy\u00e8j li ak mot\u00e8 Ingenium nan k\u00e8 l. Chak pati reponn yon peze.","hcradle":"Yon bag orizon an l\u00f2 ak emay vyol\u00e8t sou kat demi meridyen, anl\u00e8 yon baz won ak zetwal Ingenium grave nan k\u00e8 l. Dyaman an flote anl\u00e8 l.","starchart":"Yon wou zetwal k ap vire nan bag dore li, sal Gid la ekri tout otou. Peze non yon sal; rale pou f\u00e8 syel la vire."},"silver":{"lens":"Yon lantiy kristal nan yon s\u00e8k ajan sou yon bra ki pliye, anl\u00e8 yon maniskri louvri sou yon sip\u00f2 ajan. Peze l pou w konnen kote lekti a rive.","lectern":"Yon pye ajan tounen sou twa pye an volit, yon liv louvri sou pipit li anba yon kr\u00e8s ak zetwal Ingenium, yon lanp lwil b\u00f2 kote l. Peze l pou w konnen kote lekti a rive.","quill":"Yon lankriye kristal taye plen lank vyol\u00e8t nan yon sip\u00f2 ajan ak ti p\u00e8l, yon plim blan ladan l, yon plim ajan ak yon l\u00e8t sele b\u00f2 kote l. Peze l pou w konnen kote lekti a rive.","cipher":"Yon bag fiks ak gwo l\u00e8t grave, yon bag emay ak l\u00e8t anndan l ak yon endis ajan ak w\u00f2ch li, tankou sou wou Alberti a nan 1467. Peze l pou w konnen kote lekti a rive.","binding":"Yon liv nan yon kouv\u00e8ti ajan ak bijou: plak emay, kabochon, zetwal Ingenium nan yon medayon ak de agraf. Peze l pou w konnen kote lekti a rive.","rdial":"Senk f\u00e8y velen louvri an evantay alantou zetwal Ingenium tankou petal yon w\u00f2z, chak nan yon ankadreman ajan ak yon bijou nan pwent li. Peze l pou w konnen kote lekti a rive.","rscroll":"Yon woulo papye ant de silenn ajan, sele l make ak zetwal Ingenium, anl\u00e8 wou emay ak gwo wou a. Peze l pou w konnen kote lekti a rive."}},"es":{"gold":{"valves":"Cinco v\u00e1lvulas de vidrio, una por cada modelo guardado, que brillan lila sobre un chasis dorado. Pulsa una v\u00e1lvula para encenderla.","forks":"Dos diapasones dorados a una quinta sobre una caja de resonancia, uno por cada modelo unido. Pulsa un diapas\u00f3n, o el mazo.","drum":"El tambor dorado con el planetario de la br\u00fajula abierto en su asiento y el motor de Ingenium en su centro. Cada parte responde a una pulsaci\u00f3n.","hcradle":"Un anillo de horizonte en oro y esmalte violeta sobre cuatro medios meridianos, sobre una base redonda con la estrella de Ingenium grabada en su centro. El diamante flota encima.","starchart":"Una rueda de estrellas que gira en su anillo dorado, con las salas de la Gu\u00eda nombradas alrededor. Pulsa el nombre de una sala; arrastra para girar el cielo."},"silver":{"lens":"Una lente de cristal en un aro de plata sobre un brazo articulado, encima de un manuscrito abierto en un soporte de plata. P\u00falsala para saber en qu\u00e9 punto est\u00e1 la lectura.","lectern":"Un pie de plata torneado sobre tres patas en voluta, un libro abierto en su pupitre bajo una cresta con la estrella de Ingenium y una l\u00e1mpara de aceite a su lado. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura.","quill":"Un tintero de cristal tallado con tinta violeta en un soporte de plata con perlas, una pluma blanca dentro, una pluma de plata y una carta sellada al lado. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura.","cipher":"Un anillo fijo de may\u00fasculas grabadas, un anillo de esmalte con letras dentro y un \u00edndice de plata con su piedra, como en la rueda de Alberti de 1467. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura.","binding":"Un c\u00f3dice en una cubierta de plata con joyas: placas de esmalte, cabujones, la estrella de Ingenium en un medall\u00f3n y dos broches. P\u00falsala para saber en qu\u00e9 punto est\u00e1 la lectura.","rdial":"Cinco hojas de vitela en abanico alrededor de la estrella de Ingenium como los p\u00e9talos de una rosa, cada una en un marco de plata con una joya en la punta. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura.","rscroll":"Un rollo enrollado entre dos rodillos de plata, su sello con la estrella de Ingenium, sobre ruedas de esmalte y la gran rueda. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura."}},"pt":{"gold":{"valves":"Cinco v\u00e1lvulas de vidro, uma para cada modelo guardado, que brilham lil\u00e1s num chassi dourado. Toque numa v\u00e1lvula para acend\u00ea-la.","forks":"Dois diapas\u00f5es dourados a uma quinta numa caixa de resson\u00e2ncia, um para cada modelo unido. Toque num diapas\u00e3o, ou no martelo.","drum":"O tambor dourado com o planet\u00e1rio da b\u00fassola aberto no seu assento e o motor do Ingenium no centro. Cada parte responde a um toque.","hcradle":"Um anel de horizonte em ouro e esmalte violeta sobre quatro meios meridianos, sobre uma base redonda com a estrela do Ingenium gravada no centro. O diamante flutua acima.","starchart":"Uma roda de estrelas girando em seu anel dourado, com as salas do Guia nomeadas ao redor. Toque no nome de uma sala; arraste para girar o c\u00e9u."},"silver":{"lens":"Uma lente de cristal num aro de prata sobre um bra\u00e7o articulado, por cima de um manuscrito aberto num suporte de prata. Toque nela para saber em que ponto est\u00e1 a leitura.","lectern":"Um p\u00e9 de prata torneado sobre tr\u00eas p\u00e9s em voluta, um livro aberto na estante sob um bras\u00e3o com a estrela do Ingenium e uma lamparina de azeite ao lado. Toque nela para saber em que ponto est\u00e1 a leitura.","quill":"Um tinteiro de cristal lapidado com tinta violeta num suporte de prata com p\u00e9rolas, uma pena branca dentro, uma caneta de prata e uma carta selada ao lado. Toque nele para saber em que ponto est\u00e1 a leitura.","cipher":"Um anel fixo de mai\u00fasculas gravadas, um anel de esmalte com letras por dentro e um \u00edndice de prata com a sua pedra, como na roda de Alberti de 1467. Toque nele para saber em que ponto est\u00e1 a leitura.","binding":"Um c\u00f3dice numa capa de prata com joias: placas de esmalte, cabuch\u00f5es, a estrela do Ingenium num medalh\u00e3o e dois fechos. Toque nela para saber em que ponto est\u00e1 a leitura.","rdial":"Cinco folhas de velino em leque \u00e0 volta da estrela do Ingenium como as p\u00e9talas de uma rosa, cada uma numa moldura de prata com uma joia na ponta. Toque nele para saber em que ponto est\u00e1 a leitura.","rscroll":"Um rolo enrolado entre dois cilindros de prata, o seu selo com a estrela do Ingenium, sobre rodas de esmalte e a grande roda. Toque nele para saber em que ponto est\u00e1 a leitura."}},"it":{"gold":{"valves":"Cinque valvole di vetro, una per ogni modello tenuto, che brillano lilla su un telaio dorato. Premi una valvola per accenderla.","forks":"Due diapason dorati a una quinta su una cassa armonica, uno per ogni modello unito. Premi un diapason, o il martelletto.","drum":"Il tamburo dorato con il planetario della bussola aperto nella sua sede e il motore di Ingenium al centro. Ogni parte risponde a una pressione.","hcradle":"Un anello d\u2019orizzonte in oro e smalto viola su quattro mezzi meridiani, sopra una base rotonda con la stella di Ingenium incisa al centro. Il diamante fluttua sopra.","starchart":"Una ruota di stelle che gira nel suo anello dorato, con le sale della Guida nominate attorno. Premi il nome di una sala; trascina per girare il cielo."},"silver":{"lens":"Una lente di cristallo in una cornice d\u2019argento su un braccio snodato, sopra un manoscritto aperto su un supporto d\u2019argento. Premila per sapere a che punto \u00e8 la lettura.","lectern":"Un fusto d\u2019argento tornito su tre piedi a voluta, un libro aperto sul leggio sotto un cimiero con la stella di Ingenium e una lucerna a olio accanto. Premilo per sapere a che punto \u00e8 la lettura.","quill":"Un calamaio di cristallo molato con inchiostro viola in un supporto d\u2019argento perlinato, una penna d\u2019oca bianca dentro, una penna d\u2019argento e una lettera sigillata accanto. Premilo per sapere a che punto \u00e8 la lettura.","cipher":"Un anello fisso di maiuscole incise, un anello di smalto con lettere al suo interno e un indice d\u2019argento con la sua pietra, come nella ruota di Alberti del 1467. Premilo per sapere a che punto \u00e8 la lettura.","binding":"Un codice in una coperta d\u2019argento con gemme: placche di smalto, cabochon, la stella di Ingenium in un medaglione e due fermagli. Premila per sapere a che punto \u00e8 la lettura.","rdial":"Cinque fogli di pergamena a ventaglio attorno alla stella di Ingenium come i petali di una rosa, ciascuno in una cornice d\u2019argento con una gemma in punta. Premilo per sapere a che punto \u00e8 la lettura.","rscroll":"Un rotolo avvolto tra due rulli d\u2019argento, il suo sigillo con la stella di Ingenium, sopra ruote di smalto e la ruota grande. Premilo per sapere a che punto \u00e8 la lettura."}},"nl":{"gold":{"valves":"Vijf glazen buizen, \u00e9\u00e9n voor elk bewaard model, die lila gloeien op een verguld chassis. Druk op een buis om haar te laten gloeien.","forks":"Twee vergulde stemvorken een kwint uit elkaar op een klankkast, \u00e9\u00e9n voor elk samengevoegd model. Druk op een stemvork, of op de hamer.","drum":"De vergulde trommel met het planetarium van het kompas open in zijn zitting en de motor van Ingenium in het hart. Elk deel antwoordt op een druk.","hcradle":"Een horizonring in goud en violet email op vier halve meridianen, boven een ronde voet met de ster van Ingenium in het hart gegraveerd. De diamant zweeft erboven.","starchart":"Een sterrenschijf die draait in zijn vergulde ring, met de zalen van de Gids rondom genoemd. Druk op de naam van een zaal; sleep om de hemel te draaien."},"silver":{"lens":"Een kristallen lens in een zilveren rand aan een scharnierende arm, boven een open handschrift op een zilveren standaard. Druk erop om te zien hoe ver het lezen is.","lectern":"Een gedraaide zilveren standaard op drie krulpoten, een open boek op het pult onder een kam met de ster van Ingenium, een olielampje ernaast. Druk erop om te zien hoe ver het lezen is.","quill":"Een inktpot van geslepen kristal met violette inkt in een zilveren standaard met parelrand, een witte veer erin, een zilveren pen en een verzegelde brief ernaast. Druk erop om te zien hoe ver het lezen is.","cipher":"Een vaste ring van gegraveerde hoofdletters, een emaillen ring met letters erbinnen en een zilveren wijzer met zijn steen, zoals op het wiel van Alberti uit 1467. Druk erop om te zien hoe ver het lezen is.","binding":"Een codex in een zilveren band met edelstenen: emaillen platen, cabochons, de ster van Ingenium in een medaillon en twee sloten. Druk erop om te zien hoe ver het lezen is.","rdial":"Vijf bladen perkament als een waaier rond de ster van Ingenium, zoals de bloembladen van een roos, elk in een zilveren lijst met een steen aan de punt. Druk erop om te zien hoe ver het lezen is.","rscroll":"Een rol gewonden tussen twee zilveren rollen, het zegel met de ster van Ingenium, boven emaillen raderen en het grote rad. Druk erop om te zien hoe ver het lezen is."}},"de":{"gold":{"valves":"F\u00fcnf Glasr\u00f6hren, eine f\u00fcr jedes behaltene Modell, die auf einem vergoldeten Chassis lila gl\u00fchen. Dr\u00fcck eine R\u00f6hre, um sie gl\u00fchen zu lassen.","forks":"Zwei vergoldete Stimmgabeln eine Quinte auseinander auf einem Resonanzkasten, eine f\u00fcr jedes vereinte Modell. Dr\u00fcck eine Gabel, oder den Schl\u00e4gel.","drum":"Die vergoldete Trommel mit dem Planetarium des Kompasses offen in ihrem Sitz und dem Motor von Ingenium im Herzen. Jeder Teil antwortet auf einen Druck.","hcradle":"Ein Horizontring in Gold und violettem Email auf vier halben Meridianen, \u00fcber einem runden Sockel mit dem Stern von Ingenium in der Mitte graviert. Der Diamant schwebt dar\u00fcber.","starchart":"Eine Sternscheibe, die sich in ihrem Goldring dreht, die R\u00e4ume der Anleitung ringsum genannt. Dr\u00fcck den Namen eines Raums; zieh, um den Himmel zu drehen."},"silver":{"lens":"Eine Kristalllinse in einer silbernen Fassung an einem Gelenkarm, \u00fcber einer offenen Handschrift auf einem silbernen St\u00e4nder. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","lectern":"Ein gedrechselter silberner St\u00e4nder auf drei Volutenf\u00fc\u00dfen, ein offenes Buch auf seinem Pult unter einem Aufsatz mit dem Stern von Ingenium, eine \u00d6llampe daneben. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","quill":"Ein Tintenfass aus geschliffenem Kristall mit violetter Tinte in einem silbernen St\u00e4nder mit Perlrand, eine wei\u00dfe Feder darin, daneben ein silberner Stift und ein versiegelter Brief. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","cipher":"Ein fester Ring aus gravierten Gro\u00dfbuchstaben, darin ein Emailring mit Buchstaben und ein silberner Zeiger mit seinem Stein, wie auf Albertis Scheibe von 1467. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","binding":"Ein Kodex in einem silbernen Einband mit Edelsteinen: Emailplatten, Cabochons, der Stern von Ingenium in einem Medaillon und zwei Schlie\u00dfen. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","rdial":"F\u00fcnf Bl\u00e4tter Pergament f\u00e4cherf\u00f6rmig um den Stern von Ingenium wie die Bl\u00fctenbl\u00e4tter einer Rose, jedes in einem silbernen Rahmen mit einem Stein an der Spitze. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.","rscroll":"Eine Rolle zwischen zwei silbernen Walzen gewickelt, ihr Siegel mit dem Stern von Ingenium, \u00fcber Emailr\u00e4dern und dem gro\u00dfen Rad. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."}}};
  function tw(id) { var w = t(id), L = TM[lang()] || TM.en, m = metal(), alt = L && L[m] && L[m][id]; return alt ? [w[0], alt] : w; }
  function fadeIn(H) { if (!H || !H.stage || still()) return; H.stage.classList.remove("ihx-mt-in"); void H.stage.offsetWidth; H.stage.classList.add("ihx-mt-in"); }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function norm(a) { var l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }
  function pr(P, p) { var w = P[2][0] * p[0] + P[2][1] * p[1] + P[2][2] * p[2] + P[2][3];
    return [(P[0][0] * p[0] + P[0][1] * p[1] + P[0][2] * p[2] + P[0][3]) / w, (P[1][0] * p[0] + P[1][1] * p[1] + P[1][2] * p[2] + P[1][3]) / w, w]; }
  function planeH(P, c, u, v) { var H = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], i;
    for (i = 0; i < 3; i++) { H[i][0] = P[i][0] * u[0] + P[i][1] * u[1] + P[i][2] * u[2]; H[i][1] = P[i][0] * v[0] + P[i][1] * v[1] + P[i][2] * v[2]; H[i][2] = P[i][0] * c[0] + P[i][1] * c[1] + P[i][2] * c[2] + P[i][3]; } return H; }
  function mul3(a, b) { var r = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], i, j; for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) r[i][j] = a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]; return r; }
  function inv3(m) { var a = m[0][0], b = m[0][1], c = m[0][2], d = m[1][0], e = m[1][1], f = m[1][2], g = m[2][0], h = m[2][1], k = m[2][2];
    var A = e * k - f * h, B = -(d * k - f * g), Cc = d * h - e * g, det = a * A + b * B + c * Cc || 1e-12;
    return [[A / det, -(b * k - c * h) / det, (b * f - c * e) / det], [B / det, (a * k - c * g) / det, -(a * f - c * d) / det], [Cc / det, -(a * h - b * g) / det, (a * e - b * d) / det]]; }
  function ap3(m, x, y) { var w = m[2][0] * x + m[2][1] * y + m[2][2]; return [(m[0][0] * x + m[0][1] * y + m[0][2]) / w, (m[1][0] * x + m[1][1] * y + m[1][2]) / w]; }
  function T3(x, y) { return [[1, 0, x], [0, 1, y], [0, 0, 1]]; }
  function S3(k) { return [[k, 0, 0], [0, k, 0], [0, 0, 1]]; }
  var I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  function css(m) { var v = [m[0][0], m[1][0], 0, m[2][0], m[0][1], m[1][1], 0, m[2][1], 0, 0, 1, 0, m[0][2], m[1][2], 0, m[2][2]]; return "matrix3d(" + v.map(function (x) { return +x.toFixed(7); }).join(",") + ")"; }
  function basis(axis) { var a = norm(axis), t = Math.abs(a[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0], u = norm(cross(t, a)); return [u, cross(a, u)]; }
  /* the picture's own motion for a turn of a layer about its axis (anticlockwise seen from the axis's tip) */
  function spinM(Ly, P, ang) { if (!Ly.H) { var b = basis(Ly.axis); Ly.H = planeH(P, Ly.pivot, b[0], b[1]); Ly.Hi = inv3(Ly.H); }
    var c = Math.cos(ang), s = Math.sin(ang); return mul3(Ly.H, mul3([[c, -s, 0], [s, c, 0], [0, 0, 1]], Ly.Hi)); }
  function loadImg(src) { return new Promise(function (res) { var im = new Image(); im.decoding = "async"; im.onload = function () { res(im); }; im.onerror = function () { res(null); }; im.src = src; }); }
  /* a press map: every part of a layer in its own flat colour (its index in red), at half the picture's size */
  function idMap(im) { var c = D.createElement("canvas"); c.width = im.naturalWidth; c.height = im.naturalHeight; var g = c.getContext("2d"); g.imageSmoothingEnabled = false; g.drawImage(im, 0, 0);
    var d = g.getImageData(0, 0, c.width, c.height).data, w = c.width, h = c.height, out = new Uint8Array(w * h), i;
    for (i = 0; i < w * h; i++) out[i] = d[i * 4 + 3] > 127 ? d[i * 4] : 0;
    var info = {}; for (var y = 0; y < h; y += 2) for (var x = 0; x < w; x += 2) { var v = out[y * w + x]; if (!v) continue; var q = info[v] || (info[v] = { n: 0, sx: 0, sy: 0, x0: 1e9, y0: 1e9, x1: -1, y1: -1 });
      q.n++; q.sx += x; q.sy += y; if (x < q.x0) q.x0 = x; if (y < q.y0) q.y0 = y; if (x > q.x1) q.x1 = x; if (y > q.y1) q.y1 = y; }
    Object.keys(info).forEach(function (k) { var q = info[k]; q.cx = q.sx / q.n * 2; q.cy = q.sy / q.n * 2; q.r = Math.max(q.x1 - q.x0, q.y1 - q.y0); });   /* (in picture pixels) */
    return { w: w, h: h, at: function (x, y) { var X = Math.round(x / 2), Y = Math.round(y / 2); return X < 0 || Y < 0 || X >= w || Y >= h ? 0 : out[Y * w + X]; }, info: info }; }
  /* a layer drawn once at the size it is shown (with the browser's best smoothing), so that it stays sharp as it turns */
  function prep(im, k) { var dpr = Math.min(2.5, W.devicePixelRatio || 1), c = D.createElement("canvas"); c.width = Math.max(1, Math.ceil(im.naturalWidth * k * dpr)); c.height = Math.max(1, Math.ceil(im.naturalHeight * k * dpr));
    var g = c.getContext("2d"); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); c.style.width = (im.naturalWidth * k) + "px"; c.style.height = (im.naturalHeight * k) + "px"; return c; }
  var PERSP = 1400;
  function fit(H) { var A = H.A, bw = H.box.clientWidth || 300, bh = H.box.clientHeight || 300;
    /* 9.14: a fit made while the page is hidden (the look turned by Auto, or Day and Night changed, as the page was left) has only the
       300 points it falls back on; the instrument is then built again as soon as its box can be measured (size, below) */
    H.fitHidden = !(H.box.clientWidth > 0 && H.box.clientHeight > 0);
    if (A.exact) { var k0 = bh / A.size; H.k = k0; H.F = mul3(T3(bw / 2 - k0 * A.size / 2, 0), S3(k0)); H.Fi = inv3(H.F); H.cst = [bw / 2, bh / 2]; H.fitW = bw; H.fitH = bh; return; }   /* (Adamas's holders: the scene's own frame) */
    var b = A.box, w = b[2] - b[0], h = b[3] - b[1], k = Math.min(bw * 0.985 / w, bh * 0.985 / h);
    H.k = k; H.F = mul3(T3((bw - k * w) / 2 - k * b[0], (bh - k * h) / 2 - k * b[1]), S3(k)); H.Fi = inv3(H.F); H.cst = [bw / 2, bh / 2]; H.fitW = bw; H.fitH = bh; }
  function place(H, el, M, at, depth, extra) {
    /* element (its CSS size the crop's size times k) -> picture -> moved -> stage, with its depth apart and its size made good for the depth */
    var k = H.k, d = (depth || 0) * k, s = (PERSP - d) / PERSP, G = mul3(H.F, mul3(M || I3, mul3(T3(at[0], at[1]), S3(1 / k))));
    if (extra) G = mul3(extra, G);
    G = mul3(T3(H.cst[0], H.cst[1]), mul3(S3(s), mul3(T3(-H.cst[0], -H.cst[1]), G)));
    el.style.transform = (d ? "translateZ(" + d.toFixed(2) + "px) " : "") + css(G); }
  function sprite(cls) { var e = mk("div", "iil-glow " + (cls || "")); e.style.opacity = "0"; return e; }
  function partInfo(H, part) {
    var mm = /^cup(\d)$/.exec(part || "");   /* (the bookwheel: a book carried round the wheel, lit where it is now) */
    if (mm) for (var j = 0; j < H.L.length; j++) { var L2 = H.L[j]; if (!L2.upright || !L2.orbits) continue; var o = L2.orbits[+mm[1]]; if (!o) continue;
      var p = pr(H.A.P, orbPt(o)), p0 = pr(H.A.P, o.centre), b = o.box;
      return { Ly: { depth: L2.depth, M: null }, q: { cx: (b[0] + b[2]) / 2 + p[0] - p0[0], cy: (b[1] + b[3]) / 2 + p[1] - p0[1], r: Math.max(b[2] - b[0], b[3] - b[1]) / 2 } }; }
    for (var i = H.L.length - 1; i >= 0; i--) { var Ly = H.L[i]; if (!Ly.idm) continue; var q = Ly.idm.info[H.A.parts.indexOf(part) + 1]; if (q) return { Ly: Ly, q: q }; } return null; }
  function sayRoom2(ctx, i) { var n = roomNames(ctx.pg); ctx.say(t("room") + " " + (i + 1) + " \u00b7 " + (n[i] || "")); }
  function build(H) {
    var id = chosen(H.pg), nt = night(), mt = setNow(); if (H.inst && H.id === id && H.nt === nt && H.mt === mt) return;
    H.id = id; H.nt = nt; H.mt = mt; var A = lookOf(id, nt); H.A = A; H.ready = false; H.inst = null; var gen = (H.gen = (H.gen || 0) + 1);
    H.lampIm = H.lampEl = H.fxEl = null; H.lampOn = H.lampFlick = null;   /* (nothing of the instrument shown before: its lamps, its paint) */
    H.stage.textContent = ""; H.box.setAttribute("data-instrument", id); paintPicker(H);
    var ctx = { pg: H.pg, night: nt, say: function (s) { H.say.textContent = s || ""; H.box.classList.add("is-saying"); clearTimeout(H.sayT); H.sayT = setTimeout(function () { H.box.classList.remove("is-saying"); }, 4200); } };
    H.ctx = ctx; H.say.textContent = H.base(); if (PAGES[H.pg] && PAGES[H.pg].kind === "holder") holdTell(H, A); if (!A) return;
    var tilt = mk("div", "iil-tilt"); H.stage.appendChild(tilt); H.tiltEl = tilt; H.stage.style.perspective = PERSP + "px";
    var full = mk("img", "iil-full"); full.alt = ""; full.draggable = false; full.src = A.full; tilt.appendChild(full); H.fullEl = full;
    fit(H); full.style.width = (A.size * H.k) + "px"; full.style.height = (A.size * H.k) + "px"; full.style.transform = css(H.F) + " scale(" + (1 / H.k) + ")";
    full.style.transform = css(mul3(H.F, S3(1 / H.k)));
    var jobs = [];
    H.L = A.layers.map(function (Ly0) { var Ly = {}; for (var kk in Ly0) Ly[kk] = Ly0[kk]; Ly.ang = 0; Ly.pop = { x: 0, v: 0 }; Ly.depth = Ly.depth || 0;
      if (Ly.src) jobs.push(loadImg(Ly.src).then(function (im) { Ly.im = im; }));
      if (Ly.ids) jobs.push(loadImg(Ly.ids).then(function (im) { if (im) Ly.idm = idMap(im); }));
      if (Ly.srcs) jobs.push(Promise.all(Ly.srcs.map(loadImg)).then(function (ims) { Ly.ims = ims; }));
      if (Ly.orbits) Ly.orbits.forEach(function (o) { jobs.push(loadImg(o.src).then(function (im) { o.im = im; })); });
      return Ly; });
    if (A.lamps) jobs.push(loadImg(A.lamps.src).then(function (im) { H.lampIm = im; }));
    H.lay = {}; H.L.forEach(function (Ly) { H.lay[Ly.name] = Ly; });
    H.wob = { x: 0, v: 0 }; H.sink = { x: 0, v: 0 }; H.hov = null; H.tilt = { x: 0, y: 0, vx: 0, vy: 0, gx: 0, gy: 0 };
    Promise.all(jobs).then(function () { if (gen !== H.gen) return; mount(H); H.inst = (BEH[id] || BEH._)(H, ctx); H.ready = true; H.dirty = 3; wake(H); });
  }
  function mount(H) {
    var A = H.A, tilt = H.tiltEl, k = H.k; tilt.querySelectorAll(".iil-l,.iil-glow,.iil-fx,.iil-sheen").forEach(function (e) { e.remove(); });
    H.L.forEach(function (Ly) {
      if (Ly.im) { Ly.el = prep(Ly.im, k); Ly.el.className = "iil-l iil-" + Ly.name; tilt.appendChild(Ly.el); }
      if (Ly.ims) { Ly.els = Ly.ims.map(function (im, j) { var c = prep(im, k); c.className = "iil-l iil-" + Ly.name + " iil-sw" + j; tilt.appendChild(c); return c; }); Ly.state = Ly.on ? 0 : 0; Ly.fade = { x: 0, v: 0 }; }
      if (Ly.orbits) { Ly.fx = mk("canvas", "iil-fx"); tilt.appendChild(Ly.fx); Ly.orbits.forEach(function (o) { o.el = prep(o.im, k); o.el.className = "iil-l iil-planet"; tilt.appendChild(o.el); o.ang = 0; }); }
      if (Ly.kind === "marks") { var sp = H.lay.sphere; Ly.fx = mk("canvas", "iil-fx iil-marks"); tilt.appendChild(Ly.fx); Ly.ang = 0;
        if (sp && sp.src) { Ly.fx.style.webkitMaskImage = Ly.fx.style.maskImage = "url(" + sp.src + ")"; Ly.fx.style.webkitMaskSize = Ly.fx.style.maskSize = "100% 100%"; } }
    });
    if (H.lampIm) { H.lampEl = prep(H.lampIm, k); H.lampEl.className = "iil-l iil-lamp"; tilt.appendChild(H.lampEl); }
    if (A.fx || A.card || H.id === "forks" || H.id === "turret") { H.fxEl = mk("canvas", "iil-fx iil-paint"); tilt.appendChild(H.fxEl); }
    H.glowEl = sprite("iil-hover"); tilt.appendChild(H.glowEl); H.markEl = sprite("iil-mark"); tilt.appendChild(H.markEl);
    var sh = mk("div", "iil-sheen"); sh.style.webkitMaskImage = sh.style.maskImage = "url(" + A.full + ")"; sh.style.webkitMaskRepeat = sh.style.maskRepeat = "no-repeat";
    sh.style.webkitMaskSize = sh.style.maskSize = (A.size * k) + "px " + (A.size * k) + "px"; sh.style.webkitMaskPosition = sh.style.maskPosition = H.F[0][2] + "px " + H.F[1][2] + "px"; tilt.appendChild(sh); H.sheenEl = sh;
    H.fullEl.style.opacity = "0";
  }
  function size(H) { var r = H.box.getBoundingClientRect(), w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height));
    if (H.fitHidden && H.A && w > 2 && h > 2 && H.box.clientWidth > 0) { H.fitHidden = false; H.w = w; H.h = h; H.dirty = 2; H.inst = null; build(H); return; }
    if (H.w !== w || H.h !== h) { H.w = w; H.h = h; H.dirty = 2; if (H.A && H.fitW && (Math.abs(H.fitW - w) > 2 || Math.abs(H.fitH - h) > 2)) { fit(H); if (H.ready) mount(H); } } }
  /* the open room's light on the band: a soft lilac glow where its name is engraved */
  function bandH(H) { var b = H.A.band; if (!b) return null; if (!H.bH) { H.bH = planeH(H.A.P, b.centre, b.e1, b.e2); H.bHi = inv3(H.bH); } return H.bH; }
  function bandAngle(H, x, y) { if (!bandH(H)) return null; var q = ap3(H.bHi, x, y); return Math.atan2(q[1], q[0]) * 180 / Math.PI; }
  function bandRoom(H, x, y) { var b = H.A.band, a = bandAngle(H, x, y); if (a == null) return -1; var i = Math.round((a - b.first) / b.step); return ((i % b.n) + b.n) % b.n; }
  function bandPoint(H, i, r) { var b = H.A.band, a = (b.first + i * b.step) * Math.PI / 180; return ap3(bandH(H), (r || b.r) * Math.cos(a), (r || b.r) * Math.sin(a)); }
  function glowAt(H, el, x, y, r, op, depth) { var p = ap3(H.F, x, y), d = (depth || 0) * H.k, s = (PERSP - d) / PERSP, R = r * H.k;
    p = [H.cst[0] + (p[0] - H.cst[0]) * s, H.cst[1] + (p[1] - H.cst[1]) * s];
    el.style.width = el.style.height = (2 * R).toFixed(1) + "px"; el.style.transform = (d ? "translateZ(" + d.toFixed(2) + "px) " : "") + "translate(" + (p[0] - R).toFixed(1) + "px," + (p[1] - R).toFixed(1) + "px)"; el.style.opacity = op.toFixed(3); }
  function draw(H, t0, dt) {
    if (!H.A) return false; if (!H.ready || !H.inst) return true;
    var calm = still() || resting(), A = H.A, moving = H.inst.tick(t0, dt, calm) || false;
    var T0 = H.tilt; T0.vx += (40 * (T0.gx - T0.x) - 9 * T0.vx) * dt; T0.x += T0.vx * dt; T0.vy += (40 * (T0.gy - T0.y) - 9 * T0.vy) * dt; T0.y += T0.vy * dt;
    spring(H.wob, 0, dt, 32, 3.2); spring(H.sink, 0, dt, 90, 11);
    var ry = T0.x * 7 + (calm ? 0 : 1.6 * Math.sin(t0 * 0.35)) + H.wob.x * 2.2, rx = -T0.y * 5 + (calm ? 0 : 0.8 * Math.sin(t0 * 0.27 + 1)), sc = 1 - 0.018 * Math.max(0, H.sink.x);
    H.tiltEl.style.transform = "rotateX(" + rx.toFixed(3) + "deg) rotateY(" + ry.toFixed(3) + "deg) scale(" + sc.toFixed(4) + ")";
    if (H.sheenEl) H.sheenEl.style.backgroundPosition = (50 + ry * 6).toFixed(1) + "% " + (50 - rx * 6).toFixed(1) + "%";
    if (H.ptr && H.ptr.dirty) { H.ptr.dirty = false; var hh = hitAt(H, H.ptr), o = hh ? hh.part : null; if (o !== H.hov) { H.hov = o; H.stage.style.cursor = o ? "pointer" : "grab"; if (o && H.inst.hover) H.inst.hover(o, hh); } }
    var fidget = Math.abs(H.wob.v) > 0.01 || Math.abs(H.sink.v) > 0.01;
    H.L.forEach(function (Ly, i) {
      spring(Ly.pop, 0, dt, 120, 10); if (Math.abs(Ly.pop.v) > 0.01) fidget = true;
      var ex = null; if (Math.abs(Ly.pop.x) > 0.0005 && Ly.popAt) { var c = ap3(H.F, Ly.popAt[0], Ly.popAt[1]); ex = mul3(T3(c[0], c[1]), mul3(S3(1 + 0.05 * Ly.pop.x), T3(-c[0], -c[1]))); }
      if (Ly.kind === "spin") { Ly.M = spinM(Ly, A.P, Ly.ang); Ly.Mi = inv3(Ly.M); if (Ly.el) place(H, Ly.el, Ly.M, Ly.box, Ly.depth, ex); }
      else if (Ly.el) { if (Ly.lift) { Ly.M = T3(0, -Ly.lift); Ly.Mi = T3(0, Ly.lift); } else Ly.M = null; place(H, Ly.el, Ly.M || I3, Ly.box, Ly.depth, ex); }
      if (Ly.els) { spring(Ly.fade, Ly.state, dt, 160, 22); Ly.els.forEach(function (e, j) { place(H, e, I3, Ly.boxes[j], Ly.depth, ex); e.style.opacity = String(Math.max(0, Math.min(1, j ? Ly.fade.x : 1 - Ly.fade.x))); }); if (Math.abs(Ly.fade.v) > 0.01) fidget = true; }
      if (Ly.orbits) orbitDraw(H, Ly);
      if (Ly.kind === "marks") marksDraw(H, Ly);
    });
    if (H.lampEl) { place(H, H.lampEl, I3, A.lamps.box, 0.02, null); var li = H.lampOn == null ? roomOpen(H.pg) : H.lampOn;
      if (A.lamps.boxes) { var bq = A.lamps.boxes[li] || A.lamps.boxes[0], lb = A.lamps.box, k2 = H.k;   /* (a valve: its own box) */
        H.lampEl.style.clipPath = "inset(" + [(bq[1] - lb[1]) * k2, (lb[2] - bq[2]) * k2, (lb[3] - bq[3]) * k2, (bq[0] - lb[0]) * k2].map(function (v) { return Math.max(0, v).toFixed(1) + "px"; }).join(" ") + ")";
        H.lampEl.style.opacity = String(H.lampFlick == null ? 1 : H.lampFlick); }
      else { var lp = A.lamps.at[li] || A.lamps.at[0], lr = A.lamps.r * 1.6;
        H.lampEl.style.clipPath = "circle(" + (lr * H.k).toFixed(1) + "px at " + ((lp[0] - A.lamps.box[0]) * H.k).toFixed(1) + "px " + ((lp[1] - A.lamps.box[1]) * H.k).toFixed(1) + "px)"; } }
    if (H.fxEl && H.inst.paint) { var dpr2 = Math.min(2.5, W.devicePixelRatio || 1), fc = H.fxEl; if (fc.width !== Math.round(H.fitW * dpr2)) { fc.width = Math.round(H.fitW * dpr2); fc.height = Math.round(H.fitH * dpr2); fc.style.width = H.fitW + "px"; fc.style.height = H.fitH + "px"; }
      var gx = fc.getContext("2d"); gx.setTransform(dpr2, 0, 0, dpr2, 0, 0); gx.clearRect(0, 0, H.fitW, H.fitH); if (H.inst.paint(H, gx, t0, calm)) fidget = true; }
    /* the lilac light on what the pointer rests on */
    var hv = H.hov && H.inst.glows && H.inst.glows.test(H.hov) ? partInfo(H, H.hov) : null; H.glowS = H.glowS || { x: 0, v: 0 }; spring(H.glowS, hv ? 1 : 0, dt, 60, 12);
    if (hv) H.glowAt = hv; if (H.glowAt) { var q = H.glowAt.q, P0 = H.glowAt.Ly.M ? ap3(H.glowAt.Ly.M, q.cx, q.cy) : [q.cx, q.cy]; glowAt(H, H.glowEl, P0[0], P0[1], Math.max(14, q.r * 0.75), 0.75 * Math.max(0, H.glowS.x), H.glowAt.Ly.depth + 0.05); }
    if (Math.abs(H.glowS.v) > 0.01) fidget = true;
    /* the open room, lit on its band */
    if (A.band) { var ri = roomOpen(H.pg), bp = bandPoint(H, ri); H.markS = H.markS || { x: 0, v: 0 }; spring(H.markS, 1, dt, 30, 8); glowAt(H, H.markEl, bp[0], bp[1], 34, (H.nt ? 0.85 : 0.6) * H.markS.x * (calm ? 1 : 0.9 + 0.1 * Math.sin(t0 * 2.2)), 0.2); }
    var tilting = Math.abs(T0.vx) + Math.abs(T0.vy) > 0.001 || Math.abs(T0.gx - T0.x) + Math.abs(T0.gy - T0.y) > 0.001;
    return moving || tilting || fidget || !calm;
  }
  function orbPt(o) { var a = o.a0 + o.ang, e1 = o.e1 || [1, 0, 0], e2 = o.e2 || [0, 1, 0], ap = o.axis_point, ca = Math.cos(a) * o.r, sa = Math.sin(a) * o.r;
    return [ap[0] + ca * e1[0] + sa * e2[0], ap[1] + ca * e1[1] + sa * e2[1], ap[2] + ca * e1[2] + sa * e2[2]]; }
  function orbitDraw(H, Ly) {
    var A = H.A, P = A.P, fx = Ly.fx, bw = H.fitW, bh = H.fitH, dpr = Math.min(2.5, W.devicePixelRatio || 1);
    if (fx.width !== Math.round(bw * dpr)) { fx.width = Math.round(bw * dpr); fx.height = Math.round(bh * dpr); fx.style.width = bw + "px"; fx.style.height = bh + "px"; }
    var g = fx.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, bw, bh); var sunW = pr(P, [0, 0, 1.3])[2];
    Ly.orbits.forEach(function (o) { var c = orbPt(o), p = pr(P, c), p0 = pr(P, o.centre), q0 = pr(P, o.axis_point);
      if (Ly.upright) { place(H, o.el, T3(p[0] - p0[0], p[1] - p0[1]), o.box, Ly.depth + 0.4, null); return; }   /* (the bookwheel's books: before the wheel, as rendered) */
      var s0 = ap3(H.F, q0[0], q0[1]), s1 = ap3(H.F, p[0], p[1]), gr = g.createLinearGradient(s0[0], s0[1], s1[0], s1[1]);
      gr.addColorStop(0, mc(H.nt ? "rgba(150,146,170,.9)" : "rgba(236,234,244,.95)", H)); gr.addColorStop(1, mc(H.nt ? "rgba(96,92,114,.9)" : "rgba(176,172,190,.95)", H));
      g.strokeStyle = gr; g.lineWidth = Math.max(1, 0.014 * 380 * H.k * 1.0); g.lineCap = "round"; g.beginPath(); g.moveTo(s0[0], s0[1]); g.lineTo(s1[0], s1[1]); g.stroke();
      place(H, o.el, T3(p[0] - p0[0], p[1] - p0[1]), o.box, 0.3, null); o.el.style.zIndex = p[2] < sunW ? "6" : "3"; });
  }
  function marksDraw(H, Ly) {
    var A = H.A, P = A.P, sp = H.lay.sphere, fx = Ly.fx, k = H.k, b = sp.box, w = (b[2] - b[0]), h = (b[3] - b[1]), dpr = Math.min(2.5, W.devicePixelRatio || 1);
    if (fx.width !== Math.round(w * k * dpr)) { fx.width = Math.round(w * k * dpr); fx.height = Math.round(h * k * dpr); fx.style.width = (w * k) + "px"; fx.style.height = (h * k) + "px"; }
    place(H, fx, I3, b, sp.depth, null);
    var g = fx.getContext("2d"); g.setTransform(dpr * k, 0, 0, dpr * k, -b[0] * dpr * k, -b[1] * dpr * k); g.clearRect(b[0], b[1], w, h);
    var ce = Ly.centre, a = Ly.ang, ca = Math.cos(a), sa = Math.sin(a), cw = pr(P, ce)[2];
    function rot(p) { var x = p[0] - ce[0], y = p[1] - ce[1]; return [ce[0] + x * ca - y * sa, ce[1] + x * sa + y * ca, p[2]]; }
    function face(p) { var R = Math.hypot(p[0] - ce[0], p[1] - ce[1], p[2] - ce[2]) || 1, f = pr(P, p)[2]; return (cw - f) / R; }   /* >0: on the near side */
    g.lineCap = "round"; g.lineJoin = "round";
    Ly.lines.forEach(function (L0) { var pts = L0.map(rot); for (var i = 0; i + 1 < pts.length; i++) { var f = Math.min(face(pts[i]), face(pts[i + 1])); if (f <= 0.02) continue; var p1 = pr(P, pts[i]), p2 = pr(P, pts[i + 1]);
      g.globalAlpha = Math.min(1, f / 0.25); g.strokeStyle = mc(H.nt ? "rgba(178,172,200,1)" : "rgba(244,243,250,1)", H); g.lineWidth = 2.2; g.beginPath(); g.moveTo(p1[0], p1[1]); g.lineTo(p2[0], p2[1]); g.stroke(); } });
    Ly.stars.forEach(function (s) { var p = rot(s), f = face(p); if (f <= 0.02) return; var q = pr(P, p), r = Math.max(1.4, s[3] * 380 * 1.1); g.globalAlpha = Math.min(1, f / 0.25);
      var gr = g.createRadialGradient(q[0] - r * 0.3, q[1] - r * 0.3, 0, q[0], q[1], r * (H.nt && s[4] ? 2.4 : 1));
      if (H.nt && s[4]) { gr.addColorStop(0, "rgba(246,240,255,1)"); gr.addColorStop(0.35, "rgba(200,176,255,.9)"); gr.addColorStop(1, "rgba(150,110,255,0)"); }
      else { gr.addColorStop(0, mc("rgba(255,255,255,1)", H)); gr.addColorStop(0.6, mc(H.nt ? "rgba(150,146,170,1)" : "rgba(214,211,226,1)", H)); gr.addColorStop(1, mc(H.nt ? "rgba(70,66,86,.9)" : "rgba(128,124,146,.95)", H)); }
      g.fillStyle = gr; g.beginPath(); g.arc(q[0], q[1], r * (H.nt && s[4] ? 2.4 : 1), 0, 6.2832); g.fill(); });
    g.globalAlpha = 1;
  }
  function hitAt(H, e) {
    if (!H.A || !H.ready) return null; var r = H.stage.getBoundingClientRect(), p = ap3(H.Fi, e.clientX - r.left, e.clientY - r.top);
    for (var i = H.L.length - 1; i >= 0; i--) { var Ly = H.L[i]; if (Ly.orbits) { for (var j = 0; j < Ly.orbits.length; j++) { var o = Ly.orbits[j], c = pr(H.A.P, orbPt(o)), c0 = pr(H.A.P, o.centre), dx = c[0] - c0[0], dy = c[1] - c0[1];
          if (Ly.upright) { var bx = o.box; if (p[0] >= bx[0] + dx && p[0] <= bx[2] + dx && p[1] >= bx[1] + dy && p[1] <= bx[3] + dy) return { part: "cup" + o.i, layer: Ly.name, x: p[0], y: p[1] }; continue; }
          if (Math.hypot(p[0] - c[0], p[1] - c[1]) < Math.max(18, (o.box[2] - o.box[0]) * 0.6)) return { part: "pl" + o.i, layer: Ly.name, x: p[0], y: p[1] }; } continue; }
      if (!Ly.idm) continue; var q = Ly.M ? ap3(Ly.Mi, p[0], p[1]) : p, v = Ly.idm.at(q[0], q[1]); if (v) return { part: H.A.parts[v - 1], layer: Ly.name, x: p[0], y: p[1], rx: q[0], ry: q[1] }; }
    return null;
  }
  function px2st(H, p) { return ap3(H.F, p[0], p[1]); }
  function pop(H, h) { var Ly = h && H.lay[h.layer]; if (Ly) { Ly.popAt = [h.x, h.y]; Ly.pop.v += 9; } H.sink.v += 6; }


  /* ---------- the cartridge balls of the old turret (her words, 27 December 2026: "I want to see the little cartridge balls added to it from
     the old turret"): in each cup that holds a model, a ball of glass in the model's colour, painted as modules/r304.js painted them (the
     turret she approved on 15 November): the colour lit from within where the light leaves it, a caustic beside, the rim shaded and a
     point of light on the glass. The ball turns with the drum. Under the pointer it drifts a little in its cup; pressed, it rocks and
     settles ("I don't want the swirly motion, I just want the balls to move around a bit"). A cup without a model keeps its lens. ---------- */
  var TAU2 = Math.PI * 2;
  function hexc(c) { c = String(c || "#6a3fb5").replace("#", ""); if (c.length === 3) c = c.split("").map(function (x) { return x + x; }).join(""); var n = parseInt(c, 16); if (!isFinite(n)) n = 0x6a3fb5; return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
  function mixc(a, b, k) { return [Math.round(a[0] + (b[0] - a[0]) * k), Math.round(a[1] + (b[1] - a[1]) * k), Math.round(a[2] + (b[2] - a[2]) * k)]; }
  function rgbc(c, a) { return "rgba(" + c[0] + "," + c[1] + "," + c[2] + "," + a + ")"; }
  function chosenFull() { var a = null; try { a = W.IngModelsTurret && typeof W.IngModelsTurret.chosen === "function" ? W.IngModelsTurret.chosen() : null; } catch (e) {} return a || []; }
  function ballPaint(g, cx, cy, Rg, col, nt, ro) {
    var C = hexc(col), L = mixc(C, [255, 255, 255], 0.45), Dk = mixc(C, [0, 0, 0], 0.62), R = Rg / 0.64, ox = cx + ro.x * Rg * 0.26, oy = cy + ro.y * Rg * 0.26;
    /* its shadow in the cup */
    var sh = g.createRadialGradient(cx + Rg * 0.1, cy + Rg * 0.16, Rg * 0.55, cx + Rg * 0.1, cy + Rg * 0.16, Rg * 1.16);
    sh.addColorStop(0, "rgba(22,10,44," + (nt ? 0.55 : 0.34) + ")"); sh.addColorStop(1, "rgba(22,10,44,0)"); g.fillStyle = sh; g.beginPath(); g.arc(cx + Rg * 0.1, cy + Rg * 0.16, Rg * 1.16, 0, TAU2); g.fill();
    /* the body, which rolls inside its round window */
    g.save(); g.beginPath(); g.arc(cx, cy, Rg, 0, TAU2); g.clip();
    var gl = g.createRadialGradient(ox + R * 0.1, oy + R * 0.12, R * 0.04, ox, oy, Rg * 1.32); gl.addColorStop(0, rgbc(L, 1)); gl.addColorStop(0.45 / 1.32, rgbc(C, 1)); gl.addColorStop(1 / 1.32, rgbc(Dk, 1)); gl.addColorStop(1, rgbc(Dk, 1));
    g.fillStyle = gl; g.fillRect(cx - Rg * 1.4, cy - Rg * 1.4, Rg * 2.8, Rg * 2.8);
    var cau = g.createRadialGradient(ox + R * 0.26, oy + R * 0.3, 0, ox + R * 0.26, oy + R * 0.3, R * 0.34); cau.addColorStop(0, rgbc(mixc(C, [255, 255, 255], 0.7), 0.55)); cau.addColorStop(1, rgbc(C, 0));
    g.fillStyle = cau; g.fillRect(cx - Rg * 1.4, cy - Rg * 1.4, Rg * 2.8, Rg * 2.8);
    /* its edge, shaded where the light leaves the glass */
    var vg = g.createRadialGradient(cx, cy, Rg * 0.66, cx, cy, Rg); vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(0,0,0," + (nt ? 0.5 : 0.38) + ")"); g.fillStyle = vg; g.fillRect(cx - Rg, cy - Rg, 2 * Rg, 2 * Rg);
    g.restore();
    g.strokeStyle = rgbc(Dk, 0.9); g.lineWidth = Math.max(1, R * 0.02); g.beginPath(); g.arc(cx, cy, Rg, 0, TAU2); g.stroke();
    /* the point of light, which stays where the light puts it */
    var hx = cx - Rg * 0.4, hy = cy - Rg * 0.42, hr = Rg * 0.5, hl = g.createRadialGradient(hx, hy, 0, hx, hy, hr);
    hl.addColorStop(0, "rgba(255,255,255," + (nt ? 0.7 : 0.86) + ")"); hl.addColorStop(0.3, "rgba(255,255,255," + (nt ? 0.3 : 0.4) + ")"); hl.addColorStop(0.62, "rgba(255,255,255,0.07)"); hl.addColorStop(1, "rgba(255,255,255,0)");
    g.save(); g.translate(hx, hy); g.rotate(-0.7); g.scale(1, 0.55); g.translate(-hx, -hy); g.fillStyle = hl; g.beginPath(); g.arc(hx, hy, hr, 0, TAU2); g.fill(); g.restore();
    g.fillStyle = "rgba(255,255,255," + (nt ? 0.85 : 0.96) + ")"; g.beginPath(); g.arc(cx - Rg * 0.47, cy - Rg * 0.44, Math.max(1.2, Rg * 0.075), 0, TAU2); g.fill();
  }
  function ballsAt(H, d) {   /* each cup's centre on the stage now, and the ball's radius there, for the depth d the balls stand at */
    var out = [], sc = (PERSP - d) / PERSP; for (var i = 0; i < 5; i++) { var info = partInfo(H, "cup" + i); if (!info) { out.push(null); continue; }
      var q = info.q, Ly = info.Ly, P0 = Ly.M ? ap3(Ly.M, q.cx, q.cy) : [q.cx, q.cy], s = ap3(H.F, P0[0], P0[1]);
      /* the cup's part is found at its lens, deep in the bowl; seen a little from above, the bowl's rim stands lower and a little to the right of it,
         so the ball is set where its rim's centre is (on the screen: it holds as the drum turns) */
      var rb = q.r * H.k * sc * BALL_K; out.push({ x: H.cst[0] + (s[0] - H.cst[0]) * sc + rb * 0.06, y: H.cst[1] + (s[1] - H.cst[1]) * sc + rb * 0.15, r: rb }); }
    return out; }
  var BALL_K = 0.47;   /* her choice of two sizes (B, 27 December 2026): the ball fills its cup's bowl, the rim whole round it, as the old holders held theirs */
  /* ---------- what each instrument does ---------- */
  function rot0() { return { x: 0, v: 0, goal: 0, free: false }; }
  function turnSpring(r, dt, k, c) { if (r.free) { r.v *= Math.exp(-dt * 1.3); r.x += r.v * dt; if (Math.abs(r.v) < 0.08) { r.free = false; r.goal = r.x; } return true; } spring(r, r.goal, dt, k || 16, c || 6); return Math.abs(r.v) > 0.002 || Math.abs(r.goal - r.x) > 0.0008; }
  function nearest(cur, want, period) { return want + Math.round((cur - want) / period) * period; }
  var DEG = Math.PI / 180, BEH = {};
  BEH._ = function () { return { tick: function () { return false; }, glows: /^$/ }; };
  /* Lector (9.11): each design a picture in one layer; a press sounds, sways it and says the step the reading is at */
  function lectorBeh(H, ctx) { return { glows: /^(lens|book|arm|lamp|crest|quill|well|letter|outer|inner|heart|medallion|clasps|title|leaves|studs|scroll|seal|wheels)$/,
      tick: function () { return false; },
      press: function (o) { snd(); H.wob.v += 4; var s = lectorNow(); if (s) ctx.say(s); } }; }
  ["lens", "lectern", "quill", "cipher", "binding", "rdial", "rscroll"].forEach(function (k) { BEH[k] = lectorBeh; });
  BEH.turret = function (H, ctx) {
    var dr = H.lay.drum, r = rot0(), st = 72 * DEG;
    var roll = [0, 1, 2, 3, 4].map(function () { return { x: 0, y: 0, vx: 0, vy: 0, on: 0, ph: Math.random() * 6.28 }; });
    return { glows: /^(cup\d|heart)$/,
      tick: function (t, dt, calm) { var m = turnSpring(r, dt, 18, 6.5); dr.ang = r.x + (calm ? 0 : 0.012 * Math.sin(t * 0.6));
        var hm = /^cup(\d)$/.exec(H.hov || ""), hovI = hm ? +hm[1] : -1, mv = false; roll.forEach(function (b, i) { b.on += ((i === hovI ? 1 : 0) - b.on) * Math.min(1, dt * 3); b.ph += dt * 1.6;
          var gx = b.on * 0.55 * Math.cos(b.ph), gy = b.on * 0.55 * Math.sin(b.ph * 0.83); b.vx += (30 * (gx - b.x) - 5 * b.vx) * dt; b.vy += (30 * (gy - b.y) - 5 * b.vy) * dt; b.x += b.vx * dt; b.y += b.vy * dt;
          if (b.on > 0.01 || Math.abs(b.vx) + Math.abs(b.vy) > 0.01 || Math.abs(b.x) + Math.abs(b.y) > 0.01) mv = true; });
        return m || mv; },
      paint: function (H, g) { var ms = chosenFull(), dd = (dr && dr.depth || 0) * H.k + 0.6, at = ballsAt(H, dd);
        /* the balls stand just before the drum (the layers stand apart in depth, nearer before farther), so its cups do not hide them */
        var tz = "translateZ(" + dd.toFixed(2) + "px)"; if (H.fxEl.style.transform !== tz) H.fxEl.style.transform = tz;
        for (var i = 0; i < 5; i++) { if (ms[i] && at[i]) ballPaint(g, at[i].x, at[i].y, at[i].r, ms[i].color, H.nt, roll[i]); } return false; },
      hover: function (o) { if (/^cup/.test(o)) r.v += 0.25; },
      press: function (o) { snd(); if (/^cup/.test(o)) { var i = +o.slice(3); var b = roll[i]; if (b) { b.vx += (Math.random() < 0.5 ? -1 : 1) * 5; b.vy += 3.5; } r.free = false; r.goal = nearest(r.x, -i * st, 2 * Math.PI); var ms = models(); ctx.say(ms[i] ? t("model") + ": " + ms[i] : t("none")); return; }
        if (o === "heart") { r.free = true; r.v += (Math.random() < 0.5 ? -1 : 1) * 9; return; } r.free = false; r.goal = nearest(r.x, r.x - st, st); },
      drag: function (dx) { r.free = true; r.v -= dx * 26; } };
  };
  BEH.movement = function (H, ctx) {
    var big = H.lay.big, L = H.lay.left, R = H.lay.right, a = 0, w = 0, kick = 0, nud = { x: 0, v: 0 }, ratio = 30 / 16;
    return { glows: /^(left|right|big)$/,
      tick: function (t, dt, calm) { w += ((calm ? 0 : 0.16) - w) * Math.min(1, dt * 0.8); kick *= Math.exp(-dt * 1.1); a += (w + kick) * dt; spring(nud, 0, dt, 40, 5);
        big.ang = a + nud.x * 0.05; L.ang = -(a + nud.x * 0.05) * ratio; R.ang = -(a + nud.x * 0.05) * ratio; return Math.abs(kick) > 0.01 || Math.abs(nud.v) > 0.01 || !calm; },
      hover: function () { nud.v += 0.8; },
      press: function (o) { snd(); var ps = blendParts(); if (o === "left" || o === "right") { var i = o === "left" ? 0 : 1; nud.v += 6; kick += 1.6; ctx.say(ps[i] ? t("model") + ": " + ps[i] : t("pick")); return; }
        if (o === "big") { kick += 5; ctx.say(ps.length ? ps.join(" \u00b7 ") : t("pick")); return; } nud.v += 3; },
      drag: function (dx) { kick += dx * 14; } };
  };
  function roomsBand(H, ctx, o) {   /* the rooms named round a band: a press on a name opens its room; the turning part turns to it */
    var r = rot0(), cur = -1, layer = o.layer ? H.lay[o.layer] : null, b = H.A.band;
    var api = { glows: o.glows || /^$/,
      tick: function (t, dt, calm) { var i = roomOpen(ctx.pg); if (i !== cur) { cur = i; if (layer && o.turnTo) { r.free = false; r.goal = nearest(r.x, -i * b.step * DEG * o.turnTo, 2 * Math.PI); } }
        var m = turnSpring(r, dt, 12, 5); if (layer) layer.ang = r.x + (calm ? 0 : (o.idle || 0) * t); var m2 = o.tick ? o.tick(t, dt, calm) : false; return m || m2 || !calm; },
      hover: function (p) { if (o.hover) o.hover(p); },
      press: function (p, h) { snd(); if (p === "band" && h) { var i = bandRoom(H, h.x, h.y); if (i >= 0) { openRoom(ctx.pg, i); sayRoom2(ctx, i); } return; } if (o.press && o.press(p, h)) return; if (layer) { r.free = true; r.v += 1.5; } },
      drag: function (dx) { if (layer) { r.free = true; r.v -= dx * 8; } } };
    return api;
  }
  BEH.starchart = function (H, ctx) { return roomsBand(H, ctx, { layer: "wheel", turnTo: 1, idle: 0.004, glows: /^(pole)$/, press: function (p) { if (p === "pole") { H.wob.v += 4; return true; } return false; } }); };
  BEH.watch = function (H, ctx) {
    var g1 = H.lay.g1, g2 = H.lay.g2, g3 = H.lay.g3, bal = H.lay.bal, a = 0, kick = 0, amp = { x: 0.5, v: 0 }, ph = 0;
    return roomsBand(H, ctx, { glows: /^(g1|g2|g3|bal)$/,
      tick: function (t, dt, calm) { var s = calm ? 0 : 1; kick *= Math.exp(-dt * 1.2); a += (0.22 * s + kick) * dt; g1.ang = a; g2.ang = -a * 1.6; g3.ang = a * 2.1;
        ph += dt * 2 * Math.PI / 1.1 * (s || (Math.abs(amp.x - 0.5) > 0.02 ? 1 : 0)); spring(amp, 0.5, dt, 1.4, 1.1); bal.ang = s ? amp.x * Math.sin(ph) : 0; return Math.abs(kick) > 0.01; },
      press: function (p) { if (p === "bal") { amp.v += 3; return true; } if (/^g\d$/.test(p)) { kick += 3.5; return true; } if (p === "bridge") { H.wob.v += 3; return true; } return false; } });
  };
  BEH.dial = function (H, ctx) {
    var lev = { x: 0, v: 0 }, lv = H.lay.lever, face = H.lay.face, clicks = 0;
    var api = roomsBand(H, ctx, { layer: "face", turnTo: 1, glows: /^(knob|lever)$/,
      tick: function (t, dt) { spring(lev, 0, dt, 40, 5); lv.ang = lev.x * 0.35; return Math.abs(lev.v) > 0.01; },
      press: function (p) { if (p === "lever") { lev.v += 7; return true; } if (p === "knob") { clicks++; face.ang += 3.6 * DEG; return false; } return false; } });
    return api;
  };
  BEH.gyro = function (H, ctx) {
    var outer = H.lay.outer, rotor = H.lay.rotor, r = rot0(), w = 1.2, ra = 0, cur = -1;   /* (her star turns on the rotor's face: a calm spin at rest) */
    function aim(i) { r.free = false; r.goal = nearest(r.x, i * 45 * DEG, 2 * Math.PI); }
    return { glows: /^(s\d|rotor)$/,
      tick: function (t, dt, calm) { var i = roomOpen(ctx.pg); if (i !== cur) { cur = i; aim(i); } w += ((calm ? 0 : 1.2) - w) * Math.min(1, dt * 0.3); ra += w * dt; rotor.ang = ra; var m = turnSpring(r, dt, 12, 4.5); outer.ang = r.x; return m || w > 0.01; },
      hover: function (o) { if (o === "rotor") w += 0.8; },
      press: function (o) { snd(); if (/^s\d$/.test(o)) { var i = +o.slice(1); openRoom(ctx.pg, i); aim(i); sayRoom2(ctx, i); return; } if (o === "rotor") { w += 10; return; } if (o === "outer") { r.free = true; r.v += 3; return; } H.wob.v += 3; },
      drag: function (dx) { r.free = true; r.v += dx * 8; } };
  };
  BEH.panel = function (H, ctx) {
    var sel = H.lay.sel, k0 = H.lay.kb0, k1 = H.lay.kb1, nd = H.lay.needle, tg = [H.lay.tg0, H.lay.tg1, H.lay.tg2], r = rot0(), ned = { x: 0, v: 0 }, cur = -1;
    function selAng(i) { return ((200 - i * (220 / 7)) - 90) * DEG; }
    return { glows: /^(lamp\d|sel|kb0|kb1|tg\d|meter)$/,
      tick: function (t, dt, calm) { var i = roomOpen(ctx.pg); if (i !== cur) { if (cur >= 0) ned.v += 3; cur = i; r.free = false; r.goal = nearest(r.x, selAng(i), 2 * Math.PI); }
        var m = turnSpring(r, dt, 14, 5); sel.ang = r.x; spring(ned, calm ? 0 : 0.12 * Math.sin(t * 1.7), dt, 16, 3); nd.ang = ned.x; return m || Math.abs(ned.v) > 0.01 || !calm; },
      hover: function (o) { if (o === "meter") ned.v += 1; },
      press: function (o) { snd(); var m = /^lamp(\d)$/.exec(o); if (m) { var i = +m[1]; openRoom(ctx.pg, i); sayRoom2(ctx, i); return; }
        if (o === "sel") { var n = roomNames(ctx.pg).length || 8, to = (cur + 1) % n; openRoom(ctx.pg, to); sayRoom2(ctx, to); return; }
        if (o === "kb0") { k0.ang -= 30 * DEG; ned.v += 2; return; } if (o === "kb1") { k1.ang -= 30 * DEG; ned.v += 2; return; }
        var q = /^tg(\d)$/.exec(o); if (q) { var L0 = tg[+q[1]]; L0.state = L0.state ? 0 : 1; ned.v += 4; return; } ned.v += 5; },
      drag: function (dx) { r.free = true; r.v -= dx * 6; } };
  };
  BEH.orrery = function (H, ctx) {
    var Ly = H.lay.planets, burst = 0, cur = -1;
    return { glows: /^(pl\d|sun)$/,
      tick: function (t, dt, calm) { burst *= Math.exp(-dt * 1.2); Ly.orbits.forEach(function (o) { o.ang += ((calm ? 0 : 0.32 / Math.pow(0.38 + o.i * 0.15, 1.5)) + burst) * dt * 0.5; }); return Math.abs(burst) > 0.01 || !calm; },
      press: function (o) { snd(); var m = /^pl(\d)$/.exec(o); if (m) { var i = +m[1]; openRoom(ctx.pg, i); sayRoom2(ctx, i); burst += 0.6; return; } if (o === "sun") { burst += 3; return; } H.wob.v += 3; },
      drag: function (dx) { burst += dx * 10; } };
  };
  BEH.book = function (H, ctx) {
    var words = H.lay.words;
    return { glows: /^(right|left|clasp|ribbon)$/,
      tick: function () { return false; },
      press: function (o, h) { snd(); var n = roomNames(ctx.pg).length || 6, cur = roomOpen(ctx.pg);
        if (o === "right") { var to = Math.min(n - 1, cur + 1); openRoom(ctx.pg, to); sayRoom2(ctx, to); if (words) { words.popAt = [h.x, h.y]; words.pop.v += 6; } return; }
        if (o === "left") { var bk = Math.max(0, cur - 1); openRoom(ctx.pg, bk); sayRoom2(ctx, bk); return; } H.wob.v += 3; },
      drag: function (dx) { var n = roomNames(ctx.pg).length || 6, cur = roomOpen(ctx.pg); if (Math.abs(dx) > 0.05) { var to = Math.max(0, Math.min(n - 1, cur + (dx < 0 ? 1 : -1))); if (to !== cur) { openRoom(ctx.pg, to); sayRoom2(ctx, to); } } } };
  };
  /* ---------- Mentes's new options (27 December 2026): five places, one for each model kept ---------- */
  function sayModel(ctx, i) { var ms = models(); ctx.say(ms[i] ? t("model") + ": " + ms[i] : t("none")); }
  BEH.cloches = function (H, ctx) {   /* crystal minds under glass: a press lifts a bell, and the mind beneath it is named */
    var bells = [0, 1, 2, 3, 4].map(function (i) { return H.lay["bell" + i]; }), lift = bells.map(function () { return { x: 0, v: 0 }; }), hold = [0, 0, 0, 0, 0];
    return { glows: /^(cup\d|heart)$/,
      tick: function (t, dt, calm) { var m = false; bells.forEach(function (b, i) { hold[i] = Math.max(0, hold[i] - dt); spring(lift[i], hold[i] > 0 ? 1 : 0, dt, 24, 6.5); if (b) b.lift = Math.max(0, lift[i].x) * 60; if (Math.abs(lift[i].v) > 0.01 || hold[i] > 0) m = true; }); return m; },
      hover: function (o) { var mm = /^cup(\d)$/.exec(o); if (mm) lift[+mm[1]].v += 0.7; },
      press: function (o) { snd(); var mm = /^cup(\d)$/.exec(o); if (mm) { var i = +mm[1]; hold[i] = 1.3; sayModel(ctx, i); return; } if (o === "heart") { hold = [0.5, 0.7, 0.9, 1.1, 1.3]; return; } H.wob.v += 3; } };
  };
  BEH.bookwheel = function (H, ctx) {   /* the bookwheel: it turns a book to the top when pressed; its books stay level as it turns */
    var wh = H.lay.wheel, bk = H.lay.books, r = rot0(), st = 72 * DEG;
    return { glows: /^(cup\d|heart)$/,
      tick: function (t, dt, calm) { if (!calm && !r.free && Math.abs(r.goal - r.x) < 0.001) r.goal += dt * 0.025; var m = turnSpring(r, dt, 10, 5); if (wh) wh.ang = r.x; if (bk) bk.orbits.forEach(function (o) { o.ang = r.x; }); return m || !calm; },
      hover: function (o) { if (/^cup/.test(o)) r.v += 0.12; },
      press: function (o) { snd(); var mm = /^cup(\d)$/.exec(o); if (mm) { var i = +mm[1]; r.free = false; r.goal = nearest(r.x, -i * st, 2 * Math.PI); sayModel(ctx, i); return; }
        if (o === "heart") { r.free = true; r.v += 5; return; } r.free = true; r.v += 1.2; },
      drag: function (dx) { r.free = true; r.v -= dx * 9; } };
  };
  BEH.valves = function (H, ctx) {   /* the valves: the one pressed (or under the pointer) glows; the meter's needle answers */
    var nd = H.lay.needle, ned = { x: 0, v: 0 }; H.lampOn = 0;
    return { glows: /^(cup\d|meter|lamp)$/,
      tick: function (t, dt, calm) { spring(ned, calm ? 0 : 0.07 * Math.sin(t * 1.3), dt, 18, 3); if (nd) nd.ang = ned.x; H.lampFlick = calm ? 1 : 0.9 + 0.1 * Math.sin(t * 6.1 + Math.sin(t * 2.3) * 2); return !calm || Math.abs(ned.v) > 0.01; },
      hover: function (o) { var mm = /^cup(\d)$/.exec(o); if (mm) H.lampOn = +mm[1]; },
      press: function (o) { snd(); var mm = /^cup(\d)$/.exec(o); if (mm) { var i = +mm[1]; H.lampOn = i; ned.v += 4; sayModel(ctx, i); return; } if (o === "meter") { ned.v += 6; return; } H.wob.v += 3; } };
  };
  /* ---------- Concordia's new options: one place for each model joined, and their joining ---------- */
  function sayPart(ctx, i) { var ps = blendParts(); ctx.say(ps[i] ? t("model") + ": " + ps[i] : t("pick")); }
  function sayBlend(ctx) { var ps = blendParts(); ctx.say(ps.length ? ps.join(" \u00b7 ") : t("pick")); }
  BEH.alembic = function (H, ctx) {   /* the alembic: bubbles rise in each flask, and drops fall from the still into the blend */
    var fx = H.A.fx || { bubbles: [] }, bub = [], drops = [], rings = [], boil = [1, 1, 0.5], dripT = 1.2, seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }
    return { glows: /^(left|right|still|blend)$/,
      tick: function (t, dt, calm) { var s = calm ? 0 : 1; boil = boil.map(function (b, k) { return b + ((k === 2 ? 0.5 : 1) - b) * Math.min(1, dt * 0.5); });
        fx.bubbles.forEach(function (fb, k) { if (rnd() < dt * 3.2 * boil[k] * s) bub.push({ k: k, u: 0.2 + rnd() * 0.6, v: 0.95, r: 1.6 + rnd() * 2.6, w: rnd() * 6.28 }); });
        bub.forEach(function (b) { b.v -= dt * (0.22 + b.r * 0.04); b.w += dt * 5; }); bub = bub.filter(function (b) { return b.v > 0.08; });
        dripT -= dt * s; if (fx.drop && dripT <= 0) { drops.push({ y: 0, v: 0 }); dripT = 2.6 + rnd() * 1.5; }
        drops.forEach(function (d) { d.v += dt * 1.9; d.y += d.v * dt; if (d.y >= 1 && !d.done) { d.done = true; rings.push({ a: 0 }); } }); drops = drops.filter(function (d) { return d.y < 1; });
        rings.forEach(function (r) { r.a += dt * 1.6; }); rings = rings.filter(function (r) { return r.a < 1; }); return !!(s || bub.length || drops.length || rings.length); },
      paint: function (H, g) {
        fx.bubbles.forEach(function (fb, k) { var b0 = fb.box; bub.forEach(function (b) { if (b.k !== k) return; var x = b0[0] + (b0[2] - b0[0]) * (b.u + 0.04 * Math.sin(b.w)), y = b0[1] + (b0[3] - b0[1]) * b.v, q = px2st(H, [x, y]), r = b.r * H.k;
          var gr = g.createRadialGradient(q[0] - r * 0.35, q[1] - r * 0.35, 0, q[0], q[1], r); gr.addColorStop(0, "rgba(255,255,255,.95)"); gr.addColorStop(0.5, H.nt ? "rgba(214,196,255,.55)" : "rgba(236,230,255,.5)"); gr.addColorStop(1, "rgba(200,180,255,0)");
          g.fillStyle = gr; g.beginPath(); g.arc(q[0], q[1], r, 0, 6.2832); g.fill(); }); });
        if (fx.drop) { var a = fx.drop[0], b = fx.drop[1]; drops.forEach(function (d) { var q = px2st(H, [a[0] + (b[0] - a[0]) * d.y, a[1] + (b[1] - a[1]) * d.y]), r = 3.4 * H.k + 1;
            var gr = g.createRadialGradient(q[0] - r * 0.3, q[1] - r * 0.4, 0, q[0], q[1], r); gr.addColorStop(0, "rgba(240,232,255,1)"); gr.addColorStop(0.45, "rgba(150,110,250,.95)"); gr.addColorStop(1, "rgba(110,70,220,.2)");
            g.fillStyle = gr; g.beginPath(); g.ellipse(q[0], q[1], r * 0.8, r * 1.15, 0, 0, 6.2832); g.fill(); });
          rings.forEach(function (rr) { var q = px2st(H, b), R = (4 + 22 * rr.a) * H.k; g.strokeStyle = "rgba(220,206,255," + (0.7 * (1 - rr.a)).toFixed(3) + ")"; g.lineWidth = 1.2; g.beginPath(); g.ellipse(q[0], q[1], R, R * 0.32, 0, 0, 6.2832); g.stroke(); }); }
        return bub.length > 0 || drops.length > 0 || rings.length > 0; },
      press: function (o) { snd(); if (o === "left") { boil[0] = 4; sayPart(ctx, 0); return; } if (o === "right") { boil[1] = 4; sayPart(ctx, 1); return; }
        if (o === "still") { dripT = 0; boil = [3, 3, 1]; return; } if (o === "blend") { boil[2] = 4; sayBlend(ctx); return; } H.wob.v += 3; } };
  };
  BEH.harmonograph = function (H, ctx) {   /* the harmonograph: two pendulums, and the one figure their two motions draw on the card */
    var A = H.lay.penA, B = H.lay.penB, a = { x: 0.05, v: 0 }, b = { x: 0, v: 0.18 }, trail = [], wa = 2 * Math.PI * 0.52, wb = 2 * Math.PI * 0.78, cd = H.A.card;
    return { glows: /^(left|right|card)$/,
      tick: function (t, dt, calm) { var n = Math.max(1, Math.ceil(dt / 0.008)), h = dt / n;
        for (var i = 0; i < n; i++) { a.v += (-wa * wa * a.x - 0.06 * a.v) * h; a.x += a.v * h; b.v += (-wb * wb * b.x - 0.06 * b.v) * h; b.x += b.v * h; }
        if (!calm) { if (Math.abs(a.x) + Math.abs(a.v) / wa < 0.03) a.v += 0.04 * (a.v < 0 ? -1 : 1); if (Math.abs(b.x) + Math.abs(b.v) / wb < 0.03) b.v += 0.04 * (b.v < 0 ? -1 : 1); }
        if (A) A.ang = calm ? 0 : a.x; if (B) B.ang = calm ? 0 : b.x; if (!calm) { trail.push([a.x, b.x]); if (trail.length > 1400) trail.shift(); } return !calm; },
      paint: function (H, g, t0, calm) { if (!cd || calm || trail.length < 2) return false; var P = H.A.P, kk = cd.r / 0.16;
        g.lineWidth = 1.3; g.lineCap = "round"; var n = trail.length, prev = null;
        for (var i = 0; i < n; i += 2) { var u = Math.max(-cd.r, Math.min(cd.r, trail[i][0] * kk)), v = Math.max(-cd.r, Math.min(cd.r, trail[i][1] * kk)), q = pr(P, [cd.centre[0] + u, cd.centre[1] + v, cd.centre[2]]), s = px2st(H, q);
          if (prev) { g.strokeStyle = H.nt ? "rgba(214,196,255," + (0.15 + 0.75 * i / n).toFixed(3) + ")" : "rgba(84,52,170," + (0.12 + 0.7 * i / n).toFixed(3) + ")"; g.beginPath(); g.moveTo(prev[0], prev[1]); g.lineTo(s[0], s[1]); g.stroke(); } prev = s; }
        return true; },
      press: function (o) { snd(); if (o === "left") { a.v += 0.9; sayPart(ctx, 0); return; } if (o === "right") { b.v += 0.9; sayPart(ctx, 1); return; } if (o === "card") { trail = []; sayBlend(ctx); return; } H.wob.v += 3; },
      drag: function (dx) { a.v += dx * 3; } };
  };
  BEH.forks = function (H, ctx) {   /* the tuning forks: a press sets a fork's tines ringing, and its sound spreads in faint rings */
    var L = { fa: [H.lay.fa_t0, H.lay.fa_t1], fb: [H.lay.fb_t0, H.lay.fb_t1] }, e = { fa: 0, fb: 0 }, ph = 0, rings = [], P = H.A.P;
    var tips = { fa: pr(P, [-0.36, 0.05, 1.83]), fb: pr(P, [0.36, 0.05, 1.62]) };
    function strike(f) { e[f] = 1; rings.push({ f: f, a: 0 }); }
    return { glows: /^(left|right|mallet)$/,
      tick: function (t, dt, calm) { ph += dt; ["fa", "fb"].forEach(function (f) { e[f] *= Math.exp(-dt * 1.4); var w = f === "fa" ? 9 : 13.5, A = 0.014 * e[f] * Math.sin(ph * 2 * Math.PI * w); if (L[f][0]) L[f][0].ang = A; if (L[f][1]) L[f][1].ang = -A; });
        rings.forEach(function (r) { r.a += dt * 0.7; }); rings = rings.filter(function (r) { return r.a < 1; }); return e.fa > 0.005 || e.fb > 0.005 || rings.length > 0; },
      paint: function (H, g) { rings.forEach(function (r) { var q = px2st(H, tips[r.f]), R = (10 + 120 * r.a) * H.k; g.strokeStyle = (H.nt ? "rgba(214,196,255," : "rgba(120,90,210,") + (0.5 * (1 - r.a)).toFixed(3) + ")"; g.lineWidth = 1.4; g.beginPath(); g.arc(q[0], q[1], R, 0, 6.2832); g.stroke(); }); return rings.length > 0; },
      press: function (o) { snd(); if (o === "left") { strike("fa"); sayPart(ctx, 0); return; } if (o === "right") { strike("fb"); sayPart(ctx, 1); return; } if (o === "mallet") { strike("fa"); strike("fb"); sayBlend(ctx); return; } H.wob.v += 3; } };
  };
  /* ---------- Adamas's holders (8.92): beneath the page's own live diamond (modules/r292.js), which keeps every press of its own ----------
     The owner's words (27 December 2026): "I don't want the diamond to be osbtructed, I want it in full view and with all of its
     clickability and animation preserved"; her choices: the armillary bowl, the low coronet and the halo plinth, her drum kept as a choice.
     The scene is told which holder stands beneath it (it hides its own drum, and raises the stone as far as a taller holder needs); a
     press beneath the stone comes here from the scene; the star engraved in a holder sends the light through the stone. */
  function holdTell(H, A) { H.holdWant = A ? [H.id, A.lift || 0] : ["", 0]; H.holdTries = 0; holdSend(H); }
  function holdSend(H) { var w = H.holdWant; if (!w) return;
    try { if (W.IngDiamond && IngDiamond.hold) { IngDiamond.hold(w[0], w[1]); holdVis(H); return; } } catch (e) {}
    if (++H.holdTries < 90) setTimeout(function () { holdSend(H); }, 400); }
  function holdVis(H) { var still = false; try { still = !!(W.IngDiamond && IngDiamond.still && IngDiamond.still()); } catch (e) {}   /* (the still stone, where the graphics card cannot draw the scene, has no holder) */
    H.box.style.visibility = still ? "hidden" : ""; }
  function holdShine() { try { if (W.IngDiamond && IngDiamond.shine) IngDiamond.shine(); } catch (e) {} }
  function twinkle(H, n) { var u = 0, i = 0, chk = 0;   /* its stones lit one after another, softly; none at rest */
    return function (t, dt, calm) { chk += dt; if (chk > 1.5) { chk = 0; holdVis(H); } if (calm) { H.lampOn = 0; H.lampFlick = 0; return false; }
      u += dt / 1.1; if (u >= 1) { u = 0; i = (i + 1 + Math.floor(n / 3)) % n; } H.lampOn = i; H.lampFlick = Math.pow(Math.sin(Math.PI * u), 2); return true; }; }
  BEH.hcradle = function (H, ctx) { var tw = twinkle(H, 4);
    return { glows: /^(stones|horizon|meridians|star|base)$/, tick: function (t, dt, calm) { return tw(t, dt, calm); },
      press: function (o) { snd(); if (o === "star") { holdShine(); return; } H.wob.v += 2.5; } };
  };
  BEH.hcrown = function (H, ctx) { var tw = twinkle(H, 8);
    return { glows: /^(points|stones|coronet|star|foot)$/, tick: function (t, dt, calm) { return tw(t, dt, calm); },
      press: function (o) { snd(); if (o === "star") { holdShine(); return; } H.wob.v += 2.5; } };
  };
  BEH.hhalo = function (H, ctx) { var ring = H.lay.halo, r = rot0(), st = 2 * Math.PI / 24, chk = 0;
    return { glows: /^(halo|pearls|star|seat|plinth)$/,
      tick: function (t, dt, calm) { chk += dt; if (chk > 1.5) { chk = 0; holdVis(H); } if (!calm && !r.free && Math.abs(r.goal - r.x) < 0.001) r.goal += dt * 0.05; var m = turnSpring(r, dt, 10, 5); if (ring) ring.ang = r.x; return m || !calm; },
      press: function (o) { snd(); if (o === "halo") { r.free = false; r.goal = Math.round((r.x + 3 * st) / st) * st; return; } if (o === "star") { holdShine(); r.free = true; r.v += 3; return; } H.wob.v += 2.5; } };
  };
  BEH.globe = function (H, ctx) {
    var mk2 = H.lay.marks, v = 0;
    return roomsBand(H, ctx, { glows: /^(globe)$/,
      tick: function (t, dt, calm) { v *= Math.exp(-dt * 0.9); if (mk2) mk2.ang += ((calm ? 0 : 0.1) + v) * dt; return Math.abs(v) > 0.01; },
      press: function (p) { if (p === "globe") { v += 4; return true; } return false; } });
  };

  function loop(ts) {
    RAF = 0; var H = ACTIVE; if (!H || !H.seen || D.hidden) return;
    if (Date.now() - INTER > 2000 && !(H.dirty > 0) && LAST && ts - LAST < 30) { RAF = requestAnimationFrame(loop); return; }
    var dt = LAST ? Math.min(0.05, (ts - LAST) / 1000) : 0.016; LAST = ts;
    if (H.dirty > 0 || Date.now() - INTER < 1500 || H.live) { H.dirty = Math.max(0, H.dirty - 1); H.live = draw(H, ts / 1000, dt); }
    if (H.live || H.dirty > 0 || Date.now() - INTER < 1500) RAF = requestAnimationFrame(loop); else LAST = 0;
  }
  function wake(H) { if (H) { H.live = true; H.dirty = Math.max(H.dirty || 0, 1); } if (!RAF) RAF = requestAnimationFrame(loop); }
  function seatHold(H) {   /* (Adamas: the box laid exactly on the scene's canvas, beneath it) */
    var cv = H.head.querySelector(".bd-cv:not(.ov)"); if (!cv || !cv.parentNode) return;
    if (H.box.parentNode !== cv.parentNode || H.box.nextSibling !== cv) cv.parentNode.insertBefore(H.box, cv);
    var bs = H.box.style; bs.left = cv.offsetLeft + "px"; bs.top = cv.offsetTop + "px"; bs.width = cv.offsetWidth + "px"; bs.height = cv.offsetHeight + "px";
    if (!H.cvMo) { H.cvMo = new MutationObserver(function () { H.box.classList.toggle("down", cv.classList.contains("down")); }); H.cvMo.observe(cv, { attributes: true, attributeFilter: ["class"] }); }
    if (H.A && H.fitW && (Math.abs(H.fitW - cv.offsetWidth) > 2 || Math.abs(H.fitH - cv.offsetHeight) > 2)) { fit(H); if (H.ready) mount(H); } wake(H); }
  function seat(H) {
    if (PAGES[H.pg].kind === "holder") { seatHold(H); return; }
    var spot = H.head.querySelector(PAGES[H.pg].spot), P = H.head.getBoundingClientRect(); if (!P.width) return;
    var S = spot ? spot.getBoundingClientRect() : null, side, cx, cy, strip = H.head.classList.contains("ihx-cv-phone") ? H.head.querySelector(".ihx-cv-spacer.ihx-cv-strip") : null;
    /* 3.87: on a phone the instrument stands large in the city's own strip beneath the words, before the city, not small beside the title
       (the owner's words: "Why is the 3D instument so small on the screen? The entire display looks off on that screen size") */
    var Sr = strip ? strip.getBoundingClientRect() : null;
    if (Sr && Sr.height > 60) { side = Math.min(Sr.height * 0.92, P.width * 0.66); cx = P.width / 2; cy = Sr.top - P.top + Sr.height * 0.52; }
    else if (S && S.width) { side = Math.max(S.width, S.height) * PAGES[H.pg].grow; cx = S.left - P.left + S.width / 2; cy = S.top - P.top + S.height / 2; }
    else {  /* where no medallion stands (Mentes and Concordia keep none in their heads), the head's right side, clear of its words */
      var wd = H.head.querySelector(".tr-words,.bx-words,.ihx-pl-words"), Wr = wd ? wd.getBoundingClientRect() : null, free0 = Wr ? Wr.right - P.left + 24 : P.width * 0.55;
      side = Math.min(P.height * 0.92, Math.max(220, (P.width - free0) * 0.9)); cx = Math.max(free0 + side / 2, P.width - side / 2 - 44); cy = P.height / 2 + 6; }
    side = Math.min(side, P.height * 0.96); cy = Math.min(Math.max(cy, side / 2 + 2), P.height - side / 2 - 2); H.head.classList.toggle("ihx-i3-strip", !!(Sr && Sr.height > 60));
    H.box.style.left = Math.round(cx - side / 2) + "px"; H.box.style.top = Math.round(cy - side / 2) + "px"; H.box.style.width = H.box.style.height = Math.round(side) + "px"; size(H); wake(H);
  }
  function wire(H) {
    var st = H.stage, down = null;
    st.addEventListener("pointermove", function (e) { var r = st.getBoundingClientRect(); H.tilt.gx = ((e.clientX - r.left) / r.width - 0.5) * 2; H.tilt.gy = ((e.clientY - r.top) / r.height - 0.5) * 2; INTER = Date.now();
      H.ptr = { clientX: e.clientX, clientY: e.clientY, dirty: true };
      if (down && H.inst && H.inst.drag) { var dx = (e.clientX - down.x) / r.width; if (Math.abs(dx) > 0.004) { down.moved = true; H.inst.drag(dx); down.x = e.clientX; } } wake(H); });
    st.addEventListener("pointerleave", function () { H.tilt.gx = H.tilt.gy = 0; down = null; H.ptr = null; H.hov = null; st.style.cursor = "grab"; wake(H); });
    st.addEventListener("pointerdown", function (e) { if (e.button) return; down = { x: e.clientX, y: e.clientY, moved: false }; try { st.setPointerCapture(e.pointerId); } catch (x) {} INTER = Date.now(); wake(H); });
    st.addEventListener("pointerup", function (e) { var d = down; down = null; if (!d || d.moved || !H.inst) return; var h = hitAt(H, e), o = h ? h.part : null;
      if (o && H.inst && H.inst.press) { pop(H, h); H.inst.press(o, h); } else { H.wob.v += (e.clientX < st.getBoundingClientRect().left + st.clientWidth / 2 ? 3 : -3); snd(); } INTER = Date.now(); wake(H); });
    st.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); if (H.inst && H.inst.press) { H.sink.v += 6; H.inst.press("_key", null); } wake(H); } });
    try { new IntersectionObserver(function (es) { H.seen = es[es.length - 1].isIntersecting; if (H.seen) { ACTIVE = H; wake(H); } }).observe(H.box); } catch (e) { H.seen = true; }
    try { new ResizeObserver(function () { seat(H); }).observe(H.head); } catch (e) { W.addEventListener("resize", function () { seat(H); }); }
    var mo = new MutationObserver(function () { if (H.nt !== night()) { build(H); } paintPicker(H); wake(H); });
    mo.observe(D.body, { attributes: true, attributeFilter: ["data-theme", "data-motion"] });
    D.addEventListener("visibilitychange", function () { if (!D.hidden) wake(H); });
  }

  /* ---------- the picker: one round key in the corner's well, its panel down the head's right side ---------- */
  var GLYPH = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><circle cx="12" cy="12" r="7.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 4.8v14.4M4.8 12h14.4" stroke="currentColor" stroke-width="1.1"/><ellipse cx="12" cy="12" rx="7.2" ry="3" fill="none" stroke="currentColor" stroke-width="1.1"/><circle cx="12" cy="12" r="1.6" fill="currentColor"/></svg>';
  function picker(H) {
    var corner = H.head.querySelector(".ihx-cv-corner"), well = corner && corner.querySelector(".ihx-cv-well");
    var key = mk("button", "ihx-ic-ck"); key.type = "button"; key.innerHTML = GLYPH; key.setAttribute("aria-expanded", "false"); key.setAttribute("aria-haspopup", "true");
    var panel = mk("div", "ihx-ic-panel"); panel.hidden = true; panel.setAttribute("role", "dialog");
    if (well) well.insertBefore(key, well.firstChild); else { corner = mk("div", "ihx-ic-corner"); well = mk("div", "ihx-ic-well"); well.appendChild(key); corner.appendChild(well); H.head.appendChild(corner); }
    H.head.appendChild(panel); H.key = key; H.panel = panel;
    /* 3.87: the key joins the city's own in the corner's well whenever that well comes after it (the city is drawn once its pictures are in) */
    function adopt() { var w = H.head.querySelector(".ihx-cv-corner .ihx-cv-well"); if (w && key.parentNode !== w) { var oc = key.closest(".ihx-ic-corner"); w.insertBefore(key, w.firstChild); if (H.mkey) w.insertBefore(H.mkey, key.nextSibling); if (oc) oc.remove(); } }
    try { new MutationObserver(adopt).observe(H.head, { childList: true }); } catch (e) {} adopt();
    key.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); open(H, panel.hidden); });
    D.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { open(H, false); key.focus(); } });
    D.addEventListener("pointerdown", function (e) { if (!panel.hidden && !panel.contains(e.target) && e.target !== key && !key.contains(e.target)) open(H, false); }, true);
  }
  function open(H, v) {
    H.panel.hidden = !v; H.key.setAttribute("aria-expanded", v ? "true" : "false"); H.key.classList.toggle("is-on", !!v);
    if (v) { var cvp = H.head.querySelector(".ihx-cv-panel"); if (cvp && !cvp.hidden) { var ck = H.head.querySelector(".ihx-cv-ck"); if (ck) ck.click(); }
      var c = H.key.getBoundingClientRect(), P = H.head.getBoundingClientRect(); H.panel.style.top = Math.round(c.bottom - P.top + 8) + "px"; paintPicker(H);
      H.panel.classList.remove("ihx-ic-unfold"); void H.panel.offsetWidth; H.panel.classList.add("ihx-ic-unfold"); var f = H.panel.querySelector("button.is-now") || H.panel.querySelector("button"); if (f) setTimeout(function () { f.focus(); }, 30); }
  }
  function paintPicker(H) {
    if (!H.panel) return; var key = lang() + "|" + chosen(H.pg) + "|" + metal(); var kw = PAGES[H.pg].kind === "holder" ? "holdKey" : "key"; H.key.setAttribute("aria-label", t(kw)); H.key.title = t(kw);
    if (H.panel.__k === key) return; H.panel.__k = key; H.panel.innerHTML = ""; H.panel.setAttribute("aria-label", t(kw));
    H.panel.appendChild(mk("div", "ihx-ic-title", t(PAGES[H.pg].kind === "holder" ? "holdTitle" : "title"))); H.panel.appendChild(mk("div", "ihx-ic-hint", t("hint")));
    H.panel.appendChild(metalRow());
    var list = mk("div", "ihx-ic-list"); H.panel.appendChild(list);
    PAGES[H.pg].list.forEach(function (id) { var w = tw(id), b = mk("button", "ihx-ic-opt" + (id === chosen(H.pg) ? " is-now" : "")); b.type = "button";
      b.appendChild(mk("b", null, w[0])); b.appendChild(mk("span", null, w[1])); if (id === chosen(H.pg)) { b.setAttribute("aria-current", "true"); b.appendChild(mk("em", null, t("now"))); }
      b.addEventListener("click", function () { choose(H.pg, id); build(H); H.panel.__k = ""; paintPicker(H); wake(H); snd(); }); list.appendChild(b); });
  }

  /* ---------- the metal's key: a small coin, gold or silver as the instruments are; a press turns every instrument to the other metal ---------- */
  var MKEYS = [];
  function paintMetalKey(b) { var m = metal(), w = t(m === "gold" ? "mtGold" : "mtSilver"); if (b.getAttribute("data-metal") !== m) b.setAttribute("data-metal", m);
    if (b.getAttribute("aria-label") !== w) { b.setAttribute("aria-label", w); b.title = w; } }
  function metalKey(well, H) { var b = mk("button", "ihx-mt-ck"), c = mk("span", "ihx-mt-coin"); b.type = "button"; c.setAttribute("aria-hidden", "true"); b.appendChild(c); well.appendChild(b); paintMetalKey(b); MKEYS.push(b);
    b.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); var m = other(metal()); c.classList.remove("ihx-mt-flip"); void c.offsetWidth; c.classList.add("ihx-mt-flip"); snd(); setMetal(m);
      if (H && H.ctx) H.ctx.say(t(m === "gold" ? "inGold" : "inSilver")); });
    return b; }
  /* the heads whose instrument is drawn live, not by this engine: the key alone in a corner of its own */
  var MCORN = [["career", "section.skh"], ["instrumenta", "section.skh.oa-head"], ["fabrica", "section.skh"]];
  /* 9.18: the row of the metal, the same in every panel; a press turns every instrument of the app */
  function metalRow() { var row = mk("div", "ihx-ic-metal"); row.setAttribute("role", "group"); row.setAttribute("aria-label", t("finish")); row.appendChild(mk("b", null, t("finish")));
    ["gold", "silver"].forEach(function (m) { var on = metal() === m, b = mk("button", "ihx-ic-mt ihx-ic-mt-" + m + (on ? " is-now" : ""), t(m)); b.type = "button"; b.setAttribute("aria-pressed", on ? "true" : "false");
      b.addEventListener("click", function (e) { e.stopPropagation(); if (metal() !== m) { snd(); setMetal(m); } }); row.appendChild(b); });
    return row; }
  /* the heads whose instrument is drawn live, not by this engine (and Vesta's): the same round key and panel as every head's; a page may add
     its own choices to the panel (window.IngHeadOpts[page] = { list(), chosen(), choose(id), title(), hint() }) */
  MCORN.push(["focus", "section.skh"]);
  var CPANELS = [];
  function copen(C, v) { C.panel.hidden = !v; C.key.setAttribute("aria-expanded", v ? "true" : "false"); C.key.classList.toggle("is-on", !!v);
    if (v) { var c = C.key.getBoundingClientRect(), P = C.head.getBoundingClientRect(); C.panel.style.top = Math.round(c.bottom - P.top + 8) + "px"; C.panel.__k = ""; paintCustom(C);
      C.panel.classList.remove("ihx-ic-unfold"); void C.panel.offsetWidth; C.panel.classList.add("ihx-ic-unfold"); var f = C.panel.querySelector("button.is-now") || C.panel.querySelector("button"); if (f) setTimeout(function () { f.focus(); }, 30); } }
  function paintCustom(C) { var O = (W.IngHeadOpts || {})[C.pg], k = lang() + "|" + metal() + "|" + (O && O.chosen ? O.chosen() : "") + "|" + (O && O.extraKey ? O.extraKey() : ""); C.key.setAttribute("aria-label", t("ckey")); C.key.title = t("ckey");
    if (C.panel.__k === k) return; C.panel.__k = k; C.panel.innerHTML = ""; C.panel.setAttribute("aria-label", t("ckey"));
    C.panel.appendChild(mk("div", "ihx-ic-title", O && O.title ? O.title() : t("ctitle"))); C.panel.appendChild(mk("div", "ihx-ic-hint", O && O.hint ? O.hint() : t("chint")));
    C.panel.appendChild(metalRow());
    if (O && O.list) { var list = mk("div", "ihx-ic-list"); C.panel.appendChild(list);
      O.list().forEach(function (it) { var now = it.id === O.chosen(), b = mk("button", "ihx-ic-opt" + (now ? " is-now" : "")); b.type = "button";
        b.appendChild(mk("b", null, it.name)); b.appendChild(mk("span", null, it.desc)); if (now) { b.setAttribute("aria-current", "true"); b.appendChild(mk("em", null, t("now"))); }
        b.addEventListener("click", function (e) { e.stopPropagation(); if (it.id !== O.chosen()) { O.choose(it.id); snd(); } C.panel.__k = ""; paintCustom(C); }); list.appendChild(b); }); }
    /* 9.18: a page's own row under its choices (Vesta's hourglass: its sand, purple or natural) */
    if (O && O.extra) { try { var ex = O.extra(function () { snd(); C.panel.__k = ""; paintCustom(C); }); if (ex) C.panel.appendChild(ex); } catch (e) {} } }
  function customCorner(x) { var page = D.getElementById("page-" + x[0]), head = page && page.querySelector(x[1]); if (!head || head.querySelector(":scope > .ihx-cu-corner")) return;
    var corner = mk("div", "ihx-ic-corner ihx-mt-corner ihx-cu-corner ihx-mt-at-" + x[0]), well = mk("div", "ihx-ic-well"), key = mk("button", "ihx-ic-ck ihx-cu-ck"), panel = mk("div", "ihx-ic-panel ihx-cu-panel");
    key.type = "button"; key.innerHTML = GLYPH; key.setAttribute("aria-expanded", "false"); key.setAttribute("aria-haspopup", "true"); panel.hidden = true; panel.setAttribute("role", "dialog");
    well.appendChild(key); corner.appendChild(well); head.appendChild(corner); head.appendChild(panel);
    var C = { pg: x[0], head: head, key: key, panel: panel }; CPANELS.push(C); paintCustom(C);
    key.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); copen(C, panel.hidden); });
    D.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { copen(C, false); key.focus(); } });
    D.addEventListener("pointerdown", function (e) { if (!panel.hidden && !panel.contains(e.target) && e.target !== key && !key.contains(e.target)) copen(C, false); }, true); }
  function repaintCustom() { CPANELS.forEach(function (C) { C.panel.__k = ""; if (!C.panel.hidden) paintCustom(C); else paintCustom(C); }); }
  W.IngHeadPanels = { repaint: repaintCustom, open: function (pg, v) { CPANELS.forEach(function (C) { if (C.pg === pg) copen(C, v !== false); }); } };
  function metalCorners() { MCORN.forEach(customCorner); }
  function metalCornersOld() { MCORN.forEach(function (x) { var page = D.getElementById("page-" + x[0]), head = page && page.querySelector(x[1]); if (!head || head.querySelector(".ihx-mt-ck")) return;
      var corner = mk("div", "ihx-ic-corner ihx-mt-corner ihx-mt-at-" + x[0]), well = mk("div", "ihx-ic-well"); corner.appendChild(well); head.appendChild(corner); metalKey(well, null); }); }
  W.addEventListener("ing-metal", function () { MKEYS.forEach(paintMetalKey); repaintCustom(); Object.keys(HEADS).forEach(function (pg) { var H = HEADS[pg], was = H.mt; build(H); if (H.panel) { H.panel.__k = ""; paintPicker(H); } if (H.mt !== was) fadeIn(H); wake(H); }); });
  W.addEventListener("ing-lang", function () { MKEYS.forEach(paintMetalKey); repaintCustom(); });

  /* ---------- making a head's instrument, when its page is first shown ---------- */
  /* Lector (9.11): the step the reading is at, as its own row of steps names it; the hint names the instrument */
  function lectorNow() { var li = [].slice.call(D.querySelectorAll("#lx7 .l-steps li[data-s]")), i = -1; if (!li.length) return "";
    li.forEach(function (x, k) { if (i < 0 && x.classList.contains("now")) i = k; }); if (i < 0) i = 0;
    var nm = ((li[i].querySelector("span") || li[i]).textContent || "").trim(); return t("step") + " " + (i + 1) + " " + t("of") + " " + li.length + (nm ? " \u00b7 " + nm : ""); }
  function lectorHint(H) { var hn = H.head.querySelector(".skh-hint"); if (hn && hn.textContent !== t("lectorHint")) hn.textContent = t("lectorHint"); }
  function lectorHead(H) {
    lectorHint(H); if (H.lxMo) return; var lx = D.getElementById("lx7"), pend = 0; if (!lx) return;
    H.lxMo = new MutationObserver(function () { if (pend) return; pend = setTimeout(function () { pend = 0; if (!H.box.classList.contains("is-saying")) { var s = H.base(); if (H.say.textContent !== s) { H.say.textContent = s; wake(H); } } }, 400); });
    H.lxMo.observe(lx, { attributes: true, attributeFilter: ["class"], subtree: true, childList: true });
    W.addEventListener("ing-lang", function () { setTimeout(function () { lectorHint(H); if (!H.box.classList.contains("is-saying")) H.say.textContent = H.base(); }, 60); }); }
  function make(pg) {
    var page = D.getElementById("page-" + pg); if (!page) return null; var head = page.querySelector(PAGES[pg].head); if (!head) return null;
    if (HEADS[pg] && HEADS[pg].head === head) return HEADS[pg];
    var box = mk("div", "ihx-i3 ihx-i3-" + pg), stage = mk("div", "ihx-i3-stage"), say = mk("div", "ihx-i3-say"); stage.tabIndex = 0; stage.setAttribute("role", "img");
    box.appendChild(stage); box.appendChild(say); say.setAttribute("aria-live", "polite"); head.appendChild(box); head.classList.add("ihx-has-i3");
    var H = { pg: pg, head: head, box: box, stage: stage, say: say, dirty: 2, seen: false };
    H.base = function () { if (PAGES[pg].kind === "holder") return ""; if (PAGES[pg].kind === "lector") return lectorNow(); if (PAGES[pg].kind === "rooms") { var i = roomOpen(pg), n = roomNames(pg); return n[i] ? t("room") + " " + (i + 1) + " \u00b7 " + n[i] : ""; } if (pg === "models") { var ms = models(); return ms.length ? t("model") + ": " + ms[0] : t("none"); } var ps = blendParts(); return ps.length ? ps.join(" \u00b7 ") : t("none"); };
    HEADS[pg] = H; build(H); wire(H); if (PAGES[pg].list.length > 1) picker(H); seat(H);
    if (PAGES[pg].kind === "lector") lectorHead(H);
    if (PAGES[pg].kind === "rooms") { var bar = D.getElementById("rmBar-" + pg); if (bar) new MutationObserver(function () { H.say.textContent = H.base(); wake(H); }).observe(bar, { attributes: true, subtree: true, attributeFilter: ["class", "aria-selected", "aria-pressed"] }); }
    return H;
  }
  var GLREADY = false;
  function makeAll() { checkMetal(); metalCorners(); if (!imgs()) return false; Object.keys(PAGES).forEach(function (pg) { try { var H = make(pg); if (H) { seat(H); if (H.seen) { ACTIVE = H; wake(H); } } } catch (e) { try { console.warn("Ingenium: the instrument of " + pg, e && e.message || e); } catch (x) {} } }); return true; }
  var og = W.go;
  if (typeof og === "function" && !og.__ingI3) { var g2 = function () { var r = og.apply(this, arguments); setTimeout(makeAll, 80); return r; }; g2.__ingI3 = 1; W.go = g2; try { go = g2; } catch (e) {} }
  (function wait(n) { if (makeAll()) return; if (n < 120) setTimeout(function () { wait(n + 1); }, 500); })(0);
  /* Adamas: what the scene's canvas hands on of the pointer beneath its stone */
  var HOLDAPI = {
    move: function (e) { var H = HEADS.build; if (!H || !H.A || !H.ready) return null; var r = H.stage.getBoundingClientRect(); if (!r.width) return null;
      H.tilt.gx = ((e.clientX - r.left) / r.width - 0.5) * 2; H.tilt.gy = ((e.clientY - r.top) / r.height - 0.5) * 2; INTER = Date.now(); H.ptr = { clientX: e.clientX, clientY: e.clientY, dirty: true }; wake(H);
      var h = hitAt(H, e); return h ? h.part : null; },
    leave: function () { var H = HEADS.build; if (!H) return; H.tilt.gx = H.tilt.gy = 0; H.ptr = null; H.hov = null; wake(H); },
    press: function (e) { var H = HEADS.build; if (!H || !H.ready || !H.inst) return false; var h = hitAt(H, e), o = h ? h.part : null; if (!o) return false;
      pop(H, h); if (H.inst.press) H.inst.press(o, h); INTER = Date.now(); wake(H); return true; },
    on: function () { var H = HEADS.build; return !!(H && H.A && H.ready); } };
  W.IngInst3D = { hold: HOLDAPI, make: makeAll, metal: metal, setMetal: setMetal, heads: function () { return HEADS; }, chosen: chosen, choose: function (pg, id) { choose(pg, id); if (HEADS[pg]) { build(HEADS[pg]); wake(HEADS[pg]); } }, list: function (pg) { return PAGES[pg].list.slice(); } };
})(window);

</script>
<script type="text/plain" id="ing-scene-instruments">/*ING_INST_IMG*/</script>
<script type="text/plain" id="ing-scene-instruments-silver">/*ING_INST_IMG_SILVER*/</script>
