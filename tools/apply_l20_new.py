# Level 20 new clip sequence: writes manifest20.json for the new segments and patches a page template (the live page with its wrapper removed, WALKDATA placeholders restored) so that
# the tour bar, the routes, the first tour clip, the plan picture, the plan box and the flight's timing all match the new clips.   usage: apply_l20_new.py <template in> <template out>
import json, re, sys
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'
FPS = 24
lens = json.load(open(W + '/web20d/seg0_lens.json'))                # frames per clip in segment 0: plan > living, living > balcony view, session-2 clip, pan left, pan right
n1 = 840; n2 = 192
t = [0.0]
for n in lens: t.append(round(t[-1] + n / FPS, 4))
segs = [{"file": "walk20b_1.mp4", "rfile": "walk20b_1r.mp4", "frames": sum(lens), "dur": round(sum(lens) / FPS, 4)},
        {"file": "walk20b_2.mp4", "rfile": "walk20b_2r.mp4", "frames": n1, "dur": round(n1 / FPS, 4)},
        {"file": "walk20b_3.mp4", "rfile": "walk20b_3r.mp4", "frames": n2, "dur": round(n2 / FPS, 4)}]
step = round(1 / FPS, 4)
def it(i, s, a, b, rev=False):
    d = {"id": i, "seg": s, "a": a, "b": round(b - step, 4) if rev else b}
    if rev: d["rev"] = True
    return d
items = [it("E01", 0, t[0], t[1]), it("E02", 0, t[1], t[2]), it("E03", 0, t[2], t[3]), it("E04", 0, t[3], t[4]), it("E05", 0, t[4], t[5]),
         it("E06", 1, 0.0, 8.0), it("E07", 1, 8.0, 16.0), it("E08", 1, 16.0, 24.0), it("E09", 1, 16.0, 24.0, True), it("E10", 1, 24.0, 32.0), it("E11", 1, 24.0, 32.0, True),
         it("E14", 1, 8.0, 16.0, True), it("E15", 1, 0.0, 8.0, True), it("E16", 2, 0.0, 8.0), it("E17", 2, 0.0, 8.0, True),
         it("E18", 0, t[4], t[5], True), it("E19", 0, t[3], t[4], True), it("E20", 0, t[2], t[3], True), it("E21", 0, t[1], t[2], True), it("E22", 0, t[0], t[1], True)]
man = {"segs": segs, "items": items}
json.dump(man, open(W + '/walk/manifest20.json', 'w'), indent=1)
if len(sys.argv) < 3: sys.exit()

s = open(sys.argv[1]).read()
def sub1(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
# 1) the flight: speed table of the new clips and the moments where the picture goes white / plain
R = json.load(open(W + '/n20/F20_R_newflight2.json'))
m = re.search(r'var F20_R = \[([^\]]*)\];', s); assert m
s = s.replace(m.group(0), 'var F20_R = [' + ', '.join(str(x) for x in R) + '];')
sub1('F20_WHITE = F20_T2 + 1.95, F20_PLAIN = F20_T2 + 2.4', 'F20_WHITE = F20_T2 + 3.25, F20_PLAIN = F20_T2 + 3.5')
sub1('src="stage20_k15.mp4"', 'src="stage20b_k15.mp4"')
# 2) the new plan picture (transparent) and where it sits in the frame
sub1('<img id="pcPlan" src="plan20.webp"', '<img id="pcPlan" src="plan20n.webp"')
sub1('gid("pcPlan").src = lv === 30 ? "plan30.webp" : "plan20.webp"', 'gid("pcPlan").src = lv === 30 ? "plan30.webp" : "plan20n.webp"')
sub1('20: [0.158, 0.117, 0.898, 0.906] };', '20: [0.037, 0.101, 0.99, 0.984] };')
# 3) the tour bar and the routes
sub1('["living", "Living Room", "tb20_living.webp", "E02"], ["dining", "Dining Room", "tb20_dining.webp", "E03"], ["kitchen", "Kitchen", "tb20_kitchen.webp", "E04"]',
     '["living", "Living Room", "tb20n_living.webp", "E01"], ["dining", "Dining Room", "tb20n_dining.webp", "E02"], ["kitchen", "Kitchen", "tb20n_kitchen.webp", "E03"]')
sub1('of: { E01: "living", E02: "living", E03: "dining", E04: "kitchen", E05: "dining", E06: "master", E07: "master", E08: "closet", E09: "closet", E10: "washroom", E11: "washroom", E14: "master", E15: "dining", E16: "bed2", E17: "dining", E18: "living", E19: "living", E20: "living" } }',
     'of: { E01: "living", E02: "dining", E03: "kitchen", E04: "living", E05: "living", E06: "master", E07: "master", E08: "closet", E09: "closet", E10: "washroom", E11: "washroom", E14: "master", E15: "living", E16: "bed2", E17: "living", E18: "living", E19: "kitchen", E20: "dining", E21: "living", E22: "living" } }')
sub1('20: { living: { to: "E02", direct: [0, "E02"] }, dining: { to: "E03", hub: "E02", direct: [0, "E04"] }, kitchen: { to: "E04", hub: "E03", direct: ["E03", "E05"] },',
     '20: { living: { to: "E01", direct: [0, "E01"] }, dining: { to: "E02", hub: "E01", direct: [0, "E03"] }, kitchen: { to: "E03", hub: "E02", direct: ["E02", "E04"] },')
sub1('master: { to: "E06", hub: "E05", hub2: "E07", direct: ["E04", "E09"] }, closet: { to: "E08", hub: "E07", direct: ["E06", "E09"] }',
     'master: { to: "E06", hub: "E05", hub2: "E07", direct: ["E04", "E09"] }, closet: { to: "E08", hub: "E07", direct: ["E06", "E09"] }')   # unchanged: E05 now ends in the hallway
# 4) the first tour clip is now the plan > living room clip for both levels
sub1('var ei = wLvl === 20 ? 1 : 0;', 'var ei = 0;')
s = re.sub(r'var ei = 0;[ ]*//[^\n]*', 'var ei = 0;   // the first clip (the plan zooms into the apartment and lands in the living room) plays by itself, which is where the tour stops', s, count=1)
# 5) the walkthrough data
assert s.count('/*WALKDATA*/null') == 1 and s.count('/*WALKDATA20*/null') == 1
m30 = json.load(open(W + '/walk/manifest.json'))
s = s.replace('/*WALKDATA*/null', json.dumps(m30, separators=(',', ':'))).replace('/*WALKDATA20*/null', json.dumps(man, separators=(',', ':')))
open(sys.argv[2], 'w').write(s)
print('patched', len(s), 'bytes; clips', lens, 'timeline', t)
