import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
CSS='''#modal .card, #omodal .card { display: grid; grid-template-columns: 37% minmax(0, 1fr); width: 1100px; border-radius: 22px; overflow: hidden; background: #f8f2e6; color: #2b2418; box-shadow: 0 30px 90px rgba(0, 0, 0, .4); font-family: var(--font-body); }
#omodal .m-body { padding: 30px 46px 22px 42px; }
#omodal .m-body h2 { margin: 0 0 4px; font-size: 54px; }
#omodal .m-sub { margin: 0 0 16px; font-size: 22px; }
.o-sum { display: flex; align-items: center; gap: 24px; padding: 14px 0 16px; border-top: 1px solid rgba(43, 36, 24, .16); border-bottom: 1px solid rgba(43, 36, 24, .16); }
.o-plan { flex: none; width: 150px; height: 96px; border-radius: 14px; overflow: hidden; background: #fff; display: flex; align-items: center; justify-content: center; }
.o-plan img { width: 100%; height: 100%; object-fit: contain; display: block; }
.o-res { flex: 1; min-width: 0; } .o-res b { display: block; font: 500 30px/1.05 var(--font-display); } .o-res span { display: block; margin-top: 7px; font: 400 15.5px/1.25 var(--font-body); } .o-res small { display: block; margin-top: 4px; font: 400 14px/1.25 var(--font-body); }
.o-ask { flex: none; padding-left: 24px; border-left: 1px solid rgba(43, 36, 24, .22); } .o-ask small { display: block; font: 400 15.5px/1 var(--font-body); } .o-ask b { display: block; margin-top: 8px; font: 500 30px/1 var(--font-display); white-space: nowrap; }
.o-row { display: grid; grid-template-columns: minmax(0, 1.12fr) minmax(0, 1fr); gap: 24px; margin-top: 16px; }
.o-row label, .o-row .m-lbl, .o-cond label, .o-h { display: block; font: 500 17px/1 var(--font-body); }
.o-row input[type=text], .o-cond textarea, .o-c input { display: block; width: 100%; box-sizing: border-box; margin-top: 8px; padding: 13px 18px; border-radius: 10px; border: 1px solid rgba(43, 36, 24, .28); background: rgba(255, 255, 255, .55); font: 400 20px/1.2 var(--font-display); color: #2b2418; }
.o-cond textarea { height: 78px; resize: none; font: 400 16.5px/1.35 var(--font-body); } .o-cond textarea::placeholder, .o-c input::placeholder { color: rgba(43, 36, 24, .5); }
.o-row input:focus, .o-cond textarea:focus, .o-c input:focus { outline: 2px solid rgba(31, 74, 134, .6); outline-offset: 1px; background: #fff; }
.o-tog { display: grid; grid-template-columns: 1fr 1fr; gap: 0; margin-top: 8px; padding: 3px; border-radius: 999px; background: rgba(255, 255, 255, .55); border: 1px solid rgba(43, 36, 24, .28); }
.o-tog button { height: 46px; border: 0; border-radius: 999px; background: transparent; color: #2b2418; cursor: pointer; font: 500 17px/1 var(--font-body); transition: background .2s ease, color .2s ease; }
.o-tog button[aria-pressed="true"] { background: linear-gradient(180deg, #2f609f, #1f4a86); color: #f6efe0; box-shadow: 0 2px 8px rgba(31, 74, 134, .35); }
.o-cond { margin-top: 14px; } .o-cond label span { font-weight: 400; }
.o-h { margin-top: 16px; padding-bottom: 6px; font: 500 22px/1 var(--font-display); }
.o-c { display: grid; grid-template-columns: 1.1fr 1.35fr 1.2fr; gap: 14px; } .o-c label { display: block; font: 400 15px/1 var(--font-body); } .o-c input { margin-top: 6px; padding: 11px 16px; font: 400 16.5px/1.2 var(--font-body); }
#omodal .m-submit { margin-top: 18px; }
.o-foot { display: flex; align-items: center; justify-content: center; gap: 9px; margin: 12px 0 0; font: 400 14px/1.2 var(--font-body); } .o-foot svg { width: 18px; height: 18px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; }
'''
rep('''#modal .card { display: grid; grid-template-columns: 37% minmax(0, 1fr); width: 1100px; border-radius: 22px; overflow: hidden; background: #f8f2e6; color: #2b2418; box-shadow: 0 30px 90px rgba(0, 0, 0, .4); font-family: var(--font-body); }
''',CSS)
rep('''@media (max-width: 760px) { #modal .card {''','''@media (max-width: 760px) { #omodal .card { grid-template-columns: 1fr; width: min(1100px, 96vw); max-height: 94vh; overflow: auto; } #omodal .m-body { padding: 24px 20px 20px; } #omodal .m-body h2 { font-size: 40px; } .o-sum { display: grid; grid-template-columns: 1fr; gap: 12px; } .o-plan { width: 100%; height: 130px; } .o-ask { border-left: 0; padding-left: 0; } .o-row, .o-c { grid-template-columns: 1fr; } }
@media (max-width: 760px) { #modal .card {''')
HTML='''<div id="omodal" class="ov" aria-hidden="true" role="dialog" aria-label="Submit an offer">
  <div class="card">
    <button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
    <div class="m-img"><img class="bg" src="modal_bld.webp" alt="" draggable="false"></div>
    <form class="m-body" id="oForm" novalidate>
      <h2>Submit an Offer</h2>
      <p class="m-sub" id="oSub">Propose your purchase terms.</p>
      <div class="o-sum">
        <div class="o-plan"><img id="oPlan" src="plan20.webp" alt="" draggable="false"></div>
        <div class="o-res"><b id="oName">Residence</b><span id="oBeds"></span><small id="oArea"></small></div>
        <div class="o-ask"><small>Asking Price</small><b id="oAsk"></b></div>
      </div>
      <div class="o-row">
        <div><label for="oOffer">Your Offer (USD)</label><input type="text" id="oOffer" name="offer" inputmode="numeric" autocomplete="off"></div>
        <div><div class="m-lbl">Payment Method</div><div class="o-tog" id="oTog"><button type="button" data-m="cash" aria-pressed="false">Cash</button><button type="button" data-m="mort" aria-pressed="true">Mortgage</button></div></div>
      </div>
      <div class="o-cond"><label for="oCond">Additional Conditions <span>(Optional)</span></label><textarea id="oCond" name="conditions" placeholder="e.g. preferred payment structure, timeline or other terms."></textarea></div>
      <div class="o-h">Contact Information</div>
      <div class="o-c">
        <label>Full Name<input type="text" name="name" autocomplete="name"></label>
        <label>Email<input type="email" name="email" autocomplete="email"></label>
        <label>Telephone<input type="tel" name="tel" autocomplete="tel"></label>
      </div>
      <button class="m-submit" type="submit"><svg viewBox="0 0 24 24"><path d="M2 12l4-4 4 1 4-1 4 4"/><path d="M6 8l-4 4 6 6 2-1 2 2 3-1 1 1 4-4-4-4"/><path d="M10 14l2 2"/></svg>Submit Purchase Offer</button>
      <p class="o-foot"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>Your offer is non-binding and subject to developer approval.</p>
    </form>
  </div>
</div>

'''
rep('''<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">''',HTML+'''<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">''')
rep('''  var apop = gid("apop"), modal = gid("modal");''','''  var apop = gid("apop"), modal = gid("modal"), omodal = gid("omodal");''')
rep('''  [apop, modal].forEach(function (o) {''','''  [apop, modal, omodal].forEach(function (o) {''')
rep('''(apop.classList.contains("on") || modal.classList.contains("on"))) { closeOv(apop); closeOv(modal);''','''(apop.classList.contains("on") || modal.classList.contains("on") || omodal.classList.contains("on"))) { closeOv(apop); closeOv(modal); closeOv(omodal);''')
rep('''  function fitModal() {                              // the form is shown whole: scaled down to fit the window (a phone scrolls instead)
    var c = modal.firstElementChild, k = 1;
    if (innerWidth > 760) k = Math.min(1, (innerWidth - 32) / c.offsetWidth, (innerHeight - 32) / c.offsetHeight);
    modal.style.setProperty("--mk", k.toFixed(4));
  }''','''  function fitModal(m) {                             // the form is shown whole: scaled down to fit the window (a phone scrolls instead)
    m = m || modal; var c = m.firstElementChild, k = 1;
    if (innerWidth > 760) k = Math.min(1, (innerWidth - 32) / c.offsetWidth, (innerHeight - 32) / c.offsetHeight);
    m.style.setProperty("--mk", k.toFixed(4));
  }''')
# JS: open from the command centre
rep('''  gid("pccBtn").addEventListener("click", pccOpen);''','''  gid("pccBtn").addEventListener("click", pccOpen);
  var oMode = "mort";
  function oSetMode(m) { oMode = m; [].forEach.call(gid("oTog").children, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-m") === m ? "true" : "false"); }); }
  gid("oTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) oSetMode(b.getAttribute("data-m")); });
  gid("oOffer").addEventListener("input", function () { var d = this.value.replace(/\\D/g, ""); this.value = d ? "USD " + fmt(+d) : ""; });
  function offerOpen() {                             // Submit an Offer: the residence of the command centre, the asking price in the offer box, the purchase option already chosen there
    var u = PC_U; if (!u) return;
    var baths = u.baths || u.beds;
    gid("oSub").textContent = "Propose your purchase terms for Residence " + u.num + ".";
    gid("oName").textContent = "Residence " + u.num;
    gid("oBeds").textContent = u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms") + "  ·  " + baths + (baths === 1 ? " Bathroom" : " Bathrooms");
    gid("oArea").textContent = u.total + " m² (" + u.interior + " m² Interior + " + u.exterior + " m² Terrace)";
    gid("oAsk").textContent = usd(u.price); gid("oOffer").value = usd(u.price); gid("oPlan").src = gid("pcPlan").src;
    oSetMode(PCS.mode); gid("oForm").querySelectorAll("textarea,input[name=name],input[name=email],input[name=tel]").forEach(function (i) { i.value = ""; });
    fitModal(omodal); omodal.classList.add("on"); omodal.setAttribute("aria-hidden", "false");
  }
  gid("pcOffer").addEventListener("click", offerOpen);
  gid("oForm").addEventListener("submit", function (e) { e.preventDefault(); });   // sending the offer is still to come''')
open(p,'w').write(s)
