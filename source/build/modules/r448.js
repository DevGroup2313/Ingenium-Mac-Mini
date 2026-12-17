<style id="r448-css">
/* ============ R448 · FOUR NEW PAPERS: WHITE, LIGHT GREY, DARK GREY AND BLACK (Ingenium 8.54, 17 December 2026) ============
   Her words (14 December 2026): "I want you to add a white, light grey, dark grey, and black colour shades to the sticky notes colour
   shades on all of my apps's Schedae panel. I have made this request many times and I really want to see it done. I want those colour
   shades shown on both Day and Night mode inside of my apps." On the preview she first chose B (each paper keeps its day shade by
   night). On 17 December she asked instead: "please only show the dark colour shades of the sticky notes on Night mode and keep the
   light ones on Day mode." So by night each paper turns to its own dark twin, as every other paper already does: White becomes
   Moonstone, Light grey becomes Pewter and Dark grey becomes Graphite, and Black stays a true black.
   The papers themselves (their faces, dots, names and night map) are set in build_page.py (8.54). These rules give each its writing:
   - by day, Dark grey carries light writing and light keys (the night notes' own cream ink);
   - by night, Pewter and Graphite carry the night notes' own writing, as every other paper does;
   - White and Black by day, and Moonstone and Black by night, are neutral throughout, with no tint at all: White carries black writing
     and dark grey keys on a head that is a whisper of grey; Moonstone and Black carry white writing and light grey keys on a head that
     is a whisper of light. Her words (17 December 2026): "The white sticky notes do not look white at all.", "Neither does the black
     sticky notes." and "These colours do not look right, the white and black colours look tinted and off. I want them fixed on all of
     the apps please."
   Light grey by day needs nothing new: the page's own rules already read on it.
   Every word and key on the four papers reads at 4.5 to 1 or more, by day and by night, at rest and under the pointer. */

/* by day: Dark grey carries light writing */
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"],
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body *{
  color:#e8dcc0 !important;-webkit-text-fill-color:#e8dcc0 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body:empty::before{color:rgba(232,220,192,.42) !important;-webkit-text-fill-color:rgba(232,220,192,.42) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-head{background:rgba(255,246,228,.06) !important;color:#e0d4b6 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool{color:#e0d4b6 !important;-webkit-text-fill-color:#e0d4b6 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:focus-visible{
  background:rgba(255,246,228,.13) !important;color:#faf5e8 !important;-webkit-text-fill-color:#faf5e8 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tools{border-top-color:rgba(0,0,0,.36) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(255,246,228,.26) 50%) !important}
/* Light grey by day: the hint in an empty note a touch deeper, so it reads as the hint does on Ingenium's own papers
   (Phaistos sets its own) */
html:not([data-phx-pal]) body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body:empty::before{color:rgba(74,63,30,.5) !important;-webkit-text-fill-color:rgba(74,63,30,.5) !important}
/* White truly white and Black truly black, with no tint. Her words (17 December 2026): "The white sticky notes do not look white at
   all.", "Neither does the black sticky notes." and "the white and black colours look tinted and off". White's face was pure white,
   but its head was a blue-grey, its edges a mid grey, its writing olive and its dot shaded grey; Black was a bluish charcoal with
   cream writing. Now both are neutral throughout: White by day (its pale edges set in build_page.py) carries black writing; Moonstone
   (White by night) and Black (build_page.py: #0d0d0d, with a neutral lit edge) carry white writing; their dots are neutral too. */
/* White by day: black writing, dark grey keys, a head that is a whisper of grey */
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"],
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body *{
  color:#141414 !important;-webkit-text-fill-color:#141414 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body:empty::before{color:rgba(20,20,20,.42) !important;-webkit-text-fill-color:rgba(20,20,20,.42) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-head{background:rgba(0,0,0,.025) !important;color:#3d3d3d !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool{color:#3d3d3d !important;-webkit-text-fill-color:#3d3d3d !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:focus-visible{
  background:rgba(0,0,0,.06) !important;color:#000000 !important;-webkit-text-fill-color:#000000 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tools{border-top-color:rgba(0,0,0,.08) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(0,0,0,.14) 50%) !important}
/* Moonstone, White by night: white writing, light grey keys, a head that is a whisper of light */
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"],
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body *{
  color:#f0f0f0 !important;-webkit-text-fill-color:#f0f0f0 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body:empty::before{color:rgba(240,240,240,.45) !important;-webkit-text-fill-color:rgba(240,240,240,.45) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-head{background:rgba(255,255,255,.04) !important;color:#dedede !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool{color:#dedede !important;-webkit-text-fill-color:#dedede !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:focus-visible{
  background:rgba(255,255,255,.14) !important;color:#ffffff !important;-webkit-text-fill-color:#ffffff !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tools{border-top-color:rgba(255,255,255,.10) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(255,255,255,.24) 50%) !important}
/* Black, by day and by night: white writing, light grey keys, a head that is a whisper of light */
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"],
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"],
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body *,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body *{
  color:#f0f0f0 !important;-webkit-text-fill-color:#f0f0f0 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body:empty::before,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body:empty::before{color:rgba(240,240,240,.42) !important;-webkit-text-fill-color:rgba(240,240,240,.42) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-head,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-head{background:rgba(255,255,255,.035) !important;color:#d4d4d4 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool{color:#d4d4d4 !important;-webkit-text-fill-color:#d4d4d4 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:focus-visible{
  background:rgba(255,255,255,.13) !important;color:#ffffff !important;-webkit-text-fill-color:#ffffff !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tools,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tools{border-top-color:rgba(255,255,255,.09) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-resize,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(255,255,255,.22) 50%) !important}
/* the dots: White by day, at rest and under the pointer */
html body:not([data-theme="night"]) .sn-dot[data-sn-col="white"]:not(:active),
html body:not([data-theme="night"]) #schedaePanel .sch-dot[data-paper-dot="white"]{box-shadow:inset 0 0 0 1px rgba(0,0,0,.13),inset 0 -1.5px 1.5px rgba(0,0,0,.05),0 2px 0 rgba(40,20,70,.14),0 3px 6px rgba(40,20,70,.11)}
html body:not([data-theme="night"]) .sn-dot[data-sn-col="white"]:hover:not(:active){box-shadow:inset 0 0 0 1px rgba(0,0,0,.13),inset 0 -1.5px 1.5px rgba(0,0,0,.05),0 3.5px 0 rgba(40,20,70,.14),0 6px 10px rgba(40,20,70,.13)}
/* Moonstone by night: the night dots' own light and shade, with a neutral ring in place of the warm one; it rises under the pointer */
html body[data-theme="night"] .sn-dot[data-sn-col="white"]:not(.sel):not(:active),
html body[data-theme="night"] #schedaePanel .sch-dot[data-paper-dot="white"]:not(:active){box-shadow:inset 0 0 0 1px rgba(255,255,255,.28),inset 0 1.5px 1px rgba(255,255,255,.22),inset 0 -2px 2px rgba(0,0,0,.35),0 2px 0 rgba(0,0,0,.45),0 3px 6px rgba(0,0,0,.3)}
html body[data-theme="night"] .sn-dot[data-sn-col="white"]:hover:not(.sel):not(:active){box-shadow:inset 0 0 0 1px rgba(255,255,255,.32),inset 0 1.5px 1px rgba(255,255,255,.25),inset 0 -2px 2px rgba(0,0,0,.3),0 3.5px 0 rgba(0,0,0,.42),0 6px 10px rgba(0,0,0,.32)}
/* Black by day: only a faint gleam along its top, so the dot reads as black */
html body:not([data-theme="night"]) .sn-dot[data-sn-col="black"]:not(:active),
html body:not([data-theme="night"]) #schedaePanel .sch-dot[data-paper-dot="black"]{box-shadow:inset 0 1px 1px rgba(255,255,255,.16),inset 0 -2px 2px rgba(0,0,0,.4),0 2px 0 rgba(40,20,70,.16),0 3px 6px rgba(40,20,70,.12)}
html body:not([data-theme="night"]) .sn-dot[data-sn-col="black"]:hover:not(:active){box-shadow:inset 0 1px 1px rgba(255,255,255,.18),inset 0 -2px 2px rgba(0,0,0,.4),0 3.5px 0 rgba(40,20,70,.15),0 6px 10px rgba(40,20,70,.14)}
/* Black by night: a fine neutral ring, so it shows on the dark menu, with a fainter gleam; it rises under the pointer */
html body[data-theme="night"] .sn-dot[data-sn-col="black"]:not(.sel):not(:active),
html body[data-theme="night"] #schedaePanel .sch-dot[data-paper-dot="black"]:not(:active){box-shadow:inset 0 0 0 1px rgba(255,255,255,.28),inset 0 1px 1px rgba(255,255,255,.10),inset 0 -2px 2px rgba(0,0,0,.35),0 2px 0 rgba(0,0,0,.45),0 3px 6px rgba(0,0,0,.3)}
html body[data-theme="night"] .sn-dot[data-sn-col="black"]:hover:not(.sel):not(:active){box-shadow:inset 0 0 0 1px rgba(255,255,255,.32),inset 0 1px 1px rgba(255,255,255,.12),inset 0 -2px 2px rgba(0,0,0,.3),0 3.5px 0 rgba(0,0,0,.42),0 6px 10px rgba(0,0,0,.32)}
html body[data-theme="night"] .sn-menu .sn-dot.sel[data-sn-col="black"]{box-shadow:0 0 0 2px #a98be0,inset 0 1px 1px rgba(255,255,255,.12),inset 0 -2px 3px rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.62),0 4px 8px rgba(0,0,0,.5)}
</style>
