<style id="r446-css">
/* ============ R446 · THE CONVERSATION LISTS RISE UNDER THE POINTER (Ingenium 8.52, 15 December 2026) ============
   Her words (14 December 2026): "The conversations list on the Chat page and the Coding chat pages are just flat and completely lacking.
   They are missing the raised popped out 3D look and animation upon hover and need to be redesigned, this request is for Ingenium and
   Phaistos". Then (15 December 2026): "I want the entire Code page session panel for both app to have the raised upon hover effect. I
   really hate seeing everything be flat and motionless. Everything is just flat and not clickable or animated. I hate that. This is the
   opposite of my standards." The look is the one shown in the live preview (conversation lists, "New" with the open conversation
   "Raised", its first choice).
   Found: each conversation (Chat), each session and each file (Code) took only a flat purple tint under the pointer
   (.cc-row:hover and .cc-file:hover{background:rgba(var(--fam-rgb),.075)}), the open conversation the same flat tint, and the "more"
   key in a row (⋯) another flat tint (.cc-more:hover, .1).
   Now, in both apps, on both pages: calm at rest, as before; under the pointer (and the keyboard) each row pops out with the chat box
   panels' own lift and lip (r442), on a face of light lavender (Phaistos: its palette's own pastel); by night the night's raised face;
   pressed, it sinks. The open conversation keeps that raised face at rest. The ⋯ key rises as a small raised key of its own under the
   pointer, and seats when pressed. On the raised face the small words (the date, the ⋯ key, a file's size) take the deeper ink the open
   conversation's date already uses, so every word reads at 4.5 to 1 or more, by day and by night. Minimal motion and reduced motion keep
   everything still. By day the rules are written in the page's own colours, so Sky and Blush each take their own in Phaistos; by night
   Phaistos's builder turns the night's colours into its navy for Sky and its dark wine red for Blush. */
html body #ccSide .cc-row,html body #ccSide .cc-file{
  transition:transform .22s cubic-bezier(.34,1.45,.64,1),box-shadow .22s ease,background .18s ease,color .14s ease}
html body #ccSide .cc-row:hover,html body #ccSide .cc-row:focus-within,html body #ccSide .cc-file:hover,html body #ccSide .cc-file:focus-visible{
  background:linear-gradient(180deg,var(--accent-softer),var(--accent-soft)),linear-gradient(180deg,var(--card-hi),var(--card-lo));
  border-color:transparent;transform:translateY(-2px);
  box-shadow:inset 0 -1.5px 0 rgba(var(--fam-rgb),.12),0 2px 0 rgba(var(--fam-rgb),.20),0 5px 9px rgba(var(--fam-rgb),.14)}
html body[data-theme="night"] #ccSide .cc-row:hover,html body[data-theme="night"] #ccSide .cc-row:focus-within,
html body[data-theme="night"] #ccSide .cc-file:hover,html body[data-theme="night"] #ccSide .cc-file:focus-visible{
  background:linear-gradient(180deg,#3f3557,#322a47);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.10),inset 0 -1.5px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.5),0 5px 9px rgba(0,0,0,.36)}
/* the open conversation keeps the same raised face at rest */
html body #ccSide .cc-row.on{
  background:linear-gradient(180deg,var(--accent-softer),var(--accent-soft)),linear-gradient(180deg,var(--card-hi),var(--card-lo));
  box-shadow:inset 0 -1.5px 0 rgba(var(--fam-rgb),.12),0 2px 0 rgba(var(--fam-rgb),.20),0 5px 9px rgba(var(--fam-rgb),.14)}
html body[data-theme="night"] #ccSide .cc-row.on{
  background:linear-gradient(180deg,#3f3557,#322a47);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.10),inset 0 -1.5px 0 rgba(0,0,0,.45),0 2px 0 rgba(0,0,0,.5),0 5px 9px rgba(0,0,0,.36)}
/* pressed, it sinks */
html body #ccSide .cc-row:active,html body #ccSide .cc-file:active{transform:translateY(1px);transition-duration:.08s;box-shadow:0 1px 0 rgba(var(--fam-rgb),.2)}
html body[data-theme="night"] #ccSide .cc-row:active,html body[data-theme="night"] #ccSide .cc-file:active{box-shadow:0 1px 0 rgba(0,0,0,.5)}
/* on the raised face the small words take the deeper ink */
html body #ccSide .cc-row:hover :is(.r3-when,.cc-more),html body #ccSide .cc-row:focus-within :is(.r3-when,.cc-more),
html body #ccSide .cc-file:hover .cc-fs,html body #ccSide .cc-file:focus-visible .cc-fs{color:var(--ink-2)}
html body #ccSide .cc-row.on .cc-more{color:var(--ink-2)}
/* the ⋯ key: a small raised key of its own under the pointer, by day on the card's own face (r371's raised key) */
html body #ccSide .cc-row .cc-more{border:.5px solid transparent;
  transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease,color .2s ease,opacity .15s ease}
html body #ccSide .cc-row .cc-more:hover{transform:translateY(-2px);color:var(--ink-1,#221a2e);border-color:var(--hairline,rgba(34,26,46,.12));
  background:linear-gradient(180deg,var(--card-hi,#fff),var(--card-lo,#f6f3fa));
  box-shadow:var(--pop-hi,0 0 0 .5px rgba(40,22,68,.16),0 2px 0 rgba(40,22,68,.12),0 8px 16px rgba(40,22,68,.14))}
html body #ccSide .cc-row .cc-more:active{transform:translateY(1px);transition-duration:.06s;
  box-shadow:var(--seat,inset 0 2px 5px rgba(40,22,68,.22),0 1px 1px rgba(40,22,68,.18))}
/* by night: a lighter face over the row's own, with the night's shadows, so it stands up from the raised row */
html body[data-theme="night"] #ccSide .cc-row .cc-more:hover{color:#f3eefb;border-color:rgba(205,184,240,.18);
  background:linear-gradient(180deg,rgba(255,255,255,.13),rgba(255,255,255,.05));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.12),inset 0 -1.5px 0 rgba(0,0,0,.4),0 2px 0 rgba(0,0,0,.6),0 5px 8px rgba(0,0,0,.4)}
html body[data-theme="night"] #ccSide .cc-row .cc-more:active{box-shadow:inset 0 2px 5px rgba(0,0,0,.55),0 1px 1px rgba(0,0,0,.40)}
/* under Minimal motion, and when the device asks for less motion, nothing moves */
body[data-motion="minimal"] #ccSide .cc-row,body[data-motion="minimal"] #ccSide .cc-file,body[data-motion="minimal"] #ccSide .cc-row .cc-more{transition:none!important;transform:none!important}
@media (prefers-reduced-motion:reduce){#ccSide .cc-row,#ccSide .cc-file,#ccSide .cc-row .cc-more{transition:none!important;transform:none!important}}
</style>
