import json, re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()

def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:90])
    t = t.replace(old, new)

# ------------------------------------------------------------------ CSS
CSS = r'''
/* ---- Screens added on top: the plan screen, the virtual tour bar, the rooftop labels, the request form ---- */
#stage { --m: clamp(24px, 3.2vw, 72px); --ps: 1; --pt: max(92px, calc(50% - 340px * var(--ps))); --olive: #46541f; --olive-hi: #5a6b2a; --ink: #2b2118; }
.vid { transform-origin: 0 0; transition: transform .9s cubic-bezier(.4, 0, .2, 1); }
#v6, #v8 { transition: opacity .25s linear, transform .9s cubic-bezier(.4, 0, .2, 1); }
#stage.ps .vid { transform: translate(var(--pdx, 0px), var(--pdy, 0px)) scale(var(--psc, 1)); }
#stage.wbg { background: var(--wbg, #fff); }
#stage.wbg #shade { opacity: 0; }
#stage.wbg #req { color: var(--ink); background: rgba(255, 255, 255, .6); border-color: rgba(43, 33, 24, .55); }
#stage.wbg #req:hover { background: rgba(255, 255, 255, .9); }
#req { z-index: 6; }

/* the back button: under the logo by default; the green pill on the plan screen, the tour and the rooftop */
#back { left: var(--m); right: auto; top: calc(max(24px, env(safe-area-inset-top, 0px)) + 70px); }
#stage[data-scr="plan"] #back, #stage[data-scr="tour"] #back, #stage[data-scr="roof"] #back {
  background: linear-gradient(180deg, var(--olive-hi), var(--olive)); border: 1px solid rgba(255, 255, 255, .28); color: #f6efe0; text-transform: none; letter-spacing: .01em;
  font: 500 calc(17px * var(--ps)) / 1 var(--font-body); padding: calc(13px * var(--ps)) calc(26px * var(--ps)); box-shadow: 0 8px 22px rgba(30, 40, 10, .28); -webkit-backdrop-filter: none; backdrop-filter: none; z-index: 5; }
#stage[data-scr="plan"] #back:hover, #stage[data-scr="tour"] #back:hover, #stage[data-scr="roof"] #back:hover { background: linear-gradient(180deg, #6a7c33, #52622a); border-color: rgba(255, 255, 255, .5); }
#stage[data-scr="plan"] #back { left: auto; right: calc(var(--m) + (540px + 24px) * var(--ps)); top: var(--pt); }
#stage[data-scr="roof"] #back { top: auto; bottom: max(30px, env(safe-area-inset-bottom, 0px)); }
#stage[data-scr="roof"] #cta { display: none; }

/* plan screen */
#pscr { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .55s ease; color: var(--ink); font-family: var(--font-body); }
#pscr.on { opacity: 1; }
#pscr:not(.on) * { pointer-events: none !important; }
#pTitle { position: absolute; left: var(--m); top: var(--pt); transform: scale(var(--ps)); transform-origin: 0 0; }
.p-eye { font: 500 14px/1 var(--font-body); letter-spacing: .36em; text-transform: uppercase; }
.p-row { display: flex; align-items: center; gap: 22px; margin-top: 16px; }
#pName { margin: 0; font: 500 56px/1 var(--font-display); letter-spacing: .005em; white-space: nowrap; }
.p-pill { display: inline-flex; align-items: center; gap: 9px; padding: 9px 17px; border-radius: 999px; border: 1px solid rgba(43, 33, 24, .32); font: 500 15px/1 var(--font-body); background: rgba(255, 255, 255, .72); white-space: nowrap; }
.p-pill i { width: 10px; height: 10px; border-radius: 50%; background: #5f7d25; }
.p-pill.na i { background: #a3a3a3; }
.p-tags { display: flex; gap: 14px; margin-top: 20px; }
.p-tag { display: inline-flex; align-items: center; gap: 10px; padding: 12px 24px 12px 18px; border-radius: 999px; border: 1px solid rgba(43, 33, 24, .4); font: 500 17px/1 var(--font-body); background: rgba(255, 255, 255, .72); pointer-events: none; cursor: default; white-space: nowrap; }
.p-tag svg { width: 22px; height: 22px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
#pbox { position: absolute; right: var(--m); top: var(--pt); width: 540px; box-sizing: border-box; padding: 24px 30px 26px; transform: scale(var(--ps)); transform-origin: 100% 0; pointer-events: auto; border-radius: 22px;
  background: rgba(255, 253, 249, .95); border: 1px solid rgba(43, 33, 24, .12); box-shadow: 0 24px 60px rgba(60, 40, 20, .16); }
#pbName { margin: 0; font: 500 26px/1.1 var(--font-display); }
#pbPrice { margin: 8px 0 0; font: 500 50px/1 var(--font-display); font-variant-numeric: lining-nums; }
#pbPpm { margin: 8px 0 0; font: 400 17px/1 var(--font-body); }
.pb-stats { display: grid; grid-template-columns: 1fr 1fr; margin-top: 18px; padding: 16px 0; border-top: 1px solid rgba(43, 33, 24, .14); border-bottom: 1px solid rgba(43, 33, 24, .14); }
.pb-stats > div { display: flex; flex-direction: column; align-items: center; gap: 8px; font: 400 17px/1 var(--font-body); }
.pb-stats > div + div { border-left: 1px solid rgba(43, 33, 24, .14); }
.pb-stats svg { width: 34px; height: 34px; fill: none; stroke: currentColor; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.pb-stats b { font: 500 31px/1 var(--font-display); }
#pbRows { list-style: none; margin: 0; padding: 0; }
#pbRows li { display: flex; align-items: center; gap: 14px; height: 38px; border-bottom: 1px solid rgba(43, 33, 24, .12); font: 400 15.5px/1 var(--font-body); }
#pbRows li svg { width: 22px; height: 22px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
#pbRows li span { flex: 1; }
#pbRows li b { font-weight: 500; display: inline-flex; align-items: center; gap: 8px; }
#pbRows li b i { width: 10px; height: 10px; border-radius: 50%; background: #5f7d25; }
#pbRows li b i.na { background: #a3a3a3; }
#pbTour { position: relative; display: block; width: 100%; aspect-ratio: 16 / 6.4; margin-top: 16px; padding: 0; border-radius: 14px; overflow: hidden; border: 0; cursor: pointer; background: #3a2d22; color: #fff; }
#pbTour img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s ease; }
#pbTour:hover img { transform: scale(1.04); }
#pbTour::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0, 0, 0, 0) 35%, rgba(40, 24, 10, .72)); pointer-events: none; }
#pbTour .lbl { position: absolute; left: 0; right: 0; bottom: 14px; z-index: 1; display: flex; align-items: center; justify-content: center; gap: 14px; font: 500 24px/1 var(--font-display); text-shadow: 0 1px 8px rgba(0, 0, 0, .5); }
#pbTour .lbl svg.pl { width: 38px; height: 38px; }
#pbTour .pl circle { fill: rgba(255, 255, 255, .18); stroke: #fff; stroke-width: 1.5; }
#pbTour .pl path { fill: #fff; }
#pbTour:focus-visible { outline: 2px solid var(--olive); outline-offset: 3px; }

/* virtual tour bar */
#tbar { position: absolute; left: 50%; bottom: max(26px, env(safe-area-inset-bottom, 0px)); z-index: 4; display: flex; align-items: center; gap: 14px; padding: 13px 28px 13px 22px; border-radius: 26px; width: max-content;
  transform: translateX(-50%) translateY(18px) scale(var(--ps)); transform-origin: 50% 100%; opacity: 0; pointer-events: none; transition: opacity .6s ease, transform .6s cubic-bezier(.2, .8, .2, 1);
  background: linear-gradient(180deg, rgba(168, 134, 108, .62), rgba(116, 88, 66, .68)); border: 1px solid rgba(255, 255, 255, .3); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .25), 0 14px 40px rgba(40, 24, 10, .34);
  -webkit-backdrop-filter: blur(16px) saturate(1.1); backdrop-filter: blur(16px) saturate(1.1); color: #fff6e8; font-family: var(--font-body); }
#tbar.on { opacity: 1; transform: translateX(-50%) scale(var(--ps)); pointer-events: auto; }
.tb { flex: none; width: 176px; padding: 0; background: none; border: 0; cursor: pointer; color: inherit; text-align: center; }
.tb .im { display: block; aspect-ratio: 16 / 9; border-radius: 14px; overflow: hidden; border: 2px solid rgba(255, 255, 255, .25); transition: border-color .25s ease, box-shadow .25s ease, transform .25s ease; }
.tb .im img { display: block; width: 100%; height: 100%; object-fit: cover; }
.tb:hover .im { border-color: rgba(255, 255, 255, .7); }
.tb.on .im { border-color: #fff; box-shadow: 0 0 0 3px rgba(255, 255, 255, .42); }
.tb span { display: block; margin-top: 7px; font: 500 15px/1 var(--font-body); opacity: .92; }
.tb.on span { opacity: 1; }
.tb:focus-visible { outline: 2px solid #fff; outline-offset: 3px; border-radius: 14px; }
.tb-sep { align-self: stretch; width: 1px; margin: 4px 8px; background: rgba(255, 255, 255, .42); }
.tb-info { flex: none; width: 128px; text-align: center; display: flex; flex-direction: column; gap: 8px; }
.tb-info em { font: 400 18px/1 var(--font-body); font-style: normal; }
.tb-info b { font: 500 38px/1 var(--font-display); font-variant-numeric: lining-nums; }

/* rooftop corner view: heading, labels with leader lines, the two buttons */
#rscr { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .55s ease; font-family: var(--font-body); }
#rscr.on { opacity: 1; }
#rscr:not(.on) * { pointer-events: none !important; }
#rTitle { position: absolute; left: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 96px); width: 470px; transform: scale(var(--ps)); transform-origin: 0 0; color: #fff; text-shadow: 0 2px 20px rgba(6, 20, 40, .55); }
.r-eye { font: 500 15px/1 var(--font-body); letter-spacing: .36em; text-transform: uppercase; }
#rTitle h2 { margin: 14px 0 14px; font: 500 66px/1 var(--font-display); }
#rTitle p { margin: 0; font: 400 18px/1.5 var(--font-body); max-width: 410px; }
#rsvg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
#rsvg line { stroke: #fff; stroke-width: 1.6; opacity: .95; }
#rsvg circle { fill: #fff; stroke: rgba(20, 40, 20, .45); stroke-width: 1; }
.rl { position: absolute; left: 0; top: 0; display: inline-flex; align-items: center; gap: 12px; padding: 12px 26px 12px 18px; border-radius: 999px; font: 500 20px/1 var(--font-body); color: #f6efe0; white-space: nowrap; border: 1px solid rgba(255, 255, 255, .35);
  background: linear-gradient(180deg, rgba(90, 107, 42, .96), rgba(62, 76, 26, .96)); box-shadow: 0 8px 24px rgba(10, 30, 20, .32); transform-origin: 0 0; cursor: default; pointer-events: none; transition: filter .2s ease; }
button.rl { cursor: pointer; pointer-events: auto; font-family: var(--font-body); }
button.rl:hover { filter: brightness(1.22); }
.rl svg { width: 26px; height: 26px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
#rbtns { position: absolute; left: 50%; bottom: max(30px, env(safe-area-inset-bottom, 0px)); transform: translateX(-50%) scale(var(--ps)); transform-origin: 50% 100%; display: flex; align-items: center; gap: 24px; white-space: nowrap; }
.rb { pointer-events: auto; cursor: pointer; display: inline-flex; align-items: center; gap: 14px; padding: 18px 38px 18px 30px; border-radius: 999px; font: 500 20px/1 var(--font-body); color: #f6efe0; border: 1px solid rgba(255, 255, 255, .3);
  background: linear-gradient(180deg, rgba(90, 107, 42, .97), rgba(62, 76, 26, .97)); box-shadow: 0 10px 28px rgba(10, 30, 20, .34); transition: filter .2s ease; }
.rb:hover { filter: brightness(1.2); }
.rb svg { width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
.rb-sep { width: 1px; height: 46px; background: rgba(255, 255, 255, .6); }
.rb:focus-visible, button.rl:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }

/* pop-ups: an area of the rooftop, and the request form */
.ov { position: fixed; inset: 0; z-index: 20; display: flex; align-items: center; justify-content: center; padding: 18px; box-sizing: border-box; background: rgba(14, 18, 12, .5); -webkit-backdrop-filter: blur(7px); backdrop-filter: blur(7px); opacity: 0; pointer-events: none; transition: opacity .3s ease; }
.ov.on { opacity: 1; pointer-events: auto; }
.ov .card { position: relative; transform: translateY(16px) scale(.985); transition: transform .4s cubic-bezier(.2, .8, .2, 1); }
.ov.on .card { transform: none; }
.ov .x { position: absolute; top: 16px; right: 16px; z-index: 2; width: 42px; height: 42px; padding: 0; border-radius: 50%; border: 0; cursor: pointer; background: rgba(255, 255, 255, .88); color: #2b2418; display: flex; align-items: center; justify-content: center; }
.ov .x svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; }
.ov .x:hover { background: #fff; }
#apop .card { width: min(980px, 92vw); border-radius: 20px; overflow: hidden; background: #f6f0e4; box-shadow: 0 30px 80px rgba(0, 0, 0, .4); }
#apop img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
#apop h3 { margin: 0; padding: 18px 28px 22px; font: 500 32px/1 var(--font-display); color: #2b2418; }
#modal .card { display: grid; grid-template-columns: 37% minmax(0, 1fr); width: min(1100px, 96vw); max-height: 94vh; border-radius: 22px; overflow: hidden; background: #f8f2e6; color: #2b2418; box-shadow: 0 30px 90px rgba(0, 0, 0, .4); font-family: var(--font-body); }
.m-img { position: relative; min-height: 520px; background: #6b86a8; }
.m-img img.bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 80%; }
.m-img img.lg { position: absolute; left: 50%; top: 11%; width: 64%; transform: translateX(-50%); filter: drop-shadow(0 2px 12px rgba(0, 20, 50, .35)); }
.m-body { padding: 34px 46px 26px 42px; overflow: auto; }
.m-eye { font: 500 14px/1 var(--font-body); letter-spacing: .36em; text-transform: uppercase; }
.m-body h2 { margin: 12px 0 6px; font: 500 58px/1 var(--font-display); }
.m-sub { margin: 0 0 20px; font: 400 25px/1.2 var(--font-display); }
.m-opts { display: grid; gap: 10px; }
.m-opt { display: flex; align-items: center; gap: 22px; width: 100%; padding: 14px 24px; border-radius: 12px; cursor: pointer; text-align: left; color: inherit; background: rgba(255, 255, 255, .45); border: 1px solid rgba(43, 36, 24, .22); transition: background .2s ease, border-color .2s ease; font-family: var(--font-body); }
.m-opt:hover { background: rgba(255, 255, 255, .8); }
.m-opt[aria-pressed="true"] { background: #e9e5cb; border-color: rgba(70, 84, 31, .55); }
.m-opt svg.ic { width: 46px; height: 46px; flex: none; fill: none; stroke: #46541f; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.m-opt div { flex: 1; } .m-opt b { display: block; font: 500 24px/1.1 var(--font-display); } .m-opt small { display: block; margin-top: 4px; font: 400 15px/1.2 var(--font-body); }
.m-opt .ck { width: 34px; height: 34px; flex: none; border-radius: 50%; border: 1.5px solid rgba(43, 36, 24, .55); display: flex; align-items: center; justify-content: center; }
.m-opt .ck svg { width: 18px; height: 18px; fill: none; stroke: #fff; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; opacity: 0; }
.m-opt[aria-pressed="true"] .ck { background: #46541f; border-color: #46541f; }
.m-opt[aria-pressed="true"] .ck svg { opacity: 1; }
.m-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px 24px; margin-top: 20px; }
.m-grid label, .m-lbl { display: block; font: 500 17px/1 var(--font-body); }
.m-grid .full { grid-column: 1 / -1; }
.m-grid input { display: block; width: 100%; box-sizing: border-box; margin-top: 8px; padding: 14px 18px; border-radius: 10px; border: 1px solid rgba(43, 36, 24, .28); background: rgba(255, 255, 255, .55); font: 400 17px/1.2 var(--font-body); color: #2b2418; }
.m-grid input::placeholder { color: rgba(43, 36, 24, .5); }
.m-grid input:focus { outline: 2px solid rgba(70, 84, 31, .6); outline-offset: 1px; background: #fff; }
.m-radios { display: flex; gap: 30px; margin-top: 12px; }
.m-radios label { display: inline-flex; align-items: center; gap: 10px; font: 400 18px/1 var(--font-body); cursor: pointer; }
.m-radios input { appearance: none; -webkit-appearance: none; width: 24px; height: 24px; margin: 0; border-radius: 50%; border: 1.5px solid rgba(43, 36, 24, .6); background: transparent; cursor: pointer; display: grid; place-content: center; }
.m-radios input::before { content: ""; width: 14px; height: 14px; border-radius: 50%; background: #46541f; transform: scale(0); transition: transform .15s ease; }
.m-radios input:checked::before { transform: scale(1); }
.m-radios input:checked { border-color: #46541f; }
.m-submit { display: flex; align-items: center; justify-content: center; gap: 14px; width: 100%; margin-top: 20px; padding: 16px 20px; border-radius: 12px; border: 0; cursor: pointer; font: 500 26px/1 var(--font-display); color: #f6efe0; background: linear-gradient(180deg, #55672a, #46541f); transition: filter .2s ease; }
.m-submit:hover { filter: brightness(1.15); }
.m-submit svg { width: 24px; height: 24px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.m-foot { margin: 12px 0 0; text-align: center; font: 400 14px/1.2 var(--font-body); }
@media (max-width: 760px) { #modal .card { grid-template-columns: 1fr; } .m-img { display: none; } .m-body { padding: 24px 20px 20px; } .m-body h2 { font-size: 42px; } .m-grid { grid-template-columns: 1fr; } .m-radios { gap: 18px; flex-wrap: wrap; } }

@media (max-aspect-ratio: 1/1) {
  #stage { --pt: 104px; }
  #pTitle { transform: scale(.62); }
  #pbox { left: 14px; right: 14px; top: auto; bottom: 14px; width: auto; transform: none; padding: 16px 18px; }
  #pbRows { display: none; } #pbPrice { font-size: 36px; } .pb-stats { margin-top: 12px; padding: 10px 0; } #pbTour { aspect-ratio: 16 / 5; }
  #stage[data-scr="plan"] #back { right: auto; left: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 70px); }
  #tbar { left: 10px; right: 10px; width: auto; max-width: none; overflow-x: auto; transform: translateY(18px); transform-origin: 50% 100%; }
  #tbar.on { transform: none; }
  #rTitle { transform: scale(.62); } #rbtns { transform: translateX(-50%) scale(.6); }
}
'''
rep('</style>\n', CSS + '</style>\n')
rep('#ui.hide #req, #ui.hide #viewsw, #ui.hide #fToggle', '#ui.hide #viewsw, #ui.hide #fToggle')

# ------------------------------------------------------------------ HTML
rep('    <button id="req" type="button">Request Information</button>\n', '')
SVG = {
 'layers': '<svg viewBox="0 0 24 24"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg>',
 'waves': '<svg viewBox="0 0 24 24"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>',
}
HTML = '''  <button id="req" type="button">Request Information</button>
  <div id="pscr" aria-live="polite">
    <div id="pTitle">
      <div class="p-eye">Selv&aacute;tica Residences</div>
      <div class="p-row"><h1 id="pName">Residence</h1><span class="p-pill" id="pAvail"><i></i><b style="font-weight:500">Available</b></span></div>
      <div class="p-tags"><span class="p-tag">''' + SVG['layers'] + '''<b style="font-weight:500" id="pLevel">Level</b></span><span class="p-tag" id="pViewTag"><span id="pViewIc"></span><b style="font-weight:500" id="pView">Sea View</b></span></div>
    </div>
    <aside id="pbox" aria-label="Residence details">
      <h3 id="pbName">Residence</h3><p id="pbPrice"></p><p id="pbPpm"></p>
      <div class="pb-stats"><div id="pbBeds"></div><div id="pbArea"></div></div>
      <ul id="pbRows"></ul>
      <button id="pbTour" type="button"><img id="pbImg" src="residence.webp" alt="" draggable="false"><span class="lbl"><svg class="pl" viewBox="0 0 38 38" aria-hidden="true"><circle cx="19" cy="19" r="17.5"/><path d="M15 12v14l11-7Z"/></svg>Enter Virtual Tour<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" style="fill:none;stroke:#fff;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"><path d="M3 12h17M14 6l6 6-6 6"/></svg></span></button>
    </aside>
  </div>
  <div id="tbar" aria-label="Virtual tour"></div>
  <div id="rscr">
    <svg id="rsvg" aria-hidden="true"></svg>
    <div id="rTitle"><div class="r-eye">Selv&aacute;tica Residences</div><h2>The Rooftop</h2><p>Two levels of wellness, leisure and social living with panoramic ocean views.</p></div>
    <div id="rlabs"></div>
    <div id="rbtns"><button class="rb" id="rbMain" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg>Explore Main Level</button><i class="rb-sep"></i><button class="rb" id="rbTop" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg>Explore Upper Level</button></div>
  </div>
'''
rep('  <div id="glass"></div>\n', HTML + '  <div id="glass"></div>\n')
OV = '''
<div id="apop" class="ov" aria-hidden="true" role="dialog" aria-label="Rooftop area"><div class="card"><button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button><img id="apImg" src="area_pool.webp" alt="" draggable="false"><h3 id="apTitle"></h3></div></div>
<div id="modal" class="ov" aria-hidden="true" role="dialog" aria-label="Request information">
  <div class="card">
    <button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
    <div class="m-img"><img class="bg" src="modal_bld.webp" alt="" draggable="false"><img class="lg" src="logo_selvatica.png" alt="Selv&aacute;tica Residences" draggable="false"></div>
    <form class="m-body" id="mForm" novalidate>
      <div class="m-eye">Selv&aacute;tica Residences</div>
      <h2>Let&rsquo;s Connect</h2>
      <p class="m-sub">Discover more about your future residence.</p>
      <div class="m-opts" id="mOpts">
        <button type="button" class="m-opt" aria-pressed="true"><svg class="ic" viewBox="0 0 48 48"><path d="M9 6h30a3 3 0 0 1 3 3v21a3 3 0 0 1-3 3H21l-9 8v-8H9a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3Z"/><path d="M14 14h20M14 20h20M14 26h12"/></svg><div><b>Request Information</b><small>Receive project details, pricing and availability.</small></div><span class="ck"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span></button>
        <button type="button" class="m-opt" aria-pressed="false"><svg class="ic" viewBox="0 0 48 48"><rect x="4" y="12" width="29" height="24" rx="4"/><path d="M33 21l11-6v18l-11-6Z"/></svg><div><b>Virtual Consultation</b><small>Connect with a dedicated property advisor.</small></div><span class="ck"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span></button>
        <button type="button" class="m-opt" aria-pressed="false"><svg class="ic" viewBox="0 0 48 48"><rect x="6" y="9" width="36" height="33" rx="4"/><path d="M6 19h36M15 4v9M33 4v9"/><path d="M15 27h4M22 27h4M29 27h4M15 34h4M22 34h4M29 34h4"/></svg><div><b>Private Viewing</b><small>Arrange a personalized visit.</small></div><span class="ck"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span></button>
      </div>
      <div class="m-grid">
        <label>Full Name<input type="text" name="name" placeholder="Your full name" autocomplete="name"></label>
        <label>Email<input type="email" name="email" placeholder="Email address" autocomplete="email"></label>
        <label class="full">Telephone<input type="tel" name="tel" placeholder="+507" autocomplete="tel"></label>
      </div>
      <div class="m-lbl" style="margin-top:18px">Preferred Contact Method</div>
      <div class="m-radios"><label><input type="radio" name="how" value="whatsapp" checked>WhatsApp</label><label><input type="radio" name="how" value="email">Email</label><label><input type="radio" name="how" value="phone">Phone</label></div>
      <button class="m-submit" type="submit">Request Information<svg viewBox="0 0 24 24"><path d="M3 12h17M14 6l6 6-6 6"/></svg></button>
      <p class="m-foot">Your information will be used to respond to your request.</p>
    </form>
  </div>
</div>
'''
rep('\n<script>\n(function () {', OV + '\n<script>\n(function () {')

# ------------------------------------------------------------------ JS
# unit overrides (area / bedrooms of the two walkthrough units)
rep("var t = UD.types[id], total = t.interior + t.exterior,", "var t = UD.types[id], ov = UD.override && UD.override[n] && UD.override[n][id]; if (ov) t = Object.assign({}, t, ov); var total = t.interior + t.exterior,")
rep('document.getElementById("ui").style.setProperty("--ps", w / h < 1 ? "1" : Math.min(w / 1600, h / 900, (h - 120) / 648).toFixed(4)); }',
    'var v = w / h < 1 ? "1" : Math.min(w / 1600, h / 900, (h - 120) / 648).toFixed(4); document.getElementById("ui").style.setProperty("--ps", v); stage.style.setProperty("--ps", v); if (typeof planCalc === "function" && curScr === "plan") planCalc(); if (typeof placeRoof === "function") placeRoof(); }')
rep('function setWhite(on) { ui.classList.toggle("white", !!on); }', 'function setWhite(on) { ui.classList.toggle("white", !!on); stage.classList.toggle("wbg", !!on); }')
rep('flightLvl = 30;\n    mode = "play"; atTop = false; var my = ++token; wUse(30); wLoad(30);', 'flightLvl = 30; stage.style.setProperty("--wbg", "#ffffff");\n    mode = "play"; atTop = false; var my = ++token; wUse(30); wLoad(30);')
rep('flightLvl = 20; wUse(20); wLoad(20);', 'flightLvl = 20; stage.style.setProperty("--wbg", "#fdfdfd"); wUse(20); wLoad(20);')
rep('v5.pause(); v1.pause(); mode = "floor"; backBtn.classList.add("on"); wStart();', 'v5.pause(); v1.pause(); mode = "floor"; backBtn.classList.add("on"); wStart(); enterPlan(30);')
rep('v7.pause(); mode = "floor"; backBtn.classList.add("on"); wStart();', 'v7.pause(); mode = "floor"; backBtn.classList.add("on"); wStart(); enterPlan(20);')
# no scroll cue (the plan screen has the button, the tour has the bar)
rep('setTimeout(function () { if (mode === "floor" && wT < 0.01) wCue(true); }, 500);', '')
rep('''      var q = wTau / wTotal, atStart = wT < 0.003 && wTau < 0.1, atEnd = wT > 0.997 && wTotal - wTau < 0.1;   // the picture is the plan at both ends
      backBtn.classList.toggle("on", atStart || atEnd);
      if (wT > 0.01) scrollCue.classList.remove("on");
      else if (scrollCue.classList.contains("dark")) { scrollCue.firstChild.textContent = wReady.F0 ? "Scroll to walk through" : "Loading"; if (wTau < 0.1) scrollCue.classList.add("on"); }''',
    '''      backBtn.classList.add("on"); scrollCue.classList.remove("on");    // the back button stays while the visitor scrolls through the apartment
      if (wFast && Math.abs(wT * wTotal - wTau) < 0.15) wFast = false;
      tourSync();''')
rep('function wBy(dq) { if (mode !== "floor" || !wLive) return false; wT =', 'function wBy(dq) { if (mode !== "floor" || !wLive || planGate) return false; wFast = false; wT =')
rep('''    if (mode !== "floor" || !wLive) return;
    var k = e.key;''', '''    if (mode !== "floor" || !wLive || planGate) return;
    var k = e.key;''')
rep('var cap = wBack ? 12 : Math.min(W_RMAX, 2.2 + 0.6 * wTau);', 'var cap = wBack ? 12 : wFast ? 9 : Math.min(W_RMAX, 2.2 + 0.6 * wTau);')
rep('var WALK_PX = 110; ', 'var wFast = false, planGate = false, tour = false, curScr = "";\n  var WALK_PX = 110; ')
# back button routing
rep('backBtn.addEventListener("click", function () { if (mode === "floor") backFloor(); else if (mode === "spot") backSpot(); else back(); });',
    'backBtn.addEventListener("click", backClick);')
rep('else if (mode === "floor") { if (backBtn.classList.contains("on")) backFloor(); } else if (mode === "spot") backSpot(); else back(); } });',
    'else if (mode === "floor") { if (backBtn.classList.contains("on")) backClick(); } else if (mode === "spot") backSpot(); else back(); } });')
# top view: Main or Upper level directly
rep('function goTop() {                              // forward', 'function goTop(lvl) {                          // forward')
rep('''        planTop.style.transition = FADE_IN; planTop.classList.add("on");
        plan = "top"; syncSwitch(); floorsw.classList.add("on"); showCta("Back to corner view");''',
    '''        var fe = lvl === "main" ? planMain : planTop; fe.style.transition = FADE_IN; fe.classList.add("on");
        plan = lvl === "main" ? "main" : "top"; syncSwitch(); floorsw.classList.add("on"); showCta("Back to corner view");''')
# tick: screen sync
rep('''    if (dirty) { drawSides(); dirty = false; }
    requestAnimationFrame(tick);''', '''    if (dirty) { drawSides(); dirty = false; }
    syncScr();
    requestAnimationFrame(tick);''')

NEW = r'''
  // ---- The plan screen (title, details box, Enter Virtual Tour), the tour bar, the rooftop labels and the request form ----
  var PLANBOX = { 30: [0.089, 0.090, 0.975, 0.9986], 20: [0.158, 0.117, 0.898, 0.906] };   // where the plan sits inside the video frame (fractions), measured on the last picture of each flight
  var ROOMS = {                                           // the tour bar: the thumbnails, the clip that ends on each room, and which room each clip belongs to
    30: { list: [["living", "Living Room", "tb30_living.webp", "C01"], ["dining", "Dining Room", "tb30_dining.webp", "C03"], ["kitchen", "Kitchen", "tb30_kitchen.webp", "C05"], ["master", "Master Bedroom", "tb30_master.webp", "C08"]],
          of: { C01: "living", C02: "dining", C03: "dining", C04: "dining", C05: "kitchen", C06: "living", C07: "living", C08: "master", C09: "master", C10: "master", C11: "master", C12: "master", C13: "master", C14: "living", C19: "living", C20: "living" } },
    20: { list: [["living", "Living Room", "tb20_living.webp", "E02"], ["dining", "Dining Room", "tb20_dining.webp", "E03"], ["kitchen", "Kitchen", "tb20_kitchen.webp", "E04"], ["master", "Master Bedroom", "tb20_master.webp", "E06"], ["bed2", "Bedroom 2", "tb20_bed2.webp", "E16"]],
          of: { E01: "living", E02: "living", E03: "dining", E04: "kitchen", E05: "dining", E06: "master", E07: "master", E08: "master", E09: "master", E10: "master", E11: "master", E14: "master", E15: "dining", E16: "bed2", E17: "dining", E18: "living", E19: "living", E20: "living" } }
  };
  var IC = {
    layers: '<svg viewBox="0 0 24 24"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg>',
    waves: '<svg viewBox="0 0 24 24"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>',
    city: '<svg viewBox="0 0 26 24"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/></svg>',
    bars: '<svg viewBox="0 0 24 24"><path d="M3 20h18"/><rect x="4" y="12" width="3.5" height="8"/><rect x="10.2" y="7" width="3.5" height="13"/><rect x="16.5" y="3" width="3.5" height="17"/></svg>',
    plan: '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="1"/><path d="M3.5 10h7V3.5M14 20.5v-7h6.5M10.5 13.5H14"/></svg>',
    tag: '<svg viewBox="0 0 24 24"><path d="M3 12.5V4h8.5l9 9-8.5 8.5-9-9Z"/><circle cx="7.5" cy="8.5" r="1.4"/></svg>',
    coins: '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg>',
    bed: '<svg viewBox="0 0 24 24"><path d="M3 19V6M3 15h18v4M21 15v-2.5a3 3 0 0 0-3-3H10v5.5"/><circle cx="6.5" cy="11.5" r="1.8"/></svg>',
    area: '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="1"/><path d="M3.5 9.5h6v-6M14.5 20.5v-6h6"/></svg>'
  };
  var pscr = document.getElementById("pscr"), pbox = document.getElementById("pbox"), pTitle = document.getElementById("pTitle"), tbar = document.getElementById("tbar"), rscr = document.getElementById("rscr");
  var planLeaving = false, curRoom = "", planNum = 0;
  function gid(i) { return document.getElementById(i); }
  function planUnit(lv) { var id = lv === 30 ? FLOOR_UNIT : FLOOR2_UNIT; return UD && ULV[lv] ? ULV[lv][id] : null; }
  function fillPlan(lv) {
    var u = planUnit(lv); if (!u) return; planNum = u.num;
    var avail = u.status === "available", sea = u.view === "sea", st = avail ? "Available" : "Not available";
    gid("pName").textContent = gid("pbName").textContent = "Residence " + u.num;
    gid("pAvail").className = "p-pill" + (avail ? "" : " na"); gid("pAvail").lastChild.textContent = st;
    gid("pLevel").textContent = "Level " + u.n; gid("pView").textContent = sea ? "Sea View" : "City View";
    gid("pViewIc").innerHTML = (sea ? IC.waves : IC.city).replace("<svg", '<svg width="22" height="22" style="display:block;fill:none;stroke:currentColor;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round"');
    gid("pViewTag").style.gap = "10px"; gid("pViewTag").style.display = "inline-flex";
    gid("pbPrice").textContent = "USD " + fmt(u.price); gid("pbPpm").textContent = "USD " + fmt(u.ppm) + " / m²";
    gid("pbBeds").innerHTML = IC.bed + "<b>" + u.beds + "</b>" + (u.beds === 1 ? "Bedroom" : "Bedrooms");
    gid("pbArea").innerHTML = IC.area + "<b>" + u.total + " m²</b>Total Area";
    var rent = Math.round(u.price * (+u.yld) / 100 / 12 / 10) * 10;
    var rows = [["bars", "Availability", '<i class="' + (avail ? "" : "na") + '"></i>' + st], [sea ? "waves" : "city", "Orientation", sea ? "Sea View" : "City View"], ["layers", "Floor", "Level " + u.n], ["plan", "Layout", "Type " + "ABCDEFGHI".charAt(u.id - 1)],
                ["tag", "Price per m²", "USD " + fmt(u.ppm)], ["bars", "Estimated Rental Yield", u.yld + "% gross"], ["coins", "Estimated Monthly Rent", "USD " + fmt(rent)]];
    gid("pbRows").innerHTML = rows.map(function (r) { return "<li>" + IC[r[0]] + "<span>" + r[1] + "</span><b>" + r[2] + "</b></li>"; }).join("");
    gid("pbImg").src = lv === 30 ? "res30.webp" : "residence.webp";
  }
  function planCalc() {                              // the plan video is moved left and made a little smaller, so the white page has room for the details box on the right
    var w = stage.clientWidth, h = stage.clientHeight, bw = IMG_W * S, bh = IMG_H * S, B = PLANBOX[planLv] || PLANBOX[30], ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, port = w / h < 1;
    var br = pbox.getBoundingClientRect(), tx0, tx1, ty0, ty1;
    if (port) { tx0 = 0.02 * w; tx1 = 0.98 * w; ty0 = 120; ty1 = br.top - 10; }
    else { tx0 = 0.012 * w; tx1 = br.left - 0.012 * w; ty0 = br.top + 30 * ps; ty1 = h - 22 * ps; }
    var sc = Math.min((tx1 - tx0) / (bw * (B[2] - B[0])), (ty1 - ty0) / (bh * (B[3] - B[1])), 1.3), cx = (tx0 + tx1) / 2, cy = (ty0 + ty1) / 2;
    var fx = (B[0] + B[2]) / 2 * bw, fy = (B[1] + B[3]) / 2 * bh;
    stage.style.setProperty("--psc", sc.toFixed(4)); stage.style.setProperty("--pdx", (cx - OX - sc * fx).toFixed(1) + "px"); stage.style.setProperty("--pdy", (cy - OY - sc * fy).toFixed(1) + "px");
  }
  var planLv = 30;
  function showPlanScreen() { planGate = true; planCalc(); stage.classList.add("ps"); pscr.classList.add("on"); }
  function enterPlan(lv) {
    planLv = lv; tour = false; planLeaving = false; curRoom = ""; fillPlan(lv); tourBuild(lv); tbar.classList.remove("on");
    showPlanScreen();
  }
  function leavePlan() {                             // Back to Building: the plan grows back to the full picture, then the flight runs backwards
    if (planLeaving) return; planLeaving = true; planGate = false; stage.classList.remove("ps"); pscr.classList.remove("on");
    setTimeout(function () { planLeaving = false; backFloor(); }, 600);
  }
  function enterTour() {                             // the first clip (the plan zooms in to the front door) plays by itself, then the scroll takes over
    if (!planGate || mode !== "floor" || !wLive || !wItems.length) return;
    planGate = false; tour = true; stage.classList.remove("ps"); pscr.classList.remove("on"); tbar.classList.add("on");
    wFast = false; wT = (wItems[0].t0 + wItems[0].d) / wTotal;
  }
  function backOverview() {                          // Back to Residence overview: the footage runs back to the plan, which then shrinks to make room for the box again
    if (!tour || mode !== "floor") return;
    tour = false; tbar.classList.remove("on"); wFast = false;
    function done() { wBack = false; wTau = 0; wT = 0; wHome(); mode = "floor"; showPlanScreen(); }
    if (wT > 0.996 && wTau / wTotal > 0.996) { wT = wTau = 0; done(); return; }
    mode = "wback"; wT = 0; wBack = true; backBtn.classList.remove("on");
    (function settle() { if (wTau > 0.06) { requestAnimationFrame(settle); return; } done(); })();
  }
  function backClick() {
    if (mode === "floor") { if (tour) backOverview(); else if (planGate) leavePlan(); else backFloor(); }
    else if (mode === "spot") backSpot(); else back();
  }
  function tourBuild(lv) {
    var R = ROOMS[lv], u = planUnit(lv), h = "";
    R.list.forEach(function (r) { h += '<button type="button" class="tb" data-r="' + r[0] + '"><span class="im"><img src="' + r[2] + '" alt="" draggable="false"></span><span>' + r[1] + "</span></button>"; });
    h += '<i class="tb-sep"></i><div class="tb-info"><em>' + (u ? u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms") : "") + "</em><b>" + (u ? u.total + " m²" : "") + "</b></div>";
    tbar.innerHTML = h;
  }
  function jumpRoom(r) {
    var R = ROOMS[wLvl], arr = null, i;
    for (i = 0; i < R.list.length; i++) if (R.list[i][0] === r) arr = R.list[i][3];
    for (i = 0; i < wItems.length; i++) if (wItems[i].id === arr) { wFast = true; wT = (wItems[i].t0 + wItems[i].d) / wTotal; return; }
  }
  tbar.addEventListener("click", function (e) { var b = e.target.closest && e.target.closest(".tb"); if (b && tour) jumpRoom(b.getAttribute("data-r")); });
  function tourSync() {                              // the thumbnail of the room the footage is in
    if (!tour) return;
    var it = wItems[wItemAt(wTau, 1)], r = it ? ROOMS[wLvl].of[it.id] : "";
    if (r && r !== curRoom) { curRoom = r; [].forEach.call(tbar.children, function (b) { if (b.classList.contains("tb")) b.classList.toggle("on", b.getAttribute("data-r") === r); }); }
  }
  gid("pbTour").addEventListener("click", enterTour);

  // the back button's place and words follow the screen
  function syncScr() {
    var s = mode === "roof" ? "roof" : (mode === "floor" || mode === "wback") ? (tour ? "tour" : "plan") : "";
    if (s !== curScr) {
      curScr = s; stage.setAttribute("data-scr", s);
      backBtn.textContent = s === "tour" ? "← Back to Residence " + planNum + " Overview" : s === "plan" || s === "roof" ? "← Back to Building" : "← Back";
      if (s === "plan") planCalc();
    }
    rscr.classList.toggle("on", s === "roof" && cta.classList.contains("on"));
  }

  // rooftop labels: positions are fractions of the corner picture; Pool and Terrace open their photo
  var RLAB = [
    { id: "pool", t: "Pool", img: "area_pool.webp", dot: [0.175, 0.405], lab: [0.165, 0.30], ic: IC.waves },
    { id: "terrace", t: "Terrace", img: "area_terrace.webp", dot: [0.300, 0.575], lab: [0.300, 0.485], ic: '<svg viewBox="0 0 24 24"><path d="M4 4h16l-8 9-8-9Z"/><path d="M12 13v7M8 20h8"/></svg>' },
    { id: "wellness", t: "Wellness Center", dot: [0.835, 0.435], lab: [0.905, 0.435], ic: '<svg viewBox="0 0 24 24"><path d="M12 20c-4 0-7-2.6-7.5-6.5C7.6 13.5 10 14.8 12 17c2-2.200 4.400-3.500 7.500-3.500C19 17.400 16 20 12 20Z"/><path d="M12 17c-2.500-2-3-6-0-12 3 6 2.500 10 0 12Z"/></svg>' },
    { id: "gym", t: "Gym", dot: [0.775, 0.615], lab: [0.875, 0.615], ic: '<svg viewBox="0 0 24 24"><path d="M3 9v6M6 6v12M18 6v12M21 9v6M6 12h12"/></svg>' }
  ];
  var rlabs = gid("rlabs"), rsvg = gid("rsvg"), rEls = [];
  RLAB.forEach(function (r) {
    var el = document.createElement(r.img ? "button" : "span"); el.className = "rl"; if (r.img) { el.type = "button"; el.addEventListener("click", function () { openArea(r); }); }
    el.innerHTML = r.ic + "<span>" + r.t + "</span>"; rlabs.appendChild(el); rEls.push(el);
  });
  function placeRoof() {
    if (!rEls || !rEls.length) return;
    var ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, bw = IMG_W * S, bh = IMG_H * S, lines = "";
    RLAB.forEach(function (r, i) {
      var lx = OX + r.lab[0] * bw, ly = OY + r.lab[1] * bh, dx = OX + r.dot[0] * bw, dy = OY + r.dot[1] * bh;
      rEls[i].style.transform = "translate(" + lx + "px," + ly + "px) translate(-50%,-50%) scale(" + ps + ")";
      lines += '<line x1="' + lx + '" y1="' + ly + '" x2="' + dx + '" y2="' + dy + '"/><circle cx="' + dx + '" cy="' + dy + '" r="' + (5 * Math.max(.7, ps)) + '"/>';
    });
    rsvg.innerHTML = lines;
  }
  gid("rbMain").addEventListener("click", function () { if (mode === "roof") goTop("main"); });
  gid("rbTop").addEventListener("click", function () { if (mode === "roof") goTop("top"); });
  var apop = gid("apop"), modal = gid("modal");
  function openArea(r) { gid("apImg").src = r.img; gid("apTitle").textContent = r.t; apop.classList.add("on"); apop.setAttribute("aria-hidden", "false"); }
  function closeOv(o) { o.classList.remove("on"); o.setAttribute("aria-hidden", "true"); }
  [apop, modal].forEach(function (o) {
    o.addEventListener("click", function (e) { if (e.target === o || (e.target.closest && e.target.closest(".x"))) closeOv(o); });
    o.addEventListener("pointerdown", function (e) { e.stopPropagation(); });
  });
  window.addEventListener("keydown", function (e) { if (e.key === "Escape" && (apop.classList.contains("on") || modal.classList.contains("on"))) { closeOv(apop); closeOv(modal); e.stopImmediatePropagation(); e.preventDefault(); } }, true);
  gid("req").addEventListener("click", function () { modal.classList.add("on"); modal.setAttribute("aria-hidden", "false"); });
  [].forEach.call(gid("mOpts").children, function (b) { b.addEventListener("click", function () { [].forEach.call(gid("mOpts").children, function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }); }); });
  gid("mForm").addEventListener("submit", function (e) { e.preventDefault(); });   // sending the request is still to come
'''
MARK = '  // ---- Rooftop corner view: a hover spot by the fire pit opens the terrace view'
rep(MARK, NEW + '\n' + MARK)
# the old no-op handler for the Request button
rep('  document.getElementById("req").addEventListener("click", function () { /* the request form is still to come */ });\n', '')
# layout: the rooftop labels follow the picture
rep('    drawGrid(); dirty = true;\n  }', '    drawGrid(); dirty = true; if (typeof placeRoof === "function") placeRoof();\n  }')

open(W + 'artifact_tpl.html', 'w').write(t)
print('patched', len(t))
