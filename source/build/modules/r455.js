<style id="r455-css">
/* ============ R455 · THE SIGNATURE LIFT BY NIGHT, AND ON THE LAST FLAT CHIPS (Ingenium 8.89, 25 December 2026) ============
   The owner's words (25 November 2026, sent again on 25 December): "I want you to give the little light purple flat card that says
   the models names on the top of their cards with the little purple dot the signature lift 3D design and animation that the sticky
   notes and the Live Preview panel has, I don't want it to just be motionless and flat ... It should be set as a rule for my
   preference for that style on my display for all of my apps, not just Ingenium." And the standing rule of 8 December: every part
   has its own Day look and its own Night look.
   7.86 (r385) raised those chips by Day and by Night at rest. Measured on 8.88's page on 25 December, by Night:
   - the keys of the top bar (where you are, the engine, the model and the others, .cl-key) and the hide key lifted under the
     pointer with the Day shadow, a violet shade of 7 to 14 per cent that does not show on the dark bar: the key jumped, with no
     shadow under it, and looked flat;
   - the keys over the chat (the model chosen, Controls and the others, .chat-top-key) wore the Day bevel by Night, a white line of
     55 per cent along their top edge, and lifted with the Day shadow;
   - r385's chips lifted and sank with the Day shadow by Night.
   Now each has a Night shadow of its own, in the depth the Night keys at rest already have (r301), so the lift reads by Night as it
   does by Day. And the two flat chips with a dot that had no lift (Custodia's count of its keys, .cu-chip; the lavender chips of
   r331) stand raised on an edge, lift under the pointer and settle back, by Day and by Night.
   Phaistos sets its own key shadows by Night (design.css, with !important), and those still win there: its look is unchanged. */

/* 1. the top bar's keys by Night: lifting and pressing with a Night shadow */
body[data-theme="night"] button.cl-key:hover,body[data-theme="night"] .cl-key[role="button"]:hover{
  box-shadow:inset 0 1px 0 rgba(255,255,255,.09),inset 0 -1.5px 0 rgba(0,0,0,.4),0 2px 0 rgba(0,0,0,.55),0 6px 8px rgba(0,0,0,.45),0 11px 16px rgba(0,0,0,.32)}
body[data-theme="night"] button.cl-key:active,body[data-theme="night"] .cl-key[role="button"]:active{box-shadow:inset 0 2px 6px rgba(0,0,0,.6)}
body[data-theme="night"] #topTools #topChevron:hover{
  box-shadow:inset 0 1px 0 rgba(255,255,255,.09),inset 0 -1.5px 0 rgba(0,0,0,.4),0 2px 0 rgba(0,0,0,.55),0 6px 8px rgba(0,0,0,.45),0 11px 16px rgba(0,0,0,.32)}
body[data-theme="night"] #topTools #topChevron:active{box-shadow:inset 0 2px 6px rgba(0,0,0,.6)}

/* 2. the keys over the chat by Night: no Day bevel; a Night edge at rest, a Night shadow when lifted and pressed */
body[data-theme="night"] .chat-top-key{box-shadow:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -1.5px 0 rgba(0,0,0,.4),0 1px 0 rgba(0,0,0,.5),0 3px 6px rgba(0,0,0,.38)}
body[data-theme="night"] .chat-top-key:hover{box-shadow:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(0,0,0,.4),0 2px 0 rgba(0,0,0,.55),0 6px 8px rgba(0,0,0,.42),0 11px 16px rgba(0,0,0,.3)}
body[data-theme="night"] .chat-top-key:active{box-shadow:inset 0 2px 6px rgba(0,0,0,.6)}

/* 3. r385's chips by Night, lifted and pressed */
body[data-theme="night"] #fmCard .fm-chip:hover,body[data-theme="night"] #lineupGrid .lu-cd-wait:hover,body[data-theme="night"] .vd-chip:hover,body[data-theme="night"] .ep-chip:hover{
  box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 4px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.42)}
body[data-theme="night"] #fmCard .fm-chip:active,body[data-theme="night"] #lineupGrid .lu-cd-wait:active,body[data-theme="night"] .vd-chip:active,body[data-theme="night"] .ep-chip:active{
  box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 1px 0 rgba(0,0,0,.5),0 2px 4px rgba(0,0,0,.35)}

/* 4. the last flat chips with a dot, raised: Custodia's count of its keys and r331's lavender chips */
#cuHead .cu-chip,.r331-chip{transform:translateY(0);transition:transform .2s cubic-bezier(.2,.9,.3,1.3),box-shadow .2s}
#cuHead .cu-chip{box-shadow:inset 0 0 0 1px rgba(106,63,181,.12),inset 0 1px 0 rgba(255,255,255,.7),0 2px 0 rgba(96,62,150,.18),0 5px 10px rgba(60,34,110,.1)}
#cuHead .cu-chip:hover{transform:translateY(-2px);box-shadow:inset 0 0 0 1px rgba(106,63,181,.14),inset 0 1px 0 rgba(255,255,255,.7),0 4px 0 rgba(96,62,150,.18),0 10px 18px rgba(60,34,110,.14)}
#cuHead .cu-chip.warn{box-shadow:inset 0 0 0 1px rgba(160,96,28,.16),inset 0 1px 0 rgba(255,255,255,.7),0 2px 0 rgba(150,96,40,.18),0 5px 10px rgba(110,70,20,.1)}
#cuHead .cu-chip.warn:hover{box-shadow:inset 0 0 0 1px rgba(160,96,28,.18),inset 0 1px 0 rgba(255,255,255,.7),0 4px 0 rgba(150,96,40,.18),0 10px 18px rgba(110,70,20,.14)}
.r331-chip{box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 0 rgba(96,62,150,.18),0 5px 10px rgba(60,34,110,.1)}
.r331-chip:hover{transform:translateY(-2px);box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 4px 0 rgba(96,62,150,.18),0 10px 18px rgba(60,34,110,.14)}
.r331-chip.ok{box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 0 rgba(40,110,80,.18),0 5px 10px rgba(20,80,55,.1)}
.r331-chip.ok:hover{box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 4px 0 rgba(40,110,80,.18),0 10px 18px rgba(20,80,55,.14)}
body[data-theme="night"] #cuHead .cu-chip{box-shadow:inset 0 0 0 1px rgba(183,156,230,.16),inset 0 1px 0 rgba(255,255,255,.07),0 2px 0 rgba(0,0,0,.5),0 5px 10px rgba(0,0,0,.35)}
body[data-theme="night"] #cuHead .cu-chip:hover{box-shadow:inset 0 0 0 1px rgba(183,156,230,.2),inset 0 1px 0 rgba(255,255,255,.08),0 4px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.42)}
body[data-theme="night"] #cuHead .cu-chip.warn{box-shadow:inset 0 0 0 1px rgba(232,176,96,.2),inset 0 1px 0 rgba(255,255,255,.07),0 2px 0 rgba(0,0,0,.5),0 5px 10px rgba(0,0,0,.35)}
body[data-theme="night"] #cuHead .cu-chip.warn:hover{box-shadow:inset 0 0 0 1px rgba(232,176,96,.24),inset 0 1px 0 rgba(255,255,255,.08),0 4px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.42)}
body[data-theme="night"] .r331-chip,body[data-theme="night"] .r331-chip.ok{box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 2px 0 rgba(0,0,0,.5),0 5px 10px rgba(0,0,0,.35)}
body[data-theme="night"] .r331-chip:hover,body[data-theme="night"] .r331-chip.ok:hover{box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 4px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.42)}

/* Minimal motion and the system's reduced motion: the chips change their shadow, without moving */
body[data-motion="minimal"] #cuHead .cu-chip,body[data-motion="minimal"] .r331-chip{transition:none}
body[data-motion="minimal"] #cuHead .cu-chip:hover,body[data-motion="minimal"] .r331-chip:hover{transform:none}
@media (prefers-reduced-motion:reduce){#cuHead .cu-chip,.r331-chip{transition:none}#cuHead .cu-chip:hover,.r331-chip:hover{transform:none}}
</style>
