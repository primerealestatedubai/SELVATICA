# Level 20 kitchen with two views: the Kitchen button opens a sub bar (like the master bedroom's closet / washroom) with "Kitchen" and "Island View". The walk gets two clips after E04:
# K1 turns the camera 180 degrees to look back over the island at the living / dining area, K2 is the same turn backwards (scrolling on goes back to the kitchen view, then on with the walk).
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
# css: the sub bar shows only the buttons of its own group
rep("#tbar:not(.sub) .tb.sm, #tbar:not(.sub) .tb-cv { display: none; } #tbar.sub .tb.mn { display: none; }",
    "#tbar:not(.sub) .tb.sm, #tbar:not(.sub) .tb-cv { display: none; } #tbar.sub .tb.mn { display: none; }\n#tbar[data-sg=\"master\"] .tb.sm[data-g=\"kitchen\"], #tbar[data-sg=\"kitchen\"] .tb.sm[data-g=\"master\"] { display: none; }")
# rooms: level 20 gets its kitchen views, level 30 keeps closet / washroom (group master)
rep('sub: [["closet", "Closet", "tb20_closet.webp"], ["washroom", "Washroom", "tb20_wash.webp"]],\n          of: { E01: "living", E02: "dining"',
    'sub: [["closet", "Closet", "tb20_closet.webp", "master"], ["washroom", "Washroom", "tb20_wash.webp", "master"]],\n          of: { E01: "living", E02: "dining"')
rep('sub: [["closet", "Closet", "tb20_closet.webp"], ["washroom", "Washroom", "tb20_wash.webp"]],\n          of: { E01: "living", E02: "living"',
    'sub: [["kitchen", "Kitchen", "tb20_kitchen.webp", "kitchen"], ["island", "Island View", "tb20_island.webp", "kitchen"], ["closet", "Closet", "tb20_closet.webp", "master"], ["washroom", "Washroom", "tb20_wash.webp", "master"]],\n          of: { K1: "island", K2: "kitchen", E01: "living", E02: "living"')
rep("h += '<button type=\"button\" class=\"tb sm\" data-r=\"' + r[0] + '\">", "h += '<button type=\"button\" class=\"tb sm\" data-g=\"' + (r[3] || 'master') + '\" data-r=\"' + r[0] + '\">")
rep('function setSub(b) { tbar.classList.toggle("sub", !!b); }',
    'function setSub(b) { tbar.classList.toggle("sub", !!b); tbar.setAttribute("data-sg", b || ""); }\n  function subOf(r) { return r === "master" || r === "closet" || r === "washroom" ? "master" : wLvl === 20 && (r === "kitchen" || r === "island") ? "kitchen" : false; }   // which sub bar a room belongs to')
rep('wGoal = r; setSub(r === "master" || r === "closet" || r === "washroom");', 'wGoal = r; setSub(subOf(r));')
rep('curRoom = r; setSub(r === "master" || r === "closet" || r === "washroom");', 'curRoom = r; setSub(subOf(r));')
# routes (level 20): the kitchen view is the end of E04, the island view the end of K1; from outside, the walk fades to the clip before
rep('20: { living: { to: "E02", direct: [0, "E02"] }, dining: { to: "E03", hub: "E02", direct: [0, "E04"] }, kitchen: { to: "E04", hub: "E03", direct: ["E03", "E05"] },\n          master: { to: "E06", hub: "E05", hub2: "E07", direct: ["E04", "E09"] }',
    '20: { living: { to: "E02", direct: [0, "E02"] }, dining: { to: "E03", hub: "E02", direct: [0, "E04"] }, kitchen: { to: "E04", hub: "E03", direct: ["E03", "K2"] }, island: { to: "K1", hub: "E04", direct: ["E03", "K2"] },\n          master: { to: "E06", hub: "E05", hub2: "E07", direct: ["K2", "E09"] }')
open(p, 'w').write(s); print('ok')
