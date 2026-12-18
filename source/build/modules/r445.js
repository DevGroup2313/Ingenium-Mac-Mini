<style id="r445-css">
/* ============ R445 · THE KEYS AT THE HEAD OF THE CONVERSATION LISTS, RAISED (Ingenium 8.52, 15 December 2026) ============
   Her words (15 December 2026): "I hate how long and wide the "New chat" buttons are, this also violates my rules. Fix this now." Then:
   "I don't like that the "New chat" button is flat on Ingenium, please change it." Then: "The New chat button on Ingenium should not be
   plain, it should be purple or something to add some colour and warmth to the page, its all too plain. I also want the little arrow near
   the new chat button on Ingenium to also get the popped out 3D raised upon hover look instead of this crappy light purple shading that I
   KEEP TELLING YOU THAT I HATE." Then: "I want the same raised upon hover effect to be applied to the arrow key on the Phaistos app as
   well." Then: "I want the same changes made to the "New session" button, arrow key and app drop down toggle on the Coding chat panels
   for both apps. You should've never have left them blank. I want the 3D popped out raised upon hover effect applied evenly across them
   all." Her standing rules: no long wide buttons; nothing flat; keys raised with the signature lift; no purple shading on hover; a Day
   look and a Night look of its own for every part.
   Found: the New chat key at the head of the conversation list (it reads New session on the Code page: the same key) was made to stretch
   across the whole row by the base page (.cc-side-top{display:flex} with .cc-new{flex:1}), and it lay flat: a plain face, a hairline rim,
   no shadow, and a flat purple tint under the pointer. The arrow beside it (.cc-hide, the key that hides the list) and the ＋ beside
   Files on the Code page (.cc-files-h .cc-mini, it adds files) took the same flat tint under the pointer (rgba(var(--fam-rgb),.07) and
   .08). The Code page's app chooser (.cc-proj: the app's name and ▾) stretched across the list, lay flat, and only took a purple rim
   under the pointer.
   Now, in both apps and on both pages:
   - the New chat key (New session) is as wide as its words. In Ingenium it wears the app's own purple key, line for line (the base
     page's .btn.primary, the key that starts things across the app): by day a violet face with white words and a deep violet lip, by
     night its brighter violet over the night's black shadows; under the pointer a lift with a spring and a deeper shadow; pressed, a
     seat. In Phaistos it keeps its own, the Send key's gold (phaistos/design.css, 3.45): Phaistos's first line sets html[data-phx-pal] in
     every look, so html:not([data-phx-pal]) is Ingenium alone and the purple is Ingenium's only;
   - the app chooser is as wide as its words (a long name still ends in an ellipsis). Her words: "I want the "garden planner" toggle to
     be flat at rest and only be raised 3D upon hover the same way as the arrow." So at rest it keeps its own flat face and fine rim, and
     under the pointer it rises exactly as the arrow does; pressed, a seat; no purple rim;
   - the arrow and the ＋ stay quiet at rest and, under the pointer, rise as raised keys on the card's own face, and seat when pressed;
     no shading at all.
   By day the rules are written in the page's own colours (its card, rim, raised shadow and seat), so Sky and Blush each take their own
   in Phaistos; by night Phaistos's builder turns the night's colours into its navy for Sky and its dark wine red for Blush, as it does
   for r371's keys. Minimal motion and reduced motion keep every one of them still. */
/* both apps: the New chat key as wide as its words, at the left; the arrow keeps the right of the row */
html body #ccSide .cc-side-top .cc-new{flex:0 0 auto;width:auto;max-width:100%;margin-right:auto;white-space:nowrap;
  transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease,color .2s ease}
html body #ccSide .cc-side-top .cc-new:focus-visible{outline:2.5px solid var(--accent,#6a3fb5);outline-offset:2px}
/* Ingenium, by day: the app's own purple key (.btn.primary) */
html:not([data-phx-pal]) body #ccSide .cc-side-top .cc-new{border:1px solid #4b2a86;color:#fff;text-shadow:0 1px 1px rgba(30,10,60,.35);
  background:linear-gradient(180deg,#7348be 0%,#5d37a1 100%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 2px 0 #3a2070,0 4px 6px rgba(var(--fam-rgb,40,22,68),.24),0 9px 16px rgba(var(--fam-rgb,40,22,68),.16)}
html:not([data-phx-pal]) body #ccSide .cc-side-top .cc-new:hover{transform:translateY(-2px);color:#fff;
  background:linear-gradient(180deg,#7348be 0%,#5d37a1 100%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 3px 0 #3a2070,0 6px 9px rgba(var(--fam-rgb,40,22,68),.26),0 13px 22px rgba(var(--fam-rgb,40,22,68),.18)}
html:not([data-phx-pal]) body #ccSide .cc-side-top .cc-new:active{transform:translateY(1px);transition-duration:.06s;
  box-shadow:inset 0 2px 6px rgba(20,8,40,.45),0 1px 1px rgba(var(--fam-rgb,40,22,68),.2)}
/* Ingenium, by night: the same key's own night look */
html:not([data-phx-pal]) body[data-theme="night"] #ccSide .cc-side-top .cc-new{border-color:#2c1956;color:#fff;
  background:linear-gradient(180deg,#7a56c8 0%,#5b3aa1 100%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 2px 0 #170b30,0 4px 6px rgba(0,0,0,.50),0 9px 16px rgba(0,0,0,.36)}
html:not([data-phx-pal]) body[data-theme="night"] #ccSide .cc-side-top .cc-new:hover{color:#fff;
  background:linear-gradient(180deg,#7a56c8 0%,#5b3aa1 100%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 3px 0 #170b30,0 6px 9px rgba(0,0,0,.52),0 13px 22px rgba(0,0,0,.40)}
html:not([data-phx-pal]) body[data-theme="night"] #ccSide .cc-side-top .cc-new:active{
  box-shadow:inset 0 2px 5px rgba(0,0,0,.55),0 1px 1px rgba(0,0,0,.40)}
/* both apps, the Code page: the app chooser as wide as its words, flat at rest (its own face and fine rim, as before), and raised
   under the pointer exactly as the arrow is (below) */
html body #ccSide .cc-proj{width:fit-content;max-width:100%;box-shadow:none;
  transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease,color .2s ease,border-color .2s ease}
/* both apps: the arrow that hides the list and the ＋ beside Files, quiet at rest, and the app chooser, flat at rest: each raised under
   the pointer (r371's raised key), by day */
html body #ccSide .cc-side-top .cc-hide,html body #ccSide .cc-files-h .cc-mini{border:.5px solid transparent;
  transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease,color .2s ease,border-color .2s ease}
html body #ccSide .cc-side-top .cc-hide:hover,html body #ccSide .cc-files-h .cc-mini:hover,html body #ccSide .cc-proj:hover{transform:translateY(-2px);color:var(--ink-1,#221a2e);
  border-color:var(--hairline,rgba(34,26,46,.12));background:linear-gradient(180deg,var(--card-hi,#fff),var(--card-lo,#f6f3fa));
  box-shadow:var(--pop-hi,0 0 0 .5px rgba(40,22,68,.16),0 2px 0 rgba(40,22,68,.12),0 8px 16px rgba(40,22,68,.14))}
html body #ccSide .cc-side-top .cc-hide:active,html body #ccSide .cc-files-h .cc-mini:active,html body #ccSide .cc-proj:active{transform:translateY(1px);transition-duration:.06s;
  box-shadow:var(--seat,inset 0 2px 5px rgba(40,22,68,.22),0 1px 1px rgba(40,22,68,.18))}
html body #ccSide .cc-side-top .cc-hide:focus-visible,html body #ccSide .cc-files-h .cc-mini:focus-visible,html body #ccSide .cc-proj:focus-visible{outline:2.5px solid var(--accent,#6a3fb5);outline-offset:2px}
/* by night: the night card's raised face and the night's own shadows */
html body[data-theme="night"] #ccSide .cc-side-top .cc-hide:hover,html body[data-theme="night"] #ccSide .cc-files-h .cc-mini:hover,
html body[data-theme="night"] #ccSide .cc-proj:hover{color:#f3eefb;
  border-color:rgba(205,184,240,.14);background:linear-gradient(180deg,#2e2540,#282037);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.1),inset 0 -2px 0 rgba(0,0,0,.4),0 3px 0 rgba(0,0,0,.7),0 7px 10px rgba(0,0,0,.5)}
html body[data-theme="night"] #ccSide .cc-side-top .cc-hide:active,html body[data-theme="night"] #ccSide .cc-files-h .cc-mini:active,
html body[data-theme="night"] #ccSide .cc-proj:active{
  box-shadow:inset 0 2px 5px rgba(0,0,0,.55),0 1px 1px rgba(0,0,0,.40)}
body[data-motion="minimal"] #ccSide .cc-side-top .cc-new,body[data-motion="minimal"] #ccSide .cc-side-top .cc-hide,
body[data-motion="minimal"] #ccSide .cc-proj,body[data-motion="minimal"] #ccSide .cc-files-h .cc-mini{transition:none;transform:none!important}
@media (prefers-reduced-motion:reduce){#ccSide .cc-side-top .cc-new,#ccSide .cc-side-top .cc-hide,#ccSide .cc-proj,#ccSide .cc-files-h .cc-mini{transition:none;transform:none!important}}
</style>
