# First screen: the level card (right) and the level heading above it stay hidden until the visitor first hovers over the building (or picks a floor); after that they stay.
# usage: python3 tools/apply_card_reveal.py <html file> ...
import sys
EDITS = [
 ('#ui.hide .panel { opacity: 0; pointer-events: none;',
  '#ui.nocard #card, #ui.nocard #cLvl, #ui.nocard #cLvl .lv-arrow { opacity: 0; pointer-events: none; }   /* first screen: the level card stays hidden until the building is first hovered */\n#ui.hide .panel { opacity: 0; pointer-events: none;'),
 ('<div id="ui">', '<div id="ui" class="nocard">'),
 ('    if (!b) { glass.classList.remove("on"); return; }     // the card keeps the last level so it can be read\n',
  '    if (!b) { glass.classList.remove("on"); return; }     // the card keeps the last level so it can be read\n    ui.classList.remove("nocard");                        // the level card appears the first time a floor is hovered or chosen\n'),
 ('    if (locked()) return;\n    var k = +g.getAttribute("data-k"); if (k === lastRow) return; lastRow = k; renderCard(bands[k]); buzz();',
  '    if (locked()) return;\n    ui.classList.remove("nocard");\n    var k = +g.getAttribute("data-k"); if (k === lastRow) return; lastRow = k; renderCard(bands[k]); buzz();'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'id="ui" class="nocard"' in s: print('already applied', p); continue
    for a, b in EDITS:
        assert s.count(a) == 1, (p, a[:50], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', p)
