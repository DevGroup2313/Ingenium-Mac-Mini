<style id="r457-css">
/* ============ R457 · PAGES THAT OPEN AT ONCE (Ingenium 8.90, 26 December 2026) ============
   The owner's words (25 December 2026): "the visuals and transitions are a bit slow inside of the app even on the 64GD RAM, the apps
   are still lagging and take a while to go to a new page or paint a page, it feels really slow and glitchy, please fix that in
   Ingenium and Phaistos."
   Measured in the Mac's own web view on GitHub's Macs (rig/mac_speed, the speed probe; Apple silicon, the page opened by a press on its
   key, every page in turn, second visits): a press took 46 ms, the new page's first frame came at 64 ms and its second at 159 ms, and
   the page settled after 424 ms. Two kinds of drawing took most of that time:
   - every page came in with a fade (the base's fadeIn, made opacity only by r308): 0.25 s during which the whole page was painted
     again at every frame. Without it the page settled after 282 ms. Now a page is shown whole at once;
   - the Mac's own record of where the web view's time went (its `sample` tool) showed Safari's engine painting gradients as repeated
     tiles (GradientImage::drawPattern): a gradient behind an element with a border is sized to the inside of the border and then
     repeated under the border itself, so the engine makes a small picture of it and tiles it, again at every paint. Drawn over the
     whole box (background-origin: border-box) a gradient is painted once, as itself. Checked on every page of Ingenium and of
     Phaistos, by Day and by Night, photographed with and without this rule: nothing changes but a single pixel's shift on a few
     framed keys. */
.section.active{animation:none!important}
*,*::before,*::after{background-origin:border-box!important}
</style>
