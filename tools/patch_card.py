import re
W = '/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2/'
t = open(W + 'artifact_tpl.html').read()
def rep(old, new, cnt=1):
    global t
    assert t.count(old) == cnt, (t.count(old), old[:100])
    t = t.replace(old, new)

# level heading centred over the box
rep('box-sizing: border-box; padding-left: calc(6px * var(--ps)); pointer-events: none; color: var(--cream);', 'box-sizing: border-box; text-align: center; pointer-events: none; color: var(--cream);')

# N to the left side, legend removed, bigger plan, +1px texts
rep('.c-side .n { position: absolute; right: 8px; top: 2px;', '.c-side .n { position: absolute; left: 8px; top: 2px;')
rep('.c-side span { font: 500 11px/1', '.c-side span { font: 500 12px/1')
rep('gap: 3px; font: 500 11px/1 var(--font-body); color: var(--cream); }', 'gap: 3px; font: 500 12px/1 var(--font-body); color: var(--cream); }')
n = '<div class="n"><span>N</span><svg width="12" height="14" viewBox="0 0 12 14" aria-hidden="true" style="stroke-width:1.2"><path d="M6 1L10.5 12 6 9.6 1.5 12Z" fill="rgba(244,234,214,.9)"/></svg></div>'
rep(n, '')
rep('<div class="c-side l"><div class="in">', '<div class="c-side l">' + n + '<div class="in">')
i = t.index('          <div class="c-legend">'); j = t.index('\n', i); t = t[:i] + t[j + 1:]
rep('  .c-legend { display: none; }\n', '')
rep('.c-mapwrap { margin: 12px auto 0; width: 410px; }', '.c-mapwrap { margin: 12px auto 0; width: 452px; }')
rep('table-layout: fixed; font: 500 12.65px/1 var(--font-body); }', 'table-layout: fixed; font: 500 13.65px/1 var(--font-body); }')
rep('#uTable td { padding: 0 4px; height: 23px;', '#uTable td { padding: 0 4px; height: 24px;')
rep('font: 400 13.5px/1.1 var(--font-body); }\n#rRows svg', 'font: 400 14.5px/1.1 var(--font-body); }\n#rRows svg')
rep('(h - 120) / 648)', '(h - 120) / 672)')

# Explore: centred, 40% bigger
rep('#exBtn .lbl { position: absolute; left: 12px; right: 10px; bottom: 10px; z-index: 1; display: flex; align-items: center; gap: 9px; font: 500 13px/1 var(--font-body); text-align: left;',
    '#exBtn .lbl { position: absolute; inset: 0; z-index: 1; display: flex; align-items: center; justify-content: center; gap: 13px; font: 500 18.2px/1 var(--font-body); text-align: center;')
rep('#exBtn .play { width: 26px; height: 26px; flex: none; }', '#exBtn .play { width: 36px; height: 36px; flex: none; }')
rep('background: linear-gradient(180deg, rgba(0, 0, 0, 0) 45%, rgba(8, 12, 18, .62)); pointer-events: none; }', 'background: radial-gradient(ellipse at 50% 50%, rgba(8, 12, 18, .5), rgba(8, 12, 18, .12) 75%); pointer-events: none; }')
rep('#exBtn .lbl { font-size: 11px; gap: 6px; }', '#exBtn .lbl { font-size: 15.4px; gap: 9px; }')
# bigger arrow icon inside the label
m = re.search(r'(<span id="exLbl">Explore Residence</span><svg viewBox="0 0 24 24" )width="16" height="16"', t); assert m
t = t.replace(m.group(0), m.group(1) + 'width="22" height="22"')

# CTAs 15% bigger
rep('#req { position: absolute; z-index: 4; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); padding: 12px 22px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 13.5px/1',
    '#req { position: absolute; z-index: 4; right: var(--m); top: calc(max(24px, env(safe-area-inset-top, 0px)) + 4px); padding: 14px 25px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 15.5px/1')
rep('.nb { position: absolute; z-index: 4; bottom: max(26px, env(safe-area-inset-bottom, 0px)); padding: 12px 22px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 13.5px/1',
    '.nb { position: absolute; z-index: 4; bottom: max(26px, env(safe-area-inset-bottom, 0px)); padding: 14px 25px; border-radius: 999px; cursor: pointer; pointer-events: auto; font: 500 15.5px/1')
rep('padding: 10px 14px; font-size: 12px; }\n  .panel', 'padding: 11.5px 16px; font-size: 13.8px; }\n  .panel')
open(W + 'artifact_tpl.html', 'w').write(t)
print('ok')
