<style id="r439-css">
/* ============ R439 · NOTHING ON A STILL PAGE IS DRAWN AGAIN BY THE PROCESSOR (Ingenium 8.39, Phaistos 3.30, 7 December 2026) ============
   Her words (7 December 2026): "As soon as I opened Ingenium, it started lagging and freezing inside of the app even when I am typing and
   my macbook's fan is just on full blast because the app is overheating my device and I am only on the Homep page. I want you to
   investigate the cause of this issue all over the app and fix it at the root so that Ingenium no longer overheats any of my devices".
   Measured on GitHub's Mac, in the Mac app's own web view (source/rig/mac_heat): a motion the graphics chip moves (a turn, a fade, a
   sway) costs the page about 3 per cent of a core; a motion the processor must draw again at every frame (a part turned inside a
   drawing, a motion in steps, a moving shadow) costs about 22 to 24 per cent, however small it is, as the whole page is gone over for
   each frame. Every page was searched for the second kind, as Safari's engine runs the page:
   - Home's six orbs drifted in steps (600 a minute). A Mac's graphics chip cannot take a stepped motion, so the processor moved each orb
     at every step. They now drift smooth on the chip (modules/r306.js, driftCheck); each step was about a tenth of a pixel, so the
     drift looks as it did.
   - The engine's dot in the top bar breathed with a shadow redrawn at every frame whenever motion was reduced (Minimal motion, or the
     Mac's own Reduce motion): a later rule gave the old breath back over the one meant to still it (about 20 per cent of a core on the
     Mac, with 9 more in the Mac's own drawing). It now stays still there, as the status dot beside it always did and as the app's rules
     say. With motion on, it breathes as before, on a ring of its own that the graphics chip moves (modules/r242.js).
   Nothing else on any page is drawn again at every frame in Safari's engine (the seals' parts are turned on the chip, modules/r306.js).
   The one exception is the Build page's still stone, shown only where the graphics card cannot draw the scene. ============ */
html body .cl-key .dot,html body .cl-key.live .dot,html body .cl-key.err .dot{animation:none}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p439"]="started";}catch(_){}
/* R439 is its style alone (above), with the change it describes in modules/r306.js. */
;try{window.__ingParts["p439"]="running";}catch(_){}
</script>
