#!/usr/bin/env python3
"""Inventory pop-up (Project Explorer > Inventory): the "Inventory Matrix" of every residence, levels 7 to 35.

Data: the price list "Selvatica - Disponibilidad" of 15 Dec 2026 (76 units: 37 available at December prices, 39 reserved at
August prices) for this pop-up only; every other unit is shown as Sold / Not listed with its size only. Sizes, models and
the penthouse levels come from the brochure: typical floor A (levels 7, 8, 10, 11, 14, 15, 17, 19, 21, 22, 25, 26, 28, 31, 32)
and typical floor B (the other levels 9 to 30), Model A 62 m2 (units 04, 09), Model B 78 to 85 m2 (02, 03, 05, 07), Model C
110 to 115 m2 (01, 06, 08); Penthouse A (units 01, 03, 04 of levels 33 to 35) and Penthouse B (units 02, 05, 06: duplexes over
levels 34 and 35). Units 02, 05 and 06 of level 33 are not in the brochure: "Details unconfirmed".

The card: a header with the totals and a status bar, status and model filters, the matrix (one tile per residence: price and
size for the listed ones, size only for the others; a bar per level on the right), and a detail panel (status, model, price,
area, bedrooms, bathrooms, level, view, its place on the floor, the model's floor plan and an interior image, Explore
Residence). The arrow keys move through the matrix, Escape or a click outside closes it. window.openInventory() opens it.
Idempotent. Usage: apply_inventory.py <html files...>"""
import re, sys, os

LIST = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory_list.json")).read().strip()

CSS = r'''/* ---- Inventory pop-up (Project Explorer > Inventory): the inventory matrix of every residence and a detail panel (apply_inventory.py) ---- */
#ipop { padding: 20px; background: rgba(8, 16, 30, .12); -webkit-backdrop-filter: blur(5px); backdrop-filter: blur(5px); }
#ipop .iv-card { position: relative; flex: none; width: min(1560px, 96vw); height: min(900px, 94vh); box-sizing: border-box; display: flex; flex-direction: column; gap: 14px; padding: 20px 22px 20px 24px; border-radius: 24px; overflow: hidden;
  color: #eaf1fb; font-family: var(--font-body); background: radial-gradient(120% 80% at 0% 0%, rgba(58, 104, 168, .34), rgba(58, 104, 168, 0) 60%), radial-gradient(90% 70% at 100% 100%, rgba(40, 150, 120, .16), rgba(40, 150, 120, 0) 60%), linear-gradient(160deg, rgba(17, 33, 58, .95), rgba(8, 17, 33, .96));
  border: 1px solid rgba(160, 198, 255, .20); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .10), 0 40px 120px rgba(4, 10, 22, .55); transform: translateY(18px) scale(.985); transition: transform .45s cubic-bezier(.2, .8, .2, 1); }
#ipop .iv-card::before { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .5; background-image: linear-gradient(rgba(160, 200, 255, .045) 1px, transparent 1px), linear-gradient(90deg, rgba(160, 200, 255, .045) 1px, transparent 1px); background-size: 28px 28px; -webkit-mask-image: linear-gradient(180deg, #000, rgba(0, 0, 0, .2)); mask-image: linear-gradient(180deg, #000, rgba(0, 0, 0, .2)); }
#ipop.on .iv-card { transform: none; }
#ipop .iv-card > * { position: relative; }
.iv-head { display: flex; align-items: center; gap: 22px; flex: none; }
.iv-title { display: flex; flex-direction: column; gap: 7px; min-width: 0; }
.iv-title span { font: 500 10.5px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; color: rgba(190, 212, 240, .7); white-space: nowrap; }
.iv-title b { font: 500 34px/1 var(--font-display); letter-spacing: .01em; color: #fff; white-space: nowrap; }
.iv-kpis { margin-left: auto; display: flex; flex-direction: column; gap: 8px; min-width: 0; }
.iv-kpi-row { display: flex; gap: 6px; }
.iv-kpi { display: flex; align-items: center; gap: 10px; padding: 8px 16px 8px 12px; border-radius: 12px; background: rgba(255, 255, 255, .045); border: 1px solid rgba(255, 255, 255, .09); white-space: nowrap; }
.iv-kpi i { width: 10px; height: 10px; border-radius: 50%; flex: none; }
.iv-kpi div { display: flex; flex-direction: column; gap: 4px; }
.iv-kpi small { font: 500 10px/1 var(--font-body); letter-spacing: .16em; text-transform: uppercase; color: rgba(200, 216, 238, .66); }
.iv-kpi b { font: 500 22px/1 var(--font-body); color: #fff; font-variant-numeric: tabular-nums; }
.iv-kpi b em { font-style: normal; font-size: 12.5px; color: rgba(210, 224, 244, .62); margin-left: 6px; }
.iv-bar { display: flex; height: 4px; border-radius: 4px; overflow: hidden; background: rgba(255, 255, 255, .07); }
.iv-bar i { display: block; height: 100%; transition: width .9s cubic-bezier(.2, .8, .2, 1); width: 0; }
#ipop .x { position: static; flex: none; align-self: flex-start; width: 42px; height: 42px; background: rgba(255, 255, 255, .07); color: #eaf1fb; border: 1px solid rgba(255, 255, 255, .18); }
#ipop .x:hover { background: rgba(255, 255, 255, .16); }
.iv-dot-a { background: #3fd39a; box-shadow: 0 0 10px rgba(63, 211, 154, .7); } .iv-dot-r { background: #f2c14e; box-shadow: 0 0 10px rgba(242, 193, 78, .6); } .iv-dot-s { background: #8b9bb0; }
.iv-tools { display: flex; align-items: center; gap: 14px; flex: none; flex-wrap: wrap; }
.iv-seg { display: flex; padding: 3px; gap: 2px; border-radius: 999px; background: rgba(255, 255, 255, .05); border: 1px solid rgba(255, 255, 255, .10); }
.iv-seg button { padding: 8px 15px; border-radius: 999px; border: 0; background: none; cursor: pointer; font: 500 12.5px/1 var(--font-body); letter-spacing: .04em; color: rgba(214, 226, 242, .75); white-space: nowrap; transition: background .2s ease, color .2s ease; }
.iv-seg button:hover { color: #fff; }
.iv-seg button[aria-pressed="true"] { background: linear-gradient(180deg, rgba(84, 140, 210, .9), rgba(40, 92, 160, .9)); color: #fff; box-shadow: inset 0 1px 0 rgba(255, 255, 255, .25); }
.iv-tools .iv-lab { font: 500 10px/1 var(--font-body); letter-spacing: .2em; text-transform: uppercase; color: rgba(190, 210, 236, .55); }
.iv-shown { margin-left: auto; font: 500 12.5px/1 var(--font-body); color: rgba(214, 226, 242, .7); white-space: nowrap; }
.iv-shown b { color: #fff; font-weight: 500; }
.iv-body { flex: 1 1 auto; min-height: 0; display: flex; gap: 18px; }
.iv-mx { flex: 1 1 auto; min-width: 0; overflow: auto; border-radius: 16px; padding: 10px 10px 12px; background: rgba(4, 10, 22, .28); border: 1px solid rgba(255, 255, 255, .07); scrollbar-width: thin; scrollbar-color: rgba(255, 255, 255, .2) transparent; }
.iv-grid { display: grid; grid-template-columns: 54px repeat(9, minmax(66px, 1fr)) 58px; grid-auto-rows: minmax(16px, 1fr); gap: 3px 4px; height: 100%; min-height: 560px; min-width: 740px; box-sizing: border-box; }
.iv-grid .k { display: none; } .iv-grid.cmp .k { display: inline; } .iv-grid.cmp .f { display: none; }
.iv-grid.cmp .iv-t { font-size: 11px; gap: 4px; padding: 0 3px; } .iv-grid.tiny .iv-t.a em, .iv-grid.tiny .iv-t.r em { display: none; } .iv-grid.cmp .iv-t.dup small { letter-spacing: .08em; }
.iv-ch, .iv-lv, .iv-lb { display: flex; align-items: center; justify-content: center; font: 500 12.5px/1 var(--font-body); color: rgba(200, 216, 238, .6); font-variant-numeric: tabular-nums; transition: color .15s ease, background .15s ease; border-radius: 6px; }
.iv-ch { position: sticky; top: -10px; z-index: 2; padding: 4px 0 6px; letter-spacing: .08em; background: rgba(10, 20, 38, .92); }
.iv-ch:first-child, .iv-ch:last-child { font-size: 10px; letter-spacing: .18em; text-transform: uppercase; }
.iv-lv { justify-content: flex-start; gap: 6px; padding-left: 6px; font-size: 14px; color: #dbe6f4; }
.iv-lv small { font: 600 8.5px/1 var(--font-body); letter-spacing: .1em; color: #f2c14e; padding: 2px 4px; border-radius: 4px; border: 1px solid rgba(242, 193, 78, .45); }
.iv-ch.hot, .iv-lv.hot { color: #fff; background: rgba(120, 170, 255, .14); }
.iv-lb { gap: 5px; justify-content: flex-start; padding-left: 4px; }
.iv-lb i { display: flex; width: 26px; height: 5px; border-radius: 3px; overflow: hidden; background: rgba(255, 255, 255, .08); }
.iv-lb i s { display: block; height: 100%; text-decoration: none; }
.iv-lb i s.a { background: #3fd39a; } .iv-lb i s.r { background: #f2c14e; }
.iv-lb b { font-weight: 500; font-size: 11px; color: rgba(200, 216, 238, .6); }
.iv-t { position: relative; display: flex; align-items: center; justify-content: center; gap: 6px; min-width: 0; padding: 0 6px; border-radius: 7px; cursor: pointer; font: 500 11.5px/1 var(--font-body); white-space: nowrap; overflow: hidden; font-variant-numeric: tabular-nums;
  color: rgba(214, 226, 242, .5); background: rgba(255, 255, 255, .035); border: 1px solid rgba(255, 255, 255, .06); opacity: 0; transform: translateY(6px);
  transition: opacity .45s ease var(--d, 0s), transform .55s cubic-bezier(.2, .8, .2, 1) var(--d, 0s), background .18s ease, border-color .18s ease, box-shadow .18s ease, filter .18s ease; }
#ipop.on .iv-t { opacity: 1; transform: none; }
.iv-t:hover { background: rgba(255, 255, 255, .09); border-color: rgba(255, 255, 255, .22); color: #fff; transition-delay: 0s; }
.iv-t b { font-weight: 600; color: #fff; }
.iv-t em { font-style: normal; opacity: .78; }
.iv-t.a { color: #e6fff4; background: linear-gradient(180deg, rgba(38, 168, 118, .62), rgba(18, 112, 80, .62)); border-color: rgba(110, 232, 182, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .18), 0 0 14px rgba(46, 200, 140, .16); }
.iv-t.r { color: #fff6dc; background: linear-gradient(180deg, rgba(204, 160, 52, .58), rgba(150, 112, 30, .58)); border-color: rgba(250, 214, 120, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .16); }
.iv-t.a:hover, .iv-t.r:hover { filter: brightness(1.18); }
.iv-t.u { font-size: 10.5px; letter-spacing: .02em; color: rgba(200, 216, 238, .5); background: repeating-linear-gradient(135deg, rgba(255, 255, 255, .03) 0 6px, rgba(255, 255, 255, .06) 6px 12px); border-style: dashed; border-color: rgba(255, 255, 255, .14); }
.iv-t.n { cursor: default; background: none; border-color: transparent; color: rgba(200, 216, 238, .18); }
.iv-t.dup { flex-direction: column; gap: 5px; }
.iv-t.dup small { font: 600 8.5px/1 var(--font-body); letter-spacing: .18em; text-transform: uppercase; opacity: .75; }
.iv-t.big { font-size: 10.5px; }
.iv-t.dim { opacity: .16 !important; }
.iv-t.sel { outline: 2px solid #fff; outline-offset: 1px; z-index: 1; box-shadow: 0 0 0 5px rgba(140, 190, 255, .25), 0 0 22px rgba(140, 190, 255, .45); }
.iv-t:focus-visible { outline: 2px solid #9cc4ff; outline-offset: 1px; }
.iv-side { flex: none; width: 372px; min-height: 0; display: flex; flex-direction: column; gap: 11px; padding: 16px 18px 16px; box-sizing: border-box; border-radius: 18px; overflow: auto; scrollbar-width: thin;
  background: linear-gradient(180deg, rgba(255, 255, 255, .07), rgba(255, 255, 255, .03)); border: 1px solid rgba(255, 255, 255, .12); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .1); }
.iv-r1 { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }
.iv-r1 h3 { margin: 0; font: 500 27px/1.05 var(--font-display); color: #fff; }
.iv-r1 p { margin: 6px 0 0; font: 500 12.5px/1 var(--font-body); letter-spacing: .06em; color: rgba(200, 216, 238, .72); }
.iv-st { display: inline-flex; align-items: center; gap: 7px; padding: 7px 12px 7px 10px; border-radius: 999px; font: 500 12px/1 var(--font-body); white-space: nowrap; border: 1px solid; }
.iv-st i { width: 8px; height: 8px; border-radius: 50%; background: currentColor; box-shadow: 0 0 8px currentColor; }
.iv-st.a { color: #5ee3ad; border-color: rgba(94, 227, 173, .45); background: rgba(46, 200, 140, .12); }
.iv-st.r { color: #f4c95e; border-color: rgba(244, 201, 94, .45); background: rgba(242, 193, 78, .1); }
.iv-st.s, .iv-st.u { color: #a8b6c8; border-color: rgba(168, 182, 200, .35); background: rgba(168, 182, 200, .08); }
.iv-st.s i, .iv-st.u i { box-shadow: none; }
.iv-price { padding-bottom: 11px; border-bottom: 1px solid rgba(255, 255, 255, .12); }
.iv-price b { display: block; font: 500 34px/1 var(--font-display); color: #fff; font-variant-numeric: lining-nums; }
.iv-price b small { font: 500 13px/1 var(--font-body); letter-spacing: .1em; margin-right: 8px; color: rgba(200, 216, 238, .7); }
.iv-price span { display: block; margin-top: 7px; font: 400 12px/1.3 var(--font-body); color: rgba(200, 216, 238, .66); }
.iv-stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); }
.iv-stats div { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 2px 4px; text-align: center; }
.iv-stats div + div { border-left: 1px solid rgba(255, 255, 255, .12); }
.iv-stats svg { width: 22px; height: 22px; fill: none; stroke: #cfe0f6; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.iv-stats small { font: 500 9.5px/1 var(--font-body); letter-spacing: .12em; text-transform: uppercase; color: rgba(200, 216, 238, .6); }
.iv-stats b { font: 500 16px/1.1 var(--font-body); color: #fff; white-space: nowrap; }
.iv-stats b.sm { font-size: 12px; white-space: normal; }
.iv-h { display: flex; align-items: center; gap: 10px; margin: 2px 0 0; font: 500 10px/1 var(--font-body); letter-spacing: .22em; text-transform: uppercase; color: rgba(200, 216, 238, .66); }
.iv-h::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, rgba(255, 255, 255, .2), rgba(255, 255, 255, 0)); }
.iv-loc { position: relative; display: flex; align-items: center; gap: 12px; }
.iv-loc svg.pl { flex: 1; min-width: 0; height: 84px; overflow: visible; }
.iv-loc svg.pl path { fill: rgba(255, 255, 255, .05); stroke: rgba(214, 228, 246, .5); stroke-width: 7; stroke-linejoin: round; transition: fill .3s ease, stroke .3s ease; }
.iv-loc svg.pl path.on { fill: rgba(63, 211, 154, .7); stroke: #bff5dd; filter: drop-shadow(0 0 14px rgba(63, 211, 154, .8)); }
.iv-loc svg.pl path.on.r { fill: rgba(242, 193, 78, .7); stroke: #ffeab0; filter: drop-shadow(0 0 14px rgba(242, 193, 78, .7)); }
.iv-loc svg.pl path.on.s { fill: rgba(170, 186, 206, .6); stroke: #eef3f9; filter: none; }
.iv-loc .vw { display: flex; flex-direction: column; align-items: center; gap: 8px; flex: none; width: 74px; font: 500 11px/1.2 var(--font-body); color: #dbe6f4; text-align: center; }
.iv-loc .vw svg { width: 30px; height: 30px; fill: none; stroke: #cfe0f6; stroke-width: 1.2; stroke-linecap: round; stroke-linejoin: round; }
.iv-loc .vw .n { font: 500 10px/1 var(--font-body); letter-spacing: .14em; color: rgba(200, 216, 238, .66); }
.iv-fp { position: relative; flex: 1 1 150px; min-height: 120px; max-height: 210px; border-radius: 12px; overflow: hidden; background: #efe6d4; border: 1px solid rgba(255, 255, 255, .25); }
.iv-fp img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; transition: opacity .35s ease; }
.iv-fp img.ph { object-fit: cover; }
.iv-fp .cap { position: absolute; left: 10px; bottom: 9px; padding: 5px 9px; border-radius: 999px; font: 500 10px/1 var(--font-body); letter-spacing: .12em; text-transform: uppercase; color: #fff; background: rgba(12, 22, 38, .62); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
.iv-fp .ar { position: absolute; top: 50%; width: 32px; height: 32px; margin-top: -16px; padding: 0; border-radius: 50%; cursor: pointer; display: flex; align-items: center; justify-content: center; color: #1d2a3c; background: rgba(255, 255, 255, .9); border: 0; box-shadow: 0 3px 10px rgba(0, 0, 0, .2); }
.iv-fp .ar:hover { background: #fff; }
.iv-fp .ar svg { width: 14px; height: 14px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.iv-fp .ar.p { left: 8px; } .iv-fp .ar.n { right: 8px; }
.iv-fp .dots { position: absolute; right: 12px; bottom: 13px; display: flex; gap: 5px; }
.iv-fp .dots i { width: 6px; height: 6px; border-radius: 50%; background: rgba(20, 30, 46, .3); }
.iv-fp .dots i.on { background: #1f4a86; }
#ivGo { flex: none; margin-top: 2px; width: 100%; display: flex; align-items: center; justify-content: center; gap: 12px; padding: 15px 10px; border-radius: 999px; cursor: pointer; font: 500 15px/1 var(--font-body); letter-spacing: .02em; color: #fff; white-space: nowrap;
  background: linear-gradient(180deg, rgba(64, 120, 192, .95), rgba(30, 74, 136, .95)); border: 1px solid rgba(190, 215, 245, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 8px 22px rgba(8, 22, 48, .4); transition: filter .2s ease; }
#ivGo:hover { filter: brightness(1.15); }
#ivGo svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
#ipop button:focus-visible { outline: 2px solid #9cc4ff; outline-offset: 2px; }
@media (max-height: 760px) { .iv-title b { font-size: 28px; } .iv-kpi { padding: 6px 12px 6px 10px; } .iv-kpi b { font-size: 18px; } #ipop .iv-card { gap: 10px; padding: 16px 18px; } .iv-fp { min-height: 96px; } .iv-loc svg.pl { height: 76px; } .iv-side { gap: 9px; padding: 14px 16px; } .iv-price b { font-size: 28px; } }
@media (max-width: 1180px) { .iv-side { width: 320px; } .iv-kpi small { letter-spacing: .08em; } .iv-title b { font-size: 28px; } }
@media (max-width: 900px) { #ipop { padding: 8px; } #ipop .iv-card { width: calc(100vw - 16px); height: calc(100vh - 16px); padding: 14px; border-radius: 16px; overflow: auto; } .iv-head { flex-wrap: wrap; } .iv-kpis { margin-left: 0; order: 3; width: 100%; } .iv-kpi-row { flex-wrap: wrap; } #ipop .x { margin-left: auto; } .iv-body { flex-direction: column; flex: none; } .iv-mx { max-height: 60vh; } .iv-side { width: auto; overflow: visible; } .iv-seg { max-width: 100%; overflow-x: auto; } .iv-title span { white-space: normal; line-height: 1.5; } #ipop .x { position: absolute; top: 0; right: 0; } .iv-head { padding-right: 52px; } }
@media (prefers-reduced-motion: reduce) { .iv-t { transition: none; opacity: 1; transform: none; } }
'''

HTML = r'''<div id="ipop" class="ov" aria-hidden="true" role="dialog" aria-label="Inventory matrix">
  <div class="iv-card">
    <div class="iv-head">
      <div class="iv-title"><span>Selv&aacute;tica Residences &middot; Price list 15 Dec 2026</span><b>Inventory Matrix</b></div>
      <div class="iv-kpis">
        <div class="iv-kpi-row">
          <div class="iv-kpi"><div><small>Total Residences</small><b id="ivTot">&ndash;</b></div></div>
          <div class="iv-kpi"><i class="iv-dot-a"></i><div><small>Available</small><b id="ivAv">&ndash;</b></div></div>
          <div class="iv-kpi"><i class="iv-dot-r"></i><div><small>Reserved</small><b id="ivRs">&ndash;</b></div></div>
          <div class="iv-kpi"><i class="iv-dot-s"></i><div><small>Sold / Not listed</small><b id="ivSd">&ndash;</b></div></div>
        </div>
        <div class="iv-bar" aria-hidden="true"><i class="iv-dot-a" id="ivBa"></i><i class="iv-dot-r" id="ivBr"></i><i class="iv-dot-s" id="ivBs"></i></div>
      </div>
      <button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
    <div class="iv-tools">
      <span class="iv-lab">Status</span><div class="iv-seg" id="ivFs"><button type="button" data-v="" aria-pressed="true">All</button><button type="button" data-v="a" aria-pressed="false">Available</button><button type="button" data-v="r" aria-pressed="false">Reserved</button></div>
      <span class="iv-lab">Model</span><div class="iv-seg" id="ivFm"><button type="button" data-v="" aria-pressed="true">All</button><button type="button" data-v="A" aria-pressed="false">A &middot; 62 m&sup2;</button><button type="button" data-v="B" aria-pressed="false">B &middot; 78&ndash;85 m&sup2;</button><button type="button" data-v="C" aria-pressed="false">C &middot; 110&ndash;115 m&sup2;</button><button type="button" data-v="PH" aria-pressed="false">Penthouse</button></div>
      <span class="iv-shown" id="ivShown"></span>
    </div>
    <div class="iv-body">
      <div class="iv-mx"><div class="iv-grid" id="ivGrid" role="grid" aria-label="Residences by level and unit"></div></div>
      <aside class="iv-side" aria-live="polite">
        <div class="iv-r1"><div><h3 id="ivName">Residence</h3><p id="ivModel"></p></div><span class="iv-st" id="ivSt"><i></i><b style="font-weight:500" id="ivStT"></b></span></div>
        <div class="iv-price"><b id="ivPrice"></b><span id="ivPpm"></span></div>
        <div class="iv-stats">
          <div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v16H4z"/><path d="M4 9h3M17 4v3M20 15h-3M9 20v-3"/></svg><small>Total Area</small><b id="ivArea"></b></div>
          <div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18v-7a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v7M3 15h18M3 18v2M21 18v2"/><path d="M6 9V6.5A1.5 1.5 0 0 1 7.5 5h3A1.5 1.5 0 0 1 12 6.5V9M12 9V6.5A1.5 1.5 0 0 1 13.5 5h3A1.5 1.5 0 0 1 18 6.5V9"/></svg><small>Bedrooms</small><b id="ivBeds"></b></div>
          <div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5v-2Z"/><path d="M6 12V5.5A2.5 2.5 0 0 1 8.5 3h0A2.5 2.5 0 0 1 11 5.5M7 19l-1 2M17 19l1 2"/></svg><small>Bathrooms</small><b id="ivBaths"></b></div>
          <div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg><small>Floor</small><b id="ivLvl"></b></div>
        </div>
        <h4 class="iv-h">Location on Floor</h4>
        <div class="iv-loc"><svg class="pl" id="ivPlan" aria-hidden="true"></svg><div class="vw"><span class="n">N &uarr;</span><span id="ivViewIc"></span><span id="ivView"></span></div></div>
        <h4 class="iv-h" id="ivFpH">Residence Floor Plan</h4>
        <div class="iv-fp"><img id="ivFpImg" alt="" draggable="false"><span class="cap" id="ivFpCap"></span><span class="dots" id="ivDots"></span>
          <button type="button" class="ar p" id="ivFpP" aria-label="Previous image"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M9 2L4 7l5 5"/></svg></button><button type="button" class="ar n" id="ivFpN" aria-label="Next image"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5 2l5 5-5 5"/></svg></button></div>
        <button id="ivGo" type="button"><span id="ivGoT">Explore Residence</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></button>
      </aside>
    </div>
  </div>
</div>
'''

JS = r'''<script id="invJs">
(function () {   // Inventory pop-up (apply_inventory.py): the matrix of every residence and the detail panel
  var LIST = __LIST__;   // the price list of 15 Dec 2026: "LLUU": [m2, USD, a = available / r = reserved]
  var TYPA = [7, 8, 10, 11, 14, 15, 17, 19, 21, 22, 25, 26, 28, 31, 32];   // typical floor A (brochure); the other levels have floor B
  var SZ_A = [0, 115, 80, 80, 62, 80, 110, 78, 110, 62], SZ_B = [0, 115, 81, 85, 62, 81, 112, 78, 110, 62];
  var MODEL = [0, "C", "B", "B", "A", "B", "C", "B", "C", "A"], VIEW = [0, "sea", "sea", "sea", "sea", "city", "city", "city", "city", "city"];
  var PH = { 1: [206, "PHA", "sea"], 2: [150, "PHB", "sea"], 3: [195, "PHA", "city"], 4: [195, "PHA", "city"], 5: [109, "PHB", "city"], 6: [116, "PHB", "sea"] };
  var PH_MAP = { 1: [1], 2: [2, 3], 3: [6, 5], 4: [8, 7], 5: [9], 6: [4] };   // where each penthouse sits on the typical floor outline
  var MD = {
    A: { name: "Model A", beds: "1 + opt. 2", baths: "2", plan: "inventory/plan_A.webp", img: "brochure/p27.webp" },
    B: { name: "Model B", beds: "2", baths: "2", plan: "inventory/plan_B.webp", img: "brochure/p29.webp" },
    C: { name: "Model C", beds: "2 + opt. 3", baths: "2.5", plan: "inventory/plan_C.webp", img: "brochure/p31.webp" },
    PHA: { name: "Penthouse A", beds: "3 + staff", baths: "Main, sec. & guest", plan: "inventory/plan_PHA.webp", img: "brochure/p31.webp" },
    PHB: { name: "Penthouse B", beds: "2 + office", baths: "Main, sec. & guest", plan: "inventory/plan_PHB.webp", img: "brochure/p29.webp" }
  };
  var pop = document.getElementById("ipop"), grid = document.getElementById("ivGrid"), btn = document.getElementById("lnAvail");
  if (!pop || !grid) return;
  function $(id) { return document.getElementById(id); }
  function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function p2(n) { return (n < 10 ? "0" : "") + n; }
  function usd(v) { return '<b class="f">$' + fmt(v) + '</b><b class="k">$' + (v >= 1e6 ? (v / 1e6).toFixed(2) + "M" : Math.round(v / 1000) + "K") + "</b>"; }   // the full price, or a short one when the columns are narrow

  // every residence: levels 7 to 32 have 9 units, 33 to 35 the penthouses (the Penthouse B duplexes span 34 and 35)
  var U = [], BY = {}, LEVELS = [];
  for (var n = 35; n >= 7; n--) LEVELS.push(n);
  function add(u) { U.push(u); BY[u.n + "-" + u.id] = u; }
  LEVELS.forEach(function (n) {
    var id, k, L;
    if (n <= 32) {
      for (id = 1; id <= 9; id++) {
        k = p2(n) + p2(id); L = LIST[k];
        add({ n: n, id: id, key: k, m2: L ? L[0] : (TYPA.indexOf(n) >= 0 ? SZ_A : SZ_B)[id], model: MODEL[id], view: VIEW[id], price: L ? L[1] : 0, st: L ? L[2] : "s" });
      }
    } else {
      for (id = 1; id <= 6; id++) {
        var ph = PH[id]; k = p2(n) + p2(id); L = LIST[k];
        if (n === 35 && ph[1] === "PHB") continue;                                // the upper floor of the level 34 duplex
        if (n === 33 && ph[1] === "PHB") { add({ n: n, id: id, key: k, unc: true, model: "", view: ph[2], st: "u" }); continue; }   // not in the brochure
        add({ n: n, id: id, key: k, m2: L ? L[0] : (n === 33 && id === 1 ? 204 : ph[0]), model: ph[1], view: ph[2], price: L ? L[1] : 0, st: L ? L[2] : "s", dup: ph[1] === "PHB" });
      }
    }
  });
  var cnt = { a: 0, r: 0, s: 0, u: 0 }; U.forEach(function (u) { cnt[u.st]++; });
  var TOT = U.length;
  function pc(x) { return (x / TOT * 100).toFixed(1) + "%"; }
  $("ivTot").textContent = TOT;
  $("ivAv").innerHTML = cnt.a + "<em>" + pc(cnt.a) + "</em>"; $("ivRs").innerHTML = cnt.r + "<em>" + pc(cnt.r) + "</em>"; $("ivSd").innerHTML = (cnt.s + cnt.u) + "<em>" + pc(cnt.s + cnt.u) + "</em>";

  // the grid
  var ROW = {}; LEVELS.forEach(function (n, i) { ROW[n] = i + 2; });
  var h = '<div class="iv-ch" style="grid-row:1;grid-column:1">Level</div>';
  for (var c = 1; c <= 9; c++) h += '<div class="iv-ch" data-c="' + c + '" style="grid-row:1;grid-column:' + (c + 1) + '">' + p2(c) + "</div>";
  h += '<div class="iv-ch" style="grid-row:1;grid-column:11">Avail.</div>';
  LEVELS.forEach(function (n) {
    var r = ROW[n], a = 0, rs = 0, tot = 0;
    h += '<div class="iv-lv" data-n="' + n + '" style="grid-row:' + r + ';grid-column:1">' + p2(n) + (n >= 33 ? "<small>PH</small>" : "") + "</div>";
    U.forEach(function (u) { if (u.n === n) { tot++; if (u.st === "a") a++; if (u.st === "r") rs++; } });
    if (n === 35) tot += 3;
    h += '<div class="iv-lb" title="' + a + " available, " + rs + ' reserved" style="grid-row:' + r + ';grid-column:11"><i><s class="a" style="width:' + (a / tot * 100) + '%"></s><s class="r" style="width:' + (rs / tot * 100) + '%"></s></i><b>' + a + "</b></div>";
    if (n >= 33) for (c = 7; c <= 9; c++) h += '<div class="iv-t n" style="grid-row:' + r + ";grid-column:" + (c + 1) + '" aria-hidden="true">&mdash;</div>';
  });
  U.forEach(function (u, i) {
    var r = ROW[u.n], span = u.dup ? "grid-row:" + (r - 1) + " / span 2" : "grid-row:" + r, t;
    if (u.unc) t = '<span class="f">Details unconfirmed</span><span class="k">TBC</span>';
    else if (u.st === "s") t = "<em>" + u.m2 + " m&sup2;</em>";
    else t = usd(u.price) + "<em>" + u.m2 + " m&sup2;</em>";
    if (u.dup) t = (u.st === "s" ? "<em>" + u.m2 + " m&sup2;</em>" : "<span>" + usd(u.price) + " <em>" + u.m2 + " m&sup2;</em></span>") + "<small>Duplex<span class=\"f\"> &middot; 34&ndash;35</span></small>";
    var cls = "iv-t " + u.st + (u.unc ? " u" : "") + (u.dup ? " dup" : "") + (u.price >= 1e6 ? " big" : "");
    var lab = "Residence " + u.key + (u.unc ? ", details unconfirmed" : ", " + u.m2 + " square metres, " + (u.st === "a" ? "available, USD " + fmt(u.price) : u.st === "r" ? "reserved, USD " + fmt(u.price) : "sold or not listed"));
    var rr = LEVELS.length - LEVELS.indexOf(u.n);
    h += '<div class="' + cls + '" role="gridcell" tabindex="-1" data-i="' + i + '" aria-label="' + lab + '" style="' + span + ";grid-column:" + (u.id + 1) + ";--d:" + (rr * 0.016 + u.id * 0.008).toFixed(3) + 's">' + t + "</div>";
  });
  grid.innerHTML = h;
  var tiles = [].slice.call(grid.querySelectorAll(".iv-t[data-i]"));
  function fit() { var w = grid.clientWidth; if (w) var cw = (w - 54 - 58 - 40) / 9; grid.classList.toggle("cmp", cw < 106); grid.classList.toggle("tiny", cw < 80); }   // short prices when a column is narrower than a full price and size
  if (window.ResizeObserver) new ResizeObserver(fit).observe(grid); addEventListener("resize", fit);
  function tileOf(u) { return tiles[U.indexOf(u)]; }

  // filters
  var fs = "", fm = "";
  function match(u) { return (!fs || u.st === fs) && (!fm || (fm === "PH" ? u.n >= 33 : u.model === fm)); }
  function applyF() {
    var k = 0; U.forEach(function (u, i) { var m = match(u); tiles[i].classList.toggle("dim", !m); if (m && !u.unc) k++; });
    $("ivShown").innerHTML = "Showing <b>" + k + "</b> of " + TOT + " residences";
  }
  function seg(id, set) {
    var g = $(id); g.addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; [].forEach.call(g.children, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); set(b.getAttribute("data-v")); applyF(); });
  }
  seg("ivFs", function (v) { fs = v; }); seg("ivFm", function (v) { fm = v; });

  // the detail panel
  var sel = null, slide = 0, slides = [];
  var ICON = { sea: '<svg viewBox="0 0 24 24"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>', city: '<svg viewBox="0 0 26 24"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/></svg>' };
  function planSvg() {
    var I = window.__inv, svg = $("ivPlan"); if (!I || !I.plan || svg.firstChild) return;
    svg.setAttribute("viewBox", I.plan.vb.join(" "));
    svg.innerHTML = Object.keys(I.plan.units).map(function (id) { return '<path data-u="' + id + '" d="' + I.plan.units[id].d + '"/>'; }).join("");
  }
  function showSlide() {
    var s = slides[slide], im = $("ivFpImg");
    im.style.opacity = 0;
    setTimeout(function () { im.src = s.src; im.className = s.ph ? "ph" : ""; $("ivFpCap").textContent = s.cap; im.style.opacity = 1; }, 120);
    $("ivDots").innerHTML = slides.map(function (x, i) { return '<i class="' + (i === slide ? "on" : "") + '"></i>'; }).join("");
  }
  function pick(u, focus) {
    if (!u) return;
    if (sel) tileOf(sel).classList.remove("sel");
    sel = u; var t = tileOf(u); t.classList.add("sel");
    if (focus) { t.focus({ preventScroll: true }); t.scrollIntoView({ block: "nearest", inline: "nearest" }); }
    var md = MD[u.model], st = u.st === "a" ? "Available" : u.st === "r" ? "Reserved" : u.unc ? "To be confirmed" : "Sold / Not listed";
    $("ivName").textContent = "Residence " + u.key;
    $("ivModel").textContent = u.unc ? "Penthouse level" : md.name + (u.dup ? " \u00b7 Duplex, levels 34\u201335" : "") + " \u00b7 " + (u.view === "sea" ? "Sea View" : "City View");
    $("ivSt").className = "iv-st " + u.st; $("ivStT").textContent = st;
    if (u.price) { $("ivPrice").innerHTML = "<small>USD</small>" + fmt(u.price); $("ivPpm").textContent = "USD " + fmt(Math.round(u.price / u.m2)) + " / m\u00b2 \u00b7 " + (u.st === "a" ? "December price" : "August price (reserved)"); }
    else { $("ivPrice").innerHTML = '<small>USD</small>&ndash;'; $("ivPpm").textContent = u.unc ? "This unit is not in the brochure yet." : "Not on the current price list."; }
    $("ivArea").textContent = u.unc ? "\u2013" : u.m2 + " m\u00b2"; $("ivBeds").textContent = u.unc ? "\u2013" : md.beds;
    var bt = $("ivBaths"); bt.textContent = u.unc ? "\u2013" : md.baths; bt.className = bt.textContent.length > 4 ? "sm" : "";
    $("ivLvl").textContent = "Level " + p2(u.n);
    planSvg();
    var ids = u.n >= 33 ? PH_MAP[u.id] : [u.id];
    [].forEach.call($("ivPlan").querySelectorAll("path"), function (p) { p.setAttribute("class", ids.indexOf(+p.getAttribute("data-u")) >= 0 ? "on " + u.st : ""); });
    $("ivViewIc").innerHTML = ICON[u.view]; $("ivView").textContent = u.view === "sea" ? "Sea View" : "City View";
    slides = u.unc ? [{ src: "brochure/p33.webp", cap: "Penthouse level", ph: true }] : [{ src: md.plan, cap: md.name + " floor plan" }, { src: md.img, cap: "Interior reference", ph: true }];
    slide = 0; showSlide();
    $("ivFpP").style.display = $("ivFpN").style.display = slides.length > 1 ? "" : "none";
    $("ivGoT").textContent = u.n >= 33 ? "Request Information" : "Explore Residence";
  }
  function step(d) { if (slides.length < 2) return; slide = (slide + d + slides.length) % slides.length; showSlide(); }
  $("ivFpP").addEventListener("click", function () { step(-1); }); $("ivFpN").addEventListener("click", function () { step(1); });
  grid.addEventListener("click", function (e) { var t = e.target.closest(".iv-t[data-i]"); if (t) pick(U[+t.getAttribute("data-i")]); });
  grid.addEventListener("pointerover", function (e) {   // the level and the unit number of the hovered tile light up
    var t = e.target.closest(".iv-t[data-i]"), u = t ? U[+t.getAttribute("data-i")] : null;
    [].forEach.call(grid.querySelectorAll(".hot"), function (x) { x.classList.remove("hot"); });
    if (!u) return;
    var a = grid.querySelector('.iv-lv[data-n="' + u.n + '"]'), b = grid.querySelector('.iv-ch[data-c="' + u.id + '"]');
    if (a) a.classList.add("hot"); if (b) b.classList.add("hot");
    if (u.dup) { var a2 = grid.querySelector('.iv-lv[data-n="35"]'); if (a2) a2.classList.add("hot"); }
  });
  grid.addEventListener("pointerleave", function () { [].forEach.call(grid.querySelectorAll(".hot"), function (x) { x.classList.remove("hot"); }); });
  function move(dn, dc) {   // arrow keys: the next residence up / down a level, or left / right along the level
    if (!sel) return;
    var n = sel.n, c = sel.id, i, u;
    for (i = 0; i < 40; i++) {
      if (dc) { c += dc; if (c < 1 || c > 9) return; } else { n += dn; if (n < 7 || n > 35) return; }
      u = BY[n + "-" + c] || (n === 35 && c && BY["34-" + c] && BY["34-" + c].dup ? BY["34-" + c] : null);
      if (u && u !== sel) { pick(u, true); return; }
    }
  }
  $("ivGo").addEventListener("click", function () {
    var u = sel, I = window.__inv; if (!u) return;
    if (u.n >= 33) { close(); var rq = $("req"); if (rq) rq.click(); return; }
    close();
    if (!I) return;
    setTimeout(function () {
      I.goLevel(u.n); I.selectUnit(u.id);
      if (I.canExplore(u.n, u.id)) setTimeout(function () { var ex = $("exBtn"); if (ex) ex.click(); }, 350);
    }, 250);
  });

  var lastFocus = null;
  function open() {
    lastFocus = document.activeElement;
    pop.classList.remove("on"); void pop.offsetWidth;
    pop.classList.add("on"); pop.setAttribute("aria-hidden", "false");
    var a = (cnt.a ? U.filter(function (u) { return u.st === "a"; }) : U), d = BY["8-3"];
    if (!sel) pick(d && d.st === "a" ? d : a[a.length - 1]); else pick(sel);
    setTimeout(function () { $("ivBa").style.width = pc(cnt.a); $("ivBr").style.width = pc(cnt.r); $("ivBs").style.width = pc(cnt.s + cnt.u); }, 80);
    applyF(); fit(); tileOf(sel).focus({ preventScroll: true });
  }
  function close() { pop.classList.remove("on"); pop.setAttribute("aria-hidden", "true"); ["ivBa", "ivBr", "ivBs"].forEach(function (id) { $(id).style.width = "0"; }); if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }
  window.openInventory = open;
  if (btn) btn.addEventListener("pointerenter", function () { ["A", "B", "C"].forEach(function (k) { new Image().src = MD[k].plan; }); }, { once: true });
  pop.addEventListener("click", function (e) { if (e.target === pop || (e.target.closest && e.target.closest(".x"))) close(); });   // outside the card, or the X
  ["pointerdown", "pointermove", "wheel", "touchstart", "touchmove"].forEach(function (t) { pop.addEventListener(t, function (e) { e.stopPropagation(); }, { passive: true }); });
  addEventListener("keydown", function (e) {
    if (!pop.classList.contains("on")) return;
    var k = e.key;
    if (k === "Escape") close();
    else if (k === "ArrowUp") move(1, 0); else if (k === "ArrowDown") move(-1, 0);
    else if (k === "ArrowLeft") move(0, -1); else if (k === "ArrowRight") move(0, 1);
    else if (k === "Enter" && document.activeElement && document.activeElement.classList.contains("iv-t")) $("ivGo").focus();
    else return;
    e.preventDefault(); e.stopImmediatePropagation();
  }, true);
})();
</script>
'''

EXPOSE = '  window.__inv = { goLevel: goLevel, selectUnit: selectUnit, canExplore: canExplore, plan: PLAN };   // the inventory pop-up uses these (apply_inventory.py)\n'
AVAIL_RE = re.compile(r'  gid\("lnAvail"\)\.addEventListener\("click", function \(\) \{ if \(mode === "hub"\) goLevel\(.*\n')
AVAIL_NEW = '  gid("lnAvail").addEventListener("click", function () { if (window.openInventory) window.openInventory(); });   // Inventory: the inventory matrix pop-up (apply_inventory.py)\n'

def patch(s):
    ch = []
    js = JS.replace("__LIST__", LIST)
    if "/* ---- Inventory pop-up" in s:
        s2 = re.sub(r"/\* ---- Inventory pop-up .*?(?=/\* ---- Screens added on top: the plan screen)", lambda m: CSS + "\n", s, count=1, flags=re.S)
        s2 = re.sub(r'<div id="ipop" class="ov".*?\n</div>\n(?=<!-- LOGIN-DEMO:BEGIN -->)', lambda m: HTML, s2, count=1, flags=re.S)
        s2 = re.sub(r'<script id="invJs">.*?</script>\n', lambda m: js, s2, count=1, flags=re.S)
        if s2 != s: ch.append("updated"); s = s2
    else:
        a = "/* ---- Screens added on top: the plan screen"
        if a not in s: sys.exit("css anchor missing")
        s = s.replace(a, CSS + "\n" + a, 1)
        a = "<!-- LOGIN-DEMO:BEGIN -->"
        if a not in s: sys.exit("html anchor missing")
        s = s.replace(a, HTML + a, 1)
        m = re.search(r'<script id="broJs">.*?</script>\n', s, flags=re.S)
        if not m: sys.exit("broJs missing")
        s = s[:m.end()] + "\n" + js + s[m.end():]
        ch.append("added")
    if EXPOSE not in s:
        a = "  window.__tower = {"
        if s.count(a) != 1: sys.exit("__tower anchor")
        s = s.replace(a, EXPOSE + a, 1); ch.append("expose")
    if AVAIL_NEW not in s:
        s2 = AVAIL_RE.sub(lambda m: AVAIL_NEW, s, count=1)
        if s2 == s: sys.exit("lnAvail anchor missing")
        s = s2; ch.append("lnAvail")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
