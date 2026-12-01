<style id="r428-css">
/* ============ R428 · THE BROWSER: EVERY SITE IN A TAB OF ITS OWN, INSIDE THE APP (Ingenium 8.22 and Phaistos 3.12, 1 December 2026) ============
   Her words (30 November 2026): "You also need to stop wasting my time and making me wait for the web browsers for Ingenium and Phaistos.
   I HAVE BEEN WAITING SINCE LAST NIGHT FOR THEM! I want them now!", and of what they must be: "Clavis parity", a private window, no
   trackers, encryption. This is the page's half of desktop/app_tabs_822.py: Clavis's own tab host (ing_tabs.py, carried whole from Clavis
   166) lays each site in a web view of its own inside the app's window, under this page's tab strip and address bar; the page asks
   through the tabs_* calls and hears through window.AppTabs.native, as Clavis's src/tabs.js does (Clavis builds 147 to 165). Drawn as the
   page she was shown on 30 November and 1 December: a raised card holding the tabs (a new tab and a private one at its end) and the
   address row (back, forward, reload, the start, the address with its lock, find, print and more); under it the view, where the start
   asks "Where to?".
   - A private tab keeps nothing (the Mac's store in memory only, Windows's InPrivate); the trackers are kept off every page (WebKit's own
     content rules on the Mac, Strict tracking prevention on Windows); every site is reached over its own checked certificate.
   - The history and the favourites stay on this device: in a store of their own (ingenium_browser), never in a backup or in Ingenium
     Cloud (r143's NEVER), sealed with the sign-in's keys while the sign-in is on (IngLock.sealText).
   - On the Mac the app's page lies clear over the site (the host's "float"): the page is see-through where the site shows, and the app is
     told where something of the page stands over it. On Windows a panel, a menu or a sheet over the site rests it under a still picture.
   - On a phone, a tablet or in a web browser there is no tab host: an address opens in the device's own browser, and the start says so.
   - Light on the device (her rule of 25 November): nothing here moves at rest; the watch on panels runs only while a site is shown.
   Phaistos (3.12) keeps the page in its own colours (phaistos/design.css): the class names below are the ones it dresses. */
/* 8.23: shown only when it is the page open (an id outweighs the app's .section{display:none}: 8.22 showed it above every page) */
#page-browser.active{display:flex;flex-direction:column;gap:14px;height:var(--wb-h,calc(100vh - 90px));min-height:440px}
#page-browser:not(.active){display:none !important}
#page-browser > .page-title,#page-browser > .lede{display:none !important}
#page-browser [hidden]{display:none !important}
#page-browser .wb-top{flex:0 0 auto;display:grid;gap:8px;padding:10px 12px 11px;border-radius:20px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f7f4fb));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 3px 0 rgba(96,62,150,.10),0 14px 28px rgba(60,34,110,.10)}
#page-browser .wb-strip{display:flex;align-items:center;gap:8px;min-height:38px;min-width:0}
#page-browser .wb-tabs{display:flex;align-items:center;gap:8px;flex:1 1 auto;min-width:0;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;padding:3px 2px 5px;margin:-3px 0 -5px}
#page-browser .wb-tabs::-webkit-scrollbar{display:none}
#page-browser .wb-row{display:flex;align-items:center;gap:8px;min-width:0}
#page-browser .wb-k{flex:0 0 auto;display:inline-grid;place-items:center;width:36px;height:36px;padding:0;margin:0;border-radius:11px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f4f0f9));color:var(--ink-1,#241a33);cursor:pointer;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 2px 0 rgba(96,62,150,.14),0 5px 10px rgba(60,34,110,.10);
  transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease;-webkit-tap-highlight-color:transparent}
#page-browser .wb-k svg{width:17px;height:17px;display:block}
#page-browser .wb-k:hover:not(:disabled){transform:translateY(-2px);box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 3px 0 rgba(96,62,150,.16),0 9px 16px rgba(60,34,110,.14)}
#page-browser .wb-k:active:not(:disabled){transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(40,22,68,.18),0 1px 0 rgba(96,62,150,.12);transition-duration:.06s}
#page-browser .wb-k:disabled{opacity:.4;cursor:default;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 1px 0 rgba(96,62,150,.08)}
#page-browser .wb-k[aria-pressed="true"]{box-shadow:inset 0 2px 4px rgba(40,22,68,.16),0 0 0 2px var(--accent,#6a3fb5)}
#page-browser .wb-k:focus-visible,#page-browser .wb-tm:focus-visible,#page-browser .wb-site:focus-visible,#page-browser .wb-chip:focus-visible{outline:2.5px solid var(--accent,#6a3fb5);outline-offset:2px}
/* the address */
#page-browser .wb-addr{position:relative;flex:1 1 auto;min-width:0;display:flex;align-items:center;gap:8px;height:36px;padding:0 6px 0 12px;border-radius:12px;
  border:1px solid var(--hairline,rgba(106,63,181,.14));background:linear-gradient(180deg,rgba(255,255,255,.75),rgba(246,242,251,.9));
  box-shadow:inset 0 1px 3px rgba(40,22,68,.10),0 1px 0 rgba(255,255,255,.8);overflow:hidden}
#page-browser .wb-addr:focus-within{box-shadow:inset 0 1px 3px rgba(40,22,68,.12),0 0 0 2px var(--accent,#6a3fb5)}
#page-browser .wb-in{flex:1 1 auto;min-width:0;height:100%;padding:0;margin:0;border:0;outline:0;background:transparent;box-shadow:none;color:var(--ink-1,#241a33);font:500 14.5px/1 var(--sans,system-ui,sans-serif)}
#page-browser .wb-in::placeholder{color:var(--ink-3,#7b7389);opacity:1}
#page-browser .wb-lock{flex:0 0 auto;display:inline-grid;place-items:center;width:18px;height:18px;color:#2f7a55}
#page-browser .wb-lock svg{width:15px;height:15px}
#page-browser .wb-lock.mask{color:var(--accent,#6a3fb5)}
#page-browser .wb-insecure{flex:0 0 auto;padding:3px 8px;border-radius:999px;font:600 11.5px/1 var(--sans,system-ui,sans-serif);color:#8a4b12;background:rgba(214,140,60,.16)}
#page-browser .wb-zoom{flex:0 0 auto;height:24px;padding:0 9px;border-radius:999px;border:1px solid var(--hairline,rgba(106,63,181,.14));background:linear-gradient(180deg,var(--card-hi,#fff),var(--card-lo,#f4f0f9));
  color:var(--ink-2,#4b4359);font:600 11.5px/1 var(--sans,system-ui,sans-serif);cursor:pointer;box-shadow:0 1px 0 rgba(96,62,150,.12)}
#page-browser .wb-star{flex:0 0 auto;display:inline-grid;place-items:center;width:28px;height:28px;padding:0;border:0;border-radius:9px;background:transparent;color:var(--ink-3,#7b7389);cursor:pointer;transition:transform .16s,color .16s}
#page-browser .wb-star svg{width:16px;height:16px}
#page-browser .wb-star:hover{transform:translateY(-1px);color:var(--ink-1,#241a33)}
#page-browser .wb-star[aria-pressed="true"]{color:#b8892c}
#page-browser .wb-star[aria-pressed="true"] svg path{fill:currentColor}
#page-browser .wb-prog{position:absolute;left:0;bottom:0;height:2px;width:0;background:var(--accent,#6a3fb5);border-radius:2px;transition:width .3s ease}
/* the tabs */
#page-browser .wb-tab{position:relative;flex:0 0 auto;display:inline-flex;align-items:center;max-width:236px;height:36px;padding:0 4px 0 0;border-radius:12px;
  border:1px solid var(--hairline,rgba(106,63,181,.14));background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f4f0f9));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 2px 0 rgba(96,62,150,.14),0 5px 10px rgba(60,34,110,.10);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-browser .wb-tab:hover{transform:translateY(-2px)}
#page-browser .wb-tab.on{box-shadow:inset 0 2px 4px rgba(40,22,68,.14),0 0 0 2px var(--accent,#6a3fb5)}
#page-browser .wb-tm{display:inline-flex;align-items:center;gap:8px;min-width:0;height:100%;padding:0 4px 0 9px;margin:0;border:0;border-radius:12px;background:transparent;box-shadow:none;
  color:var(--ink-1,#241a33);font:600 13px/1 var(--sans,system-ui,sans-serif);cursor:pointer}
#page-browser .wb-tt{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:150px}
#page-browser .wb-tab.priv .wb-tt::before{content:"";display:inline-block;width:6px;height:6px;margin:0 7px 1px 0;border-radius:50%;background:var(--accent,#6a3fb5);vertical-align:middle}
#page-browser .wb-ic{flex:0 0 auto;display:inline-grid;place-items:center;width:18px;height:18px;border-radius:5px;color:#fff;font:700 10.5px/1 var(--sans,system-ui,sans-serif);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 1px 1px rgba(20,10,40,.2)}
#page-browser .wb-fav,.wb-menu .wb-fav{flex:0 0 auto;width:17px;height:17px;border-radius:4px;object-fit:contain}
#page-browser .wb-tab.loading .wb-ic,#page-browser .wb-tab.loading .wb-fav{animation:wbBreath 1.1s ease-in-out infinite}
@keyframes wbBreath{50%{opacity:.45}}
#page-browser .wb-x{flex:0 0 auto;display:inline-grid;place-items:center;width:22px;height:22px;padding:0;margin:0;border:0;border-radius:7px;background:transparent;color:var(--ink-3,#7b7389);cursor:pointer;transition:background .14s,color .14s}
#page-browser .wb-x svg{width:12px;height:12px}
#page-browser .wb-x:hover{background:rgba(106,63,181,.10);color:var(--ink-1,#241a33)}
/* the find bar */
#page-browser .wb-find{display:flex;align-items:center;gap:8px;min-width:0}
#page-browser .wb-find[hidden]{display:none}
#page-browser .wb-find .wb-addr{flex:0 1 380px}
#page-browser .wb-fn{font:500 12.5px/1 var(--sans,system-ui,sans-serif);color:var(--ink-3,#7b7389);white-space:nowrap}
#page-browser .wb-find.none .wb-fn{color:#a2441f}
/* the view: the site's own web view lies here; the start and the history are drawn here when no site is shown */
#page-browser .wb-hole{position:relative;flex:1 1 auto;min-height:240px;border-radius:22px;border:1px solid var(--hairline,rgba(106,63,181,.14));overflow:hidden;
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f7f4fb));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 3px 0 rgba(96,62,150,.10),0 16px 32px rgba(60,34,110,.10)}
#page-browser .wb-snap{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:left top;display:none}
#page-browser .wb-hole.lowered .wb-snap[src]{display:block}
#page-browser .wb-start,#page-browser .wb-histv{position:absolute;inset:0;overflow-y:auto;overflow-x:hidden;scrollbar-width:none}
#page-browser .wb-start::-webkit-scrollbar,#page-browser .wb-histv::-webkit-scrollbar{display:none}
#page-browser .wb-start[hidden],#page-browser .wb-histv[hidden]{display:none}
#page-browser .wb-start{padding:52px 28px 34px;text-align:center}
#page-browser .wb-start h2{margin:0 0 12px;padding:0;border:0;font:600 clamp(32px,3.2vw,42px)/1.08 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--ink-1,#241a33)}
#page-browser .wb-start p.wb-lead{margin:0 auto 20px;max-width:62ch;font-size:16px;line-height:1.5;color:var(--ink-2,#4b4359)}
#page-browser .wb-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:0 auto 22px;max-width:980px}
#page-browser .wb-chip{display:inline-flex;align-items:center;padding:7px 15px;border-radius:999px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f4f0f9));color:var(--ink-1,#241a33);font:600 13.5px/1.2 var(--sans,system-ui,sans-serif);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 2px 0 rgba(96,62,150,.13),0 5px 10px rgba(60,34,110,.09);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease;cursor:default}
#page-browser .wb-chip:hover{transform:translateY(-2px);box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 3px 0 rgba(96,62,150,.15),0 9px 16px rgba(60,34,110,.13)}
#page-browser .wb-note{margin:0 auto;max-width:64ch;font-size:15px;line-height:1.55;color:var(--ink-3,#7b7389)}
#page-browser .wb-sec{max-width:1000px;margin:30px auto 0;text-align:left}
#page-browser .wb-sec h3{margin:0 0 12px;font:600 13px/1 var(--sans,system-ui,sans-serif);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3,#7b7389)}
#page-browser .wb-sites{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:12px}
#page-browser .wb-site{position:relative;display:flex;align-items:center;gap:10px;min-width:0;padding:11px 12px;border-radius:14px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f4f0f9));color:var(--ink-1,#241a33);text-decoration:none;font:600 13.5px/1.25 var(--sans,system-ui,sans-serif);cursor:pointer;text-align:left;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 2px 0 rgba(96,62,150,.13),0 5px 10px rgba(60,34,110,.09);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-browser .wb-site:hover{transform:translateY(-3px);box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 3px 0 rgba(96,62,150,.15),0 10px 18px rgba(60,34,110,.14)}
#page-browser .wb-site .wb-sn{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .wb-site small{display:block;font-weight:500;font-size:11.5px;color:var(--ink-3,#7b7389);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .wb-links{margin:28px auto 0;font-size:14px;color:var(--ink-3,#7b7389)}
#page-browser .wb-link{padding:0;margin:0 4px;border:0;background:none;box-shadow:none;color:var(--accent,#6a3fb5);font:600 14px/1.4 var(--sans,system-ui,sans-serif);cursor:pointer;text-decoration:underline;text-underline-offset:3px}
/* the history */
#page-browser .wb-histv{padding:26px 28px 30px}
#page-browser .wb-hh{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0 0 16px}
#page-browser .wb-hh h2{margin:0 auto 0 0;font:600 30px/1.1 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--ink-1,#241a33)}
#page-browser .wb-hq{width:min(320px,60vw);height:36px;padding:0 12px;border-radius:12px;border:1px solid var(--hairline,rgba(106,63,181,.14));background:rgba(255,255,255,.7);color:var(--ink-1,#241a33);font:500 14px/1 var(--sans,system-ui,sans-serif);box-shadow:inset 0 1px 3px rgba(40,22,68,.10)}
#page-browser .wb-wide{width:auto;padding:0 14px;font:600 13px/1 var(--sans,system-ui,sans-serif)}
#page-browser .wb-day{margin:18px 0 8px;font:600 12.5px/1 var(--sans,system-ui,sans-serif);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3,#7b7389)}
#page-browser .wb-hr{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:12px;transition:background .14s,transform .16s}
#page-browser .wb-hr:hover{background:rgba(106,63,181,.06);transform:translateX(3px)}
#page-browser .wb-hr .wb-site{flex:1 1 auto;padding:0;border:0;background:none;box-shadow:none;transform:none}
#page-browser .wb-hr time{flex:0 0 auto;font-size:12px;color:var(--ink-3,#7b7389)}
#page-browser .wb-empty{color:var(--ink-3,#7b7389);font-size:15px;line-height:1.55}
/* menus and the sheet, over the page */
.wb-menu{position:fixed;z-index:920;min-width:240px;max-width:min(380px,94vw);padding:6px;border-radius:14px;border:1px solid var(--hairline,rgba(106,63,181,.16));
  background:linear-gradient(180deg,var(--card-hi,#ffffff),var(--card-lo,#f7f4fb));color:var(--ink-1,#241a33);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 3px 0 rgba(96,62,150,.10),0 18px 36px rgba(40,22,68,.20)}
.wb-mi{display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;padding:9px 11px;margin:0;border:0;border-radius:9px;background:transparent;box-shadow:none;
  color:inherit;font:500 13.5px/1.2 var(--sans,system-ui,sans-serif);text-align:left;cursor:pointer;transition:background .12s,transform .14s}
.wb-mi:hover:not(:disabled),.wb-mi:focus-visible{background:rgba(106,63,181,.09);outline:0;transform:translateX(2px)}
.wb-mi:disabled{opacity:.42;cursor:default}
.wb-mi kbd{font:500 11.5px/1 var(--sans,system-ui,sans-serif);color:var(--ink-3,#7b7389)}
.wb-sep{height:1px;margin:5px 6px;border:0;background:var(--hairline,rgba(106,63,181,.14))}
.wb-veil{position:fixed;inset:0;z-index:910;background:rgba(30,18,52,.22)}
.wb-sheet{left:50%;top:50%;transform:translate(-50%,-50%);width:min(460px,92vw);padding:20px 22px 18px}
.wb-sheet h3{margin:0 0 6px;font:600 24px/1.15 var(--serif,"Cormorant Garamond",Georgia,serif)}
.wb-sheet p{margin:0 0 14px;font-size:13.5px;line-height:1.5;color:var(--ink-2,#4b4359)}
.wb-sheet label{display:flex;align-items:flex-start;gap:10px;margin:0 0 12px;font-size:14px;line-height:1.4;cursor:pointer}
.wb-sheet select{margin-left:auto;height:30px;border-radius:9px;border:1px solid var(--hairline,rgba(106,63,181,.16));background:var(--card-hi,#fff);color:inherit;font:500 13px/1 var(--sans,system-ui,sans-serif)}
.wb-sheet .wb-sk{display:flex;justify-content:flex-end;gap:10px;margin-top:16px}
/* night */
body[data-theme="night"] #page-browser .wb-addr{background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));box-shadow:inset 0 1px 3px rgba(0,0,0,.45),0 1px 0 rgba(255,255,255,.04)}
body[data-theme="night"] #page-browser .wb-hq{background:rgba(255,255,255,.04)}
body[data-theme="night"] #page-browser .wb-lock{color:#7fc79f}
body[data-theme="night"] #page-browser .wb-insecure{color:#f0b37a;background:rgba(214,140,60,.18)}
body[data-theme="night"] #page-browser .wb-x:hover,body[data-theme="night"] .wb-mi:hover:not(:disabled){background:rgba(255,255,255,.08)}
body[data-theme="night"] .wb-veil{background:rgba(4,2,10,.45)}
/* the Mac: the page clear where the site shows (the host lays the site under the page) */
#wbGround{position:fixed;inset:0;z-index:-1;pointer-events:none;display:none}
html.wb-clear,html.wb-clear body{background:transparent !important}
html.wb-clear #wbGround{display:block}
html.wb-clear #page-browser .wb-hole{background:transparent !important;box-shadow:none !important;border-color:transparent !important}
/* calm motion */
body[data-motion="minimal"] #page-browser .wb-k,body[data-motion="minimal"] #page-browser .wb-tab,body[data-motion="minimal"] #page-browser .wb-chip,body[data-motion="minimal"] #page-browser .wb-site{transition:none}
body[data-motion="minimal"] #page-browser .wb-tab.loading .wb-ic,body[data-motion="minimal"] #page-browser .wb-tab.loading .wb-fav{animation:none}
@media (prefers-reduced-motion:reduce){#page-browser .wb-k,#page-browser .wb-tab,#page-browser .wb-chip,#page-browser .wb-site{transition:none}#page-browser .wb-tab.loading .wb-ic,#page-browser .wb-tab.loading .wb-fav{animation:none}}
@media (max-width:760px){#page-browser .wb-row{flex-wrap:wrap}#page-browser .wb-addr{order:9;flex:1 1 100%}#page-browser .wb-start{padding:34px 16px 24px}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p428"]="started";}catch(_){}
(function r428(){"use strict";
if(window.IngBrowser)return;
var W=window,D=document;
/* ---------- the words ---------- */
var T={name:"Browser",ph:"Search, or type an address",phPriv:"Private: search, or type an address",where:"Where to?",lead:"Search, or type an address, in the bar above.",
  leadPriv:"A private tab keeps nothing: no history, no cookies, nothing in its cache. Search, or type an address, in the bar above.",
  chips:["The trackers are kept off","Every site over its own checked certificate","A private tab keeps nothing","History stays on this device"],
  apart:"The browser opens inside the Ingenium app on a Mac or a PC, each site in a tab of its own. Here, a page opens in your own browser.",
  starting:"The browser is starting.",
  newtab:"New tab (Ctrl or ⌘ T)",newPriv:"New private tab: it keeps no history, no cookies and nothing in its cache",
  privOff:"A private tab needs this computer's web engine to keep nothing; it cannot here",privApart:"Private tabs open in the app on a Mac or a PC",
  back:"Back",fwd:"Forward",reload:"Reload",stop:"Stop loading",home:"The browser's start",find:"Find on this page (Ctrl or ⌘ F)",print:"Print this page (Ctrl or ⌘ P)",
  more:"More for this page",close:"Close this tab",tabs:"Your tabs",addr:"The address: type another, or words to search, and press Enter",
  secure:"Encrypted (https), the site's certificate checked",insecure:"Not secure",insecureTip:"This page came without encryption (http): what you type on it can be read on the way.",
  star:"Keep this page among your favourites",unstar:"Take this page out of your favourites",zoom:"Actual size (press to go back to 100 %)",
  mFind:"Find on this page",mPrint:"Print…",zIn:"Zoom in",zOut:"Zoom out",z0:"Actual size",mPriv:"New private tab",mHist:"History",mClear:"Clear browsing data…",
  mCopy:"Copy link",mOut:"Open in your own browser",copied:"Link copied",notCopied:"The link could not be copied.",
  fPrev:"Previous match",fNext:"Next match",fClose:"Close the search on this page",fNone:"Not on this page",
  hist:"History",histPh:"Find in your history",histNone:"No page yet: every page opened in a tab, except a private one, is kept here, on this device.",histGone:"Take this page out of the history",
  favs:"Favourites",often:"Often visited",closed:"Recently closed",
  cTitle:"Clear browsing data",cLead:"What this device keeps of the pages you opened. Nothing of it ever leaves this device.",cHist:"The history",cCookies:"Cookies and what sites keep on this device",
  cCache:"Pictures and pages kept so they load faster",cRange:[["hour","The last hour"],["day","Today"],["week","The last 7 days"],["all","Everything"]],cGo:"Clear",cCancel:"Cancel",cDone:"Cleared.",
  tReload:"Reload",tDup:"Duplicate",tCopy:"Copy link",tClose:"Close",tOthers:"Close the other tabs",tRight:"Close the tabs to the right",tReopen:"Reopen the tab you closed",
  dlStart:"Downloading ",dlDone:"Downloaded: ",dlFail:"The download did not finish: ",resting:"The page rests under the panel; it comes back when the panel closes.",
  refused:"That address cannot open in a tab."};
var ENGINE="https://duckduckgo.com/?q=";
var IC={globe:'<circle cx="12" cy="12" r="8.6"/><path d="M3.6 12h16.8M12 3.4c2.4 2.4 3.6 5.3 3.6 8.6s-1.2 6.2-3.6 8.6c-2.4-2.4-3.6-5.3-3.6-8.6s1.2-6.2 3.6-8.6z"/>',
  back:'<path d="M14.5 6l-6 6 6 6"/>',fwd:'<path d="M9.5 6l6 6-6 6"/>',reload:'<path d="M19.2 12.4a7.2 7.2 0 1 1-2.1-5.3"/><path d="M19.4 4.6v3.7h-3.7"/>',stop:'<path d="M7 7l10 10M17 7L7 17"/>',
  home:'<path d="M4 11.2L12 4.5l8 6.7M6.4 9.4V19.5h4.2v-5.2h2.8v5.2h4.2V9.4"/>',plus:'<path d="M12 5.5v13M5.5 12h13"/>',
  mask:'<path d="M3.6 10.1c0-1.3 1.1-2.2 2.4-1.9L12 9.4l6-1.2c1.3-.3 2.4.6 2.4 1.9v.6c0 2.4-1.9 4.3-4.2 4.3-1.5 0-2.8-.8-3.5-2l-.7-1.2-.7 1.2c-.7 1.2-2 2-3.5 2-2.3 0-4.2-1.9-4.2-4.3z"/>',
  find:'<circle cx="11" cy="11" r="6.2"/><path d="M20 20l-4.4-4.4"/>',print:'<path d="M7 9V4.5h10V9"/><rect x="4" y="9" width="16" height="7.5" rx="2"/><path d="M7.5 14h9v5.5h-9z"/>',
  more:'<circle cx="6" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="18" cy="12" r="1.3" fill="currentColor" stroke="none"/>',
  lock:'<rect x="6" y="10.5" width="12" height="9" rx="2"/><path d="M8.8 10.5V8a3.2 3.2 0 0 1 6.4 0v2.5"/>',
  star:'<path d="M12 3.8l2.5 5.1 5.6.8-4.05 3.95.95 5.6L12 16.6l-5 2.65.95-5.6L3.9 9.7l5.6-.8z"/>',x:'<path d="M7 7l10 10M17 7L7 17"/>',up:'<path d="M6.5 14.5l5.5-5.5 5.5 5.5"/>',down:'<path d="M6.5 9.5l5.5 5.5 5.5-5.5"/>'};
function svg(d){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+d+'</svg>';}
function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function $(id){return D.getElementById(id);}
function empty(e){while(e&&e.firstChild)e.removeChild(e.firstChild);}
function key(ic,label,fn,cls){var b=mk("button","wb-k"+(cls?" "+cls:""));b.type="button";b.innerHTML=svg(IC[ic]);b.setAttribute("aria-label",label);b.title=label;
  b.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();fn(b,e);});return b;}
function say(t){try{if(typeof W.ingToast==="function")W.ingToast(t);}catch(e){}}
function trunc(s,n){s=String(s||"");return s.length>n?s.slice(0,n-1)+"…":s;}

/* ---------- addresses ---------- */
function safe(u){try{var x=new URL(u);if(x.protocol!=="https:"&&x.protocol!=="http:")return "";if(x.username||x.password)return "";return x.href;}catch(e){return "";}}
function asAddress(v){v=String(v||"").trim();if(!v||/\s/.test(v))return "";
  if(/^https?:\/\//i.test(v))return safe(v);
  if(/^(localhost|\d{1,3}(\.\d{1,3}){3})(:\d+)?([\/?#]|$)/i.test(v))return safe("http://"+v);
  if(/^[a-z][a-z0-9+.\-]*:/i.test(v)&&!/^[^\/?#:]+\.[a-z]{2,}:\d+/i.test(v))return "";   /* another scheme (javascript:, file:, data:) never opens */
  if(/^[^\/?#:@]+\.[a-z][a-z0-9\-]{1,62}(:\d+)?([\/?#]|$)/i.test(v))return safe("https://"+v);
  return "";}
function searchUrl(q){return ENGINE+encodeURIComponent(String(q||"").trim());}
function hostOf(u){try{return new URL(u).hostname.replace(/^www\d*\./i,"").toLowerCase();}catch(e){return "";}}
function siteName(host){var p=String(host||"").split(".");if(p.length<2)return p[0]||"";p.pop();if(p.length>=2&&/^(co|ac|gov|org|com|edu|net|or|ne|go)$/.test(p[p.length-1]))p.pop();return p[p.length-1]||"";}
var INKS=["#6f4b8b","#4f5d95","#8a5a7d","#5d6f8f","#7d6a9e","#93647a","#566f7a","#7a5c96"];
function face(url,icon){var host=hostOf(url||""),src=icon||ICONS[host]||"";
  if(src&&/^data:image\/(png|jpeg|gif|webp|x-icon|vnd\.microsoft\.icon|svg\+xml);base64,[A-Za-z0-9+\/=]+$/.test(src)){var im=mk("img","wb-fav");im.alt="";im.setAttribute("aria-hidden","true");im.draggable=false;im.src=src;
    im.addEventListener("error",function(){if(im.parentNode)im.parentNode.replaceChild(letter(host),im);});return im;}
  return letter(host);}
function letter(host){var n=siteName(host)||host,c=(n.charAt(0)||"·").toUpperCase(),s=0;for(var i=0;i<n.length;i++)s=(s*31+n.charCodeAt(i))>>>0;
  var e=mk("span","wb-ic",c);e.setAttribute("aria-hidden","true");e.style.background=INKS[s%INKS.length];return e;}

/* ---------- the app's tab host (desktop/app_tabs_822.py and ing_tabs.py) ---------- */
function api(){try{return W.pywebview&&W.pywebview.api||null;}catch(e){return null;}}
function call(name){var a=api(),args=[].slice.call(arguments,1);if(!a||typeof a[name]!=="function")return Promise.resolve(null);
  try{return Promise.resolve(a[name].apply(a,args)).then(null,function(){return null;});}catch(e){return Promise.resolve(null);}}
function hostable(){var a=api();return !!(a&&typeof a.tabs_hello==="function");}
var NATIVE=false,FEAT={},PLATFORM="",HELLO=null;
function hello(){if(NATIVE)return Promise.resolve(true);if(HELLO)return HELLO;if(!hostable())return Promise.resolve(false);
  HELLO=call("tabs_hello").then(function(s){HELLO=null;if(!s||!s.ok)return false;NATIVE=true;FEAT=s.features||{};PLATFORM=s.platform||"";sync(s);theme();paint();return true;});return HELLO;}

/* ---------- what is open ---------- */
var list=[],active=0,VIEW="start",privNext=false,shut=[],ICONS={};
function byId(id){for(var i=0;i<list.length;i++)if(list[i].id===id)return list[i];return null;}
function cur(){return active>0?byId(active):null;}
function upsert(t){var o=byId(t.id);if(!o){o={id:t.id,url:"",title:"",loading:false,back:false,fwd:false,err:"",progress:0,private:false,icon:"",zoom:1};list.push(o);}
  if(t.url!==undefined&&o.url&&hostOf(t.url||"")!==hostOf(o.url))o.icon="";
  ["url","title","loading","back","fwd","err","progress","private","zoom"].forEach(function(k){if(t[k]!==undefined)o[k]=t[k];});return o;}
function label(t){return String(t.title||"").trim()||hostOf(t.url||"")||"New tab";}
function sync(s){list=[];(s.tabs||[]).forEach(function(t){upsert(t);});active=byId(s.active)?s.active:0;if(active)VIEW="site";else if(VIEW==="site")VIEW="start";}
function frame(){return NATIVE&&VIS&&VIEW==="site"&&!!cur();}

/* ---------- the page ---------- */
var sec=null,strip=null,tabsEl=null,row=null,addr=null,hole=null,snap=null,startEl=null,histEl=null,findEl=null,R={},VIS=false;
function install(){if($("page-browser"))return true;var main=D.querySelector(".main");if(!main)return false;
  sec=mk("section","section");sec.id="page-browser";sec.setAttribute("aria-label",T.name);
  sec.appendChild(mk("h1","page-title",T.name));
  var top=mk("div","wb-top");strip=mk("div","wb-strip");tabsEl=mk("div","wb-tabs");tabsEl.setAttribute("role","tablist");tabsEl.setAttribute("aria-label",T.tabs);
  tabsEl.addEventListener("keydown",stripKeys);strip.appendChild(tabsEl);
  R.newk=key("plus",T.newtab,function(){newTab(false);},"wb-new");R.priv=key("mask",T.newPriv,function(){newTab(!privNext);},"wb-privk");
  strip.appendChild(R.newk);strip.appendChild(R.priv);top.appendChild(strip);
  row=mk("div","wb-row");
  R.back=key("back",T.back,function(){nav("back");},"wb-back");R.fwd=key("fwd",T.fwd,function(){nav("forward");},"wb-fwd");
  R.reload=key("reload",T.reload,function(){nav(R.reload.getAttribute("data-stop")?"stop":"reload");},"wb-reload");R.home=key("home",T.home,function(){home();},"wb-home");
  R.addr=mk("div","wb-addr");R.lock=mk("span","wb-lock");R.lock.innerHTML=svg(IC.globe);R.ins=mk("span","wb-insecure",T.insecure);R.ins.title=T.insecureTip;R.ins.hidden=true;
  addr=mk("input","wb-in");addr.type="text";addr.spellcheck=false;addr.autocomplete="off";addr.setAttribute("autocapitalize","off");addr.setAttribute("aria-label",T.addr);addr.placeholder=T.ph;
  addr.addEventListener("focus",function(){try{addr.select();}catch(e){}});
  addr.addEventListener("keydown",function(e){e.stopPropagation();if(e.key==="Enter"){e.preventDefault();var v=addr.value;if(String(v).trim())goTo(v);}
    else if(e.key==="Escape"){e.preventDefault();var t=cur();addr.value=t&&VIEW==="site"?t.url||"":"";addr.blur();}});
  addr.addEventListener("blur",function(){var t=cur();if(t&&VIEW==="site")addr.value=t.url||"";});
  R.zoom=mk("button","wb-zoom");R.zoom.type="button";R.zoom.title=T.zoom;R.zoom.setAttribute("aria-label",T.zoom);R.zoom.hidden=true;R.zoom.addEventListener("click",function(){zoom("zoom0");});
  R.star=mk("button","wb-star");R.star.type="button";R.star.innerHTML=svg(IC.star);R.star.setAttribute("aria-pressed","false");R.star.title=T.star;R.star.setAttribute("aria-label",T.star);
  R.star.addEventListener("click",function(){var t=cur();if(t&&t.url)favToggle(t.url,t.title);});
  R.prog=mk("span","wb-prog");R.prog.setAttribute("aria-hidden","true");
  [R.lock,R.ins,addr,R.zoom,R.star,R.prog].forEach(function(e){R.addr.appendChild(e);});
  R.find=key("find",T.find,function(){find();},"wb-findk");R.print=key("print",T.print,function(){printPage();},"wb-printk");R.more=key("more",T.more,function(b){moreMenu(b);},"wb-more");
  [R.back,R.fwd,R.reload,R.home,R.addr,R.find,R.print,R.more].forEach(function(e){row.appendChild(e);});top.appendChild(row);
  findEl=mk("div","wb-find");findEl.setAttribute("role","search");findEl.hidden=true;top.appendChild(findEl);
  hole=mk("div","wb-hole");snap=mk("img","wb-snap");snap.alt="";hole.appendChild(snap);
  startEl=mk("div","wb-start");histEl=mk("div","wb-histv");histEl.hidden=true;hole.appendChild(startEl);hole.appendChild(histEl);
  sec.appendChild(top);sec.appendChild(hole);
  var after=$("page-chat");if(after&&after.parentNode===main)main.insertBefore(sec,after.nextSibling);else main.appendChild(sec);
  try{new ResizeObserver(function(){layout();}).observe(hole);}catch(e){}
  nav0();if(W.PAGES&&W.PAGES.indexOf("browser")<0)W.PAGES.push("browser");
  try{new MutationObserver(function(){seen();}).observe(sec,{attributes:true,attributeFilter:["class"]});}catch(e){}
  paint();return true;}
/* in the side bar, under Studio, after Code (Phaistos keeps it there too: phaistos/runtime.js KEEP) */
function nav0(){var nb=D.querySelector('.nav-btn[data-page="code"]')||D.querySelector('.nav-btn[data-page="chat"]');if(!nb)return;
  var b=D.querySelector('.nav-btn[data-page="browser"]');
  if(!b){b=mk("button","nav-btn");b.type="button";b.setAttribute("data-page","browser");b.setAttribute("onclick","go('browser')");b.title=T.name;b.innerHTML=svg(IC.globe)+T.name;}
  /* kept right after Code, wherever the other pages' keys arrive later */
  if(nb.nextSibling!==b){nb.parentNode.insertBefore(b,nb.nextSibling);try{if(sec&&sec.classList.contains("active"))b.classList.add("active");}catch(e){}}}

/* ---------- drawn again when anything changes ---------- */
function paint(){if(!sec)return;renderTabs();renderRow();renderView();layout();}
function renderTabs(){empty(tabsEl);list.forEach(function(t){tabsEl.appendChild(tabEl(t));});
  R.priv.setAttribute("aria-pressed",privNext?"true":"false");
  var can=NATIVE?!!FEAT.private:false;R.priv.disabled=NATIVE&&!can;R.priv.title=NATIVE?(can?T.newPriv:T.privOff):(hostable()?T.newPriv:T.privApart);R.priv.setAttribute("aria-label",R.priv.title);
  if(!NATIVE&&!hostable())R.priv.disabled=true;
  var on=tabsEl.querySelector(".wb-tab.on");if(on&&on.scrollIntoView)try{on.scrollIntoView({block:"nearest",inline:"nearest"});}catch(e){}}
function tabEl(t){var on=t.id===active&&VIEW==="site",w=mk("div","wb-tab"+(on?" on":"")+(t.private?" priv":"")+(t.loading?" loading":"")+(t.err?" err":""));w.setAttribute("data-id",String(t.id));
  var m=mk("button","wb-tm");m.type="button";m.setAttribute("role","tab");m.setAttribute("aria-selected",on?"true":"false");m.tabIndex=on?0:-1;
  m.title=label(t)+(t.url?" · "+t.url:"")+(t.private?" · "+T.mPriv:"");m.appendChild(face(t.url,t.icon));m.appendChild(mk("span","wb-tt",label(t)));
  m.addEventListener("click",function(){showTab(t.id);});
  var x=mk("button","wb-x");x.type="button";x.innerHTML=svg(IC.x);x.tabIndex=-1;x.title=T.close;x.setAttribute("aria-label",T.close+": "+label(t));
  x.addEventListener("click",function(e){e.stopPropagation();closeTab(t.id);});
  w.appendChild(m);w.appendChild(x);
  w.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();closeTab(t.id);}});
  w.addEventListener("contextmenu",function(e){e.preventDefault();tabMenu(t.id,e.clientX,e.clientY);});return w;}
function stripKeys(e){var ks=[].slice.call(tabsEl.querySelectorAll(".wb-tm")),i=ks.indexOf(D.activeElement);if(i<0)return;
  if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();ks[(i+(e.key==="ArrowRight"?1:-1)+ks.length)%ks.length].focus();}
  else if(e.key==="Delete"||e.key==="Backspace"){e.preventDefault();closeTab(+ks[i].parentNode.getAttribute("data-id"));}}
function dis(b,off){b.disabled=!!off;}
function renderRow(){var t=cur(),site=VIEW==="site"&&!!t;
  dis(R.back,!site||!t.back);dis(R.fwd,!site||!t.fwd);dis(R.reload,!site);dis(R.find,!site||!NATIVE);dis(R.print,!site||!NATIVE);
  R.home.setAttribute("aria-pressed",VIEW==="start"?"true":"false");
  if(site&&t.loading){R.reload.innerHTML=svg(IC.stop);R.reload.setAttribute("data-stop","1");R.reload.title=T.stop;R.reload.setAttribute("aria-label",T.stop);}
  else{R.reload.innerHTML=svg(IC.reload);R.reload.removeAttribute("data-stop");R.reload.title=T.reload;R.reload.setAttribute("aria-label",T.reload);}
  var http=site&&/^http:\/\//i.test(t.url||""),https=site&&/^https:\/\//i.test(t.url||"");
  R.ins.hidden=!http;R.lock.hidden=http;R.lock.className="wb-lock"+((site?t.private:privNext)?" mask":"");
  R.lock.innerHTML=svg((site?t.private:privNext)?IC.mask:https?IC.lock:IC.globe);R.lock.title=https?T.secure:"";
  addr.placeholder=privNext&&!site?T.phPriv:T.ph;if(D.activeElement!==addr)addr.value=site?t.url||"":"";
  R.star.hidden=!site;if(site){var f=isFav(t.url);R.star.setAttribute("aria-pressed",f?"true":"false");R.star.title=f?T.unstar:T.star;R.star.setAttribute("aria-label",R.star.title);}
  var z=site?Math.round((t.zoom||1)*100):100;R.zoom.hidden=z===100;R.zoom.textContent=z+" %";
  var p=site&&t.loading&&t.progress>0&&t.progress<1?Math.round(t.progress*100):0;R.prog.style.width=p+"%";R.prog.hidden=!p;}
function renderView(){startEl.hidden=VIEW!=="start";histEl.hidden=VIEW!=="history";if(VIEW==="start")drawStart();else if(VIEW==="history")drawHist();}

/* ---------- the start ---------- */
function drawStart(){empty(startEl);startEl.appendChild(mk("h2",null,T.where));var ld=mk("p","wb-lead",privNext?T.leadPriv:T.lead);startEl.appendChild(ld);
  var ch=mk("div","wb-chips");T.chips.forEach(function(c){var s=mk("span","wb-chip",c);ch.appendChild(s);});startEl.appendChild(ch);
  if(!NATIVE)startEl.appendChild(mk("p","wb-note",hostable()?T.starting:T.apart));
  var d=data(),favs=d.favs.slice(0,24);
  if(favs.length){var fs=section(T.favs);favs.forEach(function(f){fs.grid.appendChild(site(f.url,f.title));});startEl.appendChild(fs.el);}
  var often=oftenVisited(d.hist);if(often.length){var os=section(T.often);often.forEach(function(o){os.grid.appendChild(site(o.url,o.title));});startEl.appendChild(os.el);}
  if(shut.length){var cs=section(T.closed);shut.slice(-6).reverse().forEach(function(s){cs.grid.appendChild(site(s.url,s.title));});startEl.appendChild(cs.el);}
  var ln=mk("p","wb-links"),h=mk("button","wb-link",T.mHist),c=mk("button","wb-link",T.mClear);h.type=c.type="button";
  h.addEventListener("click",function(){showHistory();});c.addEventListener("click",function(){clearSheet();});ln.appendChild(h);ln.appendChild(D.createTextNode(" · "));ln.appendChild(c);startEl.appendChild(ln);}
function section(title){var el=mk("section","wb-sec"),grid=mk("div","wb-sites");el.appendChild(mk("h3",null,title));el.appendChild(grid);return {el:el,grid:grid};}
function site(url,title){var host=hostOf(url),b=mk("button","wb-site");b.type="button";b.title=(title||host)+" · "+url;b.appendChild(face(url));
  var n=mk("span","wb-sn");n.appendChild(D.createTextNode(trunc(title||host,40)));var sm=mk("small",null,host);n.appendChild(sm);b.appendChild(n);
  b.addEventListener("click",function(){openUrl(url,{});});b.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();openUrl(url,{active:false});}});return b;}
function oftenVisited(hist){var by={},since=Date.now()-90*864e5,fav={};data().favs.forEach(function(f){fav[hostOf(f.url)]=1;});
  hist.forEach(function(e){if(!e||!e.url||e.at<since)return;var h=hostOf(e.url);if(!h||fav[h])return;var o=by[h]||(by[h]={url:e.url,title:e.title,n:0,at:0});o.n++;if(e.at>o.at){o.at=e.at;o.url=e.url;o.title=e.title;}});
  return Object.keys(by).map(function(k){return by[k];}).filter(function(o){return o.n>=2;}).sort(function(a,b){return b.n-a.n||b.at-a.at;}).slice(0,8);}

/* ---------- the history ---------- */
var HQ="";
function drawHist(){empty(histEl);var head=mk("div","wb-hh");head.appendChild(mk("h2",null,T.hist));
  var q=mk("input","wb-hq");q.type="search";q.placeholder=T.histPh;q.setAttribute("aria-label",T.histPh);q.value=HQ;q.addEventListener("input",function(){HQ=q.value;listHist();});
  q.addEventListener("keydown",function(e){e.stopPropagation();});head.appendChild(q);
  var c=mk("button","wb-k wb-wide",T.mClear);c.type="button";c.addEventListener("click",function(){clearSheet();});head.appendChild(c);histEl.appendChild(head);
  histEl.appendChild(mk("div","wb-hlist"));listHist();}
function listHist(){var box=histEl.querySelector(".wb-hlist");if(!box)return;empty(box);var q=HQ.trim().toLowerCase(),rows=data().hist.filter(function(e){return !q||(String(e.title||"")+" "+e.url).toLowerCase().indexOf(q)>=0;}).slice(0,400);
  if(!rows.length){box.appendChild(mk("p","wb-empty",T.histNone));return;}var day="";
  rows.forEach(function(e){var d=new Date(e.at),k=d.toDateString();if(k!==day){day=k;box.appendChild(mk("div","wb-day",d.toLocaleDateString("en-GB",{weekday:"long",day:"numeric",month:"long"})));}
    var r=mk("div","wb-hr");r.appendChild(site(e.url,e.title));var tm=mk("time",null,d.toLocaleTimeString("en-GB",{hour:"2-digit",minute:"2-digit"}));r.appendChild(tm);
    var x=mk("button","wb-x");x.type="button";x.innerHTML=svg(IC.x);x.title=T.histGone;x.setAttribute("aria-label",T.histGone);
    x.addEventListener("click",function(){var h=data().hist,i=h.indexOf(e);if(i>=0){h.splice(i,1);store();listHist();}});r.appendChild(x);box.appendChild(r);});}
function showHistory(){if(!sec)return;VIEW="history";hideTab();paint();try{if(!VIS)W.go("browser");}catch(e){}}

/* ---------- going somewhere ---------- */
function goTo(v){var a=asAddress(v),u=a||searchUrl(v);if(!u)return;var t=cur();
  if(NATIVE&&t&&VIEW==="site"&&!privNext){upsert({id:t.id,url:u,loading:true,err:""});call("tabs_load",t.id,u);paint();addr.blur();return;}
  openUrl(u,{private:privNext});addr.blur();}
function openUrl(u,o){o=o||{};u=safe(u);if(!u){say(T.refused);return Promise.resolve(0);}
  if(!NATIVE)return hello().then(function(ok){if(ok)return openUrl(u,o);apart(u);return 0;});
  var priv=!!o.private&&!!FEAT.private;
  return call("tabs_open",u,o.active!==false,priv).then(function(id){if(!id){say(T.refused);return 0;}upsert({id:id,url:u,loading:true,private:priv});
    if(o.active!==false){active=id;VIEW="site";privNext=false;call("tabs_show",id);}paint();return id;});}
/* where there is no tab host, the device's own browser opens it (the app's open_url, else a new window) */
function apart(u){if(!privNext)remember({url:u,title:hostOf(u)});var a=api();if(a&&typeof a.open_url==="function"){call("open_url",u);return;}try{W.open(u,"_blank","noopener");}catch(e){}}
function showTab(id){var t=byId(id);if(!t)return;active=id;VIEW="site";privNext=false;closeFind();call("tabs_show",id);paint();}
function hideTab(){if(NATIVE)call("tabs_show",0);setLowered(false);}
function home(){VIEW="start";hideTab();closeFind();paint();setTimeout(focusAddr,30);}
function newTab(priv){privNext=!!priv&&(NATIVE?!!FEAT.private:false);VIEW="start";hideTab();closeFind();paint();setTimeout(focusAddr,30);}
function closeTab(id,quiet){var t=byId(id);if(!t)return;var i=list.indexOf(t);list.splice(i,1);if(t.url&&!t.private){shut.push({url:t.url,title:t.title});if(shut.length>25)shut.shift();}
  var next=active;if(active===id){var n=list[i]||list[i-1];next=n?n.id:0;active=next;if(!next)VIEW="start";}
  call("tabs_close",id,next>0&&VIEW==="site"?next:0);paint();}
function reopen(){var s=shut.pop();if(s)openUrl(s.url,{});else paint();}
function nav(what){var t=cur();if(!t||VIEW!=="site")return;call("tabs_go",t.id,what);}
function cycle(d){if(!list.length)return;var i=list.indexOf(cur());var n=list[(i+d+list.length)%list.length];if(n)showTab(n.id);}
function focusAddr(){if(addr&&addr.offsetParent){addr.focus();try{addr.select();}catch(e){}}}
function zoom(how){var t=cur();if(!t||VIEW!=="site")return;call("tabs_zoom",t.id,how).then(function(z){if(typeof z==="number"&&z>0){t.zoom=z;renderRow();}});}
function printPage(){var t=cur();if(t&&VIEW==="site")call("tabs_print",t.id);}
function copyLink(u){if(!u)return;var a=api();
  (a&&typeof a.write_clipboard==="function"?call("write_clipboard",u):Promise.resolve(null)).then(function(r){if(r===true||r&&r.ok){say(T.copied);return;}
    try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(function(){say(T.copied);},function(){say(T.notCopied);});return;}}catch(e){}say(T.notCopied);});}

/* ---------- find on the page ---------- */
var findIn=null,findN=null,findQ="";
function find(){var t=cur();if(!t||VIEW!=="site"||!NATIVE)return;if(!findEl.hidden&&findIn){findIn.focus();findIn.select();return;}empty(findEl);
  var box=mk("div","wb-addr");findIn=mk("input","wb-in");findIn.type="search";findIn.spellcheck=false;findIn.placeholder=T.mFind;findIn.setAttribute("aria-label",T.mFind);box.appendChild(findIn);
  findN=mk("span","wb-fn");findN.setAttribute("aria-live","polite");
  var run=function(back){var tt=cur(),q=findIn.value;if(!tt)return;findQ=q;if(!q){findN.textContent="";findEl.classList.remove("none");call("tabs_find",tt.id,"",false);return;}
    call("tabs_find",tt.id,q,!!back).then(function(r){if(findQ!==q)return;var n=r&&typeof r.count==="number"?r.count:-1;findEl.classList.toggle("none",n===0);
      findN.textContent=n<0?"":n===0?T.fNone:n===1?"1 on the page":n+" on the page";});};
  var tm=0;findIn.addEventListener("input",function(){clearTimeout(tm);tm=setTimeout(function(){run(false);},180);});
  findIn.addEventListener("keydown",function(e){e.stopPropagation();if(e.key==="Enter"){e.preventDefault();run(e.shiftKey);}else if(e.key==="Escape"){e.preventDefault();closeFind();}});
  findEl.appendChild(box);findEl.appendChild(findN);findEl.appendChild(key("up",T.fPrev,function(){run(true);}));findEl.appendChild(key("down",T.fNext,function(){run(false);}));
  findEl.appendChild(key("x",T.fClose,closeFind));findEl.hidden=false;layout();setTimeout(function(){findIn.focus();},20);}
function closeFind(){if(!findEl||findEl.hidden)return;findEl.hidden=true;empty(findEl);var t=cur();if(t&&NATIVE)call("tabs_find",t.id,"",false);layout();}

/* ---------- menus and the sheet: over the page, drawn on the body (so a site rests under them on Windows) ---------- */
var menuEl=null,veil=null;
function closeMenu(){if(menuEl){menuEl.remove();menuEl=null;}if(veil){veil.remove();veil=null;}D.removeEventListener("pointerdown",outside,true);D.removeEventListener("keydown",menuKeys,true);check();}
function outside(e){if(menuEl&&!menuEl.contains(e.target)&&!(veil&&e.target===veil))closeMenu();}
function menuKeys(e){if(!menuEl)return;var it=[].slice.call(menuEl.querySelectorAll("button:not([disabled]),input,select")),i=it.indexOf(D.activeElement);
  if(e.key==="Escape"){e.preventDefault();e.stopPropagation();closeMenu();}
  else if((e.key==="ArrowDown"||e.key==="ArrowUp")&&menuEl.getAttribute("role")==="menu"){e.preventDefault();var j=(i+(e.key==="ArrowDown"?1:-1)+it.length)%it.length;if(it[j])it[j].focus();}}
function item(text,fn,off,kbd){var b=mk("button","wb-mi");b.type="button";b.setAttribute("role","menuitem");b.appendChild(mk("span",null,text));if(kbd)b.appendChild(mk("kbd",null,kbd));
  if(off)b.disabled=true;b.addEventListener("click",function(){closeMenu();fn();});return b;}
function place(x,y,right){D.body.appendChild(menuEl);var r=menuEl.getBoundingClientRect(),vw=innerWidth,vh=innerHeight,left=right?x-r.width:x;
  menuEl.style.left=Math.max(6,Math.min(left,vw-r.width-6))+"px";menuEl.style.top=Math.max(6,Math.min(y,vh-r.height-6))+"px";
  setTimeout(function(){D.addEventListener("pointerdown",outside,true);D.addEventListener("keydown",menuKeys,true);var f=menuEl&&menuEl.querySelector("button:not([disabled])");if(f)f.focus();},0);check();}
function moreMenu(b){closeMenu();var t=cur(),site=VIEW==="site"&&!!t,mac=PLATFORM==="darwin",m=mac?"⌘":"Ctrl ";
  menuEl=mk("div","wb-menu");menuEl.setAttribute("role","menu");menuEl.setAttribute("aria-label",T.more);
  [item(T.mFind,find,!site||!NATIVE,m+"F"),item(T.mPrint,printPage,!site||!NATIVE||FEAT.print===false,m+"P"),mk("hr","wb-sep"),
    item(T.zIn,function(){zoom("zoomin");},!site||!NATIVE,m+"+"),item(T.zOut,function(){zoom("zoomout");},!site||!NATIVE,m+"−"),item(T.z0,function(){zoom("zoom0");},!site||!NATIVE,m+"0"),
    mk("hr","wb-sep"),item(T.mPriv,function(){newTab(true);},!NATIVE||!FEAT.private,mac?"⇧⌘N":"Ctrl Shift N"),mk("hr","wb-sep"),
    item(T.mHist,showHistory,false,mac?"⌘Y":"Ctrl H"),item(T.mClear,clearSheet,false,mac?"⇧⌘⌫":"Ctrl Shift Del"),mk("hr","wb-sep"),
    item(T.mCopy,function(){copyLink(t&&t.url);},!site),item(T.mOut,function(){if(t&&t.url)apartOnly(t.url);},!site)].forEach(function(e){menuEl.appendChild(e);});
  var r=b.getBoundingClientRect();place(r.right,r.bottom+6,true);}
function apartOnly(u){var a=api();if(a&&typeof a.open_url==="function"){call("open_url",u);return;}try{W.open(u,"_blank","noopener");}catch(e){}}
function tabMenu(id,x,y){var t=byId(id);if(!t)return;closeMenu();var i=list.indexOf(t),right=list.slice(i+1);
  menuEl=mk("div","wb-menu");menuEl.setAttribute("role","menu");menuEl.setAttribute("aria-label",label(t));
  [item(T.tReload,function(){call("tabs_go",t.id,"reload");}),item(T.tDup,function(){openUrl(t.url,{private:t.private});},!t.url),item(T.tCopy,function(){copyLink(t.url);},!t.url),mk("hr","wb-sep"),
    item(T.tClose,function(){closeTab(t.id);}),item(T.tOthers,function(){list.filter(function(o){return o.id!==t.id;}).forEach(function(o){closeTab(o.id);});},list.length<2),
    item(T.tRight,function(){right.forEach(function(o){closeTab(o.id);});},!right.length),item(T.tReopen,reopen,!shut.length)].forEach(function(e){menuEl.appendChild(e);});place(x,y,false);}
function clearSheet(){closeMenu();veil=mk("div","wb-veil");veil.addEventListener("click",closeMenu);D.body.appendChild(veil);
  menuEl=mk("div","wb-menu wb-sheet");menuEl.setAttribute("role","dialog");menuEl.setAttribute("aria-modal","true");menuEl.setAttribute("aria-label",T.cTitle);
  menuEl.appendChild(mk("h3",null,T.cTitle));menuEl.appendChild(mk("p",null,T.cLead));
  var row1=mk("label"),c1=mk("input");c1.type="checkbox";c1.checked=true;row1.appendChild(c1);row1.appendChild(mk("span",null,T.cHist));
  var rg=mk("select");T.cRange.forEach(function(o){var op=mk("option",null,o[1]);op.value=o[0];rg.appendChild(op);});rg.value="hour";row1.appendChild(rg);menuEl.appendChild(row1);
  var row2=mk("label"),c2=mk("input");c2.type="checkbox";c2.checked=NATIVE;c2.disabled=!NATIVE;row2.appendChild(c2);row2.appendChild(mk("span",null,T.cCookies));menuEl.appendChild(row2);
  var row3=mk("label"),c3=mk("input");c3.type="checkbox";c3.checked=NATIVE;c3.disabled=!NATIVE;row3.appendChild(c3);row3.appendChild(mk("span",null,T.cCache));menuEl.appendChild(row3);
  var ks=mk("div","wb-sk"),no=mk("button","wb-k wb-wide",T.cCancel),go2=mk("button","wb-k wb-wide",T.cGo);no.type=go2.type="button";no.addEventListener("click",closeMenu);
  go2.addEventListener("click",function(){var span={hour:36e5,day:864e5,week:7*864e5}[rg.value],since=span?Date.now()-span:0,jobs=[];
    if(c1.checked){var d=data();d.hist=d.hist.filter(function(e){return since&&e.at<since;});store();}
    if(NATIVE&&(c2.checked||c3.checked))jobs.push(call("tabs_clear",{cookies:c2.checked,cache:c3.checked}));
    Promise.all(jobs).then(function(){closeMenu();say(T.cDone);paint();});});
  ks.appendChild(no);ks.appendChild(go2);menuEl.appendChild(ks);D.body.appendChild(menuEl);
  setTimeout(function(){D.addEventListener("keydown",menuKeys,true);go2.focus();},0);check();}

/* ---------- the history and the favourites: this device's own store, sealed while the sign-in is on ---------- */
var DB="ingenium_browser",DATA={hist:[],favs:[]},LOADED=false,LOADING=null;
function idb(){return new Promise(function(res,rej){var r;try{r=indexedDB.open(DB,1);}catch(e){rej(e);return;}r.onupgradeneeded=function(){if(!r.result.objectStoreNames.contains("b"))r.result.createObjectStore("b");};
  r.onsuccess=function(){res(r.result);};r.onerror=function(){rej(r.error);};});}
function data(){return DATA;}
function load(){if(LOADING)return LOADING;LOADING=idb().then(function(db){return new Promise(function(res){var q=db.transaction("b","readonly").objectStore("b").get("data");q.onsuccess=function(){res(q.result);};q.onerror=function(){res(null);};});})
  .then(function(v){if(v==null)return null;if(typeof v==="object")return v;var L=W.IngLock;
    if(L&&typeof L.openText==="function"&&/^[^{\[]/.test(String(v)))return Promise.resolve(L.ready?L.ready():null).then(function(){return L.openText(v,"browser");}).then(function(t){return JSON.parse(t);},function(){return null;});
    try{return JSON.parse(v);}catch(e){return null;}})
  .then(function(v){if(v&&typeof v==="object"){DATA.hist=Array.isArray(v.hist)?v.hist:[];DATA.favs=Array.isArray(v.favs)?v.favs:[];}LOADED=true;if(VIS)paint();},function(){LOADED=true;});return LOADING;}
var ST=0;function store(){clearTimeout(ST);ST=setTimeout(function(){var txt=JSON.stringify({hist:DATA.hist.slice(0,1500),favs:DATA.favs.slice(0,300)}),L=W.IngLock;
  var sealed=L&&typeof L.active==="function"&&L.active()&&typeof L.sealText==="function"?Promise.resolve(L.ready?L.ready():null).then(function(){return L.sealText(txt,"browser");}):Promise.resolve(txt);
  sealed.then(function(v){return idb().then(function(db){db.transaction("b","readwrite").objectStore("b").put(v,"data");});}).then(null,function(){});},300);}
function remember(e){if(!e||!/^https?:\/\//i.test(e.url||""))return;var h=DATA.hist,now=Date.now();
  if(h[0]&&h[0].url===e.url&&now-h[0].at<30*60e3){if(e.title&&h[0].title!==e.title){h[0].title=e.title;store();}return;}
  h.unshift({url:e.url,title:trunc(e.title||hostOf(e.url),160),at:now});if(h.length>1500)h.length=1500;store();}
function isFav(u){return DATA.favs.some(function(f){return f.url===u;});}
function favToggle(u,title){var i=-1;DATA.favs.forEach(function(f,j){if(f.url===u)i=j;});if(i>=0)DATA.favs.splice(i,1);else DATA.favs.unshift({url:u,title:trunc(title||hostOf(u),120),at:Date.now()});store();renderRow();}

/* ---------- where the site lies: the view's own place, told to the app (its Mac zoom and the screen's true pixels counted) ---------- */
var layT=0,lastSent="";
function zoomZ(){try{var z=W.IngSize&&typeof W.IngSize.zoom==="function"?+W.IngSize.zoom():1;return z>0?z:1;}catch(e){return 1;}}
function ratio(){try{return typeof W.__ingRealRatio==="function"?W.__ingRealRatio():(W.devicePixelRatio||1);}catch(e){return 1;}}
function size(){if(!sec||!VIS)return;var r=sec.getBoundingClientRect(),top=r.top+(W.pageYOffset||0),h=Math.max(440,Math.round(innerHeight-top-16));sec.style.setProperty("--wb-h",h+"px");}
/* 8.23: the page scrolls on to the masthead at its foot; while the site's place is not wholly in view, the site rests under its still
   picture (which scrolls with the page), and stands again once its place is whole */
function barBottom(){var b=D.querySelector(".topbar");if(!b)return 0;var r=b.getBoundingClientRect();return r.bottom>0?r.bottom:0;}
function whole(){if(!hole)return false;var r=hole.getBoundingClientRect();return r.top>=barBottom()-2&&r.bottom<=innerHeight+2&&r.height>40;}
function layout(){if(layT)return;layT=requestAnimationFrame(function(){layT=0;size();if(!frame()){lastSent="";ground(false);if(VIS)unwatch();return;}
  var r=hole.getBoundingClientRect(),z=zoomZ(),rect={x:Math.round((r.left+1)*z),y:Math.round((r.top+1)*z),w:Math.max(0,Math.round((r.width-2)*z)),h:Math.max(0,Math.round((r.height-2)*z)),dpr:ratio()};
  var k=JSON.stringify(rect);if(whole()&&k!==lastSent){lastSent=k;call("tabs_layout",rect);}ground(!!FEAT.float&&whole());watch();check();});}
/* the Mac: the page clear where the site shows; its ground painted everywhere else */
var groundEl=null;
function ground(on){var h=D.documentElement;if(!on){if(h.classList.contains("wb-clear"))h.classList.remove("wb-clear");return;}
  if(!groundEl||!groundEl.isConnected){groundEl=mk("div");groundEl.id="wbGround";groundEl.setAttribute("aria-hidden","true");D.body.insertBefore(groundEl,D.body.firstChild);}
  if(!h.classList.contains("wb-clear")){var cs=getComputedStyle(D.body);groundEl.style.backgroundColor=cs.backgroundColor;groundEl.style.backgroundImage=cs.backgroundImage;
    groundEl.style.backgroundSize=cs.backgroundSize;groundEl.style.backgroundPosition=cs.backgroundPosition;h.classList.add("wb-clear");}
  var r=hole.getBoundingClientRect(),L=Math.round(r.left)+"px",Tp=Math.round(r.top)+"px",Rr=Math.round(r.right)+"px",B=Math.round(r.bottom)+"px";
  groundEl.style.clipPath="polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,"+L+" "+Tp+","+Rr+" "+Tp+","+Rr+" "+B+","+L+" "+B+","+L+" "+Tp+")";}
function reground(){var h=D.documentElement;if(!h.classList.contains("wb-clear"))return;h.classList.remove("wb-clear");ground(true);}

/* ---------- what stands over the site: on the Mac told to the app (it passes the pointer through everywhere else);
   on Windows the site rests under a still picture while a panel, a menu or a sheet covers it ---------- */
var SKIP={ingToast:1,sioStage:1,oxPearlDefs:1,wbGround:1};
function shown(e){try{if(!e.getClientRects().length)return false;var s=getComputedStyle(e);if(s.display==="none"||s.visibility==="hidden")return false;
  if(parseFloat(s.opacity)<0.05&&!(e.getAnimations&&e.getAnimations().length))return false;return true;}catch(x){return false;}}
function hits(e,hr){if(!shown(e))return false;var r=e.getBoundingClientRect();return r.width>1&&r.height>1&&r.right>hr.left+2&&r.left<hr.right-2&&r.bottom>hr.top+2&&r.top<hr.bottom-2;}
/* a layer that lets the pointer through (the notes' own layer, #notesLayer) counts only by what in it takes the pointer: a note
   floating over the site, as Clavis counts its pinned notes (src/tabs.js, build 155) */
function take(e,hr,out,depth){var st;try{st=getComputedStyle(e);}catch(x){return;}if(st.display==="none"||st.visibility==="hidden")return;
  if(st.pointerEvents!=="none"){if(hits(e,hr))out.push(e);return;}if(depth>8)return;for(var j=0;j<e.children.length;j++)take(e.children[j],hr,out,depth+1);}
function covers(){var out=[];if(!hole)return out;var hr=hole.getBoundingClientRect(),kids=D.body.children;
  for(var i=0;i<kids.length;i++){var e=kids[i],tg=e.tagName;if(tg==="SCRIPT"||tg==="STYLE"||tg==="LINK"||tg==="TEMPLATE"||tg==="NOSCRIPT"||SKIP[e.id]||(e.classList&&e.classList.contains("shell")))continue;
    take(e,hr,out,0);}
  var inner=D.querySelectorAll(".shell [role=menu],.shell [role=listbox],.shell [role=dialog],.shell .dd-list");for(var j=0;j<inner.length;j++)if(!sec.contains(inner[j])&&hits(inner[j],hr))out.push(inner[j]);
  return out;}
var lowered=false;
function setLowered(on){if(on===lowered)return;lowered=on;if(!hole)return;
  if(on){hole.classList.add("lowered");call("tabs_lower",true);}
  else{call("tabs_lower",false).then(function(){setTimeout(function(){if(!lowered){hole.classList.remove("lowered");snap.removeAttribute("src");}},80);});}}
var solidT=0,lastSolid="";
function solids(){var z=zoomZ(),vw=innerWidth,vh=innerHeight,modal=false,hr=hole.getBoundingClientRect(),rects=covers().map(function(e){var r=e.getBoundingClientRect();
    if(r.left<=hr.left+2&&r.top<=hr.top+2&&r.right>=hr.right-2&&r.bottom>=hr.bottom-2)modal=true;
    return [Math.floor(r.left*z),Math.floor(r.top*z),Math.ceil(r.width*z),Math.ceil(r.height*z)];});
  if(modal)rects=[[0,0,Math.ceil(vw*z),Math.ceil(vh*z)]];return {rects:rects.slice(0,64),modal:modal};}
var mo=null,pend=0,later=0,tick=0;
function check(){if(!frame())return;if(FEAT.float){if(solidT)return;solidT=requestAnimationFrame(function(){solidT=0;if(!frame())return;var s=solids(),k=JSON.stringify(s);if(k!==lastSolid){lastSolid=k;call("tabs_solid",s);}});return;}
  if(!pend)pend=requestAnimationFrame(function(){pend=0;if(frame())setLowered(!whole()||covers().length>0);});
  clearTimeout(later);later=setTimeout(function(){if(frame())setLowered(!whole()||covers().length>0);},300);}
function watch(){if(mo)return;try{mo=new MutationObserver(check);mo.observe(D.body,{childList:true,subtree:false});
    mo.observe(D.body,{attributes:true,subtree:true,attributeFilter:["class","hidden","open","aria-hidden"]});}catch(e){}
  tick=setInterval(function(){if(frame())check();},900);lastSolid="";check();}
function unwatch(){if(mo){mo.disconnect();mo=null;}clearInterval(tick);tick=0;clearTimeout(later);if(FEAT.float&&lastSolid!==""&&NATIVE)call("tabs_solid",{rects:[],modal:false});lastSolid="";if(lowered)setLowered(false);}

/* ---------- night is the pages' too ---------- */
var lastTheme="";
function theme(){if(!NATIVE)return;var o={night:D.body.getAttribute("data-theme")==="night",pages:"auto"},k=JSON.stringify(o);if(k===lastTheme)return;lastTheme=k;call("tabs_theme",o);}

/* ---------- what the app tells (ing_tabs.py's tab_push) ---------- */
function isPic(v){return typeof v==="string"&&v.length<600000&&/^data:image\/(png|jpeg|gif|webp|x-icon|vnd\.microsoft\.icon|svg\+xml);base64,[A-Za-z0-9+\/=]+$/.test(v);}
var rsT=0;function soon(){if(rsT)return;rsT=setTimeout(function(){rsT=0;paint();},60);}
function native(ev){if(!ev||typeof ev!=="object")return;
  switch(ev.t){
    case "tab":var o=byId(ev.id),was=!!(o&&o.loading),t=upsert(ev);if(was&&!t.loading&&!t.err&&!t.private)remember({url:t.url,title:t.title});
      else if(!t.loading&&!t.private&&t.title&&DATA.hist[0]&&DATA.hist[0].url===t.url&&!DATA.hist[0].title)remember({url:t.url,title:t.title});soon();break;
    case "new":upsert(ev);if(ev.active){active=ev.id;VIEW="site";}soon();break;
    case "close":var c=byId(ev.id);if(c){list.splice(list.indexOf(c),1);if(c.url&&!c.private)shut.push({url:c.url,title:c.title});if(active===ev.id){active=byId(ev.active)?ev.active:0;if(!active)VIEW="start";}}soon();break;
    case "show":if(ev.id===0){if(VIEW==="site")VIEW="start";active=0;}else if(byId(ev.id)){active=ev.id;VIEW="site";}soon();break;
    case "snap":if(lowered&&snap&&ev.id===active&&typeof ev.src==="string"&&/^data:image\/(jpeg|png);base64,/.test(ev.src))snap.src=ev.src;break;
    case "icon":var ic=byId(ev.id),pic=isPic(ev.now)?ev.now:isPic(ev.src)?ev.src:"";if(ic&&pic){ic.icon=pic;var hh=hostOf(ic.url||ev.url||"");if(hh)ICONS[hh]=pic;soon();}break;
    case "zoom":var zt=byId(ev.id);if(zt&&typeof ev.z==="number"){zt.zoom=ev.z;if(ev.id===active)renderRow();}break;
    case "download":if(ev.name)say(ev.state==="done"?T.dlDone+ev.name+(ev.where?" ("+ev.where+")":""):ev.state==="failed"?T.dlFail+ev.name:T.dlStart+ev.name+"…");break;
    case "key":keyCmd(ev.cmd);break;
    case "state":sync(ev);soon();break;}}

/* ---------- the keys, as a browser's (only while the browser is in view) ---------- */
function keyCmd(c){switch(c){
  case "newtab":case "newwin":newTab(false);break;case "newpriv":newTab(true);break;case "close":if(active&&VIEW==="site")closeTab(active);break;
  case "next":cycle(1);break;case "prev":cycle(-1);break;case "reopen":reopen();break;case "reload":nav("reload");break;
  case "back":nav("back");break;case "forward":nav("forward");break;case "addr":focusAddr();break;case "find":find();break;case "print":printPage();break;
  case "zoomin":case "zoomout":case "zoom0":zoom(c);break;case "history":showHistory();break;case "clear":clearSheet();break;
  default:var m=/^nth([1-9])$/.exec(c||"");if(m&&list.length){var n=+m[1];var t=n>=9?list[list.length-1]:list[Math.min(n,list.length)-1];if(t)showTab(t.id);}}}
D.addEventListener("keydown",function(e){if(!VIS)return;var mod=e.metaKey||e.ctrlKey,k=(e.key||"").toLowerCase(),c="";
  if(e.ctrlKey&&k==="tab")c=e.shiftKey?"prev":"next";
  else if(mod&&e.shiftKey&&(k==="backspace"||k==="delete"))c="clear";
  else if(mod&&!e.altKey){if(k==="t")c=e.shiftKey?"reopen":"newtab";else if(k==="w"&&active&&VIEW==="site")c="close";else if(k==="n"&&e.shiftKey)c="newpriv";else if(k==="l")c="addr";
    else if(k==="r"&&VIEW==="site")c="reload";else if(k==="["&&VIEW==="site")c="back";else if(k==="]"&&VIEW==="site")c="forward";else if(/^[1-9]$/.test(k)&&list.length)c="nth"+k;
    else if(k==="f"&&VIEW==="site")c="find";else if(k==="p"&&VIEW==="site")c="print";else if((k==="y"&&e.metaKey)||(k==="h"&&e.ctrlKey&&!e.metaKey))c="history";
    else if((k==="="||k==="+")&&VIEW==="site")c="zoomin";else if(k==="-"&&VIEW==="site")c="zoomout";else if(k==="0"&&VIEW==="site")c="zoom0";}
  else if(e.altKey&&VIEW==="site"&&(k==="arrowleft"||k==="arrowright"))c=k==="arrowleft"?"back":"forward";
  else if(k==="f5"&&VIEW==="site")c="reload";
  if(!c)return;e.preventDefault();e.stopPropagation();keyCmd(c);},true);

/* ---------- in view, and out of it ---------- */
function seen(){var on=!!(sec&&sec.classList.contains("active"));if(on===VIS)return;VIS=on;
  if(on){try{W.scrollTo(0,0);}catch(e){}load();hello().then(function(){paint();if(frame())call("tabs_show",active);});paint();}
  else{closeMenu();closeFind();if(NATIVE)call("tabs_show",0);unwatch();ground(false);}}
W.addEventListener("resize",function(){if(VIS)layout();});
W.addEventListener("scroll",function(){if(VIS&&frame())layout();},{passive:true});
try{new MutationObserver(function(){theme();if(D.documentElement.classList.contains("wb-clear"))reground();if(VIS&&!frame())paint();}).observe(D.body,{attributes:true,attributeFilter:["data-theme"]});}catch(e){}
W.addEventListener("pagehide",function(){if(NATIVE&&active)call("tabs_show",0);});
/* 8.23: while the browser is the page open, its host is asked for as soon as the app is ready (pywebview's api comes a moment after the
   page), and the page drawn again with what it says; elsewhere it waits until the browser opens, as before */
function ready(){if(NATIVE||!VIS||!hostable())return;hello().then(function(ok){if(!VIS)return;paint();if(ok&&frame())call("tabs_show",active);});}
W.addEventListener("pywebviewready",ready);setTimeout(ready,1200);setTimeout(ready,4000);
W.AppTabs={native:native};
/* her words (1 December 2026): "I was very clear about wanting all the browsing being kept in-house. Right now the links open on Safari
   instead on Ingenium's in-app browser like it used to on Build 8.17. I want everything to stay within Ingenium's app and have the web
   pages open inside Ingenium in Ingenium's web browser". Every link to another site, from any page or any carried app (safe_html.js's
   guard asks window.__ingOpenOut first, 8.19), opens in a tab of the browser here wherever the app has its tab host; "Open in your own
   browser" in the browser's menu still hands a page to the computer's browser, at her choice. Where there is no tab host, as before. */
W.__ingOpenOut=function(href){if(!hostable())return false;var u=safe(href);if(!u)return false;
  try{if(!VIS)W.go("browser");}catch(e){}openUrl(u,{});return true;};
(function start(){var n=0;(function w(){if(install()){wrapGo();return;}if(++n<400)setTimeout(w,500);})();})();
function wrapGo(){var og=W.go;if(typeof og!=="function"||og.__r428)return;var ng=function(p){var r=og.apply(this,arguments);try{seen();}catch(e){}return r;};
  try{Object.keys(og).forEach(function(k){ng[k]=og[k];});}catch(e){}ng.__r428=true;W.go=ng;try{go=ng;}catch(e){}}
setInterval(function(){try{nav0();if(typeof W.go==="function"&&!W.go.__r428)wrapGo();}catch(e){}},3000);
W.IngBrowser={open:function(u){try{W.go("browser");}catch(e){}return openUrl(u,{});},list:function(){return list.slice();},active:function(){return active;},view:function(){return VIEW;},
  native:function(){return NATIVE;},features:function(){return FEAT;},data:function(){return DATA;},asAddress:asAddress,searchUrl:searchUrl,go:goTo,home:home,newTab:newTab,history:showHistory,
  clearSheet:clearSheet,lowered:function(){return lowered;},solids:function(){return frame()?solids():null;},covers:function(){return covers().length;},layoutSent:function(){return lastSent;}};
})();
;try{window.__ingParts["p428"]="running";}catch(_){}
</script>
