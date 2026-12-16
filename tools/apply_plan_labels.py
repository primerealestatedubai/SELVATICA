# Top view (Main floor / Top floor plans): the hover highlight is replaced by blue pill buttons with a leader line and dot,
# the same look as the rooftop corner view and the Social Area. The buttons are clickable but do nothing yet.
# Positions are fractions of the plan picture (lab = pill centre, dot = the spot it points at).
# usage: python3 tools/apply_plan_labels.py <html file> ...
import sys
CSS = '''#xscr { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .55s ease; font-family: var(--font-body); }
#xscr.on { opacity: 1; }
#xsvg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
#xsvg line { stroke: #fff; stroke-width: 1.6; opacity: .95; }
#xsvg circle { fill: #fff; stroke: rgba(10, 24, 50, .45); stroke-width: 1; }
#xscr [data-p] { opacity: 0; pointer-events: none !important; transition: opacity .45s ease, filter .2s ease; }
#xscr[data-p="main"] [data-p="main"], #xscr[data-p="top"] [data-p="top"] { opacity: 1; }
#xscr[data-p="main"].on button[data-p="main"], #xscr[data-p="top"].on button[data-p="top"] { pointer-events: auto !important; }
'''
HTML = '  <div id="xscr" data-p="main"><svg id="xsvg" aria-hidden="true"></svg><div id="xlabs"></div></div>\n'
JS = r'''
  // Top view buttons (Main floor / Top floor): fractions of the plan picture; lab = pill centre, dot = what it points at. They do nothing yet when clicked.
  var XLAB = {
    main: [
      { t: "Pool", lab: [0.253, 0.236], dot: [0.253, 0.298], ic: IC.waves },
      { t: "Terrace", lab: [0.2156, 0.520], dot: [0.2156, 0.628], ic: '<svg viewBox="0 0 24 24"><path d="M4 4h16l-8 9-8-9Z"/><path d="M12 13v7M8 20h8"/></svg>' },
      { t: "Pilates Room", lab: [0.325, 0.861], dot: [0.345, 0.694], ic: '<svg viewBox="0 0 24 24"><path d="M3 17h18M5.5 17v3M18.5 17v3"/><path d="M6 13.5h12M8 13.5V10.5h8v3"/><circle cx="12" cy="6.5" r="2"/></svg>' },
      { t: "Gym", lab: [0.494, 0.861], dot: [0.509, 0.694], ic: '<svg viewBox="0 0 24 24"><path d="M3 9v6M6 6v12M18 6v12M21 9v6M6 12h12"/></svg>' },
      { t: "Yoga Rooms", lab: [0.631, 0.861], dot: [0.667, 0.694], ic: '<svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="2"/><path d="M12 8v4.5M6.5 12.5c2 1.2 3.7 1.2 5.5 0 1.800 1.200 3.500 1.200 5.500 0M4.5 19c3-.8 5-3.500 7.500-3.500s4.500 2.700 7.500 3.500"/></svg>' },
      { t: "Beauty Room", lab: [0.775, 0.861], dot: [0.724, 0.694], ic: '<svg viewBox="0 0 24 24"><path d="M12 3l1.900 5.100L19 10l-5.100 1.900L12 17l-1.900-5.100L5 10l5.100-1.900Z"/><path d="M19 16v4M17 18h4"/></svg>' },
      { t: "Wellness Center", lab: [0.789, 0.353], dot: [0.781, 0.556], ic: '<svg viewBox="0 0 24 24"><path d="M12 19c-2.500-2-3.500-4.500-3.500-7S10 6.500 12 4.500c2 2 3.500 5 3.500 7.500s-1 5-3.500 7Z"/><path d="M12 19c-3.500 0-7-2-8.500-6 2.200-.6 4.300-.3 6 .8"/><path d="M12 19c3.500 0 7-2 8.500-6-2.200-.6-4.300-.3-6 .8"/></svg>' }
    ],
    top: [
      { t: "BBQ Area", lab: [0.369, 0.861], dot: [0.375, 0.656], ic: '<svg viewBox="0 0 24 24"><path d="M4.5 10h15a7.5 7.5 0 0 1-15 0Z"/><path d="M8.5 20.5l1.8-3.5M15.5 20.5l-1.8-3.5M9 3.5l.7 2.5M12 2.5V6M15 3.5l-.7 2.5"/></svg>' },
      { t: "Firepit", lab: [0.531, 0.861], dot: [0.548, 0.692], ic: '<svg viewBox="0 0 24 24"><path d="M12 3c.5 3.500 4.500 5 4.500 9.500a4.500 4.500 0 0 1-9 0c0-2 1-3.200 2-4.200.3 1.500 1 2.200 1.800 2.500C11.200 8.500 11 5.500 12 3Z"/><path d="M5 21h14"/></svg>' },
      { t: "Pool", lab: [0.706, 0.861], dot: [0.706, 0.700], ic: IC.waves },
      { t: "Solarium", lab: [0.6625, 0.344], dot: [0.6625, 0.564], ic: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.500v2.500M12 19v2.500M2.500 12H5M19 12h2.500M5.300 5.300l1.800 1.800M16.900 16.900l1.800 1.800M5.300 18.700l1.800-1.800M16.900 7.100l1.800-1.800"/></svg>' }
    ]
  };
  var xscr = gid("xscr"), xsvg = gid("xsvg"), xlabs = gid("xlabs"), xEls = [];
  ["main", "top"].forEach(function (k) {
    XLAB[k].forEach(function (r) {
      var el = document.createElement("button"); el.type = "button"; el.className = "rl"; el.setAttribute("data-p", k);
      el.innerHTML = r.ic + "<span>" + r.t + "</span>"; xlabs.appendChild(el); xEls.push({ el: el, r: r, k: k });   // nothing happens on click yet
    });
  });
  function placeX() {
    if (!xEls.length) return;
    var ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, bw = IMG_W * S, bh = IMG_H * S, g = { main: "", top: "" };
    xEls.forEach(function (o) {
      var r = o.r, lx = OX + r.lab[0] * bw, ly = OY + r.lab[1] * bh, dx = OX + r.dot[0] * bw, dy = OY + r.dot[1] * bh;
      o.el.style.transform = "translate(" + lx + "px," + ly + "px) translate(-50%,-50%) scale(" + ps + ")";
      g[o.k] += '<line x1="' + lx + '" y1="' + ly + '" x2="' + dx + '" y2="' + dy + '"/><circle cx="' + dx + '" cy="' + dy + '" r="' + (5 * Math.max(.7, ps)) + '"/>';
    });
    xsvg.innerHTML = '<g data-p="main">' + g.main + '</g><g data-p="top">' + g.top + '</g>';
  }
'''
EDITS = [
 ('.rb:focus-visible, button.rl:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }\n',
  '.rb:focus-visible, button.rl:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }\n' + CSS),
 ('  <div id="glass"></div>\n', HTML + '  <div id="glass"></div>\n'),
 ('    if (typeof placeSoc === "function") placeSoc();\n  }\n', '    if (typeof placeSoc === "function") placeSoc();\n    if (typeof placeX === "function") placeX();\n  }\n' + JS),
 # no hover highlight and no click on the areas any more
 ('    if (mode === "top") { topHover(e); return; }\n', '    if (mode === "top") return;                       // the plan areas no longer light up on hover: the blue buttons are the way in\n'),
 ('      if (hotArea && !(e.target && e.target.closest && e.target.closest("button"))) openArea(hotArea.name);\n', ''),
 # show / hide with the plan, switch with Main floor / Top floor
 ('    groups.main.style.display = plan === "main" ? "" : "none"; groups.top.style.display = plan === "top" ? "" : "none";\n',
  '    groups.main.style.display = plan === "main" ? "" : "none"; groups.top.style.display = plan === "top" ? "" : "none";\n    var xs = document.getElementById("xscr"); if (xs) xs.setAttribute("data-p", plan);\n'),
]
def patch(s):
    # the on / off toggles of the areas layer also drive the buttons
    s = s.replace('areasSvg.classList.add("on")', 'areasSvg.classList.add("on"); xscr.classList.add("on"); placeX()')
    s = s.replace('areasSvg.classList.remove("on")', 'areasSvg.classList.remove("on"); xscr.classList.remove("on")')
    return s
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'id="xscr"' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    s = patch(s)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
