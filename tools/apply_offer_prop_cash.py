"""Three changes in the purchase pop-ups:
 1. Personalize Your Proposal: the form opens pre-filled (Rodrigo Larreynaga, rod@primeholding.ae, +507 6123 4567, broker Adriana), and
    Generate & Download Proposal downloads proposal_blank.pdf (a blank A4 page for now) as Selvatica_Proposal_Residence_<n>.pdf.
    In the Claude artifact it goes through the `downloads` capability (declare it on publish); elsewhere a plain download.
 2. Submit an Offer: tighter spacing, and a Buyer's Documents upload under the contact fields.
 3. Purchase Options > Cash Purchase: three options, Payment Plan 20/80, Payment Plan 30/70, Pay in Full; the Payment Plan
    card follows the plan picked (20/80: 10% down payment, 10% during construction, 80% at handover).
Usage: python3 -B tools/apply_offer_prop_cash.py <page.html> [more pages...]   (idempotent)"""
import sys
UP = '<svg viewBox="0 0 24 24"><path d="M12 16V4M7 8.5l5-5 5 5M4 15v3.5A1.500 1.500 0 0 0 5.500 20h13a1.500 1.500 0 0 0 1.500-1.500V15"/></svg>'
R = [
 # ---- 3. cash options
 ('.pc-chips { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }',
  '.pc-chips { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; } .pc-chips button { padding: 0 4px; font-size: 13.5px; white-space: nowrap; letter-spacing: -.005em; }\n@media (max-aspect-ratio: 1/1), (max-width: 760px) { .pc-chips button { white-space: normal; height: auto; min-height: 42px; line-height: 1.15; } }'),
 ('<button type="button" data-c="plan" aria-pressed="true">Developer Payment Plan</button><button type="button" data-c="full" aria-pressed="false">Pay in Full</button>',
  '<button type="button" data-c="p20" aria-pressed="false">Payment Plan 20/80</button><button type="button" data-c="p30" aria-pressed="true">Payment Plan 30/70</button><button type="button" data-c="full" aria-pressed="false">Pay in Full</button>'),
 ('PCS = { mode: "mort", eq: 30, rate: 6, term: 25, cash: "plan" }', 'PCS = { mode: "mort", eq: 30, rate: 6, term: 25, cash: "p30" }'),
 ('    PC_U.pp = { res: res, dp: dp, cn: cn, ho: ho }; pcCalc();',
  '    PC_U.pp = { res: res, dp: dp, cn: cn, ho: ho };\n'
  '    var cn2 = Math.round(P * 0.10); PC_U.pp20 = { res: res, dp: dp, cn: cn2, ho: P - res - dp - cn2 };   // the 20/80 plan: 10% down, 10% during construction, 80% at handover\n'
  '    pcCalc();'),
 ('''    var L, A, B;
    if (PCS.cash === "plan") {
      var pp = PC_U.pp, before = pp.res + pp.dp + pp.cn;
      L = [["Purchase price", usd(P)], ["Instalments until handover", usd(before)], ["Financing cost", "None"]];''',
  '''    var p20 = PCS.mode === "cash" && PCS.cash === "p20", q = p20 ? PC_U.pp20 : PC_U.pp;   // the Payment Plan card shows the plan picked (30/70 otherwise)
    if (q) gid("pcPP").innerHTML = [["Reservation", "Secures your residence", q.res], ["Down Payment", "10% (less reservation)", q.dp], ["During Construction", (p20 ? "10%" : "20%") + " in instalments", q.cn], ["At Handover", (p20 ? "80%" : "70%") + " on completion", q.ho]].map(function (r, i) { return '<div class="pc-row"><i>0' + (i + 1) + "</i><div><b>" + r[0] + "</b><small>" + r[1] + "</small></div><span>" + usd(r[2]) + "</span></div>"; }).join("");
    var L, A, B;
    if (PCS.cash === "p20" || PCS.cash === "p30") {
      var pp = PCS.cash === "p20" ? PC_U.pp20 : PC_U.pp, before = pp.res + pp.dp + pp.cn;
      L = [["Purchase price", usd(P)], ["Instalments until handover (" + (PCS.cash === "p20" ? "20%" : "30%") + ")", usd(before)], ["Financing cost", "None"]];'''),
 # ---- 2. offer: spacing and Buyer's Documents
 ('.o-cond textarea { height: 78px;', '.o-cond textarea { height: 58px;'),
 ('#omodal .m-submit { margin-top: 18px; }',
  '#omodal .m-submit { margin-top: 16px; }\n'
  '#omodal .m-sub { margin-bottom: 12px; } #omodal .o-sum { padding: 10px 0 12px; } #omodal .o-row { margin-top: 12px; } #omodal .o-cond { margin-top: 10px; } #omodal .o-h { margin-top: 12px; }\n'
  '.o-up { margin-top: 12px; } .o-up .o-ul { display: block; font: 400 15px/1 var(--font-body); }\n'
  '.o-drop { display: flex; align-items: center; gap: 12px; margin-top: 6px; padding: 10px 16px; border-radius: 10px; border: 1px dashed rgba(31, 74, 134, .45); background: rgba(255, 255, 255, .45); cursor: pointer; transition: background .2s ease, border-color .2s ease; }\n'
  '.o-drop:hover, .o-drop.drag { background: rgba(255, 255, 255, .85); border-color: #1f4a86; }\n'
  '.o-drop input { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }\n'
  '.o-drop:focus-within { outline: 2px solid rgba(31, 74, 134, .6); outline-offset: 1px; }\n'
  '.o-drop svg { flex: none; width: 22px; height: 22px; fill: none; stroke: #1f4a86; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }\n'
  '.o-drop span { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font: 400 15.5px/1.2 var(--font-body); color: #2b2418; }\n'
  '.o-drop em { flex: none; font: 400 13px/1 var(--font-body); font-style: normal; color: rgba(43, 36, 24, .55); }'),
 ('        <label>Telephone<input type="tel" name="tel" autocomplete="tel"></label>\n      </div>\n',
  '        <label>Telephone<input type="tel" name="tel" autocomplete="tel"></label>\n      </div>\n'
  '      <div class="o-up"><span class="o-ul">Buyer&rsquo;s Documents</span><label class="o-drop" id="oDrop">' + UP + '<input type="file" id="oDocs" name="docs" multiple accept=".pdf,.jpg,.jpeg,.png,.heic,.doc,.docx"><span id="oDocsT">Upload passport, ID or proof of funds</span><em>PDF, JPG, PNG</em></label></div>\n'),
 ('    oSetMode(PCS.mode); gid("oForm").querySelectorAll("textarea,input[name=name],input[name=email],input[name=tel]").forEach(function (i) { i.value = ""; });',
  '    oSetMode(PCS.mode); gid("oForm").querySelectorAll("textarea,input[name=name],input[name=email],input[name=tel]").forEach(function (i) { i.value = ""; });\n'
  '    oDocs.files = new DataTransfer().files; oDocsShow();'),
 ('  gid("pcOffer").addEventListener("click", offerOpen);',
  '  var oDocs = gid("oDocs"), oDrop = gid("oDrop");   // Buyer\'s Documents: the files picked (or dropped) are listed in the box\n'
  '  function oDocsShow() { var f = oDocs.files, n = f ? f.length : 0; gid("oDocsT").textContent = !n ? "Upload passport, ID or proof of funds" : n === 1 ? f[0].name : n + " files: " + [].map.call(f, function (x) { return x.name; }).join(", "); oDrop.classList.toggle("has", n > 0); }\n'
  '  oDocs.addEventListener("change", oDocsShow);\n'
  '  ["dragenter", "dragover"].forEach(function (ev) { oDrop.addEventListener(ev, function (e) { e.preventDefault(); oDrop.classList.add("drag"); }); });\n'
  '  ["dragleave", "drop"].forEach(function (ev) { oDrop.addEventListener(ev, function (e) { e.preventDefault(); oDrop.classList.remove("drag"); if (ev === "drop" && e.dataTransfer && e.dataTransfer.files.length) { oDocs.files = e.dataTransfer.files; oDocsShow(); } }); });\n'
  '  gid("pcOffer").addEventListener("click", offerOpen);'),
 # ---- 1. proposal: pre-filled, downloads the blank PDF
 ('''    ["pdName", "pdMail", "pdTel", "pdAdv"].forEach(function (id) { gid(id).value = ""; gid(id).closest(".pd-f").classList.remove("bad"); });''',
  '''    var PRE = { pdName: "Rodrigo Larreynaga", pdMail: "rod@primeholding.ae", pdTel: "+507 6123 4567", pdAdv: "Adriana" };   // pre-filled for the demo: one click downloads
    ["pdName", "pdMail", "pdTel", "pdAdv"].forEach(function (id) { gid(id).value = PRE[id]; gid(id).closest(".pd-f").classList.remove("bad"); });
    pdGet();'''),
 ('''    var s = gid("pdOk"); s.className = "pd-ok" + (all ? " on" : ""); s.textContent = all ? "Thank you. Your proposal download will be connected here." : "";''',
  '''    var s = gid("pdOk"); s.className = "pd-ok" + (all ? " on" : ""); s.textContent = all ? "Preparing your proposal\\u2026" : "";
    if (all) pdSave("Selvatica_Proposal_Residence_" + (PC_U ? PC_U.num : "") + ".pdf").then(function (ok) { s.textContent = ok ? "Your proposal has been downloaded." : ""; s.className = "pd-ok" + (ok ? " on" : ""); }, function () { s.textContent = "The proposal could not be downloaded. Please try again."; });'''),
 ('  gid("pcProp").addEventListener("click", propOpen);',
  '''  var PD_PDF = "proposal_blank.pdf", pdBlob = null, pdDl = null;   // the proposal file (a blank page for now); in the Claude artifact the save goes through its downloads capability
  try { if (window.claude && window.claude.use) window.claude.use("downloads").then(function (d) { pdDl = d; }, function () {}); } catch (e) {}
  function pdGet() { return pdBlob ? Promise.resolve(pdBlob) : fetch(PD_PDF).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) { pdBlob = b; return b; }); }
  function pdSave(fn) {
    function plain(bl) { var a = document.createElement("a"), url = URL.createObjectURL(bl); a.href = url; a.download = fn; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(url); }, 4000); return true; }
    return pdGet().then(function (bl) {
      if (pdDl) return pdDl.save({ filename: fn, data: bl }).then(function () { return true; }, function (er) { return er && er.code === "declined" ? false : plain(bl); });
      return plain(bl);
    });
  }
  gid("pcProp").addEventListener("click", propOpen);'''),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if 'var PD_PDF = "proposal_blank.pdf"' in s:
        print(p, "already applied"); continue
    for a, b in R:
        assert s.count(a) == 1, (p, a[:80], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "updated")
