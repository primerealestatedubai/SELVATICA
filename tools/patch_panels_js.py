import re
p='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/artifact_tpl.html'
s=open(p).read()

# ---------- HTML
a=s.index('    <div id="availWrap">')
b=s.index('  <div id="glass"></div>')
html='''    <button id="req" type="button">Request Information</button>
    <button id="fToggle" type="button" aria-expanded="false">Filters</button>
    <aside id="filters" class="panel" aria-label="Filters">
      <img id="logo" src="logo_selvatica.png" alt="Selvática Residences" draggable="false">
      <div class="f-g"><h4>Availability</h4><div class="f-chips" data-g="status">
        <button type="button" class="f-chip" data-v="available" aria-pressed="false">Available <i></i></button><button type="button" class="f-chip" data-v="reserved" aria-pressed="false">Reserved <i></i></button><button type="button" class="f-chip" data-v="sold" aria-pressed="false">Sold <i></i></button></div></div>
      <div class="f-g"><h4>Price From (USD)</h4><div class="f-chips" data-g="price">
        <button type="button" class="f-chip" data-v="350" aria-pressed="false">$350,000</button><button type="button" class="f-chip" data-v="500" aria-pressed="false">$500,000</button><button type="button" class="f-chip" data-v="750" aria-pressed="false">$750,000+</button></div></div>
      <div class="f-g"><h4>Bedrooms</h4><div class="f-chips" data-g="beds">
        <button type="button" class="f-chip" data-v="1" aria-pressed="false">1</button><button type="button" class="f-chip" data-v="2" aria-pressed="false">2</button><button type="button" class="f-chip" data-v="3" aria-pressed="false">3</button><button type="button" class="f-chip" data-v="4" aria-pressed="false">4</button></div></div>
      <div class="f-g"><h4>Apartment Layout (Total Area)</h4><div class="f-chips" data-g="area">
        <button type="button" class="f-chip" data-v="80" aria-pressed="false">80 m&sup2;</button><button type="button" class="f-chip" data-v="100" aria-pressed="false">100 m&sup2;</button><button type="button" class="f-chip" data-v="120" aria-pressed="false">120 m&sup2;</button><button type="button" class="f-chip" data-v="140" aria-pressed="false">140 m&sup2;</button><button type="button" class="f-chip" data-v="160" aria-pressed="false">160 m&sup2;</button></div></div>
      <div class="f-g"><h4>Floor Selector</h4><div class="f-floor">
        <button type="button" class="f-arrow" id="fPrev" aria-label="Lower level"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M9 2L4 7l5 5"/></svg></button>
        <div class="f-sel"><select id="fLevel" aria-label="Level"></select><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></div>
        <button type="button" class="f-arrow" id="fNext" aria-label="Higher level"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5 2l5 5-5 5"/></svg></button></div></div>
      <div class="f-g"><h4>Orientation</h4><div class="f-chips" data-g="view">
        <button type="button" class="f-chip ic" data-v="sea" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>Sea View</button><button type="button" class="f-chip ic" data-v="city" aria-pressed="false"><svg viewBox="0 0 26 24" aria-hidden="true"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/></svg>City View</button></div></div>
      <button id="matchBtn" type="button" aria-pressed="false" title="Show these residences on the building"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1.5 12S5.5 5 12 5s10.5 7 10.5 7-4 7-10.5 7S1.5 12 1.5 12Z"/><circle cx="12" cy="12" r="3"/><path class="slash" d="M3.5 3.5l17 17"/></svg><span id="matchN">Matching Residences</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></button>
      <button id="resetBtn" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.6-5.9"/><path d="M20 4v5h-5"/></svg>Reset Filters</button>
    </aside>
    <aside id="card" class="panel" aria-live="polite">
      <div class="c-top"><h2><span id="cPre">Level </span><b id="cNum" style="font-weight:inherit">&ndash;&ndash;</b></h2><span id="cAvail"></span></div>
      <p id="cNote" hidden></p>
      <div id="cBody">
        <div class="c-mapwrap">
          <div class="c-mapgrid">
            <div class="c-side l"><div class="in"><span>City View</span><svg width="26" height="24" viewBox="0 0 26 24" aria-hidden="true"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><path d="M14 14h2M14 18h2"/><rect x="19.5" y="14" width="5" height="8.5"/><path d="M21.5 18h1.5"/></svg></div></div>
            <div class="c-map empty" id="cMap"></div>
            <div class="c-side r"><div class="n"><span>N</span><svg width="12" height="14" viewBox="0 0 12 14" aria-hidden="true" style="stroke-width:1.2"><path d="M6 1L10.5 12 6 9.6 1.5 12Z" fill="rgba(244,234,214,.9)"/></svg></div><div class="in"><span>Sea View</span><svg width="12.6" height="39.2" viewBox="0 0 18 56" aria-hidden="true"><path d="M5 2q-4 5 0 10t0 10t0 10t0 10t0 10"/><path d="M13 2q-4 5 0 10t0 10t0 10t0 10t0 10"/></svg></div></div>
          </div>
          <div class="c-legend"><span><i class="sw"></i>Available</span><span><i class="sw rs"></i>Reserved</span><span><i class="sw sd"></i>Sold</span></div>
        </div>
        <table id="uTable"><colgroup><col style="width:11%"><col style="width:8%"><col style="width:15%"><col style="width:15%"><col style="width:16%"><col style="width:16%"><col style="width:19%"></colgroup>
          <thead><tr><th>Unit</th><th>Beds</th><th>Interior</th><th>Exterior</th><th>Total Area</th><th>Price (USD)</th><th>Status</th></tr></thead><tbody id="uRows"></tbody></table>
        <div id="res">
          <div><h3 id="rName">Residence</h3><p id="rPrice"></p><p id="rPpm"></p><ul id="rRows"></ul></div>
          <button id="exBtn" type="button"><img src="residence.webp" alt="" draggable="false"><span class="lbl"><svg class="play" viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="12"/><path d="M10.5 8.5v9l7.5-4.5Z"/></svg><span id="exLbl">Explore Residence</span><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></span></button>
        </div>
      </div>
    </aside>
  </div>
'''
s=s[:a]+html+s[b:]
# the view switch sits next to the other stage buttons (it must hide with the ui, so it goes inside #ui: add before </div> above)
s=s.replace('    </aside>\n  </div>\n  <div id="glass"></div>','    </aside>\n    <div id="viewsw" role="group" aria-label="Building view"><button type="button" aria-pressed="true">Front</button><button type="button" aria-pressed="false">Left</button><button type="button" aria-pressed="false">Rear</button><button type="button" aria-pressed="false">Right</button></div>\n  </div>\n  <div id="glass"></div>')
assert 'id="viewsw"' in s

# ---------- JS: the card, the filters
a=s.index("  // ---- The level card: shows whichever level was last under the pointer ----")
b=s.index("  function setBand(b) {")
plan=re.search(r"  var PLAN = \{.*\};[^\n]*\n",s[a:b]).group(0)
js=r'''  // ---- The level card (right) and the filters (left) ----
  var FLOOR_LEVEL = 30, FLOOR_UNIT = 8, FLOOR2_LEVEL = 20, FLOOR2_UNIT = 5;            // the two units that have a walkthrough: only on these does Explore Residence work for now
  var ROOF_LEVEL = 33, PLAN_FROM = 6, PLAN_TO = 32, UNIT_COUNT = 9;   // the plan below is shared by levels 6 to 32
''' + plan + r'''  var UD = null, ULV = {}, ALLU = [];              // units.json (placeholder unit data), the units by level, and all of them in one list
  var cNum = document.getElementById("cNum"), cPre = document.getElementById("cPre"), cAvail = document.getElementById("cAvail"), cNote = document.getElementById("cNote"), cBody = document.getElementById("cBody");
  var cMap = document.getElementById("cMap"), uRows = document.getElementById("uRows"), rName = document.getElementById("rName"), rPrice = document.getElementById("rPrice"), rPpm = document.getElementById("rPpm"), rRows = document.getElementById("rRows");
  var exBtn = document.getElementById("exBtn"), exLbl = document.getElementById("exLbl"), fLevel = document.getElementById("fLevel"), matchN = document.getElementById("matchN");
  var shownBand = null, planSvg = null, planPop = function () {}, selUnit = 0, selLevel = 0, pinBand = null;
  function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function canExplore(n, id) { return (n === FLOOR_LEVEL && id === FLOOR_UNIT) || (n === FLOOR2_LEVEL && id === FLOOR2_UNIT); }

  function buildPlan() {                           // one SVG for the whole plan; the status, filters and selection only toggle classes on each unit
    var ns = "http://www.w3.org/2000/svg", svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", PLAN.vb.join(" ")); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "Floor plan");
    var defs = '<defs><pattern id="hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<rect width="22" height="22" fill="rgba(110,118,130,.30)"/><rect width="5" height="22" fill="rgba(244,234,214,.34)"/></pattern></defs>';
    var g = Object.keys(PLAN.units).sort(function (a, b) { return a - b; }).map(function (id) {
      var u = PLAN.units[id];
      return '<g class="u" id="u-' + id + '" data-u="' + id + '"><path d="' + u.d + '"/><text x="' + u.c[0] + '" y="' + u.c[1] + '">' + id + '</text><title>Unit ' + id + '</title></g>';
    }).join("");
    svg.innerHTML = defs + g + '<g style="pointer-events:none"><use id="popUse" href="#u-1"/></g>'; cMap.insertBefore(svg, cMap.firstChild); planSvg = svg;
    var pop = svg.querySelector("#popUse"), popId = 0, XL = "http://www.w3.org/1999/xlink";
    function popTo(id) {                                      // lift a copy of the hovered unit on top of its neighbours
      if (id === popId) return;
      popId = id; pop.classList.remove("on");
      if (!id) return;
      pop.setAttribute("href", "#u-" + id); pop.setAttributeNS(XL, "href", "#u-" + id);
      void pop.getBoundingClientRect(); requestAnimationFrame(function () { if (popId === id) pop.classList.add("on"); });
    }
    planPop = popTo;
    function unitOf(e) { var g = e.target && e.target.closest ? e.target.closest(".u") : null; return g && !cMap.classList.contains("empty") ? g : null; }
    svg.addEventListener("pointerover", function (e) { var g = unitOf(e); popTo(g ? +g.getAttribute("data-u") : 0); });
    svg.addEventListener("pointerout", function (e) { if (!e.relatedTarget || !svg.contains(e.relatedTarget)) popTo(0); });
    svg.addEventListener("click", function (e) { var g = unitOf(e); if (g) selectUnit(+g.getAttribute("data-u")); });
  }

  function levelInfo(b) {
    var n = b.kind === "roof" ? ROOF_LEVEL : b.n;
    if (b.kind === "roof") return { n: n, plan: false, title: "Rooftop Amenities", text: "Infinity pools, a sky lounge and gardens above the canopy.", foot: "Click the rooftop to explore" };
    if (n < PLAN_FROM) return { n: n, plan: false, title: "Podium Level", text: "Planted terraces and shared spaces at the base of the tower.", foot: "Floor plan to follow" };
    return { n: n, plan: true };
  }

  // The unit data: every unit of levels 6 to 32 (placeholder numbers from units.json)
  function unitInfo(n, id) {
    var t = UD.types[id], total = t.interior + t.exterior, rate = UD.price.base + UD.price.perLevel * n, price = Math.round(total * rate / 1000) * 1000;
    var st = (UD.sold[n] || []).indexOf(id) >= 0 ? "sold" : (UD.reserved[n] || []).indexOf(id) >= 0 ? "reserved" : "available";
    return { n: n, id: id, num: n * 100 + id, beds: t.beds, interior: t.interior, exterior: t.exterior, total: total, price: price, ppm: Math.round(price / total), yld: (6.2 + ((n + id) % 9) * 0.1).toFixed(1), view: t.view, bay: t.bay, status: st };
  }
  var FG = { status: {}, price: {}, beds: {}, area: {}, view: {} };       // the chosen options of each filter group; empty group = no restriction
  var PRICE_BANDS = { 350: [350000, 500000], 500: [500000, 750000], 750: [750000, Infinity] };    // "Price from": each chip starts a band that runs to the next chip
  var AREA_BANDS = { 80: [70, 90], 100: [90, 110], 120: [110, 130], 140: [130, 150], 160: [150, 170] };   // total area within about 10 m2 of the chip
  function chipOk(g, v, u) {
    if (g === "status") return u.status === v;
    if (g === "price") return u.price >= PRICE_BANDS[v][0] && u.price < PRICE_BANDS[v][1];
    if (g === "beds") return u.beds === +v;
    if (g === "area") return u.total >= AREA_BANDS[v][0] && u.total < AREA_BANDS[v][1];
    return u.view === v;
  }
  function groupOk(g, u) { var any = false, v; for (v in FG[g]) { any = true; if (chipOk(g, v, u)) return true; } return !any; }
  function isMatch(u, skip) { for (var g in FG) if (g !== skip && !groupOk(g, u)) return false; return true; }
  function anyFilter() { for (var g in FG) for (var v in FG[g]) return true; return false; }

  var ICON = {
    bed: '<svg viewBox="0 0 24 24"><path d="M3 18V6M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.6"/></svg>',
    area: '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="1"/><path d="M3.5 9.5h6v-6M14.5 20.5v-6h6"/></svg>',
    sea: '<svg viewBox="0 0 24 24"><path d="M2 8q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 13q2-2 4 0t4 0t4 0t4 0t4 0"/><path d="M2 18q2-2 4 0t4 0t4 0t4 0t4 0"/></svg>',
    city: '<svg viewBox="0 0 26 24"><path d="M1 22.5H25"/><rect x="3" y="4" width="7" height="18.5"/><path d="M5.5 8.5h2M5.5 12.5h2M5.5 16.5h2"/><rect x="12" y="10" width="6" height="12.5"/><rect x="19.5" y="14" width="5" height="8.5"/></svg>',
    yld: '<svg viewBox="0 0 24 24"><path d="M3 20h18M6 20v-6M11 20v-9M16 20v-12M21 20V5"/><path d="M4 9l5-4 4 3 7-5"/></svg>'
  };

  function defaultUnit(n) {                        // the unit shown first on a level: the one with a walkthrough, else the first matching available unit
    var id, u;
    if (n === FLOOR_LEVEL) return FLOOR_UNIT; if (n === FLOOR2_LEVEL) return FLOOR2_UNIT;
    for (id = 1; id <= UNIT_COUNT; id++) { u = ULV[n][id]; if (u.status === "available" && isMatch(u)) return id; }
    for (id = 1; id <= UNIT_COUNT; id++) if (ULV[n][id].status === "available") return id;
    return 1;
  }
  function selectUnit(id) {
    if (!UD || !shownBand) return;
    var info = levelInfo(shownBand); if (!info.plan) return;
    selUnit = id;
    [].forEach.call(uRows.children, function (tr) { tr.classList.toggle("sel", +tr.getAttribute("data-u") === id); });
    [].forEach.call(planSvg.querySelectorAll(".u"), function (g) { g.classList.toggle("sel", +g.getAttribute("data-u") === id); });
    renderRes(info.n);
  }
  function renderRes(n) {
    var u = ULV[n][selUnit], can = canExplore(n, selUnit);
    rName.textContent = "Residence " + u.num; rPrice.textContent = "USD " + fmt(u.price); rPpm.textContent = "USD " + fmt(u.ppm) + " / m²";
    rRows.innerHTML = "<li>" + ICON.bed + u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms") + "</li><li>" + ICON.area + u.total + " m² Total Area</li><li>" + (u.view === "sea" ? ICON.sea + "Sea View" : ICON.city + "City View") + "</li><li>" + ICON.yld + "Est. Gross Yield " + u.yld + "%</li>";
    exLbl.textContent = "Explore Residence " + u.num; exBtn.classList.toggle("na", !can); exBtn.setAttribute("aria-disabled", can ? "false" : "true"); exBtn.title = can ? "" : "Walkthrough coming soon";
  }

  function renderCard(b) {
    shownBand = b;
    var info = levelInfo(b), plan = info.plan && !!UD;
    cMap.classList.toggle("empty", !info.plan); cMap.closest(".c-mapwrap").classList.toggle("noplan", !info.plan);
    cBody.hidden = !plan; cNote.hidden = plan || info.plan;
    if (!info.plan) { cPre.textContent = info.title; cNum.textContent = ""; cAvail.textContent = ""; cNote.innerHTML = info.text + "<b>" + info.foot + "</b>"; }
    else {
      cPre.textContent = "Level "; cNum.textContent = info.n;
      if (UD) {
        var n = info.n, id, u, free = 0, hits = 0, h = "";
        if (selLevel !== n) { selLevel = n; selUnit = defaultUnit(n); }
        for (id = 1; id <= UNIT_COUNT; id++) {
          u = ULV[n][id]; var m = isMatch(u); if (u.status === "available") free++; if (m) hits++;
          h += '<tr class="' + u.status + (m ? "" : " dim") + (id === selUnit ? " sel" : "") + '" data-u="' + id + '"><td>' + u.num + "</td><td>" + u.beds + "</td><td>" + u.interior + " m²</td><td>" + u.exterior + " m²</td><td>" + u.total + " m²</td><td>" + fmt(u.price) + '</td><td><span class="st">' + u.status.charAt(0).toUpperCase() + u.status.slice(1) + "</span></td></tr>";
          var g = planSvg.querySelector("#u-" + id);
          g.setAttribute("class", "u " + u.status + (m ? "" : " dim") + (id === selUnit ? " sel" : "")); g.querySelector("text").textContent = u.num;
          g.querySelector("title").textContent = "Unit " + u.num + " · " + u.status.charAt(0).toUpperCase() + u.status.slice(1);
        }
        uRows.innerHTML = h; renderRes(n);
        cAvail.textContent = free + " of " + UNIT_COUNT + " Available" + (anyFilter() ? "  ·  " + hits + " match" : "");
      }
    }
    fLevel.value = info.plan ? String(info.n) : "";
    cNum.classList.remove("tick"); void cNum.offsetWidth; cNum.classList.add("tick");
    if (typeof wLoad === "function") { if (info.n === FLOOR_LEVEL) wLoad(30); else if (info.n === FLOOR2_LEVEL) wLoad(20); }   // the visitor is looking at the level with the walkthrough: start fetching it now
  }

  uRows.addEventListener("click", function (e) { var tr = e.target.closest("tr"); if (tr) selectUnit(+tr.getAttribute("data-u")); });
  uRows.addEventListener("pointerover", function (e) { var tr = e.target.closest("tr"); planPop(tr ? +tr.getAttribute("data-u") : 0); });
  uRows.addEventListener("pointerleave", function () { planPop(0); });
  exBtn.addEventListener("click", function () {
    if (!shownBand || exBtn.classList.contains("na")) return;
    var n = levelInfo(shownBand).n; if (n === FLOOR2_LEVEL) goFloor20(); else if (n === FLOOR_LEVEL) goFloor();
  });

  // The filters: chips toggle options (any of the chosen ones inside a group, all groups together). A chip that would leave no residence is greyed out.
  var chipEls = [].slice.call(document.querySelectorAll("#filters .f-chip"));
  function updateFilters() {
    if (!UD) return;
    var cnt = 0, i;
    for (i = 0; i < ALLU.length; i++) if (isMatch(ALLU[i])) cnt++;
    matchN.textContent = cnt + " Matching Residence" + (cnt === 1 ? "" : "s");
    chipEls.forEach(function (ch) {
      var g = ch.parentNode.getAttribute("data-g"), v = ch.getAttribute("data-v"), on = !!FG[g][v], ok = on;
      for (i = 0; i < ALLU.length && !ok; i++) if (isMatch(ALLU[i], g) && chipOk(g, v, ALLU[i])) ok = true;
      ch.setAttribute("aria-pressed", on ? "true" : "false"); ch.disabled = !ok;
    });
    if (shownBand) renderCard(shownBand);
    refreshOverlay();
  }
  chipEls.forEach(function (ch) {
    ch.addEventListener("click", function () {
      var g = ch.parentNode.getAttribute("data-g"), v = ch.getAttribute("data-v");
      if (FG[g][v]) delete FG[g][v]; else FG[g][v] = true;
      updateFilters();
    });
  });
  document.getElementById("resetBtn").addEventListener("click", function () { for (var g in FG) FG[g] = {}; updateFilters(); });
  (function buildLevels() { var h = '<option value="">Level –</option>', n; for (n = PLAN_TO; n >= PLAN_FROM; n--) h += '<option value="' + n + '">Level ' + n + "</option>"; fLevel.innerHTML = h; })();
  function goLevel(n) { if (n < PLAN_FROM || n > PLAN_TO) return; pinBand = bands[COUNT - n]; setBand(pinBand); }   // the glass band and the card jump to that level, and stay there until the pointer is over the tower again
  fLevel.addEventListener("change", function () { var n = +fLevel.value; if (n) goLevel(n); });
  document.getElementById("fPrev").addEventListener("click", function () { var n = shownBand ? levelInfo(shownBand).n : PLAN_FROM; goLevel(Math.max(PLAN_FROM, Math.min(PLAN_TO, n - 1))); });
  document.getElementById("fNext").addEventListener("click", function () { var n = shownBand ? levelInfo(shownBand).n : PLAN_FROM - 1; goLevel(Math.max(PLAN_FROM, Math.min(PLAN_TO, n + 1))); });
  document.getElementById("fToggle").addEventListener("click", function () { var o = document.getElementById("filters").classList.toggle("open"); this.setAttribute("aria-expanded", o ? "true" : "false"); });
  [].forEach.call(document.querySelectorAll("#viewsw button"), function (bt) {   // Front / Left / Rear / Right: only toggles for now
    bt.addEventListener("click", function () { [].forEach.call(document.querySelectorAll("#viewsw button"), function (o) { o.setAttribute("aria-pressed", o === bt ? "true" : "false"); }); });
  });
  document.getElementById("req").addEventListener("click", function () { /* the request form is still to come */ });
  (function panelScale() {                        // the panels follow the window: designed at 1600 x 900, scaled to fit (portrait uses its own layout)
    function set() { var w = innerWidth, h = innerHeight; document.getElementById("ui").style.setProperty("--ps", w / h < 1 ? "1" : Math.min(w / 1600, h / 900).toFixed(4)); }
    window.addEventListener("resize", set); set();
  })();

'''
s=s[:a]+js+s[b:]

# ---------- after setBand: startup and data load
a=s.index("  buildPlan();\n  var DEFAULT_LEVEL = 7;")
b=s.index("  function onPoint(e) {")
start='''  buildPlan();
  var DEFAULT_LEVEL = 18;                          // the level the card shows before anything is hovered
  renderCard(bands[COUNT - DEFAULT_LEVEL]);
  fetch("units.json").then(function (r) { return r.json(); }).then(function (j) {   // edit units.json to change the unit details and which units are reserved or sold (placeholder numbers for now)
    UD = j; UD.reserved = UD.reserved || {}; UD.sold = UD.sold || {};
    var n, id, cnt = { available: 0, reserved: 0, sold: 0 };
    for (n = PLAN_FROM; n <= PLAN_TO; n++) { ULV[n] = {}; for (id = 1; id <= UNIT_COUNT; id++) { var u = ULV[n][id] = unitInfo(n, id); ALLU.push(u); cnt[u.status]++; } }
    [].forEach.call(document.querySelectorAll('#filters [data-g="status"] .f-chip'), function (ch) { ch.querySelector("i").textContent = "(" + cnt[ch.getAttribute("data-v")] + ")"; });
    updateFilters();
  }).catch(function () {});

'''
s=s[:a]+start+s[b:]

# onPoint: a level picked with the floor selector stays while the pointer is over the panels
s=s.replace("    setBand(find((lastX - OX) / S, (lastY - OY) / S));\n  }","    var fb = find((lastX - OX) / S, (lastY - OY) / S);\n    if (!fb && pinBand) return;\n    pinBand = null; setBand(fb);\n  }")
assert "pinBand = null; setBand(fb)" in s

# ---------- availability overlay: only the units that match the filters are shaded
a=s.index("  // ---- View availability (demo data")
b=s.index("  stage.addEventListener(\"pointermove\", onPoint);")
ov='''  // ---- The overlay on the building (the grey "view availability" view): the green button shows only the units that match the filters, as shaded bays on each floor ----
  var availOn = false, AVAIL_COLS = 3, matchBtn = document.getElementById("matchBtn"), lastRow = -1, ovRows = [];
  var BAY_NAMES = ["left", "centre", "right"];
  (function buildAvail() {
    var out = [], k, c, g = 1.1;
    for (k = 0; k < COUNT; k++) {
      var b = bands[k], cw = (b.x1 - b.x0) / AVAIL_COLS, cells = "";
      for (c = 0; c < AVAIL_COLS; c++) cells += '<rect class="un ok off" x="' + (b.x0 + c * cw + g).toFixed(2) + '" y="' + (b.y0 + g).toFixed(2) + '" width="' + (cw - 2 * g).toFixed(2) + '" height="' + (b.y1 - b.y0 - 2 * g).toFixed(2) + '" rx="1.6"><title></title></rect>';
      out.push('<g class="row" data-k="' + k + '" style="--i:' + (COUNT - 1 - k) + '"><rect class="hit" x="' + b.x0 + '" y="' + b.y0 + '" width="' + (b.x1 - b.x0) + '" height="' + (b.y1 - b.y0) + '"/>' + cells + "</g>");
    }
    availSvg.innerHTML = out.join("");
    ovRows = [].map.call(availSvg.querySelectorAll(".row"), function (r) { return r.querySelectorAll("rect.un"); });
  })();
  function refreshOverlay() {                      // a bay is shaded when at least one unit in it matches the filters
    if (!UD) return;
    ovRows.forEach(function (cells, k) {
      var n = bands[k].n, lv = ULV[n];
      [].forEach.call(cells, function (r, c) {
        var list = [];
        if (lv) for (var id = 1; id <= UNIT_COUNT; id++) if (UD.types[id].bay === c && isMatch(lv[id])) list.push(lv[id].num);
        r.classList.toggle("off", !list.length); r.querySelector("title").textContent = list.length ? "Level " + n + " \\u00B7 " + BAY_NAMES[c] + " \\u00B7 " + list.join(", ") : "";
      });
    });
  }
  function availSet(on) {
    on = !!on; if (on === availOn) return;
    if (on && (mode !== "hub" || !atTop)) return;
    availOn = on; if (on) setBand(null);
    stage.classList.toggle("xr", on); matchBtn.classList.toggle("on", on); matchBtn.setAttribute("aria-pressed", on ? "true" : "false");
    stage.style.cursor = "default"; dirty = true;
  }
  matchBtn.addEventListener("click", function () { availSet(!availOn); });
  availSvg.addEventListener("pointerover", function (e) {          // moving over a floor in this view still fills the card with that level
    var g = e.target && e.target.closest ? e.target.closest(".row") : null; if (!g) return;
    var k = +g.getAttribute("data-k"); if (k === lastRow) return; lastRow = k; renderCard(bands[k]); buzz();
  });

'''
s=s[:a]+ov+s[b:]
open(p,'w').write(s)
print('js ok')
