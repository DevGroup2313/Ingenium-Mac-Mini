<style id="r462-css">
/* ============ R462 · THE SKY AND THE DAY, OPENED FROM THE LIVE TIME (29 December 2026) ============
   Her words (29 November 2026): "I want the Sky page and all of its functions to be added from Carpe Diem to Clavis and Ingenium. I want
   you to make clicking on the live time to open up the Sky page panel instead of the Vesta page on both Ingenium and Clavis and Phaistos".
   - Pressing the time in the top bar now opens the sky and the day, a panel that drops from the time as the language list drops from its
     flag. Vesta is one key inside it ("Open Vesta"), with the minutes left while its timer runs.
   - The panel is Carpe Diem's Sky page, as Clavis carries it (build 177), kept here as Ingenium's own copy: the seven skies (Sunny, Windy,
     Gloomy, Rainy, Stormy, Hot, Night), each setting the look as Carpe Diem's does (Sunny and Windy: Day with full motion; Gloomy, Rainy
     and Stormy: calm motion; Hot: Day and calm; Night: Night and calm), and the look from before given back when the sky is let go; your
     own skies with their moods (Calm, Bright, Dark, Cosy); a sky removed with its × or a right click, and the removed ones restored; the
     season (Auto, or one chosen), the country (which sets the hemisphere) and the hemisphere; the time zone, which the time in the top
     bar keeps; the shape of today (Research, Reading, Recovery, Deadline) with your own line for each; the season's line for the sky.
   - Two rules for calm, as in Clavis: a sky never changes the motion while Motion is Minimal (or Calm support is on), and a part of the
     look chosen by hand while a sky is worn is kept when the sky is let go. The sky's hold on the look can be switched off.
   Her words on the preview (29 December 2026): "The sky buttons should also be coloured, they look too plain as just white." "I hate flat
   and motionless surfaces with light purple shading when I hover. I don't want your new additions to the app to break my rules." "Also
   please make sure that the welcome line at the top actually matches the app and is not just using Carpe Diem's greetings."
   - Each sky has its own colours, by Day and by Night: honey for Sunny, sea glass for Windy, warm stone for Gloomy, clear blue for Rainy,
     slate with an amber bolt for Stormy, coral for Hot, dusk blue for Night, pearl for No sky; your own skies take their mood's colours
     (sage for Calm, rose for Cosy, Sunny's for Bright, Night's for Dark). By Night each is its deep twin with a moonlit sign.
   - Every key is raised in 3D. Under the pointer it rises, leans toward the pointer and catches its light (a mouse only), a fine champagne
     edge glints, and its sign moves; pressed, it seats. Nothing turns a flat light purple: the chosen chips are Ingenium's violet, raised
     on a darker lip, and the chosen sky keeps its own colour with a ring of its sign's colour. Rows stay calm at rest and rise under the
     pointer, as Ingenium's rows do.
   - The lines that greet the day are Ingenium's own (your quiet room, your desk, your work), never Carpe Diem's.
   - Minimal motion, Calm support and reduced motion stop every move; the keys still rise in light and shadow. */
#ingSkyPop{--sy-bg:#ffffff;--sy-edge:rgba(34,26,46,.10);
  --sy-shadow:0 1px 0 rgba(40,22,68,.05),0 6px 14px rgba(40,22,68,.08),0 24px 52px -12px rgba(40,22,68,.32);
  --sy-ink:#221a2e;--sy-sub:#5d5569;--sy-hush:#665f73;--sy-icon:#6a3fb5;--sy-rule:rgba(34,26,46,.08);--sy-ring:rgba(106,63,181,.55);
  /* a key: a warm pearl face raised on its own edge; under the pointer it rises and a fine champagne edge catches the light */
  --sy-key:linear-gradient(180deg,#ffffff 0%,#f5f2ec 100%);--sy-key-hi:linear-gradient(180deg,#ffffff 0%,#fbf9f4 100%);
  --sy-key-rest:inset 0 1px 0 #ffffff,inset 0 -1.5px 0 rgba(70,52,24,.07),0 0 0 1px rgba(70,52,24,.12),0 1.5px 0 rgba(70,52,24,.12),0 3px 7px -3px rgba(40,28,14,.18);
  --sy-key-up:inset 0 1px 0 #ffffff,inset 0 -1.5px 0 rgba(70,52,24,.08),0 0 0 1px rgba(193,162,101,.72),0 3px 0 rgba(70,52,24,.11),0 11px 18px -7px rgba(40,28,14,.32);
  --sy-key-down:inset 0 1.5px 3px rgba(70,52,24,.18),0 0 0 1px rgba(70,52,24,.15);
  /* a chosen key: Ingenium's violet, raised on a darker lip, with white words */
  --sy-on:linear-gradient(180deg,#7b52c8 0%,#6a3fb5 100%);--sy-on-ink:#ffffff;
  --sy-on-rest:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1.5px 0 rgba(28,10,66,.28),0 2px 0 #4a2a86,0 5px 10px -4px rgba(74,42,134,.50);
  --sy-on-up:inset 0 1px 0 rgba(255,255,255,.30),inset 0 -1.5px 0 rgba(28,10,66,.28),0 0 0 1px rgba(193,162,101,.60),0 3px 0 #4a2a86,0 11px 18px -7px rgba(74,42,134,.58);
  --sy-on-down:inset 0 1.5px 3px rgba(28,10,66,.45),0 0 0 1px #4a2a86;
  --sy-face-base:linear-gradient(180deg,#fefdfb,#f7f4ef);
  --sy-face-edge:inset 0 0 0 1px rgba(34,26,46,.07),inset 0 1px 0 rgba(255,255,255,.95),0 8px 18px -12px rgba(40,22,68,.34);
  --sy-rim:0 0 0 1.5px #c1a265,0 0 0 3px rgba(255,255,255,.95),0 0 0 4px rgba(193,162,101,.32),0 3px 7px -2px rgba(40,22,68,.32);
  --sy-sheen:linear-gradient(115deg,rgba(255,255,255,0) 38%,rgba(255,255,255,.9) 50%,rgba(255,255,255,0) 62%);
  --sy-field:#fbfaf7;--sy-field-edge:rgba(34,26,46,.16);--sy-x:#8f2d3e;
  --sy-track:#d6d0c6;--sy-track-on:linear-gradient(180deg,#7b52c8,#6a3fb5);--sy-knob:#ffffff;
  /* a sky's own colours (each sky sets them again below): its face, its light, its edge, its sign, its words; No sky in pearl */
  --t-top:#f8f7f4;--t-bot:#e9e6df;--t-hi:#ffffff;--t-edge:#cdc7bc;--t-glyph:#6a3fb5;--t-acc:#6a3fb5;--t-ink:#221a2e;--t-sub:#55515d;--t-rgb:96,90,82;--t-glow:205,182,245}
body[data-theme="night"] #ingSkyPop{--sy-bg:#221b2e;--sy-edge:rgba(205,184,240,.14);
  --sy-shadow:0 2px 0 rgba(0,0,0,.42),0 8px 18px rgba(0,0,0,.34),0 26px 56px -10px rgba(0,0,0,.64);
  --sy-ink:#f3eefb;--sy-sub:#c4b9d7;--sy-hush:#b3a8c8;--sy-icon:#cdb6f5;--sy-rule:rgba(205,184,240,.11);--sy-ring:rgba(205,184,240,.6);
  --sy-key:linear-gradient(180deg,#393446 0%,#2b2735 100%);--sy-key-hi:linear-gradient(180deg,#443e53 0%,#343041 100%);
  --sy-key-rest:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(0,0,0,.36),0 0 0 1px rgba(205,184,240,.11),0 2px 0 rgba(0,0,0,.46),0 4px 9px -3px rgba(0,0,0,.48);
  --sy-key-up:inset 0 1px 0 rgba(255,255,255,.11),inset 0 -1.5px 0 rgba(0,0,0,.38),0 0 0 1px rgba(224,201,155,.58),0 3px 0 rgba(0,0,0,.5),0 12px 20px -7px rgba(0,0,0,.62);
  --sy-key-down:inset 0 1.5px 3px rgba(0,0,0,.52),0 0 0 1px rgba(205,184,240,.13);
  --sy-on:linear-gradient(180deg,#6d4db3 0%,#5a3c9c 100%);--sy-on-ink:#ffffff;
  --sy-on-rest:inset 0 1px 0 rgba(255,255,255,.18),inset 0 -1.5px 0 rgba(0,0,0,.32),0 2px 0 #2c1c52,0 5px 10px -4px rgba(0,0,0,.62);
  --sy-on-up:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1.5px 0 rgba(0,0,0,.32),0 0 0 1px rgba(224,201,155,.52),0 3px 0 #2c1c52,0 12px 20px -7px rgba(0,0,0,.66);
  --sy-on-down:inset 0 1.5px 3px rgba(0,0,0,.55),0 0 0 1px #2c1c52;
  --sy-face-base:linear-gradient(180deg,#2b2339,#251e32);
  --sy-face-edge:inset 0 0 0 1px rgba(205,184,240,.12),inset 0 1px 0 rgba(255,255,255,.05),0 10px 20px -12px rgba(0,0,0,.7);
  --sy-rim:0 0 0 1.5px #e0c99b,0 0 0 3px rgba(22,15,32,.92),0 0 0 4px rgba(224,201,155,.26),0 3px 8px -2px rgba(0,0,0,.62);
  --sy-sheen:linear-gradient(115deg,rgba(255,240,255,0) 38%,rgba(255,240,255,.32) 50%,rgba(255,240,255,0) 62%);
  --sy-field:#2a2238;--sy-field-edge:rgba(205,184,240,.20);--sy-x:#eaa6b3;
  --sy-track:#4a4458;--sy-track-on:linear-gradient(180deg,#7d5cc4,#6a4bb0);--sy-knob:#f7f2fe;
  --t-top:#322f38;--t-bot:#27252c;--t-hi:#3c3943;--t-edge:#4f4b58;--t-glyph:#cdb6f5;--t-acc:#cdb6f5;--t-ink:#f3eefb;--t-sub:#cbc3d9;--t-rgb:0,0,0;--t-glow:205,182,245}

/* each sky's colours by Day */
#ingSkyPop [data-sky="sunny"]{--t-top:#fff6dc;--t-bot:#fbe1a2;--t-hi:#fffbf0;--t-edge:#eec56a;--t-glyph:#9c5f0c;--t-acc:#9c5f0c;--t-ink:#44300d;--t-sub:#664a1c;--t-rgb:176,118,26}
#ingSkyPop [data-sky="windy"]{--t-top:#eaf7f2;--t-bot:#cbede1;--t-hi:#f7fcfa;--t-edge:#97d7c0;--t-glyph:#1f7064;--t-acc:#1f7064;--t-ink:#113931;--t-sub:#2b584e;--t-rgb:40,128,112}
#ingSkyPop [data-sky="gloomy"]{--t-top:#f4f2ef;--t-bot:#dedad3;--t-hi:#fbfaf9;--t-edge:#c0b9ae;--t-glyph:#58534c;--t-acc:#58534c;--t-ink:#2a2723;--t-sub:#524d47;--t-rgb:104,98,90}
#ingSkyPop [data-sky="rainy"]{--t-top:#eaf2fd;--t-bot:#cddff7;--t-hi:#f6faff;--t-edge:#9ebfeb;--t-glyph:#265ea1;--t-acc:#265ea1;--t-ink:#122e53;--t-sub:#31517a;--t-rgb:44,104,176}
#ingSkyPop [data-sky="stormy"]{--t-top:#e8ebf2;--t-bot:#c8cfde;--t-hi:#f4f5f9;--t-edge:#a1abc2;--t-glyph:#313f5b;--t-acc:#a86f05;--t-ink:#1a253d;--t-sub:#424f69;--t-rgb:52,66,96}
#ingSkyPop [data-sky="hot"]{--t-top:#fff0e8;--t-bot:#fcd3bf;--t-hi:#fff8f4;--t-edge:#f1a583;--t-glyph:#a83e18;--t-acc:#a83e18;--t-ink:#481c0c;--t-sub:#733520;--t-rgb:190,78,40}
#ingSkyPop [data-sky="night"]{--t-top:#eceffb;--t-bot:#d2d8f3;--t-hi:#f7f8fe;--t-edge:#aab5e4;--t-glyph:#283673;--t-acc:#283673;--t-ink:#162047;--t-sub:#384470;--t-rgb:42,56,118}
#ingSkyPop [data-sky="calm"]{--t-top:#eef5ef;--t-bot:#d5e7d9;--t-hi:#f8fbf8;--t-edge:#a6caad;--t-glyph:#386848;--t-acc:#386848;--t-ink:#153121;--t-sub:#395843;--t-rgb:72,118,88}
#ingSkyPop [data-sky="cosy"]{--t-top:#fbeff1;--t-bot:#f2d3da;--t-hi:#fef8f9;--t-edge:#e0a2b2;--t-glyph:#913350;--t-acc:#913350;--t-ink:#421329;--t-sub:#6c384d;--t-rgb:150,54,84}
/* and by Night: each sky's deep twin, its sign in moonlight */
body[data-theme="night"] #ingSkyPop [data-sky="sunny"]{--t-top:#4a3a1a;--t-bot:#3a2d12;--t-hi:#5a4721;--t-edge:#77592a;--t-glyph:#f4c35c;--t-acc:#f4c35c;--t-ink:#fbf0d9;--t-sub:#e5d2aa;--t-glow:244,195,92}
body[data-theme="night"] #ingSkyPop [data-sky="windy"]{--t-top:#1a423c;--t-bot:#13332e;--t-hi:#205048;--t-edge:#2e675d;--t-glyph:#85dcc8;--t-acc:#85dcc8;--t-ink:#e3f7f1;--t-sub:#b3ded3;--t-glow:133,220,200}
body[data-theme="night"] #ingSkyPop [data-sky="gloomy"]{--t-top:#3b3a37;--t-bot:#2f2e2b;--t-hi:#464541;--t-edge:#5b5852;--t-glyph:#d0cbc2;--t-acc:#d0cbc2;--t-ink:#f2efe9;--t-sub:#d2cdc4;--t-glow:208,203,194}
body[data-theme="night"] #ingSkyPop [data-sky="rainy"]{--t-top:#1c3558;--t-bot:#152a46;--t-hi:#23416a;--t-edge:#33588c;--t-glyph:#92c1f4;--t-acc:#92c1f4;--t-ink:#e6f0fd;--t-sub:#b8d0ec;--t-glow:146,193,244}
body[data-theme="night"] #ingSkyPop [data-sky="stormy"]{--t-top:#222f47;--t-bot:#1a2539;--t-hi:#2a3955;--t-edge:#3d4f72;--t-glyph:#a9bddc;--t-acc:#ffd36b;--t-ink:#e8eef8;--t-sub:#bcc8dd;--t-glow:169,189,220}
body[data-theme="night"] #ingSkyPop [data-sky="hot"]{--t-top:#4f2619;--t-bot:#3f1d13;--t-hi:#5d2e1f;--t-edge:#80412a;--t-glyph:#ff9f75;--t-acc:#ff9f75;--t-ink:#fde9e1;--t-sub:#efc2ae;--t-glow:255,159,117}
body[data-theme="night"] #ingSkyPop [data-sky="night"]{--t-top:#172042;--t-bot:#111833;--t-hi:#1d2851;--t-edge:#2d3b76;--t-glyph:#e6ebff;--t-acc:#e6ebff;--t-ink:#eef1ff;--t-sub:#c5cdf0;--t-glow:200,210,255}
body[data-theme="night"] #ingSkyPop [data-sky="calm"]{--t-top:#1f382c;--t-bot:#182c22;--t-hi:#254234;--t-edge:#365e4a;--t-glyph:#a3d6b3;--t-acc:#a3d6b3;--t-ink:#e5f4ea;--t-sub:#b8d8c3;--t-glow:163,214,179}
body[data-theme="night"] #ingSkyPop [data-sky="cosy"]{--t-top:#43222d;--t-bot:#351a23;--t-hi:#502936;--t-edge:#6e384a;--t-glyph:#f5a9c0;--t-acc:#f5a9c0;--t-ink:#fbe6ed;--t-sub:#ebc0cf;--t-glow:245,169,192}

#ingSkyPop{position:fixed;z-index:430;box-sizing:border-box;width:var(--sy-w,404px);max-width:calc(100vw - 16px);max-height:min(700px,calc(100vh - 24px));
  overflow:auto;overscroll-behavior:contain;scrollbar-width:none;padding:12px 12px 12px;border-radius:18px;background:var(--sy-bg);
  border:1px solid var(--sy-edge);box-shadow:var(--sy-shadow);color:var(--sy-ink);text-align:left;
  font-family:var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif);transform-origin:top right;-webkit-tap-highlight-color:transparent}
#ingSkyPop[hidden]{display:none}
#ingSkyPop::-webkit-scrollbar{display:none}
#ingSkyPop *{box-sizing:border-box}
#ingSkyPop.isky-open{animation:iskyIn .3s cubic-bezier(.34,1.3,.64,1) both}
#ingSkyPop.isky-shut{animation:iskyOut .15s cubic-bezier(.4,0,1,1) both;pointer-events:none}
@keyframes iskyIn{from{opacity:0;transform:translateY(-6px) scale(.965)}to{opacity:1;transform:none}}
@keyframes iskyOut{from{opacity:1;transform:none}to{opacity:0;transform:translateY(-4px) scale(.975)}}
@keyframes iskyRise{from{opacity:0;transform:translateY(8px)}}
@keyframes iskySheen{to{transform:translateX(130%)}}
@keyframes iskySway{0%,100%{transform:rotate(0)}30%{transform:rotate(-8deg)}65%{transform:rotate(6deg)}}
#ingSkyPop .isky-rise{animation:iskyRise .38s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i,0) * 24ms + 40ms)}
#ingSkyPop.isky-drawn .isky-rise{animation:none}

/* the Latin date and the season, as the masthead writes them */
#ingSkyPop .isky-motto{margin:1px 4px 9px;font:600 10px/1.45 var(--serif,Georgia,serif);letter-spacing:.22em;text-transform:uppercase;color:var(--sy-icon);overflow-wrap:anywhere}
/* the face of the day: its medallion, the time, the date, the line that greets the day and the season's line, washed in the worn sky's colour */
#ingSkyPop .isky-face{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;column-gap:14px;row-gap:5px;padding:14px 15px 13px;border-radius:15px;
  background:radial-gradient(130% 95% at 0% 0%,rgba(var(--t-rgb),.15),rgba(var(--t-rgb),0) 62%),var(--sy-face-base);box-shadow:var(--sy-face-edge)}
#ingSkyPop .isky-face[data-sky="none"]{--t-rgb:106,63,181}
body[data-theme="night"] #ingSkyPop .isky-face{background:radial-gradient(130% 95% at 0% 0%,rgba(var(--t-glow),.14),rgba(var(--t-glow),0) 62%),var(--sy-face-base)}
#ingSkyPop .isky-fw{min-width:0}
#ingSkyPop .isky-time{font:600 31px/1 var(--serif,Georgia,serif);letter-spacing:.02em;color:var(--sy-ink);font-variant-numeric:lining-nums tabular-nums}
#ingSkyPop .isky-date{margin-top:5px;font-size:12.5px;line-height:1.35;color:var(--sy-sub);overflow-wrap:anywhere}
#ingSkyPop .isky-greet{grid-column:1/-1;margin:6px 0 0;font:600 15px/1.4 var(--serif,Georgia,serif);color:var(--sy-ink);overflow-wrap:anywhere}
#ingSkyPop .isky-vibe{grid-column:1/-1;margin:0;font:italic 500 14px/1.5 var(--serif,Georgia,serif);color:var(--sy-icon);overflow-wrap:anywhere}

/* the medallions: a fine champagne rim round a face in the sky's own colours, its sign drawn in the sky's own colour */
#ingSkyPop .isky-medal{position:relative;display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%;overflow:hidden;color:var(--t-glyph);
  background:radial-gradient(circle at 50% 28%,var(--t-hi) 0%,var(--t-top) 46%,var(--t-edge) 100%);box-shadow:var(--sy-rim);
  transition:transform .3s cubic-bezier(.34,1.5,.64,1),box-shadow .22s ease}
#ingSkyPop .isky-medal.isky-big{width:54px;height:54px}
#ingSkyPop .isky-glyph{display:grid;place-items:center;width:56%;height:56%;font-style:normal;transform-origin:50% 60%}
#ingSkyPop .isky-glyph svg{width:100%;height:100%;display:block}
#ingSkyPop .isky-glyph .isky-bolt{stroke:var(--t-acc)}
#ingSkyPop .isky-medal::after{content:"";position:absolute;inset:-35%;background:var(--sy-sheen);transform:translateX(-130%);pointer-events:none}

/* ---------- the keys ---------- */
#ingSkyPop button{-webkit-tap-highlight-color:transparent}
#ingSkyPop:focus{outline:none}
#ingSkyPop .isky-row:focus-visible,#ingSkyPop .isky-tile:focus-visible,#ingSkyPop .isky-opt:focus-visible,#ingSkyPop .isky-fold>summary:focus-visible,#ingSkyPop .isky-done:focus-visible,
#ingSkyPop .isky-x:focus-visible,#ingSkyPop .isky-small:focus-visible,#ingSkyPop .isky-lines>summary:focus-visible{outline:2px solid var(--sy-ring);outline-offset:2px}

/* rows (Open Vesta, the folds, the line for each shape, the switch): calm at rest; under the pointer they rise on a pearl face, lean
   a little toward the pointer, a champagne edge glints and their sign moves; pressed, they seat */
#ingSkyPop .isky-row,#ingSkyPop .isky-fold>summary,#ingSkyPop .isky-lines>summary,#ingSkyPop .isky-sw{background:transparent;box-shadow:0 0 0 0 rgba(0,0,0,0);transform:none;
  transition:transform .26s cubic-bezier(.34,1.4,.64,1),box-shadow .22s ease}
#ingSkyPop .isky-row:hover,#ingSkyPop .isky-fold>summary:hover,#ingSkyPop .isky-lines>summary:hover,#ingSkyPop .isky-sw:hover{background:var(--sy-key-hi);box-shadow:var(--sy-key-up);
  transform:perspective(800px) translateY(-2px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg))}
#ingSkyPop .isky-row:active,#ingSkyPop .isky-fold>summary:active,#ingSkyPop .isky-lines>summary:active,#ingSkyPop .isky-sw:active{background:var(--sy-key);box-shadow:var(--sy-key-down);
  transform:perspective(800px) translateY(1px);transition-duration:.08s}
#ingSkyPop .isky-row{display:flex;align-items:center;gap:10px;width:100%;margin:9px 0 2px;padding:9px 11px;border:0;border-radius:12px;
  color:var(--sy-ink);font:600 13.5px/1.25 var(--sans,system-ui,sans-serif);text-align:left;cursor:pointer}
#ingSkyPop .isky-row svg{flex:none;width:18px;height:18px;color:var(--sy-icon);transition:transform .5s cubic-bezier(.34,1.5,.64,1)}
#ingSkyPop .isky-row:hover svg{transform:rotate(-28deg) scale(1.14)}
#ingSkyPop .isky-row .isky-left{margin-left:auto;font-weight:500;font-size:12.5px;color:var(--sy-sub);font-variant-numeric:tabular-nums}

#ingSkyPop .isky-part{display:grid;gap:7px;padding:10px 0 4px}
#ingSkyPop .isky-gh{margin:2px 4px 0;font:700 10.5px/1.3 var(--sans,system-ui,sans-serif);letter-spacing:.12em;text-transform:uppercase;color:var(--sy-hush)}
#ingSkyPop .isky-tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
#ingSkyPop .isky-cell{position:relative;display:grid;min-width:0}

/* the skies: each raised on its own colour; under the pointer it rises, leans toward the pointer and its light follows the pointer */
#ingSkyPop .isky-tile{position:relative;isolation:isolate;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-width:0;width:100%;
  padding:10px 3px 8px;border:0;border-radius:13px;background:linear-gradient(180deg,var(--t-top),var(--t-bot));color:var(--t-ink);text-align:center;cursor:pointer;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9),inset 0 -2px 0 rgba(var(--t-rgb),.13),0 0 0 1px rgba(var(--t-rgb),.22),0 2px 0 rgba(var(--t-rgb),.22),0 5px 10px -5px rgba(var(--t-rgb),.42);
  transform:none;transition:transform .28s cubic-bezier(.34,1.4,.64,1),box-shadow .24s ease}
#ingSkyPop .isky-tile::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .25s ease;
  background:radial-gradient(85% 70% at var(--mx,50%) var(--my,0%),rgba(255,255,255,.8),rgba(255,255,255,0) 72%)}
#ingSkyPop .isky-tile:hover{transform:perspective(520px) translateY(-3px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
  box-shadow:inset 0 1px 0 #ffffff,inset 0 -2px 0 rgba(var(--t-rgb),.15),0 0 0 1px rgba(var(--t-rgb),.38),0 4px 0 rgba(var(--t-rgb),.18),0 14px 22px -9px rgba(var(--t-rgb),.56)}
#ingSkyPop .isky-tile:hover::before,#ingSkyPop .isky-tile:focus-visible::before{opacity:1}
#ingSkyPop .isky-tile:active{transform:perspective(520px) translateY(1px);transition-duration:.08s;
  box-shadow:inset 0 2px 4px rgba(var(--t-rgb),.28),0 0 0 1px rgba(var(--t-rgb),.32),0 1px 0 rgba(var(--t-rgb),.14)}
#ingSkyPop .isky-tile[aria-pressed="true"]{transform:translateY(-1px);
  box-shadow:0 0 0 2px var(--t-glyph),0 0 0 4.5px rgba(var(--t-rgb),.16),inset 0 1px 0 rgba(255,255,255,.9),inset 0 -2px 0 rgba(var(--t-rgb),.15),0 3px 0 rgba(var(--t-rgb),.22),0 9px 16px -7px rgba(var(--t-rgb),.5)}
#ingSkyPop .isky-tile[aria-pressed="true"]:hover{transform:perspective(520px) translateY(-3px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
  box-shadow:0 0 0 2px var(--t-glyph),0 0 0 4.5px rgba(var(--t-rgb),.2),inset 0 1px 0 #ffffff,inset 0 -2px 0 rgba(var(--t-rgb),.15),0 4px 0 rgba(var(--t-rgb),.2),0 15px 24px -9px rgba(var(--t-rgb),.58)}
#ingSkyPop .isky-tile[aria-pressed="true"]:active{transform:perspective(520px) translateY(1px);box-shadow:0 0 0 2px var(--t-glyph),inset 0 2px 4px rgba(var(--t-rgb),.28),0 1px 0 rgba(var(--t-rgb),.14)}
body[data-theme="night"] #ingSkyPop .isky-tile{box-shadow:inset 0 1px 0 rgba(255,255,255,.09),inset 0 -2px 0 rgba(0,0,0,.34),0 0 0 1px rgba(var(--t-glow),.16),0 2px 0 rgba(0,0,0,.5),0 6px 12px -5px rgba(0,0,0,.6)}
body[data-theme="night"] #ingSkyPop .isky-tile::before{background:radial-gradient(85% 70% at var(--mx,50%) var(--my,0%),rgba(var(--t-glow),.3),rgba(var(--t-glow),0) 72%)}
body[data-theme="night"] #ingSkyPop .isky-tile:hover{box-shadow:inset 0 1px 0 rgba(255,255,255,.12),inset 0 -2px 0 rgba(0,0,0,.36),0 0 0 1px rgba(var(--t-glow),.4),0 4px 0 rgba(0,0,0,.5),
  0 15px 24px -9px rgba(0,0,0,.74),0 0 20px -6px rgba(var(--t-glow),.36)}
body[data-theme="night"] #ingSkyPop .isky-tile:active{box-shadow:inset 0 2px 4px rgba(0,0,0,.5),0 0 0 1px rgba(var(--t-glow),.3)}
body[data-theme="night"] #ingSkyPop .isky-tile[aria-pressed="true"]{box-shadow:0 0 0 2px rgba(var(--t-glow),.9),0 0 0 4.5px rgba(var(--t-glow),.16),inset 0 1px 0 rgba(255,255,255,.1),inset 0 -2px 0 rgba(0,0,0,.34),
  0 3px 0 rgba(0,0,0,.5),0 10px 18px -7px rgba(0,0,0,.66)}
body[data-theme="night"] #ingSkyPop .isky-tile[aria-pressed="true"]:hover{box-shadow:0 0 0 2px rgba(var(--t-glow),.95),0 0 0 4.5px rgba(var(--t-glow),.22),inset 0 1px 0 rgba(255,255,255,.12),0 4px 0 rgba(0,0,0,.5),
  0 15px 24px -9px rgba(0,0,0,.74),0 0 20px -6px rgba(var(--t-glow),.38)}
body[data-theme="night"] #ingSkyPop .isky-tile[aria-pressed="true"]:active{box-shadow:0 0 0 2px rgba(var(--t-glow),.9),inset 0 2px 4px rgba(0,0,0,.5)}
#ingSkyPop .isky-tile:hover .isky-medal{transform:translateY(-1px) scale(1.07)}
#ingSkyPop .isky-tile[aria-pressed="true"] .isky-medal{box-shadow:0 0 0 1.5px var(--t-glyph),0 0 0 3px rgba(255,255,255,.95),0 0 0 4px rgba(var(--t-rgb),.32),0 3px 7px -2px rgba(var(--t-rgb),.45)}
body[data-theme="night"] #ingSkyPop .isky-tile[aria-pressed="true"] .isky-medal{box-shadow:0 0 0 1.5px var(--t-glyph),0 0 0 3px rgba(22,15,32,.92),0 0 0 4px rgba(var(--t-glow),.3),0 3px 8px -2px rgba(0,0,0,.62)}
#ingSkyPop .isky-tt{display:flex;flex-direction:column;align-items:center;gap:1px;max-width:100%;min-width:0}
#ingSkyPop .isky-tt b{font:600 12.5px/1.15 var(--serif,Georgia,serif);letter-spacing:.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%;color:var(--t-ink)}
#ingSkyPop .isky-tt small{font-size:10.5px;line-height:1.2;color:var(--t-sub);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
#ingSkyPop .isky-tile:hover .isky-medal::after,#ingSkyPop .isky-tile:focus-visible .isky-medal::after{animation:iskySheen .9s ease forwards}
#ingSkyPop .isky-tile:hover .isky-glyph,#ingSkyPop .isky-tile:focus-visible .isky-glyph{animation:iskySway 1.1s ease-in-out}

/* the × that removes a sky: a small raised pearl button that grows under the pointer */
#ingSkyPop .isky-x{position:absolute;top:-5px;right:-4px;z-index:2;display:grid;place-items:center;width:20px;height:20px;padding:0;border:0;border-radius:50%;cursor:pointer;
  background:var(--sy-key);color:var(--sy-hush);box-shadow:var(--sy-key-rest);
  opacity:0;transform:scale(.8);transition:opacity .15s ease,transform .2s cubic-bezier(.34,1.5,.64,1),color .15s ease,box-shadow .15s ease}
#ingSkyPop .isky-x svg{display:block;width:9px;height:9px}
#ingSkyPop .isky-cell:hover .isky-x,#ingSkyPop .isky-cell:focus-within .isky-x{opacity:1;transform:none}
@supports selector(:has(a)){#ingSkyPop .isky-cell:focus-within .isky-x{opacity:0;transform:scale(.8)}
  #ingSkyPop .isky-cell:hover .isky-x,#ingSkyPop .isky-cell:has(:focus-visible) .isky-x{opacity:1;transform:none}}
#ingSkyPop .isky-cell .isky-x:hover{color:var(--sy-x);box-shadow:var(--sy-key-up);transform:scale(1.14)}
#ingSkyPop .isky-cell .isky-x:active{box-shadow:var(--sy-key-down);transform:scale(.96)}
@media (pointer:coarse){#ingSkyPop .isky-x{opacity:1 !important;transform:none !important}}
#ingSkyPop .isky-tip{margin:1px 4px 0;font-size:11.5px;line-height:1.45;color:var(--sy-hush)}

/* small keys and chips: a raised pearl face; the chosen chip raised in Ingenium's violet */
#ingSkyPop .isky-small,#ingSkyPop .isky-opt{border:0;border-radius:999px;background:var(--sy-key);box-shadow:var(--sy-key-rest);color:var(--sy-ink);cursor:pointer;transform:none;
  transition:transform .24s cubic-bezier(.34,1.45,.64,1),box-shadow .2s ease,color .2s ease}
#ingSkyPop .isky-small{justify-self:start;padding:6px 13px;font:600 12px/1.2 var(--sans,system-ui,sans-serif)}
#ingSkyPop .isky-opt{padding:6px 12px;font:600 12px/1.25 var(--sans,system-ui,sans-serif)}
#ingSkyPop .isky-small:hover,#ingSkyPop .isky-opt:hover{background:var(--sy-key-hi);box-shadow:var(--sy-key-up);
  transform:perspective(500px) translateY(-2px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg))}
#ingSkyPop .isky-small:active,#ingSkyPop .isky-opt:active{background:var(--sy-key);box-shadow:var(--sy-key-down);transform:perspective(500px) translateY(1px);transition-duration:.08s}
#ingSkyPop .isky-opt[aria-checked="true"]{background:var(--sy-on);color:var(--sy-on-ink);box-shadow:var(--sy-on-rest);transform:translateY(-1px)}
#ingSkyPop .isky-opt[aria-checked="true"]:hover{background:var(--sy-on);box-shadow:var(--sy-on-up);transform:perspective(500px) translateY(-2.5px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg))}
#ingSkyPop .isky-opt[aria-checked="true"]:active{background:var(--sy-on);box-shadow:var(--sy-on-down);transform:perspective(500px) translateY(1px)}

/* the folds: your own sky, the season and the place, the shape of today */
#ingSkyPop .isky-fold{border-top:1px solid var(--sy-rule);margin:0}
#ingSkyPop .isky-fold:first-of-type{margin-top:6px}
#ingSkyPop .isky-fold>summary{display:flex;align-items:center;gap:8px;margin:4px 0;padding:9px 10px;border-radius:11px;list-style:none;cursor:pointer;
  font:600 13.5px/1.3 var(--sans,system-ui,sans-serif);color:var(--sy-ink)}
#ingSkyPop .isky-fold>summary::-webkit-details-marker{display:none}
#ingSkyPop .isky-fold>summary::marker{content:""}
#ingSkyPop .isky-fold>summary .isky-chev{margin-left:auto;width:14px;height:14px;color:var(--sy-hush);transition:transform .3s cubic-bezier(.34,1.5,.64,1),color .2s ease}
#ingSkyPop .isky-fold>summary:hover .isky-chev{transform:translateX(3px);color:var(--sy-icon)}
#ingSkyPop .isky-fold[open]>summary .isky-chev{transform:rotate(90deg)}
#ingSkyPop .isky-fold[open]>summary:hover .isky-chev{transform:rotate(90deg) translateX(3px);color:var(--sy-icon)}
#ingSkyPop .isky-fold>summary .isky-now{font-weight:500;font-size:12px;color:var(--sy-sub);margin-left:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
#ingSkyPop .isky-in{display:grid;gap:6px;padding:2px 10px 12px}
#ingSkyPop .isky-l{display:block;margin-top:6px;font:600 11.5px/1.3 var(--sans,system-ui,sans-serif);color:var(--sy-hush)}
#ingSkyPop .isky-seg{display:flex;flex-wrap:wrap;gap:6px;padding:1px 0 3px}
#ingSkyPop .isky-field{width:100%;min-width:0;padding:7px 10px;border:1px solid var(--sy-field-edge);border-radius:10px;background:var(--sy-field);color:var(--sy-ink);
  font:500 13px/1.3 var(--sans,system-ui,sans-serif);box-shadow:inset 0 1px 2px rgba(0,0,0,.06);transition:box-shadow .2s ease,border-color .2s ease,transform .24s cubic-bezier(.34,1.45,.64,1)}
#ingSkyPop .isky-field:hover{border-color:rgba(193,162,101,.8);box-shadow:inset 0 1px 2px rgba(0,0,0,.04),0 6px 12px -7px rgba(40,28,14,.32);transform:translateY(-1px)}
body[data-theme="night"] #ingSkyPop .isky-field:hover{border-color:rgba(224,201,155,.6);box-shadow:inset 0 1px 2px rgba(0,0,0,.2),0 7px 14px -7px rgba(0,0,0,.6)}
#ingSkyPop .isky-field::placeholder{color:var(--sy-hush);opacity:1}
#ingSkyPop .isky-field:focus{outline:2px solid var(--sy-ring);outline-offset:1px;transform:none}
select.isky-field{cursor:pointer}
body[data-theme="night"] select.isky-field option,body[data-theme="night"] select.isky-field optgroup{background:#221b2e;color:#f3eefb}
#ingSkyPop .isky-pair{display:flex;gap:6px;align-items:center}
#ingSkyPop .isky-pair .isky-field{flex:1}
#ingSkyPop .isky-lines{margin-top:4px}
#ingSkyPop .isky-lines>summary{display:block;cursor:pointer;font:600 12.5px/1.3 var(--sans,system-ui,sans-serif);color:var(--sy-ink);padding:6px 8px;margin:0 -8px;border-radius:9px;list-style:none}
#ingSkyPop .isky-lines>summary::-webkit-details-marker{display:none}
#ingSkyPop .isky-lines>summary::before{content:"+";display:inline-block;width:14px;color:var(--sy-icon);font-weight:700;transition:transform .3s cubic-bezier(.34,1.5,.64,1)}
#ingSkyPop .isky-lines>summary:hover::before{transform:scale(1.3)}
#ingSkyPop .isky-lines[open]>summary::before{content:"−"}
#ingSkyPop .isky-line{display:grid;gap:3px;margin-top:7px;font:600 11.5px/1.3 var(--sans,system-ui,sans-serif);color:var(--sy-hush)}

/* the sky's hold on the look: a switch, its knob rising under the pointer */
#ingSkyPop .isky-look{display:grid;gap:4px;border-top:1px solid var(--sy-rule);padding:10px 2px 4px}
#ingSkyPop .isky-sw{position:relative;display:flex;align-items:center;gap:10px;padding:8px 8px;border-radius:12px;cursor:pointer;font:600 13px/1.35 var(--sans,system-ui,sans-serif);color:var(--sy-ink)}
#ingSkyPop .isky-look .isky-tip{margin:0 8px}
#ingSkyPop .isky-sw input{position:absolute;opacity:0;width:1px;height:1px;margin:0}
#ingSkyPop .isky-track{position:relative;flex:none;width:36px;height:21px;border-radius:999px;background:var(--sy-track);box-shadow:inset 0 1px 2px rgba(0,0,0,.2);transition:background .2s ease}
#ingSkyPop .isky-track::after{content:"";position:absolute;top:2.5px;left:2.5px;width:16px;height:16px;border-radius:50%;background:var(--sy-knob);box-shadow:0 1px 3px rgba(0,0,0,.3);
  transition:transform .28s cubic-bezier(.34,1.45,.64,1),box-shadow .2s ease}
#ingSkyPop .isky-sw input:checked+.isky-track{background:var(--sy-track-on)}
#ingSkyPop .isky-sw input:checked+.isky-track::after{transform:translateX(15px)}
#ingSkyPop .isky-sw:hover .isky-track::after{transform:scale(1.1);box-shadow:0 2px 5px rgba(0,0,0,.34)}
#ingSkyPop .isky-sw:hover input:checked+.isky-track::after{transform:translateX(15px) scale(1.1)}
#ingSkyPop .isky-sw input:focus-visible+.isky-track{outline:2px solid var(--sy-ring);outline-offset:2px}
#ingSkyPop .isky-foot{display:flex;justify-content:flex-end;padding:10px 4px 2px}
#ingSkyPop .isky-done{position:relative;overflow:hidden;padding:8px 22px;border:0;border-radius:999px;background:var(--sy-on);color:var(--sy-on-ink);box-shadow:var(--sy-on-rest);
  font:700 13px/1.2 var(--sans,system-ui,sans-serif);cursor:pointer;transform:none;transition:transform .24s cubic-bezier(.34,1.45,.64,1),box-shadow .2s ease}
#ingSkyPop .isky-done::after{content:"";position:absolute;inset:-40% -25%;background:linear-gradient(115deg,rgba(255,255,255,0) 40%,rgba(255,255,255,.36) 50%,rgba(255,255,255,0) 60%);
  transform:translateX(-130%);pointer-events:none}
#ingSkyPop .isky-done:hover{box-shadow:var(--sy-on-up);transform:perspective(500px) translateY(-2px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg))}
#ingSkyPop .isky-done:hover::after{animation:iskySheen .8s ease forwards}
#ingSkyPop .isky-done:active{box-shadow:var(--sy-on-down);transform:perspective(500px) translateY(1px);transition-duration:.08s}

/* the time in the top bar wears the sky's small sign, in the sky's own colour, while a sky is worn */
#clockPill .isky-cg{display:inline-grid;place-items:center;width:15px;height:15px;margin:0 5px 0 -2px;vertical-align:-3px;color:var(--accent,#6a3fb5)}
#clockPill .isky-cg[hidden]{display:none}
#clockPill .isky-cg svg{width:100%;height:100%;display:block}
#clockPill .isky-cg[data-sky="sunny"]{color:#9c5f0c}#clockPill .isky-cg[data-sky="windy"]{color:#1f7064}#clockPill .isky-cg[data-sky="gloomy"]{color:#58534c}
#clockPill .isky-cg[data-sky="rainy"]{color:#265ea1}#clockPill .isky-cg[data-sky="stormy"]{color:#313f5b}#clockPill .isky-cg[data-sky="hot"]{color:#a83e18}
#clockPill .isky-cg[data-sky="night"]{color:#283673}#clockPill .isky-cg[data-sky="calm"]{color:#386848}#clockPill .isky-cg[data-sky="cosy"]{color:#913350}
#clockPill .isky-cg[data-sky="stormy"] .isky-bolt{stroke:#a86f05}
body[data-theme="night"] #clockPill .isky-cg{color:#cdb6f5}
body[data-theme="night"] #clockPill .isky-cg[data-sky="sunny"]{color:#f4c35c}body[data-theme="night"] #clockPill .isky-cg[data-sky="windy"]{color:#85dcc8}
body[data-theme="night"] #clockPill .isky-cg[data-sky="gloomy"]{color:#d0cbc2}body[data-theme="night"] #clockPill .isky-cg[data-sky="rainy"]{color:#92c1f4}
body[data-theme="night"] #clockPill .isky-cg[data-sky="stormy"]{color:#a9bddc}body[data-theme="night"] #clockPill .isky-cg[data-sky="hot"]{color:#ff9f75}
body[data-theme="night"] #clockPill .isky-cg[data-sky="night"]{color:#e6ebff}body[data-theme="night"] #clockPill .isky-cg[data-sky="calm"]{color:#a3d6b3}
body[data-theme="night"] #clockPill .isky-cg[data-sky="cosy"]{color:#f5a9c0}
body[data-theme="night"] #clockPill .isky-cg[data-sky="stormy"] .isky-bolt{stroke:#ffd36b}

@media (max-width:430px){#ingSkyPop .isky-tiles{grid-template-columns:repeat(3,minmax(0,1fr))}#ingSkyPop .isky-time{font-size:28px}}
@media (prefers-reduced-motion:reduce){#ingSkyPop.isky-open,#ingSkyPop.isky-shut,#ingSkyPop .isky-rise,#ingSkyPop .isky-medal::after,#ingSkyPop .isky-glyph,#ingSkyPop .isky-done::after{animation:none !important}
  #ingSkyPop .isky-row,#ingSkyPop .isky-tile,#ingSkyPop .isky-opt,#ingSkyPop .isky-small,#ingSkyPop .isky-fold>summary,#ingSkyPop .isky-lines>summary,#ingSkyPop .isky-sw,
  #ingSkyPop .isky-done,#ingSkyPop .isky-x,#ingSkyPop .isky-medal,#ingSkyPop .isky-field,#ingSkyPop .isky-row svg{transition:none;transform:none !important}
  #ingSkyPop .isky-chev,#ingSkyPop .isky-track::after,#ingSkyPop .isky-lines>summary::before{transition:none}}
/* Minimal motion and Calm support: nothing moves (a key still rises in light and shadow); the switch's knob and an open fold's arrow keep their place */
body[data-motion="minimal"] #ingSkyPop.isky-open,body[data-motion="minimal"] #ingSkyPop.isky-shut,body[data-motion="minimal"] #ingSkyPop .isky-rise,
body[data-motion="minimal"] #ingSkyPop .isky-medal::after,body[data-motion="minimal"] #ingSkyPop .isky-glyph,body[data-motion="minimal"] #ingSkyPop .isky-done::after,
body.calm #ingSkyPop.isky-open,body.calm #ingSkyPop .isky-rise,body.calm #ingSkyPop .isky-medal::after,body.calm #ingSkyPop .isky-glyph,body.calm #ingSkyPop .isky-done::after{animation:none !important}
body[data-motion="minimal"] #ingSkyPop .isky-row,body[data-motion="minimal"] #ingSkyPop .isky-tile,body[data-motion="minimal"] #ingSkyPop .isky-opt,
body[data-motion="minimal"] #ingSkyPop .isky-small,body[data-motion="minimal"] #ingSkyPop .isky-fold>summary,body[data-motion="minimal"] #ingSkyPop .isky-lines>summary,
body[data-motion="minimal"] #ingSkyPop .isky-sw,body[data-motion="minimal"] #ingSkyPop .isky-done,body[data-motion="minimal"] #ingSkyPop .isky-x,
body[data-motion="minimal"] #ingSkyPop .isky-medal,body[data-motion="minimal"] #ingSkyPop .isky-field,body[data-motion="minimal"] #ingSkyPop .isky-row svg{transition:none;transform:none !important}
body[data-motion="minimal"] #ingSkyPop .isky-chev,body[data-motion="minimal"] #ingSkyPop .isky-track::after,body[data-motion="minimal"] #ingSkyPop .isky-lines>summary::before{transition:none}
</style>
<script>
(function r462(){"use strict";
var W=window,D=document;if(W.__r462)return;W.__r462=1;
function L(){return W.IngLang||null;}
function T(s){try{var l=L();return l&&typeof l.t==="function"?l.t(s):s;}catch(e){return s;}}
function lg(){try{var l=L();return l&&l.lang?l.lang():"en";}catch(e){return "en";}}
function loc(){try{var l=L();return l&&l.loc?l.loc():"en-GB";}catch(e){return "en-GB";}}
function snd(r,o){try{if(W.IngSound&&IngSound.play)IngSound.play(r,o||{});}catch(e){}}
function reduced(){try{return W.matchMedia("(prefers-reduced-motion: reduce)").matches||D.body.getAttribute("data-motion")==="minimal"||D.body.classList.contains("calm");}catch(e){return false;}}
function ST(){return W.state&&typeof W.state==="object"?W.state:null;}
function save(){try{if(typeof W.saveState==="function")W.saveState();}catch(e){}}
/* everything the sky keeps lives in one place of Ingenium's own settings (state.sky), so it is saved, backed up and carried with them */
function SK(){var s=ST();if(!s)return {};var k=s.sky;if(!k||typeof k!=="object"||Array.isArray(k))k=s.sky={};return k;}
function el(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function att(e,o){for(var k in o)if(o[k]!=null)e.setAttribute(k,String(o[k]));return e;}
function own_(e){e.setAttribute("data-no-lang","");e.setAttribute("translate","no");return e;}   /* her own words, names and figures: never translated */

/* ---------- the skies and their medallions (Clavis's drawings, kept here as Ingenium's own) ---------- */
var G={
  sunny:'<circle cx="12" cy="12" r="3.8"/><path d="M12 3.2v2.1M12 18.7v2.1M3.2 12h2.1M18.7 12h2.1M5.8 5.8l1.5 1.5M16.7 16.7l1.5 1.5M5.8 18.2l1.5-1.5M16.7 7.3l1.5-1.5"/>',
  windy:'<path d="M3.5 9h10a2.6 2.6 0 1 0-2.6-2.6"/><path d="M3.5 13h14.2a2.6 2.6 0 1 1-2.6 2.6"/><path d="M3.5 17h6.5"/>',
  gloomy:'<path d="M7.2 18.5h9.6a3.9 3.9 0 0 0 .5-7.8 5.4 5.4 0 0 0-10.4 1.3 3.3 3.3 0 0 0 .3 6.5z"/>',
  rainy:'<path d="M7.2 14.6h9.6a3.6 3.6 0 0 0 .4-7.2 5 5 0 0 0-9.6 1.2 3 3 0 0 0-.4 6z"/><path d="M8.6 17.6l-.9 2.2M12.4 17.6l-.9 2.2M16.2 17.6l-.9 2.2"/>',
  stormy:'<path d="M7.2 14.2h9.6a3.6 3.6 0 0 0 .4-7.2 5 5 0 0 0-9.6 1.2 3 3 0 0 0-.4 6z"/><path class="isky-bolt" d="M12.8 14.2l-2.1 3.4h2.8l-2 3.6"/>',
  hot:'<path d="M10.2 4.8a1.8 1.8 0 0 1 3.6 0v8.6a3.9 3.9 0 1 1-3.6 0z"/><path d="M12 9.4v5.6"/><path d="M17.6 6.2h2.2M17.6 9.2h1.6M17.6 12.2h2.2"/>',
  night:'<path d="M15.2 4.4a7.6 7.6 0 1 0 4.4 12.9 6.4 6.4 0 0 1-4.4-12.9z"/><path d="M18.4 3.6v2.2M17.3 4.7h2.2"/>',
  clear:'<circle cx="12" cy="12" r="7.4" stroke-dasharray="2.3 2.7"/><circle cx="12" cy="12" r="1.2"/>'};
var MG={bright:G.sunny,dark:G.night,
  calm:'<path d="M3.5 10c2 0 2-1.6 4.2-1.6S9.9 10 12 10s2.1-1.6 4.2-1.6S18.4 10 20.5 10"/><path d="M3.5 14.6c2 0 2-1.6 4.2-1.6s2.2 1.6 4.3 1.6 2.1-1.6 4.2-1.6 2.2 1.6 4.3 1.6"/>',
  cosy:'<path d="M8 4.6h8l2.3 6.6H5.7z"/><path d="M12 11.2v6.6"/><path d="M8.4 19.6h7.2"/>'};
var VESTA='<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>';
var CHEV='<path d="M9 6l6 6-6 6"/>',XMARK='<path d="M7 7l10 10M17 7L7 17"/>';
function svg(p,w){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+(w||1.6)+'" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+p+'</svg>';}
function medal(p,cls){var m=el("span","isky-medal"+(cls?" "+cls:""));m.setAttribute("aria-hidden","true");m.innerHTML='<i class="isky-glyph">'+svg(p)+'</i>';return m;}

var IDS=["sunny","windy","gloomy","rainy","stormy","hot","night"];
/* what each sky does to the look (Carpe Diem's cdSetWeather and SKY_MOODS): its light theme is Ingenium's Day, its night theme Night */
var LOOK={sunny:{theme:"day",motion:"full"},windy:{theme:"day",motion:"full"},gloomy:{motion:"calm"},rainy:{motion:"calm"},stormy:{motion:"calm"},
  hot:{theme:"day",motion:"calm"},night:{theme:"night",motion:"calm"}};
var MOODS={bright:{theme:"day",motion:"full"},calm:{motion:"calm"},dark:{theme:"night",motion:"calm"},cosy:{theme:"night",motion:"full"}};
var NAMES={sunny:"Sunny",windy:"Windy",gloomy:"Gloomy",rainy:"Rainy",stormy:"Stormy",hot:"Hot",night:"Night"};
var MOODN={calm:"Calm",bright:"Bright",dark:"Dark",cosy:"Cosy"};
function own(){var a=SK().own;return Array.isArray(a)?a.filter(function(o){return o&&typeof o.id==="string"&&typeof o.label==="string"&&o.label;}):[];}
function ownOf(id){var a=own();for(var i=0;i<a.length;i++)if(a[i].id===id)return a[i];return null;}
function hidden(){var a=SK().hidden;return Array.isArray(a)?a.filter(function(x){return LOOK[x];}):[];}
function lookOf(id){if(!id)return null;if(LOOK[id])return LOOK[id];var o=ownOf(id);return o?(MOODS[o.mood]||MOODS.calm):null;}
function current(){var id=SK().id;return typeof id==="string"&&lookOf(id)?id:"";}
function nameOf(id){if(!id)return "";if(LOOK[id])return NAMES[id];var o=ownOf(id);return o?o.label:"";}
function isOwn(id){return !!(id&&!LOOK[id]&&ownOf(id));}
function glyphOf(id){if(LOOK[id])return G[id];var o=ownOf(id);return o?(MG[o.mood]||MG.calm):G.clear;}
/* each sky's own colours (r462-css): the seven skies by name, your own skies by their mood (Bright as Sunny, Dark as Night), no sky in pearl */
var MOODSKY={bright:"sunny",calm:"calm",dark:"night",cosy:"cosy"};
function skyOf(id){if(!id)return "none";if(LOOK[id])return id;var o=ownOf(id);return o?(MOODSKY[o.mood]||"calm"):"none";}
/* a sky's effect in a word or two, in the words of Settings (Day, Night; Full, Calm) */
function lookWords(lk){if(!lk)return ["Your own look"];var a=[];if(lk.theme)a.push(lk.theme==="night"?"Night":"Day");a.push(lk.motion==="full"?"Full":"Calm");return a;}
function lookTip(lk){if(!lk)return "";if(lk.theme==="day")return lk.motion==="full"?"Sets Day, with full motion":"Sets Day, with calm motion";
  if(lk.theme==="night")return lk.motion==="full"?"Sets Night, with full motion":"Sets Night, with calm motion";return lk.motion==="full"?"Sets full motion":"Sets calm motion";}

/* ---------- the time and the zone ---------- */
var ZONES=["Europe/London","Europe/Paris","Europe/Berlin","Europe/Moscow","America/New_York","America/Chicago","America/Denver","America/Los_Angeles",
  "America/Port-au-Prince","America/Guadeloupe","America/Martinique","America/Sao_Paulo","Asia/Kolkata","Asia/Shanghai","Asia/Tokyo","Australia/Sydney",
  "Pacific/Auckland","Africa/Johannesburg"];
var OKZ={},FMT={};
function zoneOk(z){if(!z||typeof z!=="string"||z.length>64)return false;if(z in OKZ)return OKZ[z];var ok=false;try{new Intl.DateTimeFormat("en-GB",{timeZone:z}).format(0);ok=true;}catch(e){}return (OKZ[z]=ok);}
function zone(){var z=SK().tz;return zoneOk(z)?z:"";}
function deviceZone(){try{return Intl.DateTimeFormat().resolvedOptions().timeZone||"";}catch(e){return "";}}
var ALLZ=null;function allZones(){if(ALLZ)return ALLZ;ALLZ=[];try{if(typeof Intl.supportedValuesOf==="function")ALLZ=Intl.supportedValuesOf("timeZone").filter(function(z){return typeof z==="string";});}catch(e){}return ALLZ;}
function fmtFor(z){if(z in FMT)return FMT[z];try{FMT[z]=new Intl.DateTimeFormat("en-GB",{timeZone:z,hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric"});}catch(e){FMT[z]=null;}return FMT[z];}
function partsIn(z,d){d=d||new Date();var f=z?fmtFor(z):null;
  if(f)try{var o={};f.formatToParts(d).forEach(function(p){o[p.type]=p.value;});var p={y:+o.year,mo:+o.month-1,d:+o.day,hr:(+o.hour)%24,mi:+o.minute};
    if(isFinite(p.y)&&isFinite(p.mo)&&isFinite(p.d)&&isFinite(p.hr)&&isFinite(p.mi))return p;}catch(e){}
  return {y:d.getFullYear(),mo:d.getMonth(),d:d.getDate(),hr:d.getHours(),mi:d.getMinutes()};}
function parts(d){return partsIn(zone(),d);}
function clockDate(p){return new Date(p.y,p.mo,p.d,p.hr,p.mi);}   /* a date whose own hands read the zone's hour */
function two(n){return (n<10?"0":"")+n;}
/* the time written as the top bar writes it (the device's own way), in the zone's hour */
function hmOf(p){try{return clockDate(p).toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"});}catch(e){return two(p.hr)+":"+two(p.mi);}}
function hm(){return hmOf(parts());}
function dayKey(p){p=p||parts();return p.y+"-"+two(p.mo+1)+"-"+two(p.d);}
function zoneCity(z){return String(z||"").split("/").pop().replace(/_/g," ");}
function zoneLabel(z){return String(z||"").replace(/_/g," ");}

/* ---------- the season (Carpe Diem's cdSeasonNow) ---------- */
var SEASONS=["spring","summer","autumn","winter"],LATIN={spring:"VER",summer:"AESTAS",autumn:"AVTVMNVS",winter:"HIEMS"};
var SEASONN={spring:"Spring",summer:"Summer",autumn:"Autumn",winter:"Winter"};
function season(){var s=SK().season;if(SEASONS.indexOf(s)>=0)return s;var m=parts().mo,v=(m===11||m<=1)?"winter":m<=4?"spring":m<=7?"summer":"autumn";
  if(SK().hemi==="south")v={winter:"summer",summer:"winter",spring:"autumn",autumn:"spring"}[v];return v;}

/* ---------- the country and its hemisphere (Carpe Diem's CD_SKY_COUNTRIES), with its own hour where it keeps one ---------- */
var COUNTRIES=[["GB","north","Europe/London"],["IE","north","Europe/Dublin"],["FR","north","Europe/Paris"],["HT","north","America/Port-au-Prince"],
  ["GP","north","America/Guadeloupe"],["MQ","north","America/Martinique"],["DE","north","Europe/Berlin"],["ES","north","Europe/Madrid"],["IT","north","Europe/Rome"],
  ["US","north",""],["CA","north",""],["CN","north","Asia/Shanghai"],["JP","north","Asia/Tokyo"],["IN","north","Asia/Kolkata"],["MX","north",""],
  ["EG","north","Africa/Cairo"],["NG","north","Africa/Lagos"],["RU","north",""],["NL","north","Europe/Amsterdam"],["SE","north","Europe/Stockholm"],
  ["GR","north","Europe/Athens"],["AU","south",""],["NZ","south","Pacific/Auckland"],["ZA","south","Africa/Johannesburg"],
  ["AR","south","America/Argentina/Buenos_Aires"],["CL","south","America/Santiago"],["UY","south","America/Montevideo"]];
var CN_EN={GB:"United Kingdom",IE:"Ireland",FR:"France",HT:"Haiti",GP:"Guadeloupe",MQ:"Martinique",DE:"Germany",ES:"Spain",IT:"Italy",US:"United States",
  CA:"Canada",CN:"China",JP:"Japan",IN:"India",MX:"Mexico",EG:"Egypt",NG:"Nigeria",RU:"Russia",NL:"Netherlands",SE:"Sweden",GR:"Greece",AU:"Australia",
  NZ:"New Zealand",ZA:"South Africa",AR:"Argentina",CL:"Chile",UY:"Uruguay"};
/* Kreyòl names (Clavis's); the other languages take the device's own names for countries (Intl.DisplayNames), else these English names */
var CN_HT={GB:"Wayòm Ini",IE:"Ilann",FR:"Lafrans",HT:"Ayiti",GP:"Gwadloup",MQ:"Matinik",DE:"Almay",ES:"Espay",IT:"Itali",US:"Etazini",CA:"Kanada",
  CN:"Lachin",JP:"Japon",IN:"Lend",MX:"Meksik",EG:"Ejip",NG:"Nijerya",RU:"Larisi",NL:"Peyiba",SE:"Syèd",GR:"Lagrès",AU:"Ostrali",NZ:"Nouvèl Zelann",
  ZA:"Lafrik di Sid",AR:"Ajantin",CL:"Chili",UY:"Irigwe"};
var DN=null,DNL="";
function cname(c){var l=lg();if(l==="ht")return CN_HT[c]||CN_EN[c]||c;if(l==="en")return CN_EN[c]||c;
  try{if(DNL!==loc()){DNL=loc();DN=(typeof Intl!=="undefined"&&typeof Intl.DisplayNames==="function")?new Intl.DisplayNames([loc()],{type:"region"}):null;}
    var n=DN&&DN.of(c);if(n&&n!==c)return n;}catch(e){}
  return T(CN_EN[c]||c);}
function countryOf(c){for(var i=0;i<COUNTRIES.length;i++)if(COUNTRIES[i][0]===c)return COUNTRIES[i];return null;}
function countries(){var lo=loc();return COUNTRIES.map(function(c){return [c[0],cname(c[0])];}).sort(function(a,b){try{return a[1].localeCompare(b[1],lo);}catch(e){return a[1]<b[1]?-1:1;}});}

/* ---------- the lines: the season's line for the sky, and the line that greets the day. They are Ingenium's own (her words, 29 December
   2026: "make sure that the welcome line at the top actually matches the app and is not just using Carpe Diem's greetings"): the quiet
   room, the desk and the work, never Carpe Diem's lamp, chair and page ---------- */
var VIBES={
  winter:{none:"Winter, and the days are short. Good hours for careful, unhurried work.",sunny:"Clear winter light today. Just right for thinking through the hardest part.",
    windy:"A cold wind is blowing. Stay warm, and take one question at a time.",gloomy:"Low winter cloud. Small, steady steps will add up.",
    rainy:"Cold rain outside. A good day to finish what you started.",stormy:"Wild winter weather outside. In here, the work goes on quietly.",
    hot:"Warm air in the middle of winter. Step out for a moment, then return to the work.",night:"Night falls early in winter. A quiet room, and time to think."},
  spring:{none:"Spring, and the days grow longer. A fine season for new projects.",sunny:"Spring sunshine today. Begin with the question you have been putting off.",
    windy:"A fresh spring wind. Let the ideas come, and note them before they go.",gloomy:"Cloud over the new leaves. Even a grey day moves the work forward.",
    rainy:"Rain on a spring day. Patient, careful work suits it.",stormy:"Thunder in the spring air. Keep to one task while it passes.",
    hot:"Early warmth this spring. Open a window, and make a clear plan.",night:"A calm spring night. Everything is still, and the mind is clear."},
  summer:{none:"Summer, and the days are at their longest. Make room for the work that matters most.",sunny:"Summer sun, high and bright. Start early, and keep the afternoon free.",
    windy:"A warm breeze today. Clear the desk, and the mind will follow.",gloomy:"Grey skies in summer. Cool, even light for steady work.",
    rainy:"A summer shower. Reason enough to stay with the task a little longer.",stormy:"Thunder on a summer day. It will pass. Keep to the task in hand.",
    hot:"The full heat of summer. Slow down, and keep the work light until it cools.",night:"A warm summer night. The day’s heat is gone, and the mind can settle."},
  autumn:{none:"Autumn, and the working year begins again. Time to plan the months ahead.",sunny:"Crisp autumn sunshine. Clear light for clear thinking.",
    windy:"Wind through the autumn trees. Let go of what you do not need, and keep what you do.",gloomy:"Grey autumn skies. Tidy your notes, and plan the week ahead.",
    rainy:"Rain through the autumn day. Read, take notes, and let the ideas settle.",stormy:"An autumn gale is blowing. Close the window and settle into the work.",
    hot:"A warm day in autumn. Enjoy it while it lasts, then back to the work.",night:"Dark comes early in autumn. Quiet hours for deep work."}};
function vibe(){var v=VIBES[season()]||VIBES.summer,id=current();return (LOOK[id]&&v[id])||v.none;}
/* the shape of today: Carpe Diem's day moods (proposal, reading, recovery, deadline), made Ingenium's; chosen for today, gone at midnight */
var SHAPE_IDS=["research","reading","recovery","deadline"],SHAPEN={research:"Research",reading:"Reading",recovery:"Recovery",deadline:"Deadline"};
var SHAPEL={research:"Questions lead the way today",reading:"Today is for close reading and good notes",recovery:"Today asks for a gentle pace",
  deadline:"One piece of work comes first today"},GREET="Your quiet room is ready";
function shape(){var s=SK().shape;return s&&typeof s==="object"&&s.d===dayKey()&&SHAPE_IDS.indexOf(s.v)>=0?s.v:"";}
function ownLine(k){var o=SK().lines,v=o&&typeof o==="object"?o[k]:"";return typeof v==="string"?v.replace(/\s+/g," ").trim().slice(0,120):"";}
var WITH={sunny:"in clear light",windy:"while the wind blows",gloomy:"under grey skies",rainy:"while the rain falls",stormy:"while the storm passes",
  hot:"in the warmth of the day",night:"under the stars"};

/* ---------- wearing a sky: the look it sets, and the look given back (Carpe Diem's cdSetWeather and cdWeatherPrev) ---------- */
var APPLYING=false;
function still(){var s=ST();return !!(s&&(s.motion==="minimal"||(s.support&&s.support.calm)));}
function prevOf(){var p=SK().prev;return p&&typeof p==="object"?p:null;}
/* the look from before is kept part by part (the theme, the motion): a part is kept the first time a sky changes it, and dropped when she
   sets that part herself, so letting the sky go gives back only what a sky took, and never undoes her own choice */
function wear(id){var S=SK(),s=ST(),lk=S.look===false?null:lookOf(id),ch={},p=prevOf();if(!s)return ch;
  if(lk){p=p||{};
    if(lk.theme){if(!("theme" in p))p.theme=s.theme;if(s.theme!==lk.theme){s.theme=lk.theme;ch.theme=1;}}
    if(lk.motion&&!still()){if(!("motion" in p))p.motion=s.motion;if(s.motion!==lk.motion){s.motion=lk.motion;ch.motion=1;}}   /* Minimal stays still */
    S.prev=("theme" in p||"motion" in p)?p:null;}
  else if(p){S.prev=null;
    if("theme" in p&&p.theme&&p.theme!==s.theme){s.theme=p.theme;ch.theme=1;}
    if("motion" in p&&p.motion&&p.motion!==s.motion){s.motion=p.motion;ch.motion=1;}}
  return ch;}
function setSky(id){var S=SK();id=typeof id==="string"&&lookOf(id)?id:"";S.id=id;APPLYING=true;
  try{var ch=wear(id);if((ch.theme||ch.motion)&&typeof W.applyTheme==="function")W.applyTheme();save();}
  finally{APPLYING=false;}paintPill();return id;}
/* a part of the look chosen by hand while a sky is worn is hers: letting the sky go then leaves that part as she set it */
function handCheck(){if(APPLYING)return;var s=ST(),p=prevOf(),lk=lookOf(current());if(!s||!p||!lk||SK().look===false)return;var c=false;
  if("theme" in p&&lk.theme&&s.theme!==lk.theme){delete p.theme;c=true;}
  if("motion" in p&&lk.motion&&s.motion!==lk.motion){delete p.motion;c=true;}
  if(c)SK().prev=("theme" in p||"motion" in p)?p:null;}
var _apply=W.applyTheme;
if(typeof _apply==="function"&&!_apply.__r462){W.applyTheme=function(){try{handCheck();}catch(e){}return _apply.apply(this,arguments);};W.applyTheme.__r462=1;}
function removeSky(id){var S=SK();if(LOOK[id]){var hd=hidden().slice();if(hd.indexOf(id)<0)hd.push(id);S.hidden=hd;}
  else S.own=own().filter(function(o){return o.id!==id;});
  if(S.id===id)setSky("");else save();}
function addOwn(label,mood){label=String(label==null?"":label).replace(/\s+/g," ").trim().slice(0,24);if(!label)return null;var a=own().slice();if(a.length>=24)return null;
  var o={id:"own-"+Date.now().toString(36)+Math.random().toString(36).slice(2,6),label:label,mood:MOODS[mood]?mood:"calm"};a.push(o);SK().own=a;save();return o;}

/* ---------- the live time in the top bar: it keeps the chosen zone, wears the sky's small sign, and opens the sky and the day ---------- */
function pill(){return D.getElementById("clockPill");}
function running(){try{return typeof W.pomo!=="undefined"&&W.pomo&&W.pomo.running?W.pomo:null;}catch(e){return null;}}
function wire(){var p=pill();if(!p)return null;if(p.__r462)return p;p.__r462=1;
  p.removeAttribute("onclick");p.onclick=null;att(p,{"aria-haspopup":"dialog","aria-expanded":"false"});
  var g=el("span","isky-cg");g.setAttribute("aria-hidden","true");g.hidden=true;p.insertBefore(g,p.firstChild);
  p.addEventListener("click",function(e){e.preventDefault();toggle(p);});
  p.addEventListener("pointerdown",function(e){if(e.button==null||e.button===0)snd("keys",{event:e});});
  return p;}
/* the base's own keys (Enter and Space) opened Focus: here they open the sky, and nothing else hears them */
D.addEventListener("keydown",function(e){var p=pill();if(!p||e.target!==p||(e.key!=="Enter"&&e.key!==" "))return;e.preventDefault();e.stopPropagation();toggle(p,true);},true);
/* Ingenium 9.04: the time is painted each second while Clepsydra runs, so each part below is written only when it changes. In 9.03
   the small sign's "hidden", its sky and the time's title were written again every second: each write is a change to the page, and
   every watcher of the page woke for it, at rest too (the rest check counted 50 wakes in 30 seconds besides Clepsydra's own, against
   28 in 8.99). The owner's words (28 December 2026): "Performance on every device: no heat, no fans, no battery drain, no lag". */
function paintPill(){var p=wire();if(!p)return;var id=current(),g=p.querySelector(".isky-cg");
  if(g){var sig=id?glyphOf(id):"",ds=skyOf(id);if(g.__sig!==sig){g.__sig=sig;g.innerHTML=id?svg(sig,1.9):"";}
    if(g.hidden!==!id)g.hidden=!id;if(g.getAttribute("data-sky")!==ds)g.setAttribute("data-sky",ds);}
  var t=D.getElementById("clockText"),z=zone();
  if(t&&z&&!p.hidden){var dev="";try{dev=W.supTime?W.supTime():"";}catch(e){}var cur=t.textContent||"";
    if(dev&&cur.indexOf(dev)===0){var nt=hm()+cur.slice(dev.length);if(nt!==cur)t.textContent=nt;}}
  var r=running(),tl=r?"The time, and your focus timer. Press it for the sky and the day.":"The time. Press it for the sky and the day.";
  if(p.getAttribute("title")!==tl)p.title=tl;}
var _clock=W.supClock;
if(typeof _clock==="function"&&!_clock.__r462){W.supClock=function(){var r=_clock.apply(this,arguments);try{paintPill();}catch(e){}return r;};W.supClock.__r462=1;}
/* once a minute, on the minute; a hidden window wakes it as it comes back */
var tmr=0;function schedule(){clearTimeout(tmr);var n=new Date(),ms=60000-(n.getSeconds()*1000+n.getMilliseconds())+40;
  tmr=setTimeout(function(){try{if(typeof W.supClock==="function")W.supClock();else paintPill();}catch(e){}if(isOpen())face();schedule();},ms);}
D.addEventListener("visibilitychange",function(){if(!D.hidden){try{if(typeof W.supClock==="function")W.supClock();}catch(e){}if(isOpen())face();schedule();}});

/* ---------- the panel ---------- */
var pop=null,from=null,shutT=0;
function isOpen(){return !!(pop&&!pop.hidden&&!pop.classList.contains("isky-shut"));}
var LEAN=".isky-tile,.isky-opt,.isky-small,.isky-done,.isky-row,.isky-fold>summary,.isky-lines>summary,.isky-sw",lk=null,lq=null,lf=0;
function lean(){lf=0;var k=lk,q=lq;if(!k||!q||!k.isConnected)return;var r=k.getBoundingClientRect();if(!r.width||!r.height)return;
  var x=Math.max(0,Math.min(1,(q.x-r.left)/r.width)),y=Math.max(0,Math.min(1,(q.y-r.top)/r.height)),c=k.classList,
    m=c.contains("isky-tile")?9:(c.contains("isky-opt")||c.contains("isky-small")||c.contains("isky-done"))?7:2.4;
  k.style.setProperty("--rx",((0.5-y)*m).toFixed(2)+"deg");k.style.setProperty("--ry",((x-0.5)*m).toFixed(2)+"deg");
  k.style.setProperty("--mx",(x*100).toFixed(1)+"%");k.style.setProperty("--my",(y*100).toFixed(1)+"%");}
function unlean(k){if(!k)return;["--rx","--ry","--mx","--my"].forEach(function(v){k.style.removeProperty(v);});}
function build(){if(pop)return pop;pop=el("div");pop.id="ingSkyPop";att(pop,{role:"dialog","aria-label":"The sky and the day",tabindex:"-1"});pop.hidden=true;
  D.body.appendChild(pop);
  pop.addEventListener("pointermove",function(e){if(e.pointerType!=="mouse"||reduced())return;var k=e.target.closest?e.target.closest(LEAN):null;
    if(k&&!pop.contains(k))k=null;if(k!==lk){unlean(lk);lk=k;}if(!k)return;lq={x:e.clientX,y:e.clientY};if(!lf)lf=W.requestAnimationFrame(lean);});
  pop.addEventListener("pointerleave",function(){unlean(lk);lk=null;});
  pop.addEventListener("pointerdown",function(e){var k=e.target.closest&&e.target.closest("button,summary");if(k&&(e.button==null||e.button===0))snd("keys",{event:e});});
  return pop;}
function motto(){var d=clockDate(parts()),rn=W.romanNum,ml=W.MONTHS_LA;
  if(typeof rn!=="function"||!Array.isArray(ml))return LATIN[season()];
  return rn(d.getDate())+" · "+ml[d.getMonth()]+" · "+rn(d.getFullYear())+" · "+LATIN[season()];}
var DAYN=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],MONN=["January","February","March","April","May","June","July","August","September","October","November","December"];
function dateLine(){var d=clockDate(parts()),en=DAYN[d.getDay()]+" "+d.getDate()+" "+MONN[d.getMonth()]+" "+d.getFullYear(),s=en;
  try{var l=L();if(l&&typeof l.date==="function")s=l.date(en)||en;}catch(e){}
  s=s?s.charAt(0).toUpperCase()+s.slice(1):"";var z=zone()||deviceZone();return s+(z?" · "+zoneCity(z):"");}
function greetSig(){var k=shape();return [k,k?ownLine(k):"",current(),nameOf(current())].join("|");}
function greetEl(){var g=el("p","isky-greet"),k=shape(),line=k?ownLine(k):"",id=current();g.id="iskyGreet";g.setAttribute("data-sig",greetSig());
  if(line)g.appendChild(own_(el("span",null,line)));else g.appendChild(el("span",null,k?SHAPEL[k]:GREET));
  if(id&&WITH[id]){g.appendChild(own_(el("span",null,", ")));g.appendChild(el("span",null,WITH[id]));}
  else if(id){g.appendChild(own_(el("span",null," · "+nameOf(id))));}
  return g;}
function faceEl(){var id=current(),f=el("div","isky-face isky-rise");f.id="iskyFace";f.style.setProperty("--i","1");f.setAttribute("data-sky",skyOf(id));
  f.appendChild(medal(glyphOf(id),"isky-big"));
  var fw=el("div","isky-fw");fw.appendChild(own_(att(el("div","isky-time",hm()),{id:"iskyTime"})));fw.appendChild(own_(att(el("div","isky-date",dateLine()),{id:"iskyDate"})));
  f.appendChild(fw);f.appendChild(greetEl());var v=el("p","isky-vibe",vibe());v.id="iskyVibe";v.setAttribute("data-en",vibe());f.appendChild(v);return f;}
/* each minute: only what changes is written again */
function face(){if(!pop)return;if(pop.__drawn&&pop.__sky!==current()){draw();return;}var set=function(i,v){var e=D.getElementById(i);if(e&&e.textContent!==v)e.textContent=v;};
  set("iskyTime",hm());set("iskyDate",dateLine());var m=D.getElementById("iskyMotto");if(m&&m.textContent!==motto())m.textContent=motto();
  var g=D.getElementById("iskyGreet");if(g&&g.getAttribute("data-sig")!==greetSig())g.parentNode.replaceChild(greetEl(),g);
  var v=D.getElementById("iskyVibe");if(v&&v.getAttribute("data-en")!==vibe()){v.textContent=vibe();v.setAttribute("data-en",vibe());}
  paintVesta();}
function paintVesta(){var b=D.getElementById("iskyVesta");if(!b)return;var l=b.querySelector(".isky-left"),r=running(),s="";
  if(r){var m=Math.ceil(r.remaining/60);s=r.phase==="focus"?(m+" min left"):("break, "+m+" min");}
  if(l&&l.getAttribute("data-en")!==s){l.textContent=s;l.setAttribute("data-en",s);}}
function vestaEl(){var b=el("button","isky-row isky-rise");b.type="button";b.id="iskyVesta";b.style.setProperty("--i","2");
  b.innerHTML=svg(VESTA,1.8);b.appendChild(el("span",null,"Open Vesta"));b.appendChild(el("span","isky-left"));
  b.addEventListener("click",function(){close(false);try{if(typeof W.go==="function")W.go("focus");}catch(e){}});return b;}
function tile(id,name,words,tip,glyph,on,i,remove,ownName,sky){var c=el("div","isky-cell isky-rise");c.style.setProperty("--i",String(3+i));
  var k=el("button","isky-tile");k.type="button";k.id="isky-"+(id||"none");att(k,{"aria-pressed":on?"true":"false","data-tip":tip||null,"data-sky":sky||"none"});
  k.appendChild(medal(glyph));var tt=el("span","isky-tt"),b=el("b",null,name);if(ownName)own_(b);tt.appendChild(b);
  var sm=el("small");words.forEach(function(w,j){if(j)sm.appendChild(own_(el("span",null," · ")));sm.appendChild(el("span",null,w));});tt.appendChild(sm);k.appendChild(tt);
  k.addEventListener("click",function(){var go=on&&id?"":id;setSky(go);snd(go?"confirm":"paper");draw(k.id);});
  c.appendChild(k);if(!remove)return c;
  k.addEventListener("contextmenu",function(e){e.preventDefault();removeSky(id);snd("paper");draw("iskyTiles");});
  var x=el("button","isky-x");x.type="button";att(x,{"aria-label":remove,"data-tip":remove});x.innerHTML=svg(XMARK,2.4);
  x.addEventListener("click",function(e){e.stopPropagation();removeSky(id);snd("paper");draw("iskyTiles");});c.appendChild(x);return c;}
function skiesEl(){var cur=current(),hd=hidden(),i=0,s=el("section","isky-part");s.id="iskySkies";
  s.appendChild(el("div","isky-gh","The sky"));var g=el("div","isky-tiles");g.id="iskyTiles";att(g,{role:"group","aria-label":"The sky"});
  g.appendChild(tile("","No sky",["Your own look"],"No sky: Ingenium keeps the look you set in Settings",G.clear,!cur,i++,null,false,"none"));
  IDS.forEach(function(id){if(hd.indexOf(id)>=0)return;g.appendChild(tile(id,NAMES[id],lookWords(LOOK[id]),lookTip(LOOK[id]),G[id],cur===id,i++,"Remove this sky",false,id));});
  own().forEach(function(o){var lk=MOODS[o.mood]||MOODS.calm;g.appendChild(tile(o.id,o.label,[MOODN[o.mood]||"Calm"],lookTip(lk),MG[o.mood]||MG.calm,cur===o.id,i++,"Delete this sky",true,MOODSKY[o.mood]||"calm"));});
  s.appendChild(g);s.appendChild(el("p","isky-tip","Press a sky to wear it, and press it again to let it go. Its × or a right click removes it from the list."));
  if(hd.length){var r=el("button","isky-small","Restore removed skies");r.type="button";r.id="iskyRestore";
    r.addEventListener("click",function(){SK().hidden=[];save();snd("paper");draw("iskyTiles");});s.appendChild(r);}
  return s;}
function seg(id,label,opts,val,on){var g=el("div","isky-seg");g.id=id;att(g,{role:"radiogroup","aria-label":label});
  opts.forEach(function(o){var b=el("button","isky-opt",o[1]);b.type="button";att(b,{role:"radio","aria-checked":o[0]===val?"true":"false","data-v":o[0]});
    b.addEventListener("click",function(){if(b.getAttribute("aria-checked")==="true")return;[].forEach.call(g.children,function(x){x.setAttribute("aria-checked",x===b?"true":"false");});on(o[0]);});
    g.appendChild(b);});
  g.addEventListener("keydown",function(e){if(e.key!=="ArrowRight"&&e.key!=="ArrowLeft")return;var bs=[].slice.call(g.children),i=bs.indexOf(D.activeElement);if(i<0)return;e.preventDefault();
    var j=(i+(e.key==="ArrowRight"?1:bs.length-1))%bs.length;bs[j].focus();bs[j].click();});
  return g;}
function fold(id,title,now,kids,i){var d=el("details","isky-fold isky-rise");d.id=id;d.style.setProperty("--i",String(i));if(OPEN[id])d.open=true;
  var s=el("summary");s.appendChild(el("span",null,title));if(now){var n=el("span","isky-now");n.appendChild(now);s.appendChild(n);}
  var c=el("span","isky-chev");c.innerHTML=svg(CHEV,2);s.appendChild(c);d.appendChild(s);
  var b=el("div","isky-in");kids.forEach(function(k){if(k)b.appendChild(k);});d.appendChild(b);
  d.addEventListener("toggle",function(){OPEN[id]=d.open;snd("paper");});return d;}
var OPEN={};
function ownEl(i){var mood="calm",inp=el("input","isky-field");inp.id="iskyOwnIn";att(inp,{type:"text",maxlength:"24",autocomplete:"off",spellcheck:"true",
    placeholder:"Your own sky (mist, snow…)","aria-label":"Name your own sky"});
  var add=el("button","isky-small","Add");add.type="button";add.id="iskyOwnAdd";
  function go(){var o=addOwn(inp.value,mood);if(!o){inp.focus();return;}inp.value="";setSky(o.id);snd("confirm");draw("isky-"+o.id);}
  add.addEventListener("click",go);inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();go();}});
  var row=el("div","isky-pair");row.appendChild(inp);row.appendChild(add);
  return fold("iskyOwn","Your own sky",null,[row,el("span","isky-l","Its mood"),
    seg("iskyOwnMood","Its mood",[["calm","Calm"],["bright","Bright"],["dark","Dark"],["cosy","Cosy"]],mood,function(v){mood=v;}),
    el("p","isky-tip","Calm slows the motion. Bright is Day. Dark is Night and calm. Cosy is Night.")],i);}
function whenEl(i){var S=SK(),chosen=SEASONS.indexOf(S.season)>=0;
  var sSeg=seg("iskySeason","The season",[["auto","Auto"]].concat(SEASONS.map(function(s){return [s,SEASONN[s]];})),chosen?S.season:"auto",
    function(v){SK().season=v==="auto"?"":v;save();draw("iskySeason");});
  var tip=el("p","isky-tip");tip.id="iskySeasonTip";
  if(chosen)tip.textContent="Chosen by you. Auto would follow the month and the hemisphere.";
  else{tip.appendChild(el("span",null,"Auto follows the month and the hemisphere."));tip.appendChild(own_(el("span",null," ")));tip.appendChild(el("span",null,"Now:"));
    tip.appendChild(own_(el("span",null," ")));tip.appendChild(el("span",null,SEASONN[season()]));}
  var sel=own_(el("select","isky-field"));sel.id="iskyCountry";att(sel,{"aria-label":T("The country")});
  var o0=el("option",null,T("Choose…"));o0.value="";sel.appendChild(o0);
  countries().forEach(function(c){var o=el("option",null,c[1]);o.value=c[0];sel.appendChild(o);});var oo=el("option",null,T("Other"));oo.value="other";sel.appendChild(oo);
  sel.value=CN_EN[S.country]||S.country==="other"?S.country:"";
  sel.addEventListener("change",function(){var v=sel.value,c=countryOf(v);SK().country=v;if(c)SK().hemi=c[1];save();draw("iskyCountry");});
  var hSeg=seg("iskyHemi","The hemisphere",[["north","Northern"],["south","Southern"]],S.hemi==="south"?"south":"north",function(v){SK().hemi=v;save();draw("iskyHemi");});
  var c=countryOf(S.country),use=null;
  if(c&&c[2]&&c[2]!==zone()&&zoneOk(c[2])){use=el("button","isky-small");use.type="button";use.id="iskyUseZone";
    use.appendChild(el("span",null,"Keep the time in this country"));use.appendChild(own_(el("span",null," ("+cname(c[0])+", "+hmOf(partsIn(c[2]))+")")));
    use.addEventListener("click",function(){setZone(c[2]);draw("iskyTz");});}
  var dz=deviceZone(),cur=zone(),zs=own_(el("select","isky-field"));zs.id="iskyTz";att(zs,{"aria-label":T("The time zone")});
  var od=el("option",null,T("This device")+(dz?" ("+zoneLabel(dz)+")":""));od.value="";zs.appendChild(od);
  var g1=el("optgroup");g1.label=T("Often chosen");ZONES.forEach(function(z){if(zoneOk(z)){var o=el("option",null,zoneLabel(z)+" · "+hmOf(partsIn(z)));o.value=z;g1.appendChild(o);}});zs.appendChild(g1);
  var rest=allZones().filter(function(z){return ZONES.indexOf(z)<0;});if(cur&&ZONES.indexOf(cur)<0&&rest.indexOf(cur)<0)rest.unshift(cur);
  if(rest.length){var g2=el("optgroup");g2.label=T("Every time zone");rest.forEach(function(z){var o=el("option",null,zoneLabel(z));o.value=z;g2.appendChild(o);});zs.appendChild(g2);}
  zs.value=cur;zs.addEventListener("change",function(){setZone(zs.value);draw("iskyTz");});
  var now=el("span");now.appendChild(el("span",null,SEASONN[season()]));if(cur){now.appendChild(own_(el("span",null," · "+zoneCity(cur))));}
  return fold("iskyWhen","The season and the place",now,[el("span","isky-l","The season"),sSeg,tip,
    att(el("label","isky-l","The country"),{"for":"iskyCountry"}),sel,el("span","isky-l","The hemisphere"),hSeg,
    el("p","isky-tip","The country sets the hemisphere, and the hemisphere turns the Auto season."),
    att(el("label","isky-l","The time zone"),{"for":"iskyTz"}),zs,use,el("p","isky-tip","The time in the top bar keeps this zone.")],i);}
function setZone(z){SK().tz=zoneOk(z)?z:"";save();try{if(typeof W.supClock==="function")W.supClock();}catch(e){}paintPill();}
function shapeEl(i){var k=shape();
  var sg=seg("iskyShape","The shape of today",[["","None"]].concat(SHAPE_IDS.map(function(s){return [s,SHAPEN[s]];})),k,function(v){SK().shape=v?{d:dayKey(),v:v}:{d:"",v:""};save();face();
    var n=D.querySelector("#iskyDay .isky-now");if(n){n.textContent="";if(v)n.appendChild(el("span",null,SHAPEN[v]));}});
  var rows=SHAPE_IDS.map(function(s){var inp=own_(el("input","isky-field"));inp.id="iskyLine-"+s;att(inp,{type:"text",maxlength:"120",autocomplete:"off",spellcheck:"true",
      placeholder:T(SHAPEL[s]),"aria-label":T(SHAPEN[s])});inp.value=ownLine(s);
    inp.addEventListener("input",function(){var o={},cur=SK().lines,v=inp.value.replace(/\s+/g," ").trim().slice(0,120);
      if(cur&&typeof cur==="object")for(var q in cur)if(SHAPE_IDS.indexOf(q)>=0&&typeof cur[q]==="string")o[q]=cur[q];
      if(v)o[s]=v;else delete o[s];SK().lines=o;save();face();});
    var lb=el("label","isky-line");lb.appendChild(el("span",null,SHAPEN[s]));lb.appendChild(inp);return lb;});
  var ls=el("details","isky-lines");ls.id="iskyLines";if(OPEN.iskyLines)ls.open=true;ls.addEventListener("toggle",function(){OPEN.iskyLines=ls.open;});
  ls.appendChild(el("summary",null,"Your own line for each shape of day"));ls.appendChild(el("p","isky-tip","Leave a line blank to keep the original."));rows.forEach(function(r){ls.appendChild(r);});
  var now=el("span");if(k)now.appendChild(el("span",null,SHAPEN[k]));
  return fold("iskyDay","The shape of today",now,[el("p","isky-tip","The line that greets you today. It lasts until midnight."),sg,ls],i);}
function lookEl(i){var w=el("div","isky-look isky-rise");w.style.setProperty("--i",String(i));
  var lb=el("label","isky-sw"),c=el("input");c.type="checkbox";c.id="iskyLook";c.checked=SK().look!==false;
  c.addEventListener("change",function(){SK().look=c.checked;save();setSky(current());draw("iskyLook");});
  var tr=el("span","isky-track");tr.setAttribute("aria-hidden","true");lb.appendChild(c);lb.appendChild(tr);lb.appendChild(el("span",null,"The sky sets Day or Night and the motion"));
  w.appendChild(lb);w.appendChild(el("p","isky-tip","Letting the sky go gives back the look you had. A sky never changes the motion while Motion is Minimal, and a look you choose yourself is kept."));
  return w;}
function draw(fid){if(!pop)return;var top=pop.scrollTop,act=D.activeElement,keep=fid||(act&&pop.contains(act)&&act.id)||"";
  if(pop.__drawn)pop.classList.add("isky-drawn");   /* drawn again after a choice: nothing rises a second time */
  pop.textContent="";
  var m=own_(el("div","isky-motto isky-rise",motto()));m.id="iskyMotto";m.setAttribute("aria-hidden","true");pop.appendChild(m);
  pop.appendChild(faceEl());pop.appendChild(vestaEl());pop.appendChild(skiesEl());
  var n=4+IDS.length+own().length;pop.appendChild(ownEl(n++));pop.appendChild(whenEl(n++));pop.appendChild(shapeEl(n++));pop.appendChild(lookEl(n++));
  var f=el("div","isky-foot"),d=el("button","isky-done","Done");d.type="button";d.id="iskyDone";d.addEventListener("click",function(){close(true);});f.appendChild(d);pop.appendChild(f);
  paintVesta();pop.scrollTop=top;
  if(pop.__drawn&&keep){var k=D.getElementById(keep);if(k&&pop.contains(k)){try{k.focus({preventScroll:true});}catch(e){}}}
  pop.__drawn=true;pop.__sky=current();}
/* beside the time that opened it: below it when there is room, else above it, never off the window */
function place(k){var r=k.getBoundingClientRect(),vw=W.innerWidth||D.documentElement.clientWidth,vh=W.innerHeight||D.documentElement.clientHeight;
  pop.style.maxHeight="";pop.style.visibility="hidden";pop.hidden=false;pop.classList.remove("isky-open","isky-shut");
  var h=pop.offsetHeight,w=pop.offsetWidth,below=vh-r.bottom-16,above=r.top-16,up=h>below&&above>below,room=up?above:below;
  if(h>room){pop.style.maxHeight=Math.max(220,Math.floor(room))+"px";h=pop.offsetHeight;}
  var top=up?Math.max(8,r.top-8-h):Math.min(vh-8-h,r.bottom+8),left=(r.left+r.width/2>vw/2)?r.right-w:r.left;left=Math.max(8,Math.min(vw-8-w,left));
  pop.style.top=Math.round(top)+"px";pop.style.left=Math.round(left)+"px";
  pop.style.transformOrigin=Math.round(Math.max(12,Math.min(w-12,r.left+r.width/2-left)))+"px "+(up?"100%":"0");pop.style.visibility="";}
function open(k,byKey){k=k||wire();if(!k)return;build();clearTimeout(shutT);from=k;pop.__drawn=false;pop.classList.remove("isky-drawn");OPEN={};draw();place(k);pop.scrollTop=0;
  if(!reduced()){void pop.offsetWidth;pop.classList.add("isky-open");}
  k.setAttribute("aria-expanded","true");snd("cards");
  setTimeout(function(){if(!isOpen())return;var on=byKey?(pop.querySelector('.isky-tile[aria-pressed="true"]')||pop.querySelector(".isky-tile")):pop;if(on)try{on.focus({preventScroll:true});}catch(e){}},40);}
function close(back){if(!pop||pop.hidden)return;var k=from;if(k)k.setAttribute("aria-expanded","false");
  if(back&&k&&k.isConnected)try{k.focus({preventScroll:true});}catch(e){}
  if(reduced()||pop.classList.contains("isky-shut")){pop.hidden=true;pop.classList.remove("isky-open","isky-shut");return;}
  pop.classList.remove("isky-open");void pop.offsetWidth;pop.classList.add("isky-shut");clearTimeout(shutT);
  shutT=setTimeout(function(){pop.hidden=true;pop.classList.remove("isky-shut");},160);}
function toggle(k,byKey){if(isOpen())close(true);else open(k,byKey);}
D.addEventListener("keydown",function(e){if(e.key==="Escape"&&isOpen()){e.stopPropagation();e.preventDefault();close(true);}},true);
D.addEventListener("pointerdown",function(e){if(!isOpen())return;var t=e.target,p=pill();if(t&&t.closest&&(t.closest("#ingSkyPop")||(p&&p.contains(t))))return;close(false);},true);
W.addEventListener("resize",function(){if(isOpen()&&from&&from.isConnected&&!from.hidden)place(from);else if(isOpen())close(false);});
/* another language: the panel is written again in it (its country names and its zone list are written by the panel itself) */
W.addEventListener("ing-lang",function(){if(isOpen()){draw();if(from)place(from);}paintPill();});

/* a sky set, removed or added from elsewhere while the panel is open shows in the panel at once (its colours, its line, its key) */
function fresh(r){if(isOpen())draw();return r;}
W.IngSky={open:function(){open();},close:function(){close(false);},set:function(id){return fresh(setSky(id));},current:current,name:nameOf,look:lookOf,season:season,vibe:vibe,
  time:hm,zone:zone,setZone:setZone,shape:shape,remove:function(id){return fresh(removeSky(id));},add:function(l,m){return fresh(addOwn(l,m));},ids:IDS.slice(),isOpen:isOpen};
function start(){wire();paintPill();schedule();}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
})();
</script>