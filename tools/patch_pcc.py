import re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()

def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:90])
    t = t.replace(old, new)

CSS = r'''
/* ---- Purchase Command Center ---- */
#pccBtn { position: absolute; right: calc(var(--m) + (540px + 24px) * var(--ps)); top: calc(var(--pt) + 58px * var(--ps)); display: flex; align-items: center; gap: calc(10px * var(--ps)); pointer-events: auto; cursor: pointer; z-index: 5;
  font: 500 calc(17px * var(--ps)) / 1 var(--font-body); padding: calc(12px * var(--ps)) calc(24px * var(--ps)); border-radius: 999px; color: var(--olive); background: rgba(255, 255, 255, .82); border: 1.5px solid var(--olive); transition: background .2s ease, color .2s ease; }
#pccBtn svg { width: calc(20px * var(--ps)); height: calc(20px * var(--ps)); fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
#pccBtn:hover { background: var(--olive); color: #f6efe0; }
#pcc { --cs: 1; position: fixed; inset: 0; z-index: 15; overflow: hidden; background: #f4ecd9; color: #2b2418; font-family: var(--font-body); opacity: 0; pointer-events: none; transition: opacity .35s ease; }
#pcc.on { opacity: 1; pointer-events: auto; }
#pcc * { box-sizing: border-box; }
#pcc button { font-family: inherit; cursor: pointer; }
.pc-stage { position: absolute; left: 50%; top: 0; width: 1600px; height: 900px; transform: translateX(-50%) scale(var(--cs)); transform-origin: 50% 0; }
.pc-nav { position: absolute; left: 0; top: 0; width: 1600px; height: 66px; background: linear-gradient(180deg, #55672a, #46541f); }
.pc-nav::before { content: ""; position: absolute; top: 0; bottom: 0; left: -100vw; width: 300vw; background: inherit; z-index: -1; }
.pc-nav img { position: absolute; left: 16px; top: 13px; height: 40px; width: auto; }
#pcReq { position: absolute; right: 16px; top: 13px; height: 40px; padding: 0 26px; border-radius: 999px; background: transparent; color: #f6efe0; border: 1.5px solid rgba(246, 239, 224, .75); font: 500 16px/1 var(--font-body); letter-spacing: .02em; transition: background .2s ease, color .2s ease; }
#pcReq:hover { background: #f6efe0; color: #46541f; }
.pc-head { position: absolute; left: 16px; right: 15px; top: 80px; height: 90px; }
.pc-eye { font: 500 14px/1 var(--font-body); letter-spacing: .36em; text-transform: uppercase; color: #46541f; }
.pc-head h1 { margin: 10px 0 0; font: 500 58px/1 var(--font-display); letter-spacing: .01em; font-variant-numeric: lining-nums; }
.pc-ttl { position: absolute; right: 0; top: 40px; font: 500 20px/1 var(--font-body); letter-spacing: .34em; text-transform: uppercase; color: #46541f; }
.pc-card { position: absolute; top: 181px; height: 689px; padding: 22px 24px; border-radius: 18px; background: rgba(255, 252, 246, .82); border: 1px solid rgba(70, 84, 31, .16); box-shadow: 0 10px 34px rgba(60, 50, 20, .1); display: flex; flex-direction: column; }
.pc-l { left: 16px; width: 525px; } .pc-m { left: 554px; width: 494px; padding: 22px 26px; } .pc-r { left: 1062px; width: 523px; }
.pc-h { font: 500 30px/1 var(--font-display); color: #2b2418; margin: 0 0 12px; padding-bottom: 12px; border-bottom: 1px solid rgba(70, 84, 31, .22); font-variant-numeric: lining-nums; }
.pc-plan { height: 268px; display: flex; align-items: center; justify-content: center; }
.pc-plan img { max-width: 100%; max-height: 100%; mix-blend-mode: multiply; }
.pc-price { margin-top: 6px; font: 500 52px/1 var(--font-display); color: #46541f; font-variant-numeric: lining-nums; }
.pc-ppm { margin-top: 8px; font: 400 19px/1 var(--font-body); color: #5b5042; }
.pc-feat { margin: 16px 0 0; padding: 8px 0 0; list-style: none; border-top: 1px solid rgba(70, 84, 31, .22); }
.pc-feat li { display: flex; align-items: center; gap: 16px; height: 38px; font: 400 20px/1 var(--font-body); }
.pc-feat svg { width: 26px; height: 26px; flex: none; fill: none; stroke: #46541f; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
.pc-out { display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; height: 50px; margin-top: auto; border-radius: 12px; background: transparent; color: #46541f; border: 1.5px solid #46541f; font: 500 17px/1 var(--font-body); transition: background .2s ease, color .2s ease; }
.pc-out:hover { background: #46541f; color: #f6efe0; }
.pc-out svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.pc-pp { display: grid; gap: 7px; }
.pc-row { display: flex; align-items: center; gap: 14px; height: 52px; padding: 0 16px 0 10px; border-radius: 12px; background: rgba(120, 100, 60, .09); }
.pc-row i { flex: none; width: 34px; height: 34px; border-radius: 50%; background: #46541f; color: #f6efe0; font: 500 15px/34px var(--font-body); text-align: center; font-style: normal; }
.pc-row div { flex: 1; min-width: 0; } .pc-row b { display: block; font: 500 17px/1.1 var(--font-body); } .pc-row small { display: block; margin-top: 3px; font: 400 13px/1 var(--font-body); color: #6a5e4d; }
.pc-row span { font: 500 21px/1 var(--font-display); font-variant-numeric: lining-nums; }
.pc-h2 { margin: 16px 0 10px; font: 500 30px/1 var(--font-display); }
.pc-tog { display: grid; grid-template-columns: 1fr 1fr; padding: 4px; border-radius: 12px; background: rgba(120, 100, 60, .12); }
.pc-tog button { height: 38px; border: 0; border-radius: 9px; background: transparent; color: #4a3f31; font: 500 16px/1 var(--font-body); transition: background .2s ease, color .2s ease; }
.pc-tog button[aria-pressed="true"] { background: linear-gradient(180deg, #55672a, #46541f); color: #f6efe0; }
.pc-blk { display: none; height: 258px; margin-top: 12px; flex-direction: column; justify-content: space-between; }
.pc-blk.on { display: flex; }
.pc-sl { display: grid; grid-template-columns: 1fr auto; row-gap: 8px; align-items: center; }
.pc-sl label { font: 500 16px/1 var(--font-body); } .pc-sl output { font: 500 20px/1 var(--font-display); color: #46541f; font-variant-numeric: lining-nums; }
.pc-sl input { grid-column: 1 / -1; }
.pc-sl input[type=range] { -webkit-appearance: none; appearance: none; width: 100%; height: 22px; margin: 0; background: transparent; cursor: pointer; }
.pc-sl input[type=range]::-webkit-slider-runnable-track { height: 6px; border-radius: 6px; background: linear-gradient(90deg, #46541f var(--p, 50%), rgba(70, 84, 31, .2) var(--p, 50%)); }
.pc-sl input[type=range]::-moz-range-track { height: 6px; border-radius: 6px; background: rgba(70, 84, 31, .2); }
.pc-sl input[type=range]::-moz-range-progress { height: 6px; border-radius: 6px; background: #46541f; }
.pc-sl input[type=range]::-webkit-slider-thumb { -webkit-appearance: none; width: 22px; height: 22px; margin-top: -8px; border-radius: 50%; background: #46541f; border: 3px solid #f8f2e6; box-shadow: 0 1px 6px rgba(0, 0, 0, .35); }
.pc-sl input[type=range]::-moz-range-thumb { width: 16px; height: 16px; border-radius: 50%; background: #46541f; border: 3px solid #f8f2e6; box-shadow: 0 1px 6px rgba(0, 0, 0, .35); }
.pc-sl input[type=range]:focus-visible { outline: 2px solid #46541f; outline-offset: 4px; border-radius: 6px; }
.pc-lbl { font: 500 16px/1 var(--font-body); margin-bottom: 8px; }
.pc-pills { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.pc-pills button, .pc-chips button { height: 38px; border-radius: 10px; background: rgba(255, 255, 255, .55); border: 1px solid rgba(43, 36, 24, .25); color: #2b2418; font: 500 15px/1 var(--font-body); transition: background .2s ease, color .2s ease, border-color .2s ease; }
.pc-pills button:hover, .pc-chips button:hover { background: rgba(255, 255, 255, .9); }
.pc-pills button[aria-pressed="true"], .pc-chips button[aria-pressed="true"] { background: #46541f; border-color: #46541f; color: #f6efe0; }
.pc-chips { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.pc-lines { display: grid; gap: 0; }
.pc-lines div { display: flex; justify-content: space-between; align-items: baseline; padding: 11px 4px; border-bottom: 1px solid rgba(70, 84, 31, .18); font: 400 16px/1 var(--font-body); }
.pc-lines b { font: 500 20px/1 var(--font-display); font-variant-numeric: lining-nums; }
.pc-sum { display: grid; grid-template-columns: 1fr 1fr; border-radius: 14px; background: #e9e5cb; border: 1px solid rgba(70, 84, 31, .35); }
.pc-sum > div { padding: 14px 16px; } .pc-sum > div + div { border-left: 1px solid rgba(70, 84, 31, .3); }
.pc-sum small { display: block; font: 500 12px/1 var(--font-body); letter-spacing: .16em; text-transform: uppercase; color: #5b5042; }
.pc-sum b { display: block; margin-top: 9px; font: 500 30px/1 var(--font-display); color: #46541f; font-variant-numeric: lining-nums; }
.pc-sum em { font: 400 14px/1 var(--font-body); font-style: normal; color: #5b5042; }
.pc-rent { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.pc-rent div { padding: 12px 10px; border-radius: 12px; background: rgba(120, 100, 60, .09); text-align: center; }
.pc-rent small { display: block; font: 500 11.5px/1.1 var(--font-body); letter-spacing: .12em; text-transform: uppercase; color: #5b5042; }
.pc-rent b { display: block; margin-top: 8px; font: 500 25px/1 var(--font-display); color: #46541f; font-variant-numeric: lining-nums; }
.pc-living { flex: 1; min-height: 0; margin: 14px 0; border-radius: 14px; overflow: hidden; }
.pc-living img { width: 100%; height: 100%; object-fit: cover; display: block; }
.pc-fill { display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; height: 50px; margin-top: 10px; border-radius: 12px; border: 0; color: #f6efe0; background: linear-gradient(180deg, #55672a, #46541f); font: 500 17px/1 var(--font-body); transition: filter .2s ease; }
.pc-fill:hover { filter: brightness(1.15); }
.pc-fill svg { width: 21px; height: 21px; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.pc-note { display: flex; gap: 8px; margin: 12px 0 0; font: 400 12px/1.35 var(--font-body); color: #6a5e4d; }
.pc-note svg { flex: none; width: 15px; height: 15px; margin-top: 1px; fill: none; stroke: #46541f; stroke-width: 1.6; stroke-linecap: round; }
@media (max-aspect-ratio: 1/1), (max-width: 760px) {
  #pcc { overflow-y: auto; -webkit-overflow-scrolling: touch; }
  .pc-stage { position: relative; left: 0; top: 0; width: 100%; height: auto; transform: none; padding-bottom: 24px; }
  .pc-nav { position: relative; width: 100%; height: 60px; } .pc-nav img { left: 14px; top: 12px; height: 36px; } #pcReq { right: 14px; top: 11px; height: 38px; padding: 0 18px; font-size: 14px; }
  .pc-head { position: relative; left: auto; right: auto; top: auto; height: auto; padding: 18px 14px 4px; } .pc-head h1 { font-size: 42px; }
  .pc-ttl { position: static; margin-top: 12px; font-size: 14px; letter-spacing: .26em; }
  .pc-card, .pc-l, .pc-m, .pc-r { position: relative; left: auto; top: auto; width: auto; height: auto; margin: 12px 14px 0; padding: 20px 18px; }
  .pc-out { margin-top: 18px; } .pc-living { flex: none; height: 220px; }
  .pc-price { font-size: 44px; }
}
'''

HTML = r'''
<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">
  <div class="pc-stage">
    <div class="pc-nav"><img src="logo_prime_white.png" alt="Prime PropTech" draggable="false"><button id="pcReq" type="button">Request Information</button></div>
    <div class="pc-head"><div class="pc-eye">Selv&aacute;tica Residences</div><h1 id="pcName">Residence</h1><div class="pc-ttl">Purchase Command Center</div></div>
    <section class="pc-card pc-l" aria-label="Residence">
      <div class="pc-plan"><img id="pcPlan" src="plan20.webp" alt="Floor plan" draggable="false"></div>
      <div class="pc-price" id="pcPrice"></div><div class="pc-ppm" id="pcPpm"></div>
      <ul class="pc-feat" id="pcFeat"></ul>
      <button class="pc-out" id="pcBack" type="button">&larr; Back to Residence</button>
    </section>
    <section class="pc-card pc-m" aria-label="Payment and financing">
      <h2 class="pc-h">Payment Plan</h2>
      <div class="pc-pp" id="pcPP"></div>
      <h2 class="pc-h2">Purchase Options</h2>
      <div class="pc-tog" id="pcTog"><button type="button" data-m="cash" aria-pressed="false">Cash Purchase</button><button type="button" data-m="mort" aria-pressed="true">Mortgage</button></div>
      <div class="pc-blk on" id="pcMort">
        <div class="pc-sl"><label for="pcEq">Equity Contribution</label><output id="pcEqV"></output><input id="pcEq" type="range" min="20" max="80" step="5" value="30"></div>
        <div class="pc-sl"><label for="pcRt">Interest Rate</label><output id="pcRtV"></output><input id="pcRt" type="range" min="3" max="9" step="0.1" value="6"></div>
        <div><div class="pc-lbl">Loan Term</div><div class="pc-pills" id="pcTerm"><button type="button" data-t="15" aria-pressed="false">15 yrs</button><button type="button" data-t="20" aria-pressed="false">20 yrs</button><button type="button" data-t="25" aria-pressed="true">25 yrs</button><button type="button" data-t="30" aria-pressed="false">30 yrs</button></div></div>
        <div class="pc-sum"><div><small>Own Capital</small><b id="pcCap"></b></div><div><small>Estimated Monthly Payment</small><b id="pcMo"></b></div></div>
      </div>
      <div class="pc-blk" id="pcCash">
        <div><div class="pc-lbl">Cash Option</div><div class="pc-chips" id="pcChips"><button type="button" data-c="plan" aria-pressed="true">Developer Payment Plan</button><button type="button" data-c="full" aria-pressed="false">Pay in Full</button></div></div>
        <div class="pc-lines" id="pcLines"></div>
        <div class="pc-sum"><div><small id="pcCashAL"></small><b id="pcCashA"></b></div><div><small id="pcCashBL"></small><b id="pcCashB"></b></div></div>
      </div>
    </section>
    <section class="pc-card pc-r" aria-label="Rental potential">
      <h2 class="pc-h">Rental Potential</h2>
      <div class="pc-rent"><div><small>Monthly Rent</small><b id="pcMR"></b></div><div><small>Annual Rent</small><b id="pcAR"></b></div><div><small>Gross Yield</small><b id="pcY"></b></div></div>
      <div class="pc-living"><img id="pcLiv" src="residence.webp" alt="Living room" draggable="false"></div>
      <button class="pc-out" id="pcOffer" type="button" style="margin-top:0"><svg viewBox="0 0 24 24"><path d="M2 12l4-4 4 1 4-1 4 4"/><path d="M6 8l-4 4 6 6 2-1 2 2 3-1 1 1 4-4-4-4"/><path d="M10 14l2 2"/></svg>Submit an Offer</button>
      <button class="pc-fill" id="pcProp" type="button"><svg viewBox="0 0 24 24"><path d="M6 3h8l5 5v13H6V3Z"/><path d="M14 3v5h5M9 13h7M9 17h7"/></svg>Get Personalized Proposal</button>
      <p class="pc-note"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg><span>Figures are indicative estimates and subject to change; rental yield is not guaranteed.</span></p>
    </section>
  </div>
</div>
'''

JS = r'''
  // ---- Purchase Command Center: the unit's price, payment plan, mortgage / cash calculator and rental figures ----
  var pcc = gid("pcc"), PCS = { mode: "mort", eq: 30, rate: 6, term: 25, cash: "plan" }, PC_U = null, CASH_DISC = 0.03;
  var PCI = {
    bed: IC.bed, area: IC.area, layers: IC.layers, waves: IC.waves, city: IC.city,
    bath: '<svg viewBox="0 0 24 24"><path d="M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5v-2Z"/><path d="M6 12V6a2.5 2.5 0 0 1 4.6-1.3M7 19l-1 2M17 19l1 2"/></svg>'
  };
  function usd(n) { return "USD " + fmt(Math.round(n)); }
  function pcFill(lv) {
    var u = planUnit(lv); if (!u) return; PC_U = u;
    var sea = u.view === "sea", P = u.price;
    gid("pcName").textContent = "Residence " + u.num;
    gid("pcPlan").src = lv === 30 ? "plan30.webp" : "plan20.webp"; gid("pcLiv").src = lv === 30 ? "res30.webp" : "residence.webp";
    gid("pcPrice").textContent = usd(P); gid("pcPpm").textContent = usd(u.ppm) + " / m²";
    var F = [[PCI.bed, u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms")], [PCI.bath, (u.baths || u.beds) + (((u.baths || u.beds) === 1) ? " Bathroom" : " Bathrooms")], [PCI.area, u.total + " m²"], [PCI.layers, "Level " + u.n], [sea ? PCI.waves : PCI.city, sea ? "Sea View" : "City View"]];
    gid("pcFeat").innerHTML = F.map(function (f) { return "<li>" + f[0] + "<span>" + f[1] + "</span></li>"; }).join("");
    var res = 5000, dp = Math.round(P * 0.10) - res, cn = Math.round(P * 0.20), ho = P - res - dp - cn;
    var rows = [["Reservation", "Secures your residence", res], ["Down Payment", "10% (less reservation)", dp], ["During Construction", "20% in instalments", cn], ["At Handover", "70% on completion", ho]];
    gid("pcPP").innerHTML = rows.map(function (r, i) { return '<div class="pc-row"><i>0' + (i + 1) + "</i><div><b>" + r[0] + "</b><small>" + r[1] + "</small></div><span>" + usd(r[2]) + "</span></div>"; }).join("");
    var monthly = Math.round(P * (u.yld / 100) / 12 / 10) * 10;
    gid("pcMR").textContent = usd(monthly); gid("pcAR").textContent = usd(monthly * 12); gid("pcY").textContent = u.yld + "%";
    PC_U.pp = { res: res, dp: dp, cn: cn, ho: ho }; pcCalc();
  }
  function pcCalc() {
    if (!PC_U) return; var P = PC_U.price;
    gid("pcMort").classList.toggle("on", PCS.mode === "mort"); gid("pcCash").classList.toggle("on", PCS.mode === "cash");
    [].forEach.call(gid("pcTog").children, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-m") === PCS.mode ? "true" : "false"); });
    var eqEl = gid("pcEq"), rtEl = gid("pcRt");
    eqEl.style.setProperty("--p", (PCS.eq - eqEl.min) / (eqEl.max - eqEl.min) * 100 + "%"); rtEl.style.setProperty("--p", (PCS.rate - rtEl.min) / (rtEl.max - rtEl.min) * 100 + "%");
    gid("pcEqV").textContent = PCS.eq + "%"; gid("pcRtV").textContent = PCS.rate.toFixed(1) + "%";
    [].forEach.call(gid("pcTerm").children, function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-t") === PCS.term ? "true" : "false"); });
    var cap = P * PCS.eq / 100, loan = P - cap, r = PCS.rate / 1200, n = PCS.term * 12, pay = r ? loan * r / (1 - Math.pow(1 + r, -n)) : loan / n;
    gid("pcCap").textContent = usd(cap); gid("pcMo").innerHTML = usd(pay) + " <em>/ mo</em>";
    [].forEach.call(gid("pcChips").children, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-c") === PCS.cash ? "true" : "false"); });
    var L, A, B;
    if (PCS.cash === "plan") {
      var pp = PC_U.pp, before = pp.res + pp.dp + pp.cn;
      L = [["Purchase price", usd(P)], ["Instalments until handover", usd(before)], ["Financing cost", "None"]];
      A = ["Due Before Handover", usd(before)]; B = ["Due at Handover", usd(pp.ho)];
    } else {
      var save = P * CASH_DISC;
      L = [["Purchase price", usd(P)], ["Full-payment discount (" + Math.round(CASH_DISC * 100) + "%)", "− " + usd(save)], ["Financing cost", "None"]];
      A = ["Total Due", usd(P - save)]; B = ["You Save", usd(save)];
    }
    gid("pcLines").innerHTML = L.map(function (l) { return "<div><span>" + l[0] + "</span><b>" + l[1] + "</b></div>"; }).join("");
    gid("pcCashAL").textContent = A[0]; gid("pcCashA").textContent = A[1]; gid("pcCashBL").textContent = B[0]; gid("pcCashB").textContent = B[1];
  }
  gid("pcEq").addEventListener("input", function () { PCS.eq = +this.value; pcCalc(); });
  gid("pcRt").addEventListener("input", function () { PCS.rate = +this.value; pcCalc(); });
  gid("pcTerm").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.term = +b.getAttribute("data-t"); pcCalc(); } });
  gid("pcChips").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.cash = b.getAttribute("data-c"); pcCalc(); } });
  gid("pcTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.mode = b.getAttribute("data-m"); pcCalc(); } });
  function pccFit() { pcc.style.setProperty("--cs", Math.min(innerWidth / 1600, innerHeight / 900).toFixed(4)); }
  window.addEventListener("resize", pccFit); pccFit();
  function pccOpen() { if (curScr !== "plan") return; pcFill(planLv); pccFit(); pcc.scrollTop = 0; pcc.classList.add("on"); pcc.setAttribute("aria-hidden", "false"); }
  function pccClose() { pcc.classList.remove("on"); pcc.setAttribute("aria-hidden", "true"); }
  gid("pccBtn").addEventListener("click", pccOpen);
  gid("pcBack").addEventListener("click", pccClose);
  gid("pcReq").addEventListener("click", function () { fitModal(); modal.classList.add("on"); modal.setAttribute("aria-hidden", "false"); });
  ["wheel", "touchstart", "touchmove", "pointerdown", "pointermove", "click"].forEach(function (ev) { pcc.addEventListener(ev, function (e) { e.stopPropagation(); }); });
  window.addEventListener("keydown", function (e) { if (e.key === "Escape" && pcc.classList.contains("on")) { pccClose(); e.stopImmediatePropagation(); e.preventDefault(); } }, true);
'''

BTN = '''    <button id="pccBtn" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20h18M6 20v-6M11 20v-9M16 20v-12M21 20V5"/></svg>Purchase Command Center</button>
'''

rep('</style>\n', CSS + '</style>\n')
rep('    <aside id="pbox" aria-label="Residence details">', BTN + '    <aside id="pbox" aria-label="Residence details">')
rep('<script>\n(function () {', HTML + '\n<script>\n(function () {')
rep('  // ---- Rooftop corner view: a hover spot by the fire pit', JS + '\n  // ---- Rooftop corner view: a hover spot by the fire pit')
rep('baths:', 'baths:', 0) if False else None
rep('ppm: Math.round(price / total),', 'baths: t.baths || t.beds, ppm: Math.round(price / total),')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
