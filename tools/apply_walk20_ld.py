"""Level 20 (Residence 1805): quick living room <> dining room clips (living_dining20.mp4, dining_living20.mp4, built by
build_walk20_lk3.py with the new living room <> kitchen clips): a click on Dining Room from the living room, or on Living Room
from the dining room, plays its clip (fast, easing to a stop), then the footage takes over on the same frame. Idempotent."""
import sys

PAIRS = [
    ('  vkl.setAttribute("data-src", "kitchen_living20.mp4"); vkl.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vkl, vlk.nextSibling);\n',
     '  vkl.setAttribute("data-src", "kitchen_living20.mp4"); vkl.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vkl, vlk.nextSibling);\n'
     '  var vld = document.createElement("video"); vld.id = "vld"; vld.className = "vid"; vld.muted = true; vld.setAttribute("muted", ""); vld.setAttribute("playsinline", ""); vld.playsInline = true; vld.preload = "none"; vld.setAttribute("aria-hidden", "true");   // level 20: living room > dining room, fast (apply_walk20_ld.py)\n'
     '  vld.setAttribute("data-src", "living_dining20.mp4"); vld.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vld, vkl.nextSibling);\n'
     '  var vdl = document.createElement("video"); vdl.id = "vdl"; vdl.className = "vid"; vdl.muted = true; vdl.setAttribute("muted", ""); vdl.setAttribute("playsinline", ""); vdl.playsInline = true; vdl.preload = "none"; vdl.setAttribute("aria-hidden", "true");   // and the way back, dining room > living room\n'
     '  vdl.setAttribute("data-src", "dining_living20.mp4"); vdl.style.zIndex = 1; if (wsnap.parentNode) wsnap.parentNode.insertBefore(vdl, vld.nextSibling);\n'),
    ('.concat([wsnap, vintro, voutro, vlk, vkl]).forEach(', '.concat([wsnap, vintro, voutro, vlk, vkl, vld, vdl]).forEach('),
    ('if (lv === 20) [vintro, voutro, vlk, vkl].forEach(', 'if (lv === 20) [vintro, voutro, vlk, vkl, vld, vdl].forEach('),
    ('    var Q = r === "kitchen" ? { v: document.getElementById("vlk"), from: "living", to: wE("E04") } : r === "living" ? { v: document.getElementById("vkl"), from: "kitchen", to: wE("E02") } : null;\n',
     '    var Q = r === "kitchen" ? { v: document.getElementById("vlk"), from: "living", to: wE("E04") }\n'
     '          : r === "living" ? (wAtView("dining") ? { v: document.getElementById("vdl"), from: "dining", to: wE("E02") } : { v: document.getElementById("vkl"), from: "kitchen", to: wE("E02") })\n'
     '          : r === "dining" ? { v: document.getElementById("vld"), from: "living", to: wE("E03") } : null;   // living room <> dining room: fast (apply_walk20_ld.py); living room <> kitchen: fast to the dining room, then the normal speed\n'),
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if 'id = "vld"' in s:
        print("already", p); continue
    for old, new in PAIRS:
        assert s.count(old) == 1, (p, old[:60])
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("patched", p)
