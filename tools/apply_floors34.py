#!/usr/bin/env python3
"""Building levels 1 to 34, the brochure floor plans and the price list on the level card (building hover, right box).

- Levels: the tower now has 34 levels. Level 1 is the short apartment floor right of the lobby, below the first podium floor;
  the 32 full floors are levels 2 to 33; the stepped rooftop storey is level 34. The rooftop is no longer a hover target
  of its own: it is level 34, and the Rooftop button in the Project Explorer is the way to the rooftop amenities.
- Plans: the brochure's Typical Floor (units 01 to 09) for levels 1 to 32, the Penthouse plan (units 01 to 06) for 33 and 34.
  The new plans are the mirror of the old one, so Sea View is now on the left of the plan and City View on the right.
- Data: the price list of the Inventory pop-up (tools/inventory_list.json: size, price, a / r / s) for status, size and
  price; units not on the list are sold. Sizes of unlisted units: typical floor A / B (brochure), penthouse sizes.
  Bedrooms, bathrooms and the interior / terrace split keep units.json for the typical units; penthouses: A 3 bedrooms,
  B 2 bedrooms, 3 bathrooms.
Idempotent. Usage: apply_floors34.py <html files...>"""
import re, sys, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = json.dumps(json.load(open(os.path.join(HERE, "inventory_list.json"))), separators=(",", ":"))
PLANS = open(os.path.join(HERE, "plans34.json")).read().strip()

R = []   # (old, new) pairs, each old must occur exactly once (or new already present)

R.append(('''  var bands = [], k;
  for (k = 0; k < COUNT; k++) {
    bands.push({ kind: "floor", n: COUNT - k, x0: k >= PODIUM_FROM ? PODIUM_X0 : X0, x1: X1, y0: TOP + k * PITCH, y1: TOP + (k + 1) * PITCH });
  }
  var roof = { kind: "roof", n: "Roof", x0: X0, x1: X1, y0: ROOF.y0, y1: ROOF.y1 };
''', '''  var NF = 34, LOW = { x0: 877, y1: 858 };          // 34 levels: level 1 is the short floor right of the lobby (below the first podium floor), levels 2 to 33 the full floors, level 34 the rooftop storey
  var roof = { kind: "floor", shape: "roof", n: NF, x0: X0, x1: X1, y0: ROOF.y0, y1: ROOF.y1 };   // the rooftop storey is level 34 (the Rooftop button in the menu box is the way to the amenities)
  var bands = [roof], k;                           // top to bottom: bands[NF - n] is level n
  for (k = 0; k < COUNT; k++) {
    bands.push({ kind: "floor", n: COUNT + 1 - k, x0: k >= PODIUM_FROM ? PODIUM_X0 : X0, x1: X1, y0: TOP + k * PITCH, y1: TOP + (k + 1) * PITCH });
  }
  bands.push({ kind: "floor", n: 1, x0: LOW.x0, x1: X1, y0: TOP + COUNT * PITCH, y1: LOW.y1 });
'''))
R.append(('''    if (iy < ROOF.y0 || iy >= TOP + COUNT * PITCH) return null;''', '''    if (iy < ROOF.y0 || iy >= LOW.y1) return null;'''))
R.append(('''    if (ix < X0 || ix > X1) return null;
    var b = bands[Math.floor((iy - TOP) / PITCH)];''', '''    if (ix < X0 || ix > X1) return null;
    var b = iy >= TOP + COUNT * PITCH ? bands[NF - 1] : bands[1 + Math.floor((iy - TOP) / PITCH)];'''))
R.append(('''    if (b.kind === "roof") {
      var sx = (ROOF.split - b.x0) * S''', '''    if (b.shape === "roof") {
      var sx = (ROOF.split - b.x0) * S'''))
R.append(('''  var ROOF_LEVEL = 33, PLAN_FROM = 1, PLAN_TO = 32, UNIT_COUNT = 9;   // the plan below is shared by levels 1 to 32 (the podium levels use it too)''',
          '''  var ROOF_LEVEL = 0, PLAN_FROM = 1, PLAN_TO = 34, PH_FROM = 33, UNIT_COUNT = 9;   // levels 1 to 32: the typical floor plan (9 units); 33 and 34: the penthouse plan (6 units)
  function uc(n) { return n >= PH_FROM ? 6 : 9; }'''))
# the plans: the typical floor and the penthouse floor (brochure), one SVG whose content follows the level
R.append(('''  function buildPlan() {                           // one SVG for the whole plan; the status, filters and selection only toggle classes on each unit
    var ns = "http://www.w3.org/2000/svg", svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", PLAN.vb.join(" ")); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "Floor plan");
    var defs = '<defs><pattern id="hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<rect width="22" height="22" fill="rgba(255,97,118,.14)"/><rect width="5" height="22" fill="rgba(255,120,138,.34)"/></pattern></defs>';
    var g = Object.keys(PLAN.units).sort(function (a, b) { return a - b; }).map(function (id) {
      var u = PLAN.units[id];
      return '<g class="u" id="u-' + id + '" data-u="' + id + '"><path d="' + u.d + '"/><text x="' + u.c[0] + '" y="' + u.c[1] + '">' + id + '</text><title>Unit ' + id + '</title></g>';
    }).join("");
    svg.innerHTML = defs + g + '<g style="pointer-events:none"><use id="popUse" href="#u-1"/></g>'; cMap.insertBefore(svg, cMap.firstChild); planSvg = svg;
    var pop = svg.querySelector("#popUse"), popId = 0, XL = "http://www.w3.org/1999/xlink";
    function popTo(id) {''', '''  var planKind = "";
  function planFill(kind) {                         // the plan of a level: "typ" (levels 1 to 32) or "ph" (33 and 34)
    if (kind === planKind || !planSvg) return; planKind = kind;
    var P = PLANS[kind], defs = '<defs><pattern id="hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<rect width="22" height="22" fill="rgba(255,97,118,.14)"/><rect width="5" height="22" fill="rgba(255,120,138,.34)"/></pattern></defs>';
    var g = Object.keys(P.units).sort(function (a, b) { return a - b; }).map(function (id) {
      var u = P.units[id];
      return '<g class="u" id="u-' + id + '" data-u="' + id + '"><path d="' + u.d + '"/><text x="' + u.c[0] + '" y="' + u.c[1] + '">' + id + '</text><title>Unit ' + id + '</title></g>';
    }).join("");
    planSvg.setAttribute("viewBox", P.vb.join(" "));
    planSvg.innerHTML = defs + g + '<g style="pointer-events:none"><use id="popUse" href="#u-1"/></g>';
    planPop(0, true);
  }
  function buildPlan() {                           // one SVG for the plan; the status, filters and selection only toggle classes on each unit
    var ns = "http://www.w3.org/2000/svg", svg = document.createElementNS(ns, "svg");
    svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "Floor plan");
    cMap.insertBefore(svg, cMap.firstChild); planSvg = svg;
    var popId = 0, XL = "http://www.w3.org/1999/xlink";
    function popTo(id, reset) {
      var pop = svg.querySelector("#popUse"); if (reset) popId = 0; if (!pop) return;'''))
R.append(('''    planPop = popTo;
''', '''    planPop = popTo; planFill("typ");
'''))
# the level card for every level 1 to 34
R.append(('''    var n = b.kind === "roof" ? ROOF_LEVEL : b.n;
    if (b.kind === "roof") return { n: n, plan: false, title: "Rooftop Amenities", text: "Infinity pools, a sky lounge and gardens above the canopy.", foot: "Click the rooftop to explore" };
''', '''    var n = b.n;
'''))
# unit data from the price list
m_old = re.compile(r"  // The unit data: every unit of levels 6 to 32 \(placeholder numbers from units\.json\)\n  function unitInfo\(n, id\) \{.*?\n  \}\n(?=  function pUsd)", re.S)
NEW_UNIT = '''  // The unit data: the price list of the Inventory pop-up (size, price, a = available / r = reserved / s = sold; not listed = sold)
  var INV = ''' + LIST + ''';
  var TYPA = [7, 8, 10, 11, 14, 15, 17, 19, 21, 22, 25, 26, 28, 31, 32];   // typical floor A (brochure); the other levels have floor B
  var SZ_A = [0, 115, 80, 80, 62, 80, 110, 78, 110, 62], SZ_B = [0, 115, 81, 85, 62, 81, 112, 78, 110, 62];
  var PHU = { 1: [206, 3, "sea"], 2: [150, 2, "sea"], 3: [195, 3, "city"], 4: [195, 3, "city"], 5: [109, 2, "city"], 6: [116, 2, "sea"] };   // penthouse: size, bedrooms, view (A = 01, 03, 04, B = 02, 05, 06)
  function p2(v) { return (v < 10 ? "0" : "") + v; }
  function unitInfo(n, id) {
    var ph = n >= PH_FROM, L = INV[p2(n) + p2(id)], t, ov = null, rt = 0, i;
    if (ph) t = { beds: PHU[id][1], baths: 3, interior: 85, exterior: 15, view: PHU[id][2], bay: 0 };
    else { t = UD.types[id]; ov = UD.override && UD.override[n] && UD.override[n][id]; if (ov) t = Object.assign({}, t, ov); }
    var total = L ? L[0] : ph ? (n === 33 && id === 1 ? 204 : PHU[id][0]) : (TYPA.indexOf(n) >= 0 ? SZ_A : SZ_B)[id];
    var interior = ov ? t.interior : Math.round(total * t.interior / (t.interior + t.exterior)), exterior = total - interior;
    var st = !L ? "sold" : L[2] === "a" ? "available" : L[2] === "r" ? "reserved" : "sold", price = st === "sold" ? null : L[1];
    for (i = 0; i < (UD.rate || []).length; i++) if (n >= UD.rate[i][0] && n <= UD.rate[i][1]) rt = UD.rate[i][2];
    if (!rt) rt = ph ? 5350 : 4800;
    return { n: n, id: id, num: n * 100 + id, beds: t.beds, interior: interior, exterior: exterior, total: total, price: price, baths: t.baths || t.beds, ppm: price ? Math.round(price / total) : null, est: Math.round(total * rt / 1000) * 1000, estRate: rt, yld: (6.2 + ((n + id) % 9) * 0.1).toFixed(1), view: t.view, bay: t.bay, status: st };
  }
'''
R.append(('''    for (id = 1; id <= UNIT_COUNT; id++) { u = ULV[n][id]; if (u.status === "available" && isMatch(u)) return id; }
    for (id = 1; id <= UNIT_COUNT; id++) if (ULV[n][id].status === "available") return id;''', '''    for (id = 1; id <= uc(n); id++) { u = ULV[n][id]; if (u.status === "available" && isMatch(u)) return id; }
    for (id = 1; id <= uc(n); id++) if (ULV[n][id].status === "available") return id;'''))
R.append(('''        if (selLevel !== n) { selLevel = n; selUnit = defaultUnit(n); }
        for (id = 1; id <= UNIT_COUNT; id++) {''', '''        planFill(n >= PH_FROM ? "ph" : "typ");
        if (selLevel !== n) { selLevel = n; selUnit = defaultUnit(n); }
        for (id = 1; id <= uc(n); id++) {'''))
R.append(('''        cAvail.textContent = free + " of " + UNIT_COUNT + " Available"''', '''        cAvail.textContent = free + " of " + uc(n) + " Available"'''))
R.append(('''pinBand = bands[COUNT - n]; setBand(pinBand); }''', '''pinBand = bands[NF - n]; setBand(pinBand); }'''))
R.append(('''  renderCard(bands[COUNT - DEFAULT_LEVEL]);''', '''  renderCard(bands[NF - DEFAULT_LEVEL]);'''))
R.append(('''for (id = 1; id <= UNIT_COUNT; id++) { var u = ULV[n][id] = unitInfo(n, id);''', '''for (id = 1; id <= uc(n); id++) { var u = ULV[n][id] = unitInfo(n, id);'''))
# the availability overlay: one row per level
R.append(('''    for (k = 0; k < COUNT; k++) {
      var b = bands[k], cw''', '''    for (k = 0; k < bands.length; k++) {
      var b = bands[k], cw'''))
R.append(('''style="--i:' + (COUNT - 1 - k) + '"''', '''style="--i:' + (bands.length - 1 - k) + '"'''))
R.append(('''  var FACING = [8, 7, 6];''', '''  var FACING = [8, 7, 6], FACING_PH = [4, 5, 3];'''))
R.append(('''        var u = lv ? lv[FACING[c]] : null,''', '''        var u = lv ? lv[(n >= PH_FROM ? FACING_PH : FACING)[c]] : null,'''))
R.append(('''    bands.concat([roof]).forEach(function (b) {''', '''    bands.forEach(function (b) {'''))
# Sea View on the left of the plan, City View on the right (the new plans are the mirror of the old one)
CITY_SVG = '<svg width="26" height="24" viewBox="0 0 26 24" aria-hidden="true"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/><path d="M21.5 18h1.5"/></svg>'
SEA_SVG = '<svg width="12.6" height="39.2" viewBox="0 0 18 56" aria-hidden="true"><path d="M5 2q-4 5 0 10t0 10t0 10t0 10t0 10"/><path d="M13 2q-4 5 0 10t0 10t0 10t0 10t0 10"/></svg>'
R.append(('<div class="in"><span>City View</span>' + CITY_SVG + '</div></div>', '<div class="in sea"><span>Sea View</span>' + SEA_SVG.replace('<svg ', '<svg class="wv" ') + '</div></div>'))
R.append(('<div class="c-side r"><div class="in"><span>Sea View</span>' + SEA_SVG + '</div></div>', '<div class="c-side r"><div class="in"><span>City View</span>' + CITY_SVG.replace('<svg ', '<svg class="cv" ') + '</div></div>'))
R.append(('''.c-side.r svg { stroke-width: 1.86; }
.c-side.l .in svg { width: 36px; height: 33px; } .c-side.r .in svg { width: 17px; height: 53px; }''', '''.c-side svg.wv { stroke-width: 1.86; }
.c-side .in svg.cv { width: 36px; height: 33px; } .c-side .in svg.wv { width: 17px; height: 53px; }'''))
# the Inventory pop-up's "place on the floor" plan: the same two plans (penthouses on the penthouse plan, no mapping onto the typical floor)
R.append(('''  window.__inv = { goLevel: goLevel, selectUnit: selectUnit, canExplore: canExplore, plan: PLAN };''', '''  window.__inv = { goLevel: goLevel, selectUnit: selectUnit, canExplore: canExplore, plan: PLANS.typ, plans: PLANS };'''))
R.append(('''  function planSvg() {
    var I = window.__inv, svg = $("ivPlan"); if (!I || !I.plan || svg.firstChild) return;
    svg.setAttribute("viewBox", I.plan.vb.join(" "));
    svg.innerHTML = Object.keys(I.plan.units).map(function (id) { return '<path data-u="' + id + '" d="' + I.plan.units[id].d + '"/>'; }).join("");
  }''', '''  var ivKind = "";
  function planSvg(kind) {                          // "typ" (levels 7 to 32) or "ph" (33 and up)
    var I = window.__inv, svg = $("ivPlan"); if (!I || !I.plans || ivKind === kind) return; ivKind = kind;
    var P = I.plans[kind]; svg.setAttribute("viewBox", P.vb.join(" "));
    svg.innerHTML = Object.keys(P.units).map(function (id) { return '<path data-u="' + id + '" d="' + P.units[id].d + '"/>'; }).join("");
  }'''))
R.append(('''    planSvg();
    var ids = u.n >= 33 ? PH_MAP[u.id] : [u.id];''', '''    planSvg(u.n >= 33 ? "ph" : "typ");
    var ids = [u.id];'''))

def patch(path):
    s = open(path).read(); o = s
    if "var PLAN = {" in s:
        s = re.sub(r'  var PLAN = \{"vb".*?\n', lambda m: '  var PLANS = ' + PLANS + ';   // the brochure plans: typical floor (units 1 to 9) and penthouse floor (units 1 to 6), traced from the brochure pages\n', s, count=1, flags=re.S)
    m = m_old.search(s)
    if m: s = s[:m.start()] + NEW_UNIT + s[m.end():]
    elif "var INV = " in s:
        s = re.sub(r"  var INV = \{.*?\};\n", lambda m: "  var INV = " + LIST + ";\n", s, count=1)
    else: raise SystemExit(path + ": unitInfo not found")
    for a, b in R:
        if b in s and a not in s: continue
        if s.count(a) != 1: raise SystemExit("%s: %d x %r" % (path, s.count(a), a[:90]))
        s = s.replace(a, b)
    if s != o: open(path, "w").write(s); print(path, "patched")
    else: print(path, "unchanged")

for p in sys.argv[1:]: patch(p)
