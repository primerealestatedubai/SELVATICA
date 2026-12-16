# Purchase Command Center: "Get Personalized Proposal" opens the proposal sheet (residence, price, plan, features, payment plan, one Download My Proposal button);
# that button opens a small "Personalize Your Proposal" form (client details + advisor). Same blue theme as the other forms. Generating the file itself is still to come.
# usage: python3 tools/apply_proposal.py <html file> ...
import sys
CSS = r'''
/* Personalized proposal: the sheet (#prmodal) and the small details form (#pdmodal) */
#prmodal .card { display: grid; grid-template-columns: 282px minmax(0, 1fr); width: 1200px; height: 800px; border-radius: 22px; overflow: hidden; background: linear-gradient(135deg, #faf4e8, #f3eadb); color: #2b2418; box-shadow: 0 30px 90px rgba(0, 0, 0, .4); font-family: var(--font-body); }
.pr-side { position: relative; display: flex; flex-direction: column; align-items: center; padding: 50px 30px 40px; color: #fff; background: #4f78a8 url(modal_bld.webp) 50% 78% / cover no-repeat; }
.pr-side::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14, 40, 84, .34) 0%, rgba(14, 40, 84, 0) 38%, rgba(10, 28, 62, .86) 100%); }
.pr-side > * { position: relative; }
.pr-side .lg1 { width: 150px; display: block; filter: drop-shadow(0 2px 10px rgba(0, 20, 50, .35)); }
.pr-side .rule { display: block; width: 74px; height: 1px; margin: 16px 0 20px; background: rgba(255, 255, 255, .7); }
.pr-side .lg2 { width: 150px; display: block; filter: drop-shadow(0 2px 10px rgba(0, 20, 50, .35)); }
.pr-side h3 { margin: auto 0 0; align-self: flex-start; font: 500 46px/1.04 var(--font-display); text-shadow: 0 2px 16px rgba(0, 20, 50, .4); }
.pr-side h3 + i { display: block; align-self: flex-start; width: 52px; height: 2px; margin-top: 20px; background: rgba(246, 239, 224, .85); }
.pr-main { position: relative; padding: 28px 28px 20px 40px; display: flex; flex-direction: column; min-width: 0; }
.pr-id { position: absolute; top: 20px; right: 70px; font: 400 14px/1 var(--font-body); letter-spacing: .12em; }
#prmodal .x { top: 14px; right: 14px; width: 38px; height: 38px; }
.pr-top { display: grid; grid-template-columns: minmax(0, 1fr) 372px; gap: 28px; margin-top: 18px; height: 436px; }
.pr-l h2 { margin: 0; font: 500 60px/1 var(--font-display); letter-spacing: -.005em; }
.pr-eye { margin-top: 12px; font: 500 14px/1 var(--font-body); letter-spacing: .36em; text-transform: uppercase; }
.pr-plan { margin-top: 20px; height: 296px; border-radius: 14px; background: #fff; display: flex; align-items: center; justify-content: center; overflow: hidden; border: 1px solid rgba(43, 36, 24, .1); }
.pr-plan img { width: 100%; height: 100%; object-fit: contain; display: block; }
.pr-r { display: flex; flex-direction: column; min-width: 0; }
.pr-price { padding: 12px 22px 13px; border-radius: 14px; background: #efe6d3; border: 1px solid rgba(43, 36, 24, .1); }
.pr-price small { display: block; font: 600 14px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; }
.pr-price b { display: block; margin-top: 7px; font: 500 50px/1 var(--font-display); color: #1f4a86; font-variant-numeric: lining-nums; white-space: nowrap; }
.pr-price span { display: block; margin-top: 7px; font: 400 15px/1 var(--font-body); letter-spacing: .2em; }
.pr-feat { list-style: none; margin: 10px 0 0; padding: 0 0 0 6px; display: grid; gap: 0; }
.pr-feat li { display: flex; align-items: center; gap: 22px; height: 30px; font: 400 17px/1 var(--font-body); }
.pr-feat li svg { width: 30px; height: 30px; flex: none; fill: none; stroke: #1f4a86; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.pr-inc { margin-top: auto; padding: 11px 18px 13px; border-radius: 14px; background: #e3eaf3; border: 1px solid rgba(31, 74, 134, .14); }
.pr-inc h4 { margin: 0 0 9px; font: 600 14px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; color: #1f4a86; }
.pr-inc ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: 1.2fr 1fr; gap: 8px 14px; }
.pr-inc li { display: flex; align-items: center; gap: 9px; font: 400 14px/1.1 var(--font-body); }
.pr-inc li i { width: 18px; height: 18px; flex: none; border-radius: 50%; background: #1f4a86; display: flex; align-items: center; justify-content: center; }
.pr-inc li i svg { width: 11px; height: 11px; fill: none; stroke: #fff; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.pr-h { margin: 18px 0 0; padding-top: 14px; border-top: 1px solid rgba(43, 36, 24, .14); font: 600 14px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; }
.pr-pp { display: flex; align-items: center; gap: 0; margin-top: 12px; }
.pr-st { position: relative; flex: 1; min-width: 0; padding: 18px 8px 11px; border-radius: 12px; text-align: center; background: rgba(255, 255, 255, .45); border: 1px solid rgba(43, 36, 24, .14); }
.pr-st em { position: absolute; left: 50%; top: -14px; width: 28px; height: 28px; margin-left: -14px; border-radius: 50%; background: linear-gradient(180deg, #2f609f, #1f4a86); color: #fff; font: 500 14px/28px var(--font-body); font-style: normal; }
.pr-st b { display: block; font: 400 15px/1.1 var(--font-body); }
.pr-st small { display: block; margin-top: 3px; font: 400 11.5px/1.1 var(--font-body); }
.pr-st span { display: block; margin-top: 5px; font: 500 23px/1 var(--font-display); font-variant-numeric: lining-nums; white-space: nowrap; }
.pr-st.nosub span { margin-top: 9px; }
.pr-gt { flex: none; width: 24px; display: flex; justify-content: center; } .pr-gt svg { width: 14px; height: 14px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.pr-dl { display: flex; align-items: center; justify-content: center; gap: 16px; width: 51%; margin: 18px auto 0; padding: 16px 20px; border-radius: 14px; border: 0; cursor: pointer; font: 500 26px/1 var(--font-display); color: #f6efe0; background: linear-gradient(180deg, #2f609f, #1f4a86); box-shadow: 0 6px 18px rgba(31, 74, 134, .28); transition: filter .2s ease; }
.pr-dl:hover { filter: brightness(1.15); }
.pr-dl svg { width: 30px; height: 30px; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }
.pr-foot { display: flex; align-items: center; justify-content: center; gap: 9px; margin: auto 0 0; padding-top: 10px; font: 400 13.5px/1.2 var(--font-body); } .pr-foot svg { width: 17px; height: 17px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; }
#pdmodal .card { width: 560px; padding: 30px 38px 32px; border-radius: 22px; background: #f8f2e6; color: #2b2418; box-shadow: 0 30px 90px rgba(0, 0, 0, .4); font-family: var(--font-body); }
#pdmodal .x { top: 14px; right: 14px; width: 36px; height: 36px; background: transparent; } #pdmodal .x:hover { background: rgba(43, 36, 24, .08); }
.pd-lg { display: block; width: 118px; margin: 0 auto; }
.pd-rule { height: 1px; margin: 14px 0 22px; background: rgba(43, 36, 24, .3); }
#pdmodal h2 { margin: 0; text-align: center; font: 500 44px/1.05 var(--font-display); }
.pd-sub { margin: 12px 0 24px; text-align: center; font: 400 13px/1 var(--font-body); letter-spacing: .3em; text-transform: uppercase; }
.pd-sec { margin: 0 0 12px; font: 600 16px/1 var(--font-body); letter-spacing: .34em; text-transform: uppercase; color: #1f4a86; }
.pd-sec.two { margin-top: 22px; padding-top: 20px; border-top: 1px solid rgba(43, 36, 24, .22); }
.pd-g { display: grid; grid-template-columns: 1fr 1fr; gap: 14px 18px; }
.pd-g .full { grid-column: 1 / -1; }
.pd-f label { display: block; font: 400 16.5px/1 var(--font-body); } .pd-f label b { color: #c0392b; font-weight: 600; }
.pd-i { position: relative; margin-top: 8px; }
.pd-i svg { position: absolute; left: 16px; top: 50%; width: 22px; height: 22px; margin-top: -11px; fill: none; stroke: #2b2418; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; pointer-events: none; }
.pd-i input { display: block; width: 100%; box-sizing: border-box; padding: 13px 14px 13px 52px; border-radius: 12px; border: 1px solid rgba(43, 36, 24, .28); background: rgba(255, 255, 255, .55); font: 400 16.5px/1.2 var(--font-body); color: #2b2418; }
.pd-i input::placeholder { color: rgba(43, 36, 24, .5); }
.pd-i input:focus { outline: 2px solid rgba(31, 74, 134, .6); outline-offset: 1px; background: #fff; }
.pd-f.bad .pd-i input { border-color: #c0392b; }
.pd-e { display: none; margin-top: 6px; font: 400 13px/1.2 var(--font-body); color: #c0392b; } .pd-f.bad .pd-e { display: block; }
.pd-note { margin: 10px 0 0; font: italic 400 14px/1.3 var(--font-body); color: rgba(43, 36, 24, .72); }
#pdmodal .m-submit { margin-top: 22px; font-size: 25px; }
.pd-ok { display: none; margin: 14px 0 0; text-align: center; font: 500 15px/1.3 var(--font-body); color: #1f4a86; } .pd-ok.on { display: block; }
@media (max-width: 760px) { #prmodal .card { grid-template-columns: 1fr; width: min(1200px, 96vw); height: auto; max-height: 94vh; overflow: auto; } .pr-side { display: none; } .pr-main { padding: 24px 18px 18px; } .pr-id { position: static; margin-bottom: 8px; } .pr-top { grid-template-columns: 1fr; height: auto; } .pr-pp { flex-direction: column; gap: 14px; } .pr-st { width: 100%; box-sizing: border-box; } .pr-gt { display: none; } .pr-dl { width: 100%; box-sizing: border-box; } #pdmodal .card { width: min(560px, 96vw); padding: 24px 20px; box-sizing: border-box; max-height: 94vh; overflow: auto; } .pd-g { grid-template-columns: 1fr; } }
'''
HTML = r'''<div id="prmodal" class="ov" aria-hidden="true" role="dialog" aria-label="Your personalized proposal">
  <div class="card">
    <button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
    <div class="pr-side">
      <img class="lg1" src="logo_prime_white.png" alt="Prime PropTech" draggable="false"><i class="rule"></i><img class="lg2" src="logo_selvatica.png" alt="Selvática Residences" draggable="false">
      <h3>Your Personalized Proposal</h3><i></i>
    </div>
    <div class="pr-main">
      <div class="pr-id" id="prId"></div>
      <div class="pr-top">
        <div class="pr-l"><h2 id="prName">Residence</h2><div class="pr-eye">Selv&aacute;tica Residences</div><div class="pr-plan"><img id="prPlan" src="plan20.webp" alt="Floor plan" draggable="false"></div></div>
        <div class="pr-r">
          <div class="pr-price"><small>Purchase Price</small><b id="prPrice"></b><span id="prPpm"></span></div>
          <ul class="pr-feat" id="prFeat"></ul>
          <div class="pr-inc"><h4>Included in the price</h4><ul>
            <li><i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></i>Fully Finished Residence</li><li><i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></i>Built-in Closets</li>
            <li><i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></i>Fitted Kitchen &amp; Appliances</li><li><i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></i>Air Conditioning</li>
          </ul></div>
        </div>
      </div>
      <div class="pr-h">Payment Plan</div>
      <div class="pr-pp" id="prPP"></div>
      <button class="pr-dl" id="prDl" type="button"><svg viewBox="0 0 24 24"><path d="M6 3h8l5 5v13H6V3Z"/><path d="M14 3v5h5M9 13h7M9 17h7"/></svg>Download My Proposal</button>
      <p class="pr-foot"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>Illustrative proposal. Final pricing and payment terms are subject to developer confirmation.</p>
    </div>
  </div>
</div>

<div id="pdmodal" class="ov" aria-hidden="true" role="dialog" aria-label="Personalize your proposal">
  <div class="card">
    <button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
    <img class="pd-lg" src="logo_prime_black.png" alt="Prime PropTech" draggable="false">
    <div class="pd-rule"></div>
    <form id="pdForm" novalidate>
      <h2>Personalize Your Proposal</h2>
      <p class="pd-sub" id="pdSub">Selv&aacute;tica Residences</p>
      <div class="pd-sec">Client Information</div>
      <div class="pd-g">
        <div class="pd-f full"><label for="pdName">Full Name <b>*</b></label><div class="pd-i"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/></svg><input id="pdName" type="text" autocomplete="name" placeholder="Enter client&rsquo;s full name"></div><div class="pd-e">Please enter the client&rsquo;s full name.</div></div>
        <div class="pd-f"><label for="pdMail">Email Address <b>*</b></label><div class="pd-i"><svg viewBox="0 0 24 24"><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6.5L20.5 7"/></svg><input id="pdMail" type="email" autocomplete="email" placeholder="Enter email address"></div><div class="pd-e">Please enter a valid email address.</div></div>
        <div class="pd-f"><label for="pdTel">Phone Number <b>*</b></label><div class="pd-i"><svg viewBox="0 0 24 24"><path d="M6.5 3.5l3 .5 1.5 4-2 1.5a11 11 0 0 0 5.5 5.5l1.5-2 4 1.5.5 3a2 2 0 0 1-2 2A15.500 15.500 0 0 1 4.500 5.500a2 2 0 0 1 2-2Z"/></svg><input id="pdTel" type="tel" autocomplete="tel" placeholder="+507"></div><div class="pd-e">Please enter a valid phone number.</div></div>
      </div>
      <div class="pd-sec two">Property Advisor</div>
      <div class="pd-f"><label for="pdAdv">Broker / Sales Representative</label><div class="pd-i"><svg viewBox="0 0 24 24"><rect x="3" y="7.5" width="18" height="12" rx="2"/><path d="M9 7.5V6a1.500 1.500 0 0 1 1.500-1.500h3A1.500 1.500 0 0 1 15 6v1.500M3 13h18"/></svg><input id="pdAdv" type="text" placeholder="Enter advisor&rsquo;s name"></div></div>
      <p class="pd-note">Optional &mdash; automatically populated when a broker is logged in.</p>
      <button class="m-submit" type="submit"><svg viewBox="0 0 24 24"><path d="M12 3v12M7 10.5l5 5 5-5M4 20h16"/></svg>Generate &amp; Download Proposal</button>
      <p class="pd-ok" id="pdOk" role="status"></p>
    </form>
  </div>
</div>

'''
JS = r'''
  // Personalized proposal: the sheet from the command centre's "Get Personalized Proposal", then the small details form from its Download button
  var prmodal = gid("prmodal"), pdmodal = gid("pdmodal");
  var PR_TERR = '<svg viewBox="0 0 24 24"><path d="M3 20h18M5 20V10M19 20V10M3 10h18M9 10v10M15 10v10M12 10v10"/></svg>';
  function propOpen() {
    var u = PC_U; if (!u) return;
    var sea = u.view === "sea", baths = u.baths || u.beds, pp = u.pp || {};
    gid("prName").textContent = "Residence " + u.num; gid("prId").textContent = "Proposal ID:  SEL-" + u.num;
    gid("prPrice").textContent = usd(u.price); gid("prPpm").textContent = usd(u.ppm) + " / m²"; gid("prPlan").src = gid("pcPlan").src;
    var F = [[PCI.bed, u.beds + (u.beds === 1 ? " Bedroom" : " Bedrooms")], [PCI.bath, baths + (baths === 1 ? " Bathroom" : " Bathrooms")], [PCI.area, u.interior + " m² Interior Area"], [PR_TERR, u.exterior + " m² Terrace"], [PCI.layers, "Level " + u.n], [sea ? PCI.waves : PCI.city, sea ? "Sea View" : "City View"]];
    gid("prFeat").innerHTML = F.map(function (f) { return "<li>" + f[0] + "<span>" + f[1] + "</span></li>"; }).join("");
    var S = [["Reservation", "", pp.res], ["Down Payment", "10% (less reservation)", pp.dp], ["During Construction", "20%", pp.cn], ["At Handover", "70%", pp.ho]], arrow = '<div class="pr-gt"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></div>';
    gid("prPP").innerHTML = S.map(function (s, i) { return (i ? arrow : "") + '<div class="pr-st' + (s[1] ? "" : " nosub") + '"><em>0' + (i + 1) + "</em><b>" + s[0] + "</b>" + (s[1] ? "<small>" + s[1] + "</small>" : "") + "<span>" + usd(s[2]) + "</span></div>"; }).join("");
    fitModal(prmodal); prmodal.classList.add("on"); prmodal.setAttribute("aria-hidden", "false");
  }
  function pdOpen() {
    var u = PC_U; if (!u) return;
    gid("pdSub").innerHTML = "Selv&aacute;tica Residences &middot; Residence " + u.num;
    ["pdName", "pdMail", "pdTel", "pdAdv"].forEach(function (id) { gid(id).value = ""; gid(id).closest(".pd-f").classList.remove("bad"); });
    gid("pdOk").className = "pd-ok"; gid("pdOk").textContent = "";
    fitModal(pdmodal); pdmodal.classList.add("on"); pdmodal.setAttribute("aria-hidden", "false");
  }
  gid("pcProp").addEventListener("click", propOpen);
  gid("prDl").addEventListener("click", pdOpen);
  gid("pdForm").addEventListener("submit", function (e) {   // only checks the three required fields for now; building the proposal file is still to come
    e.preventDefault();
    var n = gid("pdName").value.trim(), m = gid("pdMail").value.trim(), t = gid("pdTel").value.trim();
    var ok = { pdName: n.length > 1, pdMail: /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(m), pdTel: /^[+()\d\s-]+$/.test(t) && t.replace(/\D/g, "").length >= 7 }, all = true;
    Object.keys(ok).forEach(function (id) { gid(id).closest(".pd-f").classList.toggle("bad", !ok[id]); if (!ok[id]) all = false; });
    var s = gid("pdOk"); s.className = "pd-ok" + (all ? " on" : ""); s.textContent = all ? "Thank you. Your proposal download will be connected here." : "";
  });
  [prmodal, pdmodal].forEach(function (o) {
    o.addEventListener("click", function (e) { if (e.target === o || (e.target.closest && e.target.closest(".x"))) closeOv(o); });
    o.addEventListener("pointerdown", function (e) { e.stopPropagation(); });
  });
  window.addEventListener("resize", function () { fitModal(prmodal); fitModal(pdmodal); });
  window.addEventListener("keydown", function (e) {   // Escape closes the small form first, then the sheet (before the command centre's own Escape)
    if (e.key !== "Escape") return;
    if (pdmodal.classList.contains("on")) { closeOv(pdmodal); e.stopImmediatePropagation(); e.preventDefault(); }
    else if (prmodal.classList.contains("on")) { closeOv(prmodal); e.stopImmediatePropagation(); e.preventDefault(); }
  }, true);
'''
EDITS = [
 ('.m-foot { margin: 12px 0 0; text-align: center; font: 400 14px/1.2 var(--font-body); }\n', '.m-foot { margin: 12px 0 0; text-align: center; font: 400 14px/1.2 var(--font-body); }\n' + CSS),
 ('<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">', HTML + '<div id="pcc" aria-hidden="true" role="dialog" aria-label="Purchase Command Center">'),
 ('  gid("oForm").addEventListener("submit", function (e) { e.preventDefault(); });   // sending the offer is still to come\n',
  '  gid("oForm").addEventListener("submit", function (e) { e.preventDefault(); });   // sending the offer is still to come\n' + JS),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'id="prmodal"' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
