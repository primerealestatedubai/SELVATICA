import re
p='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/artifact_tpl.html'
s=open(p).read()

# ---------- CSS A: brand / ui (intro and stats removed)
a=s.index("/* Brand, headline block and numbers")
b=s.index("/* Level card: right side")
cssA='''/* Brand (the headline text and the numbers are gone: the Selvatica logo now sits in the filter panel) */
#ui { position: absolute; inset: 0; pointer-events: none; z-index: 3; --ps: 1; }   /* above the plan renders (z-index 1 and 2), so the logo is never covered; --ps scales the two panels (set from script) */
#brand { position: absolute; left: clamp(28px, 5.5vw, 96px); top: max(24px, env(safe-area-inset-top, 0px)); width: clamp(84px, 8.5vw, 128px); height: auto; display: block; }
#brand { transition: filter .8s ease; }
#ui.white #brand { filter: brightness(0.16) contrast(1.1); }   /* the cream logo would vanish on the white plan */
@media (max-aspect-ratio: 1/1) { #brand { width: 68px; left: max(18px, env(safe-area-inset-left, 0px)); } }

'''
s=s[:a]+cssA+s[b:]

# ---------- CSS B: panels (from the level card up to the back button block)
a=s.index("/* Level card: right side")
b=s.index("/* Back button: a glass pill")
cssB=r'''/* The two glass panels: laid out on a 1600 x 900 canvas like the design, then scaled with --ps so they fit any window. Grey tones for now; the status colours are variables so they can be set later. */
:root { --st-available: #eef0f3; --st-reserved: #aab1bc; --st-sold: #6f7783; }
.panel { position: absolute; top: calc(50% - 346px * var(--ps)); pointer-events: auto; color: var(--cream); font-family: var(--font-body); border-radius: 16px;
  background: linear-gradient(180deg, rgba(92, 100, 112, .46), rgba(54, 60, 71, .40)); border: 1px solid rgba(255, 255, 255, .22);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .24), 0 26px 60px rgba(var(--shade), .38);
  -webkit-backdrop-filter: blur(20px) saturate(.8) brightness(.96); backdrop-filter: blur(20px) saturate(.8) brightness(.96);
  transform: scale(var(--ps)); transition: opacity .45s ease, transform .6s ease; }
#ui.hide .panel { opacity: 0; pointer-events: none; transform: scale(var(--ps)) translateY(12px); }
#filters { left: max(28px, 2.6vw); width: 365px; padding: 16px 22px 16px; transform-origin: 0 0; }
#card { right: max(28px, 2vw); width: 560px; padding: 16px 22px 18px; transform-origin: 100% 0; }
#logo { display: block; width: 236px; height: auto; margin: 2px auto 6px; }
.f-g { margin-top: 12px; }
.f-g h4 { margin: 0 0 7px; font: 500 14px/1.2 var(--font-body); letter-spacing: .01em; color: var(--cream); }
.f-chips { display: flex; gap: 7px; }
.f-chip { flex: 1 1 0; min-width: 0; padding: 8px 3px; border-radius: 9px; font: 500 12px/1 var(--font-body); color: var(--cream); background: rgba(255, 255, 255, .07); border: 1px solid rgba(255, 255, 255, .30); cursor: pointer; white-space: nowrap; transition: background .2s ease, border-color .2s ease, opacity .2s ease; }
.f-chip:hover:not(:disabled) { background: rgba(255, 255, 255, .17); }
.f-chip[aria-pressed="true"] { background: rgba(255, 255, 255, .34); border-color: rgba(255, 255, 255, .8); color: #fff; box-shadow: inset 0 1px 0 rgba(255, 255, 255, .3); }
.f-chip:disabled { opacity: .3; cursor: default; }
.f-chip i { font-style: normal; opacity: .72; }
.f-chip.ic { display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 9px 3px; }
.f-chip svg { width: 18px; height: 18px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
.f-floor { display: flex; gap: 7px; align-items: stretch; }
.f-arrow { flex: none; width: 34px; border-radius: 9px; background: rgba(255, 255, 255, .07); border: 1px solid rgba(255, 255, 255, .30); color: var(--cream); cursor: pointer; padding: 0; display: flex; align-items: center; justify-content: center; }
.f-arrow:hover { background: rgba(255, 255, 255, .17); }
.f-arrow svg { width: 14px; height: 14px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.f-sel { position: relative; flex: 1; }
.f-sel select { appearance: none; -webkit-appearance: none; width: 100%; box-sizing: border-box; padding: 9px 30px 9px 12px; border-radius: 9px; font: 500 12.5px/1.2 var(--font-body); color: var(--cream); text-align: center; text-align-last: center; background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .36); cursor: pointer; }
.f-sel select option { color: #222; }
.f-sel svg { position: absolute; right: 11px; top: 50%; width: 12px; height: 12px; margin-top: -6px; pointer-events: none; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; color: var(--cream); }
#matchBtn { margin-top: 16px; width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px; padding: 14px 10px; border-radius: 999px; cursor: pointer; font: 500 14.5px/1 var(--font-body); color: #fff; white-space: nowrap;
  background: linear-gradient(180deg, rgba(196, 204, 214, .46), rgba(128, 138, 152, .40)); border: 1px solid rgba(255, 255, 255, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .3), 0 10px 24px rgba(var(--shade), .26); transition: background .25s ease, border-color .25s ease; }
#matchBtn:hover { background: linear-gradient(180deg, rgba(214, 222, 232, .56), rgba(146, 156, 170, .48)); }
#matchBtn.on { background: linear-gradient(180deg, rgba(238, 243, 250, .66), rgba(172, 182, 196, .56)); border-color: #fff; }
#matchBtn svg { width: 19px; height: 19px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
#matchBtn .slash { opacity: 0; stroke-dasharray: 26; stroke-dashoffset: 26; transition: opacity .2s ease, stroke-dashoffset .35s ease; }
#matchBtn.on .slash { opacity: 1; stroke-dashoffset: 0; }
#resetBtn { display: flex; align-items: center; gap: 8px; margin: 11px auto 0; padding: 4px 8px; background: none; border: 0; cursor: pointer; font: 500 13px/1 var(--font-body); color: var(--cream-dim); }
#resetBtn:hover { color: #fff; }
#resetBtn svg { width: 16px; height: 16px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
#matchBtn:focus-visible, .f-chip:focus-visible, .f-arrow:focus-visible, .f-sel select:focus-visible, #resetBtn:focus-visible, #exBtn:focus-visible, #req:focus-visible, #viewsw button:focus-visible, #fToggle:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }

.c-top { display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; }
.c-top h2 { margin: 0; font: 500 31px/1.1 var(--font-display); letter-spacing: .005em; padding: 0 22px 5px 0; border-bottom: 1px solid rgba(255, 255, 255, .55); }
#cNum { font-variant-numeric: lining-nums tabular-nums; }
#cNum.tick { animation: roll .16s cubic-bezier(.2, .9, .3, 1); display: inline-block; }
#cAvail { font: 500 14px/1 var(--font-body); color: #fff; padding-bottom: 7px; white-space: nowrap; }
#cNote { margin: 14px 0 4px; font: 400 13px/1.6 var(--font-body); color: var(--cream-dim); max-width: 36ch; }
#cNote b { display: block; margin-top: 10px; font: 500 10px/1 var(--font-body); letter-spacing: .16em; text-transform: uppercase; color: var(--cream-dim); }
#cBody[hidden], #cNote[hidden] { display: none; }
.c-mapwrap { margin: 12px auto 0; width: 410px; }
.c-mapgrid { display: grid; grid-template-columns: 74px minmax(0, 1fr) 74px; align-items: stretch; }
.c-side { position: relative; transition: opacity .3s ease; }
.c-side .in { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); display: flex; flex-direction: column; align-items: center; gap: 8px; white-space: nowrap; }
.c-side span { font: 500 11px/1 var(--font-body); letter-spacing: .02em; color: var(--cream); }
.c-side svg { display: block; overflow: visible; fill: none; stroke: rgba(244, 234, 214, .9); stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.c-side.r svg { stroke-width: 1.86; }
.c-side .n { position: absolute; right: 8px; top: 2px; display: flex; flex-direction: column; align-items: center; gap: 3px; font: 500 11px/1 var(--font-body); color: var(--cream); }
.c-mapwrap.noplan .c-side { opacity: 0; }
.c-map { position: relative; aspect-ratio: 1020 / 741; }
.c-map svg { position: absolute; inset: 0; width: 100%; height: 100%; display: block; overflow: visible; filter: drop-shadow(0 0 5px rgba(244, 234, 214, .30)); transition: opacity .3s ease; }
.c-map.empty svg { opacity: .10; }
.c-map:not(.empty) .u { pointer-events: all; cursor: pointer; }
#ui.hide .u { pointer-events: none !important; }
#popUse { pointer-events: none; opacity: 0; transform-box: fill-box; transform-origin: center; transform: scale(1);
  transition: transform .3s cubic-bezier(.2, .8, .2, 1), opacity .22s ease, filter .3s ease; }
#popUse.on { opacity: 1; transform: translateY(-5px) scale(1.075); filter: brightness(1.2) drop-shadow(0 7px 8px rgba(6, 11, 19, .5)); }
.u { transition: opacity .3s ease; }
.u path { fill: rgba(244, 234, 214, .24); stroke: rgba(244, 234, 214, .94); stroke-width: 8; stroke-linejoin: round; transition: fill .25s ease, stroke .25s ease; }
.u text { fill: var(--cream); font: 600 46px var(--font-display); text-anchor: middle; dominant-baseline: central; pointer-events: none; }
.u.sold path { fill: url(#hatch); stroke: rgba(244, 234, 214, .4); }
.u.sold text { fill: rgba(244, 234, 214, .5); }
.u.reserved path { fill: rgba(244, 234, 214, .10); stroke-dasharray: 26 16; stroke: rgba(244, 234, 214, .8); }
.u.reserved text { fill: rgba(244, 234, 214, .78); }
.u.dim { opacity: .28; }
.u.sel path { fill: rgba(255, 255, 255, .56); stroke: #fff; }
.u.sel text { fill: #1d242c; }
.c-legend { display: flex; justify-content: center; gap: 18px; margin-top: 8px; font: 500 10px/1 var(--font-body); letter-spacing: .06em; color: var(--cream-dim); }
.c-legend span { display: inline-flex; align-items: center; gap: 6px; }
.sw { display: inline-block; width: 9px; height: 9px; border-radius: 2px; border: 1px solid rgba(244, 234, 214, .9); background: rgba(244, 234, 214, .30); }
.sw.rs { border-style: dashed; background: rgba(244, 234, 214, .10); }
.sw.sd { border-color: rgba(244, 234, 214, .4); background: repeating-linear-gradient(135deg, rgba(244, 234, 214, .45) 0 1px, transparent 1px 3px); }
#uTable { margin-top: 10px; width: 100%; border-collapse: collapse; table-layout: fixed; font: 500 11px/1 var(--font-body); }
#uTable th { text-align: left; font-weight: 500; color: var(--cream-dim); padding: 0 4px 7px; border-bottom: 1px solid rgba(255, 255, 255, .20); white-space: nowrap; }
#uTable td { padding: 0 4px; height: 20px; white-space: nowrap; font-variant-numeric: tabular-nums; }
#uTable tbody tr { cursor: pointer; transition: background .15s ease, opacity .25s ease; }
#uTable tbody tr:hover { background: rgba(255, 255, 255, .09); }
#uTable tbody tr.sel { background: rgba(255, 255, 255, .19); }
#uTable tbody tr.dim { opacity: .3; }
.st { display: inline-flex; align-items: center; gap: 6px; }
.st::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--st-c); box-shadow: 0 0 0 1px rgba(255, 255, 255, .25); }
tr.available { --st-c: var(--st-available); } tr.reserved { --st-c: var(--st-reserved); } tr.sold { --st-c: var(--st-sold); }
#res { display: grid; grid-template-columns: minmax(0, 1fr) 262px; gap: 18px; margin-top: 11px; padding-top: 12px; border-top: 1px solid rgba(255, 255, 255, .20); }
#rName { margin: 0; font: 500 20px/1.1 var(--font-display); }
#rPrice { margin: 7px 0 0; font: 500 27px/1 var(--font-display); font-variant-numeric: lining-nums; }
#rPpm { margin: 5px 0 0; font: 400 11px/1 var(--font-body); color: var(--cream-dim); }
#rRows { list-style: none; margin: 10px 0 0; padding: 0; display: grid; gap: 7px; }
#rRows li { display: flex; align-items: center; gap: 10px; font: 400 11.5px/1.1 var(--font-body); }
#rRows svg { width: 18px; height: 18px; flex: none; fill: none; stroke: var(--cream); stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; opacity: .9; }
#exBtn { position: relative; display: block; width: 100%; aspect-ratio: 16 / 9; padding: 0; border-radius: 10px; overflow: hidden; cursor: pointer; border: 1px solid rgba(255, 255, 255, .34); background: #2a2f36; color: #fff; align-self: end; }
#exBtn img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .5s ease; }
#exBtn:hover img { transform: scale(1.03); }
#exBtn::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0, 0, 0, 0) 45%, rgba(8, 12, 18, .62)); pointer-events: none; }
#exBtn .lbl { position: absolute; left: 12px; right: 10px; bottom: 10px; z-index: 1; display: flex; align-items: center; gap: 9px; font: 500 13px/1 var(--font-body); text-align: left; text-shadow: 0 1px 8px rgba(0, 0, 0, .5); }
#exBtn .play { width: 26px; height: 26px; flex: none; }
#exBtn .play circle { fill: rgba(255, 255, 255, .22); stroke: #fff; stroke-width: 1.5; }
#exBtn .play path { fill: #fff; }
#exBtn.na { cursor: default; }
#exBtn.na:hover img { transform: none; }
#req { position: absolute; z-index: 4; right: max(28px, 2vw); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); padding: 12px 22px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 13.5px/1 var(--font-body); letter-spacing: .01em; color: #fff; white-space: nowrap;
  background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .8); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); transition: opacity .45s ease, background .2s ease; }
#req:hover { background: rgba(255, 255, 255, .24); }
#ui.hide #req, #ui.hide #viewsw, #ui.hide #fToggle { opacity: 0; pointer-events: none; }
#viewsw { position: absolute; z-index: 4; left: 50%; bottom: max(26px, env(safe-area-inset-bottom, 0px)); transform: translateX(-50%); display: flex; gap: 2px; padding: 5px; border-radius: 999px; pointer-events: auto; transition: opacity .45s ease;
  background: linear-gradient(180deg, rgba(40, 48, 58, .62), rgba(24, 30, 38, .56)); border: 1px solid rgba(255, 255, 255, .30); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .22), 0 10px 30px rgba(var(--shade), .34);
  -webkit-backdrop-filter: blur(14px) saturate(1.2); backdrop-filter: blur(14px) saturate(1.2); }
#viewsw button { min-width: 94px; padding: 12px 20px; background: none; border: 0; border-radius: 999px; cursor: pointer; font: 500 15px/1 var(--font-body); color: var(--cream-dim); transition: background .25s ease, color .25s ease; }
#viewsw button:hover { color: #fff; }
#viewsw button[aria-pressed="true"] { color: #fff; background: linear-gradient(180deg, rgba(255, 255, 255, .34), rgba(255, 255, 255, .16)); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .4); }
#fToggle { display: none; }

'''
s=s[:a]+cssB+s[b:]

# ---------- CSS C: the two @media blocks that styled the old card
a=s.index("@media (max-height: 720px) and (min-aspect-ratio: 1/1) { .c-mapgrid")
b=s.index("/* Top view: the plan renders")
cssC='''@media (max-aspect-ratio: 1/1) {                /* portrait: no scaled panels; the filters open from a button, the card is a compact strip along the bottom */
  #fToggle { display: block; position: absolute; z-index: 4; left: calc(max(18px, env(safe-area-inset-left, 0px)) + 86px); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); padding: 10px 16px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 12px/1 var(--font-body); color: #fff;
    background: rgba(255, 255, 255, .10); border: 1px solid rgba(255, 255, 255, .7); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); transition: opacity .45s ease; }
  #req { right: max(18px, env(safe-area-inset-right, 0px)); padding: 10px 14px; font-size: 12px; }
  .panel { transform: none; top: auto; }
  #ui.hide .panel { transform: translateY(12px); }
  #filters { display: none; left: max(18px, env(safe-area-inset-left, 0px)); right: max(18px, env(safe-area-inset-right, 0px)); width: auto; top: calc(max(24px, env(safe-area-inset-top, 0px)) + 56px); bottom: auto; max-height: calc(100% - 130px); overflow: auto; }
  #filters.open { display: block; }
  #card { left: max(18px, env(safe-area-inset-left, 0px)); right: max(18px, env(safe-area-inset-right, 0px)); bottom: calc(max(18px, env(safe-area-inset-bottom, 0px)) + 58px); width: auto; padding: 14px 16px 14px; transform-origin: 50% 100%; }
  #uTable, .c-side, #rRows li:nth-child(n+3) { display: none; }
  .c-top h2 { font-size: 26px; }
  .c-mapwrap { width: 150px; margin: 0; }
  #cBody { display: grid; grid-template-columns: 150px minmax(0, 1fr); column-gap: 14px; row-gap: 10px; align-items: center; margin-top: 12px; }
  #cBody[hidden] { display: none; }
  .c-legend { display: none; }
  #res { display: contents; }
  #res > div { grid-column: 1 / -1; grid-row: 2; display: flex; align-items: baseline; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
  #rName { font-size: 17px; } #rPrice { margin: 0; font-size: 20px; } #rPpm, #rRows { display: none; }
  #exBtn { grid-column: 2; grid-row: 1; }
  #viewsw { bottom: max(14px, env(safe-area-inset-bottom, 0px)); } #viewsw button { min-width: 0; padding: 10px 14px; font-size: 13px; }
}

'''
s=s[:a]+cssC+s[b:]

# ---------- availability overlay CSS: only the matching units are shaded
a=s.index("#availSvg .row:hover rect.ok")
b=s.index("@media (prefers-reduced-motion: reduce) { #tower, #availSvg")
cssD='''#availSvg .row:hover rect.ok { fill-opacity: .34; }
#availSvg rect.off { display: none; }
#availSvg .hit { fill: transparent; pointer-events: all; }
'''
s=s[:a]+cssD+s[b:]
s=s.replace("#availSvg rect.ok { fill: rgb(70, 214, 120); fill-opacity: .15; stroke: rgba(190, 255, 215, .38); }\n","#availSvg rect.ok { fill: rgb(236, 241, 248); fill-opacity: .20; stroke: rgba(255, 255, 255, .55); }\n")
s=re.sub(r"#availSvg rect\.no \{[^\n]*\n","",s)
open(p,'w').write(s)
print('css ok')
