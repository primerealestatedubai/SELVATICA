"""Bigger brochure pop-up; Purchase Options tabs 10% / 20% / 30% (equity presets, slider 10-90%);
Selvatica logo on the proposal form; plain picture on the proposal sheet's left side. Idempotent."""
import sys

R = [
    # brochure pop-up: wider and taller
    ("#bpop .bp-card { position: relative; flex: none; width: min(1120px, 86vw); height: min(760px, 84vh);",
     "#bpop .bp-card { position: relative; flex: none; width: min(1720px, 88vw); height: min(1080px, 87vh);"),
    # Purchase Options: three equity tabs instead of Cash Purchase / Mortgage
    ('<div class="pc-tog" id="pcTog"><button type="button" data-m="cash" aria-pressed="false">Cash Purchase</button><button type="button" data-m="mort" aria-pressed="true">Mortgage</button></div>',
     '<div class="pc-tog" id="pcTog"><button type="button" data-e="10" aria-pressed="false">10%</button><button type="button" data-e="20" aria-pressed="false">20%</button><button type="button" data-e="30" aria-pressed="true">30%</button></div>'),
    (".pc-tog { display: grid; grid-template-columns: 1fr 1fr;",
     ".pc-tog { display: grid; grid-template-columns: repeat(3, 1fr);"),
    ('<input id="pcEq" type="range" min="20" max="80" step="5" value="30">',
     '<input id="pcEq" type="range" min="10" max="90" step="5" value="30">'),
    ('[].forEach.call(gid("pcTog").children, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-m") === PCS.mode ? "true" : "false"); });',
     '[].forEach.call(gid("pcTog").children, function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-e") === PCS.eq ? "true" : "false"); });'),
    ('gid("pcTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.mode = b.getAttribute("data-m"); pcCalc(); } });',
     'gid("pcTog").addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button"); if (b) { PCS.mode = "mort"; PCS.eq = +b.getAttribute("data-e"); gid("pcEq").value = PCS.eq; pcCalc(); } });'),
    # proposal form: Selvatica logo (dark on the cream card) instead of Prime
    ('<img class="pd-lg" src="logo_prime_black.png" alt="Prime PropTech" draggable="false">',
     '<img class="pd-lg" src="logo_selvatica.png" alt="Selv&aacute;tica Residences" draggable="false">'),
    (".pd-lg { display: block; width: 118px; margin: 0 auto; }",
     ".pd-lg { display: block; width: 168px; margin: 6px auto 4px; filter: brightness(0); opacity: .86; }"),
    # proposal sheet: picture only, no logos or title on the left side
    ('    <div class="pr-side">\n      <img class="lg1" src="logo_prime_white.png" alt="Prime PropTech" draggable="false"><i class="rule"></i><img class="lg2" src="logo_selvatica.png" alt="Selvática Residences" draggable="false">\n      <h3>Your Personalized Proposal</h3><i></i>\n    </div>',
     '    <div class="pr-side"></div>'),
    (".pr-side::before { content: \"\"; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14, 40, 84, .34) 0%, rgba(14, 40, 84, 0) 38%, rgba(10, 28, 62, .86) 100%); }",
     ".pr-side::before { content: \"\"; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14, 40, 84, .08) 0%, rgba(14, 40, 84, 0) 40%, rgba(10, 28, 62, .18) 100%); }"),
]

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for old, new in R:
        if new in s:
            continue
        assert s.count(old) == 1, (p, old[:70])
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("ok", p)
