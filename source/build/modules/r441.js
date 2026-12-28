<style id="r441-css">
/* ============ R441 · THE LANGUAGE IN THE TOP BAR, UNDER ITS FLAG (Ingenium 8.40, Phaistos 3.32, 8 December 2026) ============
   Her words (8 December 2026): "I want you to add it to the top bar of both Ingenium and Phaistos with the flat emoji or some combination
   of the way it done on Clavis' menu panel since Ingenium's and Phaistos' languages are set to expand to at least 7 languages and
   counting"; and, the same day: "The language chooser for both Ingenium and Phaistos need to be moved to the top bar under the little flag
   emoji the same way it is done on Carpe Diem or some mixture of how it is done on Clavis but with room to grow since I am expecting both
   apps to be translated to at least 7 languages."
   So the language is chosen in the top bar, as Carpe Diem chooses it: a small key, last on the bar, carrying the flag of the language in
   use. Pressed, it opens a panel in the top bar's own dress (the Who answers panel's, .wa-pop), as Clavis's menu lists its languages: the
   globe and the word Language, then every language the app carries, each a raised key with its flag and its name in its own words (and,
   under it, its name in the language in use). The list grows by itself as languages are added (lang/languages.json): one column for up to
   four, two from five, three from ten. The flags are flat drawings carried in the page, not the system's emoji, so they look the same on a
   Mac, on Windows (which draws no flags of its own) and on a tablet. The chosen language is the seated key, filled as a chosen key is
   (Ingenium's amethyst, Phaistos's gold), with a tick. The Settings card that held the chooser since 8.39 (modules/r434.js) is gone.
   8.45: the flags are lent to the door's own flag key (modules/r444.js), so a language looks the same at the door and in the app.
   ============ THE LIST REDRAWN, AND THE DOORS OPEN IT (23 December 2026) ============
   Her words (23 December 2026): "I also really dislike the harsh intense gold colour that shades the selected language, it looks bad and
   the entire panel feels stiff and lack luster, please redesign it and give it the right animations to match the rest of the apps, this
   is for both Ingenium and Phaistos." And, the same day: "I want the introduction doors for Ingenium and Phaistos to have the language
   drop down panel instead of just having the flags change when I click on it. It needs to become more seamless and not have non-English
   speakers taking ages to continously keep on clicking until they find their spoken language."
   So the list is drawn as the chat box's own panels are (modules/r442.js, her words of 8 December 2026): it pops out of its key with the
   Effort panel's spring, its rows come in one after another, and each row is calm at rest and rises under the pointer on a face of light
   lavender (in Phaistos, the palette's own pastel), sinking when pressed. The chosen language is no longer a solid fill: it sits on a soft
   seat of the same light shade, and when another is chosen the seat glides to it, its tick draws itself, the list says its words in the new
   language for a moment, and closes. One column, every language at a glance, each in its own words with its name in the language in use
   beneath; two columns once the app carries more than eight. Typing a letter finds a language (D for Deutsch, K for Kreyòl). The flags in
   every key turn like a coin when the language changes. The doors' flags (modules/r444.js) open this same list, rising from the door's
   corner, so nobody presses round the languages one by one. Day and Night each have their own steps, and each Phaistos palette its own
   pastel by Day and its own tint by Night; no gold fill anywhere. Under Minimal motion nothing moves. */
#topTools .cl-key.ing-lk{padding:0 7px;gap:0;min-width:0;perspective:120px}
#topTools .cl-key.ing-lk .ing-flag{width:19px;height:13px;border-radius:2.5px}
.ing-flag{display:inline-block;flex:0 0 auto;width:22px;height:15px;border-radius:3px;overflow:hidden;vertical-align:middle;
  box-shadow:0 0 0 .6px rgba(20,24,40,.24),0 1px 1.5px rgba(20,24,40,.16)}
.ing-flag img{display:block;width:100%;height:100%;margin:0;border:0;pointer-events:none;-webkit-user-drag:none;user-select:none}
.ing-flag.ing-flag-globe{box-shadow:none;border-radius:0;color:var(--ink-2,currentColor)}
.ing-flag.ing-flag-globe svg{display:block;width:100%;height:100%}
body[data-theme="night"] .ing-flag{box-shadow:0 0 0 .6px rgba(255,255,255,.22),0 1px 2px rgba(0,0,0,.4)}
/* every flag key (the top bar's, the door's, the terms'): the flag lifts under the pointer, and turns like a coin when the language changes */
.ing-lk .ing-flag,.ing-dl-key .ing-flag{transition:transform .3s cubic-bezier(.34,1.35,.64,1);backface-visibility:hidden}
.ing-lk:hover .ing-flag,.ing-dl-key:hover .ing-flag{transform:translateY(-1px) scale(1.08)}
.ing-lk:active .ing-flag,.ing-dl-key:active .ing-flag{transform:translateY(.5px) scale(.96)}
.ing-lk.lp-turn .ing-flag,.ing-dl-key.lp-turn .ing-flag{animation:lpTurn .44s cubic-bezier(.3,.7,.3,1)}
@keyframes lpTurn{0%{transform:rotateY(0deg) scale(1)}44%{transform:rotateY(88deg) scale(.92)}56%{transform:rotateY(-88deg) scale(.92)}100%{transform:rotateY(0deg) scale(1)}}

/* ---------- the list: its own face, by Day and by Night ---------- */
#ingLangPop{--lp-bg:#ffffff;--lp-edge:rgba(34,26,46,.10);
  --lp-shadow:0 1px 0 rgba(40,22,68,.05),0 6px 14px rgba(40,22,68,.08),0 22px 48px -10px rgba(40,22,68,.30);
  --lp-ink:#221a2e;--lp-sub:#625a70;--lp-hush:#6b6478;--lp-icon:#6a3fb5;
  --lp-hover:linear-gradient(180deg,#f8f4fe,#f0e9fb);
  --lp-lift:inset 0 -1.5px 0 rgba(40,22,68,.08),0 2px 0 rgba(40,22,68,.12),0 6px 12px rgba(40,22,68,.10);
  --lp-press:0 1px 0 rgba(40,22,68,.16);
  --lp-seat:linear-gradient(180deg,#efe7fb,#e8def9);--lp-seat-edge:inset 0 1px 2px rgba(64,32,120,.13),inset 0 0 0 1px rgba(106,63,181,.17);
  --lp-on-ink:#30205a;--lp-on-sub:#5b4a80;--lp-tick:#6a3fb5;--lp-rule:rgba(34,26,46,.08);--lp-ring:rgba(106,63,181,.55)}
body[data-theme="night"] #ingLangPop{--lp-bg:#221b2e;--lp-edge:rgba(205,184,240,.14);
  --lp-shadow:0 2px 0 rgba(0,0,0,.42),0 8px 18px rgba(0,0,0,.34),0 24px 52px -8px rgba(0,0,0,.62);
  --lp-ink:#f3eefb;--lp-sub:#bdb2d1;--lp-hush:#b3a8c8;--lp-icon:#cdb6f5;
  --lp-hover:linear-gradient(180deg,#3d3354,#342b49);
  --lp-lift:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -1.5px 0 rgba(0,0,0,.38),0 2px 0 rgba(0,0,0,.45),0 6px 12px rgba(0,0,0,.32);
  --lp-press:0 1px 0 rgba(0,0,0,.5);
  --lp-seat:linear-gradient(180deg,#3b2d5a,#33274f);--lp-seat-edge:inset 0 1px 2px rgba(0,0,0,.42),inset 0 0 0 1px rgba(201,179,240,.24);
  --lp-on-ink:#f7f2fe;--lp-on-sub:#d3c7e8;--lp-tick:#d2bdf6;--lp-rule:rgba(205,184,240,.10);--lp-ring:rgba(205,184,240,.6)}

#ingLangPop{position:fixed;z-index:430;box-sizing:border-box;width:var(--lp-w,292px);max-width:calc(100vw - 16px);max-height:min(600px,calc(100vh - 24px));
  overflow:auto;overscroll-behavior:contain;scrollbar-width:none;padding:6px 6px 7px;border-radius:16px;background:var(--lp-bg);
  border:1px solid var(--lp-edge);box-shadow:var(--lp-shadow);color:var(--lp-ink);text-align:left;
  font-family:var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif);transform-origin:top right;-webkit-tap-highlight-color:transparent}
#ingLangPop[hidden]{display:none}
#ingLangPop::-webkit-scrollbar{display:none}
#ingLangPop.lp-door{z-index:2147483600}
#ingLangPop.lp-open{animation:lpIn .3s cubic-bezier(.34,1.3,.64,1) both}
#ingLangPop.lp-up.lp-open{animation-name:lpUp}
#ingLangPop.lp-shut{animation:lpOut .15s cubic-bezier(.4,0,1,1) both;pointer-events:none}
#ingLangPop.lp-up.lp-shut{animation-name:lpUpOut}
@keyframes lpIn{from{opacity:0;transform:translateY(-8px) scale(.96)}to{opacity:1;transform:none}}
@keyframes lpUp{from{opacity:0;transform:translateY(8px) scale(.96)}to{opacity:1;transform:none}}
@keyframes lpOut{from{opacity:1;transform:none}to{opacity:0;transform:translateY(-5px) scale(.98)}}
@keyframes lpUpOut{from{opacity:1;transform:none}to{opacity:0;transform:translateY(5px) scale(.98)}}

#ingLangPop .ing-lp-head{display:flex;align-items:center;gap:8px;padding:8px 10px 2px}
#ingLangPop .ing-lp-globe{width:16px;height:16px;flex:0 0 auto;color:var(--lp-icon)}
#ingLangPop .ing-lp-title{font:650 13.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--lp-ink);letter-spacing:.005em}
#ingLangPop .ing-lp-say{margin:3px 10px 8px;font:500 11.5px/1.4 var(--sans,system-ui,sans-serif);color:var(--lp-hush)}
#ingLangPop.lp-door .ing-lp-say,#ingLangPop.lp-door .ing-lp-foot{display:none}
#ingLangPop.lp-door .ing-lp-head{padding-bottom:7px}
#ingLangPop .ing-lp-grid{position:relative;display:grid;grid-template-columns:repeat(var(--cols,1),minmax(0,1fr));gap:2px 6px;padding:0 1px}
#ingLangPop .ing-lp-seat{position:absolute;left:0;top:0;z-index:0;width:0;height:0;border-radius:11px;background:var(--lp-seat);box-shadow:var(--lp-seat-edge);
  pointer-events:none;opacity:0;transition:transform .42s cubic-bezier(.34,1.22,.64,1),width .3s ease,height .3s ease,opacity .2s ease;
  animation:lpRow .36s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i,0) * 24ms + 40ms)}
#ingLangPop.lp-up .ing-lp-seat{animation-name:lpRowUp}
#ingLangPop .ing-lp-row{position:relative;z-index:1;display:flex;align-items:center;gap:11px;width:100%;min-height:48px;margin:0;padding:7px 12px 7px 10px;
  box-sizing:border-box;border:0;border-radius:11px;background:transparent;color:var(--lp-ink);text-align:left;font:600 14px/1.25 var(--sans,system-ui,sans-serif);
  cursor:pointer;-webkit-tap-highlight-color:transparent;
  transition:transform .24s cubic-bezier(.34,1.45,.64,1),box-shadow .22s ease,background .18s ease,color .14s ease;
  animation:lpRow .36s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i,0) * 24ms + 40ms)}
#ingLangPop.lp-up .ing-lp-row{animation-name:lpRowUp}
@keyframes lpRow{from{opacity:0;translate:0 7px}to{opacity:1;translate:0 0}}
@keyframes lpRowUp{from{opacity:0;translate:0 -7px}to{opacity:1;translate:0 0}}
/* calm at rest; under the pointer (or the keyboard) it rises on its light face; pressed, it sinks */
#ingLangPop .ing-lp-row:hover,#ingLangPop .ing-lp-row:focus-visible{background:var(--lp-hover);transform:translateY(-2px);box-shadow:var(--lp-lift);outline:none}
#ingLangPop .ing-lp-row:focus-visible{box-shadow:var(--lp-lift),0 0 0 2px var(--lp-ring)}
#ingLangPop .ing-lp-row:active,#ingLangPop .ing-lp-row.ing-lp-down{transform:translateY(1px);box-shadow:var(--lp-press);transition-duration:.08s}
#ingLangPop .ing-lp-row:focus{outline:none}
/* the chosen one sits on its seat: it does not rise, its flag still leans */
#ingLangPop .ing-lp-row[aria-selected="true"]{color:var(--lp-on-ink)}
#ingLangPop .ing-lp-row[aria-selected="true"]:hover,#ingLangPop .ing-lp-row[aria-selected="true"]:active,#ingLangPop .ing-lp-row[aria-selected="true"].ing-lp-down{background:transparent;transform:none;box-shadow:none}
#ingLangPop .ing-lp-row[aria-selected="true"]:focus-visible{background:transparent;transform:none;box-shadow:0 0 0 2px var(--lp-ring)}
#ingLangPop .ing-lp-row .ing-flag{width:24px;height:16px;border-radius:3.5px;transition:transform .32s cubic-bezier(.34,1.45,.64,1)}
#ingLangPop .ing-lp-row:hover .ing-flag,#ingLangPop .ing-lp-row:focus-visible .ing-flag{transform:translateY(-1px) rotate(-6deg) scale(1.07)}
#ingLangPop .ing-lp-row:active .ing-flag{transform:scale(.95)}
#ingLangPop .ing-lp-txt{display:flex;flex-direction:column;min-width:0;flex:1 1 auto}
#ingLangPop .ing-lp-n{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#ingLangPop .ing-lp-e{margin-top:1px;font-weight:500;font-size:11.5px;color:var(--lp-sub);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#ingLangPop .ing-lp-e:empty{display:none}
#ingLangPop .ing-lp-row[aria-selected="true"] .ing-lp-e{color:var(--lp-on-sub)}
/* the tick draws itself when its language is chosen */
#ingLangPop .ing-lp-tick{flex:0 0 auto;width:18px;height:18px;margin-left:auto;color:var(--lp-tick);opacity:0;transform:scale(.6);
  transition:opacity .2s ease,transform .32s cubic-bezier(.34,1.5,.64,1)}
#ingLangPop .ing-lp-tick svg{display:block;width:100%;height:100%}
#ingLangPop .ing-lp-tick path{stroke-dasharray:15;stroke-dashoffset:15;transition:stroke-dashoffset .34s cubic-bezier(.65,0,.35,1) .08s}
#ingLangPop .ing-lp-row[aria-selected="true"] .ing-lp-tick{opacity:1;transform:none}
#ingLangPop .ing-lp-row[aria-selected="true"] .ing-lp-tick path{stroke-dashoffset:0}
#ingLangPop .ing-lp-foot{margin:8px 10px 2px;padding-top:8px;border-top:1px solid var(--lp-rule);font:500 10.5px/1.45 var(--sans,system-ui,sans-serif);color:var(--lp-hush)}

/* calm and Minimal motion: nothing moves */
@media (prefers-reduced-motion:reduce){#ingLangPop.lp-open,#ingLangPop.lp-shut,#ingLangPop .ing-lp-row,#ingLangPop .ing-lp-seat{animation:none}
  #ingLangPop .ing-lp-row,#ingLangPop .ing-lp-seat,#ingLangPop .ing-lp-tick,#ingLangPop .ing-lp-tick path,#ingLangPop .ing-lp-row .ing-flag,.ing-lk .ing-flag,.ing-dl-key .ing-flag{transition:none}
  #ingLangPop .ing-lp-row:hover,#ingLangPop .ing-lp-row:focus-visible{transform:none}.ing-lk.lp-turn .ing-flag,.ing-dl-key.lp-turn .ing-flag{animation:none}}
body[data-motion="minimal"] #ingLangPop.lp-open,body.calm #ingLangPop.lp-open,body[data-motion="minimal"] #ingLangPop .ing-lp-row,body.calm #ingLangPop .ing-lp-row,
body[data-motion="minimal"] #ingLangPop .ing-lp-seat,body.calm #ingLangPop .ing-lp-seat{animation:none}
body[data-motion="minimal"] #ingLangPop .ing-lp-row,body[data-motion="minimal"] #ingLangPop .ing-lp-seat,body[data-motion="minimal"] #ingLangPop .ing-lp-tick,
body[data-motion="minimal"] #ingLangPop .ing-lp-tick path,body[data-motion="minimal"] #ingLangPop .ing-lp-row .ing-flag{transition:none}
body[data-motion="minimal"] #ingLangPop .ing-lp-row:hover,body[data-motion="minimal"] #ingLangPop .ing-lp-row:focus-visible{transform:none}
body[data-motion="minimal"] .ing-lk.lp-turn .ing-flag,body[data-motion="minimal"] .ing-dl-key.lp-turn .ing-flag{animation:none}

/* ---------- Phaistos: its palette's pastel by Day (Light blue or Blush), its own tint by Night; never a gold fill ---------- */
html[data-phx-metal] #ingLangPop{--lp-edge:rgba(40,80,130,.12);
  --lp-shadow:0 1px 0 rgba(20,40,70,.05),0 6px 14px rgba(20,40,70,.08),0 22px 48px -10px rgba(20,40,70,.28);
  --lp-ink:#22262c;--lp-sub:#56606d;--lp-hush:#5f6873;--lp-icon:#2f6a9c;
  --lp-hover:linear-gradient(180deg,#f4f8fd,#eaf2fa);--lp-lift:inset 0 -1.5px 0 rgba(20,50,90,.08),0 2px 0 rgba(20,50,90,.12),0 6px 12px rgba(20,50,90,.10);
  --lp-press:0 1px 0 rgba(20,50,90,.16);
  --lp-seat:linear-gradient(180deg,#e8f1fa,#dfeaf6);--lp-seat-edge:inset 0 1px 2px rgba(20,60,110,.12),inset 0 0 0 1px rgba(47,106,156,.20);
  --lp-on-ink:#1b3654;--lp-on-sub:#45607e;--lp-tick:#2f6a9c;--lp-rule:rgba(40,80,130,.10);--lp-ring:rgba(47,106,156,.55)}
html[data-phx-pal="blush"][data-phx-metal] #ingLangPop{--lp-edge:rgba(140,60,80,.12);
  --lp-shadow:0 1px 0 rgba(70,20,30,.05),0 6px 14px rgba(70,20,30,.08),0 22px 48px -10px rgba(70,20,30,.26);
  --lp-ink:#2a2224;--lp-sub:#6a5559;--lp-hush:#6f5d61;--lp-icon:#b5485f;
  --lp-hover:linear-gradient(180deg,#fef5f7,#fbeaee);--lp-lift:inset 0 -1.5px 0 rgba(90,25,40,.08),0 2px 0 rgba(90,25,40,.12),0 6px 12px rgba(90,25,40,.10);
  --lp-press:0 1px 0 rgba(90,25,40,.16);
  --lp-seat:linear-gradient(180deg,#fbebef,#f7e0e6);--lp-seat-edge:inset 0 1px 2px rgba(110,30,50,.12),inset 0 0 0 1px rgba(181,72,95,.20);
  --lp-on-ink:#561d2c;--lp-on-sub:#7a4753;--lp-tick:#a53f56;--lp-rule:rgba(140,60,80,.10);--lp-ring:rgba(181,72,95,.55)}
/* by Night: navy (Light blue) and wine (Blush), each with its pastel for the tick */
html[data-phx-metal] body[data-theme="night"] #ingLangPop{--lp-bg:#0e2147;--lp-edge:rgba(156,195,230,.16);
  --lp-shadow:0 2px 0 rgba(0,4,14,.45),0 8px 18px rgba(0,4,14,.36),0 24px 52px -8px rgba(0,4,14,.62);
  --lp-ink:#eef3fa;--lp-sub:#b6c5d9;--lp-hush:#a9b9cf;--lp-icon:#a9c8ea;
  --lp-hover:linear-gradient(180deg,#1a3566,#152d58);--lp-lift:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -1.5px 0 rgba(0,0,0,.36),0 2px 0 rgba(0,4,14,.45),0 6px 12px rgba(0,4,14,.32);
  --lp-press:0 1px 0 rgba(0,4,14,.5);
  --lp-seat:linear-gradient(180deg,#1d3d72,#183466);--lp-seat-edge:inset 0 1px 2px rgba(0,4,14,.42),inset 0 0 0 1px rgba(156,195,230,.28);
  --lp-on-ink:#f4f8fd;--lp-on-sub:#c9d7e8;--lp-tick:#a9c8ea;--lp-rule:rgba(156,195,230,.12);--lp-ring:rgba(169,200,234,.6)}
html[data-phx-pal="blush"][data-phx-metal] body[data-theme="night"] #ingLangPop{--lp-bg:#2a0509;--lp-edge:rgba(234,182,195,.14);
  --lp-shadow:0 2px 0 rgba(10,0,2,.45),0 8px 18px rgba(10,0,2,.36),0 24px 52px -8px rgba(10,0,2,.62);
  --lp-ink:#f8f0f0;--lp-sub:#dcc6c9;--lp-hush:#d0b7ba;--lp-icon:#eab6c3;
  --lp-hover:linear-gradient(180deg,#3f0c13,#35090f);--lp-lift:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1.5px 0 rgba(0,0,0,.36),0 2px 0 rgba(10,0,2,.45),0 6px 12px rgba(10,0,2,.32);
  --lp-press:0 1px 0 rgba(10,0,2,.5);
  --lp-seat:linear-gradient(180deg,#4c111b,#410d16);--lp-seat-edge:inset 0 1px 2px rgba(10,0,2,.42),inset 0 0 0 1px rgba(234,182,195,.26);
  --lp-on-ink:#fbf3f4;--lp-on-sub:#e6d0d4;--lp-tick:#eab6c3;--lp-rule:rgba(234,182,195,.12);--lp-ring:rgba(234,182,195,.6)}
</style>
<script>
(function r441(){"use strict";
var W=window,D=document;if(W.__r441)return;W.__r441=1;
var L=W.IngLang;if(!L||typeof L.langs!=="function")return;
function phx(){return !!D.getElementById("phaistos-run")||!!W.__phaistos;}
function T(s){try{return L.t(s);}catch(e){return s;}}
function snd(r,o){try{if(W.IngSound&&IngSound.play)IngSound.play(r,o||{});}catch(e){}}
function reduced(){try{return W.matchMedia("(prefers-reduced-motion: reduce)").matches||D.body.getAttribute("data-motion")==="minimal"||D.body.classList.contains("calm");}catch(e){return false;}}

/* ---------- the flags, flat, each its own small drawing (a country's flag for each language, as Carpe Diem shows them) ---------- */
var F={
  "en-US":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40"><rect width="60" height="40" fill="#fff"/><rect y="0.0" width="60" height="3.077" fill="#B22234"/><rect y="6.154" width="60" height="3.077" fill="#B22234"/><rect y="12.308" width="60" height="3.077" fill="#B22234"/><rect y="18.462" width="60" height="3.077" fill="#B22234"/><rect y="24.615" width="60" height="3.077" fill="#B22234"/><rect y="30.769" width="60" height="3.077" fill="#B22234"/><rect y="36.923" width="60" height="3.077" fill="#B22234"/><rect width="24.0" height="21.538" fill="#3C3B6E"/><path d="M1.99 2.16h.01M5.97 2.16h.01M9.95 2.16h.01M13.93 2.16h.01M17.91 2.16h.01M21.88 2.16h.01M3.98 4.32h.01M7.96 4.32h.01M11.94 4.32h.01M15.92 4.32h.01M19.89 4.32h.01M1.99 6.48h.01M5.97 6.48h.01M9.95 6.48h.01M13.93 6.48h.01M17.91 6.48h.01M21.88 6.48h.01M3.98 8.64h.01M7.96 8.64h.01M11.94 8.64h.01M15.92 8.64h.01M19.89 8.64h.01M1.99 10.8h.01M5.97 10.8h.01M9.95 10.8h.01M13.93 10.8h.01M17.91 10.8h.01M21.88 10.8h.01M3.98 12.96h.01M7.96 12.96h.01M11.94 12.96h.01M15.92 12.96h.01M19.89 12.96h.01M1.99 15.12h.01M5.97 15.12h.01M9.95 15.12h.01M13.93 15.12h.01M17.91 15.12h.01M21.88 15.12h.01M3.98 17.28h.01M7.96 17.28h.01M11.94 17.28h.01M15.92 17.28h.01M19.89 17.28h.01M1.99 19.44h.01M5.97 19.44h.01M9.95 19.44h.01M13.93 19.44h.01M17.91 19.44h.01M21.88 19.44h.01" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/></svg>',
  en:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40"><clipPath id="c"><path d="M30,20h30v20zv20h-30zh-30v-20zv-20h30z"/></clipPath><rect width="60" height="40" fill="#012169"/><path d="M0,0L60,40M60,0L0,40" stroke="#fff" stroke-width="8"/><path d="M0,0L60,40M60,0L0,40" clip-path="url(#c)" stroke="#C8102E" stroke-width="5.4"/><path d="M30,0v40M0,20h60" stroke="#fff" stroke-width="13.3"/><path d="M30,0v40M0,20h60" stroke="#C8102E" stroke-width="8"/></svg>',
  fr:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="10" height="20" fill="#0055A4"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#EF4135"/></svg>',
  ht:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="10" fill="#00209F"/><rect y="10" width="30" height="10" fill="#D21034"/><rect x="10.4" y="6.3" width="9.2" height="7.4" fill="#fff"/><path d="M15 8c-1.7 0-2.8.8-3.1 1.6 1.1-.5 2.1-.6 3.1-.3 1-.3 2-.2 3.1.3C17.8 8.8 16.7 8 15 8z" fill="#016A16"/><rect x="14.7" y="9.1" width=".6" height="2.9" fill="#016A16"/><rect x="11.6" y="10.6" width="1.7" height="1.3" fill="#00209F"/><rect x="16.7" y="10.6" width="1.7" height="1.3" fill="#D21034"/><rect x="11.4" y="12" width="7.2" height="1.1" fill="#016A16"/></svg>',
  es:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/><rect x="7.3" y="6.6" width="5" height="1" rx=".4" fill="#AD1519"/><path d="M7.6 7.9h4.4v2.6c0 1.3-1 2.1-2.2 2.1s-2.2-.8-2.2-2.1z" fill="#AD1519"/><path d="M9.8 7.9h2.2v2.6c0 1.3-1 2.1-2.2 2.1z" fill="#C8B100"/></svg>',
  pt:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="20" fill="#009C3B"/><path d="M15 2.4 27.4 10 15 17.6 2.6 10z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.5" fill="#002776"/><path d="M10.7 9.1c3-.6 6.2-.1 8.8 1.6l-.3.8c-2.5-1.6-5.6-2.1-8.4-1.5z" fill="#fff"/></svg>',
  it:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="10" height="20" fill="#009246"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE2B37"/></svg>',
  nl:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="6.67" fill="#AE1C28"/><rect y="6.67" width="30" height="6.66" fill="#fff"/><rect y="13.33" width="30" height="6.67" fill="#21468B"/></svg>',
  de:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><rect width="30" height="6.67" fill="#000"/><rect y="6.67" width="30" height="6.66" fill="#DD0000"/><rect y="13.33" width="30" height="6.67" fill="#FFCE00"/></svg>'};
var GLOBE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.4 3.9 5.2 3.9 8.5s-1.3 6.1-3.9 8.5c-2.6-2.4-3.9-5.2-3.9-8.5s1.3-6.1 3.9-8.5z"/></svg>';
var TICK='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.4l3 3 6-6.6"/></svg>';
function flag(c){var s=D.createElement("span");s.className="ing-flag";s.setAttribute("aria-hidden","true");var svg=F[c];
  if(svg){var im=new Image();im.alt="";im.draggable=false;try{im.decoding="async";}catch(e){}im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg);s.appendChild(im);}
  else{s.classList.add("ing-flag-globe");s.innerHTML=GLOBE;}return s;}
function info(c){return L.info(c)||{c:c,n:c,e:c,h:c};}
/* 8.99 (28 December 2026): English comes in two forms, English (UK) and English (US) (her words: "British English and American
   English in every app's language chooser"). The list and the flag keys show which form is set (code()); every other part of the
   app asks for the language itself (lang(), "en" for both). Nine rows stay in one column, as the list she approved */
function lc(){try{return L.code?L.code():L.lang();}catch(e){return "en";}}
/* a key shows the flag of the language in use; when the language changes, the flag turns like a coin and is changed while edge on */
function setFlag(k,c){k.textContent="";k.appendChild(flag(c));k.setAttribute("lang",info(c).h||c);}
function flagKey(k){var c=lc();if(k.__lc===c)return;var first=k.__lc==null;k.__lc=c;
  var seen=false;try{seen=k.isConnected&&k.getClientRects().length>0;}catch(e){}
  if(first||!seen||reduced()){setFlag(k,c);return;}
  k.classList.remove("lp-turn");void k.offsetWidth;k.classList.add("lp-turn");clearTimeout(k.__lt1);clearTimeout(k.__lt2);
  k.__lt1=setTimeout(function(){setFlag(k,k.__lc);},190);
  k.__lt2=setTimeout(function(){k.classList.remove("lp-turn");},460);}

/* ---------- the key, last on the top bar ---------- */
function key(){var k=D.getElementById("ingLangKey");if(k)return k;var bar=D.getElementById("topTools");if(!bar)return null;
  k=D.createElement("button");k.type="button";k.className="cl-key ing-lk";k.id="ingLangKey";k.setAttribute("translate","no");
  bar.appendChild(k);wire(k);dress(k);return k;}
function dress(k){k=k||D.getElementById("ingLangKey");if(!k)return;var o=info(lc()),said=T("Language")+": "+o.n;flagKey(k);
  if(k.getAttribute("aria-label")!==said){k.setAttribute("aria-label",said);k.title=said;}}
/* the bar is drawn again now and then: the key is put back at its end */
function keep(){var k=key();if(!k)return;var bar=k.parentNode;if(bar&&bar.lastElementChild!==k)bar.appendChild(k);dress(k);}

/* ---------- the list, opened from any flag key: the top bar's, the door's, the terms' ---------- */
var KEYS=[],pop=null,grid=null,seat=null,title=null,say=null,foot=null,from=null,shutT=0,chooseT=[];
function wire(k){if(k.__lpw)return k;k.__lpw=1;if(KEYS.indexOf(k)<0)KEYS.push(k);
  k.setAttribute("aria-haspopup","dialog");k.setAttribute("aria-expanded","false");k.setAttribute("aria-controls","ingLangPop");
  k.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();if(isOpen()&&from===k)close(true);else open(k);});
  k.addEventListener("keydown",function(e){if((e.key==="ArrowDown"||e.key==="ArrowUp")&&!(isOpen()&&from===k)){e.preventDefault();open(k);}});
  return k;}
function isOpen(){return !!(pop&&!pop.hidden&&!pop.classList.contains("lp-shut"));}
function app(){return phx()?"Phaistos":"Ingenium";}
function words(){title.textContent=T("Language");
  say.textContent=T(app()+"'s words in the language you choose");
  /* 8.80 (24 December 2026): the line on native speakers is gone, at her word: "Please remove the " The translations other than
     English have not yet been read by a native speaker." line from the language panel, it is not necessary." */
  foot.textContent=T("Unless you choose one, "+app()+" speaks this device's own language when it has it.");}
function build(){if(pop&&pop.isConnected)return pop;
  pop=D.createElement("div");pop.id="ingLangPop";pop.setAttribute("role","dialog");pop.setAttribute("aria-labelledby","ingLangPopT");pop.setAttribute("translate","no");pop.hidden=true;
  var head=D.createElement("div");head.className="ing-lp-head";head.insertAdjacentHTML("beforeend",GLOBE.replace("<svg ",'<svg class="ing-lp-globe" '));
  title=D.createElement("div");title.className="ing-lp-title";title.id="ingLangPopT";head.appendChild(title);pop.appendChild(head);
  say=D.createElement("p");say.className="ing-lp-say";pop.appendChild(say);
  grid=D.createElement("div");grid.className="ing-lp-grid";grid.setAttribute("role","listbox");grid.setAttribute("aria-labelledby","ingLangPopT");pop.appendChild(grid);
  foot=D.createElement("p");foot.className="ing-lp-foot";pop.appendChild(foot);
  grid.addEventListener("keydown",nav);
  grid.addEventListener("pointerover",function(e){var r=e.target.closest&&e.target.closest(".ing-lp-row");if(!r||r===grid.__over||e.pointerType==="touch")return;grid.__over=r;snd("hover");});
  grid.addEventListener("pointerleave",function(){grid.__over=null;});
  grid.addEventListener("pointerdown",function(e){var r=e.target.closest&&e.target.closest(".ing-lp-row");if(!r||(e.button!=null&&e.button!==0))return;r.classList.add("ing-lp-down");snd("keys",{event:e});});
  ["pointerup","pointercancel","pointerleave"].forEach(function(n){grid.addEventListener(n,function(){[].forEach.call(grid.querySelectorAll(".ing-lp-down"),function(r){r.classList.remove("ing-lp-down");});});});
  D.body.appendChild(pop);return pop;}
/* the name under each: the language's name in the language in use, where the app knows it (in English, always) */
function second(o,cur){if(o.c===cur)return "";var e=o.e||"";if(!e)return "";if(/^en(-|$)/.test(cur))return e===o.n?"":e;
  try{if(L.has(e)){var t=L.t(e);return t&&t!==o.n?t:"";}}catch(x){}return "";}
function rows(){var cur=lc(),list=L.langs(),cols=list.length>9?2:1;grid.textContent="";grid.__over=null;
  grid.style.setProperty("--cols",String(cols));pop.style.setProperty("--lp-w",(cols>1?cols*236+18:292)+"px");
  seat=D.createElement("span");seat.className="ing-lp-seat";seat.setAttribute("aria-hidden","true");grid.appendChild(seat);
  list.forEach(function(o,i){var b=D.createElement("button");b.type="button";b.className="ing-lp-row";b.setAttribute("role","option");b.setAttribute("data-lang",o.c);
    b.setAttribute("lang",o.h||o.c);b.setAttribute("translate","no");b.setAttribute("aria-selected",o.c===cur?"true":"false");b.tabIndex=o.c===cur?0:-1;b.style.setProperty("--i",String(i));
    b.__find=[o.n,o.e||""].map(plain);
    b.appendChild(flag(o.c));var tx=D.createElement("span");tx.className="ing-lp-txt";var n=D.createElement("span");n.className="ing-lp-n";n.textContent=o.n;tx.appendChild(n);
    var e=D.createElement("span");e.className="ing-lp-e";tx.appendChild(e);b.appendChild(tx);
    var tk=D.createElement("span");tk.className="ing-lp-tick";tk.innerHTML=TICK;b.appendChild(tk);
    b.addEventListener("click",function(){choose(o.c);});
    grid.appendChild(b);});
  subs();}
/* the second names, in the language in use (also while the list says its words in a newly chosen language) */
function subs(){var cur=lc(),ci=info(cur);if(!grid)return;
  [].forEach.call(grid.querySelectorAll(".ing-lp-row"),function(b){var e=b.querySelector(".ing-lp-e");if(!e)return;var t=second(info(b.getAttribute("data-lang")),cur);
    if(e.textContent!==t)e.textContent=t;e.setAttribute("lang",ci.h||cur);});}
function plain(s){try{return String(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();}catch(e){return String(s||"").toLowerCase();}}
/* the seat lies under the chosen row; it glides when the choice changes */
function placeSeat(glide){if(!seat)return;var on=grid.querySelector('.ing-lp-row[aria-selected="true"]');if(!on){seat.style.opacity="0";return;}
  if(!glide){var rs=[].slice.call(grid.querySelectorAll(".ing-lp-row"));seat.style.setProperty("--i",String(Math.max(0,rs.indexOf(on))));}
  if(!glide||reduced())seat.style.transition="none";
  seat.style.width=on.offsetWidth+"px";seat.style.height=on.offsetHeight+"px";seat.style.transform="translate("+on.offsetLeft+"px,"+on.offsetTop+"px)";seat.style.opacity="1";
  if(!glide||reduced()){void seat.offsetWidth;seat.style.transition="";}}
/* beside the key that opened it: below it when there is room, else above it (the doors' corners), never off the window */
function place(k){var r=k.getBoundingClientRect(),vw=W.innerWidth||D.documentElement.clientWidth,vh=W.innerHeight||D.documentElement.clientHeight;
  pop.style.maxHeight="";pop.style.visibility="hidden";pop.hidden=false;pop.classList.remove("lp-open","lp-shut");
  var h=pop.offsetHeight,w=pop.offsetWidth,below=vh-r.bottom-16,above=r.top-16,up=h>below&&above>below,room=up?above:below;
  if(h>room){pop.style.maxHeight=Math.max(180,Math.floor(room))+"px";h=pop.offsetHeight;}
  var top=up?Math.max(8,r.top-8-h):Math.min(vh-8-h,r.bottom+8),left=(r.left+r.width/2>vw/2)?r.right-w:r.left;
  left=Math.max(8,Math.min(vw-8-w,left));
  pop.style.top=Math.round(top)+"px";pop.style.left=Math.round(left)+"px";pop.style.right="auto";pop.classList.toggle("lp-up",up);
  pop.style.transformOrigin=Math.round(Math.max(12,Math.min(w-12,r.left+r.width/2-left)))+"px "+(up?"100%":"0");
  pop.style.visibility="";}
function open(k){k=k||D.getElementById("ingLangKey")||KEYS[0];if(!k)return;build();clearTimeout(shutT);chooseT.forEach(clearTimeout);chooseT=[];
  from=k;var door=!!(k.closest&&(k.closest("#introDoor")||k.closest(".tg-veil")||k.closest("#sioStage")));pop.classList.toggle("lp-door",door);
  words();rows();place(k);placeSeat(false);
  if(!reduced()){void pop.offsetWidth;pop.classList.add("lp-open");}
  KEYS.forEach(function(x){x.setAttribute("aria-expanded",x===k?"true":"false");});snd("cards");
  setTimeout(function(){var on=grid.querySelector('[aria-selected="true"]')||grid.querySelector(".ing-lp-row");if(on&&isOpen())try{on.focus({preventScroll:true});}catch(e){on.focus();}
    if(on&&on.scrollIntoView)try{on.scrollIntoView({block:"nearest"});}catch(e){}},40);}
function close(back){if(!pop||pop.hidden)return;var k=from;chooseT.forEach(clearTimeout);chooseT=[];KEYS.forEach(function(x){x.setAttribute("aria-expanded","false");});
  if(back&&k&&k.isConnected)try{k.focus({preventScroll:true});}catch(e){}
  if(reduced()||pop.classList.contains("lp-shut")){pop.hidden=true;pop.classList.remove("lp-open","lp-shut");return;}
  pop.classList.remove("lp-open");void pop.offsetWidth;pop.classList.add("lp-shut");clearTimeout(shutT);
  shutT=setTimeout(function(){pop.hidden=true;pop.classList.remove("lp-shut");},160);}
/* a choice: the seat glides to it and its tick draws itself; the app takes the language; the list says its words in it, and closes */
function choose(c){var was=lc();if(!grid||!isOpen()){if(c!==was)try{L.set(c);}catch(e){}return;}
  if(c===was){close(true);return;}
  [].forEach.call(grid.querySelectorAll(".ing-lp-row"),function(r){var on=r.getAttribute("data-lang")===c;r.setAttribute("aria-selected",on?"true":"false");r.tabIndex=on?0:-1;});
  placeSeat(true);snd("confirm");
  var q=reduced();
  chooseT.push(setTimeout(function(){try{L.set(c);}catch(e){}},q?0:200));
  chooseT.push(setTimeout(function(){close(true);},q?150:640));}
var typed="",typedAt=0;
function nav(e){var rs=[].slice.call(grid.querySelectorAll(".ing-lp-row"));if(!rs.length)return;var i=rs.indexOf(D.activeElement),cols=parseInt(grid.style.getPropertyValue("--cols"),10)||1,j=-1;
  if(e.key==="ArrowDown")j=i<0?0:Math.min(rs.length-1,i+cols);else if(e.key==="ArrowUp")j=i<0?0:Math.max(0,i-cols);
  else if(e.key==="ArrowRight")j=i<0?0:Math.min(rs.length-1,i+1);else if(e.key==="ArrowLeft")j=i<0?0:Math.max(0,i-1);
  else if(e.key==="Home")j=0;else if(e.key==="End")j=rs.length-1;
  else if(e.key==="Tab"){e.preventDefault();close(true);return;}
  /* a letter finds a language by its own name or its English one (D: Deutsch; K: Kreyòl); the same letter again goes to the next */
  else if(e.key&&e.key.length===1&&/\S/.test(e.key)&&!e.ctrlKey&&!e.metaKey&&!e.altKey){var now=Date.now();typed=(now-typedAt>800?"":typed)+plain(e.key);typedAt=now;
    var from0=typed.length===1?i+1:Math.max(0,i);
    for(var n=0;n<rs.length;n++){var r=rs[(from0+n+rs.length)%rs.length];if(r.__find.some(function(f){return f.indexOf(typed)===0;})){j=rs.indexOf(r);break;}}}
  if(j>=0){e.preventDefault();rs.forEach(function(r,n){r.tabIndex=n===j?0:-1;});rs[j].focus();if(rs[j].scrollIntoView)try{rs[j].scrollIntoView({block:"nearest"});}catch(x){}}}
D.addEventListener("keydown",function(e){if(e.key==="Escape"&&isOpen()){e.stopPropagation();e.preventDefault();close(true);}},true);
D.addEventListener("pointerdown",function(e){if(!isOpen())return;var t=e.target;if(t&&t.closest&&(t.closest("#ingLangPop")||KEYS.some(function(k){return k.contains(t);})))return;close(false);},true);
W.addEventListener("resize",function(){if(isOpen()&&from&&from.isConnected){place(from);placeSeat(false);}else if(isOpen())close(false);});
W.addEventListener("ing-lang",function(){dress();KEYS=KEYS.filter(function(k){return k.isConnected;});KEYS.forEach(flagKey);if(isOpen()){words();subs();placeSeat(true);}});

/* ---------- start, and keep the key on the bar ---------- */
function start(){keep();var n=0,iv=setInterval(function(){keep();if(++n>=24)clearInterval(iv);},500);
  try{var bar=D.getElementById("topTools");if(bar)new MutationObserver(function(){var k=D.getElementById("ingLangKey");if(!k||k.parentNode!==bar||bar.lastElementChild!==k)keep();}).observe(bar,{childList:true});}catch(e){}}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
/* open(key) opens the list beside that key (the top bar's when none is given); key(k) makes any button a flag key that opens it */
W.IngLangKey={open:open,close:close,choose:choose,isOpen:isOpen,from:function(){return from;},key:function(k){wire(k);flagKey(k);return k;},flags:function(){return Object.keys(F);},flag:flag};
})();
</script>
