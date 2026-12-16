# Social Area screen: five labels with leader lines on the terrace picture (Relaxation Area, Pickleball Court, BBQ Area, Children's Playground, Children's Pool),
# same look as the rooftop labels. Positions are fractions of the picture, measured from the supplied mock-up (pill centre, leader start, dot).
# usage: python3 tools/apply_social_labels.py <html file> ...
import sys
CSS = '''#sscr { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .55s ease; font-family: var(--font-body); }
#sscr.on { opacity: 1; }
#sscr * { pointer-events: none !important; }
#ssvg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
#ssvg line { stroke: #fff; stroke-width: 1.6; opacity: .95; }
#ssvg circle { fill: #fff; stroke: rgba(10, 24, 50, .45); stroke-width: 1; }
.rl.two { padding: 6px 24px 6px 16px; } .rl.two span { font-size: 18px; line-height: 23px; }   /* the two-line label (Children's Playground) */
'''
HTML = '  <div id="sscr"><svg id="ssvg" aria-hidden="true"></svg><div id="slabs"></div></div>\n'
JS = r'''
  // Social Area labels: positions are fractions of the terrace picture; lab = pill centre, dot = what it points at, ls = where the leader leaves the pill
  var SLAB = [
    { t: "Relaxation Area", lab: [0.4128, 0.2822], dot: [0.4132, 0.4148], ic: '<svg viewBox="0 0 24 24"><path d="M3.5 6.5l5.5 7.5h12"/><path d="M9 14v4M21 14v4M3 18h18"/><circle cx="3.5" cy="5.2" r="1.2"/></svg>' },
    { t: "Pickleball Court", lab: [0.5856, 0.2363], dot: [0.5857, 0.3468], ic: '<svg viewBox="0 0 24 24"><rect x="4.5" y="2.5" width="10.5" height="12" rx="5" transform="rotate(-38 9.75 8.5)"/><path d="M12.2 14.6l4.6 5.2M15 13.2l5 5.6"/><circle cx="5.6" cy="19" r="1.7"/></svg>' },
    { t: "BBQ Area", lab: [0.7625, 0.2452], dot: [0.7403, 0.3613], ls: [0.7403, 0.2452], ic: '<svg viewBox="0 0 24 24"><path d="M4.5 10h15a7.5 7.5 0 0 1-15 0Z"/><path d="M8.5 20.5l1.8-3.5M15.5 20.5l-1.8-3.5M9 3.5l.7 2.5M12 2.5V6M15 3.5l-.7 2.5"/></svg>' },
    { t: "Children’s<br>Playground", two: true, lab: [0.4575, 0.7139], dot: [0.5559, 0.7136], ic: '<svg viewBox="0 0 24 24"><path d="M4.5 21V4M9 21V4M4.5 8.5H9M4.5 13H9M4.5 17.5H9"/><path d="M9 4.5h3a6.5 6.5 0 0 1 6.5 6.5v10M16.5 21h4.5"/></svg>' },
    { t: "Children’s Pool", lab: [0.8941, 0.6445], dot: [0.8600, 0.7590], ls: [0.8600, 0.6445], ic: IC.waves }
  ];
  var slabs = gid("slabs"), ssvg = gid("ssvg"), sscr = gid("sscr"), sEls = [];
  SLAB.forEach(function (r) {
    var el = document.createElement("span"); el.className = "rl" + (r.two ? " two" : "");
    el.innerHTML = r.ic + "<span>" + r.t + "</span>"; slabs.appendChild(el); sEls.push(el);
  });
  function placeSoc() {
    if (!sEls || !sEls.length) return;
    var ps = parseFloat(stage.style.getPropertyValue("--ps")) || 1, bw = IMG_W * S, bh = IMG_H * S, lines = "";
    SLAB.forEach(function (r, i) {
      var lx = OX + r.lab[0] * bw, ly = OY + r.lab[1] * bh, dx = OX + r.dot[0] * bw, dy = OY + r.dot[1] * bh, ls = r.ls || r.lab, sx = OX + ls[0] * bw, sy = OY + ls[1] * bh;
      sEls[i].style.transform = "translate(" + lx + "px," + ly + "px) translate(-50%,-50%) scale(" + ps + ")";
      lines += '<line x1="' + sx + '" y1="' + sy + '" x2="' + dx + '" y2="' + dy + '"/><circle cx="' + dx + '" cy="' + dy + '" r="' + (5 * Math.max(.7, ps)) + '"/>';
    });
    ssvg.innerHTML = lines;
  }
'''
EDITS = [
 ('.rb:focus-visible, button.rl:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }\n',
  '.rb:focus-visible, button.rl:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }\n' + CSS),
 ('  <div id="glass"></div>\n', HTML + '  <div id="glass"></div>\n'),
 ('    rsvg.innerHTML = lines;\n  }\n', '    rsvg.innerHTML = lines;\n    if (typeof placeSoc === "function") placeSoc();\n  }\n' + JS),
 ('    rscr.classList.toggle("on", s === "roof" && cta.classList.contains("on"));\n',
  '    rscr.classList.toggle("on", s === "roof" && cta.classList.contains("on"));\n    sscr.classList.toggle("on", mode === "social");\n'),
 ('        vsoc.pause(); mode = "social"; backBtn.classList.add("on"); vload(vsocr);',
  '        vsoc.pause(); mode = "social"; placeSoc(); backBtn.classList.add("on"); vload(vsocr);'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'id="sscr"' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
