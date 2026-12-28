<style id="r442-css">
/* ============ R442 · THE CHAT BOX'S PANELS, RAISED, LAVENDER AND ALIVE (Ingenium 8.42, 8 December 2026) ============
   Her words (8 December 2026): "Please give the drop down panels from the chat textboxes for Ingenium and Phaistos the animated popped
   out raised 3D look and effect right now they look really flat with just the light purple shade and I really want the app to have a
   consistent look throughout its page and overall display." And, with a picture of the + menu: "I also want the light lavender shading
   to be applied to the selected popped out raised 3D selection on the panels from the textbox instead of leaving it just plain white.
   It looks too plain."
   Found: the + menu's rows rose under the pointer as plain white cards (r333); the rows of the model menu and of Effort only took a flat
   light purple shade (var(--accent-softer)), and older rules held them still. Only Effort popped out as it opened (R215's effUp).
   Now every panel the chat box opens pops out of the box as it opens, with Effort's own motion, and every row in it rises the same way
   under the pointer (and under the keyboard): r333's lift and lip, on a face of light lavender, the light purple shade she knew now on
   a raised card. By night the row keeps the night's raised face. Pressed, it sinks. Under Minimal motion nothing moves.
   The lavender is written with the page's own colours (--accent-softer, --accent-soft over --card-hi, --card-lo), so an app made from
   this page wears its own palette there: Phaistos, which has no purple, shows its light blue in Sky and its pink in Blush. */
.chat-menu.chat-menu:not([hidden]),.cmp-pop.cmp-pop:not([hidden]){animation:effUp .16s cubic-bezier(.34,1.3,.64,1);transform-origin:bottom left}
.chat-menu.chat-menu.right:not([hidden]){transform-origin:bottom right}
.chat-menu.chat-menu:not(.up):not([hidden]){transform-origin:top left}
html body #chatPlusMenu .pm-item,html body .chat-menu.chat-menu .menu-btn.menu-btn,html body .eff-menu .eff-opt.eff-opt{
  transition:transform .22s cubic-bezier(.34,1.45,.64,1),box-shadow .22s ease,background .18s ease,color .14s ease}
/* the row that rises: light lavender, raised */
html body #chatPlusMenu .pm-item:hover,html body #chatPlusMenu .pm-item:focus-visible,
html body .chat-menu.chat-menu .menu-btn.menu-btn:hover,html body .chat-menu.chat-menu .menu-btn.menu-btn:focus-visible,
html body .eff-menu .eff-opt.eff-opt:hover,html body .eff-menu .eff-opt.eff-opt:focus-visible{
  background:linear-gradient(180deg,var(--accent-softer),var(--accent-soft)),linear-gradient(180deg,var(--card-hi),var(--card-lo));
  border-color:transparent;transform:translateY(-2px);
  box-shadow:inset 0 -1.5px 0 rgba(40,22,68,.12),0 2px 0 rgba(40,22,68,.20),0 5px 9px rgba(40,22,68,.14)}
/* by night: the night's raised face, the same in every panel (r333's for the + menu) */
html body[data-theme="night"] #chatPlusMenu .pm-item:hover,html body[data-theme="night"] #chatPlusMenu .pm-item:focus-visible,
html body[data-theme="night"] .chat-menu.chat-menu .menu-btn.menu-btn:hover,html body[data-theme="night"] .chat-menu.chat-menu .menu-btn.menu-btn:focus-visible,
html body[data-theme="night"] .eff-menu .eff-opt.eff-opt:hover,html body[data-theme="night"] .eff-menu .eff-opt.eff-opt:focus-visible{
  background:linear-gradient(180deg,#3f3557,#322a47);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.10),inset 0 -1.5px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.5),0 5px 9px rgba(0,0,0,.36)}
/* pressed, it sinks */
html body #chatPlusMenu .pm-item:active,html body .chat-menu.chat-menu .menu-btn.menu-btn:active,html body .eff-menu .eff-opt.eff-opt:active{
  transform:translateY(1px);transition-duration:.08s;box-shadow:0 1px 0 rgba(40,22,68,.2)}
html body[data-theme="night"] #chatPlusMenu .pm-item:active,html body[data-theme="night"] .chat-menu.chat-menu .menu-btn.menu-btn:active,
html body[data-theme="night"] .eff-menu .eff-opt.eff-opt:active{box-shadow:0 1px 0 rgba(0,0,0,.5)}
.chat-menu.chat-menu .menu-btn.menu-btn.danger:hover{color:var(--bad)}
body[data-motion="minimal"] .chat-menu.chat-menu:not([hidden]),body.calm .chat-menu.chat-menu:not([hidden]),
body[data-motion="minimal"] .cmp-pop.cmp-pop:not([hidden]),body.calm .cmp-pop.cmp-pop:not([hidden]){animation:none}
body[data-motion="minimal"] #chatPlusMenu .pm-item,body[data-motion="minimal"] .chat-menu.chat-menu .menu-btn.menu-btn,
body[data-motion="minimal"] .eff-menu .eff-opt.eff-opt{transition:none!important;transform:none!important}
@media (prefers-reduced-motion:reduce){.chat-menu.chat-menu:not([hidden]),.cmp-pop.cmp-pop:not([hidden]){animation:none}
  #chatPlusMenu .pm-item,.chat-menu.chat-menu .menu-btn.menu-btn,.eff-menu .eff-opt.eff-opt{transition:none!important;transform:none!important}}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p442"]="started";}catch(_){}
/* ============ R442 · THE CHAT BOX'S PANELS, RAISED, LAVENDER AND ALIVE (Ingenium 8.42): its look is all in the style above ============ */
try{(window.__ingParts=window.__ingParts||{})["p442"]="ok";}catch(_){}
</script>
