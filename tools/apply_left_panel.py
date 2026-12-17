#!/usr/bin/env python3
"""Left panel, new design (front screen). Two glass boxes on the left, the explorer on top and the finder under it:

  PROJECT EXPLORER   3 x 2 buttons: Inventory (the building and level card), Brochure (the brochure pop-up), Trailer,
                     Rooftop (flies to the rooftop), Amenities (the social terrace), Lobby. Trailer and Lobby have no clip on
                     this page yet: they show a short "coming soon" note.
  RESIDENCE FINDER   Starting Price (USD) / Bedrooms | Residence Size / Floor Selection / Orientation, then the number of
                     matching residences with Reset, then the blue "Explore Available Residences" button (it shows the
                     matching residences on the building, as the old View Options button did).

The element ids stay the same (filters, lnav, lnAvail, lnRoof, lnSocial, lnBro, matchBtn, matchN, resetBtn, fLevel ...), so
the scripts and the public build keep working. Request Information leaves the menu box: the front screen shows the
usual Request Information button at the top right instead. Idempotent. Usage: apply_left_panel.py <html files...>"""
import re, sys

CSS = r'''/* ---- Left panel, new design: Project Explorer on top, Residence Finder under it (apply_left_panel.py) ---- */
.px-h { display: flex; align-items: center; gap: 12px; margin: 0 0 calc(12px * var(--gv, 1)); font: 500 12px/1 var(--font-body); letter-spacing: .24em; text-transform: uppercase; color: var(--cream); white-space: nowrap; }
.px-h::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, rgba(255, 255, 255, .34), rgba(255, 255, 255, .06)); }
#lnav { padding: calc(16px * var(--gv, 1)) 18px calc(18px * var(--gv, 1)); }
.px-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: calc(8px * var(--gv, 1)) 8px; }
.px-b { display: flex; align-items: center; justify-content: center; gap: 8px; min-width: 0; padding: calc(11px * var(--gv, 1)) 4px; border-radius: 10px; cursor: pointer; white-space: nowrap;
  font: 500 14px/1 var(--font-body); color: var(--cream); background: rgba(255, 255, 255, .07); border: 1px solid rgba(255, 255, 255, .28); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .10); transition: background .2s ease, border-color .2s ease; }
.px-b:hover { background: rgba(255, 255, 255, .17); border-color: rgba(255, 255, 255, .5); color: #fff; }
.px-b svg { width: 19px; height: 19px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
.px-b:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
#filters .px-h { margin-bottom: calc(14px * var(--gv, 1)); }
#filters .f-g h4 { font-size: 15px; color: var(--cream-dim); }
.f-count { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-top: calc(16px * var(--gv, 1)); padding-top: calc(14px * var(--gv, 1)); border-top: 1px solid rgba(255, 255, 255, .2); }
.f-count .fc { display: flex; align-items: center; gap: 12px; }
#fCount { font: 400 40px/1 var(--font-display, var(--font-body)); color: #fff; font-variant-numeric: tabular-nums; }
.f-count .fc span { font: 500 14px/1.25 var(--font-body); color: var(--cream-dim); }
#resetBtn { margin: 0; padding: 6px 4px; font-size: 14.5px; }
#matchBtn { margin-top: calc(14px * var(--gv, 1)); gap: 12px; font-size: 13.5px; letter-spacing: .14em; text-transform: uppercase;
  background: linear-gradient(180deg, rgba(54, 106, 172, .9), rgba(28, 68, 124, .92)); border: 1px solid rgba(190, 215, 245, .55); box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 8px 20px rgba(8, 22, 48, .3); }
#matchBtn:hover { background: linear-gradient(180deg, rgba(66, 122, 192, .94), rgba(34, 80, 142, .95)); }
#matchBtn.on { background: linear-gradient(180deg, rgba(84, 140, 210, .96), rgba(40, 92, 160, .96)); border-color: #fff; }
#pxToast { position: absolute; z-index: 30; left: 50%; bottom: max(84px, calc(env(safe-area-inset-bottom, 0px) + 84px)); transform: translate(-50%, 10px); padding: 12px 22px; border-radius: 999px; pointer-events: none; opacity: 0;
  font: 500 15px/1 var(--font-body); color: #fff; white-space: nowrap; background: rgba(40, 46, 56, .62); border: 1px solid rgba(255, 255, 255, .25); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px); transition: opacity .3s ease, transform .3s ease; }
#pxToast.on { opacity: 1; transform: translate(-50%, 0); }
#stage.intro #lnav { transition-delay: 0s, 0s, 0s; }
#stage.intro #filters { transition-delay: .18s, .18s, 0s; }
@media (min-aspect-ratio: 1/1) { #ui:not(.hide) ~ #req { opacity: 1; pointer-events: auto; left: auto; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); bottom: auto; } }   /* Request Information is no longer in the menu box: the front screen shows it at the top right, like every other screen */
/* ---- end left panel ---- */
'''

ICON = {
    "inv": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5Z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/></svg>',
    "bro": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.2C9.6 4.6 6.4 4.3 3 5.3v13.4c3.4-1 6.6-.7 9 .9 2.4-1.6 5.6-1.9 9-.9V5.3c-3.4-1-6.6-.7-9 .9Z"/><path d="M12 6.2v13.4"/></svg>',
    "trl": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M10 8.6v6.8l5.6-3.4Z"/></svg>',
    "roof": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></svg>',
    "am": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 11V8.5A2.5 2.5 0 0 1 7.5 6h9A2.5 2.5 0 0 1 19 8.5V11"/><path d="M3.5 11A1.5 1.5 0 0 1 5 12.5V14h14v-1.5a1.5 1.5 0 0 1 3 0V17a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-4.5A1.5 1.5 0 0 1 3.5 11Z"/><path d="M5 18v2M19 18v2"/></svg>',
    "lob": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 21h18"/><path d="M5 21V3.5h14V21"/><path d="M9 21v-9.5a3 3 0 0 1 6 0V21"/><path d="M12 8.5V8"/></svg>',
}

def b(id_, ic, label, extra=""):
    return '<button type="button" class="px-b" id="%s"%s>%s<span>%s</span></button>' % (id_, extra, ICON[ic], label)

NAV = ('    <nav id="lnav" class="panel" aria-label="Project Explorer"><h3 class="px-h">Project Explorer</h3><div class="px-grid">'
       + b("lnAvail", "inv", "Inventory") + b("lnBro", "bro", "Brochure", ' aria-haspopup="dialog"') + b("lnTrailer", "trl", "Trailer")
       + b("lnRoof", "roof", "Rooftop") + b("lnSocial", "am", "Amenities") + b("lnLobby", "lob", "Lobby")
       + '</div></nav>\n')

FILTERS = r'''    <aside id="filters" class="panel" aria-label="Residence Finder">
      <h3 class="px-h">Residence Finder</h3>
      <div class="f-g"><h4>Starting Price (USD)</h4><div class="f-chips" data-g="price">
        <button type="button" class="f-chip" data-v="350" aria-pressed="false">$350,000</button><button type="button" class="f-chip" data-v="500" aria-pressed="false">$500,000</button><button type="button" class="f-chip" data-v="750" aria-pressed="false">$750,000+</button></div></div>
      <div class="f-row"><div class="f-g"><h4>Bedrooms</h4><div class="f-chips" data-g="beds">
        <button type="button" class="f-chip" data-v="1" aria-pressed="false">1</button><button type="button" class="f-chip" data-v="2" aria-pressed="false">2</button><button type="button" class="f-chip" data-v="3" aria-pressed="false">3</button></div></div>
      <i class="f-sep" aria-hidden="true"></i>
      <div class="f-g"><h4>Residence Size</h4><div class="f-chips" data-g="area">
        <button type="button" class="f-chip" data-v="60" aria-pressed="false">60 m&sup2;</button><button type="button" class="f-chip" data-v="80" aria-pressed="false">80 m&sup2;</button><button type="button" class="f-chip" data-v="110" aria-pressed="false">110 m&sup2;</button></div></div></div>
      <div class="f-g"><h4>Floor Selection</h4><div class="f-floor">
        <button type="button" class="f-arrow" id="fPrev" aria-label="Lower level"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M9 2L4 7l5 5"/></svg></button>
        <div class="f-sel"><select id="fLevel" aria-label="Level"></select><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></div>
        <button type="button" class="f-arrow" id="fNext" aria-label="Higher level"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5 2l5 5-5 5"/></svg></button></div></div>
      <div class="f-g"><h4>Orientation</h4><div class="f-chips" data-g="view">
        <button type="button" class="f-chip ic" data-v="sea" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>Sea View</button><button type="button" class="f-chip ic" data-v="city" aria-pressed="false"><svg viewBox="0 0 26 24" aria-hidden="true"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/></svg>City View</button></div></div>
      <div class="f-count"><div class="fc"><b id="fCount">&ndash;</b><span id="fCountT">Matching<br>residences</span></div>
        <button id="resetBtn" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.6-5.9"/><path d="M20 4v5h-5"/></svg>Reset</button></div>
      <button id="matchBtn" type="button" aria-pressed="false" title="Show the matching residences on the building"><span id="matchN">Explore Available Residences</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></button>
    </aside>
'''

MATCH_OLD = 'function matchText() { matchN.textContent = (availOn ? "Hide Options" : "View Options") + " (" + matchCnt + ")"; }'
MATCH_NEW = ('function matchText() { matchN.textContent = availOn ? "Hide Available Residences" : "Explore Available Residences"; '
             'var fc = document.getElementById("fCount"), ft = document.getElementById("fCountT"); if (fc) fc.textContent = matchCnt; '
             'if (ft) ft.innerHTML = matchCnt === 1 ? "Matching<br>residence" : "Matching<br>residences"; }   // the left panel: the count sits above the button (apply_left_panel.py)')

TOP_OLD = 'f.style.top = t0.toFixed(1) + "px"; n.style.top = (t0 + (f.offsetHeight * k + G) * ps).toFixed(1) + "px";'
TOP_NEW = 'n.style.top = t0.toFixed(1) + "px"; f.style.top = (t0 + (n.offsetHeight * k + G) * ps).toFixed(1) + "px";   // the explorer on top, the finder under it'

REQ_OLD = '  gid("lnReq").addEventListener("click", function () { gid("req").click(); });\n'
SOON = ('  (function () {                                   // Trailer and Lobby: no clip on this page yet\n'
        '    var t = document.createElement("div"), tm = 0; t.id = "pxToast"; t.setAttribute("role", "status"); stage.appendChild(t);\n'
        '    function soon(w) { t.textContent = w + ": coming soon"; t.classList.add("on"); clearTimeout(tm); tm = setTimeout(function () { t.classList.remove("on"); }, 2200); }\n'
        '    gid("lnTrailer").addEventListener("click", function () { soon("Trailer"); });\n'
        '    gid("lnLobby").addEventListener("click", function () { soon("Lobby"); });\n'
        '  })();\n')

def patch(s):
    ch = []
    # CSS (a previous version is replaced)
    if "/* ---- Left panel, new design" in s:
        s2 = re.sub(r"/\* ---- Left panel, new design.*?/\* ---- end left panel ---- \*/\n", lambda m: CSS, s, count=1, flags=re.S)
        if s2 != s: ch.append("css updated"); s = s2
    else:
        a = "@media (max-aspect-ratio: 1/1) { #lnav { display: none; } }\n"
        if a not in s: sys.exit("css anchor missing")
        s = s.replace(a, a + CSS, 1); ch.append("css")
    # markup: the explorer first, then the finder
    m = re.search(r'    <(?:aside id="filters"|nav id="lnav").*?</(?:aside|nav)>\n(?:    <(?:aside id="filters"|nav id="lnav").*?</(?:aside|nav)>\n)', s, flags=re.S)
    if not m: sys.exit("panel markup missing")
    new = NAV + FILTERS
    if m.group(0) != new: s = s[:m.start()] + new + s[m.end():]; ch.append("html")
    for old, nw, tag in ((MATCH_OLD, MATCH_NEW, "matchText"), (TOP_OLD, TOP_NEW, "order")):
        if old in s: s = s.replace(old, nw, 1); ch.append(tag)
        elif nw not in s: sys.exit(tag + " anchor missing")
    if REQ_OLD in s: s = s.replace(REQ_OLD, SOON, 1); ch.append("js")
    elif SOON not in s: sys.exit("lnReq anchor missing")
    return s, ch

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); s, ch = patch(s); open(f, "w").write(s); print(f, ch)
