<style id="r445-css">
/* ============ R445 · THE NEW CHAT KEY, SIZED TO ITS WORDS AND RAISED (Ingenium 8.52, 15 December 2026) ============
   Her words (15 December 2026): "I hate how long and wide the "New chat" buttons are, this also violates my rules. Fix this now." Then:
   "I don't like that the "New chat" button is flat on Ingenium, please change it." Her standing rules: no long wide buttons; nothing
   flat; keys raised with the signature lift; no purple shading on hover.
   Found: the New chat key at the head of the conversation list (the same key reads New session on the Code page) was made to stretch
   across the whole row by the base page (.cc-side-top{display:flex} with .cc-new{flex:1}), and it lay flat: a plain face, a hairline
   rim, no shadow, and a flat purple tint under the pointer.
   Now it is as wide as its words, and it takes the very look of the two keys at the foot of the same list (r371, "Bring chats from
   another assistant" and "Paste a conversation"): at rest the app's raised shadow on the card's own face, under the pointer a lift with
   a spring and a deeper shadow, pressed a small sink; no purple shading. By night the night card's colours and the night's own raised
   shadow. Minimal motion and reduced motion keep it still. The key that hides the list keeps its place at the right of the row. */
html body #ccSide .cc-side-top .cc-new{flex:0 0 auto;width:auto;max-width:100%;margin-right:auto;white-space:nowrap;
  border:.5px solid var(--hairline,rgba(34,26,46,.12));
  background:linear-gradient(180deg,var(--card-hi,#fff),var(--card-lo,#f6f3fa));color:var(--ink-1,#221a2e);
  box-shadow:var(--pop,0 0 0 .5px rgba(40,22,68,.14),0 1px 0 rgba(40,22,68,.12),0 3px 8px rgba(40,22,68,.10));
  transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease,color .2s ease}
html body #ccSide .cc-side-top .cc-new:hover{transform:translateY(-2px);color:var(--ink-1,#221a2e);
  background:linear-gradient(180deg,var(--card-hi,#fff),var(--card-lo,#f6f3fa));
  box-shadow:var(--pop-hi,0 0 0 .5px rgba(40,22,68,.16),0 2px 0 rgba(40,22,68,.12),0 8px 16px rgba(40,22,68,.14))}
html body #ccSide .cc-side-top .cc-new:active{transform:translateY(1px) scale(.98);transition-duration:.06s}
html body #ccSide .cc-side-top .cc-new:focus-visible{outline:2.5px solid var(--accent,#6a3fb5);outline-offset:2px}
html body[data-theme="night"] #ccSide .cc-side-top .cc-new{
  background:linear-gradient(180deg,#2a2239,#251e33);color:var(--ink-1,#f3eefb);border-color:rgba(205,184,240,.14);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -2px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.75),0 4px 5px rgba(0,0,0,.5)}
html body[data-theme="night"] #ccSide .cc-side-top .cc-new:hover{color:#f3eefb;
  background:linear-gradient(180deg,#2e2540,#282037);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.1),inset 0 -2px 0 rgba(0,0,0,.4),0 3px 0 rgba(0,0,0,.7),0 7px 10px rgba(0,0,0,.5)}
body[data-motion="minimal"] #ccSide .cc-side-top .cc-new{transition:none;transform:none!important}
@media (prefers-reduced-motion:reduce){#ccSide .cc-side-top .cc-new{transition:none;transform:none!important}}
</style>
