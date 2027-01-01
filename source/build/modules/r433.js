<style id="r433-css">
/* ============ R433 · INSTRUMENTA: THE TOOLS OF THE STUDIO (Ingenium 8.28, Phaistos 3.19, 2 December 2026) ============
   Her words (2 December 2026): "build into Ingenium and Phaistos the ability to download tools and resources from the web ... Blender
   rendering built into Ingenium"; of the redesign: "I want every surface of the Instrumenta app to be animated and clickable and most
   importantly it must fit the theme, design and overall identity of Ingenium and Phaistos and also be cohesive with their other pages";
   then: "I really like Phaistos Instrumenta's medaillon design. I want you to further polish and refine Ingenium's 3D design and animation
   and really bring it up to par with Ingenium's other 3D animated headers such as Vocatio's compass, Lector's documents, Mentes' turret ...
   find a sleek and elegant way to incorporate Ingenium's logo as a clickable button inside of the design ... I approve of everything else
   from the previews, please make the fixes and build into the app".
   So Instrumenta opens, as the studio pages do, on the kit's own head (modules/r290.js, IngStudios.kit: hero, steps, label, the seal key,
   the frosted plate, the compass's enamel dial, the enamel settings), its instrument an astrolabe made of those same pieces: the plate for
   its mater, the dial for its face, a turning silver rete carrying the five programs in enamel settings, an alidade that swings to the one
   pointed at, and Ingenium's seal at its heart (pressed, it plays Home's flourishes). In Phaistos the head is Phaistos's own pool
   (phaistos/pool.js) with a golden disc for its instrument, mirrored in the water. Below: the four steps (Get, Check, Keep, Use) and three
   panels (the shelf, the tool, at work), every surface raised and answering the pointer. The programs are got, checked, kept, opened and
   rendered with by the computer app (desktop/app_tools_847.py, from Ingenium 8.47 and Phaistos 3.41); a phone, a tablet or a web browser says so and shows what it can.
   Ingenium 8.31 and Phaistos 3.23 (4 December 2026), the Libraries. Her words: "please download and install into Ingenium and Phaistos the
   following tools to best help you with making the 3D designs and animation graphics. Please dowload and use Poly Haven and ambientCG and also
   build it into Ingenium and Phaistos' Opes page to join Blender". So the shelf has a fourth group, Libraries: Poly Haven and ambientCG, two
   free libraries of light (HDRIs), surfaces and models for 3D scenes, both under CC0 1.0 (free for any use, with no credit needed; read on
   polyhaven.com/license and docs.ambientcg.com/license on 4 December 2026). Each is joined to Blender: its card says how its files dress a
   Blender scene and opens Blender when pressed, and Blender's own card names both. Poly Haven's list can be looked inside here, but only
   when she presses Look inside (nothing is asked of the web before): its public API (api.polyhaven.com) gives the list, its own address
   (cdn.polyhaven.com) the pictures, and each piece opens on its own page, in the app's browser, where it is downloaded. Poly Haven's API
   terms (read 4 December 2026) ask that each request name the app and that what is shown be credited: on a Mac or PC the request's
   referrer is the app's own address with /Ingenium-Opes or /Phaistos-Opes, and the window says From Poly Haven. ambientCG's list cannot be
   read by another page (it sends no Access-Control-Allow-Origin), so its keys open its own lists (ambientcg.com/list) in the app's browser.
   Nothing of hers is sent to either.
   Ingenium 8.47 and Phaistos 3.41 (13 December 2026), the computer's side and the tools of the 3D cities and their people. Her words: "Please
   also add and build all of the tools that you are using to create the real 3D word and real people and everything else into both Ingenium and
   Phaistos's Opes page and wire it everywhere". So the computer app gets, checks, keeps, opens and renders with Blender at last
   (desktop/app_tools_847.py: its makers' own build for the computer, its SHA-256 checked against their list, their signature checked on a Mac;
   Cycles and Open Image Denoise come inside it). MPFB joins the Programs: MakeHuman's people in Blender (GPL 3.0 or later, from
   extensions.blender.org), added to the Blender kept here; it rides with Blender, so the heads keep their five programs (HEADS). Sketchfab joins
   the Libraries: models and scans shared by their makers, each under its own Creative Commons licence; its search answers the app's own
   address, so it is looked inside here, on her press only, with only the words she searches for, for CC BY or CC0 pieces, each tile naming its
   maker and licence (CC BY asks that the maker be named wherever the piece is used). A getting and a render each have a Stop key now, and a
   finished render a key that shows the picture where it is kept.
   Ingenium 8.66 and Phaistos 3.60 (21 December 2026). Her words: "Please build the official Blender 4.5 LTS (the version the Citadelle was
   made with) into both Ingenium's and Phaistos's Opes page as well as any additional tools and ressources that were used." So Blender 4.5 LTS
   joins the Programs as its own copy beside Blender 5.3, got, checked, kept, opened and rendered with by the computer app
   (desktop/app_tools_866.py), with its own folder and its own settings; on an Intel Mac the Blender above is already 4.5 LTS, so its row
   points there (info.same). What else made La Citadelle joins it: Python, with NumPy and Pillow (the programs that read the survey and made
   the screen's pictures; Blender 4.5 LTS carries Python and NumPy inside it), and two Libraries: NASA's SRTM survey of the ground, as the
   AWS Terrain Tiles serve it, and Wikimedia Commons (the Quiet Screen's falls are a CC0 film from there, read with FFmpeg). A card on
   Blender 4.5 LTS says what made La Citadelle, each part a key to its row. The new rows are not planets of the heads (side: true), which
   keep their five; they use the page's own cards and chips, so each has the page's Day and Night looks. */
/* the kit's colours, as the studio pages have them (r290: #page-career, #page-lector, #page-focus, #page-fabrica), copied for this page; and in Phaistos its own */
#page-instrumenta.sk-on{--sk-ink1:#221a2e;--sk-ink2:#4a4358;--sk-ink3:#6c6579;--sk-hair:rgba(34,26,46,.10);--sk-hair2:rgba(34,26,46,.06);--sk-acc:#6a3fb5;
  --sk-hi:#ffffff;--sk-lo:#faf8fc;--sk-keyA:#ffffff;--sk-keyB:#f6f2fb;--sk-pa:#7a50c6;--sk-pb:#5d37a1;--sk-pedge:#3a2070;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.9),inset 0 -1px 0 rgba(40,22,68,.05),0 1px 0 rgba(40,22,68,.10),0 3px 0 rgba(40,22,68,.05),0 6px 12px rgba(40,22,68,.07),0 18px 36px rgba(40,22,68,.08);
  --sk-key:inset 0 -1.5px 0 rgba(40,22,68,.13),0 2px 0 rgba(40,22,68,.25),0 4px 5px rgba(40,22,68,.16),0 9px 14px rgba(40,22,68,.1);
  --sk-keyhi:inset 0 -1.5px 0 rgba(40,22,68,.13),0 3px 0 rgba(40,22,68,.25),0 6px 8px rgba(40,22,68,.18),0 13px 20px rgba(40,22,68,.12);
  --sk-press:inset 0 2px 5px rgba(40,22,68,.22),0 1px 1px rgba(40,22,68,.18);
  --sk-desk:radial-gradient(ellipse 75% 85% at 72% 42%,#fdfbff 0%,#f4eff9 52%,#e9e1f4 100%);--sk-ring:rgba(106,63,181,.10);--sk-line:rgba(106,63,181,.30);
  --sk-edge0:#d8cdee;--sk-edge1:#c4b5e3;--sk-under:rgba(40,22,68,.2);--sk-under2:rgba(40,22,68,.12);--sk-under3:rgba(40,22,68,.04);
  --sk-serif:"Home Cormorant","Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;
  --sk-paper:#fdfbf8;--sk-paper2:#f3eef8;--sk-rule:rgba(106,63,181,.08);--sk-tab:#fbf9fd;--sk-paperink:#2f2640;
  --sk-band0:#f4effb;--sk-band1:#c9b6ee;--sk-band2:#9068d6;--sk-stem0:#efe9f8;--sk-stem1:#b8afd0;--sk-bez-ink:rgba(70,44,120,.3);--sk-pearl:#dccff4;--sk-frame:rgba(106,63,181,.16);--sk-txt:rgba(34,26,46,.09)}
body[data-theme="night"] #page-instrumenta.sk-on{--sk-ink1:#f3eefb;--sk-ink2:#d3c9e3;--sk-ink3:#a99cc1;--sk-hair:rgba(205,184,240,.12);--sk-hair2:rgba(205,184,240,.07);--sk-acc:#b79ce6;
  --sk-hi:#211a2d;--sk-lo:#1b1526;--sk-keyA:#2a2239;--sk-keyB:#231c31;--sk-pedge:#170b30;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1px 0 rgba(0,0,0,.35),0 1px 0 rgba(0,0,0,.6),0 3px 0 rgba(0,0,0,.28),0 6px 12px rgba(0,0,0,.35),0 18px 36px rgba(0,0,0,.4);
  --sk-key:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.75),0 4px 5px rgba(0,0,0,.5),0 9px 14px rgba(0,0,0,.36);
  --sk-keyhi:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 3px 0 rgba(0,0,0,.75),0 6px 8px rgba(0,0,0,.52),0 13px 20px rgba(0,0,0,.38);
  --sk-press:inset 0 2px 6px rgba(0,0,0,.6),0 1px 1px rgba(0,0,0,.4);
  --sk-desk:radial-gradient(ellipse 75% 85% at 72% 42%,#241a37 0%,#171025 52%,#0d0916 100%);--sk-ring:rgba(205,184,240,.10);--sk-line:rgba(196,176,238,.30);
  --sk-edge0:#120d20;--sk-edge1:#0c0816;--sk-under:rgba(0,0,0,.6);--sk-under2:rgba(0,0,0,.36);--sk-under3:rgba(0,0,0,.1);
  --sk-paper:#2a2238;--sk-paper2:#221b2f;--sk-rule:rgba(205,184,240,.08);--sk-tab:#2f2640;--sk-paperink:#ece4f8;
  --sk-band0:#6f5d9c;--sk-band1:#4f3d7f;--sk-band2:#8d6ad6;--sk-stem0:#5a4c80;--sk-stem1:#221a39;--sk-bez-ink:rgba(10,4,26,.55);--sk-pearl:#e4d9f8;--sk-frame:rgba(205,184,240,.14);--sk-txt:rgba(236,228,248,.09)}
/* Phaistos 3.62: the small grey notes by Day (--sk-ink3) were #6c7f95, about 4.0 to 1 on the cards; #56697e reads at 4.6 to 1 or more,
   on the desk too, and stays lighter than the words above them (--sk-ink2) */
html[data-phx-pal] #page-instrumenta.sk-on{--sk-serif:"Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;--sk-pa:#4a7fb0;--sk-pb:#2f5f8f;--sk-pedge:#1f4166;
  --sk-ink1:#1d3350;--sk-ink2:#3f5874;--sk-ink3:#56697e;--sk-hair:rgba(29,51,80,.10);--sk-hair2:rgba(29,51,80,.06);--sk-acc:#3d6f9e;--sk-hi:#ffffff;--sk-lo:#f8fbfe;--sk-keyA:#ffffff;--sk-keyB:#f2f7fc;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.9),inset 0 -1px 0 rgba(28,52,84,.05),0 1px 0 rgba(28,52,84,.10),0 3px 0 rgba(28,52,84,.05),0 6px 12px rgba(28,52,84,.07),0 18px 36px rgba(28,52,84,.08);
  --sk-key:inset 0 -1.5px 0 rgba(28,52,84,.13),0 2px 0 rgba(28,52,84,.25),0 4px 5px rgba(28,52,84,.16),0 9px 14px rgba(28,52,84,.1);
  --sk-keyhi:inset 0 -1.5px 0 rgba(28,52,84,.13),0 3px 0 rgba(28,52,84,.25),0 6px 8px rgba(28,52,84,.18),0 13px 20px rgba(28,52,84,.12);
  --sk-press:inset 0 2px 5px rgba(28,52,84,.22),0 1px 1px rgba(28,52,84,.18);--sk-ring:rgba(40,80,130,.12);--sk-line:rgba(61,111,158,.3);
  --sk-gold:#b08a3e;--sk-gem:radial-gradient(circle at 35% 30%,#fff6dc,#d9b25e 58%,#a8843e);--sk-wash:rgba(61,111,158,.07);--sk-ok:#2f7d5b;--sk-desk:#dfeaf6}
html[data-phx-pal="blush"] #page-instrumenta.sk-on{--sk-serif:"Cormorant Garamond",Cormorant,"Iowan Old Style",Palatino,Georgia,serif;--sk-pa:#4a7fb0;--sk-pb:#2f5f8f;--sk-pedge:#1f4166;
  --sk-ink1:#1d3350;--sk-ink2:#3f5874;--sk-ink3:#56697e;--sk-hair:rgba(29,51,80,.10);--sk-hair2:rgba(29,51,80,.06);--sk-acc:#3d6f9e;--sk-hi:#ffffff;--sk-lo:#f8fbfe;--sk-keyA:#ffffff;--sk-keyB:#f2f7fc;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.9),inset 0 -1px 0 rgba(28,52,84,.05),0 1px 0 rgba(28,52,84,.10),0 3px 0 rgba(28,52,84,.05),0 6px 12px rgba(28,52,84,.07),0 18px 36px rgba(28,52,84,.08);
  --sk-key:inset 0 -1.5px 0 rgba(28,52,84,.13),0 2px 0 rgba(28,52,84,.25),0 4px 5px rgba(28,52,84,.16),0 9px 14px rgba(28,52,84,.1);
  --sk-keyhi:inset 0 -1.5px 0 rgba(28,52,84,.13),0 3px 0 rgba(28,52,84,.25),0 6px 8px rgba(28,52,84,.18),0 13px 20px rgba(28,52,84,.12);
  --sk-press:inset 0 2px 5px rgba(28,52,84,.22),0 1px 1px rgba(28,52,84,.18);--sk-ring:rgba(40,80,130,.12);--sk-line:rgba(61,111,158,.3);
  --sk-gold:#b08a3e;--sk-gem:radial-gradient(circle at 35% 30%,#fff6dc,#d9b25e 58%,#a8843e);--sk-wash:rgba(61,111,158,.07);--sk-ok:#2f7d5b;--sk-desk:#dfeaf6}
html[data-phx-pal="sky"] body[data-theme="night"] #page-instrumenta.sk-on{--sk-ink1:#e8eef7;--sk-ink2:#c3d0e2;--sk-ink3:#8ea1ba;--sk-hair:rgba(143,182,226,.14);--sk-hair2:rgba(143,182,226,.07);--sk-acc:#8fb6e2;
  --sk-hi:#14223a;--sk-lo:#111d33;--sk-keyA:#1b2a45;--sk-keyB:#15223a;--sk-pa:#3d6f9e;--sk-pb:#2a5480;--sk-pedge:#0b1a30;--sk-gold:#d8bd78;--sk-wash:rgba(255,255,255,.05);--sk-ok:#7fd1a8;--sk-desk:#0f1a2e;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1px 0 rgba(0,0,0,.35),0 1px 0 rgba(0,0,0,.6),0 3px 0 rgba(0,0,0,.28),0 6px 12px rgba(0,0,0,.35),0 18px 36px rgba(0,0,0,.4);
  --sk-key:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.75),0 4px 5px rgba(0,0,0,.5),0 9px 14px rgba(0,0,0,.36);
  --sk-keyhi:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 3px 0 rgba(0,0,0,.75),0 6px 8px rgba(0,0,0,.52),0 13px 20px rgba(0,0,0,.38);
  --sk-press:inset 0 2px 6px rgba(0,0,0,.6),0 1px 1px rgba(0,0,0,.4);--sk-ring:rgba(143,182,226,.12);--sk-line:rgba(143,182,226,.3)}
html[data-phx-pal="blush"] body[data-theme="night"] #page-instrumenta.sk-on{--sk-ink1:#f6e6e4;--sk-ink2:#e2c4c0;--sk-ink3:#b8938e;--sk-hair:rgba(227,165,155,.14);--sk-hair2:rgba(227,165,155,.07);--sk-acc:#e3a59b;
  --sk-hi:#2a0b0f;--sk-lo:#22080b;--sk-keyA:#30101a;--sk-keyB:#270b10;--sk-pa:#8f3a44;--sk-pb:#6e2530;--sk-pedge:#2a0509;--sk-gold:#d8b46a;--sk-wash:rgba(255,255,255,.05);--sk-ok:#9fd6b3;--sk-desk:#1c0508;
  --sk-slab:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1px 0 rgba(0,0,0,.35),0 1px 0 rgba(0,0,0,.6),0 3px 0 rgba(18,1,3,.4),0 6px 12px rgba(10,0,2,.45),0 18px 36px rgba(10,0,2,.5);
  --sk-key:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 2px 0 #120103,0 4px 5px rgba(10,0,2,.5),0 9px 14px rgba(10,0,2,.36);
  --sk-keyhi:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 3px 0 #120103,0 6px 8px rgba(10,0,2,.52),0 13px 20px rgba(10,0,2,.38);
  --sk-press:inset 0 2px 6px rgba(0,0,0,.6),0 1px 1px rgba(0,0,0,.4);--sk-ring:rgba(227,165,155,.12);--sk-line:rgba(227,165,155,.3)}
#page-instrumenta .ins-set > i{color:var(--sk-acc)}body[data-theme="night"] #page-instrumenta .ins-set > i{color:#efe8ff}
#page-instrumenta{--ins-gem:radial-gradient(circle at 35% 30%,#e6dafb,#9b74dc 58%,#6a3fb5)}
body[data-theme="night"] #page-instrumenta{--ins-gem:radial-gradient(circle at 35% 30%,#efe6ff,#a988e6 58%,#7a52c4)}
html[data-phx-pal] #page-instrumenta{--ins-gem:radial-gradient(circle at 35% 30%,#fff6dc,#d9b25e 58%,#a8843e)}
#page-instrumenta .ins-steps{margin:0 0 14px}
#page-instrumenta .ins-panels{display:grid;grid-template-columns:300px minmax(0,1fr) 320px;gap:16px;align-items:start}
@media (max-width:1100px){#page-instrumenta .ins-panels{grid-template-columns:1fr}}
#page-instrumenta .ins-pn{background:var(--sk-hi,#fff);border-radius:22px;box-shadow:var(--sk-slab);border:1px solid var(--sk-hair2,rgba(34,26,46,.06));padding:14px 14px 16px;min-width:0;color:var(--sk-ink1)}
#page-instrumenta .ins-pnh{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:2px 2px 10px;cursor:pointer;-webkit-user-select:none;user-select:none}
#page-instrumenta .ins-pnh h3{margin:0;font:600 20px/1.1 var(--sk-serif);letter-spacing:.02em;color:var(--sk-ink1)}
#page-instrumenta .ins-pnh small{display:block;font:600 10px/1.2 var(--sans,-apple-system,sans-serif);letter-spacing:.2em;text-transform:uppercase;color:var(--sk-ink3);margin-bottom:3px}
#page-instrumenta .ins-chev{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;color:var(--sk-ink3);background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);transition:transform .3s cubic-bezier(.34,1.35,.64,1)}
#page-instrumenta .ins-pn.folded .ins-chev{transform:rotate(-90deg)}#page-instrumenta .ins-pn.folded .ins-pnb{display:none}
#page-instrumenta .ins-seg{display:flex;gap:6px;padding:4px;border-radius:14px;background:rgba(var(--wbc-f,40,22,68),.05);margin:0 0 10px}
#page-instrumenta .ins-seg button{flex:1;border:0;border-radius:10px;padding:7px 6px;font:600 12px/1 var(--sans,-apple-system,sans-serif);color:var(--sk-ink2);background:transparent;cursor:pointer;
  transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s,background .2s}
#page-instrumenta .ins-seg button:hover{transform:translateY(-1px)}
#page-instrumenta .ins-seg button[aria-pressed="true"]{background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);color:var(--sk-ink1)}
#page-instrumenta .ins-row{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:10px;width:100%;margin:0 0 8px;padding:9px 10px;border-radius:14px;border:1px solid var(--sk-hair2,transparent);
  background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);color:var(--sk-ink1);text-align:left;font:inherit;cursor:pointer;
  transition:transform .26s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease;animation:insIn .42s cubic-bezier(.34,1.35,.64,1) backwards}
#page-instrumenta .ins-row:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .ins-row[aria-pressed="true"]{transform:translateY(1px);box-shadow:var(--sk-press)}
#page-instrumenta .ins-row b{display:block;font:600 15px/1.15 var(--sk-serif);letter-spacing:.02em}
#page-instrumenta .ins-row small{display:block;font-size:11.5px;color:var(--sk-ink3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@keyframes insIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
#page-instrumenta .ins-medal{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:var(--sk-acc);background:radial-gradient(circle at 40% 32%,var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);flex:none}
#page-instrumenta .ins-medal svg{width:18px;height:18px}
#page-instrumenta .ins-medal.big{width:64px;height:64px}#page-instrumenta .ins-medal.big svg{width:30px;height:30px}
#page-instrumenta .ins-jewel{width:11px;height:11px;border-radius:50%;background:var(--ins-gem);box-shadow:0 0 0 2px var(--sk-hi,#fff),0 1px 2px rgba(0,0,0,.3)}
#page-instrumenta .ins-jewel.off{background:transparent;box-shadow:inset 0 0 0 1.5px var(--sk-ink3),0 0 0 2px var(--sk-hi,#fff)}
#page-instrumenta .ins-chip{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:999px;border:1px solid var(--sk-hair2,transparent);background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);
  font:600 11.5px/1.2 var(--sans,-apple-system,sans-serif);color:var(--sk-ink2);cursor:pointer;transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s;white-space:nowrap}
#page-instrumenta .ins-chip:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .ins-chip[aria-pressed="true"]{transform:translateY(1px);box-shadow:var(--sk-press);color:var(--sk-ink1)}
#page-instrumenta .ins-chip .dot{width:7px;height:7px;border-radius:50%;background:#2f7d5b}#page-instrumenta .ins-chip .dot.no{background:var(--sk-ink3);opacity:.5}
body[data-theme="night"] #page-instrumenta .ins-chip .dot{background:#7fd1a8}
/* 8.47: the switch keeps its track by Night (the page's own Night track, as .ak-seg) */
body[data-theme="night"] #page-instrumenta .ins-seg{background:rgba(255,255,255,.05);box-shadow:inset 0 1px 1px rgba(255,255,255,.06)}
#page-instrumenta .ins-det{animation:insUp .4s cubic-bezier(.34,1.35,.64,1)}
@keyframes insUp{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
#page-instrumenta .ins-top{display:flex;gap:16px;align-items:center;margin:4px 2px 12px}
#page-instrumenta .ins-top h2{margin:0;font:600 34px/1 var(--sk-serif);color:var(--sk-ink1)}
#page-instrumenta .ins-top .sub{color:var(--sk-ink3);font-size:12.5px;margin-top:4px}
#page-instrumenta p.ins-what{color:var(--sk-ink2);margin:0 2px 12px;max-width:62ch;font-size:14px;line-height:1.55}
#page-instrumenta .ins-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
#page-instrumenta .ins-card{position:relative;margin:0 0 12px;padding:12px 14px;border-radius:16px;border:1px solid var(--sk-hair2,transparent);background:var(--sk-lo,#faf8fc);box-shadow:var(--sk-key);cursor:pointer;
  transition:transform .26s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease;color:var(--sk-ink1)}
#page-instrumenta .ins-card:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .ins-card h4{margin:0 0 4px;font:600 16px/1.15 var(--sk-serif);display:flex;align-items:center;gap:8px}
#page-instrumenta .ins-card .mono{font:12px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--sk-ink2);word-break:break-all}
#page-instrumenta .ins-card .line{font-size:12.5px;color:var(--sk-ink3)}
#page-instrumenta .ins-card .more{display:none;margin-top:8px;font-size:12.5px;color:var(--sk-ink2)}#page-instrumenta .ins-card.open .more{display:block;animation:insUp .3s ease}
#page-instrumenta .ins-pulse{animation:insPulse 1.2s ease}
@keyframes insPulse{0%{box-shadow:var(--sk-key),0 0 0 0 var(--sk-line,rgba(106,63,181,.3))}40%{box-shadow:var(--sk-keyhi),0 0 0 8px transparent}100%{box-shadow:var(--sk-key)}}
#page-instrumenta .ins-tick{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:#2f7d5b;color:#fff;transform:scale(0);transition:transform .4s cubic-bezier(.34,1.6,.64,1)}
#page-instrumenta .ins-tick.on{transform:scale(1)}#page-instrumenta .ins-tick svg{width:12px;height:12px}
#page-instrumenta .ins-acts{display:flex;gap:10px;flex-wrap:wrap;margin:4px 0 12px}
#page-instrumenta .ins-ring{width:54px;height:54px;flex:none}
#page-instrumenta .ins-ring circle{fill:none;stroke-width:5}#page-instrumenta .ins-ring .bg{stroke:rgba(var(--wbc-f,40,22,68),.08)}
#page-instrumenta .ins-ring .fg{stroke:var(--sk-acc);stroke-linecap:round;transform:rotate(-90deg);transform-origin:50% 50%;transition:stroke-dashoffset .25s linear}
#page-instrumenta .ins-ringwrap{display:flex;align-items:center;gap:14px}
#page-instrumenta .ins-sw{position:relative;width:44px;height:26px;border-radius:99px;border:0;background:rgba(var(--wbc-f,40,22,68),.08);box-shadow:var(--sk-press);cursor:pointer;flex:none;transition:background .25s}
#page-instrumenta .ins-sw::after{content:"";position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);transition:left .28s cubic-bezier(.34,1.35,.64,1)}
#page-instrumenta .ins-sw[aria-checked="true"]{background:var(--sk-acc)}#page-instrumenta .ins-sw[aria-checked="true"]::after{left:21px}
#page-instrumenta .ins-promises{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:18px 0 0}
#page-instrumenta .ins-k{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:34px;padding:7px 14px;border-radius:12px;border:1px solid var(--sk-hair);
  background:linear-gradient(var(--sk-keyA),var(--sk-keyB));color:var(--sk-ink1);font:600 13px/1.2 var(--sans,-apple-system,sans-serif);cursor:pointer;box-shadow:var(--sk-key);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-instrumenta .ins-k:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}#page-instrumenta .ins-k:active{transform:translateY(1px);box-shadow:var(--sk-press)}
#page-instrumenta .ins-k.pri{background:linear-gradient(var(--sk-pa,#7a50c6),var(--sk-pb,#5d37a1));border-color:transparent;color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 2px 0 var(--sk-pedge,#3a2070),0 4px 6px rgba(40,22,68,.24),0 9px 16px rgba(40,22,68,.16)}
#page-instrumenta .ins-k.sm{min-height:30px;padding:6px 12px;font-size:12px;border-radius:10px}
#page-instrumenta .ins-k:disabled{opacity:.55;cursor:default;transform:none}
#page-instrumenta .ins-k svg{width:16px;height:16px}
#page-instrumenta :is(.ins-row,.ins-chip,.ins-card,.ins-k,.ins-seg button,.ins-sw):focus-visible{outline:2.5px solid var(--sk-acc);outline-offset:3px}
@media (prefers-reduced-motion:reduce){#page-instrumenta .ins-row,#page-instrumenta .ins-det{animation:none}}
body[data-motion="minimal"] #page-instrumenta .ins-row,body[data-motion="minimal"] #page-instrumenta .ins-det{animation:none}
/* ---- the kit's head (r290's own rules), for Phaistos, whose build leaves r290 out; in Ingenium the same values twice ---- */
#page-instrumenta .skh{position:relative;height:470px;margin:0 0 8px;border-radius:30px;overflow:hidden;isolation:isolate;background:var(--sk-desk);color:var(--sk-ink1);   box-shadow:inset 0 0 0 1px var(--sk-ring),0 1px 1px rgba(40,22,68,.04),0 4px 6px rgba(40,22,68,.04),0 14px 28px rgba(40,22,68,.07),0 34px 60px rgba(40,22,68,.08)}
#page-instrumenta .skh-words{position:absolute;left:40px;top:34px;z-index:5;width:470px}
#page-instrumenta .skh-eyebrow{display:flex;gap:14px;font:600 11.5px/1 var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif);letter-spacing:.28em;text-transform:uppercase;color:var(--sk-ink3)}
#page-instrumenta .skh-eyebrow b{color:var(--sk-acc);font-weight:600}
#page-instrumenta .skh-title{margin:12px 0 10px;padding:0;border:0;font:600 48px/1.04 var(--sk-serif);letter-spacing:.004em;color:var(--sk-ink1)}
#page-instrumenta .skh-lede{margin:0 0 16px;font-size:14px;line-height:1.55;color:var(--sk-ink2)}
#page-instrumenta .skh-keys{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
#page-instrumenta .skh-k{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:36px;padding:8px 16px;border-radius:12px;border:1px solid var(--sk-hair);   background:linear-gradient(var(--sk-keyA),var(--sk-keyB));color:var(--sk-ink1);font:600 13px/1.2 var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif);cursor:pointer;box-shadow:var(--sk-key);   transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease;-webkit-tap-highlight-color:transparent}
#page-instrumenta .skh-k svg{width:16px;height:16px;flex:0 0 auto}
#page-instrumenta .skh-k:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .skh-k:active{transform:translateY(1px);box-shadow:var(--sk-press);transition-duration:.06s}
#page-instrumenta .skh-k.pri{background:linear-gradient(var(--sk-pa),var(--sk-pb));border-color:transparent;color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 2px 0 var(--sk-pedge),0 4px 6px rgba(40,22,68,.24),0 9px 16px rgba(40,22,68,.16)}
#page-instrumenta .skh-k:focus-visible{outline:2.5px solid var(--sk-acc);outline-offset:3px}
#page-instrumenta .skh-says{margin:12px 0 0;max-width:460px;font-size:12.5px;line-height:1.5;color:var(--sk-ink3)}
#page-instrumenta .skh-hint{position:absolute;left:40px;bottom:24px;z-index:6;max-width:470px;margin:0;font:italic 500 16px/1.4 var(--sk-serif);color:var(--sk-ink3)}
#page-instrumenta .skh-hint b{font-style:normal;font-weight:600;color:var(--sk-ink1)}
#page-instrumenta .skh-obj{position:absolute;right:36px;top:22px;width:520px;height:424px;z-index:3;-webkit-user-select:none;user-select:none}
#page-instrumenta .skh-stage{position:absolute;inset:0;perspective:1100px;perspective-origin:50% 48%}
#page-instrumenta .skh-sway{position:absolute;inset:0;transform-style:preserve-3d;animation:skhSway 11s ease-in-out infinite;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
#page-instrumenta .skh.is-away .skh-sway{animation:none}
#page-instrumenta .skh-label{position:absolute;z-index:7;transform:translate(-50%,-50%);text-align:center;white-space:nowrap;pointer-events:none;transition:opacity .3s ease}
#page-instrumenta .skh-label.at-r{transform:translate(0,-50%);text-align:left}
#page-instrumenta .skh-label.at-t{transform:translate(-50%,-100%)}
#page-instrumenta .skh-label b{display:block;font:600 15px/1.1 var(--sk-serif);letter-spacing:.03em;color:var(--sk-ink1)}
#page-instrumenta .skh-label small{display:block;margin-top:2px;font-size:10.5px;font-weight:600;line-height:1.2;color:var(--sk-acc)}
#page-instrumenta .skh-label small:empty{display:none}
#page-instrumenta .sks{display:flex;justify-content:center;gap:16px;margin:0 0 14px;padding:6px 0 2px;flex-wrap:wrap}
#page-instrumenta .sks-step{position:relative;width:176px;min-height:60px;display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;column-gap:10px;row-gap:1px;margin:0;padding:10px 14px;   border:1px solid var(--sk-hair);border-radius:16px;background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);color:var(--sk-ink1);cursor:pointer;text-align:left;   font:inherit;transition:transform .3s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease;-webkit-tap-highlight-color:transparent}
#page-instrumenta .sks-step:hover{transform:translateY(-3px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .sks-step:active{transform:translateY(1px);box-shadow:var(--sk-press);transition-duration:.06s}
#page-instrumenta .sks-step .n{grid-row:1 / span 2;min-width:32px;text-align:center;font:600 24px/1 var(--sk-serif);color:var(--sk-acc)}
#page-instrumenta .sks-step b{grid-column:2;font:600 16px/1.1 var(--sk-serif);letter-spacing:.03em;color:inherit}
#page-instrumenta .sks-step small{grid-column:2;font-size:11px;line-height:1.3;color:var(--sk-ink3)}
@keyframes skhSway{0%,100%{transform:rotateY(-9deg) rotateX(3.5deg)}50%{transform:rotateY(9deg) rotateX(-3.5deg)}}
/* ---- Ingenium's instrument: the astrolabe, made of the kit's own pieces, on the kit's stage with its sway ---- */
#page-instrumenta .ins-astro{position:absolute;inset:0}
#page-instrumenta .ins-a{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d}
#page-instrumenta .ins-a > *{position:absolute;left:0;top:0;transform-style:preserve-3d}
#page-instrumenta .ins-plate{width:372px;height:372px;margin:-186px 0 0 -186px;border-radius:50%;transform:translateZ(0);
  filter:drop-shadow(0 18px 24px rgba(var(--wbc-f,40,22,68),.22)) drop-shadow(0 3px 2px rgba(var(--wbc-f,40,22,68),.18))}
#page-instrumenta .ins-shackle{width:64px;height:76px;margin:-224px 0 0 -32px;transform:translateZ(-2px)}
#page-instrumenta .ins-dial{width:290px;height:290px;margin:-145px 0 0 -145px;border-radius:50%;transform:translateZ(7px);overflow:hidden}
#page-instrumenta .ins-dial img,#page-instrumenta .ins-dial svg{position:absolute;inset:0;width:100%;height:100%}
#page-instrumenta .ins-rete{width:344px;height:344px;margin:-172px 0 0 -172px;transform:translateZ(15px);filter:drop-shadow(0 5px 4px rgba(var(--wbc-f,40,22,68),.28))}
#page-instrumenta .ins-rete svg{width:100%;height:100%;display:block}
#page-instrumenta .ins-set{width:62px;height:62px;margin:-31px 0 0 -31px;cursor:pointer;transition:filter .25s ease}
#page-instrumenta .ins-set > img{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 6px 5px rgba(var(--wbc-f,40,22,68),.3))}
#page-instrumenta .ins-set > i{position:absolute;left:50%;top:50%;width:24px;height:24px;margin:-12px 0 0 -12px;color:#f6f1ff;filter:drop-shadow(0 1px 1px rgba(20,8,48,.6))}
#page-instrumenta .ins-set > i svg{width:100%;height:100%;display:block}
#page-instrumenta .ins-set > b{position:absolute;right:3px;top:3px;width:11px;height:11px;border-radius:50%;background:var(--ins-gem);box-shadow:0 0 0 1.5px rgba(255,255,255,.85),0 1px 2px rgba(0,0,0,.35)}
#page-instrumenta .ins-set > b.off{background:transparent;box-shadow:inset 0 0 0 1.5px rgba(246,241,255,.9),0 0 0 1px rgba(20,8,48,.25)}
#page-instrumenta .ins-rule{width:300px;height:16px;margin:-8px 0 0 -150px;transform:translateZ(26px) rotate(var(--ra,0deg));transition:transform .9s cubic-bezier(.3,1.2,.4,1);pointer-events:none;
  filter:drop-shadow(0 4px 3px rgba(var(--wbc-f,40,22,68),.3))}
#page-instrumenta .ins-rule svg{width:100%;height:100%;display:block}
#page-instrumenta .ins-heart{width:80px;height:80px;margin:-40px 0 0 -40px;transform:translateZ(34px)}
#page-instrumenta .ins-heart .hx-seal{position:absolute;inset:0;width:80px;height:80px;margin:0}
#page-instrumenta .ins-astro .skh-label{z-index:9}
/* ---- Phaistos: its pool behind the words, the golden disc standing over it ---- */
#page-instrumenta .ins-pool{position:absolute;inset:0;z-index:0;border-radius:inherit;overflow:hidden;background-size:cover;background-position:center}
#page-instrumenta .ins-pool canvas{width:100%;height:100%;display:block}
#page-instrumenta .ins-veil{position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(90deg,var(--ins-veil) 0%,var(--ins-veil) 30%,transparent 58%)}
html[data-phx-pal="sky"] #page-instrumenta{--ins-veil:rgba(246,250,254,.58)}html[data-phx-pal="blush"] #page-instrumenta{--ins-veil:rgba(253,247,246,.58)}
html[data-phx-pal="sky"] body[data-theme="night"] #page-instrumenta{--ins-veil:rgba(8,16,32,.42)}html[data-phx-pal="blush"] body[data-theme="night"] #page-instrumenta{--ins-veil:rgba(20,3,6,.42)}
#page-instrumenta .ins-disc{position:absolute;right:110px;top:42px;width:292px;height:292px;z-index:4;touch-action:none}
#page-instrumenta .ins-disc canvas{width:100%;height:100%;display:block;cursor:grab}
#page-instrumenta .ins-disc canvas:active{cursor:grabbing}
@media (max-width:1000px){#page-instrumenta .ins-disc{right:50%;margin-right:-130px;top:auto;bottom:70px;width:260px;height:260px}}
/* 8.31: the Libraries (Poly Haven, ambientCG) */
/* the shelf's four groups stand two by two, each name on one line (8.31: "In the app" broke over three lines when they stood four in a row) */
#page-instrumenta #insSeg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}#page-instrumenta #insSeg button{white-space:nowrap}
#page-instrumenta .ins-card h4 .ico{display:inline-grid;place-items:center;color:var(--sk-acc)}#page-instrumenta .ins-card h4 .ico svg{width:18px;height:18px}
#page-instrumenta .ins-lib-q{display:flex;gap:8px;align-items:center;margin:10px 0}
#page-instrumenta .ins-lib-q input{flex:1;min-width:0;height:34px;padding:0 12px;border-radius:12px;border:1px solid var(--sk-hair);background:var(--sk-hi,#fff);box-shadow:var(--sk-press);
  font:500 13px/1 var(--sans,-apple-system,sans-serif);color:var(--sk-ink1);outline:none}
#page-instrumenta .ins-lib-q input:focus-visible{outline:2.5px solid var(--sk-acc);outline-offset:2px}
#page-instrumenta .ins-lib-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:10px;max-height:372px;overflow:auto;padding:4px 4px 8px;margin:0 -4px;scrollbar-width:none}
#page-instrumenta .ins-lib-grid::-webkit-scrollbar{display:none}
#page-instrumenta .ins-tile{display:flex;flex-direction:column;gap:6px;padding:6px;border-radius:14px;border:1px solid var(--sk-hair2,transparent);background:linear-gradient(var(--sk-keyA),var(--sk-keyB));
  box-shadow:var(--sk-key);cursor:pointer;text-align:left;font:600 11.5px/1.25 var(--sans,-apple-system,sans-serif);color:var(--sk-ink2);
  transition:transform .22s cubic-bezier(.34,1.35,.64,1),box-shadow .2s;animation:insUp .35s cubic-bezier(.34,1.35,.64,1) both}
#page-instrumenta .ins-tile:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi);color:var(--sk-ink1)}
#page-instrumenta .ins-tile:active,#page-instrumenta .ins-tile[aria-pressed="true"]{transform:translateY(1px);box-shadow:var(--sk-press);color:var(--sk-ink1)}
#page-instrumenta .ins-tile:focus-visible{outline:2.5px solid var(--sk-acc);outline-offset:3px}
#page-instrumenta .ins-tile img{display:block;width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;background:var(--sk-lo)}
#page-instrumenta .ins-tile span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.5em}
#page-instrumenta .ins-lib-pick{margin:12px 0 0;padding:12px 14px;border-radius:14px;background:linear-gradient(var(--sk-keyA),var(--sk-keyB));box-shadow:var(--sk-key);animation:insUp .3s ease}
#page-instrumenta .ins-lib-pick b{display:block;font:600 18px/1.2 var(--sk-serif);color:var(--sk-ink1)}
#page-instrumenta .ins-lib-pick small{display:block;margin:3px 0 10px;font-size:12px;color:var(--sk-ink3)}
#page-instrumenta .ins-credit{margin-top:8px;font-size:11.5px;color:var(--sk-ink3)}
@media (prefers-reduced-motion:reduce){#page-instrumenta .ins-tile,#page-instrumenta .ins-lib-pick{animation:none}}
body[data-motion="minimal"] #page-instrumenta .ins-tile,body[data-motion="minimal"] #page-instrumenta .ins-lib-pick{animation:none;transition:none}
/* 9.03 (Phaistos 3.97): the queue, the heat guard and Made in Opes, in the kit's own colours (its Day and Night looks) */
#page-instrumenta .ins9-made{grid-column:1/-1}
#page-instrumenta .ins9-start{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
#page-instrumenta .ins9-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
#page-instrumenta .ins9-work{display:flex;flex-direction:column;gap:6px;text-align:left;padding:8px 8px 10px;border-radius:16px;border:1px solid var(--sk-hair2,transparent);background:var(--sk-lo,#faf8fc);
  box-shadow:var(--sk-key);color:var(--sk-ink1);cursor:pointer;font:inherit;animation:insIn .45s cubic-bezier(.34,1.35,.64,1) backwards;transition:transform .26s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease;min-width:0}
#page-instrumenta .ins9-work:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .ins9-work b{font:600 15px/1.2 var(--sk-serif);overflow-wrap:anywhere}
#page-instrumenta .ins9-work small{font-size:12px;color:var(--sk-ink3)}
#page-instrumenta .ins9-pair{display:grid;grid-template-columns:1fr 1fr;gap:3px;border-radius:11px;overflow:hidden;background:var(--sk-hair2,rgba(0,0,0,.06));aspect-ratio:16/7}
#page-instrumenta .ins9-pair.one{grid-template-columns:1fr}
#page-instrumenta .ins9-pair img{width:100%;height:100%;object-fit:cover;display:block}
#page-instrumenta .ins9-wait{display:grid;place-items:center;font-size:12.5px;color:var(--sk-ink3);padding:10px;text-align:center}
#page-instrumenta .ins9-none{padding:6px 2px 4px;font-size:13px;color:var(--sk-ink3)}
#page-instrumenta .ins9-one{cursor:default}
#page-instrumenta .ins9-onehead{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 10px}
#page-instrumenta .ins9-onehead h3{margin:0;font:600 22px/1.15 var(--sk-serif);color:var(--sk-ink1);overflow-wrap:anywhere}
#page-instrumenta .ins9-view{border-radius:14px;overflow:hidden;background:var(--sk-hair2,rgba(0,0,0,.06));margin:8px 0;min-height:120px;display:grid}
#page-instrumenta .ins9-view img{width:100%;height:auto;display:block}
#page-instrumenta .ins9-meta{margin:2px 2px 10px}
#page-instrumenta .ins9-rec{margin-top:10px}
#page-instrumenta .ins9-recl{font-size:12.5px;line-height:1.5;color:var(--sk-ink2);margin:0 0 6px}
#page-instrumenta .ins9-recl b{color:var(--sk-ink1);font-weight:650}
#page-instrumenta .ins9-recl .ins-k{margin-left:8px;vertical-align:middle}
#page-instrumenta .ins9-tpls{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px;margin:10px 0}
#page-instrumenta .ins9-tpl{display:flex;flex-direction:column;gap:3px;text-align:left;padding:10px 12px;border-radius:13px;border:1px solid var(--sk-hair,rgba(0,0,0,.1));background:var(--sk-hi,#fff);
  color:var(--sk-ink1);font:inherit;cursor:pointer;transition:transform .2s ease,box-shadow .2s ease}
#page-instrumenta .ins9-tpl b{font:600 14.5px/1.2 var(--sk-serif)}
#page-instrumenta .ins9-tpl small{font-size:12px;line-height:1.4;color:var(--sk-ink3)}
#page-instrumenta .ins9-tpl[aria-pressed="true"]{border-color:var(--sk-acc,#6a3fb5);box-shadow:0 0 0 2px var(--sk-ring,rgba(106,63,181,.18))}
#page-instrumenta .ins9-tpl:hover{transform:translateY(-1px)}
#page-instrumenta .ins9-q .ins9-job{padding:8px 0;border-top:1px solid var(--sk-hair2,rgba(0,0,0,.06))}
#page-instrumenta .ins9-q .ins9-job:first-of-type{border-top:0}
#page-instrumenta .ins9-job .t{display:flex;align-items:center;gap:7px;font-size:13.5px}
#page-instrumenta .ins9-job .t b{font-weight:650;overflow-wrap:anywhere}
#page-instrumenta .ins9-job .lk{color:var(--sk-acc,#6a3fb5);font-size:14px}
#page-instrumenta .ins9-job .k{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
#page-instrumenta .ins9-job .k:empty{display:none}
#page-instrumenta .ins9-bar{height:6px;border-radius:3px;background:var(--sk-hair,rgba(0,0,0,.08));overflow:hidden;margin:6px 0 4px}
#page-instrumenta .ins9-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--sk-pa,#7a50c6),var(--sk-pb,#5d37a1));transition:width .6s ease}
#page-instrumenta .ins9-job.done .ins9-bar i{opacity:.55}
#page-instrumenta .ins9-heat{cursor:default}
#page-instrumenta .ins9-lab{display:flex;align-items:center;gap:10px;margin:10px 0 6px;font-size:13px;color:var(--sk-ink2)}
#page-instrumenta .ins9-lab span{flex:1 1 auto}
#page-instrumenta .ins9-lab input[type=range]{flex:1 1 120px;accent-color:var(--sk-acc,#6a3fb5)}
#page-instrumenta .ins9-lab b{min-width:58px;text-align:right;font-size:12.5px;color:var(--sk-ink1)}
#page-instrumenta .ins9-gpu,#page-instrumenta .ins9-nt{margin-top:4px}
#page-instrumenta .ins9-room .more .ins-k,#page-instrumenta .ins9-newer .more .ins-k{margin-top:6px}
@media (prefers-reduced-motion:reduce){#page-instrumenta .ins9-work{animation:none}#page-instrumenta .ins9-bar i{transition:none}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p433"]="started";}catch(_){}
(function r433(){"use strict";
/* 8.31: Instrumenta is now Opes wherever the name is seen (her word); its inner names (page-instrumenta, go("instrumenta"),
   IngInstrumenta, the store ing_instrumenta_v1) stay, so nothing kept there is lost */
if(window.IngInstrumenta)return;
var W=window,D=document;
function $(id){return D.getElementById(id);}
function mk(t,c,h){var e=D.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;}
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos||W.ING_APP==="phaistos";}
function night(){return D.body.getAttribute("data-theme")==="night";}
function still(){try{return W.matchMedia("(prefers-reduced-motion: reduce)").matches||D.body.getAttribute("data-motion")==="minimal";}catch(e){return false;}}
function KIT(){return W.IngStudios&&IngStudios.kit||MINI;}
/* Phaistos's build leaves the kit (r290) out: the same head, steps and label, made as the kit makes them */
var ROMAN=["I","II","III","IV","V","VI"];
var MINI={hero:function(o){var h=mk("section","skh"),w=mk("div","skh-words"),eb=mk("div","skh-eyebrow");h.setAttribute("aria-label",o.title);eb.appendChild(mk("span",null,o.eyebrow||""));w.appendChild(eb);
    w.appendChild(mk("h2","skh-title",o.title));w.appendChild(mk("p","skh-lede",o.lede||""));var ks=mk("div","skh-keys");(o.keys||[]).forEach(function(k){var b=mk("button","skh-k"+(k.pri?" pri":""),(k.ico||"")+k.txt);b.type="button";if(k.id)b.id=k.id;b.addEventListener("click",k.fn);ks.appendChild(b);});
    w.appendChild(ks);w.appendChild(mk("p","skh-says",o.says||""));h.appendChild(w);var ob=mk("div","skh-obj");h.appendChild(ob);var hint=mk("p","skh-hint",o.hint||"");h.appendChild(hint);return {el:h,words:w,obj:ob,hint:hint};},
  steps:function(list,onPick){var row=mk("div","sks");row.setAttribute("role","list");list.forEach(function(s,i){var b=mk("button","sks-step");b.type="button";b.setAttribute("role","listitem");b.appendChild(mk("span","n",ROMAN[i]));b.appendChild(mk("b",null,s.name));b.appendChild(mk("small",null,s.sub||""));b.addEventListener("click",function(){onPick(i,s);});row.appendChild(b);});return row;},
  label:function(obj,x,y,cos,sin,name,role){var l=mk("div","skh-label at-t");l.style.left=x+"px";l.style.top=y+"px";l.appendChild(mk("b",null,name));l.appendChild(mk("small",null,role||""));obj.appendChild(l);return l;}};
function api(){try{return W.pywebview&&W.pywebview.api||null;}catch(e){return null;}}
function call(name){var a=api(),args=[].slice.call(arguments,1);if(!a||typeof a[name]!=="function")return Promise.resolve(null);
  try{return Promise.resolve(a[name].apply(a,args)).then(null,function(){return null;});}catch(e){return Promise.resolve(null);}}
function hasApp(){var a=api();return !!(a&&typeof a.tools_state==="function");}

/* ---------------- the marks ---------------- */
var I={
  cube:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/></svg>',
  pen:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l5 8-5 10-5-10z"/><path d="M12 3v9"/><circle cx="12" cy="12.5" r="1.3"/></svg>',
  pic:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="14" rx="2.5"/><circle cx="9" cy="10" r="1.6"/><path d="M4 17l5-4 4 3 3-2 4 3"/></svg>',
  brush:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 4.5c-3 1.5-7.5 6-9 8.5l1.5 1.5c2.5-1.5 7-6 8.5-9z"/><path d="M10.5 13.5c-2 0-3.5 1.5-3.5 3.5 0 1-1 2-3 2 1.5 1.5 4 1.5 5.5 0 1.2-1.2 1.5-2.5 1-4z"/></svg>',
  film:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 5v14M16 5v14M4 9h4M4 15h4M16 9h4M16 15h4"/></svg>',
  shape:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><circle cx="8.5" cy="9" r="4.5"/><path d="M12 20l4.5-8 4.5 8z"/></svg>',
  globe:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 3.6 5.4 3.6 8.5s-1.1 5.9-3.6 8.5c-2.5-2.6-3.6-5.4-3.6-8.5S9.5 6.1 12 3.5z"/></svg>',
  folder:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3.5 7.5a2 2 0 012-2h4l2 2h7a2 2 0 012 2v8a2 2 0 01-2 2h-13a2 2 0 01-2-2z"/></svg>',
  cal:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/></svg>',
  note:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M5.5 4h13v11l-5 5h-8z"/><path d="M13.5 20v-5h5M8.5 9h7M8.5 12.5h4"/></svg>',
  check:'<svg viewBox="0 0 12 12"><path d="M3 6.2l2 2 4-4.4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  chev:'<svg viewBox="0 0 12 12" width="12" height="12"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  get:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19h14"/></svg>',
  render:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5l3 6.5M20.5 12l-7 .6M16.2 19.4l-4.2-5.8M7.8 19.4l3-6.4M3.5 12l7-.6M7.8 4.6l4.2 5.8"/></svg>',
  sun:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 3v2.2M12 18.8V21M3 12h2.2M18.8 12H21M5.6 5.6l1.6 1.6M16.8 16.8l1.6 1.6M18.4 5.6l-1.6 1.6M7.2 16.8l-1.6 1.6"/></svg>',
  layers:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M12 4l8.5 4.5L12 13 3.5 8.5z"/><path d="M3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5"/></svg>',
  person:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="3"/><path d="M5.5 20.5c.6-4.4 3.1-7 6.5-7s5.9 2.6 6.5 7"/><path d="M9.5 16.5l-1.2 4M14.5 16.5l1.2 4"/></svg>',
  scan:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8V5.5A1.5 1.5 0 015.5 4H8M16 4h2.5A1.5 1.5 0 0120 5.5V8M20 16v2.5a1.5 1.5 0 01-1.5 1.5H16M8 20H5.5A1.5 1.5 0 014 18.5V16"/><path d="M12 7.5l4 2.2v4.6L12 16.5l-4-2.2V9.7z"/><path d="M8 9.7l4 2.2 4-2.2M12 11.9v4.6"/></svg>',
  tools:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.2"/><path d="M12 3.5v3M12 17.5v3M3.5 12h3M17.5 12h3M6 6l2.1 2.1M15.9 15.9L18 18"/></svg>',
  /* 8.66: Python's mark, and the ground's */
  /* 9.03: the add-ons' marks: a tree, a house with its arch, a cut stone, two loops */
  tree:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21v-6"/><path d="M12 3c-3 0-5.5 2.4-5.5 5.4 0 .9.2 1.7.6 2.4A4 4 0 0 0 8.5 18h7a4 4 0 0 0 1.4-7.2c.4-.7.6-1.5.6-2.4C17.5 5.4 15 3 12 3z"/></svg>',
  arch:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10l8-6 8 6v10"/><path d="M9.5 20v-5a2.5 2.5 0 0 1 5 0v5"/><path d="M3 20h18"/></svg>',
  gem:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M7 4h10l4 5-9 11L3 9z"/><path d="M3 9h18M9.5 4 8 9l4 11 4-11-1.5-5"/></svg>',
  loop:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><ellipse cx="12" cy="12" rx="8.5" ry="5"/><ellipse cx="12" cy="12" rx="4" ry="8.5"/></svg>',
  code:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 7.5L4 12l4.5 4.5M15.5 7.5L20 12l-4.5 4.5M13.4 5l-2.8 14"/></svg>',
  mount:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 19.5l7-11.5 4.3 6.8 2.6-3.8 5.1 8.5z"/><path d="M7.4 11.5l2.1 1.4 1.6-1.3"/></svg>'
};

/* ---------------- what the page holds ---------------- */
var KEY="ing_instrumenta_v1";
function load(){try{return JSON.parse(localStorage.getItem(KEY)||"{}")||{};}catch(e){return {};}}
function keep(){try{localStorage.setItem(KEY,JSON.stringify(ST));}catch(e){}}
var ST=load();ST.conn=ST.conn||{};
var TOOLS=[
  {id:"blender",kind:"prog",name:"Blender",g:"cube",what:"3D models, scenes and renders, traced by Cycles, with Open Image Denoise inside to clear the grain. Your 3D heads are made with it.",whatP:"3D models, scenes and pictures, traced by Cycles, with Open Image Denoise inside to clear the grain. The cities on the far shore are made with it.",lic:"GPL",src:"download.blender.org",app:true},
  /* 8.66: Blender's long-term release, its own copy beside the newest (desktop/app_tools_866.py); not a planet of the heads */
  {id:"blender45",kind:"prog",name:"Blender 4.5 LTS",g:"cube",lic:"GPL",src:"download.blender.org",app:true,side:true,made:true,
    what:"Blender's long-term release, kept beside the newest Blender: La Citadelle on the Quiet Screen was made and rendered with it, by Cycles. It keeps its own folder and its own settings, so the two Blenders never mix.",
    whatP:"Blender's long-term release, kept beside the newest Blender: La Citadelle on the Quiet Screen was made and drawn with it, by Cycles. It keeps its own folder and its own settings, so the two Blenders never mix."},
  /* 9.08 (Phaistos 4.05): Blender 5.0, 5.1 and 5.2, each its own copy (desktop/app_blenders_908.py), her words (29 December 2026): "I want
     all of them added". The computer app offers them on a Mac with Apple silicon only, so the page lists them only where it does. */
  {id:"blender50",kind:"prog",name:"Blender 5.0",g:"cube",lic:"GPL",src:"download.blender.org",app:true,side:true,own908:true,
    what:"Blender 5.0, kept as its own copy beside the newest Blender, so a scene made in 5.0 opens in the Blender that made it. It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix."},
  {id:"blender51",kind:"prog",name:"Blender 5.1",g:"cube",lic:"GPL",src:"download.blender.org",app:true,side:true,own908:true,
    what:"Blender 5.1, kept as its own copy beside the newest Blender, so a scene made in 5.1 opens in the Blender that made it. It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix."},
  {id:"blender52",kind:"prog",name:"Blender 5.2",g:"cube",lic:"GPL",src:"download.blender.org",app:true,side:true,own908:true,
    what:"Blender 5.2, kept as its own copy beside the newest Blender, so a scene made in 5.2 opens in the Blender that made it. It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix."},
  {id:"inkscape",kind:"prog",name:"Inkscape",g:"pen",what:"Vector drawing: seals, logos and diagrams that stay sharp at any size.",lic:"GPL",src:"inkscape.org",listAt:"media.inkscape.org",app:true,p9:true,from:"From Inkscape's own server, media.inkscape.org, checked against the fingerprint Inkscape lists beside each file. On a Mac, Inkscape's signature is checked too; on Windows, Windows's own installer unpacks Inkscape's signed package into Opes's folder, and nothing is installed."},
  {id:"gimp",kind:"prog",name:"GIMP",g:"pic",what:"Photographs and pictures: retouching, layers and colour.",lic:"GPL",src:"gimp.org",later:"GIMP comes in a later build. Krita already paints and retouches photos in Opes."},
  {id:"krita",kind:"prog",name:"Krita",g:"brush",what:"Painting and drawing, with brushes made for it.",lic:"GPL",src:"krita.org",listAt:"download.kde.org",app:true,p9:true,from:"From KDE's own server, download.kde.org, which sends each download on to one of KDE's mirrors: its size and fingerprint, written into Opes from KDE's own list, decide. On a Mac, KDE's signature is checked too."},
  {id:"ffmpeg",kind:"prog",name:"FFmpeg",g:"film",what:"Video and sound converted, trimmed and joined in the background.",lic:"LGPL or GPL",src:"ffmpeg.org",listAt:{mac:"ffmpeg.martin-riedl.de",win:"www.gyan.dev"},app:true,p9:true,from:"FFmpeg's makers publish its source only. On a Mac, Opes gets the build signed by Martin Riedl, for Apple silicon and Intel; on Windows, the build by gyan.dev, which FFmpeg's own page names. Each is checked against its builder's fingerprint."},
{id:"gltf",kind:"prog",name:"glTF Transform",g:"gem",what:"Models made lighter for live pages: their meshes packed, their textures made WebP.",lic:"MIT",src:"gltf-transform.dev and npmjs.com",listAt:"nodejs.org",app:true,p9:true,from:"From npm's own registry, run by Node.js from nodejs.org, which Opes keeps for it alone, in its folder. Node.js is checked against its makers' fingerprint list, and npm checks each package against the registry's."},
  /* 8.66: what read the survey of La Citadelle's ground and made the screen's pictures from Blender's renders */
  {id:"python",kind:"prog",name:"Python",g:"code",lic:"PSF, BSD and MIT-CMU",src:"python.org and pypi.org",side:true,made:true,
    what:"Python, with NumPy for numbers and Pillow for pictures: the small programs that read the survey of La Citadelle's ground and turned Blender's renders into the Quiet Screen's pictures. Blender 4.5 LTS carries Python and NumPy inside it.",
    whatP:"Python, with NumPy for numbers and Pillow for pictures: the small programs that read the survey of La Citadelle's ground and made the Quiet Screen's pictures from Blender's. Blender 4.5 LTS carries Python and NumPy inside it.",
    later:"Python comes to Opes in a later build. Blender 4.5 LTS already carries Python and NumPy inside it, so its scripts run there."},
  /* 8.47: MPFB, MakeHuman's people in Blender, added to the Blender kept here (it rides with Blender, so it is not one of the heads' five) */
  {id:"mpfb",kind:"prog",name:"MPFB",g:"person",rides:"blender",lic:"GPL",src:"extensions.blender.org",app:true,
    what:"MakeHuman's people in Blender: make a person, shape the face and the body, then dress, pose and light them. It is added to the Blender kept here, in its side panel.",
    whatP:"MakeHuman's people in Blender: make a person, shape the face and the body, then dress and pose them. It is added to the Blender kept here, in its side panel."},
  /* 9.03: Blender's own add-ons, from its own platform, each added to the Blender kept here (desktop/app_opes_903.py) */
  {id:"antlandscape",kind:"addon",name:"A.N.T. Landscape",g:"mount",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Mountains, valleys and rolling hills grown from noise, as ground you can shape: the land of a scene in a few presses.",where:"In Blender: Add, Mesh, Landscape."},
  {id:"sapling_tree_gen",kind:"addon",name:"Sapling Tree Gen",g:"tree",lic:"GPL",src:"extensions.blender.org",maker:"Brad Chamberlain",
    what:"Trees grown from a few numbers: their trunk, branches and leaves, and the wind in them. It needs Blender 5.2 or newer.",where:"In Blender: Add, Curve, Sapling Tree Gen."},
  {id:"archimesh",kind:"addon",name:"Archimesh",g:"arch",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Rooms, walls, doors, windows, stairs and roofs, made to measure: buildings for a scene.",where:"In Blender: Add, Mesh, Archimesh."},
  {id:"extra_mesh_objects",kind:"addon",name:"Extra Mesh Objects",g:"gem",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"More shapes to begin from: gems, gears, pipes, stars, twisted forms and more.",where:"In Blender: Add, Mesh, Extra Objects."},
  {id:"sun_position",kind:"addon",name:"Sun Position",g:"sun",lic:"GPL",src:"extensions.blender.org",maker:"pioverfour",
    what:"The true sun of a place, a day and an hour, so a scene's Day light falls as it would there; it suits the Day and Night views.",where:"In Blender: the World's properties, Sun Position."},
  {id:"looptools",kind:"addon",name:"LoopTools",g:"loop",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Tools for shaping a model by hand: rings made round, curves made smooth, two edges bridged.",where:"In Blender: in Edit Mode, the right-click menu, LoopTools."},
  {id:"blendergis",kind:"addon",name:"BlenderGIS",g:"globe",lic:"GPL",src:"its maker's own page",maker:"domlysz",
    what:"Real ground and maps in Blender: heights of the land and streets from OpenStreetMap, credited as their licence asks.",where:"In Blender: the GIS menu.",
    later:"BlenderGIS is not on Blender's platform: it comes from its maker's own page, which Opes could not check yet. It comes in a later build, checked as the others are."},
  {id:"svgedit",kind:"web",name:"A vector editor",g:"shape",what:"Draw and edit SVG pictures in a tab of the app (SVG-Edit).",lic:"MIT",src:"SVG-Edit's own releases"},
  {id:"minipaint",kind:"web",name:"An image editor",g:"pic",what:"Crop, resize and touch up pictures in a tab (miniPaint).",lic:"MIT",src:"miniPaint's own releases"},
  {id:"editor3d",kind:"web",name:"A 3D editor",g:"cube",what:"Arrange 3D scenes in a tab (three.js's editor).",lic:"MIT",src:"three.js's own releases"},
  {id:"c-blender",kind:"conn",name:"Blender",g:"cube",what:"Blender's own lab connector: a model may build and change a scene in Blender, with your yes for each step.",may:["Read the scene","Change the scene","Render"],pages:["Chat","Code"]},
  {id:"c-folders",kind:"conn",name:"Your folders",g:"folder",what:"Read the folders you choose. Writing asks each time.",may:["Read","Write, asking each time"],pages:["Chat","Lector"]},
  {id:"c-web",kind:"conn",name:"The web, through Clavis",g:"globe",what:"Fetch and read a page as Clavis shows it, its trackers kept off.",may:["Fetch a page","Search"],pages:["Chat","Vocatio"]},
  {id:"c-vesta",kind:"conn",name:"Vesta",g:"cal",what:"Read your days, and add a reminder when you ask.",may:["Read your days","Add a reminder"],pages:["Chat"]},
  {id:"c-schedae",kind:"conn",name:"Schedae",g:"note",what:"Read your quick notes, and write a new one when you ask.",may:["Read your notes","Write a note"],pages:["Chat"]},
  /* 8.31: the Libraries, joined to Blender */
  {id:"polyhaven",kind:"lib",name:"Poly Haven",g:"sun",live:true,lic:"CC0",src:"polyhaven.com",
    what:"Light for 3D scenes (studio and sky light, as HDRIs), surfaces and models, all free, made by its own artists. Look inside it here, search it, and open any piece on its own page.",
    whatP:"Light for 3D pictures (studio and sky light), surfaces and models, all free, made by its own artists. Look inside it here, search it, and open any piece on its own page.",
    blend:"In Blender, a light from Poly Haven becomes the World that lights the whole scene and shines in every reflection, and a surface becomes a material on a model. Press to see Blender.",
    blendP:"In Blender, a light from Poly Haven lights the whole picture and shines in every reflection, and a surface dresses a model. Press to see Blender."},
  {id:"ambientcg",kind:"lib",name:"ambientCG",g:"layers",lic:"CC0",src:"ambientcg.com",
    what:"Materials for 3D scenes, all free: each with its own maps (its colour, roughness and relief, and its metal where it is metal), with light (HDRIs) and models too. Its lists open on its own site, in a tab of the browser.",
    whatP:"Materials for 3D pictures, all free: each with its own colour, roughness and relief, with light and models too. Its lists open on its own site, in a tab of the browser.",
    blend:"In Blender, an ambientCG material's maps make one material for a model, and its HDRIs light a scene as Poly Haven's do. Press to see Blender.",
    blendP:"In Blender, an ambientCG material dresses a model, and its light lights a picture as Poly Haven's does. Press to see Blender."},
  /* 8.47: Sketchfab, models and scans shared by their makers; looked inside here for CC BY or CC0 pieces, each with its maker and licence */
  {id:"sketchfab",kind:"lib",name:"Sketchfab",g:"scan",live:"sf",lic:"CC BY",src:"sketchfab.com",
    what:"Models and scans of real things, shared by their makers to download for free. Search it here for pieces under CC BY or CC0; each shows its maker and its licence, and CC BY asks that the maker be named wherever the piece is used.",
    whatP:"Models and scans of real things, shared by their makers to download for free. Look in it here for pieces under CC BY or CC0; each shows its maker and its licence, and CC BY asks that the maker be named wherever it is used.",
    blend:"In Blender, a model from Sketchfab comes in through File, Import, glTF 2.0. Name its maker wherever you use it, as CC BY asks. Press to see Blender.",
    blendP:"In Blender, a model from Sketchfab comes in through File, Import, glTF 2.0. Name its maker wherever you use it, as CC BY asks. Press to see Blender."},
  /* 8.66: the ground of La Citadelle, and the film of the Quiet Screen's falls; libraries of the made things, not of Blender's scenes (side) */
  {id:"srtm",kind:"lib",name:"NASA SRTM",g:"mount",lic:"Public domain",src:"the AWS Terrain Tiles",side:true,made:true,to:"blender45",
    sub:"Free to download · public domain, with its credit",
    licTip:"The AWS Terrain Tiles list it as a public domain survey and ask for its credit: \u201cSRTM data courtesy of the U.S. Geological Survey\u201d. Its first terms kept a copyright for copies sent beyond the United States, so read them before using it in work that is sold.",
    srcTip:"Its keys open the AWS Terrain Tiles page and NASA's page on the mission, in a tab of the browser. Opes itself asks nothing of either.",
    what:"The true height of the ground, measured from space by NASA's Shuttle Radar Topography Mission, about every 30 metres. La Citadelle stands on its real mountain from this survey (the tile N19W073), as the AWS Terrain Tiles serve it.",
    whatP:"The true height of the ground, measured from space by NASA's Shuttle Radar Topography Mission, about every 30 metres. La Citadelle stands on its real mountain from this survey (the tile N19W073), as the AWS Terrain Tiles serve it.",
    joinT:"With Blender 4.5 LTS",
    blend:"A small Python program reads a tile of heights, and Blender 4.5 LTS makes it the ground of a scene, a grid of the real mountain. Press to see Blender 4.5 LTS.",
    keys:[["The AWS Terrain Tiles","https://registry.opendata.aws/terrain-tiles/",true],["NASA's page on the mission","https://www.earthdata.nasa.gov/data/instruments/srtm"]],
    credit:"SRTM data courtesy of the U.S. Geological Survey, as the AWS Terrain Tiles ask."},
  {id:"commons",kind:"lib",name:"Wikimedia Commons",g:"film",lic:"Each its own licence",src:"commons.wikimedia.org",side:true,made:true,to:"ffmpeg",
    sub:"Free to download · each piece under its own licence",
    licTip:"Each film, picture and sound carries its own licence, shown on its page, such as CC0 or the public domain (free for any use), CC BY (its maker named) or CC BY-SA (its maker named, and what is made from it shared alike).",
    srcTip:"Its keys open Wikimedia Commons in a tab of the browser, with your words. Opes itself asks nothing of it.",
    what:"Films, pictures and sounds given freely by their makers, each with its own licence on its page. The Quiet Screen's waterfalls are a film from there: a real waterfall, filmed by David Nind and given to the public domain (CC0).",
    whatP:"Films, pictures and sounds given freely by their makers, each with its own licence on its page. The Quiet Screen's waterfalls are a film from there: a real waterfall, filmed by David Nind and given to the public domain (CC0).",
    joinT:"With FFmpeg",
    blend:"FFmpeg reads a film from Wikimedia Commons frame by frame, and a small Python program makes it moving water: the falls were made this way. Press to see FFmpeg.",
    keys:[["Search it","https://commons.wikimedia.org/w/index.php?title=Special:MediaSearch&type=video&search=",true,"Search Wikimedia Commons: waterfall, river, rain…"],["Its films","https://commons.wikimedia.org/wiki/Category:Videos"]],
    credit:"From Wikimedia Commons (commons.wikimedia.org): each piece under the licence on its own page."}];
var PROGS=TOOLS.filter(function(t){return t.kind==="prog";}),LIBS=TOOLS.filter(function(t){return t.kind==="lib";}),
  HEADS=PROGS.filter(function(t){return !t.rides&&!t.side;}),LIBS3D=LIBS.filter(function(t){return !t.side;});   /* 8.47: the heads keep their five programs; MPFB rides with Blender (8.66: and the rows beside them stay off) */
function byId(id){for(var i=0;i<TOOLS.length;i++)if(TOOLS[i].id===id)return TOOLS[i];return null;}
/* 8.66: the row that is the same copy as another here (Blender 4.5 LTS on an Intel Mac, where the Blender above is 4.5 LTS); and kept, either way */
function sameAs(t){var x=info(t).same;return x?byId(x):null;}
function has(t){var o=sameAs(t);return kept(t)||!!(o&&kept(o));}
/* 9.08: a row kept for one kind of computer (Blender 5.0, 5.1 and 5.2: a Mac with Apple silicon) is shown only where the computer app lists it */
function shown908(t){return !t.own908||!!(APP.state&&APP.state.tools&&APP.state.tools[t.id]);}
function connOn(t){var c=ST.conn[t.id];return c?!!c.on:false;}
function connPages(t){var c=ST.conn[t.id];return c&&c.pages?c.pages:t.pages.slice();}
/* what the computer app says it keeps (desktop/app_tools_847.py): {platform, computer, tools:{blender:{kept, version, offered, size, sha, path, needs, getting}}, jobs:[...]} */
var APP={state:null,busy:{},jobs:[]};
function kept(t){var s=APP.state&&APP.state.tools&&APP.state.tools[t.id];return !!(s&&s.kept);}
function info(t){return APP.state&&APP.state.tools&&APP.state.tools[t.id]||{};}
function refresh(){if(!hasApp())return Promise.resolve(null);return call("tools_state").then(function(s){if(s&&s.ok){APP.state=s;APP.jobs=s.jobs||[];
    TOOLS.forEach(function(t){var x=s.tools&&s.tools[t.id];if(x&&x.getting&&!APP.busy[t.id])watchGet(t);});}paintAll();refresh9();return s;});}
var S={tab:"prog",sel:"blender"};
function words(){var p=phx();return {
  lede:p?"Programs kept on your computers, pictures made for you while you wait, and connections that let the model reach your files and the web. Each one checked; each one with your yes."
        :"The tools of your studio: programs kept on your computers, renders made in the background, and connectors that let a model reach your files, the web and your other apps. Each one checked; each one with your yes.",
  hint:p?"Drag the disc to turn it; point at a sign to name its tool; press it to open it.":"Point at the astrolabe to still it; press a setting to open its tool, and the seal at its heart for Ingenium's own flourish.",
  /* 8.44 (Phaistos 3.37): the words under the astrolabe drawn in 3D (modules/r443.js) */
  hint3:p?"Point at a planet to name its tool, and press it to open it. Drag to turn the astrolabe. Press the Phi for a flourish.":"Point at a planet to name its tool, and press it to open it. Drag to turn the astrolabe. Press the seal for Ingenium's own flourish.",
  seg:p?["Programs","In Phaistos","Connections","Libraries","Add-ons"]:["Programs","In the app","Connectors","Libraries","Add-ons"],model:p?"The model":"A model",conn:p?"connections":"connectors"};}
function toast(m){try{if(W.toast){W.toast(m);return;}}catch(e){}var t=$("insToast");if(!t){t=mk("div","");t.id="insToast";t.style.cssText="position:fixed;left:50%;bottom:22px;transform:translate(-50%,30px);opacity:0;padding:10px 16px;border-radius:14px;background:var(--sk-hi,#fff);box-shadow:var(--sk-keyhi);font-size:13px;color:var(--sk-ink1);transition:transform .35s cubic-bezier(.34,1.35,.64,1),opacity .3s;z-index:400;pointer-events:none";D.body.appendChild(t);}
  t.textContent=m;t.style.opacity="1";t.style.transform="translate(-50%,0)";clearTimeout(t.__k);t.__k=setTimeout(function(){t.style.opacity="0";t.style.transform="translate(-50%,30px)";},2800);}
function pulse(e){if(!e)return;e.classList.remove("ins-pulse");void e.offsetWidth;e.classList.add("ins-pulse");try{e.scrollIntoView({block:"nearest",behavior:still()?"auto":"smooth"});}catch(x){}}

/* ---------------- the page and its key ---------------- */
var sec=null,HD=null,built=false,A3=null;   /* A3: the astrolabe in 3D (modules/r443.js, 8.44), where it can be drawn */
function navKey(){var b=D.querySelector('.nav-btn[data-page="instrumenta"]');if(b)return b;var d=D.querySelector(".dock")||D.querySelector("nav");if(!d)return null;
  b=mk("button","nav-btn");b.type="button";b.setAttribute("data-page","instrumenta");b.setAttribute("onclick","go('instrumenta')");b.title="Opes: your tools";b.innerHTML=I.tools+"Opes";
  var labs=[].slice.call(d.querySelectorAll(".grp-label")),make=null,learn=null;labs.forEach(function(l){var t=(l.getAttribute("data-r431")||l.textContent||"").trim().toLowerCase();if(t.indexOf("make")===0)make=l;if(t.indexOf("learn")===0)learn=l;});
  /* Phaistos: among its Minds, after Concordia (its own groups: Talk, Minds, Help) */
  var cc=d.querySelector('.nav-btn[data-page="blend"]')||d.querySelector('.nav-btn[data-page="concordia"]');if(phx()&&cc){d.insertBefore(b,cc.nextSibling);return b;}
  /* in Make, after its last page (Adamas, Fabrica), so it folds with Make; else before Learn */
  if(make){var n=make.nextElementSibling,last=make;while(n&&!n.classList.contains("grp-label")){if(n.classList.contains("nav-btn"))last=n;n=n.nextElementSibling;}d.insertBefore(b,last.nextSibling);}else if(learn){d.insertBefore(b,learn);}
  else{var c=d.querySelector('.nav-btn[data-page="concordia"]')||d.querySelector('.nav-btn[data-page="models"]');if(c&&c.nextSibling)d.insertBefore(b,c.nextSibling);else d.appendChild(b);}
  return b;}
function section(){if(sec&&sec.isConnected)return sec;sec=$("page-instrumenta");if(sec)return sec;var main=D.querySelector(".main");if(!main)return null;
  sec=mk("section","section");sec.id="page-instrumenta";sec.setAttribute("aria-label","Opes");main.appendChild(sec);
  try{if(W.PAGES&&W.PAGES.indexOf("instrumenta")<0)W.PAGES.push("instrumenta");}catch(e){}return sec;}
function build(){if(built&&sec&&sec.isConnected&&HD&&HD.el.isConnected)return true;var s=section(),K=KIT();if(!s||!K)return false;s.innerHTML="";s.classList.add("sk-on");
  var wd=words();
  HD=K.hero({title:"Opes",eyebrow:"The Observatory · your tools",lede:wd.lede,
    keys:[{pri:true,ico:I.get,txt:"Get a tool",id:"insGet",fn:function(){S.tab="prog";var f=PROGS.filter(function(t){return !kept(t)&&shown908(t);})[0];S.sel=f?f.id:"blender";shelf();detail();pulse($("insTool"));}},
          {ico:I.render,txt:phx()?"Make a picture":"Render a scene",id:"insRender",fn:function(){S.tab="prog";S.sel="blender";shelf();detail();setTimeout(function(){pulse($("insRenderCard"));},80);}}],
    says:" ",hint:wd.hint});
  s.appendChild(HD.el);
  /* 8.44 (Phaistos 3.37): the floating astrolabe in 3D across the whole head, in both apps (modules/r443.js); where it cannot be drawn,
     the head of 8.28 (Ingenium's astrolabe in CSS, Phaistos's golden disc over its pool) */
  A3=null;
  try{if(W.OpesAstroHead)A3=W.OpesAstroHead.mount(HD,{phx:phx(),shown:shown,
    info:function(id){var t=byId(id);return t?{name:t.name,status:kept(t)?"Kept on this computer":"Press to see how to get it"}:null;},
    open:function(id){if(!byId(id))return;S.tab="prog";S.sel=id;shelf();detail();pulse($("insTool"));},
    fallback:function(){A3=null;if(!HD||!HD.el.isConnected)return;if(phx())PH.mount(HD);else AS.mount(HD,K);if(HD.hint)HD.hint.textContent=wd.hint;wake();}});}catch(e){A3=null;}
  if(A3){if(HD.hint)HD.hint.textContent=wd.hint3;}else if(phx())PH.mount(HD);else AS.mount(HD,K);
  var stepsRow=K.steps([{name:"Get",sub:"From the makers' own address"},{name:"Check",sub:"Against their fingerprint"},{name:"Keep",sub:"In the app's own folder"},{name:"Use",sub:"Open, render, connect"}],function(i){
    var t=byId(S.sel);if(!t||t.kind==="conn"||t.kind==="lib"){S.tab="prog";S.sel="blender";shelf();detail();}
    var id=["insPcs","insSha","insKeep","insActs"][i];setTimeout(function(){var e=$(id);pulse(e);if(i===1){var k=e&&e.querySelector(".ins-tick");if(k){k.classList.remove("on");setTimeout(function(){k.classList.add("on");},220);}}},60);});
  stepsRow.classList.add("ins-steps");s.appendChild(stepsRow);
  var pn=mk("div","ins-panels");
  pn.innerHTML='<section class="ins-pn" id="insShelf"><div class="ins-pnh"><div><small>The shelf</small><h3>Your tools</h3></div><span class="ins-chev">'+I.chev+'</span></div><div class="ins-pnb"><div class="ins-seg" id="insSeg"></div><div id="insList"></div></div></section>'+
    '<section class="ins-pn" id="insTool"><div class="ins-pnh"><div><small>The tool</small><h3 id="insToolName">Blender</h3></div><span class="ins-chev">'+I.chev+'</span></div><div class="ins-pnb" id="insDet"></div></section>'+
    '<section class="ins-pn" id="insWork"><div class="ins-pnh"><div><small>At work</small><h3>Now and lately</h3></div><span class="ins-chev">'+I.chev+'</span></div><div class="ins-pnb" id="insFeed"></div></section>'+
    '<section class="ins-pn ins9-made" id="ins9Made"><div class="ins-pnh"><div><small>Made in Opes</small><h3>Your works</h3></div><span class="ins-chev">'+I.chev+'</span></div><div class="ins-pnb"><div class="ins9-start" id="ins9Start"></div><div id="ins9Gal"></div></div></section>';
  s.appendChild(pn);var pr=mk("div","ins-promises");pr.id="insPromises";s.appendChild(pr);
  [].forEach.call(pn.querySelectorAll(".ins-pnh"),function(h){h.addEventListener("click",function(){h.parentNode.classList.toggle("folded");});});
  built=true;paintAll();refresh();return true;}
function paintAll(){if(!built)return;says();shelf();detail();feed();promises();gallery();}
function says(){if(!HD)return;var s=HD.words.querySelector(".skh-says");if(!s)return;var k=PROGS.filter(function(t){return has(t)&&shown908(t);}).length,on=TOOLS.filter(function(t){return t.kind==="conn"&&connOn(t);}).length;
  s.innerHTML="";var a=mk("button","ins-chip",k+" kept · "+(PROGS.filter(shown908).length-k)+" to choose"),b=mk("button","ins-chip",on+" "+words().conn+" on");a.type=b.type="button";a.style.marginRight="6px";
  a.onclick=function(){S.tab="prog";shelf();pulse($("insShelf"));};b.onclick=function(){S.tab="conn";S.sel="c-folders";shelf();detail();pulse($("insShelf"));};s.appendChild(a);s.appendChild(b);
  var c=mk("button","ins-chip",LIBS.length+" free libraries");c.type="button";c.style.marginLeft="6px";c.onclick=function(){S.tab="lib";S.sel=LIBS[0].id;shelf();detail();pulse($("insShelf"));};s.appendChild(c);
  if(!hasApp()){var inApp=!!api(),n=mk("span","",inApp?"  Getting, checking and running programs comes to this computer app in a coming build; this page shows them now.":phx()?"  Programs are kept and run on your Mac or PC, in the Phaistos app.":"  Programs are kept and run on your Mac or PC, in the Ingenium app.");n.style.cssText="display:block;margin-top:8px";s.appendChild(n);}}
/* ---------------- the shelf ---------------- */
function shelf(){var wd=words(),sg=$("insSeg"),L=$("insList");if(!sg||!L)return;sg.innerHTML="";
  [["prog",wd.seg[0]],["addon",wd.seg[4]],["web",wd.seg[1]],["conn",wd.seg[2]],["lib",wd.seg[3]]].forEach(function(x){var b=mk("button","",x[1]);b.type="button";b.setAttribute("aria-pressed",S.tab===x[0]?"true":"false");
    b.onclick=function(){S.tab=x[0];var f=TOOLS.filter(function(t){return t.kind===x[0];})[0];S.sel=f.id;shelf();detail();};sg.appendChild(b);});
  L.innerHTML="";TOOLS.filter(function(t){return t.kind===S.tab&&shown908(t);}).forEach(function(t,i){var on=t.kind==="addon"?addOn9(t):t.kind==="conn"?connOn(t):t.kind==="lib"?true:has(t),same=sameAs(t),
      sub=t.kind==="addon"?addonSub9(t):t.kind==="lib"?"Free · "+t.lic+" · "+t.src:t.kind==="conn"?(on?"On · "+connPages(t).join(", "):"Off"):same?(on?"The same copy as "+same.name+", on this Mac":"Comes with "+same.name+" on this Mac"):on?"Kept on "+(APP.state&&APP.state.computer||"this computer"):APP.busy[t.id]?"Coming…":t.rides&&!kept(byId(t.rides))?"Needs "+byId(t.rides).name+" first":"Not here yet";
    var r=mk("button","ins-row",'<span class="ins-medal">'+I[t.g]+'</span><span><b>'+t.name+'</b><small>'+sub+'</small></span><span class="ins-jewel'+(on?"":" off")+'"></span>');
    r.type="button";r.style.animationDelay=(i*0.04)+"s";r.setAttribute("aria-pressed",S.sel===t.id?"true":"false");r.onclick=function(){S.sel=t.id;shelf();detail();(A3||AS).focus(t.id);};L.appendChild(r);});}
/* ---------------- the tool ---------------- */
function detail(){var t=byId(S.sel),d=$("insDet");if(!t||!d)return;$("insToolName").textContent=t.name;d.innerHTML="";var box=mk("div","ins-det");d.appendChild(box);var inf=info(t);
  box.appendChild(mk("div","ins-top",'<span class="ins-medal big">'+I[t.g]+'</span><div><h2>'+t.name+'</h2><div class="sub">'+(t.kind==="prog"?((inf.version||inf.offered)?(inf.version||inf.offered)+" · ":"")+t.lic+(/ and /.test(t.lic)?" licences":" licence"):t.kind==="lib"?(t.sub?t.sub:t.lic==="CC0"?"Free for any use · CC0 licence":"Free to download · "+t.lic+" or CC0, piece by piece"):t.kind==="addon"?((ad9(t)?ad9(t).version+" · ":"")+t.lic+" licence · a Blender add-on"):t.kind==="web"?"Opens in a tab · "+t.lic+" licence":(connOn(t)?"On":"Off"))+'</div></div>'));
  box.appendChild(mk("p","ins-what",phx()&&t.whatP?t.whatP:t.what));
  if(t.kind==="conn")return connDetail(t,box);
  if(t.kind==="lib")return libDetail(t,box);
  if(t.kind==="addon")return addonDetail9(t,box);
  var ch=mk("div","ins-chips");
  [[inf.size||"Its size is read when it is offered","The size its makers publish, read before anything is fetched."],(/ and /.test(t.lic)?[t.lic+" licences","Free and open: their licences are read and kept with it."]:[t.lic+" licence","Free and open: its licence is read and kept with it."]),["From "+t.src,"It comes only from "+t.src+"; any other address is refused."]].forEach(function(c){
    var b=mk("button","ins-chip",c[0]);b.type="button";b.onclick=function(){toast(c[1]);};ch.appendChild(b);});box.appendChild(ch);
  var pc=mk("div","ins-card",'<h4>Your computers</h4><div class="ins-chips" style="margin:6px 0 0"></div>');pc.id="insPcs";var pw=pc.querySelector(".ins-chips"),same=sameAs(t),k=has(t),here=APP.state&&APP.state.computer||"this computer";
  var b0=mk("button","ins-chip",'<span class="dot'+(k?"":" no")+'"></span>'+here+(same?(k?" · the same copy as "+same.name:" · comes with "+same.name):k?" · kept":APP.busy[t.id]?" · "+(APP.busy[t.id].pct||0)+"%":" · get it"));b0.type="button";
  b0.onclick=function(e){e.stopPropagation();if(same)toast(sameWhy(same));else if(k)toast(t.name+" is kept on "+here+".");else getIt(t);};pw.appendChild(b0);
  var b1=mk("button","ins-chip",'<span class="dot no"></span>Your other computers');b1.type="button";b1.onclick=function(e){e.stopPropagation();toast(t.own908?"Opes keeps this Blender on a Mac with Apple silicon only. On your other computers, Opes offers Blender and Blender 4.5 LTS.":"Each of your computers keeps its own copy: open the app there and press Get it.");};pw.appendChild(b1);
  pc.onclick=function(){pulse(pc);};box.appendChild(pc);
  if(t.app){var sha=inf.sha||"";var sh=mk("div","ins-card",'<h4>'+(sha?'<span class="ins-tick on">'+I.check+'</span> ':'')+(sha?"Checked against its makers' fingerprint":"Checked before it is kept")+'</h4><div class="line">'+
      (sha?"The SHA-256 of the download matched the list on "+listAt904(t)+". Press to see it.":"The download's SHA-256 must match the list its makers publish on "+listAt904(t)+", or nothing is kept.")+'</div><div class="mono" style="display:none;margin-top:8px">'+(sha||"")+'</div>');
    sh.id="insSha";sh.onclick=function(){var m=sh.querySelector(".mono");if(sha)m.style.display=m.style.display==="none"?"block":"none";var kk=sh.querySelector(".ins-tick");if(kk){kk.classList.remove("on");setTimeout(function(){kk.classList.add("on");},200);}else toast("Nothing is kept until its fingerprint matches.");};box.appendChild(sh);}
  var kp=mk("div","ins-card",'<h4>Kept</h4><div class="line">'+(same?sameWhy(same):k?"In the app's own folder"+(inf.path?" ("+inf.path+")":"")+", apart from everything else on the computer.":"Not kept on this computer yet.")+'</div>');
  kp.id="insKeep";kp.onclick=function(){toast(same?sameWhy(same):k?"Removing it leaves nothing behind: its folder goes with it.":"Press Get it to keep it here.");};box.appendChild(kp);
  if(t.id==="blender")box.appendChild(libsFor());
  if((t.id==="blender"||t.id==="blender45"||t.own908)&&has9()&&has(t)){box.appendChild(roomCard9(t));box.appendChild(newerCard9());}
  if(t.id==="blender45")box.appendChild(madeOf());
  var acts=mk("div","ins-acts");acts.id="insActs";
  function key(txt,pri,fn,dis){var b=mk("button","ins-k"+(pri?" pri":""),txt);b.type="button";b.onclick=fn;if(dis)b.disabled=true;acts.appendChild(b);return b;}
  if(!t.app||(t.p9&&hasApp()&&!has904())){key("Get it",true,function(){toast(t.later||(t.p9?t.name+" comes to this computer app in a coming build.":t.name+" comes to Opes in a later build: Blender, Blender 4.5 LTS and MPFB are the first."));});}
  else if(!hasApp()){key("Get it",true,function(){toast(api()?"Getting "+t.name+" comes to this computer app in a coming build.":phx()?"Open Phaistos on your Mac or PC to get "+t.name+".":"Open Ingenium on your Mac or PC to get "+t.name+".");});}
  else if(t.rides&&!k&&!kept(byId(t.rides))){key("Get "+byId(t.rides).name+" first",true,function(){S.sel=t.rides;shelf();detail();pulse($("insTool"));});}
  else if(same&&!k){key("Get "+same.name+" above",true,function(){S.sel=same.id;shelf();detail();pulse($("insTool"));});}
  else if(same){key("Open",true,function(){call("tools_open",t.id).then(function(r){toast(r&&r.ok?same.name+" opens in its own window: on this Mac it is "+t.name+".":"It could not be opened"+(r&&r.why?": "+r.why:"."));});});
    key(phx()?"Make a picture":"Render a scene",false,function(){pulse($("insRenderCard"));});
    key("Go to "+same.name,false,function(){S.sel=same.id;shelf();detail();pulse($("insTool"));});}
  else if(k&&t.p9){keys904(t,key);}
  else if(k){key("Open",true,function(){call("tools_open",t.id).then(function(r){toast(r&&r.ok?(t.rides?byId(t.rides).name+" opens, with "+t.name+" in its side panel (press N).":t.name+" opens in its own window."):"It could not be opened"+(r&&r.why?": "+r.why:"."));});});
    if(!t.rides)key(phx()?"Make a picture":"Render a scene",false,function(){pulse($("insRenderCard"));});
    key("Remove",false,function(){if(!confirm("Remove "+t.name+" from this computer? Its folder goes with it."))return;call("tools_remove",t.id).then(function(){refresh();toast(t.name+" was removed.");});});}
  else{key(APP.busy[t.id]?"Getting it…":"Get it",true,function(){getIt(t);},!!APP.busy[t.id]);
    if(APP.busy[t.id])key("Stop",false,function(){call("tools_cancel",t.id);});}
  if(t.p9&&t.from)box.appendChild(fromCard904(t));
  box.appendChild(acts);
  if(t.app&&k&&!t.rides&&!t.p9)renderCard(box,t);}
/* 8.66: why one copy serves two rows on this Mac */
function sameWhy(o){return "On this Mac, "+o.name+" is already 4.5 LTS: Blender makes no newer build for an Intel Mac, so one copy serves both rows.";}
/* 8.66: what made La Citadelle, each part a key to its row */
function madeOf(){var p=phx(),c=mk("div","ins-card","");c.id="insMade";c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.mount+'</span>What made La Citadelle</h4><div class="line"></div><div class="ins-chips" style="margin:8px 0 0"></div><div class="line" style="margin-top:10px"></div><div class="ins-chips" style="margin:8px 0 0"></div>';
  var ln=c.querySelectorAll(".line"),ch=c.querySelectorAll(".ins-chips");
  ln[0].textContent=p?"Its ground is NASA's survey of the real mountain; its fortress, forest and light were made and drawn in Blender 4.5 LTS; small Python programs, with NumPy and Pillow, read the survey and made the Quiet Screen's pictures."
    :"Its ground is NASA's survey of the real mountain; its fortress, forest and light were made and rendered in Blender 4.5 LTS; small Python programs, with NumPy and Pillow, read the survey and made the Quiet Screen's pictures.";
  ln[1].textContent="The Quiet Screen's own parts: its clouds are photographs from Poly Haven, its gulls come from a Sketchfab model, and its waterfalls are a film from Wikimedia Commons, read with FFmpeg.";
  [["srtm","python"],["polyhaven","sketchfab","commons","ffmpeg"]].forEach(function(ids,i){ids.forEach(function(id){var t=byId(id);if(!t)return;var b=mk("button","ins-chip",t.name);b.type="button";
    b.onclick=function(e){e.stopPropagation();S.tab=t.kind;S.sel=t.id;shelf();detail();pulse($("insTool"));};ch[i].appendChild(b);});});
  return c;}
/* ---------------- a library (8.31): Poly Haven or ambientCG, joined to Blender ---------------- */
var LIB={kind:"hdris",q:"",list:null,busy:false,n:12,pick:null,why:""},LIBCACHE={};
var PH_PIC=/^https:\/\/cdn\.polyhaven\.com\//;   /* Poly Haven's pictures come only from its own address */
function openSite(u){try{if(W.IngBrowser&&typeof W.IngBrowser.open==="function"){W.IngBrowser.open(u);return;}}catch(e){}try{W.open(u,"_blank","noopener");}catch(e){}}
function toBlender(id){S.tab="prog";S.sel=typeof id==="string"&&byId(id)?id:"blender";shelf();detail();pulse($("insTool"));}
function libDetail(t,box){var p=phx(),bl=p&&t.blendP?t.blendP:t.blend,jt=t.joinT||(p?"With Blender":"Joined to Blender"),to=byId(t.to)||byId("blender");
  var ch=mk("div","ins-chips");
  [t.licTip?[t.lic,t.licTip]:t.lic==="CC0"?["CC0 licence","Free for any use, even in work that is sold, with no credit needed: CC0 1.0, as "+t.src+" states it."]
     :["CC BY or CC0","Each piece carries its own licence, shown with it: CC BY (free for any use, its maker named wherever it is used) or CC0 (free for any use, with no credit needed). Opes looks only for those two."],
   ["From "+t.src,t.srcTip||"Opes asks only "+t.src+(t.live?" and its own picture address":"")+(t.live==="sf"?", and only when you press; it sends only the words you search for.":", and only when you press; it sends nothing of yours.")],
   [jt,bl]].forEach(function(c){var b=mk("button","ins-chip",c[0]);b.type="button";b.onclick=function(){toast(c[1]);};ch.appendChild(b);});
  box.appendChild(ch);
  var bj=mk("div","ins-card",'<h4><span class="ico">'+I[to.g]+'</span>'+jt+'</h4><div class="line"></div>');bj.querySelector(".line").textContent=bl;
  bj.onclick=function(){toBlender(to.id);};box.appendChild(bj);
  if(t.live==="sf")lookSF(t,box);else if(t.live)lookInside(t,box);else if(t.keys)siteKeys(t,box);else acgKeys(t,box);}
/* 8.66: a library whose lists are on its own site: each key opens one in a tab of the browser (with her words, where it searches) */
function siteKeys(t,box){var p=phx(),c=mk("div","ins-card","");c.id="insSite";c.style.cursor="default";var srch=t.keys.filter(function(k){return k[3];})[0];
  c.innerHTML='<h4><span class="ico">'+I[t.g]+'</span>'+(p?"Look inside":"Look inside "+t.name)+'</h4><div class="line"></div>'+
    (srch?'<div class="ins-lib-q"><input id="insSiteQ" type="search" autocomplete="off" spellcheck="false"></div>':'')+'<div class="ins-acts" id="insSiteKeys" style="margin:0"></div><div class="ins-credit"></div>';
  c.querySelector(".line").textContent=t.name+" shows its own pages: each key opens one in a tab of the browser"+(srch?", with your words.":".");
  c.querySelector(".ins-credit").textContent=t.credit||"";
  box.appendChild(c);var q=c.querySelector("#insSiteQ"),ks=c.querySelector("#insSiteKeys");if(q){q.placeholder=srch[3];q.setAttribute("aria-label","Search "+t.name);}
  function go(k){var w=q?q.value.trim():"";openSite(k[1]+(k[3]?encodeURIComponent(w):""));}
  t.keys.forEach(function(k){var b=mk("button","ins-k"+(k[2]?" pri":""),k[0]);b.type="button";b.onclick=function(){go(k);};ks.appendChild(b);});
  if(q)q.addEventListener("keydown",function(e){if(e.key==="Enter")go(srch);});}
/* Poly Haven: its list, asked for on her press only, searched here, its pictures as raised tiles; a piece opens on its own page */
function lookInside(t,box){var p=phx(),c=mk("div","ins-card","");c.id="insLib";c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.sun+'</span>'+(p?"Look inside":"Look inside Poly Haven")+'</h4><div class="line" id="insLibLine"></div><div class="ins-seg" id="insLibKind" style="margin:10px 0 0"></div>'+
    '<div class="ins-lib-q"><input id="insLibQ" type="search" autocomplete="off" spellcheck="false" aria-label="Search Poly Haven"></div><div class="ins-lib-grid" id="insLibGrid" role="list" aria-label="Poly Haven"></div>'+
    '<div id="insLibPick"></div><div class="ins-credit">From Poly Haven (polyhaven.com), free under CC0.</div>';
  box.appendChild(c);
  var q=c.querySelector("#insLibQ");q.placeholder=p?"Look for studio, marble, gold…":"Search Poly Haven: studio, marble, gold…";q.value=LIB.q;
  q.addEventListener("input",function(){LIB.q=q.value;LIB.n=12;paintLib();});q.addEventListener("keydown",function(e){if(e.key==="Enter"&&!LIB.list)fetchLib();});
  var sg=c.querySelector("#insLibKind");[["hdris",p?"Light":"Light (HDRIs)"],["textures","Surfaces"],["models","Models"]].forEach(function(x){var b=mk("button","",x[1]);b.type="button";
    b.setAttribute("aria-pressed",LIB.kind===x[0]?"true":"false");
    b.onclick=function(){if(LIB.kind===x[0])return;LIB.kind=x[0];LIB.list=LIBCACHE[x[0]]||null;LIB.n=12;LIB.pick=null;LIB.why="";
      [].forEach.call(sg.children,function(y){y.setAttribute("aria-pressed",y===b?"true":"false");});if(LIB.list)paintLib();else fetchLib();};sg.appendChild(b);});
  paintLib();}
function fetchLib(){if(LIB.busy)return;var kind=LIB.kind;if(LIBCACHE[kind]){LIB.list=LIBCACHE[kind];paintLib();return;}
  LIB.busy=true;LIB.why="";paintLib();
  /* Poly Haven's API terms: each request names the app (here as its referrer, on a Mac or PC, where the page has an address of its own) */
  var o={credentials:"omit"};try{if(/^https?:$/.test(location.protocol)){o.referrer=location.origin+"/"+(phx()?"Phaistos":"Ingenium")+"-Opes";o.referrerPolicy="unsafe-url";}}catch(e){}
  var go=function(){return fetch("https://api.polyhaven.com/assets?type="+kind,o);};
  /* where the browser refuses the named referrer, the list is asked for without it */
  go().catch(function(e){if(!o.referrer)throw e;delete o.referrer;delete o.referrerPolicy;return go();}).then(function(r){if(!r.ok)throw new Error("it answered "+r.status);return r.json();}).then(function(j){
    var a=Object.keys(j||{}).map(function(id){var x=j[id]||{},cat=[].concat(x.categories||[],x.category||[]).join(" ");
      return {id:id,name:String(x.name||id),find:(String(x.name||id)+" "+(x.tags||[]).join(" ")+" "+cat).toLowerCase(),dl:+x.download_count||0,
        by:x.authors?Object.keys(x.authors).join(", "):"",res:x.max_resolution||null,pic:PH_PIC.test(String(x.thumbnail_url||""))?String(x.thumbnail_url):""};})
      .sort(function(m,n){return n.dl-m.dl;});
    LIBCACHE[kind]=a;if(LIB.kind===kind)LIB.list=a;}).catch(function(e){LIB.why=(e&&e.message)||"no answer";}).then(function(){LIB.busy=false;paintLib();});}
function libFound(){var w=LIB.q.toLowerCase().split(/\s+/).filter(Boolean);return (LIB.list||[]).filter(function(x){return w.every(function(v){return x.find.indexOf(v)>=0;});});}
function paintLib(){var g=$("insLibGrid"),ln=$("insLibLine");if(!g)return;g.innerHTML="";var p=phx();
  if(!LIB.list){
    if(ln)ln.textContent=LIB.busy?"Asking Poly Haven for its list…":LIB.why?"Poly Haven did not answer ("+LIB.why+"). Press to ask again.":"Opes asks Poly Haven for its list only when you press; until then nothing is asked of the web.";
    if(!LIB.busy){var k=mk("button","ins-k pri",I.get+(LIB.why?"Ask again":"Look inside"));k.type="button";k.style.gridColumn="1/-1";k.style.justifySelf="start";k.onclick=fetchLib;g.appendChild(k);}
    paintPick();return;}
  var all=libFound(),shown=all.slice(0,LIB.n);
  if(ln)ln.textContent=all.length+(all.length===1?" piece":" pieces")+(LIB.q.trim()?" found":"")+", the most downloaded first."+(p?"":" Press one to see it.");
  shown.forEach(function(x,i){var b=mk("button","ins-tile");b.type="button";b.setAttribute("role","listitem");b.style.animationDelay=Math.min(i,12)*0.03+"s";
    b.setAttribute("aria-pressed",LIB.pick&&LIB.pick.id===x.id?"true":"false");
    if(x.pic){var im=D.createElement("img");im.alt="";im.loading="lazy";im.decoding="async";im.referrerPolicy="no-referrer";im.src=x.pic;b.appendChild(im);}
    var nm=D.createElement("span");nm.textContent=x.name;b.appendChild(nm);
    b.onclick=function(){LIB.pick=x;[].forEach.call(g.querySelectorAll(".ins-tile"),function(y){y.setAttribute("aria-pressed",y===b?"true":"false");});paintPick();};g.appendChild(b);});
  if(!all.length){var nf=mk("div","ins-credit",p?"Nothing found. Try other words.":"Nothing found: try other words, such as studio, metal or stone.");nf.style.gridColumn="1/-1";g.appendChild(nf);}
  if(all.length>LIB.n){var m=mk("button","ins-k sm","Show more");m.type="button";m.style.gridColumn="1/-1";m.style.justifySelf="start";m.onclick=function(){LIB.n+=12;paintLib();};g.appendChild(m);}
  paintPick();}
function paintPick(){var d=$("insLibPick");if(!d)return;d.innerHTML="";var x=LIB.pick;if(!x||!LIB.list)return;var p=phx();
  var w=mk("div","ins-lib-pick"),b=D.createElement("b"),sm=D.createElement("small");b.textContent=x.name;
  sm.textContent=(x.by?"By "+x.by:"")+(x.res&&x.res[0]?(x.by?" · ":"")+"up to "+Math.round(x.res[0]/1024)+"K":"")+(x.by||x.res?" · ":"")+"CC0";w.appendChild(b);w.appendChild(sm);
  var ks=mk("div","ins-acts");ks.style.margin="0";
  var o=mk("button","ins-k pri","Open its page");o.type="button";o.onclick=function(){openSite("https://polyhaven.com/a/"+encodeURIComponent(x.id));toast(p?"Its page opens in the browser; its Download key is there.":"Its page opens in the browser, with its Download key: choose the size there.");};ks.appendChild(o);
  var k2=mk("button","ins-k",p?"With Blender":"Joined to Blender");k2.type="button";k2.onclick=toBlender;ks.appendChild(k2);
  w.appendChild(ks);d.appendChild(w);}
/* 8.47: Sketchfab. Its search answers the app's own address, so it is asked here, on her press only, with only her words, for downloadable
   pieces under CC BY or CC0; its pictures come only from its own picture address; a piece opens on its own page, where it is downloaded */
var SF={q:"",lic:"by",list:null,next:null,busy:false,why:"",pick:null};
var SF_PIC=/^https:\/\/media\.sketchfab\.com\//,SF_PAGE=/^https:\/\/sketchfab\.com\/3d-models\/[a-z0-9-]*[0-9a-f]{32}$/;
function lookSF(t,box){var p=phx(),c=mk("div","ins-card","");c.id="insSf";c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.scan+'</span>'+(p?"Look inside":"Look inside Sketchfab")+'</h4><div class="line" id="insSfLine"></div><div class="ins-seg" id="insSfLic" style="margin:10px 0 0"></div>'+
    '<div class="ins-lib-q"><input id="insSfQ" type="search" autocomplete="off" spellcheck="false" aria-label="Search Sketchfab"></div><div class="ins-lib-grid" id="insSfGrid" role="list" aria-label="Sketchfab"></div>'+
    '<div id="insSfPick"></div><div class="ins-credit">From Sketchfab (sketchfab.com). Each piece keeps its maker and its licence.</div>';
  box.appendChild(c);
  var q=c.querySelector("#insSfQ");q.placeholder=p?"Look for a column, a jar, a carved stone…":"Search Sketchfab: column, jar, carved stone…";q.value=SF.q;
  q.addEventListener("keydown",function(e){if(e.key==="Enter"){SF.q=q.value.trim();fetchSF(false);}});
  var sg=c.querySelector("#insSfLic");[["by","CC BY"],["cc0","CC0"]].forEach(function(x){var b=mk("button","",x[1]);b.type="button";b.setAttribute("aria-pressed",SF.lic===x[0]?"true":"false");
    b.onclick=function(){if(SF.lic===x[0])return;SF.lic=x[0];[].forEach.call(sg.children,function(y){y.setAttribute("aria-pressed",y===b?"true":"false");});if(SF.list)fetchSF(false);else paintSF();};sg.appendChild(b);});
  paintSF();}
function fetchSF(more){if(SF.busy)return;var u=more&&SF.next?SF.next:"https://api.sketchfab.com/v3/search?type=models&downloadable=true&license="+SF.lic+"&count=24"+(SF.q?"&q="+encodeURIComponent(SF.q):"");
  if(u.indexOf("https://api.sketchfab.com/v3/search?")!==0)return;
  SF.busy=true;SF.why="";if(!more){SF.list=null;SF.next=null;SF.pick=null;}paintSF();
  fetch(u,{credentials:"omit"}).then(function(r){if(!r.ok)throw new Error("it answered "+r.status);return r.json();}).then(function(j){
    var a=(j&&j.results||[]).map(function(x){var th=((x.thumbnails||{}).images||[]).filter(function(i){return SF_PIC.test(String(i.url||""));})
        .sort(function(m,n){return Math.abs((m.width||0)-256)-Math.abs((n.width||0)-256);})[0],us=x.user||{},lc=x.license||{};
      return {id:String(x.uid||""),name:String(x.name||"A model"),by:String(us.displayName||us.username||""),lic:String(lc.label||""),faces:+x.faceCount||0,
        pic:th?String(th.url):"",page:SF_PAGE.test(String(x.viewerUrl||""))?String(x.viewerUrl):""};}).filter(function(x){return /^[0-9a-f]{32}$/.test(x.id);});
    var had={};(more&&SF.list?SF.list:[]).forEach(function(x){had[x.id]=1;});
    SF.list=(more&&SF.list?SF.list:[]).concat(a.filter(function(x){if(had[x.id])return false;had[x.id]=1;return true;}));SF.next=j&&typeof j.next==="string"?j.next:null;})
  .catch(function(e){SF.why=(e&&e.message)||"no answer";}).then(function(){SF.busy=false;paintSF();});}
function paintSF(){var g=$("insSfGrid"),ln=$("insSfLine");if(!g)return;g.innerHTML="";
  if(!SF.list){
    if(ln)ln.textContent=SF.busy?"Asking Sketchfab…":SF.why?"Sketchfab did not answer ("+SF.why+"). Press to ask again.":"Opes asks Sketchfab only when you press, with only the words you search for.";
    if(!SF.busy){var k=mk("button","ins-k pri",I.get+(SF.why?"Ask again":"Look inside"));k.type="button";k.style.gridColumn="1/-1";k.style.justifySelf="start";
      k.onclick=function(){var q=$("insSfQ");SF.q=q?q.value.trim():"";fetchSF(false);};g.appendChild(k);}
    paintSFPick();return;}
  if(ln)ln.textContent=SF.list.length+(SF.list.length===1?" piece":" pieces")+(SF.q?" for “"+SF.q+"”":"")+", each free to download under "+(SF.lic==="cc0"?"CC0":"CC BY")+". Press one to see it.";
  SF.list.forEach(function(x,i){var b=mk("button","ins-tile");b.type="button";b.setAttribute("role","listitem");b.style.animationDelay=Math.min(i,12)*0.03+"s";
    b.setAttribute("aria-pressed",SF.pick&&SF.pick.id===x.id?"true":"false");
    if(x.pic){var im=D.createElement("img");im.alt="";im.loading="lazy";im.decoding="async";im.referrerPolicy="no-referrer";im.src=x.pic;b.appendChild(im);}
    var nm=D.createElement("span");nm.textContent=x.name;b.appendChild(nm);
    b.onclick=function(){SF.pick=x;[].forEach.call(g.querySelectorAll(".ins-tile"),function(y){y.setAttribute("aria-pressed",y===b?"true":"false");});paintSFPick();};g.appendChild(b);});
  if(!SF.list.length){var nf=mk("div","ins-credit","Nothing found: try other words, such as column, jar or stone.");nf.style.gridColumn="1/-1";g.appendChild(nf);}
  if(SF.next){var m=mk("button","ins-k sm",SF.busy?"Asking…":"Show more");m.type="button";m.style.gridColumn="1/-1";m.style.justifySelf="start";m.onclick=function(){fetchSF(true);};g.appendChild(m);}
  paintSFPick();}
function paintSFPick(){var d=$("insSfPick");if(!d)return;d.innerHTML="";var x=SF.pick;if(!x||!SF.list)return;var p=phx();
  var w=mk("div","ins-lib-pick"),b=D.createElement("b"),sm=D.createElement("small");b.textContent=x.name;
  sm.textContent=(x.by?"By "+x.by:"")+(x.lic?(x.by?" · ":"")+x.lic:"")+(x.faces?" · "+(x.faces>=1e6?(x.faces/1e6).toFixed(1)+" million":Math.max(1,Math.round(x.faces/1000))+" thousand")+" faces":"");
  w.appendChild(b);w.appendChild(sm);
  var ks=mk("div","ins-acts");ks.style.margin="0";
  var o=mk("button","ins-k pri","Open its page");o.type="button";o.onclick=function(){openSite(x.page||"https://sketchfab.com/models/"+x.id);
    toast("Its page opens in the browser, with its Download key. Name "+(x.by||"its maker")+" wherever you use it.");};ks.appendChild(o);
  var k2=mk("button","ins-k",p?"With Blender":"Joined to Blender");k2.type="button";k2.onclick=toBlender;ks.appendChild(k2);
  w.appendChild(ks);d.appendChild(w);}
/* ambientCG: another page cannot read its list, so its keys open its own lists, with her words, in the app's browser */
function acgKeys(t,box){var p=phx(),c=mk("div","ins-card","");c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.layers+'</span>'+(p?"Look inside":"Look inside ambientCG")+'</h4><div class="line">ambientCG shows its lists on its own site: each key opens one in a tab of the browser, with your words.</div>'+
    '<div class="ins-lib-q"><input id="insAcgQ" type="search" autocomplete="off" spellcheck="false" aria-label="Search ambientCG"></div><div class="ins-acts" id="insAcgKeys" style="margin:0"></div>'+
    '<div class="ins-credit">From ambientCG (ambientcg.com), free under CC0.</div>';
  box.appendChild(c);var q=c.querySelector("#insAcgQ"),ks=c.querySelector("#insAcgKeys");q.placeholder=p?"Look for gold, marble, paper…":"Search ambientCG: gold, marble, paper…";
  function go(type){var w=q.value.trim();openSite("https://ambientcg.com/list?type="+type+(w?"&q="+encodeURIComponent(w):""));}
  [["Materials","material,atlas,decal",true],[p?"Light":"Light (HDRIs)","hdri,hdri-element"],["Models","3d-model,terrain"]].forEach(function(x){var b=mk("button","ins-k"+(x[2]?" pri":""),x[0]);b.type="button";
    b.onclick=function(){go(x[1]);};ks.appendChild(b);});
  q.addEventListener("keydown",function(e){if(e.key==="Enter")go("material,atlas,decal");});}
/* Blender's card: the libraries that dress its scenes */
/* 8.47: the count and the licences are read from LIBS, so the line stays true when a library joins */
function libsFor(){var p=phx(),W=["no","one","two","three","four","five","six"],n=function(k){return W[k]||String(k);},LIBS=LIBS3D,
    c0=LIBS.filter(function(t){return t.lic==="CC0";}),own=LIBS.filter(function(t){return t.lic!=="CC0";}).map(function(t){return t.name;}),
    c=mk("div","ins-card",'<h4><span class="ico">'+I.sun+'</span>'+(p?"Light and surfaces for it":"Libraries for Blender")+'</h4><div class="line">'+
    (p?"Free light, surfaces and models to dress its pictures, from "+n(LIBS.length)+" libraries:"
      :"Free light (HDRIs), surfaces and models to dress its scenes, from "+n(LIBS.length)+" libraries: "+
       (own.length?n(c0.length)+" under CC0, and "+own.join(" and ")+", where each piece has its own licence:":"all under CC0:"))+'</div><div class="ins-chips" style="margin:8px 0 0"></div>');
  var w=c.querySelector(".ins-chips");LIBS.forEach(function(t){var b=mk("button","ins-chip",t.name);b.type="button";b.onclick=function(e){e.stopPropagation();S.tab="lib";S.sel=t.id;shelf();detail();pulse($("insTool"));};w.appendChild(b);});
  c.onclick=function(){pulse(c);};return c;}
function getIt(t){if(!hasApp()){toast(phx()?"Open Phaistos on your Mac or PC to get it.":"Open Ingenium on your Mac or PC to get it.");return;}if(APP.busy[t.id])return;
  APP.busy[t.id]={pct:0};detail();shelf();toast("Getting "+t.name+" from "+t.src+"…");
  call("tools_get",t.id).then(function(r){if(!r||!r.ok){delete APP.busy[t.id];detail();shelf();toast("It could not be got"+(r&&r.why?": "+r.why:"."));return;}watchGet(t);});}
/* 8.47: a getting is watched until it ends, and found again after a reload (tools_state names it) */
function watchGet(t){var b=APP.busy[t.id]=APP.busy[t.id]||{pct:0};if(b.iv)return;
  b.iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_progress",t.id).then(function(p){if(!p)return;b.pct=p.pct||0;var c=S.sel===t.id&&D.querySelector("#insPcs .ins-chip");
      if(c)c.innerHTML='<span class="dot no"></span>'+(p.stage||"")+" · "+(p.pct||0)+"%";
      if(p.done){clearInterval(b.iv);delete APP.busy[t.id];refresh().then(function(){toast(p.ok?t.name+" is kept here, checked against its makers' fingerprint."
        :p.why==="stopped"?t.name+" was stopped; Get it carries on from where it stopped.":"It was not kept: "+(p.why||"the fingerprint did not match"));});}});},700);}
/* the render: a .blend file of hers, on this computer, in the background */
var RUN={job:null,n:0,N:0,line:"",out:""};
function renderCard(box,t){var c=mk("div","ins-card","");c.id="insRenderCard";c.style.cursor="default";var tool=t&&(t.id==="blender45"||t.own908)?t.id:"blender";
  c.innerHTML='<h4>'+(phx()?"A picture of a scene":"Render a scene")+'</h4><div class="line" style="margin-bottom:8px">A scene of yours (a .blend file), drawn by Cycles in the background; the picture is kept beside it.</div>'+
    '<div class="ins-seg" id="insQ"></div><div class="ins-ringwrap"><svg class="ins-ring" viewBox="0 0 54 54"><circle class="bg" cx="27" cy="27" r="22"/><circle class="fg" cx="27" cy="27" r="22" stroke-dasharray="138.2" stroke-dashoffset="138.2"/></svg>'+
    '<div style="flex:1"><button class="ins-k pri" id="insGo" type="button"></button> <button class="ins-k sm" id="insShow" type="button" style="display:none">Show the picture</button><div class="line" id="insLine" style="margin-top:6px">'+(RUN.line||"Nothing rendering.")+'</div></div></div>';
  var q=c.querySelector("#insQ");RUN.q=RUN.q||"final";[["look","A quick look"],["final","Final"]].forEach(function(o){var b=mk("button","",o[1]);b.type="button";b.setAttribute("aria-pressed",RUN.q===o[0]?"true":"false");
    b.onclick=function(){RUN.q=o[0];[].forEach.call(q.children,function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});};q.appendChild(b);});
  c.querySelector("#insGo").onclick=function(){if(RUN.job){call("tools_job_stop",RUN.job);return;}
    call("tools_render",{tool:tool,quality:RUN.q}).then(function(r){if(!r||!r.ok){if(r&&r.why!=="cancelled")toast("No render began"+(r&&r.why?": "+r.why:"."));return;}RUN.job=r.job;RUN.out="";paintGo();watchRender();});};
  c.querySelector("#insShow").onclick=function(){if(RUN.out)call("tools_show",RUN.out).then(function(r){if(!r||!r.ok)toast("It could not be shown"+(r&&r.why?": "+r.why:"."));});};
  box.appendChild(c);paintGo();ring();}
function paintGo(){var g=$("insGo"),s=$("insShow");if(g)g.innerHTML=I.render+(RUN.job?" Stop the render":" Choose a scene and render");if(s)s.style.display=RUN.out&&!RUN.job?"":"none";}
function ring(){var p=RUN.N?RUN.n/RUN.N:0;[].forEach.call(D.querySelectorAll("#page-instrumenta .ins-ring .fg"),function(x){x.setAttribute("stroke-dashoffset",String(138.2*(1-p)));});}
function watchRender(){if(!RUN.job)return;(A3||AS).flourish();var iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_job",RUN.job).then(function(j){if(!j)return;RUN.n=j.n||0;RUN.N=j.N||0;RUN.line=j.line||"";ring();
  [].forEach.call(D.querySelectorAll("#insLine,#insFeedLine"),function(l){l.textContent=RUN.line;});if(j.done){clearInterval(iv);RUN.job=null;RUN.out=j.ok?j.out||"":"";paintGo();toast(j.ok?"The render is done: "+(j.out||""):"The render stopped: "+(j.why||""));refresh();}});},900);}
function connDetail(t,box){var on=connOn(t);var c=mk("div","ins-card",'<h4 style="justify-content:space-between">'+(on?"On":"Off")+'<button class="ins-sw" role="switch" aria-checked="'+(on?"true":"false")+'" aria-label="'+t.name+'"></button></h4>'+
    '<div class="line">'+(t.id==="c-blender"?"On: in Chat and Code, a model may ask Blender for a 3D picture, and asks you first each time unless you say always. Off: it may not.":'Your choice is kept now. A model reaches '+(phx()?"its connections":"its connectors")+' from a later build, and each thing it does will ask you first.')+'</div>');
  var sw=c.querySelector(".ins-sw");sw.onclick=function(e){e.stopPropagation();var x=ST.conn[t.id]=ST.conn[t.id]||{};x.on=!on;keep();shelf();detail();says();toast(t.name+(x.on?" is on.":" is off."));};
  c.onclick=function(){sw.click();};box.appendChild(c);
  var may=mk("div","ins-card",'<h4>What it may do</h4><div class="ins-chips" style="margin:6px 0 0"></div>');var mw=may.querySelector(".ins-chips");
  t.may.forEach(function(m,i){var b=mk("button","ins-chip",m);b.type="button";b.setAttribute("aria-pressed",i===0?"true":"false");b.onclick=function(e){e.stopPropagation();b.setAttribute("aria-pressed",b.getAttribute("aria-pressed")==="true"?"false":"true");};mw.appendChild(b);});
  box.appendChild(may);
  var pg=mk("div","ins-card",'<h4>On which pages</h4><div class="ins-chips" style="margin:6px 0 0"></div>');var pw=pg.querySelector(".ins-chips"),P=connPages(t);
  ["Chat","Code","Lector","Vocatio","Concordia"].forEach(function(p){if(phx()&&p==="Code")return;var b=mk("button","ins-chip",p);b.type="button";b.setAttribute("aria-pressed",P.indexOf(p)>=0?"true":"false");
    b.onclick=function(e){e.stopPropagation();var x=ST.conn[t.id]=ST.conn[t.id]||{on:on};x.pages=connPages(t);var k=x.pages.indexOf(p);if(k>=0)x.pages.splice(k,1);else x.pages.push(p);keep();b.setAttribute("aria-pressed",k>=0?"false":"true");shelf();};pw.appendChild(b);});
  box.appendChild(pg);}
/* ---------------- at work ---------------- */
/* ================= 9.03 (Phaistos 3.97): OPES, FURTHER (the computer's side: desktop/app_opes_903.py) =================
   Her approval (29 December 2026) of the recommendations for Opes: "I approve of all of your recommendations, please build them all into
   both Ingenium and Phaistos and really push both apps and expand and enhance them both further". So:
   - the Add-ons, a fifth group of the shelf: Blender's own add-ons from extensions.blender.org, each added to the Blender kept here (never
     to a Blender she installed), with its maker, version, licence and size; the add-ons she has are noted, so a Blender got again gets
     them back;
   - the queue, in At work: one render at a time, the others waiting their turn, each with Pause (Hold before it begins), Carry on and
     Stop; the heat guard (how many processor cores Blender may use, and the graphics chip) and the quiet hours (at once, at night, or on
     mains power); a note in the app's own look when a render is done;
   - Made in Opes, a panel the width of the page: every work with its Day and Night pictures side by side; its record (what made it, with
     what, and under which licence); its scene opened in Blender, the full picture asked for, a copy saved where she chooses; and three
     ways to begin one: a page head by Day and by Night, a view all round, a picture for a phone;
   - on Blender's own card, the room each part takes (and one key that clears what can be made again), and the newer versions its makers
     list, read only when she presses.
   Every part wears the page's own cards, chips and keys (the kit's colours, --sk-*), so each has the page's Day look and its Night look. */
var X9={a:null,q:null,w:null,open:null,look:"day",iv:0,last:{},pick:null,newer:null,disk:null,wbusy:{}};
function has9(){var a=api();return !!(a&&typeof a.tools_scene==="function");}
function esc9(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
var MON9=["January","February","March","April","May","June","July","August","September","October","November","December"];
function day9(ms){var d=new Date(+ms||Date.now());return d.getDate()+" "+MON9[d.getMonth()]+" "+d.getFullYear();}
function mac9(){var p=APP.state&&APP.state.platform||"";return p?p.indexOf("mac")===0:/Mac/.test(navigator.platform||"");}
function refresh9(all){if(!has9())return Promise.resolve(null);
  return Promise.all([call("tools_addons"),call("tools_queue"),call("tools_works")]).then(function(r){
    if(r[0]&&r[0].ok)X9.a=r[0];if(r[1]&&r[1].ok){X9.q=r[1];X9.last=lastOf(r[1]);}if(r[2]&&r[2].ok)X9.w=r[2].works||[];
    if(built){if(all!==false){var t=byId(S.sel);if(S.tab==="addon")shelf();if(t&&t.kind==="addon")detail();}paintQ();gallery();}
    watchQ();return r;});}
function lastOf(q){var o={};(q.jobs||[]).forEach(function(j){o[j.id]=j.state;});return o;}
/* ---- the add-ons ---- */
function ad9(t){return X9.a&&X9.a.addons&&X9.a.addons[t.id]||null;}
function addOn9(t){var a=ad9(t);return !!(a&&a.kept);}
function addonSub9(t){if(t.later)return "Comes later";if(!has9())return "With the computer app";var a=ad9(t),b=X9.a&&X9.a.blender||{};
  if(APP.busy["addon:"+t.id])return "Coming…";if(a&&a.kept)return "On in Blender "+(b.version||"");if(!b.kept)return "Needs Blender first";if(a&&!a.fits)return "Needs Blender "+a.min;return "Not here yet";}
function addonDetail9(t,box){var a=ad9(t),bl=X9.a&&X9.a.blender||{},p=phx();
  var ch=mk("div","ins-chips");
  [[a?a.size:"Its size is read when it is offered","The size its makers publish, read before anything is fetched."],[t.lic+" licence","Free and open: its licence is read and kept with it."],
   ["From "+t.src,t.later?t.later:"It comes only from "+t.src+", Blender's own platform; any other address is refused."],["Made by "+(a?a.maker:t.maker),"Its makers, as Blender's platform names them."]].forEach(function(c){
    var b=mk("button","ins-chip","");b.type="button";b.textContent=c[0];b.onclick=function(){toast(c[1]);};ch.appendChild(b);});box.appendChild(ch);
  var st=mk("div","ins-card",'<h4><span class="ico">'+I.cube+'</span>In the Blender kept here</h4><div class="line"></div>');st.id="insPcs";
  st.querySelector(".line").textContent=t.later?t.later:!has9()?(api()?"Add-ons come to this computer app in a coming build.":p?"Add-ons are added on your Mac or PC, in the Phaistos app.":"Add-ons are added on your Mac or PC, in the Ingenium app.")
    :a&&a.kept?"On in Blender "+(bl.version||"")+" kept by Opes, in its own settings. A Blender you installed yourself is never touched."
    :!bl.kept?"Blender is needed first: get it, then this.":a&&!a.fits?(a.why||"It needs a newer Blender."):"Not added yet. It is added to the Blender kept by Opes, in its own settings.";
  st.onclick=function(){pulse(st);};box.appendChild(st);
  if(t.where){var wh=mk("div","ins-card",'<h4><span class="ico">'+I.render+'</span>Where to find it</h4><div class="line"></div>');wh.querySelector(".line").textContent=t.where;wh.onclick=function(){pulse(wh);};box.appendChild(wh);}
  var acts=mk("div","ins-acts");acts.id="insActs";
  function key(txt,pri,fn,dis){var b=mk("button","ins-k"+(pri?" pri":""),"");b.textContent=txt;b.type="button";b.onclick=fn;if(dis)b.disabled=true;acts.appendChild(b);return b;}
  var busy=APP.busy["addon:"+t.id];
  if(t.later||!has9()){key("Get it",true,function(){toast(t.later||(api()?"Add-ons come to this computer app in a coming build.":p?"Open Phaistos on your Mac or PC to add it.":"Open Ingenium on your Mac or PC to add it."));});}
  else if(!bl.kept){key("Get Blender first",true,function(){S.tab="prog";S.sel="blender";shelf();detail();pulse($("insTool"));});}
  else if(a&&!a.fits){key("Needs Blender "+a.min,true,function(){},true);}
  else if(a&&a.kept){key("Open Blender",true,function(){call("tools_open",bl.tid||"blender").then(function(r){toast(r&&r.ok?"Blender opens, with "+t.name+" on.":"It could not be opened"+(r&&r.why?": "+r.why:"."));});});
    key("Remove",false,function(){if(!confirm("Remove "+t.name+" from the Blender kept here?"))return;call("tools_addon_remove",t.id,bl.tid).then(function(r){refresh9();toast(r&&r.ok?t.name+" was removed.":"It was not removed"+(r&&r.why?": "+r.why:"."));});});}
  else{key(busy?"Getting it…":"Get it",true,function(){getAddon9(t);},!!busy);if(busy)key("Stop",false,function(){call("tools_cancel","addon:"+t.id);});}
  box.appendChild(acts);
  var back=X9.a&&X9.a.wanted?X9.a.wanted.filter(function(id){var x=X9.a.addons[id];return x&&!x.kept;}):[];
  if(back.length&&bl.kept){var bk=mk("div","ins-card",'<h4><span class="ico">'+I.get+'</span>Your add-ons, again</h4><div class="line"></div>');bk.querySelector(".line").textContent=back.length+" of your add-ons are not in this Blender. Press to get them back.";
    bk.onclick=function(){call("tools_addons_back",bl.tid).then(function(r){(r&&r.started||[]).forEach(function(id){var x=byId(id);if(x)watchAddon9(x);});toast(r&&r.ok?"Your add-ons are being got again.":"They could not be got"+(r&&r.why?": "+r.why:"."));});};box.appendChild(bk);}}
function getAddon9(t,opts){var bl=X9.a&&X9.a.blender||{};if(APP.busy["addon:"+t.id])return;APP.busy["addon:"+t.id]={pct:0};detail();shelf();toast("Getting "+t.name+" from "+t.src+"…");
  call("tools_addon_get",t.id,bl.tid,opts||null).then(function(r){if(!r||!r.ok){delete APP.busy["addon:"+t.id];detail();shelf();toast("It could not be got"+(r&&r.why?": "+r.why:"."));return;}watchAddon9(t);});}
function watchAddon9(t){var k="addon:"+t.id,b=APP.busy[k]=APP.busy[k]||{pct:0};if(b.iv)return;
  b.iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_progress",k).then(function(p){if(!p)return;b.pct=p.pct||0;var c=S.sel===t.id&&D.querySelector("#insPcs .line");
      if(c&&!p.done)c.textContent=(p.stage||"")+" · "+(p.pct||0)+"%";
      if(p.done){clearInterval(b.iv);delete APP.busy[k];refresh9().then(function(){toast(p.ok?t.name+" is on in Blender, checked against its makers' fingerprint."
        :p.why==="stopped"?t.name+" was stopped; Get it carries on from where it stopped.":"It was not added: "+(p.why||"the fingerprint did not match"));});}});},700);}
/* ---- the queue, in At work ---- */
function watchQ(){var q=X9.q;if(!q||!q.busy){if(X9.iv){clearInterval(X9.iv);X9.iv=0;}return;}if(X9.iv)return;
  X9.iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_queue").then(function(n){if(!n||!n.ok)return;var before=X9.last;X9.q=n;X9.last=lastOf(n);
      (n.jobs||[]).forEach(function(j){if(before[j.id]&&before[j.id]!==j.state){if(j.state==="done")finished9(j);else if(j.state==="failed")toast("Blender could not draw "+j.title+": "+(j.why||"it stopped."));}});
      paintQ();if(!n.busy){clearInterval(X9.iv);X9.iv=0;}});},1500);}
function finished9(j){toast((j.look==="night"?"Made by Night: ":"Made by Day: ")+j.title+". It is in Made in Opes.");
  call("tools_works").then(function(r){if(r&&r.ok){X9.w=r.works||[];gallery();if(X9.open&&X9.open.work&&X9.open.work.id===j.work)openWork9(j.work,true);}});}
function jobLine9(j){var lk=j.look==="night"?"By Night":"By Day",q=j.quality==="final"?"the full picture":"a quick look";
  if(j.state==="working")return lk+", "+q+": "+(j.line||"at work");
  if(j.state==="waiting")return lk+", "+q+": "+(j.ahead?(j.ahead===1?"one render ahead of it":j.ahead+" renders ahead of it"):(j.line||"Waiting its turn"));
  if(j.state==="held")return lk+", "+q+": held, it waits until you carry it on";
  if(j.state==="paused")return lk+", "+q+": paused, the computer is resting from it";
  if(j.state==="done")return lk+", "+q+": done";
  if(j.state==="failed")return lk+", "+q+": not drawn ("+(j.why||"it stopped")+")";
  return lk+", "+q+": stopped";}
function act9(fn,id){call(fn,id).then(function(r){if(!r||!r.ok)toast("It could not be done"+(r&&r.why?": "+r.why:"."));call("tools_queue").then(function(n){if(n&&n.ok){X9.q=n;paintQ();watchQ();}});});}
function queueCards9(f){if(!has9())return;var c=mk("div","ins-card ins9-q","");c.id="ins9Q";c.style.cursor="default";f.appendChild(c);paintQ();f.appendChild(heat9());}
function paintQ(){var c=$("ins9Q");if(!c)return;var L=X9.q&&X9.q.jobs||[],act=L.filter(function(j){return /^(waiting|working|paused|held)$/.test(j.state);}),
    fin=L.filter(function(j){return !/^(waiting|working|paused|held)$/.test(j.state);}).slice(-3).reverse();
  c.innerHTML='<h4><span class="ico">'+I.render+'</span>The queue</h4>';
  if(!act.length)c.appendChild(mk("div","line",fin.length?"Nothing waiting. The last renders are below.":"Nothing waiting. A scene from Chat or from Made in Opes waits here for its turn, one at a time."));
  act.concat(fin).forEach(function(j){var row=mk("div","ins9-job"+(j.state==="working"?" on":j.state==="done"?" done":""),""),pc=j.N?Math.round(100*j.n/j.N):j.state==="done"?100:0;
    row.innerHTML='<div class="t"><span class="lk" aria-hidden="true">'+(j.look==="night"?"☾":"☀")+'</span><b></b></div><div class="ins9-bar"><i></i></div><div class="line"></div><div class="k"></div>';
    row.querySelector("b").textContent=j.title;row.querySelector(".ins9-bar i").style.width=pc+"%";row.querySelector(".line").textContent=jobLine9(j);
    var k=row.querySelector(".k");function key(txt,fn){var b=mk("button","ins-k sm","");b.textContent=txt;b.type="button";b.onclick=function(e){e.stopPropagation();fn();};k.appendChild(b);}
    if(j.state==="working")key("Pause",function(){act9("tools_queue_pause",j.id);});
    if(j.state==="waiting")key("Hold",function(){act9("tools_queue_pause",j.id);});
    if(j.state==="paused"||j.state==="held")key("Carry on",function(){act9("tools_queue_resume",j.id);});
    if(/^(waiting|working|paused|held)$/.test(j.state))key("Stop",function(){act9("tools_queue_stop",j.id);});
    if(j.state==="done")key("See it",function(){openWork9(j.work);pulse($("ins9Made"));});
    c.appendChild(row);});}
function set9(ch){call("tools_settings",ch).then(function(s){if(s&&s.ok&&X9.q){X9.q.settings=s;}var h=$("ins9Heat");if(h&&h.parentNode){var n=heat9();h.parentNode.replaceChild(n,h);}});}
function heat9(){var st=X9.q&&X9.q.settings||{cores:0,coresMax:4,gpu:false,when:"now",night:[22,7]};
  var c=mk("div","ins-card ins9-heat","");c.id="ins9Heat";c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.sun+'</span>The heat guard</h4><div class="line">How hard Blender may work, and when.</div>'+
    '<div class="ins9-lab"><span>Processor cores</span><input type="range" min="0" step="1" aria-label="Processor cores"><b></b></div>'+
    '<div class="ins9-lab"><span>The graphics chip</span><button class="ins-sw" role="switch" type="button" aria-label="The graphics chip"></button></div>'+
    '<div class="line ins9-gpu"></div><div class="ins9-lab"><span>A new render begins</span></div><div class="ins-seg ins9-when"></div><div class="line ins9-nt"></div>';
  var rg=c.querySelector("input"),bv=c.querySelector(".ins9-lab b");rg.max=String(st.coresMax);rg.value=String(st.cores||0);
  function lab(){var v=+rg.value;bv.textContent=v?v+" of "+st.coresMax:"All "+st.coresMax;}
  rg.oninput=lab;rg.onchange=function(){set9({cores:+rg.value});};lab();
  var sw=c.querySelector(".ins-sw");sw.setAttribute("aria-checked",st.gpu?"true":"false");sw.onclick=function(){set9({gpu:!st.gpu});};
  c.querySelector(".ins9-gpu").textContent=st.gpu?"Cycles draws with the graphics chip where it can (Metal on a Mac with Apple silicon); where it cannot, the processor draws.":"The processor draws. The graphics chip is often quicker, and warmer.";
  var sg=c.querySelector(".ins9-when");[["now","At once"],["night","At night"],["plugged","On mains power"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",st.when===x[0]?"true":"false");
    b.onclick=function(){set9({when:x[0]});};sg.appendChild(b);});
  var a=st.night||[22,7];c.querySelector(".ins9-nt").textContent=st.when==="night"?"A new render waits for the night, from "+a[0]+":00 to "+a[1]+":00.":st.when==="plugged"?"A new render waits until the computer is on mains power.":"A new render begins as soon as its turn comes.";
  return c;}
/* ---- Made in Opes ---- */
var TPL9=[
  {id:"temple",name:"A temple by the water",what:"Marble columns and a terracotta roof on a green rise, a golden sphere, trees and stones."},
  {id:"observatory",name:"An observatory on a hill",what:"A white dome with its telescope on a hill, a path of stones, the stars over it by Night."},
  {id:"garden",name:"A garden of columns",what:"Two rows of columns and an arch among trees, on stone, with lanterns that shine by Night."},
  {id:"hills",name:"Hills under the sky",what:"Rolling hills, a few trees and rocks, the open sky: a calm ground for any page."}];
function rec9(tpl,size){var R={title:"",size:size,ground:{kind:"hills"},sky:{kind:"sky",sun:{height:30,turn:130}},objects:[],lights:[],camera:{at:[0,-16,4.5],aim:[0,5,2.4],lens:32}};
  var O=R.objects;function o(x){O.push(x);}
  if(tpl==="temple"){R.title="A temple by the water";o({shape:"cube",at:[0,6,0.3],size:[9,5,0.6],material:"marble"});[-3.6,-1.2,1.2,3.6].forEach(function(x){o({shape:"column",at:[x,4.4,0.6],size:[1,1,4.2]});});
    o({shape:"cube",at:[0,6,5.1],size:[9.4,5.4,0.6],material:"marble"});o({shape:"pyramid",at:[0,6,6.0],size:[9.4,5.4,1.2],material:"terracotta"});o({shape:"sphere",at:[0,1.5,1.2],size:1.4,material:"gold"});
    o({shape:"tree",at:[7.5,9,0],size:[1,1,6]});o({shape:"tree",at:[10,12,0],size:[1,1,7.5]});o({shape:"tree",at:[-11,13,0],size:[1,1,6.5]});o({shape:"rock",at:[5,0,0.2],size:[1.6,1.2,0.9]});
    o({shape:"cube",at:[2.2,4.4,1.0],size:[0.4,0.4,0.4],material:{preset:"light",glowColor:"#ffcf7a",glow:6}});R.lights.push({kind:"point",at:[2.2,3.2,1.6],power:180,color:"#ffc37a"});}
  else if(tpl==="observatory"){R.title="An observatory on a hill";o({shape:"cylinder",at:[0,8,1.6],size:[6,6,3.2],material:"porcelain"});o({shape:"sphere",at:[0,8,3.2],size:[6,6,6],material:"silver"});
    o({shape:"cylinder",at:[0.6,7.2,5.6],size:[0.5,0.5,3.4],turn:[38,0,20],material:"bronze"});o({shape:"cube",at:[0,4.9,1.1],size:[1.4,0.3,2.2],material:{preset:"light",glowColor:"#ffd59a",glow:4}});
    [-3,-1.5,0,1.5,3].forEach(function(x,i){o({shape:"rock",at:[x*0.5,1-i*0.2,0.05],size:[0.9,0.7,0.25],material:"stone"});});o({shape:"tree",at:[-8,12,0],size:[1,1,6]});o({shape:"tree",at:[9,14,0],size:[1,1,7]});
    R.camera={at:[3,-14,3.5],aim:[0,8,3.4],lens:30};}
  else if(tpl==="garden"){R.title="A garden of columns";R.ground={kind:"stone"};[-6,-3,0,3,6].forEach(function(y){o({shape:"column",at:[-3.2,y+6,0],size:[1,1,3.6]});o({shape:"column",at:[3.2,y+6,0],size:[1,1,3.6]});});
    o({shape:"arch",at:[0,15,0],size:[4,0.8,5.2],material:"marble"});o({shape:"tree",at:[-8,9,0],size:[1,1,6]});o({shape:"tree",at:[8,12,0],size:[1,1,6.5]});o({shape:"tree",at:[-7,18,0],size:[1,1,7]});
    [-3.2,3.2].forEach(function(x){o({shape:"sphere",at:[x,1.2,0.35],size:0.5,material:{preset:"light",glowColor:"#ffcc80",glow:7}});});R.camera={at:[0,-10,2.6],aim:[0,12,2.2],lens:28};}
  else{R.title="Hills under the sky";o({shape:"tree",at:[-6,10,0],size:[1,1,6]});o({shape:"tree",at:[-9,14,0],size:[1,1,7]});o({shape:"tree",at:[7,16,0],size:[1,1,6.5]});o({shape:"rock",at:[3,4,0.2],size:[1.8,1.3,1]});o({shape:"rock",at:[-2,6,0.1],size:[1,0.8,0.6]});
    R.camera={at:[0,-12,3],aim:[0,12,2],lens:30};}
  if(size==="ring"){R.camera={at:[0,0,1.7],aim:[0,10,1.7],lens:30};}
  if(size==="phone"){R.camera.lens=26;}
  return R;}
var SIZE9={head:"A page head, by Day and by Night",ring:"A view all round, by Day and by Night",phone:"A picture for a phone, by Day and by Night"};
function gallery(){var g=$("ins9Gal"),s=$("ins9Start");if(!g||!s)return;s.innerHTML="";g.innerHTML="";
  if(!has9()){g.appendChild(mk("div","line ins9-none",api()?"Made in Opes comes to this computer app in a coming build.":phx()?"Made in Opes keeps what Blender makes for you on your Mac or PC, in the Phaistos app.":"Made in Opes keeps what Blender makes for you on your Mac or PC, in the Ingenium app."));return;}
  ["head","ring","phone"].forEach(function(k){var b=mk("button","ins-k"+(k==="head"?" pri":""),"");b.type="button";b.textContent=SIZE9[k];b.onclick=function(){X9.pick={size:k,tpl:X9.pick&&X9.pick.tpl||"temple"};X9.open=null;gallery();pulse($("ins9Made"));};s.appendChild(b);});
  var ask=mk("button","ins-k","");ask.type="button";ask.textContent="Ask Chat to make one";ask.onclick=function(){var t="Make a 3D picture with Opes and Blender, by Day and by Night:";try{if(W.IngLang&&W.IngLang.t)t=W.IngLang.t(t);}catch(e){}chatAsk9(t+" ");};s.appendChild(ask);
  if(X9.pick)return pickCard9(g);
  if(X9.open)return workCard9(g);
  var L=X9.w;
  if(L===null){g.appendChild(mk("div","line ins9-none","Reading your works…"));return;}
  if(!L.length){g.appendChild(mk("div","line ins9-none","Nothing made yet. Choose one of the three above, or ask Chat: Blender draws it on this computer, by Day and by Night, and it is kept here."));return;}
  var grid=mk("div","ins9-grid","");L.forEach(function(w,i){var t=mk("button","ins9-work","");t.type="button";t.style.animationDelay=(Math.min(i,12)*0.03)+"s";
    var pair=mk("div","ins9-pair"+((w.thumbs&&w.thumbs.day&&w.thumbs.night)?"":" one"),"");
    ["day","night"].forEach(function(lk){if(!w.thumbs||!w.thumbs[lk])return;var im=D.createElement("img");im.alt=lk==="day"?"By Day":"By Night";im.src=w.thumbs[lk];im.loading="lazy";pair.appendChild(im);});
    if(!pair.children.length)pair.appendChild(mk("span","ins9-wait",w.busy?"Blender is drawing it…":"No picture yet"));
    t.appendChild(pair);var nm=mk("b","","");nm.textContent=w.title||"A scene";t.appendChild(nm);var sm=mk("small","","");sm.textContent=day9(w.at)+(w.src==="chat"?" · from Chat":w.src&&w.src.indexOf("page")===0?" · from a page":" · from Opes")+(w.busy?" · being drawn":"");t.appendChild(sm);
    t.onclick=function(){openWork9(w.id);};grid.appendChild(t);});g.appendChild(grid);}
function pickCard9(g){var P=X9.pick,st=X9.q&&X9.q.settings||{when:"now"};var c=mk("div","ins-card ins9-pick","");c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.render+'</span></h4><div class="line"></div><div class="ins9-tpls"></div><div class="ins9-lab"><span>It begins</span></div><div class="ins-seg ins9-when"></div><div class="ins-acts"></div>';
  c.querySelector("h4").appendChild(D.createTextNode(SIZE9[P.size]));
  c.querySelector(".line").textContent=P.size==="ring"?"Blender draws the whole view around one place, as a picture all round (a panorama), first as a quick look, by Day and by Night.":P.size==="phone"?"Blender draws it upright, the shape of a phone's screen, first as a quick look, by Day and by Night.":"Blender draws it wide, the shape of a page's head, first as a quick look, by Day and by Night.";
  var tp=c.querySelector(".ins9-tpls");TPL9.forEach(function(t){var b=mk("button","ins9-tpl","");b.type="button";b.setAttribute("aria-pressed",P.tpl===t.id?"true":"false");
    var bb=mk("b","","");bb.textContent=t.name;var sm=mk("small","","");sm.textContent=t.what;b.appendChild(bb);b.appendChild(sm);b.onclick=function(){P.tpl=t.id;gallery();};tp.appendChild(b);});
  var when=P.when||st.when||"now",sg=c.querySelector(".ins9-when");[["now","At once"],["night","At night"],["plugged","On mains power"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",when===x[0]?"true":"false");b.onclick=function(){P.when=x[0];gallery();};sg.appendChild(b);});
  var acts=c.querySelector(".ins-acts");var go=mk("button","ins-k pri","");go.type="button";go.innerHTML=I.render+" ";go.appendChild(D.createTextNode("Make it"));
  go.onclick=function(){var r=rec9(P.tpl,P.size);go.disabled=true;call("tools_scene",r,{look:"both",quality:"look",when:when,src:"opes",title:r.title}).then(function(x){go.disabled=false;
      if(!x||!x.ok){toast("It could not begin"+(x&&x.why?": "+x.why:"."));if(x&&x.need==="blender"){S.tab="prog";S.sel="blender";shelf();detail();pulse($("insTool"));}return;}
      X9.pick=null;toast(when==="now"?"Blender draws it now, by Day and then by Night. It waits its turn in the queue.":"It waits in the queue for its hour.");refresh9(false);});};acts.appendChild(go);
  var cx=mk("button","ins-k","");cx.type="button";cx.textContent="Not now";cx.onclick=function(){X9.pick=null;gallery();};acts.appendChild(cx);
  g.appendChild(c);}
function openWork9(id,quiet){call("tools_work",id).then(function(r){if(!r||!r.ok){if(!quiet)toast("That work is not here"+(r&&r.why?": "+r.why:"."));return;}X9.open=r;X9.pick=null;
  if(!r.views[X9.look])X9.look=r.views.day?"day":"night";gallery();if(!quiet)pulse($("ins9Made"));});}
function workCard9(g){var r=X9.open,w=r.work||{},v=r.views||{},lk=v[X9.look]?X9.look:(v.day?"day":"night"),c=mk("div","ins-card ins9-one","");c.style.cursor="default";
  c.innerHTML='<div class="ins9-onehead"><button class="ins-k sm ins9-back" type="button"></button><h3></h3></div><div class="ins-seg ins9-looks"></div><div class="ins9-view"></div><div class="line ins9-meta"></div><div class="ins-acts"></div><div class="ins9-rec"></div>';
  c.querySelector(".ins9-back").textContent="‹ All your works";c.querySelector(".ins9-back").onclick=function(){X9.open=null;gallery();};
  c.querySelector("h3").textContent=w.title||"A scene";
  var sg=c.querySelector(".ins9-looks");[["day","By Day"],["night","By Night"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",lk===x[0]?"true":"false");if(!v[x[0]])b.disabled=true;b.onclick=function(){X9.look=x[0];gallery();};sg.appendChild(b);});
  var vw=c.querySelector(".ins9-view");if(v[lk]){var im=D.createElement("img");im.alt=w.title||"";im.src=v[lk].src;vw.appendChild(im);}else vw.appendChild(mk("span","ins9-wait",r.busy?"Blender is drawing it…":"No picture yet"));
  c.querySelector(".ins9-meta").textContent="Made "+day9(w.at)+(w.src==="chat"?" from Chat":w.src&&w.src.indexOf("page")===0?" from a page":" in Opes")+(v[lk]?(v[lk].q==="final"?" · the full picture":" · a quick look"):"")+(r.busy?" · being drawn":"");
  var acts=c.querySelector(".ins-acts");function key(txt,pri,fn,dis){var b=mk("button","ins-k"+(pri?" pri":""),"");b.textContent=txt;b.type="button";b.onclick=fn;if(dis)b.disabled=true;acts.appendChild(b);return b;}
  key("Open in Blender",true,function(){call("tools_work_open",w.id,lk).then(function(x){toast(x&&x.ok?"Blender opens its scene.":"It could not be opened"+(x&&x.why?": "+x.why:"."));});});
  var finals=w.pictures&&(w.pictures.day_final||w.pictures.night_final);
  if(!finals)key("The full picture",false,function(){call("tools_work_larger",w.id).then(function(x){toast(x&&x.ok?"The full picture waits its turn in the queue.":"It could not begin"+(x&&x.why?": "+x.why:"."));refresh9(false);});},r.busy);
  key("Save a copy",false,function(){call("tools_work_save",w.id,lk+"_"+(v[lk]?v[lk].q:"look")).then(function(x){if(x&&x.ok)toast("Saved: "+x.where);else if(!(x&&x.why==="cancelled"))toast("It was not saved"+(x&&x.why?": "+x.why:"."));});},!v[lk]);
  workKeys904(w,v,lk,key);
  key(mac9()?"Show in the Finder":"Show in the Explorer",false,function(){call("tools_work_show",w.id);});
  key("Remove",false,function(){if(!confirm("Remove “"+(w.title||"this work")+"” with its pictures and scenes?"))return;call("tools_work_remove",w.id).then(function(x){if(x&&x.ok){X9.open=null;toast("Removed.");refresh9(false);}else toast("It was not removed"+(x&&x.why?": "+x.why:"."));});},r.busy);
  var rc=c.querySelector(".ins9-rec");var rr=mk("div","ins-card open","");rr.innerHTML='<h4><span class="ins-tick on">'+I.check+'</span>Its record</h4><div class="more"></div>';var mo=rr.querySelector(".more");
  (w.made_with||[]).forEach(function(m){var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=m.what+(m.version?" "+m.version:"");p.appendChild(b);p.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent=m.what==="Blender"?"Free software (GPL): what you make with it is yours.":"It built the scene from its recipe: no code of the model ran.";p.appendChild(s);mo.appendChild(p);});madeLines904(w,mo);
  var PN={day_look:"By Day, a quick look",day_final:"By Day, the full picture",night_look:"By Night, a quick look",night_final:"By Night, the full picture"};
  Object.keys(PN).forEach(function(k){var pi=w.pictures&&w.pictures[k];if(!pi)return;var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=PN[k];p.appendChild(b);p.appendChild(D.createTextNode(" "));
    var s=mk("span","","");s.textContent=(pi.size?pi.size[0]+" × "+pi.size[1]+" points":"")+(pi.samples?", "+pi.samples+" samples":"")+(pi.device?(pi.device==="CPU"?", drawn by the processor":", drawn by the graphics chip"):"")+(pi.seconds?" in "+Math.round(pi.seconds)+" seconds":"");p.appendChild(s);mo.appendChild(p);});
  var fr=mk("div","ins9-recl","");var fb=mk("b","","");fb.textContent=w.free===false?"Credits are needed":"Free for any use";fr.appendChild(fb);fr.appendChild(D.createTextNode(" "));var fs=mk("span","","");fs.textContent=w.free===false?"Some of its parts ask that their makers be named.":"It is made only of Opes's own shapes and materials, with nothing from a library.";fr.appendChild(fs);mo.appendChild(fr);
  var recipe=r.recipe||{},n=(recipe.objects||[]).length,nl=(recipe.lights||[]).length;var rp=mk("div","ins9-recl","");var rb=mk("b","","");rb.textContent="Its recipe";rp.appendChild(rb);rp.appendChild(D.createTextNode(" "));
  var rs=mk("span","","");rs.textContent=n+(n===1?" shape":" shapes")+", "+nl+(nl===1?" light of its own":" lights of its own")+". Kept beside its pictures: "+(r.where||"");rp.appendChild(rs);mo.appendChild(rp);
  rc.appendChild(rr);g.appendChild(c);}
function chatAsk9(text){try{W.go("chat");}catch(e){}setTimeout(function(){var ta=$("chatInput");if(!ta)return;ta.value=text;try{ta.dispatchEvent(new Event("input",{bubbles:true}));}catch(e){}ta.focus();try{ta.setSelectionRange(ta.value.length,ta.value.length);}catch(e){}},120);}
/* ---- on Blender's card: the room it takes, and newer versions ---- */
function roomCard9(t){var c=mk("div","ins-card ins9-room","");c.innerHTML='<h4><span class="ico">'+I.layers+'</span>Room on this computer</h4><div class="line">Press to measure what Blender, its add-ons and your works take here.</div><div class="more"></div>';
  c.onclick=function(){if(c.__busy)return;c.__busy=true;c.querySelector(".line").textContent="Measuring…";call("tools_disk").then(function(r){c.__busy=false;if(!r||!r.ok){c.querySelector(".line").textContent="It could not be measured.";return;}
      var mb=function(n){return n>=1e9?(n/1e9).toFixed(1)+" GB":Math.max(1,Math.round(n/1e6))+" MB";};c.querySelector(".line").textContent=mb(r.total)+" in all; "+mb(r.free)+" free on this computer.";
      var mo=c.querySelector(".more");mo.innerHTML="";r.parts.forEach(function(p){var d=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=p.what;d.appendChild(b);d.appendChild(D.createTextNode(" "+mb(p.bytes)));mo.appendChild(d);});
      if(r.clearable>0){var k=mk("button","ins-k sm","");k.type="button";k.textContent="Clear what can be made again ("+mb(r.clearable)+")";k.onclick=function(e){e.stopPropagation();call("tools_clear").then(function(x){toast(x&&x.ok?mb(x.freed)+" freed.":"It was not cleared"+(x&&x.why?": "+x.why:"."));c.__busy=false;c.click();});};mo.appendChild(k);}
      c.classList.add("open");});};return c;}
function newerCard9(){var c=mk("div","ins-card ins9-newer","");c.innerHTML='<h4><span class="ico">'+I.get+'</span>Newer versions</h4><div class="line">Opes looks only when you press, in its makers\' own lists, and never gets anything on its own.</div><div class="more"></div>';
  c.onclick=function(){if(c.__busy)return;c.__busy=true;c.querySelector(".line").textContent="Reading its makers' lists…";call("tools_newer").then(function(r){c.__busy=false;var mo=c.querySelector(".more");mo.innerHTML="";
      if(!r||!r.ok){c.querySelector(".line").textContent="Its makers' lists could not be read now.";return;}
      c.querySelector(".line").textContent=r.found.length?(r.found.length===1?"One newer version is listed.":r.found.length+" newer versions are listed."):"Everything kept here is the newest its makers list.";
      r.found.forEach(function(f){var d=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=f.name+" "+f.newer;d.appendChild(b);d.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent="(you have "+f.have+"). "+f.how;d.appendChild(s);
        if(f.addon){var k=mk("button","ins-k sm","");k.type="button";k.textContent="Get the newer one";k.onclick=function(e){e.stopPropagation();var t=byId(f.id);if(t)getAddon9(t,{newer:true});};d.appendChild(k);}mo.appendChild(d);});
      (r.why||[]).forEach(function(w){mo.appendChild(mk("div","line",w));});c.classList.add("open");});};return c;}

/* ================= 9.04 (Phaistos 3.98): OPES, THE PROGRAMS BESIDE BLENDER (the computer's side: desktop/app_opes_904.py) =================
   Her approval (29 December 2026) of the recommendations for Opes, which named them: Krita (painting and photos), Inkscape (drawings and
   logos), FFmpeg (films) and glTF Transform (models made lighter for the live pages) are got the way Blender is, from their makers' own
   lists, each checked against its fingerprint, each in its own folder, and each does its work from Opes's own keys: Krita and Inkscape open
   in their windows (a work's picture opens in Krita), Inkscape makes a drawing a picture, FFmpeg makes a film from Day to Night of a work,
   glTF Transform makes a model lighter. Where each comes from is said on its card. Every part wears the page's own cards and keys (the
   kit's colours, --sk-*), so each has the page's Day look and its Night look. */
function listAt904(t){var l=t.listAt;return !l?t.src:typeof l==="string"?l:(mac9()?l.mac:l.win);}
function has904(){var a=api();return !!(a&&typeof a.tools_film==="function");}
function open904(t){call("tools_prog_open",t.id).then(function(x){toast(x&&x.ok?t.name+" opens in its own window.":"It could not be opened"+(x&&x.why?": "+x.why:"."));});}
function need904(x){if(!(x&&x.need))return false;var t=byId(x.need);if(t){S.sel=t.id;S.tab="prog";shelf();detail();pulse($("insTool"));toast(t.name+" is not kept on this computer yet: press Get it.");}return true;}
function keys904(t,key){
  if(t.id==="krita")key("Open Krita",true,function(){open904(t);});
  if(t.id==="inkscape"){key("Open Inkscape",true,function(){open904(t);});
    key("Make a drawing a picture",false,function(){call("tools_svg_png").then(function(x){if(x&&x.ok)toast("The picture is beside the drawing.");else if(!(x&&x.cancelled)&&!need904(x))toast("It could not be made"+(x&&x.why?": "+x.why:"."));});});}
  if(t.id==="ffmpeg")key("Make a film in Made in Opes",true,function(){X9.open=null;gallery();pulse($("ins9Made"));try{$("ins9Made").scrollIntoView({behavior:"smooth",block:"start"});}catch(e){}toast("Open a work that has both its pictures, then press A film from Day to Night.");});
  if(t.id==="gltf")key("Make a model lighter",true,function(){call("tools_lighten").then(function(x){if(x&&x.ok)toast("The lighter model is beside the first one: "+Math.max(1,Math.round(100*x.after/Math.max(1,x.before)))+"% of its size.");else if(!(x&&x.cancelled)&&!need904(x))toast("It was not made lighter"+(x&&x.why?": "+x.why:"."));});});
  key("Remove",false,function(){if(!confirm("Remove "+t.name+" from this computer? Its folder goes with it."))return;call("tools_remove",t.id).then(function(){refresh();toast(t.name+" was removed.");});});}
/* where it comes from, on its card */
function fromCard904(t){var c=mk("div","ins-card open","");c.id="ins904From";c.style.cursor="default";
  c.innerHTML='<h4><span class="ins-tick on">'+I.check+'</span>Where it comes from</h4><div class="more"><p class="line"></p></div>';
  c.querySelector(".line").textContent=t.from;return c;}
/* a work's own keys: its film, and its picture in Krita */
function workKeys904(w,v,lk,key){if(!has904())return;
  var both=!!(v.day&&v.night);
  if(w.film)key("See the film",false,function(){call("tools_film_show",w.id).then(function(x){if(!(x&&x.ok))toast("It could not be shown"+(x&&x.why?": "+x.why:"."));});});
  var fb=key(w.film?"Make the film again":"A film from Day to Night",false,function(){fb.disabled=true;fb.textContent="FFmpeg is making the film…";
    call("tools_film",w.id).then(function(x){fb.disabled=false;if(x&&x.ok){toast("The film is made: it is beside the work's pictures.");refresh9(false);openWork9(w.id);}
      else{fb.textContent=w.film?"Make the film again":"A film from Day to Night";if(!need904(x))toast("It was not made"+(x&&x.why?": "+x.why:"."));}});},!both);
  if(!both)fb.title="A film needs both its pictures, by Day and by Night.";
  key("Open in Krita",false,function(){call("tools_work_in",w.id,"krita",lk).then(function(x){if(x&&x.ok)toast("Krita opens the picture.");else if(!need904(x))toast("It could not be opened"+(x&&x.why?": "+x.why:"."));});},!v[lk]);}
function madeLines904(w,mo){(w.made||[]).forEach(function(m){if(m.what!=="A film from Day to Night")return;var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent="A film from Day to Night";p.appendChild(b);
  p.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent="Made by FFmpeg on "+day9(m.at)+".";p.appendChild(s);mo.appendChild(p);});}

function feed(){var f=$("insFeed");if(!f)return;var wd=words();f.innerHTML="";
  var r=mk("div","ins-card",'<h4>Now</h4><div class="ins-ringwrap"><svg class="ins-ring" viewBox="0 0 54 54"><circle class="bg" cx="27" cy="27" r="22"/><circle class="fg" cx="27" cy="27" r="22" stroke-dasharray="138.2" stroke-dashoffset="138.2"/></svg><div class="line" id="insFeedLine">'+
    (RUN.job?RUN.line:"Nothing at work.")+'</div></div>');r.onclick=function(){S.tab="prog";S.sel="blender";shelf();detail();setTimeout(function(){pulse($("insRenderCard"));},80);};f.appendChild(r);ring();
  queueCards9(f);
  var ask=mk("div","ins-card",'<h4>Asked of you</h4><div class="line">Nothing waits for you here. When '+wd.model.toLowerCase()+' would use a tool that changes something, such as asking Blender for a 3D picture, it asks you first in its conversation: once, always, or not now.</div>');
  ask.onclick=function(){ask.classList.toggle("open");};f.appendChild(ask);
  var jobs=APP.jobs||[];var h=mk("div","ins-pnh",'<div><small>Lately</small></div>');h.style.cursor="default";f.appendChild(h);
  if(!jobs.length){var e=mk("div","ins-card",'<h4>Nothing yet</h4><div class="more">What Opes gets, checks, keeps and renders is written here, on this computer only.</div>');e.onclick=function(){e.classList.toggle("open");};f.appendChild(e);}
  jobs.slice(0,6).forEach(function(j){var c=mk("div","ins-card",'<h4>'+String(j.title||"").replace(/</g,"&lt;")+'</h4><div class="more">'+String(j.text||"").replace(/</g,"&lt;")+'</div>');c.onclick=function(){c.classList.toggle("open");};f.appendChild(c);});}
function promises(){var p=$("insPromises");if(!p)return;p.innerHTML="";
  [["From the makers' own address","Every tool comes only from a list of its makers' addresses held in the app; any other is refused."],["Checked against their fingerprint","Each download is checked against the SHA-256 its makers publish before anything is opened."],
   ["Nothing runs without your yes","A model asks with a card for each thing it would do; you allow it once, for the chat, or not at all."],["Kept in the app's own folder","Tools stay in the app's folder, apart from the rest of the computer, and go without a trace when removed."]].forEach(function(x,i){
    var c=mk("div","ins-card",'<h4><span class="ins-tick on">'+I.check+'</span>'+x[0]+'</h4><div class="more">'+x[1]+'</div>');c.onclick=function(){c.classList.toggle("open");var k=c.querySelector(".ins-tick");k.classList.remove("on");setTimeout(function(){k.classList.add("on");},160);};
    c.style.animation="insIn .5s cubic-bezier(.34,1.35,.64,1) "+(i*0.06)+"s backwards";p.appendChild(c);});}

/* ================= the loop: one scene moving at a time, at most 30 frames a second, only on screen, still after 30 seconds untouched ================= */
var LOOP={raf:0,last:0,tAt:0,t:0,lastIn:Date.now(),inView:false};
["pointerdown","pointermove","keydown","wheel","touchstart"].forEach(function(ev){W.addEventListener(ev,function(){LOOP.lastIn=Date.now();if(shown())wake();},{passive:true,capture:true});});
function shown(){return !!(sec&&sec.classList.contains("active")&&!D.hidden);}
function wake(){if(A3){if(shown())A3.wake();return;}if(!LOOP.raf&&shown()){LOOP.tAt=performance.now();LOOP.raf=requestAnimationFrame(tick);}}
function tick(now){LOOP.raf=0;if(!shown())return;var idle=Date.now()-LOOP.lastIn>30000&&!AS.busy()&&!PH.busy();
  if(now-LOOP.last>=33){var dt=Math.min(0.1,(now-(LOOP.tAt||now))/1000);LOOP.tAt=now;if(!still())LOOP.t+=dt;LOOP.last=now;try{if(phx())PH.draw(LOOP.t);else AS.draw(LOOP.t);}catch(e){}}
  if(idle||still())return;LOOP.raf=requestAnimationFrame(tick);}

/* ================= Ingenium: the astrolabe ================= */
var AS=(function(){var root=null,a=null,rete=null,sets=[],rule=null,K=null,obj=null,phase=0,over=false,hi=-1,flourishT=0,painted="",lab=null;
  function metal(id,nt){return '<linearGradient id="'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="'+(nt?"#e2dbf4":"#ffffff")+'"/><stop offset=".45" stop-color="'+(nt?"#a79bc8":"#d9d1ea")+'"/>'+
    '<stop offset=".55" stop-color="'+(nt?"#8d80b4":"#c4b9de")+'"/><stop offset="1" stop-color="'+(nt?"#5d517f":"#9b8fbd")+'"/></linearGradient>';}
  function reteSvg(nt){var c=172,o='<svg viewBox="0 0 344 344" aria-hidden="true"><defs>'+metal("insM"+(nt?"n":"d"),nt)+'</defs><g fill="none" stroke="url(#insM'+(nt?"n":"d")+')" stroke-linecap="round">';
    o+='<circle cx="'+c+'" cy="'+c+'" r="158" stroke-width="7"/><circle cx="'+c+'" cy="'+c+'" r="150" stroke-width="1.6" opacity=".8"/>';
    o+='<circle cx="'+(c)+'" cy="'+(c-22)+'" r="98" stroke-width="5"/>';                       /* the ecliptic ring, set off the centre as an astrolabe's is */
    for(var k=0;k<12;k++){var an=k*Math.PI/6,x1=c+Math.cos(an)*46,y1=c+Math.sin(an)*46,x2=c+Math.cos(an+.22)*150,y2=c+Math.sin(an+.22)*150,mx=c+Math.cos(an+.05)*104,my=c+Math.sin(an+.05)*104;
      o+='<path d="M'+x1.toFixed(1)+' '+y1.toFixed(1)+' Q'+mx.toFixed(1)+' '+my.toFixed(1)+' '+x2.toFixed(1)+' '+y2.toFixed(1)+'" stroke-width="2.4"/>';}
    o+='<circle cx="'+c+'" cy="'+c+'" r="46" stroke-width="4.5"/></g>';
    for(var j=0;j<72;j++){var aa=j*Math.PI/36,r1=158-3.5,r2=158+(j%6?2.5:3.5);o+='<line x1="'+(c+Math.cos(aa)*r1).toFixed(1)+'" y1="'+(c+Math.sin(aa)*r1).toFixed(1)+'" x2="'+(c+Math.cos(aa)*r2).toFixed(1)+'" y2="'+(c+Math.sin(aa)*r2).toFixed(1)+'" stroke="'+(nt?"rgba(20,10,44,.55)":"rgba(70,44,120,.45)")+'" stroke-width=".9"/>';}
    return o+'</svg>';}
  function ruleSvg(nt){return '<svg viewBox="0 0 300 16" aria-hidden="true"><defs>'+metal("insR"+(nt?"n":"d"),nt)+'</defs><path d="M4 8 L140 3 L160 3 L296 8 L160 13 L140 13 Z" fill="url(#insR'+(nt?"n":"d")+')" stroke="'+(nt?"rgba(10,4,26,.5)":"rgba(70,44,120,.35)")+'" stroke-width=".8"/>'+
    '<circle cx="150" cy="8" r="6" fill="none" stroke="'+(nt?"#d8cff0":"#fff")+'" stroke-width="1.2" opacity=".8"/></svg>';}
  function shackleSvg(nt){return '<svg viewBox="0 0 64 76" aria-hidden="true"><defs>'+metal("insS"+(nt?"n":"d"),nt)+'</defs><circle cx="32" cy="18" r="13" fill="none" stroke="url(#insS'+(nt?"n":"d")+')" stroke-width="6"/>'+
    '<path d="M20 40 Q32 26 44 40 L40 76 L24 76 Z" fill="url(#insS'+(nt?"n":"d")+')"/></svg>';}
  function mount(H,kit){K=kit;obj=H.obj;root=mk("div","ins-astro");var stage=mk("div","skh-stage"),sway=mk("div","skh-sway");a=mk("div","ins-a");sway.appendChild(a);stage.appendChild(sway);root.appendChild(stage);obj.appendChild(root);
    paint();lab=K.label(obj,260,30,1,0,"","");lab.style.opacity="0";
    root.addEventListener("pointerenter",function(){over=true;});root.addEventListener("pointerleave",function(){over=false;hi=-1;mark();});
    new MutationObserver(function(){paint();}).observe(D.body,{attributes:true,attributeFilter:["data-theme"]});}
  function paint(){if(!a||!K)return;var nt=night(),key=(nt?"n":"d");if(painted===key&&a.childElementCount)return;painted=key;a.innerHTML="";sets=[];
    var sh=mk("div","ins-shackle",shackleSvg(nt));a.appendChild(sh);
    var pl=mk("img","ins-plate");pl.alt="";pl.src=K.plateUrl(372);a.appendChild(pl);
    var dl=mk("div","ins-dial");try{var dd=K.dial(nt);var im=mk("img","");im.alt="";im.src=dd.url;dl.appendChild(im);dl.appendChild(dd.rings);}catch(e){}a.appendChild(dl);
    rete=mk("div","ins-rete",reteSvg(nt));a.appendChild(rete);
    var col=K.collarUrl(62);HEADS.forEach(function(t,i){var s=mk("div","ins-set");s.setAttribute("role","button");s.tabIndex=0;s.setAttribute("aria-label",t.name);
      var im=mk("img","");im.alt="";im.src=col;s.appendChild(im);s.appendChild(mk("i","",I[t.g]));var j=mk("b",kept(t)?"":"off");s.appendChild(j);
      s.addEventListener("pointerenter",function(){hi=i;mark();});s.addEventListener("pointerleave",function(){if(hi===i){hi=-1;mark();}});
      s.addEventListener("click",function(){open(i);});s.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();open(i);}});a.appendChild(s);sets.push(s);});
    rule=mk("div","ins-rule",ruleSvg(nt));a.appendChild(rule);
    var heart=mk("div","ins-heart");try{heart.appendChild(K.sealKey("ins-seal",phx()?"The Phi: press it":"Ingenium's seal: press it",80));/* 8.48: Phaistos names its own Phi, as r443 does */}catch(e){}a.appendChild(heart);
    place();}
  function open(i){var t=HEADS[i];S.tab="prog";S.sel=t.id;shelf();detail();pulse($("insTool"));flourish();}
  function mark(){sets.forEach(function(s,i){s.classList.toggle("on",i===hi);});if(hi>=0){var t=HEADS[hi];lab.querySelector("b").textContent=t.name;lab.querySelector("small").textContent=kept(t)?"Kept on this computer":"Press to see how to get it";lab.style.opacity="1";}
    else lab.style.opacity="0";place();}
  function place(){if(!sets.length)return;var n=sets.length,R=132;sets.forEach(function(s,i){var an=phase+i*2*Math.PI/n-Math.PI/2,x=Math.cos(an)*R,y=Math.sin(an)*R,lift=i===hi?14:0,sc=i===hi?1.1:1;
      s.style.transform="translate("+x.toFixed(1)+"px,"+y.toFixed(1)+"px) translateZ("+(24+lift)+"px) scale("+sc+")";
      if(i===hi){var deg=an*180/Math.PI;rule.style.setProperty("--ra",deg.toFixed(1)+"deg");var ox=obj.getBoundingClientRect(),sr=s.getBoundingClientRect();if(ox.width&&sr.width){lab.style.left=(sr.left-ox.left+sr.width/2)+"px";lab.style.top=(sr.top-ox.top-18)+"px";}}});
    rete.style.transform="translateZ(15px) rotate("+(phase*180/Math.PI).toFixed(2)+"deg)";}
  function draw(t){if(!a)return;var sp=over||hi>=0?0.012:0.07;phase+=sp*0.033*(flourishT>0?6:1);if(flourishT>0)flourishT-=0.033;place();}
  function flourish(){flourishT=1.2;var k=a&&a.querySelector(".r175-seal");if(k&&k.animate&&!still())k.animate([{transform:"scale(1)"},{transform:"scale(1.08)",offset:.35},{transform:"scale(1)"}],{duration:700,easing:"ease-in-out"});wake();}
  return {mount:mount,draw:draw,busy:function(){return flourishT>0||over;},focus:function(id){var i=HEADS.map(function(t){return t.id;}).indexOf(id);if(i>=0){hi=i;mark();setTimeout(function(){if(!over){hi=-1;mark();}},1600);}},flourish:flourish,repaint:function(){painted="";paint();}};})();

/* ================= Phaistos: the golden disc over its pool ================= */
var PH=(function(){var host=null,slot=null,dcv=null,pcv=null,PL=null,gl=null,pr=null,U={},tex=null,spin=0,spinV=0.12,hi=-1,press=0,drag=null,over=false,STAMPS=[],HIMG=null,shored=false,CAM=null,foot=[0,0],lastRing=-99,lookKey="",T=0,F=null,lab=null;
  function sub(a,b){return [a[0]-b[0],a[1]-b[1],a[2]-b[2]];}function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
  function nrm(a){var l=Math.sqrt(dot(a,a))||1;return [a[0]/l,a[1]/l,a[2]/l];}function crs(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
  function add(a,b,k){return [a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k];}
  function rayAt(c,x,y){return nrm(add(add(c.f,c.r,(x-c.cx)*c.s),c.u,(c.cy-y)*c.s));}
  function projectP(c,P){var v=sub(P,c.p),z=dot(v,c.f);return [c.cx+dot(v,c.r)/z/c.s,c.cy-dot(v,c.u)/z/c.s,z];}
  function finish(c,w,h,head,nt){var mid=rayAt(c,w/2,h/2),fa=Math.atan2(mid[0],-mid[2]);c.az0=head*Math.PI/180-fa;var fr=nrm([mid[0],0,mid[2]]),lf=[fr[2],0,-fr[0]];c.light=nrm(add(add(add([0,0,0],fr,0.80),lf,0.50),[0,1,0],0.35));
    var mr=rayAt(c,w*0.58,h*0.065);c.moon=mr;if(nt)c.light=nrm([mr[0],Math.max(0.10,mr[1]),mr[2]]);var a1=rayAt(c,w*0.04,h*0.42),a2=rayAt(c,w*0.96,-h*0.25);c.mw=nrm(crs(a1,a2));return c;}
  function layout(){if(!PL)return;PL.resize();var sz=PL.size(),w=sz[0],h=sz[1],hr=host.getBoundingClientRect(),ab=dcv.getBoundingClientRect();var cx=ab.left-hr.left+ab.width/2,cy=ab.top-hr.top+ab.height/2;
    var CP=[0.12,1.12,5.7],TG=[0.32,0.55,-1.0],Fw=nrm(sub(TG,CP)),R=nrm(crs(Fw,[0,1,0])),Uu=crs(R,Fw);
    CAM=finish({p:CP,f:Fw,r:R,u:Uu,s:2*Math.tan(31*Math.PI/360)/h,cx:cx,cy:h/2-h*0.06,ws:1},w,h,300,night());var rr=rayAt(CAM,cx,cy),M=add(CAM.p,rr,4.4/dot(rr,CAM.f));foot=[M[0],M[2]];CAM.medFoot=[M[0],0,M[2]];PL.camera(CAM);}
  function glyph(a,k,z){a.beginPath();
    if(k===0){for(var i=0;i<6;i++){var t=i*Math.PI/3+Math.PI/6;a[i?"lineTo":"moveTo"](Math.cos(t)*z,Math.sin(t)*z);}a.closePath();a.moveTo(0,0);a.lineTo(0,z);a.moveTo(0,0);a.lineTo(-z*0.87,-z*0.5);a.moveTo(0,0);a.lineTo(z*0.87,-z*0.5);a.stroke();}
    else if(k===1){a.moveTo(0,-z);a.lineTo(z*0.62,z*0.1);a.lineTo(0,z);a.lineTo(-z*0.62,z*0.1);a.closePath();a.moveTo(0,-z);a.lineTo(0,z*0.2);a.stroke();}
    else if(k===2){a.rect(-z,-z*0.75,z*2,z*1.5);a.moveTo(-z,z*0.5);a.lineTo(-z*0.2,-z*0.1);a.lineTo(z*0.3,z*0.3);a.lineTo(z,-z*0.2);a.stroke();a.beginPath();a.arc(-z*0.45,-z*0.35,z*0.16,0,7);a.fill();}
    else if(k===3){a.moveTo(z*0.9,-z*0.9);a.quadraticCurveTo(z*0.1,-z*0.1,-z*0.3,z*0.4);a.stroke();a.beginPath();a.arc(-z*0.5,z*0.6,z*0.32,0,7);a.fill();}
    else if(k===4){a.rect(-z*0.8,-z,z*1.6,z*2);a.stroke();a.beginPath();[-0.55,0,0.55].forEach(function(y){a.rect(-z*0.62,y*z-z*0.1,z*0.2,z*0.2);a.rect(z*0.42,y*z-z*0.1,z*0.2,z*0.2);});a.fill();}
    else if(k===5){a.arc(0,0,z*0.8,0,7);a.stroke();a.beginPath();a.arc(0,0,z*0.22,0,7);a.fill();}
    else if(k===6){[-0.5,0,0.5].forEach(function(x){a.moveTo(x*z,-z*0.7);a.lineTo(x*z,z*0.7);});a.moveTo(-z*0.7,-z*0.7);a.lineTo(z*0.7,-z*0.7);a.stroke();}
    else if(k===7){a.arc(0,0,z*0.8,0.4,Math.PI*2-0.4);a.stroke();}
    else if(k===8){a.ellipse(0,0,z*0.4,z*0.9,0,0,7);a.stroke();a.beginPath();a.moveTo(0,-z*0.9);a.lineTo(0,z*0.9);a.stroke();}
    else{a.moveTo(-z,z*0.2);a.quadraticCurveTo(-z*0.5,-z*0.6,0,z*0.2);a.quadraticCurveTo(z*0.5,z*0.9,z,z*0.2);a.stroke();}}
  function relief(){var N=512,c1=mk("canvas",""),c2=mk("canvas","");c1.width=c1.height=c2.width=c2.height=N;var a=c1.getContext("2d"),b=c2.getContext("2d");
    function X(x){return (x/1.8+0.5)*N;}function Y(y){return (0.5-y/1.8)*N;}var sc=N/1.8;
    a.fillStyle="#000";a.fillRect(0,0,N,N);a.fillStyle="rgb(128,0,0)";a.beginPath();a.arc(N/2,N/2,0.86*sc,0,7);a.fill();
    a.strokeStyle="rgb(200,0,0)";a.lineWidth=0.035*sc;a.beginPath();a.arc(N/2,N/2,0.80*sc,0,7);a.stroke();
    a.strokeStyle="rgb(46,0,0)";a.lineWidth=0.016*sc;a.beginPath();for(var th=0;th<=Math.PI*2*5.9;th+=0.04){var r=0.17+0.105*th/(2*Math.PI),x=X(r*Math.cos(th)),y=Y(r*Math.sin(th));if(th===0)a.moveTo(x,y);else a.lineTo(x,y);}a.stroke();
    STAMPS=[];var used=[],toolAt=[2.0,2.95,3.85,4.7,5.45],dec=0;
    for(var th2=1.2;th2<=Math.PI*2*5.75;){var r2=0.17+0.105*th2/(2*Math.PI)+0.0525,turn=th2/(2*Math.PI),tool=-1;for(var k=0;k<5;k++)if(Math.abs(turn-toolAt[k])<0.03&&used.indexOf(k)<0)tool=k;
      var s=tool>=0?0.05:0.03;STAMPS.push({x:r2*Math.cos(th2),y:r2*Math.sin(th2),s:s,tool:tool,ang:th2+Math.PI/2,kind:tool>=0?tool:(5+(dec++%5))});if(tool>=0)used.push(tool);th2+=(s*2.3+0.03)/r2;}
    STAMPS.forEach(function(st){a.save();a.translate(X(st.x),Y(st.y));a.rotate(-st.ang);var z=st.s*sc;a.strokeStyle=a.fillStyle="rgb(236,0,0)";a.lineWidth=z*0.2;a.lineCap=a.lineJoin="round";glyph(a,st.kind,z);a.restore();
      if(st.tool>=0){b.fillStyle="rgb(0,"+((st.tool+1)*40)+",0)";b.beginPath();b.arc(X(st.x),Y(st.y),z*1.35,0,7);b.fill();}});
    a.strokeStyle=a.fillStyle="rgb(240,0,0)";a.lineWidth=0.028*sc;a.beginPath();a.ellipse(N/2,N/2,0.075*sc,0.095*sc,0,0,7);a.stroke();a.beginPath();a.moveTo(N/2,N/2-0.15*sc);a.lineTo(N/2,N/2+0.15*sc);a.stroke();
    var o=mk("canvas","");o.width=o.height=N;var g=o.getContext("2d");g.filter="blur(1.2px)";g.drawImage(c1,0,0);var A1=g.getImageData(0,0,N,N),B1=b.getImageData(0,0,N,N);
    for(var i=0;i<A1.data.length;i+=4){A1.data[i+1]=B1.data[i+1];A1.data[i+3]=255;}return A1;}
  var VS="attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
  var FS=["precision highp float;","uniform vec2 uRes;uniform float uT,uSpin,uYaw,uTilt,uNight,uHi,uPress;uniform sampler2D uRel;uniform vec3 uGold,uGoldHi,uEnvT,uEnvB,uGlow;",
"mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}","vec3 N,AU,AV;",
"float sdD(vec3 p){vec3 q=vec3(dot(p,AU),dot(p,AV),dot(p,N));vec2 d=vec2(length(q.xy)-0.86,abs(q.z)-0.05);return min(max(d.x,d.y),0.)+length(max(d,0.))-0.04;}",
"vec4 relT(vec2 l){vec2 s=rot(-uSpin)*l;return texture2D(uRel,vec2(s.x/1.8+0.5,0.5-s.y/1.8));}","float rel(vec2 l){return relT(l).r;}",
"vec3 env(vec3 r){float h=r.y*0.5+0.5;vec3 c=mix(uEnvB,uEnvT,smoothstep(0.35,0.75,h));c+=vec3(1.)*pow(max(dot(r,normalize(vec3(-0.5,0.75,0.45))),0.),14.)*(1.0-0.5*uNight);return c;}",
"void main(){vec2 uv=(gl_FragCoord.xy-0.5*uRes)/uRes.y;float cy=cos(uYaw),sy=sin(uYaw),ct=cos(uTilt),st=sin(uTilt);N=normalize(vec3(sy*ct,st,cy*ct));AU=normalize(cross(vec3(0.,1.,0.),N));AV=cross(N,AU);",
" vec3 ro=vec3(0.,0.,3.4),rd=normalize(vec3(uv,-1.55));float t=0.,hit=0.;for(int i=0;i<64;i++){vec3 p=ro+rd*t;float d=sdD(p);if(d<0.001){hit=1.;break;}t+=d;if(t>6.)break;}",
" if(hit<0.5){float g=exp(-dot(uv,uv)*5.)*0.16*uNight;gl_FragColor=vec4(uGlow*g,g);return;}",
" vec3 p=ro+rd*t;vec2 e=vec2(0.0015,0.);vec3 n=normalize(vec3(sdD(p+e.xyy)-sdD(p-e.xyy),sdD(p+e.yxy)-sdD(p-e.yxy),sdD(p+e.yyx)-sdD(p-e.yyx)));",
" vec3 q=vec3(dot(p,AU),dot(p,AV),dot(p,N));vec3 alb=uGold;float face=step(0.04,q.z)*step(length(q.xy),0.85);float h=0.5;vec4 tx=vec4(0.5,0.,0.,0.);",
" if(face>0.5){tx=relT(q.xy);h=tx.r;float dx=rel(q.xy+vec2(0.005,0.))-rel(q.xy-vec2(0.005,0.));float dy=rel(q.xy+vec2(0.,0.005))-rel(q.xy-vec2(0.,0.005));n=normalize(N-(AU*dx+AV*dy)*7.0);alb*=mix(0.48,1.06,smoothstep(0.28,0.55,h));}else alb*=0.82;",
" float id=floor(tx.g*255.0/40.0+0.5)-1.0;float on=face*(1.0-step(0.5,abs(id-uHi)))*step(-0.5,uHi)*step(-0.5,id);",
" vec3 L=normalize(vec3(-0.5,0.7,0.6));vec3 rf=reflect(rd,n);float ndv=max(dot(n,-rd),0.);vec3 fr=alb+(1.-alb)*pow(1.-ndv,5.);float dif=max(dot(n,L),0.);float spe=pow(max(dot(rf,L),0.),48.);",
" vec3 c=alb*(0.2+0.34*dif)+fr*env(rf)*0.72+spe*mix(alb,vec3(1.),0.5)*1.4;c+=uGoldHi*on*(0.32+0.22*sin(uT*6.))*smoothstep(0.4,0.7,h)+uGoldHi*uPress*0.35*face;",
" c+=uGoldHi*uNight*face*smoothstep(0.55,0.75,h)*0.16;c=c/(1.0+c*0.15);gl_FragColor=vec4(c,1.);}"].join("\n");
  var PAL={sky_day:{uGold:[0.92,0.78,0.5],uGoldHi:[1.0,0.92,0.7],uEnvT:[0.86,0.92,1.0],uEnvB:[0.42,0.55,0.72],uGlow:[0.6,0.75,1.0]},sky_night:{uGold:[0.86,0.7,0.42],uGoldHi:[1.0,0.86,0.58],uEnvT:[0.28,0.38,0.6],uEnvB:[0.03,0.06,0.12],uGlow:[0.45,0.62,1.0]},
    blush_day:{uGold:[0.94,0.84,0.66],uGoldHi:[1.0,0.94,0.8],uEnvT:[1.0,0.92,0.92],uEnvB:[0.66,0.5,0.52],uGlow:[1.0,0.7,0.72]},blush_night:{uGold:[0.9,0.8,0.58],uGoldHi:[1.0,0.9,0.68],uEnvT:[0.5,0.18,0.22],uEnvB:[0.06,0.01,0.02],uGlow:[1.0,0.5,0.55]}};
  function pal(){return D.documentElement.getAttribute("data-phx-pal")==="blush"?"blush":"sky";}
  function init(){try{gl=dcv.getContext("webgl",{premultipliedAlpha:true,alpha:true,antialias:false,powerPreference:"low-power"});}catch(e){}if(!gl)return false;
    function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(x));return x;}
    try{pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(pr,0,"p");gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(pr));}
    catch(e){W.__insDiscWhy=String(e).slice(0,200);gl=null;return false;}
    gl.useProgram(pr);var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
    tex=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,relief());
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    gl.uniform1i(gl.getUniformLocation(pr,"uRel"),0);
    if(W.PhxPool&&W.PHX_HEIGHTS){pcv=mk("canvas","");slot.appendChild(pcv);PL=W.PhxPool.make(pcv,{budget:900000,ratio:1.25});HIMG=new Image();HIMG.onload=function(){HIMG.ok=1;};HIMG.src=W.PHX_HEIGHTS;}
    return true;}
  function u(n){return U[n]!==undefined?U[n]:(U[n]=gl.getUniformLocation(pr,n));}
  function frameOf(t){var yaw=0.16*Math.sin(2*Math.PI*t/11),tilt=0.2+0.05*Math.cos(2*Math.PI*t/11),cy=Math.cos(yaw),sy=Math.sin(yaw),ct=Math.cos(tilt),st=Math.sin(tilt);var n=nrm([sy*ct,st,cy*ct]),au=nrm(crs([0,1,0],n)),av=crs(n,au);return {yaw:yaw,tilt:tilt,n:n,au:au,av:av};}
  function toScreen(F,x,y,w,h){var cs=Math.cos(spin),sn=Math.sin(spin),lx=x*cs-y*sn,ly=x*sn+y*cs,Pt=add(add([0,0,0],F.au,lx),F.av,ly),z=3.4-Pt[2];return [w/2+Pt[0]/z*1.55*h,h/2-Pt[1]/z*1.55*h];}
  function toLocal(F,sx,sy,w,h){var rd=nrm([(sx-w/2)/h,(h/2-sy)/h,-1.55]),ro=[0,0,3.4],den=dot(rd,F.n);if(Math.abs(den)<1e-4)return null;var t=-dot(ro,F.n)/den,Pt=add(ro,rd,t),lx=dot(Pt,F.au),ly=dot(Pt,F.av),cs=Math.cos(-spin),sn=Math.sin(-spin);return [lx*cs-ly*sn,lx*sn+ly*cs];}
  function mount(H){host=H.el;slot=mk("div","ins-pool");host.insertBefore(slot,host.firstChild);host.insertBefore(mk("div","ins-veil"),slot.nextSibling);
    var still0=W.PHX_POOL_STILLS&&(W.PHX_POOL_STILLS["summit_"+pal()+"_"+(night()?"night":"day")]);if(still0)slot.style.backgroundImage="url("+still0+")";
    var d=mk("div","ins-disc");dcv=mk("canvas","");dcv.setAttribute("aria-label","The golden disc of your tools");d.appendChild(dcv);H.obj.appendChild(d);lab=KIT().label(H.obj,260,30,1,0,"","");lab.style.opacity="0";
    dcv.addEventListener("pointerenter",function(){over=true;});dcv.addEventListener("pointerleave",function(){over=false;hi=-1;});
    dcv.addEventListener("pointermove",function(e){if(drag){var r=dcv.getBoundingClientRect(),an=Math.atan2(e.clientY-r.top-r.height/2,e.clientX-r.left-r.width/2),da=an-drag.a;if(da>Math.PI)da-=2*Math.PI;if(da<-Math.PI)da+=2*Math.PI;spin-=da;drag.v=-da/0.033;drag.a=an;drag.moved=true;return;}hi=pick(e);});
    dcv.addEventListener("pointerdown",function(e){var r=dcv.getBoundingClientRect();drag={a:Math.atan2(e.clientY-r.top-r.height/2,e.clientX-r.left-r.width/2),moved:false,v:0};try{dcv.setPointerCapture(e.pointerId);}catch(x){}});
    dcv.addEventListener("pointerup",function(e){var d2=drag;drag=null;if(d2&&d2.moved){spinV=Math.max(-3,Math.min(3,d2.v));return;}var i=pick(e);press=1;ringNow();if(i>=0){S.tab="prog";S.sel=HEADS[i].id;shelf();detail();pulse($("insTool"));}});}
  function pick(e){if(!F)return -1;var r=dcv.getBoundingClientRect(),l=toLocal(F,e.clientX-r.left,e.clientY-r.top,r.width,r.height);if(!l)return -1;var best=-1,bd=0.09;STAMPS.forEach(function(s){if(s.tool<0)return;var dd=Math.hypot(s.x-l[0],s.y-l[1]);if(dd<bd){bd=dd;best=s.tool;}});return best;}
  function ringNow(){if(PL&&CAM){PL.ring(foot[0],foot[1],0.013,T);setTimeout(function(){if(PL)PL.ring(foot[0],foot[1],0.008,T+0.36);},360);}}
  function draw(t){if(!dcv)return;if(!gl&&!init())return;var dt=t-T;T=t;if(dt<0||dt>0.2)dt=0.033;if(!drag){spinV+=((over?0.02:0.12)-spinV)*0.05;spin+=spinV*dt;}press*=0.9;
    var r=dcv.getBoundingClientRect(),dd=Math.min(1.25,W.devicePixelRatio||1),cw=Math.round(r.width*dd),ch=Math.round(r.height*dd);if(cw<4||ch<4)return;if(dcv.width!==cw||dcv.height!==ch){dcv.width=cw;dcv.height=ch;}
    F=frameOf(t);var key=pal()+(night()?"_night":"_day"),P=PAL[key];gl.viewport(0,0,cw,ch);gl.useProgram(pr);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);
    gl.uniform2f(u("uRes"),cw,ch);gl.uniform1f(u("uT"),t);gl.uniform1f(u("uSpin"),spin);gl.uniform1f(u("uYaw"),F.yaw);gl.uniform1f(u("uTilt"),F.tilt);gl.uniform1f(u("uNight"),night()?1:0);gl.uniform1f(u("uHi"),hi);gl.uniform1f(u("uPress"),press);
    for(var k in P)gl.uniform3fv(u(k),P[k]);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    if(PL){if(lookKey!==key){lookKey=key;PL.look(night(),pal(),night());}if(!shored&&HIMG&&HIMG.ok){PL.setShore(HIMG,{x:0,z:0,eyeUp:9,near0:900});shored=true;}
      layout();if(CAM&&shored){PL.setMedal(dcv);var hr=host.getBoundingClientRect(),w2=projectP(CAM,CAM.medFoot);PL.medal({cx:r.left-hr.left+r.width/2,cy:r.top-hr.top+r.height/2,r:r.width/2,rh:r.height/2,wy:w2[1],k:22,a:night()?0.7:0.6});
        if(!still()&&t-lastRing>7){lastRing=t;PL.ring(foot[0],foot[1],0.009,t);}PL.draw(t);}}
    if(hi>=0){var st=STAMPS.filter(function(s){return s.tool===hi;})[0];if(st){var q=toScreen(F,st.x,st.y,r.width,r.height),ob=dcv.parentNode.parentNode.getBoundingClientRect(),tl=HEADS[hi];
      lab.querySelector("b").textContent=tl.name;lab.querySelector("small").textContent=kept(tl)?"Kept on this computer":"Press to see how to get it";lab.style.left=(r.left-ob.left+q[0])+"px";lab.style.top=(r.top-ob.top+q[1]-36)+"px";lab.style.opacity="1";}}
    else if(lab)lab.style.opacity="0";}
  return {mount:mount,draw:draw,busy:function(){return press>0.02||!!drag||Math.abs(spinV)>0.5;}};})();

/* ---------------- shown, hidden ---------------- */
function seen(){if(!sec)return;if(sec.classList.contains("active")){if(!built)build();refresh();wake();}}
function start(){if(!(W.IngStudios&&IngStudios.kit)&&!phx()&&W.__ingParts&&("p290" in W.__ingParts)&&(start.n=(start.n||0)+1)<25){setTimeout(start,400);return;}  /* 8.44: wait for the studios kit only where its module is in the page (the Gift edition leaves it out, and its Opes key came 10 s late) */navKey();section();
  try{new MutationObserver(seen).observe(section(),{attributes:true,attributeFilter:["class"]});}catch(e){}
  try{var d=D.querySelector(".dock");if(d)new MutationObserver(function(){if(!D.querySelector('.nav-btn[data-page="instrumenta"]'))navKey();}).observe(d,{childList:true});}catch(e){}
  seen();}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",function(){setTimeout(start,0);});else setTimeout(start,0);
W.IngInstrumenta={open:function(){try{W.go("instrumenta");}catch(e){}},state:function(){return {built:built,tab:S.tab,sel:S.sel,app:hasApp(),kept:PROGS.filter(kept).map(function(t){return t.id;})};},
  select:function(id){var t=byId(id);if(!t)return;S.tab=t.kind;S.sel=id;shelf();detail();},refresh:refresh,
  made:function(size){X9.open=null;X9.pick=size&&SIZE9[size]?{size:size,tpl:"temple"}:null;gallery();setTimeout(function(){pulse($("ins9Made"));},120);},
  work:function(id){openWork9(id);},works:function(){return {n:(X9.w||[]).length,open:X9.open&&X9.open.work?X9.open.work.id:null,pick:X9.pick?X9.pick.size:null,queue:X9.q?(X9.q.jobs||[]).length:0};},
  library:function(){return {kind:LIB.kind,loaded:!!LIB.list,count:LIB.list?LIB.list.length:0,found:LIB.list?libFound().length:0,busy:LIB.busy,why:LIB.why,pick:LIB.pick?LIB.pick.id:null};}};
})();
;try{window.__ingParts["p433"]="running";}catch(_){}
</script>
