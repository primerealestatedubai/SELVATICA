# Demo login screen in front of the page (no real accounts: anything entered, or nothing, opens the page).
# Left: a looping, muted video (a local file, or a YouTube link: set LOGIN_YT below to the video id). Right: the sign-in panel.
# usage: python3 tools/apply_login.py <html file> ...
import sys
BLOCK = r'''
<!-- LOGIN-DEMO:BEGIN -->
<style id="lgCss">
#login { position: fixed; inset: 0; z-index: 1000; display: grid; grid-template-columns: minmax(0, 1fr) clamp(340px, 31vw, 560px); background: #1d2f23; color: #f4ead6; font-family: "Jost", ui-sans-serif, system-ui, sans-serif; transition: opacity .7s ease, visibility 0s linear .7s; }
#login.out { opacity: 0; visibility: hidden; pointer-events: none; }
#login * { box-sizing: border-box; }
.lg-media { position: relative; overflow: hidden; background: #16241b; }
.lg-media video, .lg-media iframe { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); border: 0; pointer-events: none; }
.lg-media video { min-width: 100%; min-height: 100%; width: auto; height: auto; object-fit: cover; }
.lg-media iframe { width: max(100%, 177.78vh); height: max(100%, 56.25vw); opacity: 0; transition: opacity .9s ease; }   /* hidden until YouTube is really playing; until then (or if it is blocked) the local clip shows */
.lg-media iframe.live { opacity: 1; }   /* a 16:9 frame that always covers the area */
.lg-media::after { content: ""; position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(90deg, rgba(10, 22, 14, .55) 0%, rgba(10, 22, 14, .12) 38%, rgba(10, 22, 14, 0) 60%), linear-gradient(0deg, rgba(10, 22, 14, .42) 0%, rgba(10, 22, 14, 0) 26%), linear-gradient(180deg, rgba(10, 22, 14, .30) 0%, rgba(10, 22, 14, 0) 26%); }
.lg-brand { position: absolute; z-index: 2; left: 8%; top: 11%; width: clamp(170px, 21vw, 360px); height: auto; filter: drop-shadow(0 2px 14px rgba(0, 0, 0, .35)); }
.lg-panel { position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 6vh clamp(24px, 3.4vw, 56px);
  background: radial-gradient(120% 70% at 50% 0%, rgba(120, 150, 118, .22), rgba(120, 150, 118, 0) 60%), linear-gradient(180deg, #2d4633 0%, #213628 55%, #1b2d21 100%); border-left: 1px solid rgba(255, 255, 255, .10); }
.lg-prime { width: clamp(150px, 15vw, 250px); height: auto; display: block; }
.lg-rule { width: 70px; height: 2px; background: #c9ab6a; margin: clamp(22px, 5.5vh, 52px) 0; flex: none; }
.lg-form { width: 100%; max-width: 440px; display: flex; flex-direction: column; gap: 16px; margin: 0; }
.lg-field { position: relative; display: flex; align-items: center; height: 56px; border-radius: 999px; border: 1px solid rgba(244, 234, 214, .38); background: rgba(255, 255, 255, .03); transition: border-color .2s ease, background .2s ease; }
.lg-field:focus-within { border-color: rgba(244, 234, 214, .85); background: rgba(255, 255, 255, .07); }
.lg-field > svg { width: 22px; height: 22px; flex: none; margin-left: 20px; fill: none; stroke: #f4ead6; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; opacity: .9; }
.lg-field input { flex: 1; min-width: 0; height: 100%; padding: 0 18px 0 16px; background: none; border: 0; outline: 0; color: #f4ead6; font: 400 17px/1 "Jost", ui-sans-serif, system-ui, sans-serif; letter-spacing: .01em; }
.lg-field input::placeholder { color: rgba(244, 234, 214, .82); }
.lg-field input:-webkit-autofill { -webkit-text-fill-color: #f4ead6; transition: background-color 9999s; }
.lg-eye { flex: none; width: 44px; height: 44px; margin-right: 8px; padding: 0; border: 0; background: none; cursor: pointer; display: flex; align-items: center; justify-content: center; color: #f4ead6; }
.lg-eye svg { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
.lg-eye .off { display: none; } .lg-eye.on .off { display: block; } .lg-eye.on .see { display: none; }
.lg-go { margin-top: 12px; height: 58px; border-radius: 999px; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 12px; color: #f4ead6; font: 500 18px/1 "Jost", ui-sans-serif, system-ui, sans-serif; letter-spacing: .02em;
  background: linear-gradient(180deg, rgba(255, 255, 255, .07), rgba(255, 255, 255, .02)); border: 1.5px solid #c9ab6a; box-shadow: inset 0 0 0 1px rgba(201, 171, 106, .18), 0 8px 24px rgba(0, 0, 0, .22); transition: background .25s ease, transform .2s ease; }
.lg-go:hover { background: linear-gradient(180deg, rgba(201, 171, 106, .26), rgba(201, 171, 106, .10)); }
.lg-go:active { transform: translateY(1px); }
.lg-go svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.lg-field:focus-within, .lg-go:focus-visible, .lg-eye:focus-visible { outline: none; }
.lg-go:focus-visible, .lg-eye:focus-visible { box-shadow: 0 0 0 2px rgba(244, 234, 214, .8); }
.lg-field.bad { border-color: #e8a592; background: rgba(232, 165, 146, .07); }
.lg-err { min-height: 0; margin: -6px 0 0 22px; font: 400 13.5px/1.3 "Jost", ui-sans-serif, system-ui, sans-serif; letter-spacing: .01em; color: #f0b8a6; display: none; }
.lg-err.on { display: block; }
.lg-pow { font: 500 12px/1.4 "Jost", ui-sans-serif, system-ui, sans-serif; letter-spacing: .26em; text-transform: uppercase; color: rgba(244, 234, 214, .78); text-align: center; }
.lg-demo { margin-top: 14px; font: 400 12px/1 "Jost", ui-sans-serif, system-ui, sans-serif; letter-spacing: .06em; color: rgba(244, 234, 214, .5); }
@media (max-aspect-ratio: 1/1), (max-width: 760px) {
  #login { grid-template-columns: 1fr; grid-template-rows: minmax(150px, 34%) minmax(0, 1fr); }
  .lg-brand { left: 50%; top: 50%; transform: translate(-50%, -50%); width: clamp(150px, 46vw, 260px); }
  .lg-panel { justify-content: flex-start; padding-top: 5vh; overflow: auto; border-left: 0; border-top: 1px solid rgba(255, 255, 255, .10); }
  .lg-prime { width: clamp(120px, 30vw, 170px); } .lg-rule { margin: 18px 0; }
}
@media (prefers-reduced-motion: reduce) { #login { transition-duration: .01s; } }
</style>
<div id="login" role="dialog" aria-modal="true" aria-label="Sign in">
  <div class="lg-media" id="lgMedia"><video id="lgVid" src="pool_flight.mp4" muted loop autoplay playsinline preload="auto" aria-hidden="true"></video><img class="lg-brand" src="logo_selvatica.png" alt="Selv&aacute;tica Residences" draggable="false"></div>
  <div class="lg-panel">
    <img class="lg-prime" src="logo_prime_white.png" alt="Prim&eacute; Proptech AI" draggable="false">
    <i class="lg-rule" aria-hidden="true"></i>
    <form class="lg-form" id="lgForm" novalidate autocomplete="off">
      <label class="lg-field"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/></svg><input id="lgUser" type="text" inputmode="email" placeholder="Email address" aria-label="Email address" autocomplete="off" autocapitalize="off" spellcheck="false" aria-describedby="lgUserErr"></label>
      <div class="lg-err" id="lgUserErr" role="alert"></div>
      <label class="lg-field"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><path d="M12 14.5v2.5"/></svg><input id="lgPass" type="password" placeholder="Password" aria-label="Password" autocomplete="off" aria-describedby="lgPassErr"><button type="button" class="lg-eye" id="lgEye" aria-label="Show password"><svg class="see" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg><svg class="off" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/><path d="M4 4l16 16"/></svg></button></label>
      <div class="lg-err" id="lgPassErr" role="alert"></div>
      <button type="submit" class="lg-go">Access Project<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></button>
    </form>
    <i class="lg-rule" aria-hidden="true"></i>
    <div class="lg-pow">Powered by Prim&eacute; Proptech AI</div>
    <div class="lg-demo">Demo: any valid email and an 8+ character password</div>
  </div>
</div>
<script id="lgJs">
(function () {
  var LOGIN_YT = "WNP9bvKgiaM";   // the YouTube video id: that video plays muted in a loop on the left. The local clip (pool_flight.mp4) shows until YouTube is playing, and stays if YouTube is blocked or the video cannot be embedded. "" = local clip only
  var login = document.getElementById("login"), vid = document.getElementById("lgVid"), media = document.getElementById("lgMedia");
  if (!login) return;
  if (/[?&]nologin\b/.test(location.search)) { login.parentNode.removeChild(login); return; }   // ?nologin skips the screen (for testing)
  document.documentElement.style.overflow = "hidden";
  var yt = null;
  if (LOGIN_YT) {
    yt = document.createElement("iframe");
    yt.setAttribute("allow", "autoplay; encrypted-media"); yt.setAttribute("tabindex", "-1"); yt.setAttribute("aria-hidden", "true"); yt.setAttribute("title", ""); yt.setAttribute("referrerpolicy", "strict-origin-when-cross-origin");
    yt.src = "https://www.youtube-nocookie.com/embed/" + LOGIN_YT + "?autoplay=1&mute=1&loop=1&playlist=" + LOGIN_YT + "&controls=0&disablekb=1&modestbranding=1&rel=0&playsinline=1&iv_load_policy=3&fs=0&enablejsapi=1";
    yt.addEventListener("load", function () { try { yt.contentWindow.postMessage(JSON.stringify({ event: "listening", id: 1, channel: "widget" }), "*"); } catch (x) {} });
    media.insertBefore(yt, vid.nextSibling);
    window.addEventListener("message", function onYt(e) {   // YouTube reports its state: 1 = playing, then the local clip gives way
      if (!yt || e.source !== yt.contentWindow || typeof e.data !== "string") return;
      var d; try { d = JSON.parse(e.data); } catch (x) { return; }
      var st = d && (d.event === "onStateChange" ? d.info : d.info && d.info.playerState);
      if (st === 1) { yt.classList.add("live"); window.removeEventListener("message", onYt); setTimeout(function () { try { vid.pause(); } catch (x) {} }, 1000); }
    });
  }
  var pr = vid.play(); if (pr && pr.catch) pr.catch(function () {});
  ["wheel", "touchstart", "touchmove", "pointerdown", "pointermove", "click", "keydown", "keyup"].forEach(function (ev) { login.addEventListener(ev, function (e) { e.stopPropagation(); }); });   // nothing reaches the page underneath
  var eye = document.getElementById("lgEye"), pass = document.getElementById("lgPass");
  eye.addEventListener("click", function () { var on = pass.type === "password"; pass.type = on ? "text" : "password"; eye.classList.toggle("on", on); eye.setAttribute("aria-label", on ? "Hide password" : "Show password"); });
  var user = document.getElementById("lgUser"), uErr = document.getElementById("lgUserErr"), pErr = document.getElementById("lgPassErr");
  var EMAIL = /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/;   // a valid email format: name@domain.tld
  function flag(input, err, msg) { var on = !!msg; input.parentNode.classList.toggle("bad", on); err.textContent = msg || ""; err.classList.toggle("on", on); input.setAttribute("aria-invalid", on ? "true" : "false"); return !on; }
  function checkUser() { var v = user.value.trim(); return flag(user, uErr, !v ? "Please enter your email address." : EMAIL.test(v) ? "" : "Please enter a valid email address (name@example.com)."); }
  function checkPass() { var v = pass.value; return flag(pass, pErr, !v ? "Please enter your password." : v.length >= 8 ? "" : "The password needs at least 8 characters."); }
  user.addEventListener("input", function () { if (uErr.classList.contains("on")) checkUser(); });
  pass.addEventListener("input", function () { if (pErr.classList.contains("on")) checkPass(); });
  document.getElementById("lgForm").addEventListener("submit", function (e) {
    e.preventDefault();       // demo: only the format is checked (a valid email, a password of at least 8 characters); no account is looked up
    var okU = checkUser(), okP = checkPass();
    if (!okU || !okP) { (okU ? pass : user).focus(); return; }
    login.classList.add("out"); document.documentElement.style.overflow = "";
    setTimeout(function () { try { vid.pause(); vid.removeAttribute("src"); vid.load(); } catch (x) {} if (login.parentNode) login.parentNode.removeChild(login); }, 800);
  });
  setTimeout(function () { try { document.getElementById("lgUser").focus({ preventScroll: true }); } catch (x) {} }, 400);
})();
</script>
<!-- LOGIN-DEMO:END -->
'''
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'LOGIN-DEMO:BEGIN' in s:
        a = s.index('<!-- LOGIN-DEMO:BEGIN -->'); b = s.index('<!-- LOGIN-DEMO:END -->') + len('<!-- LOGIN-DEMO:END -->')
        s = s[:a].rstrip('\n') + s[b:]
    if s.count('</body>') == 1: s = s.replace('</body>', BLOCK + '</body>')
    else:
        assert s.count('</body>') == 0, p          # tools/page_template.html is a fragment (make_standalone adds </body>): the block goes at its end
        s = s.rstrip('\n') + '\n' + BLOCK
    open(p, 'w', encoding='utf-8').write(s); print('login added to', p)
