<style id="r469-css">

/* The paid pages: the look approved on 29 December 2026, here in Ingenium's own tokens (set after these rules, below). Each look has its own shades: the
   palette's chosen pastel by Day (her choice of 8 December: never gold by Day), the deep chosen key with gold letters by Night; the
   seated wells; nothing glows at rest; raised under the pointer, seated when pressed. */
.pt-root{--pt-ink:var(--ink-1);--pt-ink2:var(--ink-2);--pt-ink3:var(--ink-3);--pt-acc:var(--px-acc);--pt-sans:var(--sans,-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif);
  --pt-sel:linear-gradient(180deg,#f2f8fe 0%,#d4e7f9 48%,#b9d6f2 100%);--pt-sel-edge:#93bde5;--pt-sel-ink:#12385c;--pt-sel-drop:#94bce3;--pt-sel-cast:30,70,110;--pt-sel-hi:rgba(255,255,255,.8);
  --pt-well:linear-gradient(180deg,#edf4fb,#e5eff9);--pt-well-edge:inset 0 1px 3px rgba(31,59,87,.13),inset 0 0 0 1px rgba(110,160,210,.26);
  --pt-rule:rgba(110,160,210,.22);--pt-chip:linear-gradient(180deg,#f4f9fe,#e3eefa);--pt-chip-ink:#2a5f8d;--pt-chip-edge:rgba(110,160,210,.34);--pt-hush:#5f6873;
  --pt-bad:linear-gradient(180deg,#fdf3f1,#f9e6e2);--pt-bad-edge:#e2b3aa;--pt-bad-ink:#7a2a1e}

html body[data-theme="night"] .pt-root{--pt-sel:linear-gradient(180deg,#183e84 0%,#102f68 48%,#092252 100%);--pt-sel-edge:rgba(150,190,240,.28);--pt-sel-ink:var(--px-key-gold);--pt-sel-drop:#05132e;--pt-sel-cast:2,8,18;--pt-sel-hi:rgba(255,255,255,.1);
  --pt-well:linear-gradient(180deg,#081a38,#0b2046);--pt-well-edge:inset 0 2px 5px rgba(1,5,11,.55),inset 0 0 0 1px rgba(156,195,230,.16);
  --pt-rule:rgba(156,195,230,.14);--pt-chip:linear-gradient(180deg,#183563,#122a52);--pt-chip-ink:var(--ing-n-hi);--pt-chip-edge:rgba(156,195,230,.22);--pt-hush:#a9b9cf;--pt-acc:var(--ing-n-hi);
  --pt-bad:linear-gradient(180deg,#3a1414,#2c0e10);--pt-bad-edge:rgba(240,150,140,.3);--pt-bad-ink:#f3c3bb}

.pt-root{color:var(--pt-ink);font-family:var(--pt-sans)}
/* a closed page: its title stays, the rest of the page rests until it is opened */
.ing-pg-locked > :not(.pt-lockw):not(.page-title){display:none !important}
.pt-plaque{position:relative;box-sizing:border-box;max-width:1000px;margin:18px auto 30px;padding:34px 36px 26px;border-radius:26px;background:var(--px-porc);
  box-shadow:var(--px-porc-ring),var(--px-porc-lift);animation:ptRise .5s cubic-bezier(.2,.8,.2,1) backwards}
.pt-center{text-align:center}
@keyframes ptRise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.pt-disc{display:inline-grid;place-items:center;flex:0 0 auto;width:42px;height:42px;border-radius:50%;background:var(--px-disc-face);color:var(--px-disc-ink);
  box-shadow:inset 0 1px 1px rgba(255,255,255,.7),inset 0 -2px 4px rgba(31,59,87,.12),var(--px-disc-rim),var(--px-disc-drop);transition:transform .3s cubic-bezier(.34,1.56,.64,1)}
html body[data-theme="night"] .pt-disc{box-shadow:inset 0 1px 1px rgba(255,255,255,.12),inset 0 -2px 4px rgba(0,0,0,.3),var(--px-disc-rim),var(--px-disc-drop)}
.pt-disc svg{width:21px;height:21px}
.pt-disc.pt-lg{width:74px;height:74px}.pt-disc.pt-lg svg{width:34px;height:34px}
.pt-disc.pt-sm{width:34px;height:34px}.pt-disc.pt-sm svg{width:17px;height:17px}
.pt-eyebrow{margin:16px 0 4px;font:650 11.5px/1.3 var(--pt-sans);letter-spacing:.14em;text-transform:uppercase;color:var(--pt-acc)}
.pt-title{margin:0 0 8px;font:600 40px/1.06 var(--px-serif);letter-spacing:.004em;color:var(--pt-ink)}
.pt-lede{max-width:560px;margin:0 auto 18px;font:italic 500 17px/1.45 var(--px-serif);color:var(--pt-ink2)}
.pt-note{margin:2px 0 12px;font:500 13.5px/1.5 var(--pt-sans);color:var(--pt-ink2)}
/* once to keep or each month: the app's own segmented keys (.seg and .seg-btn) in a seated well */
.pt-switch{display:inline-flex;gap:4px;padding:4px;border-radius:14px;background:var(--pt-well);box-shadow:var(--pt-well-edge)}
.pt-switch .seg-btn{min-width:150px;padding:9px 18px;border-radius:11px;font:600 14px/1.2 var(--pt-sans)}
/* the plans: raised porcelain tiles, calm at rest, lifting under the pointer, seating when pressed; the chosen one raised in the
   palette's pastel by Day and the deep key with gold letters by Night, its tick on a small medallion */
.pt-plans{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:26px 0 22px}
.pt-plans.pt-n2{grid-template-columns:repeat(2,minmax(0,300px));justify-content:center}
.pt-plan{position:relative;display:flex;flex-direction:column;align-items:center;gap:5px;min-width:0;padding:24px 16px 18px;border:1px solid var(--px-tile-edge);border-radius:20px;
  background:var(--px-tile);box-shadow:var(--px-tile-pop);color:var(--pt-ink);cursor:pointer;font:inherit;text-align:center;-webkit-tap-highlight-color:transparent;
  transition:transform .3s cubic-bezier(.34,1.45,.64,1),box-shadow .25s ease,background .2s ease}
.pt-plan:hover{transform:translateY(-3px);box-shadow:var(--px-tile-hi)}
.pt-plan:hover .pt-disc{transform:translateY(-1px) scale(1.05)}
.pt-plan:active{transform:translateY(1px);transition-duration:.08s}
.pt-plan:focus-visible,.pt-row:focus-visible,.pt-opt:focus-visible{outline:2px solid var(--pt-acc);outline-offset:3px}
.pt-plan.pt-on{background:var(--pt-sel);border-color:var(--pt-sel-edge);color:var(--pt-sel-ink);transform:translateY(-4px);
  box-shadow:inset 0 1px 0 var(--pt-sel-hi),inset 0 -1.5px 0 rgba(var(--pt-sel-cast),.14),0 3px 0 var(--pt-sel-drop),0 12px 22px rgba(var(--pt-sel-cast),.17),0 24px 40px rgba(var(--pt-sel-cast),.10)}
html body[data-theme="night"] .pt-plan.pt-on{box-shadow:inset 0 1px 0 var(--pt-sel-hi),inset 0 -1.5px 0 rgba(0,0,0,.25),0 3px 0 var(--pt-sel-drop),0 12px 22px rgba(2,8,18,.5),0 24px 40px rgba(2,8,18,.34)}
.pt-cluster{display:flex;align-items:center;justify-content:center;height:50px;margin-bottom:6px}
.pt-cluster .pt-disc+.pt-disc{margin-left:-9px}
.pt-name{font:600 26px/1.1 var(--px-serif);letter-spacing:.006em}
.pt-sub{min-height:36px;font:500 13px/1.38 var(--pt-sans);color:var(--pt-ink2)}
.pt-price{margin-top:6px;font:600 36px/1 var(--px-serif);letter-spacing:.004em;font-variant-numeric:lining-nums}
.pt-per{font:550 12px/1.35 var(--pt-sans);color:var(--pt-hush)}
.pt-on .pt-sub,.pt-on .pt-per{color:inherit;opacity:.86}
.pt-tick{position:absolute;top:11px;right:11px;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;opacity:0;transform:scale(.6);
  background:var(--px-disc-face);color:var(--pt-sel-ink);box-shadow:var(--px-disc-rim),0 2px 0 rgba(var(--pt-sel-cast),.25);transition:opacity .2s ease,transform .32s cubic-bezier(.34,1.5,.64,1)}
.pt-tick svg{width:13px;height:13px}
.pt-on .pt-tick{opacity:1;transform:none}
.pt-tag{position:absolute;top:-12px;left:50%;transform:translateX(-50%);white-space:nowrap;padding:3px 12px;border-radius:999px;font:700 10.5px/1.5 var(--pt-sans);letter-spacing:.09em;text-transform:uppercase;
  background:var(--pt-sel);color:var(--pt-sel-ink);border:1px solid var(--pt-sel-edge);box-shadow:inset 0 1px 0 var(--pt-sel-hi),0 2px 0 var(--pt-sel-drop)}
html body[data-theme="night"] .pt-tag{background:var(--px-gold);color:var(--px-gold-ink);border-color:var(--px-gold-edge);box-shadow:var(--px-gold-pop)}
.pt-keys{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;align-items:center}
.pt-keys .btn{display:inline-flex;align-items:center;gap:8px;padding:11px 20px;border-radius:13px;font:650 14.5px/1.2 var(--pt-sans)}
.pt-keys .btn svg{width:17px;height:17px}
.pt-keys .btn.primary{padding:12px 26px;font-size:15px}
.pt-keys.pt-after{margin-top:16px}
.pt-keys.pt-quiet{margin-top:14px;padding-top:12px;border-top:1px solid var(--pt-rule)}
.pt-keys.pt-quiet .btn{padding:8px 14px;font-size:13px}
.pt-foot{max-width:620px;margin:16px auto 0;padding-top:14px;border-top:1px solid var(--pt-rule);font:500 12.5px/1.5 var(--pt-sans);color:var(--pt-hush)}
/* the ways to pay: raised rows, each with its medallion, its words and a chevron; only the ways the owner switched on are shown */
.pt-sheet{max-width:560px;margin:0 auto;text-align:left}
.pt-sheet .pt-title{font-size:30px;text-align:center}
.pt-sheet .pt-lede{text-align:center;font-size:15.5px;margin-bottom:16px}
.pt-sheet > .pt-keys{margin-top:14px}
.pt-row{display:flex;align-items:center;gap:14px;width:100%;box-sizing:border-box;margin:0 0 10px;padding:14px 16px;border:1px solid var(--px-tile-edge);border-radius:16px;background:var(--px-tile);
  box-shadow:var(--px-tile-pop);color:var(--pt-ink);font:inherit;text-align:left;cursor:pointer;transition:transform .28s cubic-bezier(.34,1.45,.64,1),box-shadow .25s ease}
.pt-row:hover{transform:translateY(-2px);box-shadow:var(--px-tile-hi)}.pt-row:active{transform:translateY(1px);transition-duration:.08s}
.pt-row-w{flex:1 1 auto;min-width:0}
.pt-row-t{display:block;font:650 15px/1.3 var(--pt-sans);color:var(--pt-ink)}
.pt-row-s{display:block;margin-top:2px;font:500 12.5px/1.4 var(--pt-sans);color:var(--pt-ink2)}
.pt-row>.pt-chev{flex:0 0 auto;width:18px;height:18px;color:var(--pt-acc)}
.pt-sum{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 16px;padding:12px 16px;border-radius:14px;background:var(--pt-well);box-shadow:var(--pt-well-edge);font:600 14px/1.35 var(--pt-sans)}
.pt-sum b{font:600 22px/1 var(--px-serif);font-variant-numeric:lining-nums}
/* a key: the well it is dropped into, then what it opens, or why it does not */
.pt-drop{display:flex;flex-direction:column;align-items:center;gap:8px;margin:4px 0 16px;padding:24px 18px 20px;border-radius:18px;background:var(--pt-well);box-shadow:var(--pt-well-edge);text-align:center;
  transition:box-shadow .2s ease,transform .2s ease}
.pt-drop.pt-over{transform:scale(1.01);box-shadow:var(--pt-well-edge),0 0 0 2px var(--pt-sel-edge)}
.pt-drop .pt-row-t{font-size:15.5px}
.pt-drop .btn{margin-top:6px}
.pt-paste{display:block;width:100%;max-width:420px;min-width:0;margin-top:6px;resize:vertical;border:0;font:500 12.5px/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.pt-paste::placeholder{color:var(--pt-hush);font-family:var(--pt-sans)}
.pt-got{display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:16px;border:1px solid var(--pt-sel-edge);background:var(--pt-sel);color:var(--pt-sel-ink);
  box-shadow:inset 0 1px 0 var(--pt-sel-hi),0 3px 0 var(--pt-sel-drop),0 10px 18px rgba(var(--pt-sel-cast),.14)}
html body[data-theme="night"] .pt-got{box-shadow:inset 0 1px 0 var(--pt-sel-hi),0 3px 0 var(--pt-sel-drop),0 10px 18px rgba(2,8,18,.45)}
.pt-got .pt-row-t,.pt-got .pt-row-s{color:inherit}.pt-got .pt-row-s{opacity:.88}
.pt-pwrow{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:10px}
.pt-pwrow .pt-in{flex:1 1 200px;font:500 14px/1.2 var(--pt-sans);border:0;color:var(--pt-ink)}
.pt-got .pt-pwrow .btn.primary{padding:9px 16px}
.pt-bad{display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:16px;border:1px solid var(--pt-bad-edge);background:var(--pt-bad);color:var(--pt-bad-ink);animation:ptRise .35s ease backwards}
.pt-bad .pt-row-t{color:inherit;font-weight:600}
/* the keys on this device, and the keys the owner has made */
.pt-klist{display:flex;flex-direction:column;gap:8px;margin:4px 0 10px}
.pt-krow{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--px-tile-edge);border-radius:14px;background:var(--px-tile);box-shadow:var(--px-tile-pop)}
.pt-krow.pt-kdead{background:var(--pt-well);box-shadow:var(--pt-well-edge);border-color:transparent}
.pt-krow.pt-kdead .pt-disc{opacity:.72}
.pt-krow .btn{flex:0 0 auto;padding:7px 13px;font-size:13px}
/* Settings: Your pages, and the owner's own card */
.pt-set{max-width:none;margin:14px 0 18px;padding:24px 26px 20px;text-align:left}
.pt-head{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.pt-head .pt-title{margin:0;font-size:28px}
.pt-head .pt-hw{flex:1 1 auto;min-width:0}
.pt-head .pt-eyebrow{margin:0 0 3px}
.pt-chip{display:inline-flex;align-items:center;gap:5px;padding:3px 11px;border-radius:999px;background:var(--pt-chip);color:var(--pt-chip-ink);border:1px solid var(--pt-chip-edge);font:650 12px/1.5 var(--pt-sans);white-space:nowrap}
.pt-chip svg{width:12px;height:12px}
.pt-chip.pt-open{background:var(--pt-sel);color:var(--pt-sel-ink);border-color:var(--pt-sel-edge)}
.pt-grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:4px 0 16px}
.pt-pg{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:14px 14px 12px;border:1px solid var(--px-tile-edge);border-radius:16px;background:var(--px-tile);box-shadow:var(--px-tile-pop)}
.pt-pg .pt-name{font-size:21px}
.pt-pg.pt-shut{background:var(--pt-well);box-shadow:var(--pt-well-edge);border-color:transparent}
.pt-pg.pt-shut .pt-disc{opacity:.72}
.pt-set .pt-keys{justify-content:flex-start}
.pt-setsheet .pt-plaque{margin:14px 0 18px}
.pt-table{width:100%;border-collapse:separate;border-spacing:0 8px;margin:2px 0 6px;font:500 13.5px/1.4 var(--pt-sans)}
.pt-table th{padding:0 8px 2px;text-align:left;font:650 11.5px/1.3 var(--pt-sans);letter-spacing:.1em;text-transform:uppercase;color:var(--pt-acc)}
.pt-table td{padding:0 8px;vertical-align:middle;color:var(--pt-ink)}
.pt-table td:first-child{font-weight:650}
.pt-table td small{display:block;font-weight:500;color:var(--pt-ink2)}
.pt-in{display:inline-flex;align-items:center;gap:6px;padding:8px 12px;min-width:110px;box-sizing:border-box;border:0;border-radius:11px;background:var(--pt-well);box-shadow:var(--pt-well-edge);font:600 18px/1.2 var(--px-serif);font-variant-numeric:lining-nums tabular-nums;color:var(--pt-ink)}
.pt-in:focus-within,.pt-in:focus{outline:2px solid var(--pt-acc);outline-offset:2px}
.pt-in i{font-style:normal;font:600 13px/1 var(--pt-sans);color:var(--pt-hush)}
.pt-price-in input{width:84px;min-width:0;padding:0;border:0;background:transparent;color:inherit;font:inherit;outline:none;-moz-appearance:textfield}
.pt-price-in input::-webkit-outer-spin-button,.pt-price-in input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.pt-sw{display:flex;align-items:center;gap:14px;padding:12px 2px;border-top:1px solid var(--pt-rule)}
.pt-sw .pt-row-w{flex:1 1 auto}
.pt-sw input:disabled + .etrack{opacity:.55;cursor:not-allowed}
.pt-sub2{margin:16px 0 6px;font:650 11.5px/1.3 var(--pt-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--pt-acc)}
.pt-make{display:grid;grid-template-columns:auto 1fr;gap:10px 14px;align-items:center;margin:6px 0 14px;font:600 13.5px/1.3 var(--pt-sans)}
.pt-make .pt-in{min-width:260px;font:500 14px/1.2 var(--pt-sans)}
.pt-make input.pt-in::placeholder{color:var(--pt-hush)}
.pt-make .pt-date{min-width:0;padding:6px 10px;font:500 13.5px/1.2 var(--pt-sans);color-scheme:light}
html body[data-theme="night"] .pt-make .pt-date{color-scheme:dark}
.pt-addr{grid-template-columns:auto 1fr;margin:2px 0 8px}
.pt-opts{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pt-opt{display:inline-flex;align-items:center;gap:6px;padding:6px 13px;border-radius:999px;border:1px solid var(--px-tile-edge);background:var(--px-tile);box-shadow:var(--px-tile-pop);font:600 13px/1.3 var(--pt-sans);color:var(--pt-ink);cursor:pointer;
  transition:transform .25s cubic-bezier(.34,1.45,.64,1),box-shadow .2s ease}
.pt-opt:hover{transform:translateY(-2px);box-shadow:var(--px-tile-hi)}.pt-opt:active{transform:translateY(1px);transition-duration:.08s}
.pt-opt.pt-on{background:var(--pt-sel);border-color:var(--pt-sel-edge);color:var(--pt-sel-ink);box-shadow:inset 0 1px 0 var(--pt-sel-hi),0 2px 0 var(--pt-sel-drop)}
.pt-opt svg{width:13px;height:13px}
/* the password asked before a key is signed (in the app's own window) */
.pt-pwask h3{margin:0 0 6px;font:600 22px/1.2 var(--px-serif);color:var(--pt-ink)}
.pt-pwask p{margin:0 0 12px}
.pt-pwask .pt-in{width:100%;font:500 14px/1.2 var(--pt-sans);margin-bottom:14px}
.pt-pwask .pt-keys{justify-content:flex-end}
@media (max-width:860px){.pt-plans,.pt-plans.pt-n2{grid-template-columns:1fr}.pt-grid4{grid-template-columns:repeat(2,minmax(0,1fr))}.pt-plaque{padding:26px 18px 20px}.pt-title{font-size:32px}
  .pt-make{grid-template-columns:1fr}.pt-make .pt-in{min-width:0}.pt-switch .seg-btn{min-width:0}}
@media (prefers-reduced-motion:reduce){.pt-plaque,.pt-bad{animation:none}.pt-plan,.pt-row,.pt-opt,.pt-disc,.pt-tick{transition:none}}
html body[data-motion="minimal"] .pt-plaque,html body[data-motion="minimal"] .pt-bad{animation:none}
html body[data-motion="minimal"] .pt-plan:hover,html body[data-motion="minimal"] .pt-row:hover,html body[data-motion="minimal"] .pt-opt:hover{transform:none}

/* 4.12: the owner key's block: its state, then its two actions as tiles of their own, with room between them and around them */
.pt-ownkey{display:grid;gap:20px;margin:8px 0 4px}
.pt-ownacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.pt-ownacts .pt-row{margin:0;min-height:78px;padding:16px 18px}
.pt-ownfoot{margin-top:18px}
@media (max-width:860px){.pt-ownacts{grid-template-columns:1fr}}

/* 4.12: the tiers, grouped: each a seated well with its name and what it brings; the plans' fourth card */
.pt-tiers{display:grid;grid-template-columns:2fr 2fr 1.2fr;gap:14px;margin:6px 0 16px}
.pt-tier{min-width:0;padding:12px 12px 12px;border-radius:18px;background:var(--pt-well);box-shadow:var(--pt-well-edge)}
.pt-tiername{display:flex;flex-direction:column;align-items:flex-start;gap:3px;margin:2px 4px 11px}
.pt-tiername b{font:600 21px/1.1 var(--px-serif);letter-spacing:.006em;color:var(--pt-ink)}
.pt-tiername span{font:650 10.5px/1.3 var(--pt-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--pt-acc)}
.pt-tierpgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.pt-plans.pt-n4{grid-template-columns:repeat(4,minmax(0,1fr))}
.pt-plan .pt-what{display:block;margin:0 0 2px;font:650 10.5px/1.3 var(--pt-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--pt-acc)}
.pt-plan.pt-on .pt-what{color:var(--pt-sel-ink)}
@media (max-width:1100px){.pt-plans.pt-n4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){.pt-tiers{grid-template-columns:1fr}.pt-plans.pt-n4{grid-template-columns:1fr}}

/* 4.12: the owner key's public part (one tile), and Custodia's ways back on its closed page */
.pt-ownacts.pt-one{grid-template-columns:minmax(0,520px)}
.pt-row.pt-ways{max-width:560px;margin:16px auto 6px}

/* r469: her tiers, set by her: names and lines, and where each page opens */
.pt-tedit{display:grid;gap:10px;margin:4px 0 6px}
.pt-trow{display:grid;grid-template-columns:34px minmax(0,1fr) minmax(0,1.6fr);gap:10px;align-items:center}
.pt-tnum{font:600 18px/1 var(--px-serif);color:var(--pt-acc);text-align:center}
.pt-tname{font:600 16px/1.2 var(--px-serif)}
.pt-where{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;margin:4px 0 8px}
.pt-wrow{display:grid;grid-template-columns:auto minmax(70px,auto) minmax(0,1fr);gap:10px;align-items:center;padding:8px 10px;border-radius:14px;background:var(--pt-well);box-shadow:var(--pt-well-edge)}
.pt-wname{font:650 13.5px/1.2 var(--pt-sans);color:var(--pt-ink)}
.pt-wseg{display:inline-flex;flex-wrap:wrap;gap:3px;justify-self:end}
.pt-wseg .seg-btn{padding:6px 9px;border-radius:9px;font:600 12px/1.15 var(--pt-sans);min-width:0}
@media (max-width:1100px){.pt-where{grid-template-columns:1fr}}
@media (max-width:640px){.pt-trow{grid-template-columns:28px minmax(0,1fr)}.pt-twhat{grid-column:2}}

/* r469: Ingenium's own colours, by Day and by Night, after the rules they replace */
.pt-root{--ink-1:#221a2e;--ink-2:#4a4358;--ink-3:#6c6579;--px-acc:#6a3fb5;--ing-n-hi:#d9c5f6;--px-key-gold:#e2c06a;--px-serif:"Home Cormorant","Cormorant Garamond",Cormorant,Georgia,serif;--px-porc:linear-gradient(180deg,#fefdff 0%,#f6f1fb 100%);--px-porc-ring:inset 0 0 0 1px rgba(106,63,181,.16),inset 0 0 0 5px rgba(255,255,255,.9),inset 0 0 0 6px rgba(205,190,230,.55);--px-porc-lift:0 1px 0 rgba(106,63,181,.14),0 10px 22px rgba(34,26,46,.07),0 24px 44px rgba(34,26,46,.05);--px-tile:linear-gradient(180deg,#ffffff 0%,#f8f4fd 55%,#efe7f9 100%);--px-tile-edge:rgba(106,63,181,.24);--px-tile-pop:inset 0 1px 0 #fff,0 2px 0 rgba(106,63,181,.2),0 6px 12px rgba(34,26,46,.08);--px-tile-hi:inset 0 1px 0 #fff,0 4px 0 rgba(106,63,181,.26),0 10px 18px rgba(34,26,46,.12);--px-disc-face:radial-gradient(circle at 36% 28%,#ffffff 0%,#f7f2fd 38%,#e6daf6 78%,#d8c8f0 100%);--px-disc-ink:#7a5a22;--px-disc-rim:0 0 0 1.5px #c9a95e,0 0 0 3px #f2e2b2,0 0 0 4px #a8843e;--px-disc-drop:0 3px 0 rgba(120,92,36,.22),0 6px 12px rgba(34,26,46,.16);--px-gold:linear-gradient(180deg,#fdf7e6 0%,#f5e8c4 50%,#ebd7a4 100%);--px-gold-edge:#d8c08a;--px-gold-ink:#3b3019;--px-gold-pop:0 2px 0 rgba(168,132,62,.35);--pt-sel:linear-gradient(180deg,#faf6ff 0%,#ece1fa 48%,#dccbf4 100%);--pt-sel-edge:#b9a0e3;--pt-sel-ink:#3d2370;--pt-sel-drop:#c6b2ea;--pt-sel-cast:74,42,134;--pt-sel-hi:rgba(255,255,255,.8);--pt-well:linear-gradient(180deg,#f7f3fc,#f1ebf9);--pt-well-edge:inset 0 1px 3px rgba(34,26,46,.12),inset 0 0 0 1px rgba(150,120,210,.26);--pt-rule:rgba(150,120,210,.22);--pt-chip:linear-gradient(180deg,#fbf8ff,#efe7fa);--pt-chip-ink:#5a3496;--pt-chip-edge:rgba(150,120,210,.34);--pt-hush:#5f5870}
html body[data-theme="night"] .pt-root{--ink-1:#f3eefb;--ink-2:#d3c9e3;--ink-3:#a99cc1;--px-acc:#c3a8f0;--ing-n-hi:#d9c5f6;--px-porc:linear-gradient(180deg,#211839 0%,#150f25 100%);--px-porc-ring:inset 0 0 0 1px rgba(205,184,240,.16),inset 0 0 0 5px rgba(8,5,14,.35),inset 0 0 0 6px rgba(205,184,240,.12);--px-porc-lift:0 10px 24px rgba(0,0,0,.42),0 24px 44px rgba(0,0,0,.3);--px-tile:linear-gradient(180deg,#2b2142 0%,#1e1631 100%);--px-tile-edge:rgba(205,184,240,.18);--px-tile-pop:inset 0 1px 0 rgba(255,255,255,.06),0 2px 0 rgba(0,0,0,.45),0 6px 12px rgba(0,0,0,.3);--px-tile-hi:inset 0 1px 0 rgba(255,255,255,.08),0 4px 0 rgba(0,0,0,.5),0 10px 18px rgba(0,0,0,.36);--px-disc-face:radial-gradient(circle at 36% 28%,#3d2e5c 0%,#2a2040 60%,#1c1530 100%);--px-disc-ink:#e6c77a;--px-disc-drop:0 3px 0 rgba(0,0,0,.45),0 6px 12px rgba(0,0,0,.35);--pt-sel:linear-gradient(180deg,#4b3080 0%,#3b2468 48%,#2c1952 100%);--pt-sel-edge:rgba(200,170,245,.3);--pt-sel-ink:var(--px-key-gold);--pt-sel-drop:#140b26;--pt-sel-cast:4,2,10;--pt-sel-hi:rgba(255,255,255,.1);--pt-well:linear-gradient(180deg,#140d22,#1a1129);--pt-well-edge:inset 0 2px 5px rgba(3,1,8,.55),inset 0 0 0 1px rgba(205,184,240,.16);--pt-rule:rgba(205,184,240,.14);--pt-chip:linear-gradient(180deg,#2d2145,#231936);--pt-chip-ink:#e3d4fa;--pt-chip-edge:rgba(205,184,240,.22);--pt-hush:#b9abd0;--pt-acc:#d9c5f6}
.pt-tiers{grid-template-columns:1fr}
.pt-tierpgs{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
.pt-tiername{flex-direction:row;align-items:baseline;gap:10px}
.pt-disc.pt-more{font:700 11.5px/1 var(--pt-sans);color:var(--px-disc-ink);letter-spacing:.02em}

</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p469"]="started";}catch(_){}
/* Ingenium's paid pages (r469, Ingenium 9.12, 31 December 2026). Ingenium's own copy of the paid pages module, adapted from the
   one her other app carries (its 4.12); changing one never changes the other. Her words (31 December 2026): "Ingenium's paid tiers
   should have a theme of their own." And (30 December 2026): "I want for Ingenium to also gain its own Premium tiers module. I want the
   feature somewhere visible on the apps so that I can properly customise them and properly set them up to my own specifications if and
   when I choose to. I want the switch to be made visible in Settings and not have it be hidden." She approved its previews (31 December
   2026: "Approve Ingenium tiers").
   The theme: the places of learning, a ladder. Scriptorium (the room where one writes and studies): your study. Bibliotheca (the
   library): your reading. Museion (the house of the Muses at Alexandria, which held the Library): everything, to make and keep.
   Each tier brings what the one before it brings, and more; a page can also be opened on its own.
   Which page opens in which tier, and each tier's name and line, are hers to set in Settings, under Ownership, in Selling these pages
   (kept on this device as her draft; the version that begins selling carries them). Selling these pages shows in her master edition
   (ING_EDITION "master"), with no owner key needed while nothing is sold; the full edition carries Your pages alone; the gift and demo
   editions carry neither (editions.skip_modules). Nothing is sold until she says so: this version's sheet says selling is off, so every
   page stays open for everyone. Home, Chat, Mentes, the browser, the Guide and Settings are never sold; Custodia's ways back stay
   open to everyone, with no purchase.
   window.IngPages: state(), locked(page), check(file), paint() */
(function () {
  "use strict";
  var W = window, D = document;
  if (W.IngPages) return;
  var SHEET = {"selling": false, "currency": "GBP", "prices": {"one": {"once": 4.99, "month": 0.99}, "scriptorium": {"once": 7.99, "month": 1.49}, "bibliotheca": {"once": 12.99, "month": 2.49}, "museion": {"once": 19.99, "month": 3.99}}, "ways": {"keys": true, "stores": false, "web": false}, "web": ""};
  var OWNER = [];
  var PAGES = ["focus", "memoria", "notes", "lector", "folders", "blend", "build", "fabrica", "instrumenta", "career", "custodia"], PLUS = [];
  /* the tiers: places of learning, a ladder (her words, 31 December 2026: "Ingenium's paid tiers should have a theme of their own") */
  var TIERS = ["scriptorium", "bibliotheca", "museion"];
  var DEF_TIERS = { first: { focus: "scriptorium", memoria: "scriptorium", notes: "scriptorium", lector: "bibliotheca", folders: "bibliotheca", blend: "bibliotheca",
                             build: "museion", fabrica: "museion", instrumenta: "museion", career: "museion", custodia: "museion" },
                    names: { scriptorium: "Scriptorium", bibliotheca: "Bibliotheca", museion: "Museion" },
                    lines: { scriptorium: "Your study", bibliotheca: "Your reading", museion: "Everything, to make and keep" } };
  var FIRST = {}, TIER = {}, TNAME = {}, TWHAT = {}, TADD = {};
  /* the tiers in force: hers, kept on this device as her draft, while this version sells nothing; else the ones this version carries */
  function tiersSrc() {
    var d = null; try { d = !SHEET.selling && W.state && state.ingPages && state.ingPages.draft && state.ingPages.draft.tiers; } catch (e) { d = null; }
    var s = SHEET.tiers || DEF_TIERS, o = { first: {}, names: {}, lines: {} };
    PAGES.forEach(function (p) { var v = d && d.first && d.first[p]; o.first[p] = (v === "free" || TIERS.indexOf(v) >= 0) ? v : ((s.first && s.first[p]) || "free"); });
    TIERS.forEach(function (t) { o.names[t] = String((d && d.names && d.names[t]) || (s.names && s.names[t]) || DEF_TIERS.names[t]).slice(0, 24);
                                 o.lines[t] = String((d && d.lines && d.lines[t]) || (s.lines && s.lines[t]) || DEF_TIERS.lines[t]).slice(0, 48); });
    return o;
  }
  function setUp() {
    var o = tiersSrc(); FIRST = o.first; TNAME = o.names; TWHAT = o.lines;
    TIERS.forEach(function (t, i) { TIER[t] = PAGES.filter(function (p) { var f = TIERS.indexOf(FIRST[p]); return f >= 0 && f <= i; }); });
    TIERS.forEach(function (t, i) { TADD[t] = TIER[t].filter(function (p) { return i === 0 || TIER[TIERS[i - 1]].indexOf(p) < 0; }); });
  }
  /* what a tier holds, said in the language chosen at the moment it is shown */
  function tsub(t) {
    var i = TIERS.indexOf(t), add = TADD[t] || [];
    return i <= 0 ? join(add.map(name)) : (add.length ? L("{tier}, with {pages}", { tier: TNAME[TIERS[i - 1]], pages: join(add.map(name)) }) : TNAME[TIERS[i - 1]]);
  }
  function paid() { return PAGES.filter(function (p) { return TIERS.indexOf(FIRST[p]) >= 0; }); }
  function MASTER() { try { return typeof ING_EDITION !== "string" || ING_EDITION === "master"; } catch (e) { return true; } }   /* her own copy */
  function tierOf(pg) { return TIERS.indexOf(FIRST[pg]) >= 0 ? FIRST[pg] : TIERS[TIERS.length - 1]; }
  function tiersWith(pg) { return TIERS.filter(function (t) { return TIER[t].indexOf(pg) >= 0; }); }
  function legacy(pr) {
    pr = pr || {};
    ["one"].concat(TIERS).forEach(function (k) { if (!pr[k]) pr[k] = JSON.parse(JSON.stringify(SHEET.prices[k])); });
    return pr;
  }
  var NAMES = { focus: "Vesta", memoria: "Memoria", notes: "Schedae", lector: "Lector", folders: "Ingenia", blend: "Concordia", build: "Adamas",
                fabrica: "Fabrica", instrumenta: "Opes", career: "Vocatio", custodia: "Custodia" };
  var LEDE = {
    focus: "One step at a time, time you can see, a calm screen when you need it, and clear words.",
    memoria: "What Ingenium knows about you, and what it remembers from your chats, all kept on this device.",
    notes: "The loose slips of the studio: notes that float on the page, gathered in one panel.",
    lector: "Give Lector one of your apps or a long document: your model reads all of it and writes a full analysis.",
    folders: "A folder for each of your apps: how you like to work on it, where you left off, and its conversations.",
    blend: "Ask two or more of your models the same question and bring their answers together.",
    build: "Write a page and watch it run beside your code, fully offline.",
    fabrica: "Your workshop: a page of yours made into an app for each of your devices.",
    instrumenta: "Your tools, such as Blender, downloaded and kept on this computer.",
    career: "Your profile, the posts, programmes and grants you are weighing, and what you send.",
    custodia: "Every key Ingenium keeps, and its ways back, gathered and kept safe on this device."
  };
  var KIND = "ingenium-pages-key", OKIND = "offline-project-owner-key", REC = "ing-pages-owner";
  var VALID = [], OWN = null, SIGNER = null, SIGNER_AT = 0, BUYER = false, READY = { keys: false, owner: false };
  var VIEW = {}, SET = { view: "home" }, MADE_OPEN = false;
  var WAYS = false;   /* 4.12: Custodia opened for its ways back, for this visit */

  /* ---------- words: the app's words are written in English, and its language system gives each in the language chosen ---------- */
  function L(s, v) {
    var r = s;
    try { if (W.IngLang && IngLang.t) r = IngLang.t(s) || s; } catch (e) { }
    var bar = s.indexOf("|");
    if (r === s && bar > 0) r = s.slice(bar + 1);   /* a word with its context ("state|Open"): English shows the word alone */
    if (v) Object.keys(v).forEach(function (k) { r = r.split("{" + k + "}").join(v[k]); });
    return r;
  }
  function loc() { try { return W.IngLang && IngLang.loc ? IngLang.loc() : undefined; } catch (e) { return undefined; } }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function day(d) { d = d || new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  var ISO = /^(\d{4})-(\d\d)-(\d\d)$/;
  function said(iso) {
    var m = ISO.exec(iso || ""); if (!m) return "";
    try { return new Date(+m[1], +m[2] - 1, +m[3]).toLocaleDateString(loc(), { day: "numeric", month: "long", year: "numeric" }); } catch (e) { return iso; }
  }
  function cur() { return (SHEET && SHEET.currency) || "GBP"; }
  function money(n) {
    try { return new Intl.NumberFormat(loc(), { style: "currency", currency: cur() }).format(n); } catch (e) { return cur() + " " + Number(n).toFixed(2); }
  }
  function symbol() {
    try { var p = new Intl.NumberFormat(loc(), { style: "currency", currency: cur() }).formatToParts(1); for (var i = 0; i < p.length; i++) if (p[i].type === "currency") return p[i].value; } catch (e) { }
    return cur();
  }
  function name(pg) { return NAMES[pg] || pg; }   /* her page names stay as they are in every language */
  function join(list) {
    list = list.slice();
    if (list.length < 2) return list.join("");
    var last = list.pop(), r = L("{a} and {b}", { a: list.join(", "), b: last });
    try { if (/^es/.test(IngLang.lang()) && /^(i|hi)(?!e)/i.test(last)) r = r.replace(/ y (?=\S+$)/, " e "); } catch (e) { }   /* Spanish: "e" before an i sound */
    return r;
  }
  function toast(t) { try { (W.ingToast || W.toast)(t); } catch (e) { } }
  function $(id) { return D.getElementById(id); }

  /* ---------- the pictures: the side bar's own icon for each page, the app's line icons for the rest ---------- */
  var SV = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"';
  var ICO = {
    key: '<svg ' + SV + '><circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H21"/><path d="M17.5 12v3"/><path d="M20.5 12v2.2"/></svg>',
    tick: '<svg ' + SV + ' stroke-width="2.4"><path d="M5.5 12.5l4 4 9-9.5"/></svg>',
    chev: '<svg class="pt-chev" ' + SV + '><path d="M9.5 6l6 6-6 6"/></svg>',
    card: '<svg ' + SV + '><rect x="3" y="5.5" width="18" height="13" rx="2.2"/><path d="M3 10h18"/><path d="M7 15h3"/></svg>',
    file: '<svg ' + SV + '><path d="M7 3.5h7l4 4V20a.5.5 0 0 1-.5.5h-10.5A.5.5 0 0 1 6.5 20V4a.5.5 0 0 1 .5-.5z"/><path d="M14 3.5V8h4"/><circle cx="10.5" cy="14" r="1.8"/><path d="M12.3 14H16"/></svg>',
    seal: '<svg ' + SV + '><path d="M12 3l2.2 2.2 3.1-.4.4 3.1L20 10l-1.6 2.7.6 3.1-3 .9-1.4 2.8L12 18.4 9.4 19.5 8 16.7l-3-.9.6-3.1L4 10l2.3-2.1.4-3.1 3.1.4z"/><path d="M9 11.8l2 2 4-4.2"/></svg>',
    restore: '<svg ' + SV + '><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4.5V9h4.5"/></svg>',
    lockS: '<svg ' + SV + '><rect x="5.5" y="10.5" width="13" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></svg>',
    warn: '<svg ' + SV + '><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5"/><path d="M12 16.4v.1"/></svg>',
    back: '<svg ' + SV + '><path d="M14.5 6l-6 6 6 6"/></svg>'
  };
  var FALL = {   /* each page's own sign, where the side bar has no key for it */
    focus: '<svg ' + SV + '><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/></svg>',
    memoria: '<svg ' + SV + '><path d="M12 4v16M5 8l14 8M19 8L5 16"/></svg>',
    notes: '<svg ' + SV + '><path d="M7 4h10v16H7z"/><path d="M10 8h4M10 12h4M10 16h2"/></svg>',
    lector: '<svg ' + SV + '><path d="M3 5.5C6 4.5 9 4.6 12 6c3-1.4 6-1.5 9-.5V19c-3-1-6-.9-9 .5-3-1.4-6-1.5-9-.5z"/><path d="M12 6v13.5"/></svg>',
    folders: '<svg ' + SV + '><path d="M3 6h6l2 2h10v11H3z"/></svg>',
    blend: '<svg ' + SV + '><circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/></svg>',
    build: '<svg ' + SV + '><path d="M8 6l-6 6 6 6"/><path d="M16 6l6 6-6 6"/></svg>',
    fabrica: '<svg ' + SV + '><path d="M14.5 6.5a4 4 0 0 0-5 5L4 17l3 3 5.5-5.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5z"/></svg>',
    instrumenta: '<svg ' + SV + '><circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/></svg>',
    career: '<svg ' + SV + '><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2"/></svg>',
    custodia: '<svg ' + SV + '><path d="M12 3l7 3v5c0 4.5-3 8.4-7 10-4-1.6-7-5.5-7-10V6z"/></svg>'
  };
  function icon(pg) {
    var s = D.querySelector('.nav-btn[data-page="' + pg + '"] svg');
    if (s) { var c = s.cloneNode(true); c.removeAttribute("width"); c.removeAttribute("height"); c.removeAttribute("class"); c.setAttribute("aria-hidden", "true"); return c.outerHTML; }
    return FALL[pg] || FALL.focus;
  }
  function disc(inner, cls) { return '<span class="pt-disc' + (cls ? " " + cls : "") + '">' + inner + "</span>"; }

  /* ---------- what is kept: keys in the app's own state (so they travel with its backups); the owner key in this app's own store ---------- */
  function kept() {
    var s = null; try { s = W.state && state.ingPages; } catch (e) { }
    if (!s || typeof s !== "object") s = {};
    if (!Array.isArray(s.keys)) s.keys = [];
    if (!Array.isArray(s.made)) s.made = [];
    if (!s.draft || typeof s.draft !== "object") s.draft = null;
    return s;
  }
  function keep(s) { try { if (W.state) { state.ingPages = s; saveState(); return true; } } catch (e) { } toast(L("This device would not keep the change.")); return false; }

  /* the sheet in force: the one this version carries, or, for the owner looking as a buyer, her own draft over it */
  function sheet() {
    var s = JSON.parse(JSON.stringify(SHEET));
    if (BUYER && OWN) {
      var d = kept().draft;
      if (d) {
        var dp = legacy(JSON.parse(JSON.stringify(d.prices || {})));
        ["one", "domus", "villa", "palatium"].forEach(function (k) { ["once", "month"].forEach(function (p) { var v = dp[k] && +dp[k][p]; if (v > 0 && v < 100000) s.prices[k][p] = v; }); });
        s.ways.web = !!d.web; s.web = typeof d.addr === "string" ? d.addr : "";
      }
    }
    return s;
  }

  /* ---------- signatures (Web Crypto; the canonical form is PermitCore's, as the owner's permissions use it) ---------- */
  var TE = new TextEncoder();
  function b64u(u8) { var s = ""; for (var i = 0; i < u8.length; i++) s += String.fromCharCode(u8[i]); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
  function unb64u(s) { s = String(s || "").replace(/-/g, "+").replace(/_/g, "/"); while (s.length % 4) s += "="; var b = atob(s), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; }
  function canon(v) { return W.PermitCore && PermitCore.canon ? PermitCore.canon(v) : JSON.stringify(v); }
  function subtle() { var c = W.crypto && W.crypto.subtle; if (!c) throw new Error("nocrypto"); return c; }
  function ownerOf(kid) { for (var i = 0; i < OWNER.length; i++) if (OWNER[i].kid === kid) return OWNER[i]; return null; }
  /* 4.12: an owner key counts when this version carries it (OWNER), or, while this version sells nothing, when it was made or
     brought in on this device, so the owner can see and set up her selling with a key of her own. In a version that sells, only a key
     this version carries counts, so no buyer can open the pages with a key of their own making. */
  function trusted(k) { return !!(k && k.kid && (ownerOf(k.kid) || !SHEET.selling)); }
  function verify(body, sig, jwk) {
    return subtle().importKey("jwk", { kty: jwk.kty, crv: jwk.crv, x: jwk.x, y: jwk.y, ext: true }, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"])
      .then(function (k) { return subtle().verify({ name: "ECDSA", hash: "SHA-256" }, k, unb64u(sig), TE.encode(canon(body))); });
  }
  function shapeOk(b) {
    if (!b || typeof b !== "object" || typeof b.n !== "string" || !/^[A-Za-z0-9_-]{8,32}$/.test(b.n)) return false;
    if (typeof b["for"] !== "string" || !b["for"].trim() || b["for"].length > 80) return false;
    if (!Array.isArray(b.opens) || !b.opens.length || b.opens.length > PAGES.length || b.opens.some(function (p) { return PAGES.indexOf(p) < 0; })) return false;
    if (b.from != null && !ISO.test(b.from)) return false;
    if (b.until != null && !ISO.test(b.until)) return false;
    return true;
  }
  /* a key file: {kind, v, kid, key: {n, for, opens, plan, from, until, made, app}, sig} */
  function check(f) {
    try {
      if (!f || f.kind !== KIND || !shapeOk(f.key) || typeof f.sig !== "string") return Promise.resolve({ ok: false, why: "notkey" });
      var o = ownerOf(f.kid); if (!o) return Promise.resolve({ ok: false, why: "foreign" });
      return verify(f.key, f.sig, o.jwk).then(function (good) {
        if (!good) return { ok: false, why: "foreign" };
        var t = day(), k = f.key;
        if (k.from && t < k.from) return { ok: false, why: "notyet", d: k.from, key: k };
        if (k.until && t > k.until) return { ok: false, why: "ended", d: k.until, key: k };
        return { ok: true, key: k };
      }, function () { return { ok: false, why: "foreign" }; });
    } catch (e) { return Promise.resolve({ ok: false, why: "unread" }); }
  }
  function why(r) {
    if (r.why === "foreign") return L("Its signature does not match: it was changed, or it is not from the owner of Ingenium.");
    if (r.why === "ended") return L("It ended on {d}.", { d: said(r.d) });
    if (r.why === "notyet") return L("It begins on {d}.", { d: said(r.d) });
    if (r.why === "notkey") return L("This is not a key for Ingenium’s pages.");
    return L("This file could not be read.");
  }
  /* the keys kept here, checked again (their signatures once a start; their dates at every look) */
  function recheck() {
    var files = kept().keys.slice();
    return Promise.all(files.map(function (f) { return check(f).then(function (r) { return { f: f, r: r }; }); })).then(function (rs) {
      VALID = rs.filter(function (x) { return x.r.ok || x.r.why === "ended" || x.r.why === "notyet"; }).map(function (x) { return { file: x.f, key: x.f.key }; });
      READY.keys = true; after();
    }, function () { READY.keys = true; after(); });
  }
  function openBy(pg) {
    var t = day(), best = null;
    VALID.forEach(function (v) {
      var k = v.key; if (k.opens.indexOf(pg) < 0) return;
      if (k.from && t < k.from) return;
      if (k.until && t > k.until) return;
      if (!best || (best.until && (!k.until || k.until > best.until))) best = k;
    });
    return best;
  }
  try { setUp(); } catch (e) { }
  function ownerLoad() {
    /* a store that does not answer (some private windows) never keeps the pages waiting: after four seconds, no owner key */
    setTimeout(function () { if (!READY.owner) { READY.owner = true; after(); } }, 4000);
    try {
      if (!W.PermitCore || !PermitCore._) { READY.owner = true; after(); return; }
      PermitCore._.get(REC).then(function (k) {
        /* 4.12: or the owner key made in the app's own permissions (Licence and permissions), when it is on this device */
        return (k && k.kind === OKIND) ? k : PermitCore._.get("key");
      }).then(function (k) {
        OWN = (k && k.kind === OKIND && k.enc && trusted(k)) ? k : null; READY.owner = true; after();
      }, function () { OWN = null; READY.owner = true; after(); });
    } catch (e) { READY.owner = true; after(); }
  }

  /* ---------- which pages are closed ---------- */
  function locked(pg) {
    if (PAGES.indexOf(pg) < 0 || TIERS.indexOf(FIRST[pg]) < 0) return false;   /* a free page is never closed */
    if (pg === "custodia" && WAYS) return false;
    if (BUYER && (OWN || !SHEET.selling)) return !openBy(pg);
    if (!SHEET.selling) return false;
    if (!READY.keys || !READY.owner) return true;   /* while the keys are read, nothing paid shows for a moment */
    if (OWN) return false;
    return !openBy(pg);
  }
  function selling() { return !!SHEET.selling || (BUYER && (!!OWN || !SHEET.selling)); }
  function activePage() { for (var i = 0; i < PAGES.length; i++) { var s = $("page-" + PAGES[i]); if (s && s.classList.contains("active")) return PAGES[i]; } return ""; }

  /* ---------- the plaque on a closed page ---------- */
  function head(sec) { return sec.querySelector(":scope > .tr-head, :scope > .ph-head, :scope > [class*='-head-wrap']") || sec.querySelector(":scope > .page-title"); }
  /* the plaque stands among the page's own children, after its title; the rooms leave it where it is (data-rm-skip), and it is
     brought back if anything else moves it */
  function home(sec, w) { var a = head(sec); if (a && a.parentNode === sec && a.nextSibling) sec.insertBefore(w, a.nextSibling); else sec.insertBefore(w, sec.firstChild); }
  function mount(pg) {
    var sec = $("page-" + pg); if (!sec) return;
    var w = sec.querySelector(".pt-root.pt-lockw");
    if (!w) {
      w = D.createElement("div"); w.className = "pt-root pt-lockw"; w.setAttribute("data-rm-skip", "");
      VIEW[pg] = { view: "plans", per: "once", plan: tierOf(pg), pg: pg, restore: false, res: null };
    }
    if (w.parentNode !== sec) home(sec, w);
    sec.classList.add("ing-pg-locked");
    if (!w.firstChild) draw(w, VIEW[pg], "page");
    [300, 1200].forEach(function (ms) { setTimeout(function () { if (sec.classList.contains("ing-pg-locked") && w.isConnected && w.parentNode !== sec) home(sec, w); }, ms); });
  }
  function unmount(pg) {
    var sec = $("page-" + pg); if (!sec) return false;
    var w = sec.querySelector(".pt-root.pt-lockw"), was = sec.classList.contains("ing-pg-locked");
    if (w) w.remove();
    sec.classList.remove("ing-pg-locked");
    delete VIEW[pg];
    return was;
  }
  function gate(pg) {
    pg = pg || activePage();
    PAGES.forEach(function (p) { if (p !== pg) unmount(p); });
    if (!pg) return;
    if (locked(pg)) mount(pg);
    else if (unmount(pg)) { try { W.go(pg); } catch (e) { } }   /* opened: the page paints itself again, its head included */
  }

  /* ---------- the sheets: plans, ways to pay, a key, the keys kept here (on a page, and in Settings) ---------- */
  function planOf(c) { return c.plan === "one" ? [c.pg] : (TIER[c.plan] || PAGES).slice(); }
  function planName(c) { return c.plan === "one" ? name(c.pg) : (TNAME[c.plan] || "Palatium"); }
  function whatOf(pages, short) {   /* short: the plan's name alone, where a plan covers the pages */
    var s = pages.slice().sort(function (a, b) { return PAGES.indexOf(a) - PAGES.indexOf(b); });
    for (var i = TIERS.length - 1; i >= 0; i--) { var tt = TIERS[i]; if (s.join() === TIER[tt].join()) return short ? TNAME[tt] : L("{plan}: {pages}", { plan: TNAME[tt], pages: join(TIER[tt].map(name)) }); }
    return join(s.map(name));
  }
  function plansHTML(c) {
    var sh = sheet(), list = ["one"].concat(tiersWith(c.pg));
    return '<div class="pt-plans pt-n' + list.length + '">' + list.map(function (k) {
      var on = k === c.plan, pr = sh.prices[k][c.per === "month" ? "month" : "once"];
      var cl = '<span class="pt-cluster">' + (k === "one" ? disc(icon(c.pg)) : clusterOf(TIER[k])) + "</span>";
      return '<button type="button" class="pt-plan' + (on ? " pt-on" : "") + '" role="radio" aria-checked="' + on + '" data-plan="' + k + '">' +
        (k === "palatium" ? '<span class="pt-tag">' + esc(L("Everything, for less")) + "</span>" : "") + '<span class="pt-tick">' + ICO.tick + "</span>" + cl +
        /* her words (31 December 2026): "Instead of saying "One page" just offer the Vesta page and the other packages." */
        (k === "one" ? '<span class="pt-what" aria-hidden="true">&nbsp;</span>' : '<span class="pt-what">' + esc(L(TWHAT[k])) + "</span>") +
        '<span class="pt-name">' + esc(k === "one" ? name(c.pg) : TNAME[k]) + '</span><span class="pt-sub">' +
        esc(k === "one" ? L("This page on its own") : tsub(k)) +
        '</span><span class="pt-price">' + esc(money(pr)) + '</span><span class="pt-per">' + esc(c.per === "month" ? L("each month, stop at any time") : L("once, yours to keep")) + "</span></button>";
    }).join("") + "</div>";
  }
  function clusterOf(list) {   /* at most four discs, then how many more: Ingenium's tiers hold up to eleven pages */
    var shown = list.slice(0, 4), more = list.length - shown.length;
    return shown.map(function (p) { return disc(icon(p), list.length > 2 ? "pt-sm" : ""); }).join("") + (more > 0 ? '<span class="pt-disc pt-sm pt-more" aria-label="' + esc(L("and {n} more", { n: more })) + '">+' + more + "</span>" : "");
  }
  function backKey() { return '<button type="button" class="btn ghost pt-back" data-do="back">' + ICO.back + esc(L("Back")) + "</button>"; }
  function sheetHTML(c, where) {
    var v = c.view;
    if (v === "plans") {
      return '<div class="pt-plaque pt-center">' + disc(icon(c.pg), "pt-lg") +
        '<p class="pt-eyebrow">' + esc(L("Part of {tiers}", { tiers: join(tiersWith(c.pg).map(function (x) { return TNAME[x]; })) })) + '</p><h2 class="pt-title">' + esc(L("Open {page}", { page: name(c.pg) })) + "</h2>" +
        '<p class="pt-lede">' + esc(L(LEDE[c.pg])) + " " + esc(L("Choose how you would like to open it.")) + "</p>" +
        '<div class="seg pt-switch"><button type="button" class="seg-btn' + (c.per !== "month" ? " on" : "") + '" aria-pressed="' + (c.per !== "month") + '" data-per="once">' + esc(L("Once, to keep")) + "</button>" +
        '<button type="button" class="seg-btn' + (c.per === "month" ? " on" : "") + '" aria-pressed="' + (c.per === "month") + '" data-per="month">' + esc(L("Each month")) + "</button></div>" +
        plansHTML(c) +
        '<div class="pt-keys"><button type="button" class="btn primary" data-do="pay">' + esc(L("Continue with {plan}", { plan: planName(c) })) + "</button>" +
        '<button type="button" class="btn" data-do="key">' + ICO.key + esc(L("I have a key")) + "</button>" +
        '<button type="button" class="btn" data-do="restore">' + ICO.restore + esc(L("Restore a purchase")) + "</button>" +
        (where === "settings" ? backKey() : "") + "</div>" +
        (c.pg === "custodia" ? '<button type="button" class="pt-row pt-ways" data-do="ways">' + disc(ICO.restore) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Locked out of a key or a password?")) +
          '</span><span class="pt-row-s">' + esc(L("Custodia’s ways back stay open to everyone, with no purchase. Open them for this visit.")) + "</span></span>" + ICO.chev + "</button>" : "") +
        '<p class="pt-foot">' + esc(L("Everything else in Ingenium stays free and works as it does today. A key is checked on this device, with no internet needed.")) + "</p></div>";
    }
    if (v === "pay") {
      var sh = sheet(), pages = planOf(c), pr = sh.prices[c.plan][c.per === "month" ? "month" : "once"];
      var what = c.plan === "one" ? name(c.pg) : whatOf(pages);
      var rows = "";
      if (sh.ways.web && /^https:\/\/[^\s"<>]+$/i.test(sh.web || "")) rows += '<button type="button" class="pt-row" data-do="web">' + disc(ICO.card) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Pay by card on the web")) + '</span><span class="pt-row-s">' + esc(L("A checkout opens in your browser; the owner of Ingenium then sends you your key.")) + "</span></span>" + ICO.chev + "</button>";
      rows += '<button type="button" class="pt-row" data-do="key">' + disc(ICO.key) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("I have a key")) + '</span><span class="pt-row-s">' + esc(L("A key file, or its text, from the owner of Ingenium")) + "</span></span>" + ICO.chev + "</button>";
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.seal, "pt-lg") +
        '<p class="pt-eyebrow">' + esc(planName(c) + " · " + (c.per === "month" ? L("Each month") : L("Once, to keep"))) + '</p><h2 class="pt-title">' + esc(L("How would you like to pay?")) + "</h2>" +
        '<p class="pt-lede">' + esc(pages.length === 1 ? L("{page} opens as soon as it is done, on this device.", { page: name(pages[0]) }) : L("{pages} open as soon as it is done, on this device.", { pages: join(pages.map(name)) })) + "</p></div>" +
        '<div class="pt-sum"><span>' + esc(c.per === "month" ? L("{what}, each month", { what: what }) : L("{what}, yours to keep", { what: what })) + "</span><b>" + esc(money(pr)) + "</b></div>" +
        rows + '<div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    if (v === "key") {
      var res = c.res, out = "";
      if (res && res.kind === "ok") {
        var k = res.key, first = (k.opens.indexOf(c.pg) >= 0 ? c.pg : k.opens[0]);
        out = '<div class="pt-got">' + disc(ICO.tick) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("This key opens {what}", { what: whatOf(k.opens) })) + '</span><span class="pt-row-s">' +
          esc(k.until ? L("Until {until}. Signed by the owner of Ingenium on {d}, for {name}.", { until: said(k.until), d: said(k.from || day()), name: k["for"] }) : L("Yours to keep. Signed by the owner of Ingenium on {d}, for {name}.", { d: said(k.from || day()), name: k["for"] })) +
          "</span></span></div>" +
          '<div class="pt-keys pt-after"><button type="button" class="btn primary" data-do="openpg" data-pg="' + first + '">' + esc(L("Open {page}", { page: name(first) })) + "</button>" +
          '<button type="button" class="btn" data-do="keys">' + esc(L("Keys on this device")) + "</button></div>";
      } else if (res && res.kind === "owner") {
        out = '<div class="pt-got pt-ownask">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("This is the owner key of Ingenium. Write its password to keep it on this device.")) + "</span>" +
          '<span class="pt-pwrow"><input class="pt-in pt-pw" type="password" autocomplete="current-password" aria-label="' + esc(L("The password of your owner key")) + '">' +
          '<button type="button" class="btn primary" data-do="ownkeep">' + esc(L("Keep the owner key here")) + "</button></span></span></div>";
      } else if (res && res.kind === "bad") {
        out = '<div class="pt-bad" role="alert">' + disc(ICO.warn) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(res.text) + "</span></span></div>";
      }
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.key, "pt-lg") +
        '<p class="pt-eyebrow">' + esc(L("A key from the owner")) + '</p><h2 class="pt-title">' + esc(L("Open pages with a key")) + "</h2>" +
        '<p class="pt-lede">' + esc(c.restore ? L("To restore, bring the same key file again: a key opens its pages on any of your devices.") : L("A key is a small file signed by the owner of Ingenium. It is checked here, on this device, without the internet.")) + "</p></div>" +
        '<div class="pt-drop" tabindex="0">' + disc(ICO.file) + '<span class="pt-row-t">' + esc(L("Drop the key file here, or paste its text")) + '</span><span class="pt-row-s">' + esc(L("Any file can be chosen: what is inside it decides")) + "</span>" +
        '<button type="button" class="btn" data-do="pick">' + esc(L("Choose the file")) + "</button>" +
        '<textarea class="pt-in pt-paste" rows="2" spellcheck="false" placeholder="' + esc(L("Or paste the key’s text here")) + '" aria-label="' + esc(L("Or paste the key’s text here")) + '"></textarea></div>' +
        out + '<div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    if (v === "keys") {
      var ks = kept().keys, rowsK = ks.length ? ks.map(function (f, i) {
        var k = f.key || {}, ok = VALID.some(function (x) { return x.file === f; }), t = day(), live = ok && !(k.from && t < k.from) && !(k.until && t > k.until);
        return '<div class="pt-krow' + (live ? "" : " pt-kdead") + '">' + disc(live ? ICO.tick : ICO.warn, "pt-sm") + '<span class="pt-row-w"><span class="pt-row-t">' + esc(whatOf(Array.isArray(k.opens) ? k.opens : [])) + '</span><span class="pt-row-s">' +
          esc((k.until ? L("until {d}", { d: said(k.until) }) : L("for good")) + " · " + L("For {name}", { name: String(k["for"] || "") })) + "</span></span>" +
          '<button type="button" class="btn ghost" data-do="rm" data-i="' + i + '">' + esc(L("Remove")) + "</button></div>";
      }).join("") : '<p class="pt-note pt-center">' + esc(L("No key on this device yet.")) + "</p>";
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.key, "pt-lg") + '<h2 class="pt-title">' + esc(L("Keys on this device")) + "</h2></div>" +
        '<div class="pt-klist">' + rowsK + '</div><div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    return "";
  }
  /* Before a card is drawn again, the cursor leaves it. A text box that loses the cursor runs its own change and other parts of
     the app, and Chrome will not replace a card while that happens. The same key or field takes the cursor back after. */
  var FOCUS_KEYS = ["data-mk", "data-lasts", "data-own", "data-o", "data-price", "data-addr", "data-mkname", "data-mkuntil", "data-y", "data-do", "data-per", "data-plan", "data-i", "data-tname", "data-twhat", "data-where"];
  function unfocus(el) {
    var a = D.activeElement;
    if (!a || a === D.body || !el.contains(a)) return null;
    var sel = null;
    for (var i = 0; i < FOCUS_KEYS.length && !sel; i++) if (a.hasAttribute(FOCUS_KEYS[i])) sel = "[" + FOCUS_KEYS[i] + '="' + String(a.getAttribute(FOCUS_KEYS[i])).replace(/["\\]/g, "\\$&") + '"]';
    if (!sel) sel = a.classList.contains("pt-paste") ? ".pt-paste" : a.classList.contains("pt-pw") ? ".pt-pw" : null;
    try { a.blur(); } catch (e) { }
    return sel;
  }
  function refocus(el, sel) { if (!sel || (D.activeElement && D.activeElement !== D.body)) return; try { var n = el.querySelector(sel); if (n) n.focus({ preventScroll: true }); } catch (e) { } }
  function draw(host, c, where) {
    var f = unfocus(host);
    host.innerHTML = sheetHTML(c, where);
    host.setAttribute("data-view", c.view);
    var drop = host.querySelector(".pt-drop");
    if (drop) {
      drop.addEventListener("dragover", function (e) { e.preventDefault(); drop.classList.add("pt-over"); });
      drop.addEventListener("dragleave", function () { drop.classList.remove("pt-over"); });
      drop.addEventListener("drop", function (e) { e.preventDefault(); drop.classList.remove("pt-over"); var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]; if (f) readFile(f, host, c, where); });
      var ta = drop.querySelector(".pt-paste");
      if (ta) {
        var last = null;   /* the same text is taken once, though both its input and its change are heard */
        var go = function () { var s = ta.value.trim(); if (s === last) return; if (s.charAt(0) === "{" && s.charAt(s.length - 1) === "}") { last = s; take(s, host, c, where); } };
        ta.addEventListener("input", go); ta.addEventListener("change", go);
      }
    }
    var pw = host.querySelector(".pt-pw");
    if (pw) { pw.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); act("ownkeep", null, host, c, where); } }); try { pw.focus(); } catch (e) { } }
    refocus(host, f);
  }
  function readFile(file, host, c, where) {
    if (file.size > 262144) { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); return; }
    var r = new FileReader();
    r.onload = function () { take(String(r.result || ""), host, c, where); };
    r.onerror = function () { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); };
    r.readAsText(file);
  }
  function pick(host, c, where) {
    var i = D.createElement("input"); i.type = "file"; i.style.display = "none";   /* no filter: any file can be chosen, what is inside it decides */
    i.onchange = function () { var f = i.files && i.files[0]; i.remove(); if (f) readFile(f, host, c, where); };
    D.body.appendChild(i); i.click();
  }
  var PENDING_OWNER = null;
  function take(text, host, c, where) {
    var f = null; try { f = JSON.parse(text); } catch (e) { f = null; }
    if (!f || typeof f !== "object") { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); return; }
    if (f.kind === OKIND) {
      if (!f.enc || !f.pub || !trusted(f)) { c.res = { kind: "bad", text: L("This owner key is not the one that signs Ingenium.") }; draw(host, c, where); return; }
      var k1 = W.PermitCore && PermitCore.kidOf ? PermitCore.kidOf(f.pub) : Promise.resolve(f.kid);
      k1.then(function (kid) {
        if (kid !== f.kid) { c.res = { kind: "bad", text: L("This owner key is not the one that signs Ingenium.") }; draw(host, c, where); return; }
        PENDING_OWNER = f; c.res = { kind: "owner" }; draw(host, c, where);
      }, function () { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); });
      return;
    }
    check(f).then(function (r) {
      if (!r.ok) { c.res = { kind: "bad", text: why(r) }; draw(host, c, where); return; }
      var s = kept(), cf = canon(f);
      if (!s.keys.some(function (x) { return canon(x) === cf; })) { s.keys.push(f); if (s.keys.length > 60) s.keys = s.keys.slice(-60); keep(s); }
      if (!VALID.some(function (x) { return canon(x.file) === cf; })) VALID.push({ file: f, key: f.key });
      c.res = { kind: "ok", key: f.key }; draw(host, c, where);
      paintSet();
    });
  }
  function ownKeep(host, c, where) {
    var pw = host.querySelector(".pt-pw"), v = pw ? pw.value : "";
    if (!PENDING_OWNER || !v) return;
    var f = PENDING_OWNER;
    PermitCore.openKey(f, v).then(function (key) {
      if (pw) pw.value = "";
      return PermitCore._.put(REC, f).then(function () {
        OWN = f; SIGNER = key; SIGNER_AT = Date.now(); PENDING_OWNER = null;
        toast(L("Your owner key is kept on this device. Selling these pages is in Settings, under Ownership."));
        c.res = null; c.view = where === "settings" ? "home" : c.view; after();
        if (where === "settings") paintSet(); else draw(host, c, where);
      }, function () { toast(L("This device would not keep the change.")); });
    }, function () { if (pw) { pw.value = ""; pw.focus(); } toast(L("That password does not open the key.")); });
  }
  function act(what, btn, host, c, where) {
    if (what === "ways") { WAYS = true; toast(L("Custodia is open for this visit, for its ways back.")); after(); return; }
    if (what === "pay") { c.view = "pay"; c.res = null; }
    else if (what === "key" || what === "restore") { c.view = "key"; c.restore = what === "restore"; c.res = null; }
    else if (what === "keys") { c.view = "keys"; }
    else if (what === "back") {
      if (where === "settings" && (c.view === "plans" || c.view === "keys" || (c.view === "key" && !c.fromPlans))) { SET = { view: "home" }; paintSet(); return; }
      c.view = c.view === "keys" ? "key" : c.view === "plans" ? "plans" : "plans"; c.res = null;
    }
    else if (what === "pick") { pick(host, c, where); return; }
    else if (what === "ownkeep") { ownKeep(host, c, where); return; }
    else if (what === "web") { var u = sheet().web; if (/^https:\/\//i.test(u || "")) openOut(u); return; }
    else if (what === "openpg") {
      var pg = btn && btn.getAttribute("data-pg");
      if (pg) { if (where === "settings") { SET = { view: "home" }; paintSet(); } try { W.go(pg); } catch (e) { } gate(pg); }
      return;
    }
    else if (what === "rm") {
      var i = +(btn && btn.getAttribute("data-i"));
      ask(L("Remove this key from this device?"), L("The pages it opens close again, unless another key opens them."), L("Remove"), L("Keep it")).then(function (yes) {
        if (!yes) return;
        var s = kept(), f = s.keys[i]; if (!f) return;
        s.keys.splice(i, 1); keep(s);
        VALID = VALID.filter(function (x) { return x.file !== f; });
        draw(host, c, where); after();
      });
      return;
    }
    draw(host, c, where);
  }
  /* a checkout opens in the person's own browser (the computer's, the iPhone's, or a new tab), where its address and their saved cards
     can be seen; never inside the app's own Browser page */
  function openOut(u) {
    var tab = function () { try { var x = D.createElement("a"); x.href = u; x.target = "_blank"; x.rel = "noopener noreferrer"; D.body.appendChild(x); x.click(); x.remove(); } catch (e) { } };
    try { var a = typeof W.shellApi === "function" ? W.shellApi() : null; if (a && typeof a.open_url === "function") { Promise.resolve(a.open_url(u)).then(null, function () { }); return; } } catch (e) { }
    try { if (typeof INB !== "undefined" && INB && typeof INB.call === "function" && typeof nativeInfo !== "undefined" && nativeInfo) { INB.call("openUrl", { url: u }).then(null, tab); return; } } catch (e) { }
    tab();
  }
  function ask(title, text, yes, no) {
    if (typeof W.ingAsk === "function") return W.ingAsk({ title: title, text: text, yes: yes, no: no, danger: true });
    return Promise.resolve(W.confirm(title + "\n\n" + text));
  }
  /* one listener for every sheet, on a page or in Settings */
  D.addEventListener("click", function (e) {
    var root = e.target && e.target.closest ? e.target.closest(".pt-root") : null; if (!root) return;
    var host, c, where;
    if (root.classList.contains("pt-lockw")) { var sec = root.closest('[id^="page-"]'), pg = sec ? sec.id.replace(/^page-/, "") : ""; c = VIEW[pg]; host = root; where = "page"; }
    else if (root.id === "ingPagesSet") { host = root.querySelector(".pt-setsheet"); c = SET; where = "settings"; }
    var seg = e.target.closest(".pt-switch .seg-btn"), plan = e.target.closest(".pt-plan"), b = e.target.closest("[data-do]");
    if (e.target.closest(".pt-own")) { ownClick(e); return; }
    if (e.target.closest(".pt-yours")) { yoursClick(e); return; }
    if (!c || !host) return;
    if (seg) { c.per = seg.getAttribute("data-per") === "month" ? "month" : "once"; draw(host, c, where); return; }
    if (plan) { c.plan = plan.getAttribute("data-plan"); draw(host, c, where); return; }
    if (b) { if (c.view === "plans") c.fromPlans = true; act(b.getAttribute("data-do"), b, host, c, where); }
  });

  /* ---------- Settings, Ownership: Your pages, and the owner's own card ---------- */
  function chip(pg) {
    var k = !locked(pg) && selling() ? openBy(pg) : null;   /* a page a key opens until a date says so on its own chip */
    if (k && k.until) return '<span class="pt-chip pt-open">' + ICO.tick + esc(L("Open until {d}", { d: said(k.until) })) + "</span>";
    if (!locked(pg)) return '<span class="pt-chip pt-open">' + ICO.tick + esc(L("state|Open")) + "</span>";
    return '<span class="pt-chip">' + ICO.lockS + esc(L("With {tier}", { tier: TNAME[tierOf(pg)] })) + "</span>";
  }
  function yoursHTML() {
    var open = PAGES.filter(function (p) { return !locked(p); }), title, sub = "";
    if (!selling()) { title = L("Every page is open"); sub = L("Nothing is sold yet: every page is open for everyone."); }
    else if (!open.length) title = paid().length === 1 ? L("One page to open") : L("{n} pages to open", { n: paid().length });
    else {
      /* for good when every open page is; until a date when every one ends, the first day one ends; else the pages alone, each chip saying its own */
      var keysFor = open.map(function (p) { return openBy(p); }), ends = keysFor.filter(function (k) { return k && k.until; }).map(function (k) { return k.until; }).sort();
      var what = whatOf(open, true);
      title = !ends.length ? L("{what}, yours to keep", { what: what }) : ends.length === keysFor.length ? L("{what}, until {d}", { what: what, d: said(ends[0]) }) : what;
    }
    /* 4.12: the pages in their tiers, each tier adding its own */
    var tiles = '<div class="pt-tiers">' + TIERS.map(function (tt, i) {
      var add = TIER[tt].filter(function (p) { return i === 0 || TIER[TIERS[i - 1]].indexOf(p) < 0; });
      return '<div class="pt-tier"><p class="pt-tiername"><b>' + esc(TNAME[tt]) + "</b><span>" + esc(L(TWHAT[tt])) + '</span></p><div class="pt-tierpgs">' +
        add.map(function (p) { return '<div class="pt-pg' + (locked(p) ? " pt-shut" : "") + '">' + disc(icon(p), "pt-sm") + '<span class="pt-name">' + esc(name(p)) + "</span>" + chip(p) + "</div>"; }).join("") + "</div></div>";
    }).join("") + "</div>";
    var n = kept().keys.length;
    var keys = (selling() ? '<button type="button" class="btn primary" data-y="plans">' + esc(L("Change plan")) + "</button>" : "") +
      '<button type="button" class="btn" data-y="key">' + ICO.key + esc(L("I have a key")) + "</button>" +
      (selling() ? '<button type="button" class="btn" data-y="restore">' + ICO.restore + esc(L("Restore a purchase")) + "</button>" : "") +
      (n ? '<button type="button" class="btn" data-y="keys">' + esc(L("Keys on this device")) + "</button>" : "");
    return '<div class="pt-plaque pt-set pt-yours"><div class="pt-head">' + disc(ICO.seal) + '<span class="pt-hw"><p class="pt-eyebrow">' + esc(L("Your pages")) + '</p><h2 class="pt-title">' + esc(title) + "</h2></span></div>" +
      (sub ? '<p class="pt-note">' + esc(sub) + "</p>" : "") + tiles + '<p class="pt-note">' + esc(L("Each tier brings everything in the one before it. A page can also be opened on its own.")) + '</p><div class="pt-keys">' + keys + "</div></div>";
  }
  function yoursClick(e) {
    var b = e.target.closest("[data-y]"); if (!b) return;
    var y = b.getAttribute("data-y"), first = PAGES.filter(locked)[0] || "focus";
    SET = { view: y === "plans" ? "plans" : y === "keys" ? "keys" : "key", restore: y === "restore", per: "once", plan: tierOf(first), pg: first, res: null };
    paintSet();
  }
  function sw(id, t, s, on, off) {
    return '<div class="pt-sw"><span class="pt-row-w"><span class="pt-row-t">' + esc(t) + '</span><span class="pt-row-s">' + esc(s) + "</span></span>" +
      '<label class="eswitch"><input type="checkbox" data-o="' + id + '"' + (on ? " checked" : "") + (off ? " disabled" : "") + ' aria-label="' + esc(t) + '"><span class="etrack"></span></label></div>';
  }
  var MK = { plan: "scriptorium", pages: [], lasts: "good", until: "", name: "" };
  function ownHTML() {
    var s = kept(), d = s.draft || {}, sh = SHEET, sym = esc(symbol());
    var price = function (k, p) {
      var dp = legacy(JSON.parse(JSON.stringify(d.prices || {}))), v = dp[k] && dp[k][p]; if (!(+v > 0)) v = sh.prices[k][p];
      return '<label class="pt-in pt-price-in"><i>' + sym + '</i><input type="number" inputmode="decimal" min="0" step="0.01" value="' + esc(Number(v).toFixed(2)) + '" data-price="' + k + "." + p + '" aria-label="' + esc(k === "one" ? L("Each page") : TNAME[k]) + '"></label>';
    };
    var chipK = function (id, label) {
      var on = TIER[id] ? MK.plan === id : (MK.plan === "pages" && MK.pages.indexOf(id) >= 0);
      return '<button type="button" class="pt-opt' + (on ? " pt-on" : "") + '" data-mk="' + id + '" aria-pressed="' + on + '">' + (on ? ICO.tick : "") + esc(label) + "</button>";
    };
    var made = s.made.slice().reverse().slice(0, 40).map(function (m) {
      return '<div class="pt-krow">' + disc(ICO.key, "pt-sm") + '<span class="pt-row-w"><span class="pt-row-t">' + esc(String(m["for"] || "")) + " · " + esc(whatOf(Array.isArray(m.opens) ? m.opens : [])) + '</span><span class="pt-row-s">' +
        esc((m.until ? L("until {d}", { d: said(m.until) }) : L("for good")) + " · " + said(String(m.made || "").slice(0, 10))) + "</span></span></div>";
    }).join("") || '<p class="pt-note">' + esc(L("No key made yet.")) + "</p>";
    return '<div class="pt-plaque pt-set pt-own"><div class="pt-head">' + disc(ICO.card) + '<span class="pt-hw"><p class="pt-eyebrow">' + esc(L("Only in your own copy")) + '</p><h2 class="pt-title">' + esc(L("Selling these pages")) + "</h2></span></div>" +
      '<p class="pt-note">' + esc(SHEET.selling ? L("This version sells the pages. Your own devices stay open while your owner key is on them.") : L("Nothing is sold yet: every page is open for everyone. Selling begins with a version of Ingenium that carries your prices and your ways to pay, when you say so.")) + "</p>" +
      sw("buyer", L("See Ingenium as a buyer"), L("Closes the paid pages on this device as a buyer would find them, until you turn it off or Ingenium starts again."), BUYER, false) +
      '<p class="pt-sub2">' + esc(L("Prices")) + '</p><table class="pt-table"><tr><th></th><th>' + esc(L("Once, to keep")) + "</th><th>" + esc(L("Each month")) + "</th></tr>" +
      "<tr><td>" + esc(L("Each page")) + "<small>" + esc(L("Any one page, on its own")) + "</small></td><td>" + price("one", "once") + "</td><td>" + price("one", "month") + "</td></tr>" +
      TIERS.map(function (tt) { return "<tr><td>" + esc(TNAME[tt]) + "<small>" + esc(L(TWHAT[tt]) + ": " + tsub(tt)) + "</small></td><td>" + price(tt, "once") + "</td><td>" + price(tt, "month") + "</td></tr>"; }).join("") + "</table>" +
      '<p class="pt-note">' + esc(L("Kept on this device, and used when you see Ingenium as a buyer. Buyers see the prices their version carries.")) + "</p>" +
      tiersEditHTML() +
      '<p class="pt-sub2">' + esc(L("Ways to pay")) + "</p>" +
      sw("keys", L("Keys you sign"), L("Made here with your owner key; checked on the buyer’s device, offline. Always on."), true, true) +
      sw("stores", L("The App Store, Google Play and the Amazon Appstore"), L("Needs your developer account in each store, the pages set up there for sale, and Ingenium’s apps wired to each store. Not ready yet."), false, true) +
      sw("web", L("Checkout on the web"), L("Card payments through a payment service you choose; you then send the buyer a key you signed."), !!d.web, false) +
      (d.web ? '<label class="pt-make pt-addr"><span>' + esc(L("Your checkout’s address")) + '</span><input class="pt-in" type="url" inputmode="url" placeholder="https://" value="' + esc(d.addr || "") + '" data-addr="1"></label>' : "") +
      (OWN && !ownerOf(OWN.kid) ? pubHTML() : "") + (OWN ? '<p class="pt-sub2">' + esc(L("Make a key")) + '</p><div class="pt-make"><span>' + esc(L("make|For")) + '</span><input class="pt-in" type="text" maxlength="80" placeholder="' + esc(L("Their name")) + '" value="' + esc(MK.name) + '" data-mkname="1">' +
      "<span>" + esc(L("make|Opens")) + '</span><span class="pt-opts">' + TIERS.map(function (tt) { return chipK(tt, TNAME[tt]); }).join("") + PAGES.map(function (p) { return chipK(p, name(p)); }).join("") + "</span>" +
      "<span>" + esc(L("make|Lasts")) + '</span><span class="pt-opts"><button type="button" class="pt-opt' + (MK.lasts === "good" ? " pt-on" : "") + '" data-lasts="good">' + (MK.lasts === "good" ? ICO.tick : "") + esc(L("For good")) + "</button>" +
      '<button type="button" class="pt-opt' + (MK.lasts === "until" ? " pt-on" : "") + '" data-lasts="until">' + (MK.lasts === "until" ? ICO.tick : "") + esc(L("Until a date")) + "</button>" +
      (MK.lasts === "until" ? '<input class="pt-in pt-date" type="date" min="' + day() + '" value="' + esc(MK.until) + '" data-mkuntil="1" aria-label="' + esc(L("Until a date")) + '">' : "") + "</span></div>" +
      '<div class="pt-keys"><button type="button" class="btn primary" data-own="sign">' + esc(L("Sign the key")) + "</button>" +
      '<button type="button" class="btn" data-own="made" aria-expanded="' + MADE_OPEN + '">' + esc(L("Keys you have made")) + "</button></div>" +
      (MADE_OPEN ? '<div class="pt-klist">' + made + "</div>" : "") +
      '<div class="pt-keys pt-quiet"><button type="button" class="btn ghost" data-own="forget">' + esc(L("Remove my owner key from this device")) + "</button></div>" : ownKeyHTML()) + "</div>";
  }
  /* 4.12: the owner key's own block, in Selling these pages until the owner key is on this device (her words, 30 December 2026:
     "I don't have the owner's key for Ingenium so I still can't see the selling switch, I want that fixed") */
  function ownKeyHTML() {
    /* its state, then two actions as tiles of their own, each with room around it (her words, 31 December 2026: "The \"Make my
       owner key\" and \"Bring my owner key\" buttons are too close to each other and the \"Not on this device yet\" card. Please fix
       that and reshape or redesign them") */
    var act = function (id, ico, title, line) {
      return '<button type="button" class="pt-row pt-ownact" data-own="' + id + '">' + disc(ico) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L(title)) +
        '</span><span class="pt-row-s">' + esc(L(line)) + "</span></span>" + ICO.chev + "</button>";
    };
    return '<p class="pt-sub2">' + esc(L("Your owner key")) + "</p>" +
      '<div class="pt-ownkey"><div class="pt-got pt-ownnone">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Not on this device yet")) + '</span><span class="pt-row-s">' +
      esc(L("Keys for buyers are signed with your owner key. Make it here, or bring in the one you keep.")) + "</span></span></div>" +
      '<div class="pt-ownacts">' + act("newkey", ICO.key, "Make my owner key", "A new key, locked with a password you choose") +
      act("bring", ICO.file, "Bring in my owner key", "The key file you already keep") + "</div></div>" +
      '<p class="pt-note pt-ownfoot">' + esc(L("Your owner key is a file that only you keep, locked with a password you choose. Ingenium never sends it anywhere. The version of Ingenium that begins selling carries its public part, so the keys you sign open the pages on your buyers’ devices.")) + "</p>";
  }
  /* 4.12: make the owner key here: a password of at least twelve characters, written twice; the app's own permissions core makes
     and seals the key; it is kept on this device and saved as a file for her to keep */
  function makeOwnerKey() {
    if (!W.PermitCore || !PermitCore.makeKey || !PermitCore._ || typeof W.modalOpen !== "function") { toast(L("This device would not keep the change.")); return; }
    var box = null;
    try { box = W.modalOpen('<div class="pt-root pt-pwask pt-mkown"><h3></h3><p class="small muted"></p><input class="pt-in pt-pw2" type="password" autocomplete="new-password"><input class="pt-in pt-pw2b" type="password" autocomplete="new-password"><div class="pt-keys"><button type="button" class="btn primary" data-pw="go"></button><button type="button" class="btn ghost" data-pw="no"></button></div></div>'); } catch (e) { box = null; }
    if (!box) return;
    box.querySelector("h3").textContent = L("Make your owner key");
    box.querySelector("p").textContent = L("Choose a password of at least twelve characters. It locks your key file; no one can open the key without it, and no one can give it back to you.");
    var a = box.querySelector(".pt-pw2"), b = box.querySelector(".pt-pw2b"), go = box.querySelector('[data-pw="go"]'), no = box.querySelector('[data-pw="no"]');
    a.setAttribute("aria-label", L("A password for your owner key")); a.placeholder = L("A password for your owner key");
    b.setAttribute("aria-label", L("The same password again")); b.placeholder = L("The same password again");
    go.textContent = L("Make the key"); no.textContent = L("Cancel");
    var busy = false;
    function end() { try { W.closeModal(); } catch (e) { } }
    no.onclick = end;
    go.onclick = function () {
      if (busy) return;
      var v = a.value, v2 = b.value;
      if (v.length < 12) { toast(L("The password needs at least twelve characters.")); try { a.focus(); } catch (e) { } return; }
      if (v !== v2) { toast(L("The two passwords are not the same.")); b.value = ""; try { b.focus(); } catch (e) { } return; }
      busy = true; go.disabled = true;
      PermitCore.makeKey(v).then(function (sealed) {
        return PermitCore.openKey(sealed, v).then(function (key) {
          a.value = ""; b.value = "";
          return PermitCore._.put(REC, sealed).then(function () {
            OWN = sealed; SIGNER = key; SIGNER_AT = Date.now();
            var fname = "ingenium-owner-key-" + day() + ".json", text = JSON.stringify(sealed, null, 1);
            var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
            return saved.then(function () {
              end(); toast(L("Your owner key is made and kept on this device. Its file is saved ({file}): keep it somewhere safe, with its password.", { file: fname })); after(); paintSet();
            });
          });
        });
      }).then(null, function () { busy = false; go.disabled = false; toast(L("This device would not keep the change.")); });
    };
    [a, b].forEach(function (x) { x.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go.click(); } }); });
    try { a.focus(); } catch (e) { }
  }
  /* 4.12: the public part of an owner key this version does not carry yet: its id and public key, in a file she can give to whoever
     builds the version that begins selling (nothing secret is in it) */
  function pubHTML() {
    return '<p class="pt-sub2">' + esc(L("Your owner key")) + "</p>" +
      '<div class="pt-ownkey"><div class="pt-got">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Your owner key is on this device")) + '</span><span class="pt-row-s">' +
      esc(L("Its public part ({kid}) is not yet in this version. The version of Ingenium that begins selling must carry it, so the keys you sign open the pages on your buyers’ devices.", { kid: String(OWN.kid || "").slice(0, 10) })) + "</span></span></div>" +
      '<div class="pt-ownacts pt-one"><button type="button" class="pt-row pt-ownact" data-own="pub">' + disc(ICO.file) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Save its public part")) +
      '</span><span class="pt-row-s">' + esc(L("A small file to give to whoever builds the version that sells")) + "</span></span>" + ICO.chev + "</button></div></div>";
  }
  function savePub() {
    if (!OWN) return;
    var f = { kind: "ingenium-owner-public", v: 1, kid: OWN.kid, jwk: OWN.pub, made: OWN.made || null };
    var fname = "ingenium-owner-public-" + day() + ".json", text = JSON.stringify(f, null, 1);
    var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
    saved.then(function () { toast(L("The public part of your owner key is saved ({file}).", { file: fname })); });
  }
  /* her tiers, set by her: each tier's name and line, and where each page opens (free, or the first tier that brings it) */
  function tiersEditHTML() {
    var R = ["I", "II", "III"];
    return '<p class="pt-sub2">' + esc(L("Your tiers")) + "</p>" + '<div class="pt-tedit">' + TIERS.map(function (t, i) {
      return '<label class="pt-trow"><span class="pt-tnum">' + R[i] + '</span><input class="pt-in pt-tname" type="text" maxlength="24" data-tname="' + t + '" value="' + esc(TNAME[t]) + '" aria-label="' + esc(L("The name of tier {n}", { n: R[i] })) + '">' +
        '<input class="pt-in pt-twhat" type="text" maxlength="48" data-twhat="' + t + '" value="' + esc(TWHAT[t]) + '" aria-label="' + esc(L("What tier {n} brings", { n: R[i] })) + '"></label>';
    }).join("") + "</div>" +
      '<p class="pt-sub2">' + esc(L("Where each page opens")) + "</p>" + '<div class="pt-where">' + PAGES.map(function (p) {
        return '<div class="pt-wrow">' + disc(icon(p), "pt-sm") + '<span class="pt-wname">' + esc(name(p)) + '</span><span class="seg pt-wseg" role="radiogroup" aria-label="' + esc(L("Where {page} opens", { page: name(p) })) + '">' +
          ["free"].concat(TIERS).map(function (t) { var on = FIRST[p] === t;
            return '<button type="button" class="seg-btn' + (on ? " on" : "") + '" role="radio" aria-checked="' + on + '" data-where="' + p + "." + t + '">' + esc(t === "free" ? L("tier|Free") : TNAME[t]) + "</button>"; }).join("") + "</span></div>";
      }).join("") + "</div>" +
      '<p class="pt-note">' + esc(L("Each tier brings everything in the one before it. Your tiers are kept on this device as your draft; the version that begins selling carries them.")) + "</p>" +
      '<div class="pt-keys pt-quiet"><button type="button" class="btn ghost" data-own="tiersreset">' + esc(L("Back to the suggested tiers")) + "</button></div>";
  }
  /* a name or line written: the room is drawn again a moment later, once the cursor has reached the field it was going to (Tab), so it stays there */
  function later() { setTimeout(function () { after(); paintSet(); }, 0); }
  function tiersDraft(fn) { var s = kept(); s.draft = s.draft || { prices: JSON.parse(JSON.stringify(SHEET.prices)), web: !!SHEET.ways.web, addr: SHEET.web || "" };
    s.draft.tiers = s.draft.tiers || { first: {}, names: {}, lines: {} }; fn(s.draft.tiers); keep(s); setUp(); }
  function draft(fn) { var s = kept(); s.draft = s.draft || { prices: JSON.parse(JSON.stringify(SHEET.prices)), web: !!SHEET.ways.web, addr: SHEET.web || "" }; s.draft.prices = legacy(s.draft.prices); fn(s.draft); keep(s); }
  function ownClick(e) {
    var wh = e.target.closest("[data-where]");
    if (wh) { var pw = wh.getAttribute("data-where").split("."); tiersDraft(function (d) { d.first[pw[0]] = pw[1]; }); after(); paintSet(); return; }
    var t = e.target, mk = t.closest("[data-mk]"), la = t.closest("[data-lasts]"), b = t.closest("[data-own]");
    if (mk) {
      var id = mk.getAttribute("data-mk");
      if (TIER[id]) { MK.plan = id; MK.pages = []; }
      else { if (MK.plan !== "pages") { MK.plan = "pages"; MK.pages = []; } var i = MK.pages.indexOf(id); if (i >= 0) MK.pages.splice(i, 1); else MK.pages.push(id); }
      paintSet(); return;
    }
    if (la) { MK.lasts = la.getAttribute("data-lasts"); paintSet(); return; }
    if (!b) return;
    var w = b.getAttribute("data-own");
    if (w === "made") { MADE_OPEN = !MADE_OPEN; paintSet(); return; }
    if (w === "sign") { sign(); return; }
    if (w === "newkey") { makeOwnerKey(); return; }
    if (w === "tiersreset") { var s0 = kept(); if (s0.draft) { delete s0.draft.tiers; keep(s0); } setUp(); after(); paintSet(); return; }
    if (w === "pub") { savePub(); return; }
    if (w === "bring") {   /* the same sheet as I have a key: it reads an owner key file and asks its password */
      var first = PAGES.filter(locked)[0] || "focus";
      SET = { view: "key", restore: false, per: "once", plan: tierOf(first), pg: first, res: null }; paintSet();
      try { $("ingPagesSet").scrollIntoView({ block: "start", behavior: "smooth" }); } catch (e) { }
      return;
    }
    if (w === "forget") {
      ask(L("Remove your owner key from this device?"), L("Your key file stays wherever you keep it, and you can bring it back at any time."), L("Remove"), L("Keep it")).then(function (yes) {
        if (!yes) return;
        PermitCore._.put(REC, null).then(function () { OWN = null; SIGNER = null; BUYER = false; toast(L("Your owner key is no longer on this device.")); after(); }, function () { toast(L("This device would not keep the change.")); });
      });
    }
  }
  D.addEventListener("change", function (e) {
    var t = e.target; if (!t || !t.closest || !t.closest(".pt-own")) return;
    var o = t.getAttribute("data-o");
    if (o === "buyer") { BUYER = !!t.checked && (!!OWN || !SHEET.selling); after(); return; }
    if (o === "web") { draft(function (d) { d.web = !!t.checked; }); paintSet(); return; }
    if (t.hasAttribute("data-price")) {
      var p = t.getAttribute("data-price").split("."), v = Math.round(parseFloat(t.value) * 100) / 100;
      if (v > 0 && v < 100000) draft(function (d) { d.prices[p[0]][p[1]] = v; }); else t.value = Number(sheet().prices[p[0]][p[1]]).toFixed(2);
      return;
    }
    if (t.hasAttribute("data-addr")) {
      var u = String(t.value || "").trim();
      if (u && !/^https:\/\/[^\s"<>]+$/i.test(u)) { toast(L("Write the address of your checkout, beginning with https://.")); return; }
      draft(function (d) { d.addr = u; }); return;
    }
    if (t.hasAttribute("data-mkuntil")) { MK.until = t.value; return; }
    if (t.hasAttribute("data-tname")) { var tn = t.getAttribute("data-tname"), vn = String(t.value || "").trim().slice(0, 24); if (vn) tiersDraft(function (d) { d.names[tn] = vn; }); later(); return; }
    if (t.hasAttribute("data-twhat")) { var tw = t.getAttribute("data-twhat"), vw = String(t.value || "").trim().slice(0, 48); if (vw) tiersDraft(function (d) { d.lines[tw] = vw; }); later(); return; }
  });
  D.addEventListener("input", function (e) { var t = e.target; if (t && t.hasAttribute && t.hasAttribute("data-mkname")) MK.name = t.value; });
  function rid() { var u = new Uint8Array(9); W.crypto.getRandomValues(u); return b64u(u); }
  function signer() {
    if (SIGNER && Date.now() - SIGNER_AT < 15 * 60 * 1000) return Promise.resolve(SIGNER);
    return new Promise(function (res) {
      var box = null;
      try { box = W.modalOpen('<div class="pt-root pt-pwask"><h3></h3><p class="small muted"></p><input class="pt-in pt-pw2" type="password" autocomplete="current-password"><div class="pt-keys"><button type="button" class="btn primary" data-pw="go"></button><button type="button" class="btn ghost" data-pw="no"></button></div></div>'); } catch (e) { box = null; }
      if (!box) { res(null); return; }
      box.querySelector("h3").textContent = L("The password of your owner key");
      box.querySelector("p").textContent = L("Ingenium signs with your owner key. Its password never leaves this device.");
      var inp = box.querySelector(".pt-pw2"), go = box.querySelector('[data-pw="go"]'), no = box.querySelector('[data-pw="no"]');
      inp.setAttribute("aria-label", L("The password of your owner key"));
      go.textContent = L("Sign"); no.textContent = L("Cancel");
      var done = false;
      function end(v) { if (done) return; done = true; try { W.closeModal(); } catch (e) { } res(v); }
      function tryIt() {
        var v = inp.value; if (!v) return;
        PermitCore.openKey(OWN, v).then(function (k) { inp.value = ""; SIGNER = k; SIGNER_AT = Date.now(); end(k); }, function () { inp.value = ""; inp.focus(); toast(L("That password does not open the key.")); });
      }
      go.onclick = tryIt; no.onclick = function () { end(null); };
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); tryIt(); } });
      try { inp.focus(); } catch (e) { }
    });
  }
  function sign() {
    if (!OWN) return;
    var who = String(MK.name || "").trim().replace(/\s+/g, " ");
    if (!who) { toast(L("Write the name of the person the key is for.")); return; }
    var opens = TIER[MK.plan] ? TIER[MK.plan].slice() : PAGES.filter(function (p) { return MK.pages.indexOf(p) >= 0; });
    if (!opens.length) { toast(L("Choose what the key opens.")); return; }
    var until = MK.lasts === "until" ? MK.until : null;
    if (MK.lasts === "until" && (!ISO.test(until || "") || until < day())) { toast(L("Choose the day the key ends.")); return; }
    signer().then(function (k) {
      if (!k) return;
      var body = { n: rid(), "for": who.slice(0, 80), opens: opens, plan: MK.plan, from: day(), made: new Date().toISOString(), app: "ingenium" };
      if (until) body.until = until;
      return PermitCore.signWith(k, body).then(function (sig) {
        var file = { kind: KIND, v: 1, kid: OWN.kid, key: body, sig: sig };
        var fname = "ingenium-key-" + (who.normalize ? who.normalize("NFKD") : who).replace(/[\u0300-\u036f]/g, "").replace(/[^\w.-]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40) + "-" + day() + ".json";
        var text = JSON.stringify(file, null, 1);
        var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
        return saved.then(function () {
          var s = kept(); s.made.push({ "for": body["for"], opens: opens, until: until || null, made: body.made, n: body.n }); if (s.made.length > 200) s.made = s.made.slice(-200); keep(s);
          MK.name = ""; toast(L("The key for {name} is signed and saved ({file}). Give that file to {name}.", { name: body["for"], file: fname })); paintSet();
        });
      });
    }).then(null, function () { toast(L("This device would not keep the change.")); });
  }
  function download(n, text) {
    var a = D.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "application/json" })); a.download = n; D.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 4000);
  }
  function paintSet() {
    var room = $("rmP-settings-own"); if (!room) return;
    var w = $("ingPagesSet");
    if (!w) {
      w = D.createElement("div"); w.id = "ingPagesSet"; w.className = "pt-root";
      var h = room.querySelector(".rm-roomh");
      if (h && h.parentNode === room && h.nextSibling) room.insertBefore(w, h.nextSibling); else room.insertBefore(w, room.firstChild);
    }
    var f = unfocus(w), keepY = W.scrollY;
    var top = SET.view === "home" ? yoursHTML() : '<div class="pt-setsheet"></div>';
    w.innerHTML = top + ((OWN || (!SHEET.selling && MASTER())) ? ownHTML() : "");   /* Selling these pages: her master edition, or wherever her owner key is */
    if (SET.view !== "home") draw(w.querySelector(".pt-setsheet"), SET, "settings");
    refocus(w, f);
    if (Math.abs(W.scrollY - keepY) > 2) W.scrollTo(0, keepY);
  }

  /* ---------- after any change: the open page, and Settings ---------- */
  function after() { try { gate(activePage()); } catch (e) { } try { paintSet(); } catch (e) { } }
  function relang() {
    PAGES.forEach(function (p) { var sec = $("page-" + p), w = sec && sec.querySelector(".pt-root.pt-lockw"); if (w && VIEW[p]) draw(w, VIEW[p], "page"); });
    try { paintSet(); } catch (e) { }
  }
  function hook() {
    if (typeof W.go !== "function") return false;
    if (W.go.__ingPages) return true;
    var og = W.go;
    W.go = function (pg) { var r = og.apply(this, arguments); try { gate(pg); if (pg === "settings") setTimeout(paintSet, 40); } catch (e) { } return r; };
    Object.keys(og).forEach(function (k) { if (!(k in W.go)) W.go[k] = og[k]; });
    W.go.__ingPages = 1;
    return true;
  }
  function boot() {
    hook();
    try { if (W.IngLang && IngLang.skip) IngLang.skip(".pt-root"); } catch (e) { }   /* these sheets say their own words in the language chosen */
    W.addEventListener("ing-lang", function () { setTimeout(relang, 30); });
    D.addEventListener("click", function (e) { if (e.target && e.target.closest && e.target.closest("#rmBar-settings")) setTimeout(paintSet, 40); }, true);
    recheck(); ownerLoad(); paintSet();
    /* a monthly key that ends while the app stays open closes its pages at the next look */
    D.addEventListener("visibilitychange", function () { if (!D.hidden) after(); });
  }
  W.IngPages = {
    state: function () { return { selling: !!SHEET.selling, buyer: BUYER, owner: !!OWN, keys: kept().keys.length, open: PAGES.filter(function (p) { return !locked(p); }), ready: READY.keys && READY.owner }; },
    locked: locked, check: check, paint: after
  };
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", function () { setTimeout(boot, 0); }); else setTimeout(boot, 0);
})();

try{(window.__ingParts=window.__ingParts||{})["p469"]="ok";}catch(_){}

</script>
