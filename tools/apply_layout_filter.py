# Left filter box: Bedrooms 1-3 and Apartment Layout (60 / 80 / 110 m2) side by side, split by a fine line;
# area bands: 60 = under 80 m2, 80 = 80 to under 110 m2, 110 = 110 m2 and above.
# Usage: python3 apply_layout_filter.py FILE [FILE...]
import sys
def run(p):
    s = open(p, encoding='utf-8').read()
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (p, a[:80], s.count(a)); s = s.replace(a, b)
    rep('.f-g { margin-top: calc(12px * var(--gv, 1)); } #filters .f-g:first-of-type { margin-top: 0; }',
        '.f-g { margin-top: calc(12px * var(--gv, 1)); } #filters .f-g:first-of-type { margin-top: 0; }\n'
        '.f-row { display: flex; align-items: stretch; gap: 14px; margin-top: calc(12px * var(--gv, 1)); }   /* Bedrooms | Apartment Layout side by side */\n'
        '.f-row > .f-g { flex: 1 1 0; min-width: 0; margin-top: 0; }\n'
        '.f-row > .f-sep { flex: none; width: 1px; background: rgba(255, 255, 255, .22); }\n'
        '.f-row .f-chips { gap: 6px; }')
    rep('''      <div class="f-g"><h4>Bedrooms</h4><div class="f-chips" data-g="beds">
        <button type="button" class="f-chip" data-v="1" aria-pressed="false">1</button><button type="button" class="f-chip" data-v="2" aria-pressed="false">2</button><button type="button" class="f-chip" data-v="3" aria-pressed="false">3</button><button type="button" class="f-chip" data-v="4" aria-pressed="false">4</button></div></div>
      <div class="f-g"><h4>Apartment Layout (Total Area)</h4><div class="f-chips" data-g="area">
        <button type="button" class="f-chip" data-v="80" aria-pressed="false">80 m&sup2;</button><button type="button" class="f-chip" data-v="100" aria-pressed="false">100 m&sup2;</button><button type="button" class="f-chip" data-v="120" aria-pressed="false">120 m&sup2;</button><button type="button" class="f-chip" data-v="140" aria-pressed="false">140 m&sup2;</button><button type="button" class="f-chip" data-v="160" aria-pressed="false">160 m&sup2;</button></div></div>''',
'''      <div class="f-row"><div class="f-g"><h4>Bedrooms</h4><div class="f-chips" data-g="beds">
        <button type="button" class="f-chip" data-v="1" aria-pressed="false">1</button><button type="button" class="f-chip" data-v="2" aria-pressed="false">2</button><button type="button" class="f-chip" data-v="3" aria-pressed="false">3</button></div></div>
      <i class="f-sep" aria-hidden="true"></i>
      <div class="f-g"><h4>Apartment Layout</h4><div class="f-chips" data-g="area">
        <button type="button" class="f-chip" data-v="60" aria-pressed="false">60 m&sup2;</button><button type="button" class="f-chip" data-v="80" aria-pressed="false">80 m&sup2;</button><button type="button" class="f-chip" data-v="110" aria-pressed="false">110 m&sup2;</button></div></div></div>''')
    rep('var AREA_BANDS = { 80: [70, 90], 100: [90, 110], 120: [110, 130], 140: [130, 150], 160: [150, 170] };   // total area within about 10 m2 of the chip',
        'var AREA_BANDS = { 60: [0, 80], 80: [80, 110], 110: [110, Infinity] };   // total area: 60 = under 80 m2, 80 = 80 to under 110 m2, 110 = 110 m2 and above')
    rep('price = Math.round(total * rate / 1000) * 1000;', 'price = Math.round((t.priceArea || total) * rate / 1000) * 1000;')
    rep('var ch = (centerFilters.ref || 695) * 0.84, k = Math.min(K, (ch - G) / (f.offsetHeight + n.offsetHeight));',
        'var CUT = 72, ch = (centerFilters.ref || 695) * 0.84, k = Math.min(K, (ch - G) / (f.offsetHeight + n.offsetHeight + CUT));   // CUT: the row saved by putting Bedrooms and Apartment Layout side by side, so the pair is that much shorter instead of scaling up')
    rep('if ((f.offsetHeight + n.offsetHeight) * k > ch - G) hi = mid; else lo = mid;', 'if ((f.offsetHeight + n.offsetHeight + CUT) * k > ch - G) hi = mid; else lo = mid;')
    open(p, 'w', encoding='utf-8').write(s); print('ok', p)
for p in sys.argv[1:]: run(p)
