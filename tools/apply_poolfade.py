# Pool clip -> pool view hand-over: the pool view (#v8) used to fade in over .25 s (the page's own opacity transition on #v8 applies when the inline one is "") while the clip's last picture was already fading out over .5 s, so for about 0.3 s neither was opaque and the corner view showed through (the glitch just before the pool view locks in). Now #v8 comes on at once, beneath the clip's last picture (two frames are given to paint it), and only then does the clip fade away.
# usage: python3 tools/apply_poolfade.py <html file> ...
import sys
OLD = '''            v8.style.transition = ""; v8.style.opacity = 1; dirty = true;               // the pool view comes on beneath the clip's last picture, which then fades away
            vp.style.transition = "opacity .5s ease"; vp.style.opacity = 0;
            var fa = performance.now();
            (function fade() { if (my !== token) return; dirty = true; if (performance.now() - fa < 560) { requestAnimationFrame(fade); return; } vp.style.transition = ""; poolView = true; mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart(); })();
'''
NEW = '''            v8.style.transition = "none"; v8.style.opacity = 1; dirty = true;           // the pool view comes on AT ONCE beneath the clip's last picture (with the stylesheet's .25 s transition both pictures were half transparent for a moment and the corner view showed through)
            requestAnimationFrame(function () { requestAnimationFrame(function () {      // the pool view has been painted: now the clip's last picture fades away
              if (my !== token) return;
              vp.style.transition = "opacity .5s ease"; vp.style.opacity = 0;
              var fa = performance.now();
              (function fade() { if (my !== token) return; dirty = true; if (performance.now() - fa < 560) { requestAnimationFrame(fade); return; } vp.style.transition = ""; v8.style.transition = ""; poolView = true; mode = "spot"; backBtn.classList.add("on"); spHint.classList.add("on"); scrollStart(); })();
            }); });
'''
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    assert s.count(OLD) == 1, (p, s.count(OLD))
    open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); print('patched', p)
