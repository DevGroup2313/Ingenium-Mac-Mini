<style id="r448-css">
/* ============ R448 · FOUR NEW PAPERS: WHITE, LIGHT GREY, DARK GREY AND BLACK (Ingenium 8.54, 17 December 2026) ============
   Her words (14 December 2026): "I want you to add a white, light grey, dark grey, and black colour shades to the sticky notes colour
   shades on all of my apps's Schedae panel. I have made this request many times and I really want to see it done. I want those colour
   shades shown on both Day and Night mode inside of my apps." Her choice on the live preview (17 December 2026): "Night choice B", each
   paper keeps its day shade by night.
   The papers themselves (their faces, dots, names and night map) are set in build_page.py (8.54). These rules give each its writing:
   - by day, Dark grey and Black carry light writing and light keys (the night notes' own cream ink);
   - by night, White and Light grey keep the day's dark writing and dark keys, so a white note stays white with dark words;
   - by night, Dark grey keeps light writing, with brighter keys than the night notes' own, so they read on its mid grey.
   Black by night, and White and Light grey by day, need nothing new: the page's own rules already read on them.
   Every word and key on the four papers reads at 4.5 to 1 or more, by day and by night, at rest and under the pointer. */

/* by day: Dark grey and Black carry light writing */
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"],
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"],
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body *,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body *{
  color:#e8dcc0 !important;-webkit-text-fill-color:#e8dcc0 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body:empty::before,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-body:empty::before{color:rgba(232,220,192,.42) !important;-webkit-text-fill-color:rgba(232,220,192,.42) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-head,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-head{background:rgba(255,246,228,.06) !important;color:#e0d4b6 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool{color:#e0d4b6 !important;-webkit-text-fill-color:#e0d4b6 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:hover,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-iconbtn:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:focus-visible,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tool:focus-visible{
  background:rgba(255,246,228,.13) !important;color:#faf5e8 !important;-webkit-text-fill-color:#faf5e8 !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tools,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-tools{border-top-color:rgba(0,0,0,.36) !important}
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-resize,
html body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="black"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(255,246,228,.26) 50%) !important}
/* by night: White and Light grey keep their dark writing */
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"],
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"],
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body *,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body *{
  color:#4a3f1e !important;-webkit-text-fill-color:#4a3f1e !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-body:empty::before,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body:empty::before{color:rgba(74,63,30,.45) !important;-webkit-text-fill-color:rgba(74,63,30,.45) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-head,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-head{background:rgba(16,42,58,.07) !important;color:#6b5d2e !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-iconbtn,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-tool{color:#6b5d2e !important;-webkit-text-fill-color:#6b5d2e !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-iconbtn:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-tool:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-iconbtn:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-iconbtn:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tool:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-tool:focus-visible{
  background:rgba(0,0,0,.10) !important;color:#2c2410 !important;-webkit-text-fill-color:#2c2410 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-tools,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-tools{border-top-color:rgba(0,0,0,.10) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="white"] .sn-resize,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(0,0,0,.20) 50%) !important}
/* by night: Dark grey keeps light writing, with brighter keys */
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"],
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body *{
  color:#e8dcc0 !important;-webkit-text-fill-color:#e8dcc0 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-body:empty::before{color:rgba(232,220,192,.42) !important;-webkit-text-fill-color:rgba(232,220,192,.42) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-head{background:rgba(255,246,228,.06) !important;color:#e0d4b6 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool{color:#e0d4b6 !important;-webkit-text-fill-color:#e0d4b6 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:hover,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-iconbtn:focus-visible,
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tool:focus-visible{
  background:rgba(255,246,228,.13) !important;color:#faf5e8 !important;-webkit-text-fill-color:#faf5e8 !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-tools{border-top-color:rgba(0,0,0,.36) !important}
html body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="darkgrey"] .sn-resize{background:linear-gradient(135deg,transparent 50%,rgba(255,246,228,.26) 50%) !important}
/* Light grey: the hint in an empty note a touch deeper, by day and by night, so it reads as the hint does on Ingenium's own papers
   (Phaistos sets its own) */
html:not([data-phx-pal]) body:not([data-theme="night"]) .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body:empty::before,
html:not([data-phx-pal]) body[data-theme="night"] .sticky-note.sticky-note:not(#sn-z)[data-sn-paper="lightgrey"] .sn-body:empty::before{color:rgba(74,63,30,.5) !important;-webkit-text-fill-color:rgba(74,63,30,.5) !important}
</style>
