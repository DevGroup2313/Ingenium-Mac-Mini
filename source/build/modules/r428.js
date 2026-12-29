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
   Phaistos (3.12) keeps the page in its own colours (phaistos/design.css): the class names below are the ones it dresses.
   8.24 and Phaistos 3.14, her words (1 December 2026): "I want you to give Ingenium's and Phaistos' browsers their own Home page and their
   own "New Tab" pages the same way that Clavis has them. I want full parity with Clavis' browsers but repurposed for Ingenium and Phaistos
   and I also want for Clavis' search engine to be wired into both apps and their web browsers so that Clavis becomes truly embedded in their
   ecosystems and really function as the app's search engine to keep everything within the Offline Project family." Made as Clavis makes
   them (Clavis 168, src/browser.js builds 148 and 160, src/tabs.js), in the app's own colours:
   - the browser's Home, a tab of its own (⌂): the day, a greeting, four doors (a new tab, the search engine, the history, clearing), where
     she left off (the tabs open last time and the latest pages), her reading list and her favourites. The browser opens to it;
   - the New tab (+, Ctrl or ⌘ T), a tab of its own each time: her favourites (Edit takes one out), the sites she visits most with their
     logos (each can be put away), the reading list, the tabs closed and those open last time (Reopen them), and a privacy summary that says
     only what is true (the tracking marks cut from the addresses the browser opened, the sites kept only on this device, the web engine's
     own protection). Customise chooses what it shows, and whether the favourites bar stands under the address. An address typed there
     opens in that same tab; words are searched in Clavis's own tab;
   - the strip's head is the app's own: its name and its animated logo, pressed for fun as on Home (lent by r175 in Ingenium, by Phaistos's
     own runtime in Phaistos), which also brings the browser's Home. Her words (1 December 2026): "Clavis' button should not be placed on
     the top left corner of the browser, it looks misleading like it is Clavis' browser instead of Ingenium, please fold into one of the
     drop down panel list and replace the button with just Ingenium's title and its animate and clickable engine logo button";
   - a search engine of the family's own (modules/r430.js: Clavis) in a tab of its own, opened only when it is used (words typed in the
     address, the door on Home, or More, then its name in the list), at the end of the strip like any other tab, and closed like one.
     Where none is carried (Ingenium's Demo and Gift editions), words go to DuckDuckGo, as before. A private tab's words go to DuckDuckGo
     in a private tab, which keeps nothing, since Clavis keeps its own history;
   - the reading list (More, Add to the reading list) and the tracking marks taken off every address the browser opens (Clavis's own list,
     src/core.js cleanUrl), counted day by day for the privacy summary; all kept in the browser's own sealed store, as the history is.
   8.23 (another session, 1 December 2026): the page held to itself (#page-browser.active), scrolling on to the masthead; on a Mac the
   sites shown over the page as on Windows (desktop/make_ing_tabs.py CLEAR_PAGE); the host asked for as soon as the app is ready. */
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
#page-browser .wb-k{flex:0 0 auto;display:inline-grid;place-items:center;width:30px;height:30px;padding:0;margin:0;border-radius:9px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:var(--wbc-a);color:var(--ink-1,#241a33);cursor:pointer;
  box-shadow:var(--wbc-pop);
  transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease;-webkit-tap-highlight-color:transparent}
#page-browser .wb-k svg{width:16px;height:16px;display:block}
#page-browser .wb-k:hover:not(:disabled){transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .wb-k:active:not(:disabled){transform:translateY(1px);box-shadow:var(--wbc-seat);transition-duration:.06s}
#page-browser .wb-k:disabled{opacity:.45;cursor:default;box-shadow:var(--wbc-pop)}
/* 8.26: a key in use sits pressed into the strip, with no ring round it (her words, 2 December 2026: "remove the gold outlines from the Home and
   little home symbol buttons, they look weird just selected like that. I also want you to do the same thing to the Ingenium web browser as well
   with the purple outline") */
#page-browser .wb-k[aria-pressed="true"]{transform:translateY(1px);background:var(--wbc-b);box-shadow:var(--wbc-seat)}
#page-browser .wb-k:focus-visible,#page-browser .wb-tm:focus-visible,#page-browser .wb-site:focus-visible,#page-browser .wb-chip:focus-visible{outline:2.5px solid var(--accent,#6a3fb5);outline-offset:2px}
/* the address */
#page-browser .wb-addr{position:relative;flex:1 1 auto;min-width:0;display:flex;align-items:center;gap:8px;height:32px;padding:0 6px 0 12px;border-radius:10px;
  border:1px solid var(--hairline,rgba(106,63,181,.14));background:var(--wbc-well);
  box-shadow:var(--wbc-seat);overflow:hidden}
/* 8.26: the address, with the cursor in it, takes a brighter face and a deeper well, with no ring round it (her words, 2 December 2026: "do
   the same thing to the Ingenium web browser as well with the purple outline") */
#page-browser .wb-addr:focus-within{background:linear-gradient(180deg,#ffffff,var(--card-hi,#ffffff));box-shadow:inset 0 1px 4px rgba(40,22,68,.16),inset 0 0 0 1px var(--wbc-edge,rgba(106,63,181,.14)),0 1px 0 rgba(255,255,255,.8)}
body[data-theme="night"] #page-browser .wb-addr:focus-within{background:rgba(255,255,255,.06);box-shadow:inset 0 1px 4px rgba(0,0,0,.45),inset 0 0 0 1px rgba(255,255,255,.1)}
#page-browser .wb-in{flex:1 1 auto;min-width:0;height:100%;padding:0;margin:0;border:0;outline:0;background:transparent;box-shadow:none;color:var(--ink-1,#241a33);font:500 14.5px/1 var(--sans,system-ui,sans-serif)}
#page-browser .wb-in::placeholder{color:var(--ink-3,#7b7389);opacity:1}
#page-browser .wb-lock{flex:0 0 auto;display:inline-grid;place-items:center;width:18px;height:18px;color:#2f7a55}
#page-browser .wb-lock svg{width:15px;height:15px}
#page-browser .wb-lock.mask{color:var(--accent,#6a3fb5)}
#page-browser .wb-insecure{flex:0 0 auto;padding:3px 8px;border-radius:999px;font:600 11.5px/1 var(--sans,system-ui,sans-serif);color:#8a4b12;background:rgba(214,140,60,.16)}
#page-browser .wb-zoom{flex:0 0 auto;height:24px;padding:0 9px;border-radius:999px;border:1px solid var(--hairline,rgba(106,63,181,.14));background:var(--wbc-a);
  color:var(--ink-2,#4b4359);font:600 11.5px/1 var(--sans,system-ui,sans-serif);cursor:pointer;box-shadow:0 1px 0 rgba(96,62,150,.12)}
#page-browser .wb-star{flex:0 0 auto;display:inline-grid;place-items:center;width:28px;height:28px;padding:0;border:0;border-radius:9px;background:transparent;color:var(--ink-3,#7b7389);cursor:pointer;transition:transform .16s,color .16s}
#page-browser .wb-star svg{width:16px;height:16px}
#page-browser .wb-star:hover{transform:translateY(-1px);color:var(--ink-1,#241a33)}
#page-browser .wb-star[aria-pressed="true"]{color:#b8892c}
#page-browser .wb-star[aria-pressed="true"] svg path{fill:currentColor}
#page-browser .wb-prog{position:absolute;left:0;bottom:0;height:2px;width:0;background:var(--accent,#6a3fb5);border-radius:2px;transition:width .3s ease}
/* the tabs */
#page-browser .wb-tab{position:relative;flex:0 0 auto;display:inline-flex;align-items:center;max-width:236px;height:30px;padding:0 4px 0 0;border-radius:10px;
  border:1px solid var(--hairline,rgba(106,63,181,.14));background:var(--wbc-a);
  box-shadow:var(--wbc-pop);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-browser .wb-tab:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .wb-tab.on{transform:translateY(1px);background:var(--wbc-b);box-shadow:var(--wbc-seat)}
#page-browser .wb-tab.on:hover{transform:translateY(1px)}
#page-browser .wb-tm{display:inline-flex;align-items:center;gap:8px;min-width:0;height:100%;padding:0 4px 0 9px;margin:0;border:0;border-radius:10px;background:transparent;box-shadow:none;
  color:var(--ink-1,#241a33);font:600 13px/1 var(--sans,system-ui,sans-serif);cursor:pointer}
#page-browser .wb-tt{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:150px}
#page-browser .wb-tab.priv .wb-tt::before{content:"";display:inline-block;width:6px;height:6px;margin:0 7px 1px 0;border-radius:50%;background:var(--accent,#6a3fb5);vertical-align:middle}
#page-browser .wb-ic{flex:0 0 auto;display:inline-grid;place-items:center;width:18px;height:18px;border-radius:5px;color:#fff;font:700 10.5px/1 var(--sans,system-ui,sans-serif);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 1px 1px rgba(20,10,40,.2)}
#page-browser .wb-fav,.wb-menu .wb-fav{flex:0 0 auto;width:17px;height:17px;border-radius:4px;object-fit:contain}
#page-browser .wb-tab.loading .wb-ic,#page-browser .wb-tab.loading .wb-fav{animation:wbBreath 1.1s ease-in-out infinite}
@keyframes wbBreath{50%{opacity:.45}}
#page-browser .wb-x{flex:0 0 auto;display:inline-grid;place-items:center;width:20px;height:20px;padding:0;margin:0;border:0;border-radius:7px;background:transparent;color:var(--ink-3,#7b7389);cursor:pointer;transition:background .14s,color .14s}
#page-browser .wb-x svg{width:12px;height:12px}
#page-browser .wb-x:hover{background:rgba(40,40,48,.08);color:var(--ink-1,#241a33)}  /* 8.23: no purple shading on hover (her rule) */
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
  background:var(--wbc-a);color:var(--ink-1,#241a33);font:600 13.5px/1.2 var(--sans,system-ui,sans-serif);
  box-shadow:var(--wbc-pop);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease;cursor:default}
#page-browser .wb-chip:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .wb-note{margin:0 auto;max-width:64ch;font-size:15px;line-height:1.55;color:var(--ink-3,#7b7389)}
#page-browser .wb-sec{max-width:1000px;margin:30px auto 0;text-align:left}
#page-browser .wb-sec h3{margin:0 0 12px;font:600 13px/1 var(--sans,system-ui,sans-serif);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3,#7b7389)}
#page-browser .wb-sites{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:12px}
#page-browser .wb-site{position:relative;display:flex;align-items:center;gap:10px;min-width:0;padding:11px 12px;border-radius:14px;border:1px solid var(--hairline,rgba(106,63,181,.14));
  background:var(--wbc-a);color:var(--ink-1,#241a33);text-decoration:none;font:600 13.5px/1.25 var(--sans,system-ui,sans-serif);cursor:pointer;text-align:left;
  box-shadow:var(--wbc-pop);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-browser .wb-site:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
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
#page-browser .wb-hr:hover{background:rgba(40,40,48,.05);transform:translateX(3px)}
#page-browser .wb-hr .wb-site{flex:1 1 auto;padding:0;border:0;background:none;box-shadow:none;transform:none}
#page-browser .wb-hr time{flex:0 0 auto;font-size:12px;color:var(--ink-3,#7b7389)}
#page-browser .wb-empty{color:var(--ink-3,#7b7389);font-size:15px;line-height:1.55}
/* menus and the sheet, over the page */
.wb-menu{position:fixed;z-index:920;min-width:240px;max-width:min(380px,94vw);padding:6px;border-radius:14px;border:1px solid var(--hairline,rgba(106,63,181,.16));
  background:var(--wbc-b);color:var(--ink-1,#241a33);
  box-shadow:0 0 0 1px var(--wbc-edge),0 3px 0 rgba(var(--wbc-f),var(--wbc-l8)),0 18px 36px -12px rgba(var(--wbc-f),var(--wbc-d)),0 30px 60px -30px rgba(var(--wbc-f),var(--wbc-d7))}
.wb-mi{display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;padding:9px 11px;margin:0;border:0;border-radius:9px;background:transparent;box-shadow:none;
  color:inherit;font:500 13.5px/1.2 var(--sans,system-ui,sans-serif);text-align:left;cursor:pointer;
  transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease,background-color .12s ease}
/* 8.26: an entry rises under the pointer as every key of the app does (her words, 2 December 2026: "I also want the app's signature raised upon
   hover 3D popped out look for this drop down menu instead of this flat grey look"): plain words on the menu's face at rest; under the pointer
   or the keyboard's focus a matte key, lifted two pixels on its firm lip and soft shadow; pressed, it sits in its seat */
.wb-mi:hover:not(:disabled),.wb-mi:focus-visible{background:var(--wbc-a);outline:0;transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
.wb-mi:active:not(:disabled){transform:translateY(1px);box-shadow:var(--wbc-seat);background:var(--wbc-b);transition-duration:.06s}
.wb-menu .wb-k{flex:0 0 auto;display:inline-grid;place-items:center;height:32px;padding:0 14px;margin:0;border:0;border-radius:10px;cursor:pointer;
  font:600 13px/1 var(--sans,system-ui,sans-serif);color:var(--ink-1,#241a33);background:var(--wbc-a);box-shadow:var(--wbc-pop);
  transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
.wb-menu .wb-k:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
.wb-menu .wb-k:active{transform:translateY(1px);box-shadow:var(--wbc-seat);transition-duration:.06s}
body[data-motion="minimal"] .wb-mi,body[data-motion="minimal"] .wb-menu .wb-k{transition:none}
body[data-motion="minimal"] .wb-mi:hover:not(:disabled),body[data-motion="minimal"] .wb-menu .wb-k:hover{transform:none}
@media (prefers-reduced-motion:reduce){.wb-mi,.wb-menu .wb-k{transition:none}.wb-mi:hover:not(:disabled),.wb-menu .wb-k:hover{transform:none}}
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
body[data-theme="night"] #page-browser .wb-addr{background:var(--wbc-well);box-shadow:var(--wbc-seat)}
body[data-theme="night"] #page-browser .wb-hq{background:rgba(255,255,255,.04)}
body[data-theme="night"] #page-browser .wb-lock{color:#7fc79f}
body[data-theme="night"] #page-browser .wb-insecure{color:#f0b37a;background:rgba(214,140,60,.18)}
body[data-theme="night"] #page-browser .wb-x:hover{background:rgba(255,255,255,.08)}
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
/* ---------- 8.23: the browser's own tabs (Home, New tab, Clavis), its Home and its New tab, the favourites bar, Clavis's frame ---------- */
#page-browser,.wb-menu{--wbc-a:var(--card-hi,#ffffff);--wbc-b:var(--card-lo,#f4f0f9);--wbc-edge:var(--hairline,rgba(106,63,181,.14));--wbc-ink:var(--ink-1,#241a33);--wbc-ink2:var(--ink-2,#4b4359);
  --wbc-ink3:var(--ink-3,#7b7389);--wbc-acc:var(--accent,#6a3fb5);--wbc-lip:rgba(96,62,150,.14);--wbc-drop:rgba(60,34,110,.11);--wbc-wash:rgba(106,63,181,.06);--wbc-well:rgba(40,22,68,.07);
  --wbc-f:40,22,68;--wbc-l:.22;--wbc-l8:.176;--wbc-d:.2;--wbc-d7:.14;--wbc-d12:.24}
/* 8.26: one matte lift for every key, tab, tile, chip, round key and card of the browser (her words, 2 December 2026: "The buttons are too
   flat and do not have that slight popped out and raised upon hover look animation that it initally had ... the little arrow keys and the
   round buttons are still too high and raised"; then, of a lighter lift with a lit top edge: "No they are still too glossy and flat"), as in
   the fifth preview: a plain face (no sheen, no lit top edge), a fine rim, a firm two-pixel lip and a soft shadow at rest; under the pointer
   it rises two pixels on a four-pixel lip and a deeper shadow; pressed or in use, it sits in a seat on the back face. The colour of the lip
   and shadow is the family's own (--wbc-f, with its strengths), by day and by night; Phaistos sets its own (phaistos/design.css) */
#page-browser,.wb-menu{--wbc-pop:inset 0 -1.5px 0 rgba(var(--wbc-f),.14),0 0 0 1px var(--wbc-edge),0 2px 0 rgba(var(--wbc-f),var(--wbc-l)),0 5px 8px -3px rgba(var(--wbc-f),var(--wbc-d)),0 10px 16px -10px rgba(var(--wbc-f),var(--wbc-d7));
  --wbc-pop-hi:inset 0 -1.5px 0 rgba(var(--wbc-f),.14),0 0 0 1px var(--wbc-edge),0 4px 0 rgba(var(--wbc-f),var(--wbc-l)),0 9px 12px -4px rgba(var(--wbc-f),var(--wbc-d)),0 16px 24px -12px rgba(var(--wbc-f),var(--wbc-d7));
  --wbc-card:inset 0 -2px 0 rgba(var(--wbc-f),.08),0 0 0 1px var(--wbc-edge),0 3px 0 rgba(var(--wbc-f),var(--wbc-l8)),0 14px 26px -16px rgba(var(--wbc-f),var(--wbc-d));
  --wbc-card-hi:inset 0 -2px 0 rgba(var(--wbc-f),.08),0 0 0 1px var(--wbc-edge),0 4px 0 rgba(var(--wbc-f),var(--wbc-l8)),0 18px 30px -16px rgba(var(--wbc-f),var(--wbc-d));
  --wbc-seat:inset 0 2px 5px rgba(var(--wbc-f),var(--wbc-d12)),0 0 0 1px var(--wbc-edge)}
body[data-theme="night"] #page-browser,body[data-theme="night"] .wb-menu{--wbc-lip:rgba(0,0,0,.42);--wbc-drop:rgba(0,0,0,.40);--wbc-wash:rgba(255,255,255,.05);--wbc-well:rgba(0,0,0,.3);
  --wbc-f:0,0,0;--wbc-l:.75;--wbc-l8:.6;--wbc-d:.55;--wbc-d7:.385;--wbc-d12:.66}
#page-browser .wb-ti{flex:0 0 auto;display:inline-grid;place-items:center;width:18px;height:18px;color:var(--wbc-acc)}
#page-browser .wb-ti svg{width:16px;height:16px}
#page-browser .wb-tab.engine .wb-tm{padding-right:6px}
/* 8.24: the strip's head, the app's own: its logo (lent by the app: r175's seal in Ingenium, the gold Phi in Phaistos) and its name */
#page-browser .wb-brand{flex:0 0 auto;display:inline-flex;align-items:center;gap:9px;height:38px;padding:0 12px 0 4px;margin:0 2px 0 0;border:0;border-radius:12px;background:transparent;
  box-shadow:none;color:var(--wbc-ink);cursor:pointer;-webkit-user-select:none;user-select:none}
#page-browser .wb-bseal{flex:0 0 auto;display:inline-grid;place-items:center;width:34px;height:34px}
#page-browser .wb-bseal .hx-seal{width:34px;height:34px}
/* 8.26: the lent logo is a 44 px key in a 34 px place; centred on it, so its disc no longer runs into the name (her words, 2 December 2026:
   "Ingenium's logo is way too close to the title on top of the browser's header, please fix it"), and the name stands 12 px clear of it */
#page-browser .wb-bseal .r175-seal{margin:0 -5px}
#page-browser .wb-brand .wb-bname{margin-left:4px}
#page-browser .wb-bname{padding:0;margin:0;border:0;background:none;box-shadow:none;color:var(--wbc-ink);cursor:pointer;
  font:600 14px/1 var(--serif,"Cormorant Garamond",Georgia,serif);letter-spacing:.26em;text-transform:uppercase;transition:transform .16s cubic-bezier(.34,1.35,.64,1)}
#page-browser .wb-bname:hover{transform:translateY(-1px)}
#page-browser .wb-bname:focus-visible{outline:2.5px solid var(--wbc-acc);outline-offset:3px;border-radius:6px}
@media (max-width:760px){#page-browser .wb-bname{display:none}}
#page-browser .wb-eseal{flex:0 0 auto;width:20px;height:20px;border-radius:50%;object-fit:contain}
#page-browser .wb-ewrap{position:absolute;inset:0}
#page-browser .wb-eframe{position:absolute;inset:0;width:100%;height:100%;border:0;margin:0;padding:0;display:block;background:transparent;color-scheme:normal}
#page-browser .wb-ewait{position:absolute;inset:0;display:grid;place-items:center;padding:24px;text-align:center;font-size:15px;line-height:1.5;color:var(--wbc-ink3)}
#page-browser .wb-ewait .wb-k{width:auto;padding:0 16px;margin-top:12px}
/* the favourites bar, under the address (Customise) */
#page-browser .wb-favbar{display:flex;align-items:center;gap:8px;min-width:0;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;padding:3px 2px 5px;margin:-2px 0 -4px}
#page-browser .wb-favbar::-webkit-scrollbar{display:none}
#page-browser .wb-fb{flex:0 0 auto;display:inline-flex;align-items:center;gap:7px;max-width:190px;height:28px;padding:0 11px 0 8px;margin:0;border-radius:999px;border:1px solid var(--wbc-edge);
  background:var(--wbc-a);color:var(--wbc-ink);font:600 12.5px/1 var(--sans,system-ui,sans-serif);cursor:pointer;
  box-shadow:var(--wbc-pop);transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease}
#page-browser .wb-fb span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .wb-fb .wb-fav,#page-browser .wb-fb .wb-ic{width:15px;height:15px;font-size:9px}
#page-browser .wb-fb:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .wb-fb:active{transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(40,22,68,.16);transition-duration:.06s}
/* Home and the New tab: a column of raised cards, as Clavis's */
#page-browser .wb-start.wb-pages{padding:0;text-align:left}
#page-browser .wb-pg{max-width:1000px;margin:0 auto;padding:30px 28px 40px;box-sizing:border-box}
#page-browser .nh-head{display:flex;align-items:center;gap:16px;margin:4px 0 24px}
/* 8.26: the Home a calm hall (Clavis build 169's, in the app's own colours; see drawHome): the welcome alone in the middle, four round ways,
   where she left off in one slim card */
#page-browser .nh-hall{max-width:760px;margin:0 auto;padding:6vh 16px 40px;display:flex;flex-direction:column;align-items:center}
#page-browser .nh-hero{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;margin-bottom:30px}
#page-browser .nh-seal-hero{display:inline-flex;align-items:center;justify-content:center;width:72px;height:72px;margin-bottom:8px}
#page-browser .nh-hall .nt-day{letter-spacing:.32em}
#page-browser .wb-pg .nh-hall .nh-title{font:500 clamp(36px,3.8vw,46px)/1.06 var(--serif,"Cormorant Garamond",Georgia,serif);margin:2px 0 1px;color:var(--wbc-ink)}
#page-browser .nh-hall .nh-sub{font-size:16px;line-height:1.5;color:var(--wbc-ink3);max-width:34rem}
#page-browser .nh-ways{display:flex;justify-content:center;gap:22px;margin:0 0 34px;flex-wrap:wrap}
#page-browser .nh-way{display:flex;flex-direction:column;align-items:center;gap:8px;width:86px;padding:0;margin:0;border:0;background:none;box-shadow:none;cursor:pointer;outline:none;
  -webkit-tap-highlight-color:transparent;color:inherit;font:inherit}
#page-browser .nh-way-medal{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--wbc-acc);background:var(--wbc-a);
  box-shadow:var(--wbc-pop);
  transition:transform .28s cubic-bezier(.34,1.35,.64,1),box-shadow .28s ease}
#page-browser .nh-way-medal svg{width:18px;height:18px;transition:transform .28s cubic-bezier(.34,1.35,.64,1)}
#page-browser .nh-way:hover .nh-way-medal,#page-browser .nh-way:focus-visible .nh-way-medal{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .nh-way:hover .nh-way-medal svg{transform:rotate(-6deg)}
#page-browser .nh-way:active .nh-way-medal{transform:translateY(1px);box-shadow:var(--wbc-seat);transition-duration:.06s}
#page-browser .nh-way:focus-visible .nh-way-medal{outline:2px solid var(--wbc-acc);outline-offset:3px}
#page-browser .nh-way-t{font:600 12px/1.3 var(--sans,system-ui,sans-serif);color:var(--wbc-ink2);text-align:center}
/* 8.26: where she left off, short (her words, 2 December 2026: "I also don't like the "Pick up where you left off" cards please redesign them,
   they are too wide and long and goes againt my preference and rules"): its name on a small raised label, and four short tiles at most (or,
   by the switch PICK, four round keys as the New tab's shelf) */
#page-browser .nh-pick{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%}
#page-browser .nh-pick .nt-tiles{justify-content:center}
#page-browser .nh-pick .nt-none{text-align:center}
#page-browser .wb-pg .nh-pick-h{margin:0;padding:5px 12px;border:0;border-radius:999px;font:600 13.5px/1 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--wbc-ink);
  background:var(--wbc-a);box-shadow:var(--wbc-pop)}
/* 8.26: the New tab, one shelf (her choice, 2 December 2026: "For the previews, I choose option A - the one shelf look"), every key low
   ("please make sure you reduce the buttons height") and nothing long and wide: the shelf of round keys, two cards of short tiles, chips */
#page-browser .nt-chip{display:inline-flex;align-items:center;gap:5px;height:22px;padding:0 10px;margin:0;border:0;border-radius:999px;cursor:pointer;white-space:nowrap;
  font:600 11.5px/1 var(--sans,system-ui,sans-serif);color:var(--wbc-ink2);background:var(--wbc-a);
  box-shadow:var(--wbc-pop);transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease}
#page-browser .nt-chip:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .nt-chip:active{transform:translateY(1px);box-shadow:var(--wbc-seat)}
#page-browser .nt-chip svg{width:13px;height:13px;color:var(--wbc-acc)}
#page-browser .nt-shelf{display:flex;flex-wrap:wrap;justify-content:center;gap:16px 12px;margin:4px 0 24px}
#page-browser .nt-shelf .nt-tilewrap{width:76px}
#page-browser .nt-shelf .nt-tile{gap:7px;padding:2px 2px 4px}
#page-browser .nt-shelf .nt-tile .nt-plate,#page-browser .nt-shelf .nt-tile.big .nt-plate{width:38px;height:38px;border-radius:50%;border:0;box-shadow:var(--wbc-pop)}
#page-browser .nt-shelf .nt-tile:hover .nt-plate{box-shadow:var(--wbc-pop-hi)}
#page-browser .nt-shelf .nt-tile:active .nt-plate{box-shadow:var(--wbc-seat)}
#page-browser .nt-shelf .nt-tile:hover{transform:translateY(-2px)}
#page-browser .nt-shelf .nt-plate .wb-fav,#page-browser .nt-shelf .nt-tile.big .nt-plate .wb-fav{width:22px;height:22px;border-radius:5px}
#page-browser .nt-shelf .nt-plate .wb-ic,#page-browser .nt-shelf .nt-tile.big .nt-plate .wb-ic{width:22px;height:22px;border-radius:6px;font-size:11px}
#page-browser .nt-shelf .nt-name{font-size:11.5px}
#page-browser .nt-shelf .nt-when{display:block;margin-top:-4px;font:500 10.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--wbc-ink3);text-align:center}
#page-browser .nt-shelf .nt-x{margin-left:14px;width:18px;height:18px;font-size:12px}
#page-browser .nt-shelf .nt-fav .nt-tile::after{content:"";position:absolute;top:-1px;left:50%;margin-left:11px;width:13px;height:13px;pointer-events:none;
  background:radial-gradient(circle at 35% 30%,#fff4cf,#d9b45a 55%,#a8843e);clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
#page-browser .nt-shelf .nt-tile{position:relative}
#page-browser .nt-cols.nt-cols2{grid-template-columns:1fr 1fr;gap:16px}
#page-browser .nt-cols.nt-cols2 > .nt-sec{margin-bottom:0;padding:13px 15px 14px}
#page-browser .wb-pg .nt-cols.nt-cols2 .nt-h2{font-size:17px;margin-bottom:2px}
#page-browser .nt-tiles{display:flex;flex-wrap:wrap;gap:10px}
#page-browser .nt-stilewrap{position:relative}
#page-browser .nt-stile{display:flex;flex-direction:column;align-items:flex-start;gap:5px;width:118px;padding:9px 10px 8px;margin:0;border:0;border-radius:12px;cursor:pointer;text-align:left;
  color:var(--wbc-ink);background:var(--wbc-a);
  box-shadow:var(--wbc-pop);transition:transform .25s cubic-bezier(.34,1.35,.64,1),box-shadow .25s ease}
#page-browser .nt-stile:hover{transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
#page-browser .nt-stile:active{transform:translateY(1px);box-shadow:var(--wbc-seat);transition-duration:.06s}
#page-browser .nt-stile:focus-visible{outline:2px solid var(--wbc-acc);outline-offset:2px}
#page-browser .nt-stile .wb-fav,#page-browser .nt-stile .wb-ic{width:20px;height:20px;border-radius:6px;font-size:9.5px}
#page-browser .nt-stile b{font:600 11.5px/1.25 var(--sans,system-ui,sans-serif);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;max-width:100%;min-height:2.5em}
/* 8.27: every short tile the same size and height, its title given two lines whether it needs them or not, its time at the foot (her words,
   2 December 2026: "I also don't like how the "Pick up where you left off" cards are all different sizes and heights") */
#page-browser .nt-stile{height:92px;box-sizing:border-box;justify-content:flex-start;flex:0 0 118px}
#page-browser .nt-stile small{margin-top:auto}
#page-browser .nt-stile small{font-size:10.5px;color:var(--wbc-ink3);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .nt-stilewrap .nt-x{top:-6px;left:auto;right:-6px;margin:0;width:18px;height:18px;font-size:12px}
#page-browser .nt-stilewrap:hover .nt-x{opacity:1}
#page-browser .nt-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:18px 0 0}
@media (max-width:760px){#page-browser .nt-cols.nt-cols2{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){#page-browser .nh-way:hover .nh-way-medal,#page-browser .nh-way:hover .nh-way-medal svg{transform:none}}
body[data-motion="minimal"] #page-browser .nh-way:hover .nh-way-medal,body[data-motion="minimal"] #page-browser .nh-way:hover .nh-way-medal svg{transform:none}
@media (max-width:640px){#page-browser .nh-ways{gap:18px}}

#page-browser .nh-titles{display:flex;flex-direction:column;gap:6px;min-width:0}
#page-browser .nt-day{font:600 11px/1 var(--sans,system-ui,sans-serif);letter-spacing:.3em;text-transform:uppercase;color:var(--wbc-acc)}
#page-browser .wb-pg .nh-title{margin:0;padding:0;border:0;font:500 clamp(30px,3vw,36px)/1.1 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--wbc-ink)}
#page-browser .nh-sub{margin:0;font-size:15px;line-height:1.45;color:var(--wbc-ink2)}
#page-browser .nh-doors{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-bottom:28px}
#page-browser .nh-doors.three{grid-template-columns:repeat(3,minmax(0,1fr))}
#page-browser .nh-door{display:flex;flex-direction:column;gap:6px;padding:16px 17px 18px;border-radius:18px;border:1px solid var(--wbc-edge);cursor:pointer;text-align:left;
  background:var(--wbc-a);color:var(--wbc-ink);font:inherit;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 3px 0 var(--wbc-lip),0 12px 24px -10px var(--wbc-drop);transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease}
#page-browser .nh-door:hover,#page-browser .nh-door:focus-visible{transform:translateY(-4px);outline:none;box-shadow:inset 0 1px 0 rgba(255,255,255,.85),0 5px 0 var(--wbc-lip),0 18px 30px -12px var(--wbc-drop)}
#page-browser .nh-door:focus-visible{box-shadow:0 0 0 2.5px var(--wbc-acc),0 5px 0 var(--wbc-lip)}
#page-browser .nh-door:active{transform:translateY(1px);transition-duration:.06s;box-shadow:inset 0 2px 5px rgba(40,22,68,.16),0 1px 0 var(--wbc-lip)}
#page-browser .nh-door b{font:600 17px/1.25 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--wbc-ink)}
#page-browser .nh-door > span:not(.nh-ic){font-size:13px;line-height:1.4;color:var(--wbc-ink3)}
#page-browser .nh-ic{display:inline-flex;width:30px;height:30px;color:var(--wbc-acc);transition:transform .26s cubic-bezier(.34,1.35,.64,1)}
#page-browser .nh-ic svg,#page-browser .nh-ic img{width:100%;height:100%}
#page-browser .nh-ic img{border-radius:50%;object-fit:contain}
#page-browser .nh-door:hover .nh-ic{transform:translateY(-2px) rotate(-6deg)}
#page-browser .nt-head{display:flex;align-items:center;gap:12px;margin-bottom:22px}
#page-browser .nt-fill{flex:1}
#page-browser .nt-sec{margin:0 0 22px;padding:17px 18px 19px;border-radius:18px;border:1px solid var(--wbc-edge);background:var(--wbc-a);
  box-shadow:var(--wbc-card);transition:transform .22s cubic-bezier(.34,1.35,.64,1),box-shadow .22s ease}
#page-browser .nt-sec:hover{transform:translateY(-2px);box-shadow:var(--wbc-card-hi)}
#page-browser .nt-sh{display:flex;align-items:baseline;gap:14px;margin-bottom:13px}
#page-browser .wb-pg .nt-h2{margin:0;padding:0;border:0;font:600 24px/1.1 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--wbc-ink)}
#page-browser .wb-pg .nt-cols .nt-h2{font-size:21px}
#page-browser .nt-sh .nt-link{margin-left:auto}
#page-browser .nt-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:16px 11px}
#page-browser .nt-grid.big{grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:19px 13px}
#page-browser .nt-tilewrap{position:relative}
#page-browser .nt-tile{display:flex;flex-direction:column;align-items:center;gap:9px;width:100%;padding:3px 3px 6px;margin:0;border:0;border-radius:14px;background:none;box-shadow:none;color:var(--wbc-ink2);cursor:pointer;
  font:inherit;transition:transform .2s cubic-bezier(.34,1.35,.64,1)}
#page-browser .nt-tile:hover{transform:translateY(-4px) scale(1.03)}
#page-browser .nt-tile:active{transform:translateY(1px) scale(.99);transition-duration:.06s}
#page-browser .nt-tile:focus-visible{outline:2.5px solid var(--wbc-acc);outline-offset:3px}
#page-browser .nt-plate{display:inline-flex;align-items:center;justify-content:center;width:64px;height:64px;border-radius:18px;border:1px solid var(--wbc-edge);
  background:var(--wbc-a);box-shadow:var(--wbc-pop);transition:box-shadow .18s ease}
#page-browser .nt-tile:hover .nt-plate{box-shadow:var(--wbc-pop-hi)}
#page-browser .nt-tile.big .nt-plate{width:84px;height:84px;border-radius:22px}
#page-browser .nt-plate .wb-fav{width:34px;height:34px;border-radius:6px}
#page-browser .nt-tile.big .nt-plate .wb-fav{width:46px;height:46px;border-radius:8px}
#page-browser .nt-plate .wb-ic{width:34px;height:34px;border-radius:10px;font-size:16px}
#page-browser .nt-tile.big .nt-plate .wb-ic{width:46px;height:46px;border-radius:12px;font-size:21px}
#page-browser .nt-name{max-width:100%;text-align:center;font:500 13px/1.25 var(--sans,system-ui,sans-serif);overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
#page-browser .nt-x{position:absolute;top:-4px;left:50%;margin:0 0 0 26px;width:22px;height:22px;padding:0;display:inline-grid;place-items:center;border-radius:50%;border:1px solid var(--wbc-edge);
  background:var(--wbc-a);box-shadow:0 2px 6px var(--wbc-drop);color:var(--wbc-ink2);font:600 14px/1 var(--sans,system-ui,sans-serif);opacity:0;transition:opacity .12s ease,transform .14s ease;cursor:pointer}
#page-browser .nt-x:hover{transform:scale(1.1)}
#page-browser .nt-tilewrap:hover .nt-x,#page-browser .nt-x:focus-visible,#page-browser .nt-grid.editing .nt-x{opacity:1}
#page-browser .nt-grid.big .nt-x{margin-left:34px}
#page-browser .nt-grid.editing .nt-tile{animation:wbJiggle .32s ease-in-out infinite alternate}
@keyframes wbJiggle{from{transform:rotate(-1deg)}to{transform:rotate(1deg)}}
#page-browser .nt-cols{display:grid;grid-template-columns:1fr 1fr;gap:22px}
#page-browser .nt-cols > .nt-sec{margin-bottom:22px}
#page-browser .nt-rowwrap{position:relative}
#page-browser .nt-x.row{top:50%;left:auto;right:6px;margin:-11px 0 0}
#page-browser .nt-rowwrap:hover .nt-x.row{opacity:1}
#page-browser .nt-row{display:flex;align-items:center;gap:11px;width:100%;padding:8px 9px;margin:0 0 3px;border-radius:11px;border:1px solid transparent;background:none;box-shadow:none;
  color:var(--wbc-ink);font:inherit;text-align:left;cursor:pointer;transition:transform .16s cubic-bezier(.34,1.35,.64,1),box-shadow .16s ease,background .16s ease}
#page-browser .nt-row:hover{transform:translateY(-2px);border-color:var(--wbc-edge);background:var(--wbc-a);box-shadow:var(--wbc-pop-hi)}
#page-browser .nt-row:active{transform:translateY(1px);box-shadow:inset 0 2px 4px rgba(40,22,68,.14);transition-duration:.06s}
#page-browser .nt-row:focus-visible{outline:2.5px solid var(--wbc-acc);outline-offset:1px}
#page-browser .nt-rt{display:flex;flex-direction:column;gap:2px;min-width:0}
#page-browser .nt-rt b{font-weight:600;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .nt-rt small{font-size:12px;color:var(--wbc-ink3);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#page-browser .nt-none{margin:3px 0;font-size:14px;line-height:1.5;color:var(--wbc-ink3)}
#page-browser .nt-last{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:12px;padding:9px 11px;border-radius:12px;background:var(--wbc-wash);font-size:13.5px;color:var(--wbc-ink2)}
#page-browser .nt-last .wb-k{width:auto;height:30px;padding:0 13px;font:600 12.5px/1 var(--sans,system-ui,sans-serif)}
#page-browser .nt-pgrid{display:grid;grid-template-columns:1fr 1fr 2fr;gap:14px}
#page-browser .nt-pc{display:flex;flex-direction:column;gap:5px;padding:16px 17px;border-radius:16px;border:1px solid var(--wbc-edge);background:var(--wbc-a);cursor:pointer;
  box-shadow:var(--wbc-card);transition:transform .18s cubic-bezier(.34,1.35,.64,1),box-shadow .18s ease}
#page-browser .nt-pc:hover,#page-browser .nt-pc:focus-visible{transform:translateY(-2px);outline:none;box-shadow:var(--wbc-card-hi)}
#page-browser .nt-pc:active{transform:translateY(1px);transition-duration:.06s}
#page-browser .nt-pc b{font:600 32px/1 var(--serif,"Cormorant Garamond",Georgia,serif);color:var(--wbc-ink);font-variant-numeric:lining-nums tabular-nums}
#page-browser .nt-pc span{font-size:13.5px;line-height:1.4;color:var(--wbc-ink2)}
#page-browser .nt-pc small{font-size:12px;color:var(--wbc-ink3)}
#page-browser .nt-pc .wb-shield{display:inline-flex;width:30px;height:30px;color:var(--wbc-acc)}
#page-browser .nt-pc .wb-shield svg{width:100%;height:100%}
#page-browser .nt-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:3px 6px;margin:8px 0 0;padding-top:18px;border-top:1px solid var(--wbc-edge);font-size:13px;color:var(--wbc-ink3)}
#page-browser .nt-link{padding:0;margin:0;border:0;background:none;box-shadow:none;color:var(--wbc-acc);font:600 13.5px/1.4 var(--sans,system-ui,sans-serif);cursor:pointer;text-decoration:underline;text-underline-offset:3px}
#page-browser .nt-link:focus-visible{outline:2.5px solid var(--wbc-acc);outline-offset:2px}
.wb-menu .nt-ck{display:flex;align-items:center;gap:10px;margin:0;padding:7px 9px;border-radius:9px;font-size:13.5px;cursor:pointer;transition:transform .2s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease}
.wb-menu .nt-ck:hover{background:var(--wbc-a);transform:translateY(-2px);box-shadow:var(--wbc-pop-hi)}
.wb-menu .nt-ck input{accent-color:var(--accent,#6a3fb5)}
body[data-theme="night"] #page-browser .nh-door,body[data-theme="night"] #page-browser .nt-plate,body[data-theme="night"] #page-browser .nt-pc,body[data-theme="night"] #page-browser .wb-fb,
body[data-theme="night"] #page-browser .nt-row:hover{box-shadow:var(--wbc-pop-hi)}
body[data-motion="minimal"] #page-browser :is(.nh-door,.nh-ic,.nt-sec,.nt-tile,.nt-row,.nt-pc,.wb-fb){transition:none}
body[data-motion="minimal"] #page-browser .nt-grid.editing .nt-tile{animation:none}
@media (prefers-reduced-motion:reduce){#page-browser :is(.nh-door,.nh-ic,.nt-sec,.nt-tile,.nt-row,.nt-pc,.wb-fb){transition:none}#page-browser .nt-grid.editing .nt-tile{animation:none}}
@media (max-width:900px){#page-browser .nh-doors,#page-browser .nh-doors.three{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){#page-browser .nt-cols{grid-template-columns:1fr}#page-browser .nt-pgrid{grid-template-columns:1fr 1fr}#page-browser .nt-pc.wide{grid-column:1 / -1}#page-browser .wb-pg{padding:22px 16px 28px}}
@media (max-width:520px){#page-browser .nh-doors,#page-browser .nh-doors.three{grid-template-columns:1fr}}
/* ============ 8.26 · THE BROWSER FILLS THE WINDOW (Ingenium 8.26 and Phaistos 3.17, 2 December 2026) ============
   Her words (2 December 2026): "I want the web browser for Ingenium and Phaistos to fill the whole screen and I don't want the app and its
   side navigation bar in view. I want a path back through the app but I want full parity with Clavis' web browser and have Ingenium and
   Phaistos' browsers fill the entire page on the app. I want them to look and behave like proper web browsers but with more enhanced
   features and a much more refined and polished look." Laid out as Clavis lays out its own (src/clavis.css, build 147: the tab strip at the
   very top of the window, the address under it, the page filling the rest): while the browser is the page open it covers the whole window
   (html.wb-full); the app's top bar, its side navigation and its foot are out of view and out of reach (8.27: the side keys stay, standing on the browser's own page as on Clavis's);
   the head of the strip (the app's own logo and its name) is the way back to the page she came from, as the tab at the head of Clavis's strip brings
   Clavis's own page. The sticky notes still float over the page (#notesLayer stands above it), and the browser's menu (⋯) carries the way
   back, Schedae's quick notes and Day or night. Nothing slides when the browser opens: it is laid at once, so a site's own view is placed
   exactly where the page shows it. */
html.wb-full,html.wb-full body{overflow:hidden !important;overscroll-behavior:none}
html.wb-full .topbar,html.wb-full .shell > .dock,html.wb-full .main > :not(#page-browser){visibility:hidden !important;pointer-events:none !important}
/* 8.27: the side keys stay, standing on the browser's own page as Clavis's side buttons stand on its page (her words, 2 December 2026: "the
   side buttons are all missing from the web browser page"; then, of a separate column: "I don't want the side buttons to outside of the page.
   I want them to be a part of the web browser's page the same way it is on Clavis' web browser"). The browser covers the whole window; the
   keys (.rail-btn, z-index 130) float on its page; the browser's own pages keep clear of them; and a site's view stops SIDE_W short of the
   right edge (Clavis's tabs.js: SIDE_W=64, the hole's right unless the page floats over the site), so no site ever covers them. */
@media (min-width:761px){
  html.wb-full #page-browser.active .wb-start,html.wb-full #page-browser.active .wb-ewrap{padding-left:64px !important;padding-right:64px !important;box-sizing:border-box}
  html.wb-full #page-browser.active .wb-histv{padding-right:64px !important;box-sizing:border-box}
  html.wb-full.wb-sidekeys #page-browser .wb-snap{right:64px;width:auto}}
html.wb-full #page-browser.active{position:fixed !important;inset:0 !important;z-index:115;width:auto !important;max-width:none !important;height:auto !important;min-height:0 !important;
  margin:0 !important;padding:0 !important;gap:0 !important;border-radius:0 !important;background:transparent;animation:none !important;transform:none !important}
html.wb-full #page-browser .wb-top{position:relative;z-index:2;border-radius:0 !important;border-width:0 0 1px !important;padding:8px 14px 9px;gap:7px}
html.wb-full #page-browser .wb-hole{border-radius:0 !important;border-width:0 !important;box-shadow:none !important;min-height:0 !important}
#page-browser .wb-brand{gap:8px;padding:0 12px 0 2px}
/* 8.26: as in the preview she chose, a key's edge is the fine rim its lift draws, with no border besides (a border and the rim made a double edge) */
#page-browser :is(.wb-k,.wb-tab,.wb-chip,.wb-site,.wb-fb,.wb-zoom,.wb-addr,.nt-plate,.nt-sec,.nt-pc,.nt-stile,.nh-way-medal),.wb-menu{border:0 !important}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p428"]="started";}catch(_){}
(function r428(){"use strict";
if(window.IngBrowser)return;
var W=window,D=document;
/* ---------- the words ---------- */
var T={web:"The web",name:"Browser",ph:"Search, or type an address",phPriv:"Private: search, or type an address",where:"Where to?",lead:"Search, or type an address, in the bar above.",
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
  refused:"That address cannot open in a tab.",
  /* 8.23: the browser's own pages, and Clavis */
  homeT:"Home",homeTip:"The browser's Home",backTo:"Back to ",mNotes:"Quick notes",mDay:"Switch to day",mNight:"Switch to night",newT:"New tab",newPrivT:"Private tab",
  hSub:"Ingenium's browser. Type an address or words in the bar above, or begin here.",
  morning:"Good morning",afternoon:"Good afternoon",evening:"Good evening",night:"Good night",
  dNew:"A new tab",dNewS:"The start page, with the sites you visit most.",
  dWeb:"Search the web",dWebS:"Type words in the bar above: they are searched in a tab of their own.",
  dHist:"History",dHistS:"Every page you opened, kept only on this device.",dClear:"Clear browsing data",dClearS:"The sites' cookies, data and cache, and the history.",
  pick:"Pick up where you left off",pickNone:"The pages you open will wait here, the latest first.",last:"From last time",reopenAll:"Reopen them",tab1:"tab",tabN:"tabs",
  read:"Reading list",noRead:"More (the three dots), then Add to the reading list, keeps a page here to read later.",readAdd:"Add to the reading list",readOut:"Take it out of the reading list",
  readAdded:"Added to your reading list.",readGone:"Taken out of your reading list.",readX:"Take this page out of the reading list",
  favsNone:"Press the star in the address of any page to keep it here.",edit:"Edit",done:"Done",freq:"Frequently visited",freqNone:"The sites you visit most will gather here, each with its own logo.",
  hideSite:"Put this site away",favX:"Take this page out of your favourites",closedNone:"No tab closed yet.",priv:"Privacy",allHist:"All the history",custom:"Customise",
  favBar:"The favourites bar under the address",startPage:"Start page",
  pMarks:"tracking marks cut from the addresses the browser opened",p30:"Last 30 days",pSites:"sites visited, kept only on this device",pMarksS:"tracking marks cut",pSitesS:"sites visited, kept on this device",page1:"page",pageN:"pages",
  pMac:"WebKit's own protection: cookies from one site cannot follow you onto another, and known trackers are kept off every page.",
  pWin:"Strict tracking prevention, as Edge has it, in every tab.",pApart:"Pages open in your own browser here; what this browser keeps stays on this device.",
  pSealed:"Your history, favourites and reading list are sealed with your sign-in.",pHere:"Your history, favourites and reading list stay on this device.",
  justNow:"just now",minAgo:" min ago",hAgo:" h ago"};
var ENGINE="https://duckduckgo.com/?q=";
var IC={globe:'<circle cx="12" cy="12" r="8.6"/><path d="M3.6 12h16.8M12 3.4c2.4 2.4 3.6 5.3 3.6 8.6s-1.2 6.2-3.6 8.6c-2.4-2.4-3.6-5.3-3.6-8.6s1.2-6.2 3.6-8.6z"/>',
  back:'<path d="M14.5 6l-6 6 6 6"/>',fwd:'<path d="M9.5 6l6 6-6 6"/>',reload:'<path d="M19.2 12.4a7.2 7.2 0 1 1-2.1-5.3"/><path d="M19.4 4.6v3.7h-3.7"/>',stop:'<path d="M7 7l10 10M17 7L7 17"/>',
  home:'<path d="M4 11.2L12 4.5l8 6.7M6.4 9.4V19.5h4.2v-5.2h2.8v5.2h4.2V9.4"/>',plus:'<path d="M12 5.5v13M5.5 12h13"/>',
  mask:'<path d="M3.6 10.1c0-1.3 1.1-2.2 2.4-1.9L12 9.4l6-1.2c1.3-.3 2.4.6 2.4 1.9v.6c0 2.4-1.9 4.3-4.2 4.3-1.5 0-2.8-.8-3.5-2l-.7-1.2-.7 1.2c-.7 1.2-2 2-3.5 2-2.3 0-4.2-1.9-4.2-4.3z"/>',
  find:'<circle cx="11" cy="11" r="6.2"/><path d="M20 20l-4.4-4.4"/>',print:'<path d="M7 9V4.5h10V9"/><rect x="4" y="9" width="16" height="7.5" rx="2"/><path d="M7.5 14h9v5.5h-9z"/>',
  more:'<circle cx="6" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="18" cy="12" r="1.3" fill="currentColor" stroke="none"/>',
  lock:'<rect x="6" y="10.5" width="12" height="9" rx="2"/><path d="M8.8 10.5V8a3.2 3.2 0 0 1 6.4 0v2.5"/>',
  star:'<path d="M12 3.8l2.5 5.1 5.6.8-4.05 3.95.95 5.6L12 16.6l-5 2.65.95-5.6L3.9 9.7l5.6-.8z"/>',x:'<path d="M7 7l10 10M17 7L7 17"/>',up:'<path d="M6.5 14.5l5.5-5.5 5.5 5.5"/>',down:'<path d="M6.5 9.5l5.5 5.5 5.5-5.5"/>',
  /* 8.23: Clavis's own drawings for its Home's doors (src/browser.js ICO) */
  tab:'<rect x="3.5" y="5" width="17" height="14" rx="2.5"/><path d="M12 9.2v5.6M9.2 12h5.6"/>',hist:'<circle cx="12" cy="12" r="7.5"/><path d="M12 7.8V12l3 2"/>',
  shield:'<path d="M12 3l7 3v5.5c0 4.4-3 7.9-7 9.5-4-1.6-7-5.1-7-9.5V6z"/>'};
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
/* 8.23: the tracking marks taken off an address before it is opened (Clavis's own list, src/core.js cleanUrl, build 146), and counted,
   day by day, for the New tab's privacy summary. Only a mark truly taken off is counted; an address with none is left exactly as it was. */
var MARKS=["utm_source","utm_medium","utm_campaign","utm_term","utm_content","utm_id","fbclid","gclid","dclid","msclkid","mc_cid","mc_eid","igshid","ref_src","_hsenc","_hsmi","yclid","spm",
  "gbraid","wbraid","twclid","ttclid","li_fat_id","irclickid","clickid","click_id","cjevent","sscid","awc","ranMID","ranEAID","ranSiteID","_branch_match_id","mkt_tok","oly_enc_id","oly_anon_id",
  "vero_id","__hstc","__hssc","__hsfp","s_cid","epik","rb_clickid","affid","aff_id","affiliate_id"],AMAZON=["tag","linkCode","linkId","ascsubtag","creative","creativeASIN","camp","ref_"];
function clean(u,priv){if(!u)return "";var x;try{x=new URL(u);}catch(e){return u;}var n=0;
  MARKS.forEach(function(k){if(x.searchParams.has(k)){x.searchParams.delete(k);n++;}});
  if(/(^|\.)amazon\.[a-z.]+$/.test(x.hostname))AMAZON.forEach(function(k){if(x.searchParams.has(k)){x.searchParams.delete(k);n++;}});
  if(!n)return u;if(!priv)countMark(n);return x.href;}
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
/* 8.27: a record of how the browser fares, shown in About under What is running (her words, 2 December 2026: "Ingenium's and Phaistos' web
   browsers are really slow and do not always open the website"): how long the tab host took to answer, and for the last sites opened, how
   long each took or why it did not open, and whether it was resting under its still picture. Nothing of what she visits is kept beyond
   the site's name, and only in memory: closing the app forgets it. */
var REC=[],HELLO_MS=-1,HELLO_FAIL=0;
function recOpen(u){var r={host:hostOf(u)||"a site",t0:Date.now(),id:0,t1:0,t2:0,t3:0,err:"",low:false};REC.unshift(r);if(REC.length>12)REC.pop();return r;}
function recBy(id){for(var i=0;i<REC.length;i++)if(REC[i].id===id)return REC[i];return null;}
function secs(ms){return ms<1000?ms+" ms":(ms/1000).toFixed(1)+" s";}
function browserLines(){var now=Date.now(),out=["The browser's tab host: "+(NATIVE?"answering"+(HELLO_MS>=0?" (in "+secs(HELLO_MS)+")":""):hostable()?(HELLO_FAIL?"did not answer ("+HELLO_FAIL+" times)":"not asked yet"):"none here (sites open in the device's own browser)")];
  REC.slice(0,6).forEach(function(r){out.push("The browser, "+r.host+": "+(r.apart?"opened in the device's own browser (no tab host here)":r.err?"did not open ("+r.err+")":r.t3?"opened in "+secs(r.t3-r.t0):r.t1?"still opening after "+secs(now-r.t0):"the tab host has not answered")+(r.low?", resting under its still picture":""));});
  return out;}
/* 8.27: a site asked for while the desktop app's bridge is still starting is no longer sent away: inside the app (its page served at the
   computer's own address with the app's mark, ingenium_app.py: "http://127.0.0.1:%d/%s?b=%s") the browser waits for the bridge
   (pywebviewready), eight seconds at most, before it gives up on its own tabs; anywhere else it never waits */
function inDesk(){try{return location.protocol==="http:"&&/^(127\.0\.0\.1|localhost|\[::1\])$/.test(location.hostname)&&/[?&]b=/.test(location.search);}catch(e){return false;}}
var BRIDGE=null;
function bridge(ms){if(hostable())return Promise.resolve(true);if(!inDesk())return Promise.resolve(false);if(BRIDGE)return BRIDGE;
  BRIDGE=new Promise(function(res){var done=false,t0=Date.now();function fin(v){if(done)return;done=true;BRIDGE=null;res(v);}
    try{W.addEventListener("pywebviewready",function(){setTimeout(function(){fin(hostable());},0);});}catch(e){}
    (function poll(){if(done)return;if(hostable())return fin(true);if(Date.now()-t0>ms)return fin(false);setTimeout(poll,150);})();});return BRIDGE;}
function hello(){if(NATIVE)return Promise.resolve(true);if(HELLO)return HELLO;if(!hostable()){if(!inDesk())return Promise.resolve(false);
    return bridge(8000).then(function(ok){return ok?hello():false;});}var h0=Date.now();
  HELLO=call("tabs_hello").then(function(s){HELLO=null;if(!s||!s.ok){HELLO_FAIL++;return false;}HELLO_MS=Date.now()-h0;NATIVE=true;FEAT=s.features||{};PLATFORM=s.platform||"";sync(s);theme();paint();return true;});return HELLO;}

/* ---------- what is open ----------
   8.23: besides the sites' own tabs (the host's ids, above 0), the browser's own pages are tabs too, as Clavis's are (src/tabs.js): its
   Home (one, -1), Clavis (one, -2, at the head of the strip where Clavis is carried) and each New tab (-10 and below). VIEW is what the
   view shows: "site", "home", "newtab", "clavis", or "history" (over whichever tab is chosen). */
var list=[],active=0,VIEW="home",privNext=false,shut=[],ICONS={},editing=false;
var HOME=-1,ENGID=-2,nextNew=-10;
function byId(id){for(var i=0;i<list.length;i++)if(list[i].id===id)return list[i];return null;}
function cur(){return active?byId(active):null;}
function natives(){return list.filter(function(t){return !t.internal;});}
function upsert(t){var o=byId(t.id);if(!o){o={id:t.id,url:"",title:"",loading:false,back:false,fwd:false,err:"",progress:0,private:false,icon:"",zoom:1};list.push(o);}
  if(t.url!==undefined&&o.url&&hostOf(t.url||"")!==hostOf(o.url))o.icon="";
  ["url","title","loading","back","fwd","err","progress","private","zoom"].forEach(function(k){if(t[k]!==undefined)o[k]=t[k];});return o;}
/* one of the browser's own tabs: Home first in the strip; a New tab, and the search engine's tab, at the end */
function addInt(kind,priv){var id=kind==="home"?HOME:kind==="engine"?ENGID:nextNew--,o=byId(id);if(o)return o;
  o={id:id,internal:kind,url:"",title:"",private:!!priv,loading:false,back:false,fwd:false,err:"",progress:0,icon:"",zoom:1};
  if(kind==="home")list.unshift(o);else list.push(o);return o;}   /* 8.24: Home first; the search engine's tab at the end, when it is used */
function label(t){if(t.internal==="home")return T.homeT;if(t.internal==="engine")return ENG?ENG.name:"";if(t.internal==="newtab")return t.private?T.newPrivT:T.newT;
  return String(t.title||"").trim()||hostOf(t.url||"")||T.newT;}
/* the host's own account of its tabs: the browser's own tabs keep their places, the sites' are brought up to date */
function sync(s){var nat={};(s.tabs||[]).forEach(function(t){nat[t.id]=1;});list=list.filter(function(t){return t.internal||nat[t.id];});(s.tabs||[]).forEach(function(t){upsert(t);});
  var a=byId(s.active);if(a&&!a.internal){active=a.id;VIEW="site";}else if(VIEW==="site"||!byId(active))fallback();}
/* where the view goes when its tab is gone: Home */
function fallback(){var h=addInt("home");active=h.id;VIEW="home";privNext=false;}
function frame(){var t=cur();return NATIVE&&VIS&&VIEW==="site"&&!!t&&!t.internal;}

/* ---------- the page ---------- */
var sec=null,strip=null,tabsEl=null,row=null,addr=null,hole=null,snap=null,startEl=null,histEl=null,findEl=null,R={},VIS=false;
function install(){if($("page-browser"))return true;var main=D.querySelector(".main");if(!main)return false;
  sec=mk("section","section");sec.id="page-browser";sec.setAttribute("aria-label",T.name);
  sec.appendChild(mk("h1","page-title",T.name));
  var top=mk("div","wb-top");strip=mk("div","wb-strip");strip.appendChild(brand());tabsEl=mk("div","wb-tabs");tabsEl.setAttribute("role","tablist");tabsEl.setAttribute("aria-label",T.tabs);
  tabsEl.addEventListener("keydown",stripKeys);strip.appendChild(tabsEl);
  R.newk=key("plus",T.newtab,function(){newTab(false);},"wb-new");
  R.priv=key("mask",T.newPriv,function(){var t=cur();if(t&&t.internal==="newtab"&&t.private){focusAddr();return;}newTab(true);},"wb-privk");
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
  R.favbar=mk("div","wb-favbar");R.favbar.setAttribute("role","toolbar");R.favbar.setAttribute("aria-label",T.favs);R.favbar.hidden=true;top.appendChild(R.favbar);
  findEl=mk("div","wb-find");findEl.setAttribute("role","search");findEl.hidden=true;top.appendChild(findEl);
  hole=mk("div","wb-hole");snap=mk("img","wb-snap");snap.alt="";hole.appendChild(snap);
  startEl=mk("div","wb-start wb-pages");histEl=mk("div","wb-histv");histEl.hidden=true;hole.appendChild(startEl);hole.appendChild(histEl);
  ewrap=mk("div","wb-ewrap");ewrap.hidden=true;hole.appendChild(ewrap);
  fallback();
  sec.appendChild(top);sec.appendChild(hole);
  var after=$("page-chat");if(after&&after.parentNode===main)main.insertBefore(sec,after.nextSibling);else main.appendChild(sec);
  try{new ResizeObserver(function(){layout();}).observe(hole);}catch(e){}
  /* 8.26: however the page is opened or left (go(), a link from another page, the app restoring the page it was on), the browser takes or
     gives back the window at once */
  try{new MutationObserver(function(){try{seen();}catch(e){}}).observe(sec,{attributes:true,attributeFilter:["class"]});}catch(e){}
  nav0();if(W.PAGES&&W.PAGES.indexOf("browser")<0)W.PAGES.push("browser");
  try{new MutationObserver(function(){seen();}).observe(sec,{attributes:true,attributeFilter:["class"]});}catch(e){}
  paint();return true;}
/* 8.24: the strip's head: the app's name and its own animated logo, pressed for fun as on Home; either brings the browser's Home. The logo
   is lent by the app itself (Ingenium: r175's seal, IngSealPlay.lend; Phaistos: its gold Phi, PhxLogoKey), so neither app ever shows the
   other's; where none is lent yet, it is asked for again a moment later */
/* 8.26: in Phaistos the head waits for Phaistos's own gold Phi: it was asked for before Phaistos had lent it, and Ingenium's seal stood
   there instead (her words, 2 December 2026: "Phaistos' web browser has Ingenium's engine logo button next to its title") */
function isPhx(){try{return W.ING_APP==="phaistos"||!!D.getElementById("phaistos-run")||!!W.__phaistos;}catch(e){return false;}}
/* 8.26: the head of the strip is the way back to the app (her words, 2 December 2026: "I want a path back through the app"): its arrow, its
   logo (pressed, it plays as before, then the app comes back) and its name all bring back the page she came from; the browser's own Home
   keeps its key (⌂) in the row beneath */
var CAME="";
function appName(){return isPhx()?"Phaistos":"Ingenium";}
function lastName(){if(!CAME)return "";var b=D.querySelector('.nav-btn[data-page="'+CAME+'"]');return b?String(b.textContent||"").replace(/\s+/g," ").trim():"";}
function backTip(){var n=lastName();return T.backTo+appName()+(n?": "+n:"");}
/* where she is: the side bar's key in use (Code is the Chat page in its code mode, so the key, not the page, says where she was) */
function here(){var nb=D.querySelector('.nav-btn.active[data-page]'),k=nb?nb.getAttribute("data-page"):"";if(k&&k!=="browser")return k;
  var a=D.querySelector(".main > section.section.active");return a&&a.id&&a.id!=="page-browser"&&/^page-/.test(a.id)?a.id.slice(5):"";}
function toApp(){var p=CAME&&CAME!=="browser"?CAME:"home";try{W.go(p);}catch(e){}}
/* 8.27: no arrow key before the logo (her words, 2 December 2026: "The logo engine button already takes me back to the main app so the little
   white circle button is redundant, please remove it"): the logo and the name are the way back */
function brand(){var b=mk("div","wb-brand"),sl=mk("span","wb-bseal"),nm=mk("button","wb-bname",appName());nm.type="button";
  nm.title=backTip();nm.setAttribute("aria-label",nm.title);
  b.appendChild(sl);b.appendChild(nm);nm.addEventListener("click",function(e){e.preventDefault();toApp();});
  sl.addEventListener("click",function(){setTimeout(toApp,260);});
  b.addEventListener("pointerenter",function(){var t=backTip();if(nm.title!==t){nm.title=t;nm.setAttribute("aria-label",t);}});
  var n=0;(function lend(){var k=null;try{if(typeof W.PhxLogoKey==="function")k=W.PhxLogoKey(34,backTip());else if(!isPhx()&&W.IngSealPlay&&typeof W.IngSealPlay.lend==="function")k=W.IngSealPlay.lend(34);}catch(e){k=null;}
    if(k){empty(sl);sl.appendChild(k);return;}if(++n<20)setTimeout(lend,1500);})();
  return b;}
function backTitle(){var nm=sec&&sec.querySelector(".wb-brand .wb-bname");if(!nm)return;var t=backTip();if(nm.title!==t){nm.title=t;nm.setAttribute("aria-label",t);}}
/* in the side bar, under Studio, after Code (Phaistos keeps it there too: phaistos/runtime.js KEEP) */
function nav0(){var nb=D.querySelector('.nav-btn[data-page="code"]')||D.querySelector('.nav-btn[data-page="chat"]');if(!nb)return;
  var b=D.querySelector('.nav-btn[data-page="browser"]');
  if(!b){b=mk("button","nav-btn");b.type="button";b.setAttribute("data-page","browser");b.setAttribute("onclick","go('browser')");b.title=T.name;b.innerHTML=svg(IC.globe)+T.name;}
/* 8.94, the owner's words (27 December 2026): "I really like the "the web" section that contains the Browser and Clavis pages in the
   Lakay app and I want it replicated and applied to Ingenium's and Phaistos's side navigation bar as well"; asked where: "Under Studio".
   The Browser stands first in a group of its own, The web, just under Studio's keys; Clavis's key follows it where Clavis is carried
   (modules/r430.js); the group folds as the others do (modules/r431.js). Its name is read in the language chosen (lang/*.json) */
  var par=nb.parentNode,lab=par.querySelector(':scope > .grp-label[data-web]'),eng=par.querySelector(':scope > .nav-btn[data-page="engine"]');
  if(!lab){lab=mk("div","grp-label",T.web);lab.setAttribute("data-web","1");lab.setAttribute("data-r431","The web");}
  /* where Studio ends: the first group's name after Code that is not The web's own */
  var end=nb.nextElementSibling;while(end&&!(end.classList.contains("grp-label")&&end!==lab))end=end.nextElementSibling;
  var want=[lab,b].concat(eng?[eng]:[]),inOrder=true;for(var i=0;i<want.length;i++){var nx=i+1<want.length?want[i+1]:end;if(want[i].parentNode!==par||want[i].nextElementSibling!==nx){inOrder=false;break;}}
  if(!inOrder){want.forEach(function(x){par.insertBefore(x,end||null);});}
  if(!b.__r428on){b.__r428on=1;try{if(sec&&sec.classList.contains("active"))b.classList.add("active");}catch(e){}}
  sideMark();}
/* 8.94: with Clavis's key beside it, the key lit is the one whose tab is in front: Clavis's while its tab is shown, the Browser's otherwise */
function sideMark(){var b=D.querySelector('.nav-btn[data-page="browser"]'),k=D.querySelector('.nav-btn[data-page="engine"]');if(!b||!k)return;
  var on=!!(sec&&sec.classList.contains("active")),e=on&&VIEW==="engine";if(b.classList.contains("active")!==(on&&!e))b.classList.toggle("active",on&&!e);
  if(k.classList.contains("active")!==e)k.classList.toggle("active",e);if(e)k.setAttribute("aria-current","page");else k.removeAttribute("aria-current");}

/* ---------- drawn again when anything changes ---------- */
function paint(){if(!sec)return;renderTabs();renderRow();renderFavBar();renderView();layout();try{sideMark();}catch(e){}}
function renderTabs(){empty(tabsEl);list.forEach(function(t){tabsEl.appendChild(tabEl(t));});
  R.priv.setAttribute("aria-pressed",privNext?"true":"false");R.newk.setAttribute("aria-pressed",VIEW==="newtab"&&!privNext?"true":"false");
  var can=NATIVE?!!FEAT.private:false;R.priv.disabled=NATIVE&&!can;R.priv.title=NATIVE?(can?T.newPriv:T.privOff):(hostable()?T.newPriv:T.privApart);R.priv.setAttribute("aria-label",R.priv.title);
  if(!NATIVE&&!hostable())R.priv.disabled=true;
  var on=tabsEl.querySelector(".wb-tab.on");if(on&&on.scrollIntoView)try{on.scrollIntoView({block:"nearest",inline:"nearest"});}catch(e){}}
function tabEl(t){var on=t.id===active&&VIEW!=="history",w=mk("div","wb-tab"+(on?" on":"")+(t.private?" priv":"")+(t.loading?" loading":"")+(t.err?" err":"")+(t.internal?" own "+t.internal:""));w.setAttribute("data-id",String(t.id));
  var m=mk("button","wb-tm");m.type="button";m.setAttribute("role","tab");m.setAttribute("aria-selected",on?"true":"false");m.tabIndex=on?0:-1;
  m.title=t.internal==="engine"?(ENG?ENG.tip:""):t.internal==="home"?T.homeTip:label(t)+(t.url?" · "+t.url:"")+(t.private?" · "+T.mPriv:"");m.appendChild(faceOf(t));m.appendChild(mk("span","wb-tt",label(t)));
  m.addEventListener("click",function(){showTab(t.id);});w.appendChild(m);
  {var x=mk("button","wb-x");x.type="button";x.innerHTML=svg(IC.x);x.tabIndex=-1;x.title=T.close;x.setAttribute("aria-label",T.close+": "+label(t));
    x.addEventListener("click",function(e){e.stopPropagation();closeTab(t.id);});w.appendChild(x);
    w.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();closeTab(t.id);}});}
  w.addEventListener("contextmenu",function(e){e.preventDefault();if(!t.internal)tabMenu(t.id,e.clientX,e.clientY);});return w;}
/* a tab's face: the site's own logo; Home's house, a New tab's plus (a private one's mask), and the search engine's own (r429: Clavis's astrolabe) */
function ti(ic){var s=mk("span","wb-ti");s.innerHTML=svg(IC[ic]);s.setAttribute("aria-hidden","true");return s;}
function faceOf(t){if(t.internal==="engine"){var f=null;try{f=ENG&&ENG.face?ENG.face():null;}catch(e){}return f||ti("find");}
  if(t.internal==="home")return ti("home");if(t.internal==="newtab")return ti(t.private?"mask":"plus");return face(t.url,t.icon);}
function night(){return D.body.getAttribute("data-theme")==="night";}
function stripKeys(e){var ks=[].slice.call(tabsEl.querySelectorAll(".wb-tm")),i=ks.indexOf(D.activeElement);if(i<0)return;
  if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();ks[(i+(e.key==="ArrowRight"?1:-1)+ks.length)%ks.length].focus();}
  else if(e.key==="Delete"||e.key==="Backspace"){e.preventDefault();closeTab(+ks[i].parentNode.getAttribute("data-id"));}}
function dis(b,off){b.disabled=!!off;}
function renderRow(){var t=cur(),site=VIEW==="site"&&!!t;
  dis(R.back,!site||!t.back);dis(R.fwd,!site||!t.fwd);dis(R.reload,!site);dis(R.find,!site||!NATIVE);dis(R.print,!site||!NATIVE);
  R.home.setAttribute("aria-pressed",VIEW==="home"?"true":"false");
  if(site&&t.loading){R.reload.innerHTML=svg(IC.stop);R.reload.setAttribute("data-stop","1");R.reload.title=T.stop;R.reload.setAttribute("aria-label",T.stop);}
  else{R.reload.innerHTML=svg(IC.reload);R.reload.removeAttribute("data-stop");R.reload.title=T.reload;R.reload.setAttribute("aria-label",T.reload);}
  var http=site&&/^http:\/\//i.test(t.url||""),https=site&&/^https:\/\//i.test(t.url||"");
  R.ins.hidden=!http;R.lock.hidden=http;R.lock.className="wb-lock"+((site?t.private:privNext)?" mask":"");
  R.lock.innerHTML=svg((site?t.private:privNext)?IC.mask:https?IC.lock:IC.globe);R.lock.title=https?T.secure:"";
  var tp=site?!!t.private:privNext;addr.placeholder=tp?T.phPriv:engOk()&&ENG.ph?ENG.ph:T.ph;if(D.activeElement!==addr)addr.value=site?t.url||"":"";
  R.star.hidden=!site;if(site){var f=isFav(t.url);R.star.setAttribute("aria-pressed",f?"true":"false");R.star.title=f?T.unstar:T.star;R.star.setAttribute("aria-label",R.star.title);}
  var z=site?Math.round((t.zoom||1)*100):100;R.zoom.hidden=z===100;R.zoom.textContent=z+" %";
  var p=site&&t.loading&&t.progress>0&&t.progress<1?Math.round(t.progress*100):0;R.prog.style.width=p+"%";R.prog.hidden=!p;}
function renderView(){var pg=VIEW==="home"||VIEW==="newtab";startEl.hidden=!pg;histEl.hidden=VIEW!=="history";if(ewrap)ewrap.hidden=VIEW!=="engine";
  if(pg)drawPage();else{lastSig="";if(VIEW==="history")drawHist();}}

/* ---------- 8.23: the browser's Home and its New tab, drawn as Clavis draws its own (src/browser.js, builds 148 and 160) ---------- */
var lastSig="",lastKind="";
/* drawn again only when what it shows has changed (the sites' tabs tell the page of every step of their loading) */
function pageSig(){var d=DATA,h0=d.hist[0],f0=d.favs[0],r0=d.read[0];
  return [VIEW,active,privNext,NATIVE,hostable(),editing,new Date().getHours(),new Date().getDate(),d.hist.length,h0?h0.url+"|"+h0.title:"",d.favs.length,f0?f0.url+"|"+f0.title:"",
    d.read.length,r0?r0.url:"",d.hide.length,JSON.stringify(d.ui||{}),shut.length,lastLeft().length,Object.keys(ICONS).length,cut30(),PLATFORM,lockOn()].join("\u0001");}
function drawPage(){var sig=pageSig();if(sig===lastSig&&startEl.firstChild)return;lastSig=sig;
  var y=lastKind===VIEW+active?startEl.scrollTop:0;lastKind=VIEW+active;empty(startEl);
  var wrap=mk("div","wb-pg");startEl.appendChild(wrap);startEl.setAttribute("aria-label",VIEW==="home"?T.homeTip:T.startPage);
  if(VIEW==="home")drawHome(wrap);else drawNew(wrap);startEl.scrollTop=y;}
function shows(k){var s=(DATA.ui&&DATA.ui.show)||{};return s[k]!==false;}
/* 8.26: the day in Latin, in the one form all her apps write it (her words, 2 December 2026: "Let's also keep the date in Latin instead of
   English on the web browser pages"; then: "I want both apps to match the same template, I want the latin date written the same way for
   both apps. I want it to be the same format as the latin date from all of my other apps"): Inkwell's own, as The Forge and Carpe Diem
   write it, the day and the year in Roman numerals and the month's name in Latin capitals, V for U, between interpuncts (II · DECEMBRIS ·
   MMXXVI), the same in Ingenium and in Phaistos */
var LAT_MON=["IANVARII","FEBRVARII","MARTII","APRILIS","MAII","IVNII","IVLII","AVGVSTI","SEPTEMBRIS","OCTOBRIS","NOVEMBRIS","DECEMBRIS"];
function roman(n){var v=[1000,900,500,400,100,90,50,40,10,9,5,4,1],s=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"],o="";for(var i=0;i<v.length;i++)while(n>=v[i]){o+=s[i];n-=v[i];}return o;}
function dayLine(){var d=new Date();return roman(d.getDate())+" · "+LAT_MON[d.getMonth()]+" · "+roman(d.getFullYear());}
function greet(){var hr=new Date().getHours();return hr<5?T.night:hr<12?T.morning:hr<18?T.afternoon:T.evening;}
function ago(at){var s=(Date.now()-(at||0))/1000;if(s<60)return T.justNow;if(s<3600)return Math.round(s/60)+T.minAgo;if(s<86400)return Math.round(s/3600)+T.hAgo;
  try{return new Date(at).toLocaleDateString("en-GB",{day:"numeric",month:"short"});}catch(e){return "";}}
function sec2(k,title,extra){var el=mk("section","nt-sec nt-s-"+k),sh=mk("div","nt-sh");sh.appendChild(mk("h2","nt-h2",title));if(extra)sh.appendChild(extra);el.appendChild(sh);return el;}
function linkKey(text,fn){var b=mk("button","nt-link",text);b.type="button";b.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();fn(b,e);});return b;}
function door(ic,title,sayIt,go2,id){var c=mk("button","nh-door");c.type="button";if(id)c.id=id;c.title=title;var i=mk("span","nh-ic");i.setAttribute("aria-hidden","true");i.innerHTML=svg(IC[ic]);
  c.appendChild(i);c.appendChild(mk("b",null,title));c.appendChild(mk("span",null,sayIt));c.addEventListener("click",function(e){e.preventDefault();go2();});return c;}
/* a site's own name: the part its pages' titles share ("World news | The Guardian" and "Education | The Guardian": The Guardian); with one
   page alone, the part after its separator; else the name in its address (Clavis's siteLabel, src/browser.js) */
var SEP=/\s+[|\-–—·:]\s+/;
function nameOf(host){var n=siteName(host)||host;return n.charAt(0).toUpperCase()+n.slice(1);}
function siteLabel(titles,host){titles=(titles||[]).map(function(t){return String(t||"").trim();}).filter(function(t){return t&&!/^[^\s]+\.[a-z]{2,}$/i.test(t);});
  var count={};titles.forEach(function(t){var seen={};t.split(SEP).forEach(function(p){p=p.trim();if(p.length<2||p.length>30||seen[p])return;seen[p]=1;count[p]=(count[p]||0)+1;});});
  var best="",n=0;Object.keys(count).forEach(function(k){if(count[k]>n){n=count[k];best=k;}});
  if(titles.length>1&&n>=2)return best;
  if(titles.length===1){var parts=titles[0].split(SEP);if(parts.length>1){var last=parts[parts.length-1].trim();if(last.length>=2&&last.length<=24)return last;}}
  return nameOf(host);}
/* a site as a tile (its logo on a raised plate, its name under it), and a page as a row (its logo, its title, where and when) */
function tile(url,title,big,onRemove){var host=hostOf(url),w=mk("div","nt-tilewrap"),b=mk("button","nt-tile"+(big?" big":""));b.type="button";
  var name=big?trunc(title||nameOf(host),30):Array.isArray(title)?siteLabel(title,host):siteLabel([title],host);b.title=name+" · "+url;
  var p=mk("span","nt-plate");p.appendChild(face(url));b.appendChild(p);b.appendChild(mk("span","nt-name",name));
  b.addEventListener("click",function(e){e.preventDefault();if(editing&&big)return;openHere(url);});
  b.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();openUrl(url,{active:false});}});w.appendChild(b);
  if(onRemove){var x=mk("button","nt-x","×");x.type="button";x.title=big?T.favX:T.hideSite;x.setAttribute("aria-label",x.title+": "+name);
    x.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();onRemove();});w.appendChild(x);}
  return w;}
function prow(e,onRemove,xLabel){var host=hostOf(e.url||""),b=mk("button","nt-row");b.type="button";b.title=e.url||"";b.appendChild(face(e.url));
  var rt=mk("span","nt-rt");rt.appendChild(mk("b",null,trunc(e.title||host||e.url,80)));rt.appendChild(mk("small",null,host+(e.at?" · "+ago(e.at):"")));b.appendChild(rt);
  b.addEventListener("click",function(ev){ev.preventDefault();openHere(e.url);});
  b.addEventListener("auxclick",function(ev){if(ev.button===1){ev.preventDefault();openUrl(e.url,{active:false});}});
  if(!onRemove)return b;var w=mk("div","nt-rowwrap");w.appendChild(b);var x=mk("button","nt-x row","×");x.type="button";x.title=xLabel||T.readX;x.setAttribute("aria-label",x.title);
  x.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();onRemove();});w.appendChild(x);return w;}
/* the sites she visits most, over the last ninety days, her favourites' and those she put away left out */
function freq(){var hid={},by={},since=Date.now()-90*864e5,favd={};(DATA.hide||[]).forEach(function(x){hid[x]=1;});DATA.favs.forEach(function(f){favd[hostOf(f.url)]=1;});
  DATA.hist.forEach(function(e){if(!e||!e.url||e.at<since)return;var host=hostOf(e.url);if(!host||hid[host]||favd[host])return;
    var o=by[host]||(by[host]={host:host,n:0,url:e.url,title:e.title,at:0,titles:[]});o.n++;if(o.titles.length<20&&e.title)o.titles.push(e.title);if(e.at>o.at){o.at=e.at;o.url=e.url;o.title=e.title;}});
  return Object.keys(by).map(function(k){return by[k];}).sort(function(a,b){return b.n-a.n||b.at-a.at;}).slice(0,12);}
function hideHost(host){var h=(DATA.hide||[]).slice();if(h.indexOf(host)<0)h.push(host);DATA.hide=h.slice(-200);store();paint();}
/* the tabs open last time and not open now */
function lastLeft(){var open={};list.forEach(function(t){if(!t.internal||t.internal==="sleep")open[t.url]=1;});return (LAST||[]).filter(function(t){return t&&t.url&&!open[t.url];});}
function lastBar(left){var b=mk("div","nt-last");b.appendChild(mk("span",null,T.last+": "+left.length+" "+(left.length===1?T.tab1:T.tabN)));
  var k=mk("button","wb-k wb-wide",T.reopenAll);k.type="button";k.addEventListener("click",reopenLast);b.appendChild(k);return b;}
function reopenLast(){var left=lastLeft();LAST=[];if(!left.length){paint();return;}
  /* 9.02: each tab comes back asleep (its name and its logo), and its page is opened only when the tab is first shown: twelve opened at
     once took 38 seconds on GitHub's Mac, each alone 1 to 7 */
  var first=null;left.forEach(function(t){var o=addSleep(t.url,t.title);if(!first)first=o;});saveSession();if(first)showTab(first.id);else paint();}
function addSleep(u,title){var o={id:nextNew--,internal:"sleep",url:u,title:trunc(String(title||""),160),private:false,loading:false,back:false,fwd:false,err:"",progress:0,
  icon:ICONS[hostOf(u)]||"",zoom:1};list.push(o);return o;}
/* 8.26: the browser's Home is a calm hall, as Clavis's is (Clavis build 169, which she chose: "I really like the new Home page look for Clavis'
   browser"; and of this one, 2 December 2026: "I have the same complaint for Phaistos' and Ingenium's web broswer's Home page and wanting a
   redesign for it, please redesign the page and give it the same treatment as the Clavis web browser home page"). The welcome first and alone
   in the middle (the app's own seal, the day, the greeting, one line); four round ways to begin under it; and, a little below, only where she
   left off, a few pages in one slim card. The reading list and the favourites are the New tab's. */
function drawHome(wrap){var hall=mk("div","nh-hall");wrap.appendChild(hall);
  var hero=mk("div","nh-hero"),sl=mk("span","nh-seal-hero");sl.setAttribute("aria-hidden","true");hero.appendChild(sl);lendSeal(sl,72);
  hero.appendChild(mk("div","nt-day",dayLine()));hero.appendChild(mk("h2","nh-title",greet()));hero.appendChild(mk("p","nh-sub",T.hSub));hall.appendChild(hero);
  var cl=engOk(),ways=mk("div","nh-ways");
  ways.appendChild(way("tab",T.dNew,function(){newTab(false);},"nh-new"));
  ways.appendChild(cl?way("find",ENG.door[0],function(){engShow("");},"nh-search"):way("find",T.dWeb,function(){focusAddr();},"nh-search"));
  ways.appendChild(way("hist",T.dHist,function(){showHistory();},"nh-hist"));
  ways.appendChild(way("shield",T.dClear,function(){clearSheet();},"nh-clear"));hall.appendChild(ways);
  if(!NATIVE)hall.appendChild(mk("p","nt-none wb-apart",hostable()?T.starting:T.apart));
  var ps=mk("section","nh-pick");ps.appendChild(mk("h3","nh-pick-h",T.pick));hall.appendChild(ps);var left=lastLeft();if(left.length)ps.appendChild(lastBar(left));
  var row=mk("div",PICK==="keys"?"nt-shelf":"nt-tiles"),seen={},n=0;
  DATA.hist.forEach(function(e){if(n>=4||!e||!e.url||seen[e.url])return;seen[e.url]=1;n++;row.appendChild(PICK==="keys"?pkey(e):stile(e,null,null,true));});
  if(n)ps.appendChild(row);else if(!left.length)ps.appendChild(mk("p","nt-none",T.pickNone));}
/* 8.26: which of her two short designs stands for "Pick up where you left off": "tiles" (four short tiles) or "keys" (four round keys) */
var PICK="tiles";
/* a short tile: the site's mark, its title on two lines at most, and its site or when she was there (no long, wide row) */
function stile(e,onRemove,xLabel,when){var host=hostOf(e.url||""),w=mk("div","nt-stilewrap"),b=mk("button","nt-stile");b.type="button";b.title=(e.title||host)+" · "+(e.url||"");
  b.appendChild(face(e.url));b.appendChild(mk("b",null,trunc(e.title||nameOf(host)||e.url,70)));b.appendChild(mk("small",null,when&&e.at?ago(e.at):host));
  b.addEventListener("click",function(ev){ev.preventDefault();openHere(e.url);});
  b.addEventListener("auxclick",function(ev){if(ev.button===1){ev.preventDefault();openUrl(e.url,{active:false});}});w.appendChild(b);
  if(onRemove){var x=mk("button","nt-x","×");x.type="button";x.title=xLabel||T.hideSite;x.setAttribute("aria-label",x.title);
    x.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();onRemove();});w.appendChild(x);}
  return w;}
/* a round key for a page she was on, as the New tab's shelf, with when she was there under its name */
function pkey(e){var t=tile(e.url,e.title,true,null);var nm=t.querySelector(".nt-name");if(nm)nm.textContent=trunc(e.title||nameOf(hostOf(e.url)),22);
  if(e.at){var wn=mk("span","nt-when",ago(e.at));t.querySelector(".nt-tile").appendChild(wn);}return t;}
/* a small raised chip that does one thing */
function chip(text,fn,icon){var c=mk("button","nt-chip");c.type="button";if(icon){var i=mk("span",null,null);i.innerHTML=svg(IC[icon]);c.appendChild(i);}
  c.appendChild(D.createTextNode(text));c.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();fn(c,e);});return c;}
/* a round way to begin (Clavis's way()): a medal with its mark, and its name beneath */
function way(ic,title,go2,id){var c=mk("button","nh-way");c.type="button";if(id)c.id=id;c.title=title;var m=mk("span","nh-way-medal");m.setAttribute("aria-hidden","true");m.innerHTML=svg(IC[ic]);
  c.appendChild(m);c.appendChild(mk("span","nh-way-t",title));c.addEventListener("click",function(e){e.preventDefault();go2();});return c;}
/* the app's own seal for the hall, lent as the strip's is: Phaistos's gold Phi in Phaistos, Ingenium's seal in Ingenium, never the other's */
function lendSeal(sl,size){var n=0;(function lend(){var k=null;try{if(typeof W.PhxLogoKey==="function")k=W.PhxLogoKey(size,T.homeTip);
    else if(!isPhx()&&W.IngSealPlay&&typeof W.IngSealPlay.lend==="function")k=W.IngSealPlay.lend(size);}catch(e){k=null;}
  if(k){empty(sl);sl.appendChild(k);return;}if(++n<20&&sl.isConnected!==false)setTimeout(lend,900);})();}
/* the New tab (Clavis's start page): her favourites, the sites she visits most, the reading list, the tabs closed, a true privacy summary */
/* 8.26: the New tab as she chose it (her words, 2 December 2026: "For the previews, I choose option A - the one shelf look"): the day and
   Customise; one shelf of round keys, her favourites first (a small gold star on each) and then the sites she visits most; the reading list
   and the tabs she closed side by side, as short tiles; the privacy summary, History and Clear browsing data as small chips beneath */
function drawNew(wrap){var cust=chip(T.custom,function(b){customise(b);});cust.classList.add("nt-custom");
  var head=mk("div","nt-head");head.appendChild(mk("div","nt-day",dayLine()));head.appendChild(mk("span","nt-fill"));head.appendChild(cust);wrap.appendChild(head);
  if(privNext)wrap.appendChild(mk("p","nt-none wb-privnote",T.leadPriv));
  if(!NATIVE)wrap.appendChild(mk("p","nt-none wb-apart",hostable()?T.starting:T.apart));
  var shelf=mk("div","nt-shelf"),n=0;
  if(shows("fav"))DATA.favs.slice(0,8).forEach(function(f){var t=tile(f.url,f.title,true,function(){favToggle(f.url);});t.classList.add("nt-fav");shelf.appendChild(t);n++;});
  if(shows("freq"))freq().slice(0,Math.max(0,10-n)).forEach(function(q){shelf.appendChild(tile(q.url,q.titles,false,function(){hideHost(q.host);}));n++;});
  if(n)wrap.appendChild(shelf);else if(shows("fav"))wrap.appendChild(mk("p","nt-none",T.favsNone));
  var cols=mk("div","nt-cols nt-cols2");
  if(shows("read")){var rs=sec2("read",T.read),rg=mk("div","nt-tiles");rs.appendChild(rg);cols.appendChild(rs);var rl=DATA.read.slice(0,4);
    if(rl.length)rl.forEach(function(l){rg.appendChild(stile(l,function(){readToggle(l.url);},T.readX));});else rs.appendChild(mk("p","nt-none",T.noRead));}
  if(shows("closed")){var cs=sec2("closed",T.closed),cg=mk("div","nt-tiles");cs.appendChild(cg);cols.appendChild(cs);var sh=shut.slice(-4).reverse();
    if(sh.length)sh.forEach(function(x){cg.appendChild(stile(x));});else cs.appendChild(mk("p","nt-none",T.closedNone));var left=lastLeft();if(left.length)cs.appendChild(lastBar(left));}
  if(cols.children.length)wrap.appendChild(cols);
  var ft=mk("div","nt-chips");
  if(shows("priv")){var since=Date.now()-30*864e5,sites={};DATA.hist.forEach(function(e){if(e&&e.url&&e.at>=since)sites[hostOf(e.url)]=1;});
    var pc=chip(cut30()+" "+T.pMarksS+" · "+Object.keys(sites).length+" "+T.pSitesS,function(){clearSheet();},"shield");pc.title=T.cTitle;ft.appendChild(pc);}
  ft.appendChild(chip(T.allHist,function(){showHistory();}));ft.appendChild(chip(T.mClear.replace(/…$/,""),function(){clearSheet();}));wrap.appendChild(ft);}
/* each privacy card presses: it opens Clear browsing data (Clavis build 159) */
function pcard(n,t,s){var c=mk("button","nt-pc");c.type="button";c.title=T.cTitle;if(n)c.appendChild(mk("b",null,n));c.appendChild(mk("span",null,t));if(s)c.appendChild(mk("small",null,s));
  c.addEventListener("click",function(e){e.preventDefault();clearSheet();});return c;}
function lockOn(){try{var L=W.IngLock;return !!(L&&typeof L.active==="function"&&L.active());}catch(e){return false;}}
/* Customise: what the New tab shows, and the favourites bar under the address */
function customise(anchor){closeMenu();menuEl=mk("div","wb-menu nt-cust");menuEl.setAttribute("role","dialog");menuEl.setAttribute("aria-label",T.custom);
  var ui=DATA.ui||(DATA.ui={}),items=[["fav",T.favs],["freq",T.freq],["read",T.read],["priv",T.priv],["closed",T.closed]];
  items.forEach(function(it){var l=mk("label","nt-ck"),c=mk("input");c.type="checkbox";c.checked=shows(it[0]);
    c.addEventListener("change",function(){var s=Object.assign({},ui.show||{});s[it[0]]=c.checked;ui.show=s;store();paint();});l.appendChild(c);l.appendChild(mk("span",null,it[1]));menuEl.appendChild(l);});
  menuEl.appendChild(mk("hr","wb-sep"));var l2=mk("label","nt-ck"),fb=mk("input");fb.type="checkbox";fb.checked=ui.favBar!==false;
  fb.addEventListener("change",function(){ui.favBar=fb.checked;store();paint();});l2.appendChild(fb);l2.appendChild(mk("span",null,T.favBar));menuEl.appendChild(l2);
  var r=anchor.getBoundingClientRect();place(r.right,r.bottom+6,true);}
/* the favourites bar under the address: with no favourite yet it does not stand (nothing empty is shown) */
var fbSig="";
function renderFavBar(){if(!R.favbar)return;var on=(DATA.ui||{}).favBar!==false&&DATA.favs.length>0,k=on?JSON.stringify(DATA.favs.map(function(f){return [f.url,f.title];}))+Object.keys(ICONS).length:"";
  if(k===fbSig&&R.favbar.hidden===!on)return;fbSig=k;R.favbar.hidden=!on;empty(R.favbar);if(!on){layout();return;}
  DATA.favs.slice(0,40).forEach(function(f){var b=mk("button","wb-fb");b.type="button";b.title=(f.title||hostOf(f.url))+" · "+f.url;b.appendChild(face(f.url));b.appendChild(mk("span",null,trunc(f.title||nameOf(hostOf(f.url)),28)));
    b.addEventListener("click",function(){openHere(f.url);});b.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();openUrl(f.url,{active:false});}});R.favbar.appendChild(b);});layout();}
function site(url,title){var host=hostOf(url),b=mk("button","wb-site");b.type="button";b.title=(title||host)+" · "+url;b.appendChild(face(url));
  var n=mk("span","wb-sn");n.appendChild(D.createTextNode(trunc(title||host,40)));var sm=mk("small",null,host);n.appendChild(sm);b.appendChild(n);
  b.addEventListener("click",function(){openUrl(url,{});});b.addEventListener("auxclick",function(e){if(e.button===1){e.preventDefault();openUrl(url,{active:false});}});return b;}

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
/* 8.23: an address opens in the tab it was typed in (a site's, or a New tab, which it becomes); words are searched in the search engine's own tab
   where one is carried (r429: Clavis), else on DuckDuckGo; a private tab's words go to DuckDuckGo in a private tab, which keeps nothing */
function goTo(v){var a=asAddress(v),t=cur(),priv=!!(t&&t.private&&t.internal!=="home"&&t.internal!=="clavis");var fb=a&&/^https:\/\//i.test(a)&&!/^[a-z][a-z0-9+.\-]*:/i.test(String(v||"").trim())?safe("http://"+String(v||"").trim()):"";
  if(!a){var q=String(v||"").trim();if(!q)return;
    if(engOk()&&!priv){var nt=t&&t.internal==="newtab"?t.id:0;engShow(q);if(nt)dropInt(nt);addr.blur();return;}
    a=searchUrl(q);}
  if(NATIVE&&t&&!t.internal&&VIEW==="site"){a=clean(a,t.private);var tu=upsert({id:t.id,url:a,loading:true,err:""});tu.fb=fb;tu.fbTried=false;call("tabs_load",t.id,a);saveSession();paint();addr.blur();return;}
  openUrl(a,{private:priv,replace:t&&t.internal==="newtab"?t.id:0,fb:fb});addr.blur();}
/* a page opened where she is: in a site's own tab, in it; on a New tab, the New tab becomes it; elsewhere, in a new tab */
function openHere(u){var t=cur();if(!safe(u))return;
  if(NATIVE&&t&&!t.internal&&VIEW==="site"){var c=clean(safe(u),t.private);upsert({id:t.id,url:c,loading:true,err:""});call("tabs_load",t.id,c);saveSession();paint();return;}
  openUrl(u,{private:!!(t&&t.private&&t.internal==="newtab"),replace:t&&t.internal==="newtab"?t.id:0});}
function openUrl(u,o){o=o||{};u=safe(u);if(!u){say(T.refused);return Promise.resolve(0);}var rec=o.__rec||recOpen(u);
  if(!NATIVE){o.__rec=rec;return hello().then(function(ok){if(ok)return openUrl(u,o);rec.apart=true;apart(clean(u,o.private||privNext));return 0;});}
  var priv=!!o.private&&!!FEAT.private;u=clean(u,priv);
  return call("tabs_open",u,o.active!==false,priv).then(function(id){rec.t1=Date.now();rec.id=id||0;if(!id){rec.err="the tab host refused it";say(T.refused);return 0;}
    var at=-1,r=o.replace?byId(o.replace):null;if(r&&(r.internal==="newtab"||r.internal==="sleep")){at=list.indexOf(r);list.splice(at,1);}
    var t=upsert({id:id,url:u,loading:true,private:priv});if(o.fb){t.fb=o.fb;t.fbTried=false;}if(at>=0){list.splice(list.indexOf(t),1);list.splice(Math.min(at,list.length),0,t);}
    if(o.active!==false){active=id;VIEW="site";privNext=false;call("tabs_show",id);}saveSession();paint();return id;});}
/* where there is no tab host, the device's own browser opens it (the app's open_url, else a new window) */
function apart(u){if(!privNext)remember({url:u,title:hostOf(u)});var a=api();if(a&&typeof a.open_url==="function"){call("open_url",u);return;}try{W.open(u,"_blank","noopener");}catch(e){}}
function showTab(id){var t=byId(id);if(!t)return;if(t.internal==="sleep"){if(!t.waking){t.waking=true;openUrl(t.url,{replace:t.id});}return;}active=id;closeFind();
  if(t.internal){VIEW=t.internal;privNext=t.internal==="newtab"&&!!t.private;hideTab();paint();if(t.internal==="engine")engOpen("");else setTimeout(focusAddr,30);return;}
  VIEW="site";privNext=false;call("tabs_show",id);paint();}
function hideTab(){if(NATIVE)call("tabs_show",0);setLowered(false);}
/* the ⌂ key, the door and the first visit: the browser's one Home, shown again if it is open, else opened (Clavis build 160) */
function home(){showTab(addInt("home").id);}
function newTab(priv){var p=!!priv&&(NATIVE?!!FEAT.private:false);if(priv&&!p&&NATIVE)say(T.privOff);showTab(addInt("newtab",p).id);}
/* one of the browser's own tabs taken away without a trace (a New tab that became a search in the search engine's tab) */
function dropInt(id){var t=byId(id);if(!t||!t.internal||t.internal==="engine")return;list.splice(list.indexOf(t),1);if(active===id)fallback();paint();}
function closable(t){return !!t;}   /* 8.24: the search engine's tab too */
function closeTab(id){var t=byId(id);if(!closable(t))return;var i=list.indexOf(t);list.splice(i,1);
  if((!t.internal||t.internal==="sleep")&&t.url&&!t.private){shut.push({url:t.url,title:t.title});if(shut.length>25)shut.shift();}
  var was=active===id;
  if(was){var n=list[i]||list[i-1]||null;if(!n){fallback();}else{active=n.id;VIEW=n.internal||"site";privNext=n.internal==="newtab"&&!!n.private;}}
  var c=cur(),show=VIEW==="site"&&c&&!c.internal?c.id:0;
  if(!t.internal)call("tabs_close",id,show);else if(was&&show)call("tabs_show",show);
  if(was&&VIEW==="engine")engOpen("");
  if(t.internal==="engine"){try{if(ENG&&ENG.close)ENG.close();}catch(e){}}
  if(!t.internal||t.internal==="sleep")saveSession();paint();}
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
function closeFind(){if(!findEl||findEl.hidden)return;findEl.hidden=true;empty(findEl);var t=cur();if(t&&!t.internal&&NATIVE)call("tabs_find",t.id,"",false);layout();}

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
  /* 8.24: the search engine, folded into the list (her words: "please fold into one of the drop down panel list") */
  if(engOk()){menuEl.appendChild(item(ENG.menu||ENG.name,function(){engShow("");}));menuEl.appendChild(mk("hr","wb-sep"));}
  [item(T.mFind,find,!site||!NATIVE,m+"F"),item(T.mPrint,printPage,!site||!NATIVE||FEAT.print===false,m+"P"),mk("hr","wb-sep"),
    item(T.zIn,function(){zoom("zoomin");},!site||!NATIVE,m+"+"),item(T.zOut,function(){zoom("zoomout");},!site||!NATIVE,m+"−"),item(T.z0,function(){zoom("zoom0");},!site||!NATIVE,m+"0"),
    mk("hr","wb-sep"),item(T.mPriv,function(){newTab(true);},!NATIVE||!FEAT.private,mac?"⇧⌘N":"Ctrl Shift N"),mk("hr","wb-sep"),
    item(T.mHist,showHistory,false,mac?"⌘Y":"Ctrl H"),item(T.mClear,clearSheet,false,mac?"⇧⌘⌫":"Ctrl Shift Del"),mk("hr","wb-sep"),
    item(site&&isRead(t.url)?T.readOut:T.readAdd,function(){if(t&&t.url){var was=isRead(t.url);readToggle(t.url,t.title);say(was?T.readGone:T.readAdded);}},!site||!!(t&&t.private)),
    item(T.mCopy,function(){copyLink(t&&t.url);},!site),item(T.mOut,function(){if(t&&t.url)apartOnly(t.url);},!site)].forEach(function(e){menuEl.appendChild(e);});
  /* 8.26: with the app's side keys out of view, the two she reaches for while reading (Schedae's quick notes, Day or night) and the way back */
  var fn=$("fabNote"),ft=$("fabTheme"),night=D.body.getAttribute("data-theme")==="night";
  menuEl.appendChild(mk("hr","wb-sep"));
  if(fn)menuEl.appendChild(item(T.mNotes,function(){fn.click();}));
  if(ft)menuEl.appendChild(item(night?T.mDay:T.mNight,function(){ft.click();}));
  menuEl.appendChild(item(backTip(),toApp));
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
var DB="ingenium_browser",DATA={hist:[],favs:[],read:[],hide:[],ui:{},priv:{},last:[]},LOADED=false,LOADING=null,LAST=null;
function idb(){return new Promise(function(res,rej){var r;try{r=indexedDB.open(DB,1);}catch(e){rej(e);return;}r.onupgradeneeded=function(){if(!r.result.objectStoreNames.contains("b"))r.result.createObjectStore("b");};
  r.onsuccess=function(){res(r.result);};r.onerror=function(){rej(r.error);};});}
function data(){return DATA;}
function load(){if(LOADING)return LOADING;LOADING=idb().then(function(db){return new Promise(function(res){var q=db.transaction("b","readonly").objectStore("b").get("data");q.onsuccess=function(){res(q.result);};q.onerror=function(){res(null);};});})
  .then(function(v){if(v==null)return null;if(typeof v==="object")return v;var L=W.IngLock;
    if(L&&typeof L.openText==="function"&&/^[^{\[]/.test(String(v)))return Promise.resolve(L.ready?L.ready():null).then(function(){return L.openText(v,"browser");}).then(function(t){return JSON.parse(t);},function(){return null;});
    try{return JSON.parse(v);}catch(e){return null;}})
  .then(function(v){if(v&&typeof v==="object"){
      /* 8.23: what came before the store was read (a page a tab finished loading meanwhile) is kept, with what was kept before, never over it */
      function merge(a,b,key){var seen={},out=[];(a||[]).concat(Array.isArray(b)?b:[]).forEach(function(e){var k=e&&e[key];if(!e||(k&&seen[k]&&key!=="at"))return;if(k)seen[k]=1;out.push(e);});return out;}
      DATA.hist=(DATA.hist||[]).concat(Array.isArray(v.hist)?v.hist:[]);DATA.favs=merge(v.favs,DATA.favs,"url");
      /* 8.23: the reading list, the sites put away, Customise's choices, the marks cut day by day, and the tabs open last time */
      DATA.read=merge(DATA.read,v.read,"url");DATA.hide=Array.isArray(v.hide)?v.hide:DATA.hide;DATA.ui=v.ui&&typeof v.ui==="object"?v.ui:DATA.ui;
      var pv=v.priv&&typeof v.priv==="object"?v.priv:{};Object.keys(DATA.priv||{}).forEach(function(k){pv[k]=(pv[k]||0)+DATA.priv[k];});DATA.priv=pv;
      if(Array.isArray(v.last)&&!DATA.lastSet)DATA.last=v.last;}
    if(LAST===null)LAST=(Array.isArray(v&&v.last)?v.last:[]).slice(0,40);LOADED=true;if(VIS)paint();},function(){LOADED=true;if(LAST===null)LAST=[];});return LOADING;}
var ST=0;function store(){if(!LOADED){load().then(function(){store();});return;}clearTimeout(ST);ST=setTimeout(function(){var txt=JSON.stringify({hist:DATA.hist.slice(0,1500),favs:DATA.favs.slice(0,300),read:DATA.read.slice(0,300),
    hide:DATA.hide.slice(-200),ui:DATA.ui||{},priv:DATA.priv||{},last:DATA.last.slice(0,40)}),L=W.IngLock;
  var sealed=L&&typeof L.active==="function"&&L.active()&&typeof L.sealText==="function"?Promise.resolve(L.ready?L.ready():null).then(function(){return L.sealText(txt,"browser");}):Promise.resolve(txt);
  sealed.then(function(v){return idb().then(function(db){db.transaction("b","readwrite").objectStore("b").put(v,"data");});}).then(null,function(){});},300);}
function remember(e){if(!e||!/^https?:\/\//i.test(e.url||""))return;var h=DATA.hist,now=Date.now();
  if(h[0]&&h[0].url===e.url&&now-h[0].at<30*60e3){if(e.title&&h[0].title!==e.title){h[0].title=e.title;store();}return;}
  h.unshift({url:e.url,title:trunc(e.title||hostOf(e.url),160),at:now});if(h.length>1500)h.length=1500;store();}
function isFav(u){return DATA.favs.some(function(f){return f.url===u;});}
function favToggle(u,title){var i=-1;DATA.favs.forEach(function(f,j){if(f.url===u)i=j;});if(i>=0)DATA.favs.splice(i,1);else DATA.favs.unshift({url:u,title:trunc(title||hostOf(u),120),at:Date.now()});store();renderRow();renderFavBar();if(VIEW!=="site")renderView();}
/* 8.23: the reading list (More, Add to the reading list), kept with the history */
function isRead(u){return DATA.read.some(function(f){return f.url===u;});}
function readToggle(u,title){var i=-1;DATA.read.forEach(function(f,j){if(f.url===u)i=j;});if(i>=0)DATA.read.splice(i,1);else DATA.read.unshift({url:u,title:trunc(title||hostOf(u),160),at:Date.now()});
  if(DATA.read.length>300)DATA.read.length=300;store();if(VIEW!=="site")renderView();}
/* 8.23: the tracking marks cut, counted by day (forty days kept), for the New tab's privacy summary */
function dayKey(t){var d=new Date(t||Date.now());return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate();}
function countMark(n){var k=dayKey(),p=DATA.priv||(DATA.priv={});p[k]=(p[k]||0)+(n||1);var ks=Object.keys(p);if(ks.length>40)ks.slice(0,ks.length-40).forEach(function(x){delete p[x];});store();}
function cut30(){var n=0,since=Date.now()-31*864e5,p=DATA.priv||{};Object.keys(p).forEach(function(k){var a=k.split("-");if(new Date(+a[0],+a[1]-1,+a[2]).getTime()>=since)n+=+p[k]||0;});return n;}
/* 8.23: the tabs open, kept (never a private one) so the New tab and Home can offer them again the next time (Clavis's lastSession) */
var ssT=0;
function saveSession(){if(!LOADED)return;clearTimeout(ssT);ssT=setTimeout(function(){var n=list.filter(function(t){return (!t.internal||t.internal==="sleep")&&!t.private&&/^https?:\/\//i.test(t.url||"");})
    .map(function(t){return {url:t.url,title:trunc(t.title||"",140)};}).slice(0,40);if(JSON.stringify(n)===JSON.stringify(DATA.last||[]))return;DATA.last=n;DATA.lastSet=true;store();},800);}

/* ---------- where the site lies: the view's own place, told to the app (its Mac zoom and the screen's true pixels counted) ---------- */
var layT=0,lastSent="";
function zoomZ(){try{var z=W.IngSize&&typeof W.IngSize.zoom==="function"?+W.IngSize.zoom():1;return z>0?z:1;}catch(e){return 1;}}
function ratio(){try{return typeof W.__ingRealRatio==="function"?W.__ingRealRatio():(W.devicePixelRatio||1);}catch(e){return 1;}}
function size(){if(!sec||!VIS)return;var r=sec.getBoundingClientRect(),top=r.top+(W.pageYOffset||0),h=Math.max(440,Math.round(innerHeight-top-16));sec.style.setProperty("--wb-h",h+"px");}
/* 8.23: the page scrolls on to the masthead at its foot; while the site's place is not wholly in view, the site rests under its still
   picture (which scrolls with the page), and stands again once its place is whole */
function barBottom(){if(D.documentElement.classList.contains("wb-full"))return 0;var b=D.querySelector(".topbar");if(!b)return 0;var r=b.getBoundingClientRect();return r.bottom>0?r.bottom:0;}
function whole(){if(!hole)return false;var r=hole.getBoundingClientRect();return r.top>=barBottom()-2&&r.bottom<=innerHeight+2&&r.height>40;}
/* 8.27: the width the side keys keep at the right of a site's view (Clavis's SIDE_W): in the full window on a Mac or a PC, unless the page
   floats over the site (then the keys stand over the site itself, as Clavis does on the Mac).
   8.29 (Phaistos 3.21, Clavis 172): her words (2 December 2026): "the side buttons are still not actually floating on the websites' pages on
   Ingenium's web browser, it just has a [thinner] column. I want that gone. I want the side buttons to actually float on top of the
   webpages." The column came from 8.23, when the Mac's page stopped floating over the sites (CLEAR_PAGE in ing_tabs.py). Now the Mac's
   page floats again (its grounds made clear over the site, ground() below) and Windows cuts the app's parts out of the site's own window
   (FEAT.cut, the family's tab host): on both the site runs to the window's edge and the keys stand over it. The column is kept only for
   a host that can do neither. */
var SIDE_W=64,LASTRECT=null;
function overLive(){return !!(FEAT.float||FEAT.cut);}
function sideW(){return D.documentElement.classList.contains("wb-full")&&innerWidth>760&&!overLive()?SIDE_W:0;}
function layout(){if(layT)return;layT=requestAnimationFrame(function(){layT=0;size();if(!frame()){lastSent="";ground(false);if(VIS)unwatch();return;}
  var r=hole.getBoundingClientRect(),z=zoomZ(),side=sideW(),rect={x:Math.round((r.left+1)*z),y:Math.round((r.top+1)*z),w:Math.max(0,Math.round((r.width-2-side)*z)),h:Math.max(0,Math.round((r.height-2)*z)),dpr:ratio()};
  D.documentElement.classList.toggle("wb-sidekeys",side>0);LASTRECT=rect;
  var k=JSON.stringify(rect);if(whole()&&k!==lastSent){lastSent=k;call("tabs_layout",rect);}ground(!!FEAT.float&&whole());watch();check();});}
/* the Mac: the page clear where the site shows; its ground painted everywhere else */
var groundEl=null;
function ground(on){var h=D.documentElement;if(!on){if(h.classList.contains("wb-clear"))h.classList.remove("wb-clear");return;}
  if(!groundEl||!groundEl.isConnected){groundEl=mk("div");groundEl.id="wbGround";groundEl.setAttribute("aria-hidden","true");D.body.insertBefore(groundEl,D.body.firstChild);}
  if(!h.classList.contains("wb-clear")){var cs=getComputedStyle(D.body);groundEl.style.backgroundColor=cs.backgroundColor;groundEl.style.backgroundImage=cs.backgroundImage;
    groundEl.style.backgroundSize=cs.backgroundSize;groundEl.style.backgroundPosition=cs.backgroundPosition;h.classList.add("wb-clear");}
  var r=hole.getBoundingClientRect(),L=Math.round(r.left)+"px",Tp=Math.round(r.top)+"px",Rr=Math.round(r.right)+"px",B=Math.round(r.bottom)+"px";
  groundEl.style.clipPath="polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,"+L+" "+Tp+","+Rr+" "+Tp+","+Rr+" "+B+","+L+" "+B+","+L+" "+Tp+")";}
/* 8.30: the body's ground fades over 0.3 s from one colour to the next, so it is read with the fade held, as Phaistos 3.21 does: else
   Safari's engine can read it mid-fade, as the clear page it fades from, and paint that round the site */
function reground(){var h=D.documentElement,b=D.body;if(!h.classList.contains("wb-clear")||!b)return;
  var tv=b.style.getPropertyValue("transition"),tp=b.style.getPropertyPriority("transition");b.style.setProperty("transition","none","important");
  h.classList.remove("wb-clear");ground(true);void getComputedStyle(b).backgroundColor;
  if(tv)b.style.setProperty("transition",tv,tp);else b.style.removeProperty("transition");}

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
/* 8.27: what covers the site is measured against the site's own place (the view less the band the side keys keep at its right), so the
   side keys standing on the page never count as covering it (else, on Windows, every site would rest under its still picture) */
function siteBox(){var r=hole.getBoundingClientRect(),sw=sideW();return {left:r.left,top:r.top,right:r.right-sw,bottom:r.bottom,width:Math.max(0,r.width-sw),height:r.height};}
function covers(){var out=[];if(!hole)return out;var hr=siteBox(),kids=D.body.children;
  for(var i=0;i<kids.length;i++){var e=kids[i],tg=e.tagName;if(tg==="SCRIPT"||tg==="STYLE"||tg==="LINK"||tg==="TEMPLATE"||tg==="NOSCRIPT"||SKIP[e.id]||(e.classList&&e.classList.contains("shell")))continue;
    take(e,hr,out,0);}
  var inner=D.querySelectorAll(".shell [role=menu],.shell [role=listbox],.shell [role=dialog],.shell .dd-list");for(var j=0;j<inner.length;j++)if(!sec.contains(inner[j])&&hits(inner[j],hr))out.push(inner[j]);
  return out;}
var lowered=false;
function setLowered(on){if(on===lowered)return;lowered=on;if(!hole)return;
  if(on){hole.classList.add("lowered");call("tabs_lower",true);}
  else{call("tabs_lower",false).then(function(){setTimeout(function(){if(!lowered){hole.classList.remove("lowered");snap.removeAttribute("src");}},80);});}}
var solidT=0,lastSolid="";
/* 8.29: the radius of a part's corners (a fifth number), so Windows cuts a round key round. A small key with no plate of its own (a side
   key is its emoji alone) is cut round about its emoji, since a window cannot be cut to an emoji's outline: on Windows it shows on a round
   plate of the app's own ground, the live site all around it (on the Mac, where the page is clear, it floats with no plate at all) */
function corner(e,r){try{var st=getComputedStyle(e),c=st.borderTopLeftRadius||"0",v=parseFloat(c)||0;if(/%/.test(c))v=Math.min(r.width,r.height)*v/100;
  if(v<1&&r.width<=72&&r.height<=72&&/rgba\(0, 0, 0, 0\)|transparent/.test(st.backgroundColor))v=Math.min(r.width,r.height)/2;
  return Math.max(0,Math.min(v,r.width/2,r.height/2));}catch(x){return 0;}}
function solids(){var z=zoomZ(),vw=innerWidth,vh=innerHeight,modal=false,hr=siteBox(),rects=covers().map(function(e){var r=e.getBoundingClientRect();
    if(r.left<=hr.left+2&&r.top<=hr.top+2&&r.right>=hr.right-2&&r.bottom>=hr.bottom-2)modal=true;
    return [Math.floor(r.left*z),Math.floor(r.top*z),Math.ceil(r.width*z),Math.ceil(r.height*z),Math.round(corner(e,r)*z)];});
  if(modal)rects=[[0,0,Math.ceil(vw*z),Math.ceil(vh*z)]];return {rects:rects.slice(0,64),modal:modal};}
var mo=null,pend=0,later=0,tick=0;
/* 8.29: her words (2 December 2026): "the sticky notes do float on top of the website pages but they still everything going on on the
   website and disrupts the website from running ... investigate the cause and fix the issue at the root". The cause: with the site's
   view over the page (Windows always; the Mac since 8.23), any note, key, menu or panel over the site set it aside under a still picture
   (tabs_lower), and a site set aside stops: no video, no typing, nothing moving. Now the app is told where each of its parts stands
   (tabs_solid): the Mac passes the pointer to the site everywhere else under its clear page, Windows cuts the parts out of the site's
   window. The site is set aside only under a sheet over all of it (modal), or while its place is scrolled partly out of view. */
function sendSolid(){if(!frame())return;var s=solids(),k=JSON.stringify(s);if(k!==lastSolid){lastSolid=k;call("tabs_solid",s);}
  if(!FEAT.float)setLowered(!!s.modal||!whole());}
function check(){if(!frame())return;if(overLive()){if(!solidT)solidT=requestAnimationFrame(function(){solidT=0;sendSolid();});clearTimeout(later);later=setTimeout(sendSolid,300);return;}
  if(!pend)pend=requestAnimationFrame(function(){pend=0;if(frame())setLowered(!whole()||covers().length>0);});
  clearTimeout(later);later=setTimeout(function(){if(frame())setLowered(!whole()||covers().length>0);},300);}
function watch(){if(mo)return;try{mo=new MutationObserver(check);mo.observe(D.body,{childList:true,subtree:false});
    mo.observe(D.body,{attributes:true,subtree:true,attributeFilter:["class","hidden","open","aria-hidden"]});}catch(e){}
  tick=setInterval(function(){if(frame())check();},900);lastSolid="";check();}
function unwatch(){if(mo){mo.disconnect();mo=null;}clearInterval(tick);tick=0;clearTimeout(later);if(overLive()&&lastSolid!==""&&NATIVE)call("tabs_solid",{rects:[],modal:false});lastSolid="";if(lowered)setLowered(false);}

/* ---------- night is the pages' too ---------- */
var lastTheme="";
function theme(){if(!NATIVE)return;var o={night:D.body.getAttribute("data-theme")==="night",pages:"auto"},k=JSON.stringify(o);if(k===lastTheme)return;lastTheme=k;call("tabs_theme",o);}

/* ---------- what the app tells (ing_tabs.py's tab_push) ---------- */
function isPic(v){return typeof v==="string"&&v.length<600000&&/^data:image\/(png|jpeg|gif|webp|x-icon|vnd\.microsoft\.icon|svg\+xml);base64,[A-Za-z0-9+\/=]+$/.test(v);}
var rsT=0;function soon(){if(rsT)return;rsT=setTimeout(function(){rsT=0;paint();},60);}
function native(ev){if(!ev||typeof ev!=="object")return;
  switch(ev.t){
    case "tab":var rr=recBy(ev.id);if(rr){if(!rr.t2&&(ev.progress>0||ev.loading===false))rr.t2=Date.now();if(ev.loading===false&&!rr.t3&&!ev.err)rr.t3=Date.now();
        if(ev.err)rr.err=String(ev.err).slice(0,90);rr.low=lowered;}
      var o=byId(ev.id),was=!!(o&&o.loading),t=upsert(ev);if(ev.err&&t.fb&&!t.fbTried&&(!t.url||hostOf(t.url)===hostOf(t.fb))){t.fbTried=true;var fbu=t.fb;t.fb="";t.err="";t.loading=true;t.url=fbu;call("tabs_load",t.id,fbu);soon();break;}if(ev.loading===false&&!ev.err)t.fb="";if(was&&!t.loading&&!t.err&&!t.private)remember({url:t.url,title:t.title});
      else if(!t.loading&&!t.private&&t.title&&DATA.hist[0]&&DATA.hist[0].url===t.url&&!DATA.hist[0].title)remember({url:t.url,title:t.title});if(ev.url!==undefined)saveSession();soon();break;
    case "new":upsert(ev);if(ev.active){active=ev.id;VIEW="site";privNext=false;}saveSession();soon();break;
    case "close":var c=byId(ev.id);if(c&&!c.internal){list.splice(list.indexOf(c),1);if(c.url&&!c.private)shut.push({url:c.url,title:c.title});
        if(active===ev.id){var nx=byId(ev.active);if(nx&&!nx.internal){active=nx.id;VIEW="site";}else fallback();}saveSession();}soon();break;
    case "show":if(ev.id===0){if(VIEW==="site")fallback();}else{var sh=byId(ev.id);if(sh&&!sh.internal){active=ev.id;VIEW="site";privNext=false;}}soon();break;
    case "snap":if(lowered&&snap&&ev.id===active&&typeof ev.src==="string"&&/^data:image\/(jpeg|png);base64,/.test(ev.src))snap.src=ev.src;break;
    case "icon":var ic=byId(ev.id),pic=isPic(ev.now)?ev.now:isPic(ev.src)?ev.src:"";if(ic&&pic){ic.icon=pic;var hh=hostOf(ic.url||ev.url||"");if(hh)ICONS[hh]=pic;soon();}break;
    case "zoom":var zt=byId(ev.id);if(zt&&typeof ev.z==="number"){zt.zoom=ev.z;if(ev.id===active)renderRow();}break;
    case "download":if(ev.name)say(ev.state==="done"?T.dlDone+ev.name+(ev.where?" ("+ev.where+")":""):ev.state==="failed"?T.dlFail+ev.name:T.dlStart+ev.name+"…");break;
    case "key":keyCmd(ev.cmd);break;
    case "state":sync(ev);soon();break;}}

/* ---------- the keys, as a browser's (only while the browser is in view) ---------- */
function keyCmd(c){switch(c){
  case "newtab":case "newwin":newTab(false);break;case "newpriv":newTab(true);break;case "close":if(closable(cur())&&VIEW!=="history")closeTab(active);break;
  case "next":cycle(1);break;case "prev":cycle(-1);break;case "reopen":reopen();break;case "reload":nav("reload");break;
  case "back":nav("back");break;case "forward":nav("forward");break;case "addr":focusAddr();break;case "find":find();break;case "print":printPage();break;
  case "zoomin":case "zoomout":case "zoom0":zoom(c);break;case "history":showHistory();break;case "clear":clearSheet();break;
  default:var m=/^nth([1-9])$/.exec(c||"");if(m&&list.length){var n=+m[1];var t=n>=9?list[list.length-1]:list[Math.min(n,list.length)-1];if(t)showTab(t.id);}}}
D.addEventListener("keydown",function(e){if(!VIS)return;var mod=e.metaKey||e.ctrlKey,k=(e.key||"").toLowerCase(),c="";
  if(e.ctrlKey&&k==="tab")c=e.shiftKey?"prev":"next";
  else if(mod&&e.shiftKey&&(k==="backspace"||k==="delete"))c="clear";
  else if(mod&&!e.altKey){if(k==="t")c=e.shiftKey?"reopen":"newtab";else if(k==="w"&&closable(cur())&&VIEW!=="history")c="close";else if(k==="n"&&e.shiftKey)c="newpriv";else if(k==="l")c="addr";
    else if(k==="r"&&VIEW==="site")c="reload";else if(k==="["&&VIEW==="site")c="back";else if(k==="]"&&VIEW==="site")c="forward";else if(/^[1-9]$/.test(k)&&list.length)c="nth"+k;
    else if(k==="f"&&VIEW==="site")c="find";else if(k==="p"&&VIEW==="site")c="print";else if((k==="y"&&e.metaKey)||(k==="h"&&e.ctrlKey&&!e.metaKey))c="history";
    else if((k==="="||k==="+")&&VIEW==="site")c="zoomin";else if(k==="-"&&VIEW==="site")c="zoomout";else if(k==="0"&&VIEW==="site")c="zoom0";}
  else if(e.altKey&&VIEW==="site"&&(k==="arrowleft"||k==="arrowright"))c=k==="arrowleft"?"back":"forward";
  else if(k==="f5"&&VIEW==="site")c="reload";
  if(!c)return;e.preventDefault();e.stopPropagation();keyCmd(c);},true);

/* ---------- 8.23: a search engine of the family's own, in a tab of its own at the head of the strip ----------
   The browser keeps the place; the engine brings itself (modules/r429.js: Clavis, where it is carried: the master edition and Phaistos).
   It is given the view's own place for it (ewrap) when its tab is shown, words to search, and word when the browser is left or the app turns
   to Night; it opens what it finds through the browser (IngBrowser.openFrom), so a result comes to a tab here. Where no engine is carried
   (the editions for other people), the browser searches on DuckDuckGo, as before. */
var ENG=null,ewrap=null;
function engOk(){try{return !!(ENG&&ENG.ok());}catch(e){return false;}}
function engOpen(q){if(!ENG||!ewrap)return;try{ENG.show(ewrap,q||"");}catch(e){}}
function engShow(q){if(!engOk())return;showTab(addInt("engine").id);if(q)engOpen(String(q));}
function engine(e){if(!e||typeof e.ok!=="function"||typeof e.show!=="function"||!e.name)return false;ENG=e;if(sec)paint();return true;}
/* a link the engine opens: in a tab here, its tracking marks taken off; where there is no tab host, in the device's own browser */
function openFrom(u,o){var s2=safe(u);if(!s2)return false;if(!hostable()){apart(clean(s2,false));return true;}openUrl(s2,{private:!!(o&&o.private)});return true;}
/* Clavis 208 (23 December 2026): a fare site, an airline or a train that Clavis's Travel opens privately comes to a private tab here,
   where the tab host has them (openFrom's private, as openUrl's); canPrivate says whether it has them */
function canPrivate(){return NATIVE&&!!FEAT.private;}

/* ---------- in view, and out of it ---------- */
function seen(){var on=!!(sec&&sec.classList.contains("active"));if(on===VIS)return;VIS=on;
  /* 8.26: the browser covers the window while it is open, and gives the window back to the app when it is left */
  D.documentElement.classList.toggle("wb-full",on);
  if(on){try{W.scrollTo(0,0);}catch(e){}backTitle();layout();load();hello().then(function(){paint();viewBack();});paint();if(VIEW==="engine")engOpen("");}
  else{closeMenu();closeFind();if(NATIVE)call("tabs_show",0);unwatch();ground(false);try{if(ENG&&ENG.away)ENG.away();}catch(e){}}}
W.addEventListener("resize",function(){if(VIS)layout();});
W.addEventListener("scroll",function(){if(VIS&&frame())layout();},{passive:true});
try{new MutationObserver(function(){theme();try{if(ENG&&ENG.dress)ENG.dress();}catch(e){}if(D.documentElement.classList.contains("wb-clear"))reground();if(VIS){if(frame())renderTabs();else paint();}}).observe(D.body,{attributes:true,attributeFilter:["data-theme"]});}catch(e){}
W.addEventListener("pagehide",function(){if(NATIVE&&active)call("tabs_show",0);});
/* 8.23: while the browser is the page open, its host is asked for as soon as the app is ready (pywebview's api comes a moment after the
   page), and the page drawn again with what it says; elsewhere it waits until the browser opens, as before */
function ready(){if(NATIVE||!VIS||!hostable())return;hello().then(function(ok){if(!VIS)return;paint();if(ok)viewBack();});}
/* 8.39, her words (7 December 2026): "when I first open the web browser on its Home page everything is just stiff and have no animation
   upon hover ... nothing is animated or responsive to my mouse or even seem clickable until I open another tab and then go back to the
   home and then movement and animation is suddenly restored". The tab host is set up at the browser's first opening (on the Mac it lifts
   the app's page out of the window and lays it in a frame of its own, ing_tabs.py _MacTabs._setup), and the page heard the pointer move
   but no longer which part it was over (source/rig/mac_browser: no mouseover after the set-up). Going to another tab and back to Home
   made the page ask for its own view again (tabs_show with 0), which gave it back. Now the page asks for it as soon as the host has
   answered, whenever Home, a New tab or another of the browser's own pages is in view, and once more a moment later. */
function viewBack(){if(!NATIVE)return;if(frame()){call("tabs_show",active);return;}call("tabs_show",0);
  setTimeout(function(){if(NATIVE&&VIS&&!frame())call("tabs_show",0);},450);}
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
function wrapGo(){var og=W.go;if(typeof og!=="function"||og.__r428)return;var ng=function(p){
    /* 8.26: the page she leaves for another is remembered, so the way back from the browser brings her to it */
    try{var h=here();if(h)CAME=h;}catch(e){}
    var r=og.apply(this,arguments);try{seen();}catch(e){}try{sideMark();}catch(e){}return r;};
  try{Object.keys(og).forEach(function(k){ng[k]=og[k];});}catch(e){}ng.__r428=true;W.go=ng;try{go=ng;}catch(e){}}
/* wrapped once only: Phaistos wraps the same list after this, and a second wrap would write the browser's lines twice */
var DIAGW=false;
function wrapDiag(){if(DIAGW)return;var og=W.ingDiagLines;if(typeof og!=="function"||og.__r428)return;DIAGW=true;
  var ng=function(){var d=og.apply(this,arguments);try{if(d&&d.parts)d.parts=d.parts.concat(browserLines());}catch(e){}return d;};ng.__r428=1;W.ingDiagLines=ng;
  try{ingDiagLines=ng;}catch(e){}}
wrapDiag();
setInterval(function(){try{nav0();if(typeof W.go==="function"&&!W.go.__r428)wrapGo();wrapDiag();}catch(e){}},3000);
W.IngBrowser={open:function(u){try{W.go("browser");}catch(e){}return openUrl(u,{});},list:function(){return list.slice();},active:function(){return active;},view:function(){return VIEW;},
  native:function(){return NATIVE;},features:function(){return FEAT;},data:function(){return DATA;},asAddress:asAddress,searchUrl:searchUrl,go:goTo,home:home,newTab:newTab,history:showHistory,
  clearSheet:clearSheet,full:function(){return D.documentElement.classList.contains("wb-full");},toApp:toApp,cameFrom:function(){return CAME;},siteRect:function(){return LASTRECT;},record:function(){return browserLines();},lowered:function(){return lowered;},solids:function(){return frame()?solids():null;},covers:function(){return covers().length;},layoutSent:function(){return lastSent;},
  /* 8.23 */
  show:showTab,close:closeTab,clean:function(u){return clean(u,true);},reopenLast:reopenLast,last:function(){return lastLeft();},customise:function(){var b=sec&&sec.querySelector(".nt-custom");if(b)customise(b);},
  read:{list:function(){return DATA.read.slice();},toggle:readToggle,has:isRead},
  engine:engine,engineShow:engShow,engineOk:engOk,openFrom:openFrom,canPrivate:canPrivate,night:night};
})();
;try{window.__ingParts["p428"]="running";}catch(_){}
</script>
