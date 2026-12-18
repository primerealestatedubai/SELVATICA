# Login screen: no local stand-in clip any more. Only the YouTube video plays on the left; until it is playing, the panel stays plain (dark green with the logo).
# usage: apply_login_novid.py <page> [<page> ...]   (idempotent)
import sys
REPS = [
    ('<div class="lg-media" id="lgMedia"><video id="lgVid" src="pool_flight.mp4" muted loop autoplay playsinline preload="auto" aria-hidden="true"></video><img class="lg-brand"',
     '<div class="lg-media" id="lgMedia"><img class="lg-brand"'),
    ('The local clip (pool_flight.mp4) shows until YouTube is playing, and stays if YouTube is blocked or the video cannot be embedded. "" = local clip only',
     'Until YouTube is playing the panel stays plain (no stand-in clip)'),
    ('var login = document.getElementById("login"), vid = document.getElementById("lgVid"), media = document.getElementById("lgMedia");',
     'var login = document.getElementById("login"), media = document.getElementById("lgMedia");'),
    ('media.insertBefore(yt, vid.nextSibling);', 'media.insertBefore(yt, media.firstChild);'),
    ('// YouTube reports its state: 1 = playing, then the local clip gives way', '// YouTube reports its state: 1 = playing, then it fades in'),
    ('if (st === 1) { yt.classList.add("live"); window.removeEventListener("message", onYt); setTimeout(function () { try { vid.pause(); } catch (x) {} }, 1000); }',
     'if (st === 1) { yt.classList.add("live"); window.removeEventListener("message", onYt); }'),
    ('  var pr = vid.play(); if (pr && pr.catch) pr.catch(function () {});\n', ''),
    ('setTimeout(function () { try { vid.pause(); vid.removeAttribute("src"); vid.load(); } catch (x) {} if (login.parentNode) login.parentNode.removeChild(login); }, 800);',
     'setTimeout(function () { if (login.parentNode) login.parentNode.removeChild(login); }, 800);'),
    ('/* hidden until YouTube is really playing; until then (or if it is blocked) the local clip shows */', '/* hidden until YouTube is really playing */'),
]
for p in sys.argv[1:]:
    s = open(p).read(); n = 0
    for a, b in REPS:
        if a in s:
            assert s.count(a) == 1, (p, a[:60]); s = s.replace(a, b); n += 1
        else:
            assert b == '' or b in s, (p, 'missing', a[:60])
    assert 'lgVid' not in s and 'vid.' not in s[s.index('<script id="lgJs">'):s.index('<!-- LOGIN-DEMO:END -->')], p
    open(p, 'w').write(s); print(p, 'changed', n)
