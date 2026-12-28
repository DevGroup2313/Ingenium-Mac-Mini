<style id="r461-css">
/* ============ R461 · NO LIGHT UNDER THE POINTER ON THE INSTRUMENTS (Ingenium 8.98, 28 December 2026) ============
   The owner's words: "By the way, I also want you to remove the lighting effect that gets applied whenever I hover over the Concordia
   3D instrument on its header card." The light was a lilac glow (modules/r459.js, the sprite iil-glow iil-hover) laid over the part of
   the instrument the pointer rests on; the same sprite lit the parts of the instruments of Mentes, the Guide and Settings, and lilac
   shading under the pointer is what she has asked to be rid of everywhere. It is no longer shown on any of them, by Day or by Night.
   Each part still answers the pointer and a press as before (it turns, opens, clicks or flips), and the open room's mark on the band
   (iil-mark), which is not a light under the pointer, stays. */
html body .ihx-i3-stage .iil-glow.iil-hover{display:none !important}
</style>
