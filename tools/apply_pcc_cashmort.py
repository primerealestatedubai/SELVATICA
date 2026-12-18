"""Purchase Command Center: bring back the Cash Purchase / Mortgage switch.
Cash Purchase shows the cash block (Developer Payment Plan / Pay in Full); Mortgage shows the
mortgage block, which now carries the 10% / 20% / 30% equity quick picks beside the Equity slider.
Usage: python3 -B tools/apply_pcc_cashmort.py <page.html> [more pages...]   (idempotent)"""
import sys
R = [
 ('.pc-tog { display: grid; grid-template-columns: repeat(3, 1fr);',
  '.pc-tog { display: grid; grid-template-columns: 1fr 1fr;'),
 ('.pc-sl label { font: 500 16px/1 var(--font-body); }',
  '.pc-sl label { font: 500 16px/1 var(--font-body); }\n'
  '.pc-sl.eq { grid-template-columns: 1fr auto auto; column-gap: 14px; }\n'
  '.pc-eqq { display: flex; gap: 4px; padding: 3px; border-radius: 9px; background: rgba(120, 100, 60, .12); }\n'
  '.pc-eqq button { height: 26px; min-width: 46px; padding: 0 8px; border: 0; border-radius: 7px; background: transparent; color: #4a3f31; font: 500 13px/1 var(--font-body); cursor: pointer; transition: background .2s ease, color .2s ease; }\n'
  '.pc-eqq button[aria-pressed="true"] { background: linear-gradient(180deg, #2f609f, #1f4a86); color: #f6efe0; }'),
 ('<div class="pc-tog" id="pcTog"><button type="button" data-e="10" aria-pressed="false">10%</button><button type="button" data-e="20" aria-pressed="false">20%</button><button type="button" data-e="30" aria-pressed="true">30%</button></div>',
  '<div class="pc-tog" id="pcTog"><button type="button" data-m="cash" aria-pressed="false">Cash Purchase</button><button type="button" data-m="mort" aria-pressed="true">Mortgage</button></div>'),
 ('<div class="pc-sl"><label for="pcEq">Equity Contribution</label><output id="pcEqV"></output>',
  '<div class="pc-sl eq"><label for="pcEq">Equity Contribution</label><div class="pc-eqq" id="pcEqTog"><button type="button" data-e="10" aria-pressed="false">10%</button><button type="button" data-e="20" aria-pressed="false">20%</button><button type="button" data-e="30" aria-pressed="true">30%</button></div><output id="pcEqV"></output>'),
 ('[].forEach.call(gid("pcTog").children, function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-e") === PCS.eq ? "true" : "false"); });',
  '[].forEach.call(gid("pcTog").children, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-m") === PCS.mode ? "true" : "false"); });\n'
  '    [].forEach.call(gid("pcEqTog").children, function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-e") === PCS.eq ? "true" : "false"); });'),
 ('gid("pcTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.mode = "mort"; PCS.eq = +b.getAttribute("data-e"); gid("pcEq").value = PCS.eq; pcCalc(); } });',
  'gid("pcTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.mode = b.getAttribute("data-m"); pcCalc(); } });\n'
  '  gid("pcEqTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.eq = +b.getAttribute("data-e"); gid("pcEq").value = PCS.eq; pcCalc(); } });'),
 ('  .pc-price { font-size: 44px; }\n}',
  '  .pc-price { font-size: 44px; }\n'
  '  .pc-blk { height: auto; gap: 16px; }\n'
  '  .pc-sl.eq { grid-template-columns: 1fr auto; } .pc-eqq { grid-column: 1 / -1; grid-row: 2; } .pc-eqq button { flex: 1; height: 30px; }\n}'),
]
MOB = '  .pc-blk { height: auto; gap: 16px; }'
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if 'id="pcEqTog"' in s:
        if MOB not in s:   # first version lacked the phone layout
            a, b = R[-1]; assert s.count(a) == 1; open(p, "w", encoding="utf-8").write(s.replace(a, b)); print(p, "phone layout added")
        else: print(p, "already applied")
        continue
    for a, b in R:
        assert s.count(a) == 1, (p, a[:60], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "updated")
